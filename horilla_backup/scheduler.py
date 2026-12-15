"""
Scheduled local backups.

Registers a lightweight tick job with ``horilla.scheduling`` so the real
execution lives in the single ``manage.py run_scheduler`` process — not in
every gunicorn worker (the old per-process BackgroundScheduler this replaces
also read fields that no longer exist and crashed on first run).

The tick fires every few minutes and decides from the LocalBackup config
whether a backup is actually due: either ``interval`` mode (seconds elapsed
since last_run_at) or ``fixed`` mode (daily at hour:minute, project
timezone). Config is read fresh on every tick, so UI changes take effect
without restarting the scheduler.
"""

import logging
from datetime import datetime, time, timedelta

from django.utils import timezone

from horilla.scheduling import register_job

from .engine import create_backup
from .models import LocalBackup

logger = logging.getLogger(__name__)

TICK_MINUTES = 5


def _is_due(config, now):
    if not config.active:
        return False
    last = config.last_run_at
    if config.interval:
        seconds = config.seconds or 0
        if seconds <= 0:
            return False
        if last is None:
            return True
        return (now - last).total_seconds() >= seconds
    if config.fixed:
        if config.hour is None or config.minute is None:
            return False
        today_at = timezone.make_aware(
            datetime.combine(now.date(), time(config.hour, config.minute))
        )
        # Due once today's scheduled time has passed and we haven't run since.
        return now >= today_at and (last is None or last < today_at)
    return False


def backup_tick():
    config = LocalBackup.objects.first()
    if config is None or not config.active:
        return
    now = timezone.now()
    if _is_due(config, now):
        logger.info("Scheduled local backup is due; running.")
        run = create_backup(trigger="scheduled")
        if run.status != "success":
            logger.error("Scheduled backup failed: %s", run.error)


register_job(backup_tick, "interval", minutes=TICK_MINUTES)
