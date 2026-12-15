"""
Backup engine: dumps the database (PostgreSQL via pg_dump, SQLite via the
sqlite3 backup API) and optionally zips MEDIA_ROOT, writes timestamped files
into LocalBackup.backup_path, records a BackupRun, then applies retention.
"""

import logging
import os
import shutil
import sqlite3
import subprocess
from datetime import datetime

from django.conf import settings
from django.db import connection
from django.utils import timezone

from .models import BackupRun, LocalBackup
from .zip import zip_folder

logger = logging.getLogger(__name__)

TIMESTAMP_FMT = "%Y%m%d-%H%M%S"


def _db_engine_name():
    return connection.vendor  # "postgresql" | "sqlite" | ...


def _dump_postgres(run_dir, stamp):
    """pg_dump custom format -> <stamp>-db.dump. Returns filename."""
    db = settings.DATABASES["default"]
    out = os.path.join(run_dir, f"{stamp}-db.dump")
    env = os.environ.copy()
    if db.get("PASSWORD"):
        env["PGPASSWORD"] = db["PASSWORD"]
    cmd = [
        "pg_dump",
        "-h", db.get("HOST") or "localhost",
        "-p", str(db.get("PORT") or 5432),
        "-U", db["USER"],
        "-F", "c",
        "-f", out,
        db["NAME"],
    ]
    result = subprocess.run(cmd, env=env, capture_output=True, text=True)
    if result.returncode != 0 or not os.path.exists(out):
        raise RuntimeError(f"pg_dump failed: {result.stderr.strip()}")
    return os.path.basename(out)


def _dump_sqlite(run_dir, stamp):
    """Consistent copy via sqlite3 backup API -> <stamp>-db.sqlite3."""
    db = settings.DATABASES["default"]
    name = db.get("NAME") or ""
    if not name or name == ":memory:":
        raise RuntimeError("SQLite backup requires a file-backed database.")
    src_path = name if os.path.isabs(name) else os.path.join(settings.BASE_DIR, name)
    out = os.path.join(run_dir, f"{stamp}-db.sqlite3")
    src = sqlite3.connect(src_path)
    dst = sqlite3.connect(out)
    try:
        src.backup(dst)
    finally:
        dst.close()
        src.close()
    return os.path.basename(out)


def _dump_media(run_dir, stamp):
    media_root = getattr(settings, "MEDIA_ROOT", None)
    if not media_root or not os.path.isdir(media_root):
        return ""
    out = os.path.join(run_dir, f"{stamp}-media.zip")
    zip_folder(media_root, out)
    return os.path.basename(out)


def _file_size(path):
    total = 0
    if os.path.isdir(path):
        for root, _dirs, files in os.walk(path):
            for f in files:
                try:
                    total += os.path.getsize(os.path.join(root, f))
                except OSError:
                    pass
    elif os.path.exists(path):
        total = os.path.getsize(path)
    return total


def _apply_retention(config):
    """Delete BackupRun rows (and their files) beyond keep_count."""
    keep = config.keep_count or 5
    runs = list(BackupRun.objects.order_by("-created_at"))
    for old in runs[keep:]:
        if old.run_key:
            run_dir = os.path.join(config.backup_path, old.run_key)
            shutil.rmtree(run_dir, ignore_errors=True)
        old.delete()


def create_backup(trigger="manual"):
    """
    Execute one backup run. Returns the BackupRun (status may be 'failed'
    with .error populated — failures are recorded, not raised, so scheduled
    runs can't kill the scheduler).
    """
    config = LocalBackup.objects.first()
    if config is None:
        raise RuntimeError("Local backup is not configured.")

    stamp = datetime.now().strftime(TIMESTAMP_FMT)
    run_dir = os.path.join(config.backup_path, stamp)
    # Same-second runs would otherwise share (and overwrite) one folder.
    suffix = 1
    while os.path.exists(run_dir):
        run_dir = os.path.join(
            config.backup_path, f"{stamp}-{suffix}"
        )
        suffix += 1
    run_key = os.path.basename(run_dir)
    os.makedirs(run_dir, exist_ok=True)

    run = BackupRun.objects.create(
        status="failed",
        trigger=trigger,
        created_at=timezone.now(),
        run_key=run_key,
    )
    try:
        db_file = ""
        media_file = ""
        if config.backup_db:
            if _db_engine_name() == "postgresql":
                db_file = _dump_postgres(run_dir, stamp)
            elif _db_engine_name() == "sqlite":
                db_file = _dump_sqlite(run_dir, stamp)
            else:
                raise RuntimeError(
                    f"Unsupported database engine: {_db_engine_name()}"
                )
        if config.backup_media:
            media_file = _dump_media(run_dir, stamp)

        run.db_file = db_file
        run.media_file = media_file
        run.size_bytes = _file_size(run_dir)
        run.status = "success"
        run.save()
    except Exception as exc:  # noqa: BLE001 - record any failure on the run
        logger.exception("Backup run %s failed", run.id)
        run.error = str(exc)
        run.save()
        # Best-effort cleanup of a partial run dir
        shutil.rmtree(run_dir, ignore_errors=True)
    finally:
        config.last_run_at = run.created_at
        config.last_status = run.status
        config.last_error = run.error
        config.save(update_fields=["last_run_at", "last_status", "last_error"])

    if run.status == "success":
        _apply_retention(config)
    return run
