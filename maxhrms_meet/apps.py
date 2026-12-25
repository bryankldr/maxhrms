from django.apps import AppConfig
from django.conf import settings


class MaxhrmsMeetConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "maxhrms_meet"
    verbose_name = "Meet"

    def ready(self):
        from django.urls import include, path

        from maxhrms.urls import urlpatterns
        from maxhrms_meet import signals

        settings.APPS.append("maxhrms_meet")

        urlpatterns.append(
            path("meet/", include("maxhrms_meet.urls")),
        )
        super().ready()
