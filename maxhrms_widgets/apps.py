from django.apps import AppConfig


class MaxhrmsWidgetsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "maxhrms_widgets"

    def ready(self):
        from maxhrms_widgets.widgets.file_widgets import patch_clearable_file_input

        patch_clearable_file_input()
