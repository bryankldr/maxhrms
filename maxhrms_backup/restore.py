"""
Restore a BackupRun's database dump back into the live database.

PostgreSQL: pg_restore --clean --if-exists against the custom-format dump.
SQLite: the sqlite3 backup API copies the dump file into the live database
file. A safety copy of the current database is written next to it first so a
bad restore can be rolled back manually.

Both paths assume the caller has already verified permissions; the view layer
enforces that.
"""

import logging
import os
import shutil
import sqlite3
import subprocess
from datetime import datetime

from django.conf import settings
from django.db import connection

logger = logging.getLogger(__name__)


def _backup_abs_path(run, fname):
    from .models import LocalBackup

    config = LocalBackup.objects.first()
    if config is None:
        raise RuntimeError("Local backup is not configured.")
    if not run.run_key:
        raise RuntimeError("Backup run has no folder key.")
    return os.path.join(config.backup_path, run.run_key, fname)


def _restore_postgres(dump_path):
    db = settings.DATABASES["default"]
    env = os.environ.copy()
    if db.get("PASSWORD"):
        env["PGPASSWORD"] = db["PASSWORD"]
    cmd = [
        "pg_restore",
        "--clean",
        "--if-exists",
        "-h", db.get("HOST") or "localhost",
        "-p", str(db.get("PORT") or 5432),
        "-U", db["USER"],
        "-d", db["NAME"],
        dump_path,
    ]
    result = subprocess.run(cmd, env=env, capture_output=True, text=True)
    # pg_restore returns non-zero on warnings too; treat only hard failure
    # (missing file / connection) as fatal by checking stderr for FATAL.
    if "FATAL" in result.stderr or result.returncode not in (0, 1):
        raise RuntimeError(f"pg_restore failed: {result.stderr.strip()}")


def _sqlite_db_path():
    db = settings.DATABASES["default"]
    name = db.get("NAME") or ""
    if not name or name == ":memory:":
        raise RuntimeError("SQLite restore requires a file-backed database.")
    return name if os.path.isabs(name) else os.path.join(settings.BASE_DIR, name)


def _restore_sqlite(dump_path):
    live = _sqlite_db_path()
    safety = f"{live}.pre-restore-{datetime.now():%Y%m%d-%H%M%S}"
    shutil.copy2(live, safety)
    logger.info("Pre-restore safety copy written to %s", safety)

    # Close Django's pooled connection so the file can be overwritten safely.
    connection.close()
    try:
        src = sqlite3.connect(dump_path)
        dst = sqlite3.connect(live)
        try:
            src.backup(dst)
        finally:
            dst.close()
            src.close()
    finally:
        connection.connect()


def restore_backup(run):
    """
    Restore run.db_file into the live database. Returns None on success,
    raises RuntimeError with a readable message on failure.
    """
    if not run.db_file:
        raise RuntimeError("This backup run has no database dump.")
    dump_path = _backup_abs_path(run, run.db_file)
    if not os.path.exists(dump_path):
        raise RuntimeError(f"Backup file not found: {dump_path}")

    vendor = connection.vendor
    if vendor == "postgresql":
        _restore_postgres(dump_path)
    elif vendor == "sqlite":
        _restore_sqlite(dump_path)
    else:
        raise RuntimeError(f"Unsupported database engine: {vendor}")
