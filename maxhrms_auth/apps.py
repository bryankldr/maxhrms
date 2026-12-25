from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class MaxhrmsAuthConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "maxhrms_auth"
    verbose_name = _("Maxhrms Auth")
