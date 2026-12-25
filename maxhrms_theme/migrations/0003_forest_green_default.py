# Generated manually — switch default theme to Forest Green

from django.db import migrations


def forwards(apps, schema_editor):
    MaxhrmsColorTheme = apps.get_model("maxhrms_theme", "MaxhrmsColorTheme")

    # Rename legacy default theme row so get_or_create(name=...) stays consistent
    MaxhrmsColorTheme.objects.filter(name="Coral Red Theme (Default)").update(
        name="Coral Red Theme"
    )

    # Exactly one default: Forest Green
    MaxhrmsColorTheme.objects.filter(is_default=True).update(is_default=False)
    MaxhrmsColorTheme.objects.filter(name="Forest Green Theme").update(
        is_default=True
    )


def backwards(apps, schema_editor):
    MaxhrmsColorTheme = apps.get_model("maxhrms_theme", "MaxhrmsColorTheme")
    MaxhrmsColorTheme.objects.filter(name="Coral Red Theme").update(
        name="Coral Red Theme (Default)"
    )
    MaxhrmsColorTheme.objects.filter(is_default=True).update(is_default=False)
    MaxhrmsColorTheme.objects.filter(name="Coral Red Theme (Default)").update(
        is_default=True
    )


class Migration(migrations.Migration):

    dependencies = [
        ("maxhrms_theme", "0002_alter_companytheme_is_active_and_more"),
    ]

    operations = [
        migrations.RunPython(forwards, backwards),
    ]
