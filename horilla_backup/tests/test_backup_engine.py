"""Tests for the local backup engine, restore helpers and schedule logic."""

import os
import sqlite3
import tempfile
from datetime import timedelta
from pathlib import Path
from unittest import mock

from django.test import SimpleTestCase, TestCase, override_settings
from django.utils import timezone

from horilla_backup.engine import _dump_sqlite, create_backup
from horilla_backup.models import BackupRun, LocalBackup
from horilla_backup.restore import _restore_sqlite
from horilla_backup.scheduler import _is_due


class DumpSqliteTests(SimpleTestCase):
    def test_dump_sqlite_produces_readable_copy(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "src.sqlite3"
            conn = sqlite3.connect(src)
            conn.execute("CREATE TABLE t (id INTEGER PRIMARY KEY, v TEXT)")
            conn.execute("INSERT INTO t (v) VALUES ('hello')")
            conn.commit()
            conn.close()

            out_dir = Path(tmp) / "out"
            out_dir.mkdir()
            with override_settings(BASE_DIR=tmp):
                # point DATABASES NAME at the temp file
                with mock.patch(
                    "horilla_backup.engine.settings.DATABASES",
                    {"default": {"NAME": str(src), "ENGINE": "django.db.backends.sqlite3"}},
                ):
                    fname = _dump_sqlite(str(out_dir), "20990101-000000")

            dst = sqlite3.connect(out_dir / fname)
            rows = dst.execute("SELECT v FROM t").fetchall()
            dst.close()
            self.assertEqual(rows, [("hello",)])


class RestoreSqliteTests(SimpleTestCase):
    def test_restore_sqlite_replaces_live_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            live = Path(tmp) / "live.sqlite3"
            dump = Path(tmp) / "dump.sqlite3"

            conn = sqlite3.connect(dump)
            conn.execute("CREATE TABLE t (v TEXT)")
            conn.execute("INSERT INTO t VALUES ('restored')")
            conn.commit()
            conn.close()

            conn = sqlite3.connect(live)
            conn.execute("CREATE TABLE t (v TEXT)")
            conn.execute("INSERT INTO t VALUES ('old')")
            conn.commit()
            conn.close()

            with mock.patch(
                "horilla_backup.restore.settings.DATABASES",
                {"default": {"NAME": str(live), "ENGINE": "django.db.backends.sqlite3"}},
            ), mock.patch("horilla_backup.restore.connection") as conn_mock:
                conn_mock.vendor = "sqlite"
                _restore_sqlite(str(dump))

            conn = sqlite3.connect(live)
            self.assertEqual(conn.execute("SELECT v FROM t").fetchall(), [("restored",)])
            conn.close()
            # safety copy exists
            self.assertTrue(list(Path(tmp).glob("live.sqlite3.pre-restore-*")))


class BackupEngineTests(TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.config = LocalBackup.objects.create(
            backup_path=self.tmp.name,
            backup_db=False,
            backup_media=True,
            keep_count=2,
        )
        # small fake media tree
        media = Path(self.tmp.name) / "media_src"
        media.mkdir()
        (media / "a.txt").write_text("x")
        self.media_patch = mock.patch(
            "horilla_backup.engine.settings.MEDIA_ROOT", str(media)
        )
        self.media_patch.start()
        self.addCleanup(self.media_patch.stop)

    def test_create_backup_records_success_and_files(self):
        run = create_backup(trigger="manual")
        self.assertEqual(run.status, "success")
        self.assertTrue(run.media_file.endswith("-media.zip"))
        self.assertEqual(run.db_file, "")
        self.assertTrue(run.run_key)
        self.assertTrue(
            os.path.exists(
                os.path.join(self.tmp.name, run.run_key, run.media_file)
            )
        )
        self.config.refresh_from_db()
        self.assertEqual(self.config.last_status, "success")
        self.assertIsNotNone(self.config.last_run_at)

    def test_retention_keeps_only_keep_count_runs(self):
        for _ in range(4):
            create_backup(trigger="manual")
        self.assertEqual(BackupRun.objects.count(), 2)
        # oldest run dirs removed
        dirs = [d for d in os.listdir(self.tmp.name) if d[0].isdigit()]
        self.assertEqual(len(dirs), 2)

    def test_failed_run_recorded_not_raised(self):
        self.config.backup_media = False
        self.config.backup_db = True
        self.config.save()
        with mock.patch(
            "horilla_backup.engine._dump_sqlite",
            side_effect=RuntimeError("boom"),
        ):
            run = create_backup(trigger="manual")
        self.assertEqual(run.status, "failed")
        self.assertIn("boom", run.error)


class ScheduleDueTests(SimpleTestCase):
    def _config(self, **kw):
        defaults = dict(
            backup_path="/tmp", backup_media=False, backup_db=True,
            interval=False, fixed=False, active=True,
        )
        defaults.update(kw)
        return LocalBackup(**defaults)

    def test_inactive_never_due(self):
        now = timezone.now()
        self.assertFalse(_is_due(self._config(active=False, interval=True, seconds=1), now))

    def test_interval_due_after_seconds(self):
        now = timezone.now()
        cfg = self._config(interval=True, seconds=60)
        cfg.last_run_at = now - timedelta(seconds=120)
        self.assertTrue(_is_due(cfg, now))
        cfg.last_run_at = now - timedelta(seconds=10)
        self.assertFalse(_is_due(cfg, now))

    def test_fixed_due_after_scheduled_time(self):
        now = timezone.now()
        cfg = self._config(fixed=True, hour=0, minute=0)  # midnight already passed
        cfg.last_run_at = None
        self.assertTrue(_is_due(cfg, now))
        cfg.last_run_at = now  # already ran today
        self.assertFalse(_is_due(cfg, now))
