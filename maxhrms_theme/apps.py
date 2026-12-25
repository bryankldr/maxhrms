"""
AppConfig for the maxhrms_theme app
"""

from django.apps import AppConfig
from django.conf import settings
from django.utils.translation import gettext_lazy as _


class MaxhrmsThemeConfig(AppConfig):
    """App configuration class for maxhrms_theme."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "maxhrms_theme"
    verbose_name = _("Appearance")

    def ready(self):
        """Run app initialization logic (executed after Django setup).
        Used to auto-register URLs and connect signals if required.
        """
        try:
            # Auto-register this app's URLs and add to installed apps
            from django.urls import include, path

            from maxhrms.urls import urlpatterns

            settings.APPS.append(("maxhrms_theme"))
            # Add app URLs to main urlpatterns
            urlpatterns.append(
                path("theme/", include("maxhrms_theme.urls")),
            )

            __import__("maxhrms_theme.signals")
        except Exception as e:
            import logging

            logging.warning("MaxhrmsThemeConfig.ready failed: %s", e)

        super().ready()
