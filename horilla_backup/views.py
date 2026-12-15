import os

from django.contrib import messages
from django.db import connection
from django.http import FileResponse, Http404
from django.shortcuts import redirect, render
from django.utils.translation import gettext_lazy as _

from horilla.decorators import login_required, permission_required

from .engine import create_backup
from .forms import *
from .models import BackupRun, LocalBackup
from .restore import restore_backup


@login_required
@permission_required("horilla_backup.add_localbackup")
def local_setup(request):
    """
    Local backup settings: path, what to include, schedule, retention.
    POST saves config; the dedicated run_scheduler process picks it up.
    """
    config = LocalBackup.objects.first()
    form = LocalBackupSetupForm(instance=config) if config else LocalBackupSetupForm()
    show = config is not None
    active = bool(config and config.active)
    runs = BackupRun.objects.all()[:20] if show else []

    if request.method == "POST":
        form = LocalBackupSetupForm(
            request.POST, request.FILES, instance=config
        )
        if form.is_valid():
            form.save()
            messages.success(request, _("Local backup settings saved."))
            return redirect("local")

    return render(
        request,
        "backup/local_setup_form.html",
        {
            "form": form,
            "show": show,
            "active": active,
            "runs": runs,
            "config": config,
        },
    )


@login_required
@permission_required("horilla_backup.change_localbackup")
def local_backup_stop_or_start(request):
    config = LocalBackup.objects.first()
    if config:
        config.active = not config.active
        config.save(update_fields=["active"])
        messages.success(
            request,
            _("Local backup automation started.")
            if config.active
            else _("Local backup automation stopped."),
        )
    return redirect("local")


@login_required
@permission_required("horilla_backup.add_localbackup")
def local_backup_run_now(request):
    try:
        run = create_backup(trigger="manual")
    except RuntimeError as exc:
        messages.error(request, str(exc))
        return redirect("local")
    if run.status == "success":
        messages.success(request, _("Backup completed."))
    else:
        messages.error(request, _("Backup failed: %(error)s") % {"error": run.error})
    return redirect("local")


@login_required
@permission_required("horilla_backup.view_localbackup")
def local_backup_download(request, run_id):
    run = BackupRun.objects.filter(pk=run_id).first()
    if run is None:
        raise Http404
    config = LocalBackup.objects.first()
    fname = request.GET.get("file", "")
    if fname not in (run.db_file, run.media_file) or not fname:
        raise Http404
    if not run.run_key:
        raise Http404
    path = os.path.join(config.backup_path, run.run_key, fname)
    if not os.path.exists(path):
        raise Http404
    return FileResponse(open(path, "rb"), as_attachment=True, filename=fname)


@login_required
@permission_required("horilla_backup.change_localbackup")
def local_backup_restore(request, run_id):
    """
    POST-only restore of a backup run's DB dump. Replaces the live database —
    gated behind an explicit permission and a confirm flag.
    """
    if request.method != "POST" or request.POST.get("confirm") != "yes":
        messages.error(request, _("Restore requires confirmation."))
        return redirect("local")
    run = BackupRun.objects.filter(pk=run_id, status="success").first()
    if run is None or not run.db_file:
        messages.error(request, _("Backup run not found or has no database dump."))
        return redirect("local")
    try:
        restore_backup(run)
    except RuntimeError as exc:
        messages.error(request, _("Restore failed: %(error)s") % {"error": exc})
        return redirect("local")
    messages.success(request, _("Database restored from backup."))
    return redirect("local")


@login_required
@permission_required("horilla_backup.delete_localbackup")
def local_backup_delete(request):
    config = LocalBackup.objects.first()
    if config:
        # Remove files produced by recorded runs, then the config row.
        for run in BackupRun.objects.all():
            if run.run_key:
                run_dir = os.path.join(config.backup_path, run.run_key)
                import shutil

                shutil.rmtree(run_dir, ignore_errors=True)
        BackupRun.objects.all().delete()
        config.delete()
        messages.success(request, _("Local backup configuration removed."))
    return redirect("local")


@login_required
@permission_required("horilla_backup.add_localbackup")
def gdrive_setup(request):
    """
    function used to setup gdrive backup.

    Parameters:
    request (HttpRequest): The HTTP request object.

    Returns:
    GET : return gdrive backup setup template
    POST : return gdrive backup update template
    """
    form = GdriveBackupSetupForm()
    show = False
    active = False
    if connection.vendor != "postgresql":
        return render(request, "backup/404.html")
    if GoogleDriveBackup.objects.exists():
        instance = GoogleDriveBackup.objects.first()
        form = GdriveBackupSetupForm(instance=instance)
        show = True
        active = GoogleDriveBackup.objects.first().active
        if request.method == "POST":
            form = GdriveBackupSetupForm(request.POST, request.FILES, instance=instance)
            if form.is_valid():
                google_drive = form.save()
                google_drive.active = False
                google_drive.save()
                messages.success(request, _("gdrive backup automation setup updated."))
                return redirect("gdrive")
        return render(
            request,
            "backup/gdrive_setup_form.html",
            {"form": form, "show": show, "active": active},
        )

    if request.method == "POST":
        form = GdriveBackupSetupForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, _("gdrive backup automation setup Created."))
            return redirect("gdrive")
    return render(
        request,
        "backup/gdrive_setup_form.html",
        {"form": form, "show": show, "active": active},
    )


@login_required
@permission_required("horilla_backup.change_localbackup")
def gdrive_Backup_stop_or_start(request):
    """
    function used to stop or start gdrive backup.

    Parameters:
    request (HttpRequest): The HTTP request object.

    Returns:
    GET : return gdrive backup setup template
    POST : return gdrive backup update template
    """
    if GoogleDriveBackup.objects.exists():
        gdive_backup = GoogleDriveBackup.objects.first()
        if gdive_backup.active == True:
            gdive_backup.active = False
            message = "Google Drive Backup Automation Stopped Successfully."
        else:
            gdive_backup.active = True
            message = "Google Drive Backup Automation Started Successfully."
        gdive_backup.save()
        messages.success(request, _(message))
    return redirect("gdrive")


@login_required
@permission_required("horilla_backup.delete_localbackup")
def gdrive_Backup_delete(request):
    """
    function used to delete gdrive backup.

        Parameters:
    request (HttpRequest): The HTTP request object.

    Returns:
    GET : return gdrive backup setup template
    """
    if GoogleDriveBackup.objects.exists():
        gdrive_backup = GoogleDriveBackup.objects.first()
        gdrive_backup.delete()
        messages.success(
            request, _("Google Drive Backup Automation Removed Successfully.")
        )
    return redirect("gdrive")
