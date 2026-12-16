"""
Settings-menu registration for the license page.

Adds a "Lisensi" section right below "Product Tours" (order 60) in the
Settings sidebar. Imported from ``apps.py`` ready() so registration runs
at startup.
"""

from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _

from horilla.menu import settings_menu


def license_accessibility(request, submenu=None, user_perms=None, *args, **kwargs):
    """License activation is an admin-level concern."""
    return request.user.is_authenticated and request.user.is_staff


@settings_menu.register
class LicenseSettings:
    title = _("Lisensi")
    order = 61
    items = [
        {
            "label": _("Aktivasi License"),
            "url": reverse_lazy("license:activate"),
            "accessibility": license_accessibility,
            "full_page": True,
            "search_entries": [
                {
                    "text": _("Aktivasi License"),
                    "description": _(
                        "Masukkan kode aktivasi MAX HRMS atau upload file .lic"
                    ),
                },
                {
                    "text": _("Lisensi"),
                    "description": _(
                        "Kelola status lisensi, trial, dan renewal MAX HRMS"
                    ),
                },
            ],
        },
    ]
