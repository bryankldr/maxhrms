# Generated for mobile app version-check / App Links support

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("base", "0024_mobileappconfig"),
    ]

    operations = [
        migrations.AddField(
            model_name="mobileappconfig",
            name="force_update",
            field=models.BooleanField(
                default=False,
                help_text="When enabled, the mobile app shows a blocking update dialog if its versionCode is older than the uploaded APK.",
                verbose_name="Force Update",
            ),
        ),
        migrations.AddField(
            model_name="mobileappconfig",
            name="app_link_fingerprints",
            field=models.TextField(
                blank=True,
                help_text="SHA-256 certificate fingerprints of the APK signing key, one per line. Used to serve assetlinks.json for verified Android App Links.",
                verbose_name="App Link SHA-256 Fingerprints",
            ),
        ),
    ]
