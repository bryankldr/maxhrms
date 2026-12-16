"""LicenseMiddleware — gates the whole app behind license/trial state.

Runs early (right after SecurityMiddleware). When the license state is
LOCKED, every request except exempt paths is redirected to /license/
(HTML) or answered with 403 JSON (API).
"""

from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import redirect
from django.urls import reverse

from .services import BLOCK_STATES, compute_status, license_required
from . import state as state_store

# Paths always reachable regardless of license state.
EXEMPT_PREFIXES = (
    "/license/",
    "/health/",
    "/static/",
    "/docs/",
    "/favicon.ico",
    "/api/apk-version",
    "/api/schema",
    "/api/docs",
)


def _is_exempt(path: str) -> bool:
    return any(path.startswith(p) for p in EXEMPT_PREFIXES)


class LicenseMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if not license_required():
            return self.get_response(request)

        # Cheap path check first — exempt URLs skip state computation.
        path = request.path_info or request.path or "/"
        if _is_exempt(path):
            return self.get_response(request)

        state = state_store.load_state()
        # Persist decision BEFORE compute_status mutates the dict
        # (trial_started_at is set inside it). clock_rollback needs no
        # persistence — it is re-derived from last_seen_at every request.
        needs_save = state.get("_seen_dirty") or not state.get("trial_started_at")
        status = compute_status(state)
        request.license_status = status["state"]

        if needs_save:
            state.pop("_seen_dirty", None)
            state_store.save_state(state)

        if status["state"] in BLOCK_STATES:
            if path.startswith("/api/"):
                return JsonResponse(
                    {
                        "error": "license_expired",
                        "state": status["state"],
                        "detail": "Aplikasi dalam masa tenggang habis. "
                        "Aktivasi license diperlukan di /license/.",
                    },
                    status=403,
                )
            return redirect(f"{reverse('license:activate')}?next={path}")

        return self.get_response(request)
