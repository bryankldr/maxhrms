from django.conf import settings
from django.db import models
from swapper import swappable_setting

from .base.models import AbstractNotification


def translate_notification_params(params):
    """
    Translate string values inside notification ``verb_params``.

    Call sites store raw values — often ``get_status_display()`` labels like
    "In Progress" — which are catalog msgids themselves. gettext leaves
    non-matching strings (names, dates, numbers) untouched, so this is safe
    to apply to every param.
    """
    from django.utils.translation import gettext

    if isinstance(params, dict):
        return {
            key: gettext(value) if isinstance(value, str) else value
            for key, value in params.items()
        }
    if isinstance(params, (list, tuple)):
        translated = [
            gettext(value) if isinstance(value, str) else value for value in params
        ]
        return tuple(translated) if isinstance(params, tuple) else translated
    return params


class Notification(AbstractNotification):
    class Meta(AbstractNotification.Meta):
        abstract = False
        swappable = swappable_setting("notifications", "Notification")

    def naturalday(self):
        """
        Shortcut for the ``humanize``.
        Take a parameter humanize_type. This parameter control the which humanize method use.
        Return ``today``, ``yesterday`` ,``now``, ``2 seconds ago``etc.
        """
        from django.contrib.humanize.templatetags.humanize import naturalday

        return naturalday(self.timestamp)

    def naturaltime(self):
        from django.contrib.humanize.templatetags.humanize import naturaltime

        return naturaltime(self.timestamp)

    def get_translated_verb(self):
        from django.utils.translation import gettext

        text = gettext(str(self.verb))
        params = translate_notification_params(
            (self.data or {}).get("verb_params") or {}
        )
        if not params:
            return text
        try:
            return text % params
        except (TypeError, ValueError, KeyError):
            # A verb with placeholders but missing/mismatched verb_params must
            # never break rendering of the whole notification list.
            return text


class DeviceToken(models.Model):
    """
    One row per (user, FCM registration token) pair.

    The token is globally unique: an FCM token identifies a physical install,
    so when a different user signs in on the same device the row is reassigned
    rather than duplicated. ``is_active`` is flipped off on logout/unregister
    and by the sender when FCM reports the token as dead.
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="device_tokens",
    )
    token = models.CharField(max_length=512, unique=True)
    platform = models.CharField(max_length=20, default="android")
    device_name = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    last_seen_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [models.Index(fields=["user", "is_active"])]

    def __str__(self):
        return f"{self.user_id}:{self.platform}:{self.token[:24]}"
