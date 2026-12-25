from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

# Create your models here.


class LocalBackup(models.Model):
    backup_path = models.CharField(
        max_length=255,
        help_text=_("Specify the path in the server were the backup files should keep"),
    )
    backup_media = models.BooleanField(blank=True, null=True)
    backup_db = models.BooleanField(blank=True, null=True)
    interval = models.BooleanField(blank=True, null=True)
    fixed = models.BooleanField(blank=True, null=True)
    seconds = models.IntegerField(blank=True, null=True)
    hour = models.IntegerField(blank=True, null=True)
    minute = models.IntegerField(blank=True, null=True)
    keep_count = models.IntegerField(
        default=5,
        help_text=_("How many recent backup sets to keep on disk."),
    )
    last_run_at = models.DateTimeField(blank=True, null=True)
    last_status = models.CharField(max_length=20, blank=True, default="")
    last_error = models.TextField(blank=True, default="")
    active = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        # Check if there's an existing instance
        if self.interval == False:
            self.seconds = None
        if self.fixed == False:
            self.hour = None
            self.minute = None
        if LocalBackup.objects.exists():
            # Get the existing instance
            existing_instance = LocalBackup.objects.first()
            # Update the fields of the existing instance with the new data
            for field in self._meta.fields:
                if field.name != "id":  # Avoid changing the primary key
                    setattr(existing_instance, field.name, getattr(self, field.name))
            # Save the updated instance
            super(LocalBackup, existing_instance).save(*args, **kwargs)
            return existing_instance
        else:
            # If no existing instance, proceed with regular save
            super(LocalBackup, self).save(*args, **kwargs)
            return self


class GoogleDriveBackup(models.Model):
    oauth_credentials_file = models.FileField(
        upload_to="gdrive_oauth_credentials_file",
        verbose_name=_("OAuth Credentials File"),
        blank=True,
        null=True,
        help_text=_(
            "Make sure your file is in JSON format and contains your Google OAuth 2.0 client credentials (web application type)"
        ),
    )
    gdrive_folder_id = models.CharField(
        max_length=255,
        verbose_name=_("Google Drive Folder ID"),
        help_text=_(
            "Google Drive folder ID where backups will be stored. The authenticated user must have write access to this folder."
        ),
    )
    access_token = models.TextField(
        blank=True, null=True, help_text=_("OAuth access token (automatically managed)")
    )
    refresh_token = models.TextField(
        blank=True,
        null=True,
        help_text=_("OAuth refresh token (automatically managed)"),
    )
    token_expiry = models.DateTimeField(
        blank=True, null=True, help_text=_("Token expiry time (automatically managed)")
    )
    backup_media = models.BooleanField(blank=True, null=True)
    backup_db = models.BooleanField(blank=True, null=True)
    interval = models.BooleanField(blank=True, null=True)
    fixed = models.BooleanField(blank=True, null=True)
    seconds = models.IntegerField(blank=True, null=True)
    hour = models.IntegerField(blank=True, null=True)
    minute = models.IntegerField(blank=True, null=True)
    active = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        # Check if there's an existing instance
        if self.interval == False:
            self.seconds = None
        if self.fixed == False:
            self.hour = None
            self.minute = None
        if GoogleDriveBackup.objects.exists():
            # Get the existing instance
            existing_instance = GoogleDriveBackup.objects.first()
            # Update the fields of the existing instance with the new data
            for field in self._meta.fields:
                if field.name != "id":  # Avoid changing the primary key
                    setattr(existing_instance, field.name, getattr(self, field.name))
            # Save the updated instance
            super(GoogleDriveBackup, existing_instance).save(*args, **kwargs)
            return existing_instance
        else:
            # If no existing instance, proceed with regular save
            super(GoogleDriveBackup, self).save(*args, **kwargs)
            return self


class BackupRun(models.Model):
    """
    One row per executed backup: which files were produced, whether it
    succeeded, and what triggered it. Powers the restore/download UI and
    retention cleanup.
    """

    STATUS_CHOICES = [
        ("success", _("Success")),
        ("failed", _("Failed")),
    ]

    created_at = models.DateTimeField(default=timezone.now, db_index=True)
    run_key = models.CharField(
        max_length=40,
        blank=True,
        default="",
        help_text=_("Folder name under backup_path holding this run's files."),
    )
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    trigger = models.CharField(max_length=10, default="manual")  # manual|scheduled
    db_file = models.CharField(max_length=255, blank=True, default="")
    media_file = models.CharField(max_length=255, blank=True, default="")
    size_bytes = models.BigIntegerField(default=0)
    error = models.TextField(blank=True, default="")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = _("Backup Run")
        verbose_name_plural = _("Backup Runs")

    def __str__(self):
        return f"{self.created_at:%Y-%m-%d %H:%M} {self.status}"
