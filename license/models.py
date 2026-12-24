"""License persistence models.

`LicenseTrialAnchor` is a single-row record that anchors ``trial_started_at``
in the application database, independent of ``media/license/state.json``.

Why: the file-based state can be deleted to reset the trial clock. Keeping a
second copy in the DB means deleting ``state.json`` cannot restart the trial —
the earliest known start wins. Wiping the whole DB to reset the trial also
destroys all business data, which is a far stronger deterrent.
"""

from django.db import models


class LicenseTrialAnchor(models.Model):
    """Single-row (pk=1) anchor for the trial start timestamp (epoch float)."""

    trial_started_at = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "License Trial Anchor"
        verbose_name_plural = "License Trial Anchor"

    def __str__(self):
        return f"LicenseTrialAnchor(trial_started_at={self.trial_started_at})"

    @classmethod
    def anchor(cls):
        """Return the singleton row, creating it on first use."""
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj
