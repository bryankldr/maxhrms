"""
Firebase Cloud Messaging sender for mobile push notifications.

Credentials come from the environment:

    FIREBASE_CREDENTIALS       path to a service-account JSON file
    FIREBASE_CREDENTIALS_JSON  the service-account JSON itself

With neither set the sender is a no-op, so installs without push configured
keep working untouched. All send failures are logged and swallowed: a push
problem must never break the business action that produced the notification.
"""

import json
import logging
import os

logger = logging.getLogger(__name__)

try:
    import firebase_admin
    from firebase_admin import credentials, messaging

    _HAS_FIREBASE = True
except ImportError:  # pragma: no cover - depends on deployment env
    _HAS_FIREBASE = False
    firebase_admin = None
    credentials = None
    messaging = None

_app = None
_init_attempted = False

# FCM multicast accepts at most 500 tokens per call.
_MULTICAST_LIMIT = 500


def _credentials():
    path = os.environ.get("FIREBASE_CREDENTIALS")
    if path and os.path.exists(path):
        return credentials.Certificate(path)
    raw = os.environ.get("FIREBASE_CREDENTIALS_JSON")
    if raw:
        return credentials.Certificate(json.loads(raw))
    return None


def _get_app():
    """Lazy singleton; None means push is not configured on this install."""
    global _app, _init_attempted
    if _app is not None or _init_attempted:
        return _app
    _init_attempted = True
    if not _HAS_FIREBASE:
        logger.info("FCM disabled: firebase-admin is not installed")
        return None
    cred = _credentials()
    if cred is None:
        logger.info("FCM disabled: no Firebase credentials configured")
        return None
    try:
        _app = firebase_admin.initialize_app(cred)
    except Exception:
        logger.exception("FCM initialisation failed")
    return _app


def is_configured():
    return _get_app() is not None


def _prune_dead_tokens(dead_tokens):
    if not dead_tokens:
        return
    try:
        from .models import DeviceToken

        DeviceToken.objects.filter(token__in=dead_tokens).update(is_active=False)
    except Exception:
        logger.exception("Failed to prune dead FCM tokens")


def send_push_to_users(users, title, body, data=None):
    """
    Send one notification message to every active device of ``users``.

    ``users`` may be a single user, a queryset or any iterable of users.
    Notification (not data-only) messages are used on purpose: Android
    renders them in the tray even when the app is killed, with no Dart
    isolate required. ``data`` is still attached so a tap can deep-link.
    """
    app = _get_app()
    if app is None:
        return

    try:
        from .models import DeviceToken

        user_ids = [getattr(u, "pk", u) for u in users]
        rows = list(
            DeviceToken.objects.filter(user_id__in=user_ids, is_active=True).values_list(
                "token", flat=True
            )
        )
    except Exception:
        logger.exception("FCM token lookup failed")
        return

    if not rows:
        return

    # FCM data payloads must be string->string.
    str_data = {str(k): str(v) for k, v in (data or {}).items()}
    dead = []

    for i in range(0, len(rows), _MULTICAST_LIMIT):
        chunk = rows[i : i + _MULTICAST_LIMIT]
        message = messaging.MulticastMessage(
            tokens=chunk,
            notification=messaging.Notification(title=title, body=body),
            data=str_data,
            android=messaging.AndroidConfig(
                priority="high",
                notification=messaging.AndroidNotification(
                    channel_id="maxhrms_default",
                    icon="ic_launcher",
                ),
            ),
        )
        try:
            response = messaging.send_each_for_multicast(message, app=app)
        except Exception:
            logger.exception("FCM multicast send failed")
            continue
        for idx, result in enumerate(response.responses):
            if result.success:
                continue
            exc = result.exception
            code = getattr(exc, "code", "") or ""
            # UNREGISTERED / NOT_FOUND mean the install is gone or the app was
            # uninstalled; INVALID_ARGUMENT on the token means it is malformed.
            if code in (
                "UNREGISTERED",
                "NOT_FOUND",
                "INVALID_ARGUMENT",
                "SENDER_ID_MISMATCH",
            ):
                dead.append(chunk[idx])
            else:
                logger.warning("FCM send error for one token: %s", exc)

    _prune_dead_tokens(dead)
