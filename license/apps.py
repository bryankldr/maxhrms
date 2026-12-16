from django.apps import AppConfig


class LicenseConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "license"
    verbose_name = "MAX HRMS License"

    def ready(self):
        import license.sidebar  # noqa: F401
