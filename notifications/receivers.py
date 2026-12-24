"""
Push fan-out: every ``notify.send()`` also reaches registered mobile devices.

This hooks the same ``notify`` signal the WhatsApp integration uses, so every
notification type the product already emits -- leave requests, approvals,
rejections, announcements, everything -- is pushed without per-feature code.

The receiver only normalises recipients and builds the payload; the actual
FCM call runs on a daemon thread (same pattern as the WhatsApp receiver) so a
slow Google endpoint can never stall the request that triggered the event.
"""

import logging
import re
import threading

from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.db import close_old_connections
from django.db.models import QuerySet
from django.dispatch import receiver
from django.utils import translation

from .fcm import send_push_to_users
from .models import translate_notification_params
from .signals import notify

logger = logging.getLogger(__name__)

User = get_user_model()

_APP_NAME = "MAX HRMS"

# Web paths are meaningless inside the app; map them onto mobile routes.
# Ordered rules — first match wins. Paths are the *resolved* values that
# reverse() produces at call time (e.g. /leave/request-view/?id=12).
# Anything unrecognised lands on /home, matching the app's own deep-link
# normaliser.
_MOBILE_ROUTE_RULES = (
    # Leave requests the user filed or must action.
    (re.compile(r"/leave/(request-view|user-request-view)", re.I), "/requests"),
    # Leave quota allocation has its own screen under the Time tab.
    (re.compile(r"/leave/leave-allocation-request-view", re.I), "/time/leave/allocation"),
    (re.compile(r"/leave/", re.I), "/requests"),
    # Attendance correction requests live under Time > correction.
    (re.compile(r"/attendance/request-attendance-view", re.I), "/time/correction"),
    (re.compile(r"/attendance/", re.I), "/time"),
    # Request-style modules each have a dedicated screen under Requests.
    (re.compile(r"/helpdesk/", re.I), "/requests/helpdesk"),
    (re.compile(r"/payroll/view-reimbursement", re.I), "/requests/reimburse"),
    (re.compile(r"/asset/", re.I), "/requests/asset"),
    (re.compile(r"/employee/work-type-request", re.I), "/requests"),
    # Shift (and other employee-module) requests list lives at
    # /employee/requests/ — must precede the generic /employee/ rule.
    (re.compile(r"/employee/requests", re.I), "/requests"),
    # Payslip detail exists as /requests/payslips/<id> — reuse the numeric
    # id when the web path carries one (?id= or a trailing /<id>/).
    (re.compile(r"/payroll/.*payslip", re.I), "__payslip__"),
    (re.compile(r"/employee/", re.I), "/me"),
)


# Paths whose notifications can require an approval decision. When the verb
# says the recipient must act (validate/approve), these land on the mobile
# approvals inbox (/team/approvals) instead of the requester's own screens.
_APPROVER_PATH = re.compile(
    r"/leave/|/attendance/request|/employee/(work-type-request|shift-request|requests)"
    r"|/asset/|/payroll/.*(request|reimburs)|/attendance/",
    re.I,
)

# Verbs that mean "this notification is asking YOU to decide" — matched in
# both the English msgid and the Indonesian rendering. The Indonesian side
# must keep the "untuk" context: bare "disetujui"/"persetujuan" also appear
# in requester-facing verbs ("...telah disetujui" = your request was
# approved), which must NOT route to the approvals inbox.
_APPROVER_VERB = re.compile(
    r"to validate|to approve|created for|updated for|requested to cancel"
    r"|request for .{1,60} is created|requested revalidation"
    r"|pending your approval"
    r"|untuk divalidasi|untuk disetujui|dibuat untuk|diperbarui untuk"
    r"|meminta pembatalan|menunggu persetujuan",
    re.I,
)


def _extract_id(redirect):
    """Pull a numeric record id from ?id=12 or a trailing /12/ path segment."""
    if not redirect:
        return None
    text = str(redirect)
    match = re.search(r"[?&]id=(\d+)", text) or re.search(r"/(\d+)/?$", text.split("?", 1)[0])
    return match.group(1) if match else None


def _mobile_route(redirect, verb=None):
    if not redirect:
        return "/home"
    path = str(redirect).split("?", 1)[0]
    is_approver = bool(verb) and bool(_APPROVER_VERB.search(str(verb)))
    for pattern, route in _MOBILE_ROUTE_RULES:
        if not pattern.search(path):
            continue
        if route == "__payslip__":
            payslip_id = _extract_id(redirect)
            route = f"/requests/payslips/{payslip_id}" if payslip_id else "/requests/payslips"
        # An approver-facing request notification belongs in the approvals
        # inbox, not on the requester's own request list.
        if is_approver and _APPROVER_PATH.search(path):
            return "/team/approvals"
        return route
    return "/home"


def _as_user(obj):
    """Best-effort conversion of a notify recipient into auth users."""
    if obj is None:
        return []
    if isinstance(obj, User):
        return [obj]
    if isinstance(obj, Group):
        return list(obj.user_set.all())
    # Bare pk: several call sites pass employee_user_id, which resolves to
    # the raw user id rather than the User instance.
    if isinstance(obj, int):
        try:
            return list(User.objects.filter(pk=obj))
        except Exception:
            return []
    # Employee rows carry the login on employee_user_id; it may be the User
    # object or the raw pk depending on which side of the FK was touched.
    user_id = getattr(obj, "employee_user_id", None)
    if user_id is not None:
        if isinstance(user_id, User):
            return [user_id]
        try:
            return list(User.objects.filter(pk=user_id))
        except Exception:
            return []
    if isinstance(obj, (QuerySet, list, tuple, set)):
        users = []
        for item in obj:
            users.extend(_as_user(item))
        return users
    return []


def _push_task(users, title, body, data):
    try:
        close_old_connections()
        send_push_to_users(users, title, body, data=data)
    except Exception:
        logger.exception("FCM push task failed")
    finally:
        close_old_connections()


@receiver(notify, dispatch_uid="notifications.fcm.push")
def send_push_on_notify(
    sender,
    recipient,
    verb,
    verb_params=None,
    redirect=None,
    description=None,
    **kwargs,
):
    """
    Mirror every notification into FCM. Runs for all recipients at once so a
    broadcast costs one multicast call, not one per user.
    """
    try:
        users = _as_user(recipient)
        if not users:
            return

        # Render in the deployment's default language (Indonesian for MAX
        # HRMS), not the request locale: a manager browsing the web in
        # English must still push Indonesian text to the mobile app, whose
        # UI is pinned to 'id' anyway. verb is the English msgid stored by
        # notify_handler, so it must go through gettext — str() alone would
        # just return the untranslated English.
        with translation.override(settings.LANGUAGE_CODE):
            text = translation.gettext(str(verb))
            params = translate_notification_params(verb_params)
            if params:
                try:
                    text = text % params
                except (TypeError, ValueError):
                    pass

        body = text
        if description:
            extra = str(description).strip()
            if extra and extra != text:
                body = f"{text}\n{extra}"

        data = {"route": _mobile_route(redirect, verb=verb)}
        thread = threading.Thread(
            target=_push_task,
            args=(users, _APP_NAME, body, data),
            daemon=True,
        )
        thread.start()
    except Exception:
        logger.exception("FCM notify receiver failed")
