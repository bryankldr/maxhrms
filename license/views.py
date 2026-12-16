"""License activation views — standalone page, no login required."""

from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from .fingerprint import fingerprint_short, get_install_id, license_dir, machine_fingerprint
from .services import activate, get_status


def _context(request, **extra):
    status = get_status()
    ctx = {
        "status": status,
        "machine_fp": machine_fingerprint(),
        "machine_fp_short": fingerprint_short(),
        "install_id": get_install_id(),
        "license_dir": license_dir(),
    }
    ctx.update(extra)
    return ctx


@require_http_methods(["GET", "POST"])
def activate_view(request):
    if request.method == "POST":
        key_text = request.POST.get("license_key", "")
        # Also accept an uploaded .lic file
        upload = request.FILES.get("license_file")
        if upload and not key_text.strip():
            try:
                key_text = upload.read().decode("utf-8")
            except UnicodeDecodeError:
                messages.error(request, "File .lic bukan teks yang valid.")
                return redirect("license:activate")
        result = activate(key_text)
        if result["ok"]:
            messages.success(
                request,
                "License berhasil diaktivasi"
                + (" (peringatan: hardware berubah — hubungi vendor)"
                   if result.get("hardware_changed") else "")
                + ". Selamat menggunakan MAX HRMS!",
            )
            nxt = request.GET.get("next") or request.POST.get("next") or "/"
            if not nxt.startswith("/"):
                nxt = "/"
            return redirect(nxt)
        messages.error(request, result.get("error", "Aktivasi gagal."))
        return redirect("license:activate")

    template = (
        "license/settings_activate.html"
        if request.user.is_authenticated
        else "license/activate.html"
    )
    return render(request, template, _context(request))
