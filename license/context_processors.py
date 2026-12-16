"""Expose license status to all templates for the warning banner."""

from .services import get_status, license_required


def license_context(request):
    if not license_required():
        return {}
    try:
        status = get_status()
    except Exception:
        return {}
    return {
        "license_status": status["state"],
        "license_days_left": status.get("days_left"),
        "license_payload": status.get("payload"),
        "license_warnings": status.get("warnings", []),
    }
