from django.urls import path

from .views import *

urlpatterns = [
    path("local/", local_setup, name="local"),
    path("start-stop/", local_backup_stop_or_start, name="start_stop"),
    path("run-now/", local_backup_run_now, name="backup_run_now"),
    path(
        "download/<int:run_id>/",
        local_backup_download,
        name="backup_download",
    ),
    path(
        "restore/<int:run_id>/",
        local_backup_restore,
        name="backup_restore",
    ),
    path("delete/", local_backup_delete, name="backup_delete"),
    path("gdrive/", gdrive_setup, name="gdrive"),
    path("gdrive-start-stop/", gdrive_Backup_stop_or_start, name="gdrive_start_stop"),
    path("gdrive-delete/", gdrive_Backup_delete, name="gdrive_delete"),
]
