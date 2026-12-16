"""horilla URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

import logging

from django.conf import settings as django_settings
from django.conf.urls.static import static
from django.contrib import admin
from django.core.cache import cache
from django.db import connection
from django.http import Http404, JsonResponse
from django.urls import include, path, re_path
from django.views.generic import RedirectView
from django.views.i18n import JavaScriptCatalog

import notifications.urls
from horilla_crumbs.views import breadcrumbs_fragment

from . import settings
from .__version__ import API_VERSION

logger = logging.getLogger(__name__)


def health_check(request):
    """
    Liveness probe — cheap, no dependency checks (Docker HEALTHCHECK).

    Also identifies the product and the API contract it speaks. Mobile and
    other API clients need to know whether a host is a Horilla server, and one
    they can talk to, *before* posting credentials: a typo'd host should
    report "not a Horilla server" rather than "invalid credentials".

    Deliberately not the release string. This route is unauthenticated, and
    published security advisories name exact patched versions -- handing the
    precise release to anyone who asks turns a scan into a list of which
    advisories apply to this host. ``product`` answers "is this Horilla" and
    ``api`` answers "can I talk to it"; neither narrows an install to a patch
    level. The exact version is still available to a signed-in client, in the
    capabilities payload.
    """
    return JsonResponse(
        {"status": "ok", "product": "horilla", "api": API_VERSION}, status=200
    )


def _scheduler_status():
    """ok if run_scheduler has written jobs; missing if that process never ran."""
    try:
        from django_apscheduler.models import DjangoJob

        return "ok" if DjangoJob.objects.exists() else "missing"
    except Exception:
        return "missing"


def readiness_check(request):
    """
    Readiness probe — verifies database (and Redis cache when REDIS_URL is set).

    Also reports whether the dedicated scheduler process has registered jobs.
    ``/health/`` stays a cheap liveness check (Docker HEALTHCHECK).

    The scheduler status is reported but does not fail the probe unless
    HORILLA_REQUIRE_SCHEDULER=1, which is off by default: a stopped scheduler
    delays background jobs, while a 503 here can remove web from the load
    balancer and stop the app serving requests entirely. Monitor the field;
    opt in to failing only where that trade-off is right.
    """
    checks = {}
    try:
        connection.ensure_connection()
        checks["database"] = "ok"
    except Exception:
        logger.exception("readiness probe: database unavailable")
        return JsonResponse(
            {"status": "unavailable", "database": "error"},
            status=503,
        )

    if getattr(settings, "REDIS_URL", None):
        try:
            cache.set("horilla_ready_probe", "1", timeout=5)
            if cache.get("horilla_ready_probe") != "1":
                raise RuntimeError("cache readback failed")
            checks["cache"] = "ok"
        except Exception as exc:
            return JsonResponse(
                {"status": "unavailable", "cache": str(exc), **checks},
                status=503,
            )

    checks["scheduler"] = _scheduler_status()
    if (
        getattr(django_settings, "HORILLA_REQUIRE_SCHEDULER", False)
        and checks["scheduler"] != "ok"
    ):
        return JsonResponse(
            {"status": "unavailable", **checks},
            status=503,
        )

    return JsonResponse({"status": "ok", **checks}, status=200)


def metrics(request):
    """
    Prometheus scrape endpoint for the background job runner.

    Staff-only. nginx also denies it from outside (see docker/nginx.conf) -- job
    counts and failure rates are operational detail, not public information, and
    `location /` would otherwise proxy this straight through.
    """
    from django.http import HttpResponse

    from horilla.observability import scheduler_metrics

    if not (request.user.is_authenticated and request.user.is_staff):
        raise Http404

    return HttpResponse(scheduler_metrics(), content_type="text/plain; version=0.0.4")


def docs_view(request, path=""):
    """
    Serve the built VitePress documentation site (docs/.vitepress/dist)
    under /docs/ on the same domain — the "Documentation" link in Settings
    opens this in a new tab instead of sending users to GitHub.

    VitePress emits clean URLs (/hr/foo/bar) backed by .html files, so a
    request path is resolved by trying, in order: exact file, <path>.html,
    <path>/index.html. Everything is contained under DOCS_ROOT; traversal
    attempts 404.
    """
    import mimetypes
    from pathlib import Path

    from django.http import FileResponse

    if request.method not in ("GET", "HEAD"):
        raise Http404

    root = Path(getattr(settings, "DOCS_ROOT", "")).resolve()
    if not root.is_dir():
        # Docs site not built into this deployment — point at the repo docs.
        from django.shortcuts import redirect

        return redirect("https://github.com/bryankldr/maxhrms/tree/main/docs")

    rel = path.strip("/")
    candidates = []
    if not rel:
        candidates = [root / "index.html"]
    else:
        base = (root / rel).resolve()
        if root != base and root not in base.parents:
            raise Http404
        candidates = [
            base,
            root / (rel + ".html"),
            base / "index.html",
        ]

    for candidate in candidates:
        candidate = candidate.resolve()
        if candidate.is_file() and (
            candidate == root or root in candidate.parents
        ):
            content_type, _ = mimetypes.guess_type(str(candidate))
            if candidate.suffix == ".html":
                content_type = "text/html; charset=utf-8"
            elif candidate.suffix in (".js", ".mjs"):
                content_type = "application/javascript"
            elif candidate.suffix == ".css":
                content_type = "text/css"
            elif candidate.suffix == ".json":
                content_type = "application/json"
            elif candidate.suffix == ".svg":
                content_type = "image/svg+xml"
            elif candidate.suffix in (".woff2", ".woff"):
                content_type = "font/woff2" if candidate.suffix == ".woff2" else "font/woff"
            elif candidate.suffix in (".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"):
                content_type = mimetypes.guess_type(str(candidate))[0] or "application/octet-stream"
            return FileResponse(
                open(candidate, "rb"),
                content_type=content_type or "application/octet-stream",
            )

    not_found = root / "404.html"
    if not_found.is_file():
        return FileResponse(
            open(not_found, "rb"), content_type="text/html; charset=utf-8", status=404
        )
    raise Http404


urlpatterns = [
    path("admin/", admin.site.urls),
    # django.contrib.auth.urls is here for the password_reset_* routes its forms
    # and mails reverse. Its /accounts/login/ renders registration/login.html,
    # which Horilla does not ship, so that one URL 500s — send it to the real
    # login page instead. (The include was also listed twice.)
    path(
        "accounts/login/",
        RedirectView.as_view(url=settings.LOGIN_URL, permanent=False),
        name="accounts-login-redirect",
    ),
    path("accounts/", include("django.contrib.auth.urls")),
    path("breadcrumbs-fragment/", breadcrumbs_fragment, name="breadcrumbs-fragment"),
    path("", include("base.urls")),
    path("", include("horilla_automations.urls")),
    path("", include("horilla_views.urls")),
    path("", include("horilla_audit.urls")),
    path("", include("horilla_tour.urls")),
    path("employee/", include("employee.urls")),
    path("master-import/", include("master_import.urls")),
    path("horilla-widget/", include("horilla_widgets.urls")),
    re_path(
        "^inbox/notifications/", include(notifications.urls, namespace="notifications")
    ),
    path("i18n/", include("django.conf.urls.i18n")),
    path("jsi18n/", JavaScriptCatalog.as_view(), name="javascript-catalog"),
    path("health/", health_check),
    path("ready/", readiness_check),
    path("metrics/", metrics),
    path("docs/", docs_view, name="docs-home"),
    path("docs/<path:path>", docs_view, name="docs-view"),
    path("license/", include("license.urls")),
]

# if settings.DEBUG:
#     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
