"""
Screen-shaped aggregates for the mobile client.

Everything else in this API is resource-shaped, and rightly so. The home
screen is the exception: it renders punch state, today's hours, a role band,
who is on leave, the latest announcement and an unread badge, which came to
eight or more round trips on a cold start over a mobile network. The previous
Flutter app made fourteen.

Deliberately narrow. This returns exactly what the home screen draws and
nothing else -- it is a view of existing data, not a second API. Resist
growing it into a general-purpose "give me everything" endpoint; if another
screen needs an aggregate, it gets its own, so each one stays readable and
cheap.
"""

from datetime import date, datetime, timedelta

from django.apps import apps
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from attendance.models import Attendance, AttendanceActivity, AttendanceLateComeEarlyOut
from employee.models import EmployeeWorkInformation
from maxhrms_api.api_methods.base.announcements import announcements_for
from maxhrms_api.api_methods.base.capabilities import build_capabilities


def _format_seconds(seconds):
    seconds = max(int(seconds or 0), 0)
    return f"{seconds // 3600:02}:{(seconds % 3600) // 60:02}:{seconds % 60:02}"


def _todays_activities(employee):
    return list(
        AttendanceActivity.objects.filter(
            employee_id=employee, attendance_date=date.today()
        ).order_by("in_datetime")
    )


def _moment(day, moment):
    """
    Rebuild a datetime from the date+time pair rather than reading the
    nullable DateTimeField beside it.

    AttendanceActivity carries two parallel representations: clock_in_date +
    clock_in (always written) and in_datetime (nullable, written by a
    different path), and the same on the way out. A row can therefore carry a
    clock_out with no out_datetime, which is what demo and imported data look
    like. attendance.methods.utils.activity_datetime rebuilds from the pairs
    for this reason; it is not reused here because it insists on both ends of
    an activity and the last one of a day is usually still open.
    """
    return datetime.combine(day, moment) if day and moment else None


def _break_seconds(activities):
    """
    Time between clocking out and clocking back in again today.

    Not a stored field -- Attendance records at_work_second and
    overtime_second but no break total -- so it is derived from the gaps
    between consecutive activity pairs. Computed here rather than in the
    client so every caller agrees on the number.
    """
    total = 0
    for previous, nxt in zip(activities, activities[1:]):
        left = _moment(previous.clock_out_date, previous.clock_out)
        right = _moment(nxt.clock_in_date, nxt.clock_in)
        if left and right:
            gap = (right - left).total_seconds()
            if gap > 0:
                total += gap
    return int(total)


def _punch_block(employee, activities):
    open_activity = next((a for a in activities if not a.clock_out), None)
    first = activities[0] if activities else None
    return {
        "is_clocked_in": open_activity is not None,
        "clock_in_time": first.clock_in.strftime("%H:%M") if first else None,
        "last_activity_at": (
            _moment(open_activity.clock_in_date, open_activity.clock_in).isoformat()
            if open_activity
            and _moment(open_activity.clock_in_date, open_activity.clock_in)
            else None
        ),
    }


def _geofence_block(employee):
    """Config only. The client sends coordinates and the punch endpoint rules."""
    from geofencing.models import GeoFencing

    company = employee.get_company()
    fences = GeoFencing.enabled_fences_for_company(company) if company else []
    if not fences:
        return {"enabled": False}
    first = fences[0]

    # The employee's assigned branches (primary + additional) mark which
    # fences are "home" sites; every fence still applies to the punch.
    home_branch_ids = set()
    work_info = getattr(employee, "employee_work_info", None)
    if work_info is not None:
        if work_info.branch_id_id:
            home_branch_ids.add(work_info.branch_id_id)
        home_branch_ids.update(work_info.additional_branches.values_list("id", flat=True))

    def _site(f):
        return {
            "name": (f.branch.name if f.branch else None) or f.name or "Workplace",
            "latitude": f.latitude,
            "longitude": f.longitude,
            "radius_in_meters": f.radius_in_meters,
            "unrestricted_out": f.unrestricted_out,
            "is_home": f.branch_id in home_branch_ids if f.branch_id else False,
        }

    return {
        "enabled": True,
        "location_required": True,
        "geofences": [_site(f) for f in fences],
        # legacy single-fence keys for older clients
        "latitude": first.latitude,
        "longitude": first.longitude,
        "radius_in_meters": first.radius_in_meters,
    }


def _on_leave_today(employee):
    if not apps.is_installed("leave"):
        return []
    LeaveRequest = apps.get_model("leave", "LeaveRequest")
    today = date.today()
    requests = (
        LeaveRequest.objects.filter(
            status__in=["approved", "cancel_requested"],
            start_date__lte=today,
            end_date__gte=today,
        )
        .select_related("employee_id")
        .exclude(employee_id=employee)[:10]
    )
    return [
        {
            "id": leave.employee_id.id,
            "name": leave.employee_id.get_full_name(),
            "leave_type": getattr(leave.leave_type_id, "leave_type", None),
        }
        for leave in requests
        if leave.employee_id
    ]


def _latest_announcement(employee):
    """
    The newest announcement this employee is actually an audience for.

    Announcements carry targeting (``employees``, ``department``,
    ``job_position``, or the denormalised ``filtered_employees``) and an
    ``expire_date``. Taking ``objects.order_by("-created_at").first()`` ignores
    both, so the home screen served a department-targeted or long-expired
    announcement to everyone in the company. The manager scopes by company, so
    this was never cross-tenant -- but "everyone in the company" is not the
    audience the author chose.
    """
    announcement = announcements_for(employee).order_by("-created_at").first()
    if not announcement:
        return None
    return {
        "id": announcement.id,
        "title": announcement.title,
        "created_at": announcement.created_at.isoformat(),
    }


def _unread_notification_count(user):
    return user.notifications.unread().count()


def _pending_approvals(request):
    """
    What is waiting on this caller to decide, by kind.

    Built from the same scoping the list endpoints use, so the count matches
    what a client sees when it opens those lists. The caller's own requests
    are excluded: every list includes them, and no one approves their own.
    Kinds with no manager path (reimbursements need the payroll permission)
    count only for callers who could act on them.
    """
    from base.methods import filtersubordinates
    from base.models import ShiftRequest, WorkTypeRequest
    from maxhrms_api.api_methods.base.methods import (
        pending_overtime_queryset,
        permission_based_queryset,
    )

    employee = request.user.employee_get
    by_kind = {}

    if apps.is_installed("leave"):
        from leave.methods import filter_conditional_leave_request

        LeaveRequest = apps.get_model("leave", "LeaveRequest")
        LeaveAllocationRequest = apps.get_model("leave", "LeaveAllocationRequest")
        leave = filtersubordinates(
            request, LeaveRequest.objects.all(), "leave.view_leaverequest"
        ) | filter_conditional_leave_request(request)
        by_kind["leave"] = (
            leave.filter(status="requested")
            .exclude(employee_id=employee)
            .distinct()
            .count()
        )
        by_kind["allocation"] = (
            filtersubordinates(
                request,
                LeaveAllocationRequest.objects.all(),
                "leave.view_leaveallocationrequest",
            )
            .filter(status="requested")
            .exclude(employee_id=employee)
            .count()
        )

    by_kind["attendance"] = (
        filtersubordinates(
            request=request,
            perm="attendance.view_attendance",
            queryset=Attendance.objects.filter(is_validate_request=True),
        )
        .exclude(employee_id=employee)
        .count()
    )

    # Same scoping as OvertimePendingView so the badge matches the list.
    by_kind["overtime"] = (
        pending_overtime_queryset(request.user)
        .exclude(employee_id=employee)
        .count()
    )

    for kind, model, perm in (
        ("shift", ShiftRequest, "base.view_shiftrequest"),
        ("work_type", WorkTypeRequest, "base.view_worktyperequest"),
    ):
        by_kind[kind] = (
            permission_based_queryset(
                request.user, perm, model.objects.all(), user_obj=True
            )
            .filter(approved=False, canceled=False)
            .exclude(employee_id=employee)
            .count()
        )

    if apps.is_installed("payroll") and request.user.has_perm(
        "payroll.change_reimbursement"
    ):
        Reimbursement = apps.get_model("payroll", "Reimbursement")
        by_kind["reimbursement"] = (
            Reimbursement.objects.filter(status="requested")
            .exclude(employee_id=employee)
            .count()
        )

    return {"total": sum(by_kind.values()), "by_kind": by_kind}


class MobileHomeAPIView(APIView):
    """Everything the home screen draws, in one request."""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        employee = request.user.employee_get
        activities = _todays_activities(employee)

        attendance_today = Attendance.objects.filter(
            employee_id=employee, attendance_date=date.today()
        ).first()
        worked_seconds = employee.get_forecasted_at_work().get(
            "forecasted_at_work_seconds", 0
        )

        work_info = getattr(employee, "employee_work_info", None)
        branch_names = []
        if work_info is not None:
            if work_info.branch_id_id:
                branch_names.append(work_info.branch_id.name)
            branch_names.extend(
                work_info.additional_branches.values_list("name", flat=True)
            )

        return Response(
            {
                "employee": {
                    "id": employee.id,
                    "name": employee.get_full_name(),
                    "avatar": employee.get_avatar(),
                    "branch_name": (
                        work_info.branch_id.name if work_info and work_info.branch_id_id else None
                    ),
                    "additional_branch_names": [
                        n for n in branch_names[1:] if n
                    ],
                },
                "capabilities": build_capabilities(request.user),
                "punch": _punch_block(employee, activities),
                "geofence": _geofence_block(employee),
                "today": {
                    "worked": _format_seconds(worked_seconds),
                    "break": _format_seconds(_break_seconds(activities)),
                    "overtime": _format_seconds(
                        attendance_today.overtime_second if attendance_today else 0
                    ),
                },
                "on_leave_today": _on_leave_today(employee),
                "announcement": _latest_announcement(employee),
                "unread_notifications": _unread_notification_count(request.user),
                "pending_approvals": _pending_approvals(request),
            },
            status=200,
        )


class MobileTeamAPIView(APIView):
    """
    Screen-shaped aggregate for the manager "Team" screen.

    The client previously assembled this from four resource endpoints
    (work-information, directory, attendance, leave) and only showed
    present/on-leave/not-in plus a raw clock-in time. Managers also need the
    exceptions -- late arrival, early departure, overtime -- which live in
    AttendanceLateComeEarlyOut and Attendance.overtime_second, neither of
    which the attendance list serializer exposes. This returns exactly what
    the screen draws, computed once server-side so the flags agree with
    Horilla's own late/early records rather than a client re-derivation.

    State rule mirrors the old client build: a clock-in wins over leave
    (someone in on a leave day is, for today, in).
    """

    permission_classes = [IsAuthenticated]

    _STATE_ORDER = {"checked_in": 0, "on_leave": 1, "not_in": 2}

    def get(self, request):
        employee = getattr(request.user, "employee_get", None)
        if employee is None:
            return Response({"members": [], "week": []}, status=200)

        today = date.today()
        monday = today - timedelta(days=today.weekday())
        week_end = monday + timedelta(days=6)

        # Direct reports: work-info rows whose reporting manager is me.
        reports = list(
            EmployeeWorkInformation.objects.filter(
                reporting_manager_id=employee
            ).select_related("employee_id", "job_position_id")
        )
        report_ids = {wi.employee_id_id for wi in reports if wi.employee_id_id}
        if not report_ids:
            return Response({"members": [], "week": []}, status=200)

        wi_by_emp = {wi.employee_id_id: wi for wi in reports}

        # Today's attendance per report.
        attendances = {
            a.employee_id_id: a
            for a in Attendance.objects.filter(
                employee_id__in=report_ids, attendance_date=today
            )
        }

        # Late / early-out flags for today's attendances (Horilla's records).
        flags_by_attendance = {}
        att_ids = [a.id for a in attendances.values()]
        if att_ids:
            for rec in AttendanceLateComeEarlyOut.objects.filter(
                attendance_id__in=att_ids
            ).values("attendance_id", "type"):
                flags_by_attendance.setdefault(rec["attendance_id"], set()).add(
                    rec["type"]
                )

        # Approved leave overlapping this week (Mon-Sun) for the reports.
        leaves = []
        if apps.is_installed("leave"):
            LeaveRequest = apps.get_model("leave", "LeaveRequest")
            for lr in (
                LeaveRequest.objects.filter(
                    status__in=["approved", "cancel_requested"],
                    start_date__lte=week_end,
                    end_date__gte=monday,
                    employee_id__in=report_ids,
                )
                .select_related("employee_id", "leave_type_id")[:300]
            ):
                emp = lr.employee_id
                if emp is None:
                    continue
                leaves.append(
                    {
                        "employee_id": emp.id,
                        "name": emp.get_full_name(),
                        "start": lr.start_date,
                        "end": lr.end_date,
                        "type": getattr(lr.leave_type_id, "leave_type", None),
                    }
                )

        def _covers(leave, day):
            return leave["start"] <= day <= leave["end"]

        members = []
        for emp_id in report_ids:
            wi = wi_by_emp.get(emp_id)
            emp = wi.employee_id if wi else None
            att = attendances.get(emp_id)

            clock_in = (
                att.attendance_clock_in.strftime("%H:%M")
                if att and att.attendance_clock_in
                else None
            )
            flags = flags_by_attendance.get(att.id, set()) if att else set()
            overtime_seconds = (att.overtime_second or 0) if att else 0

            leave_today = next(
                (
                    l
                    for l in leaves
                    if l["employee_id"] == emp_id and _covers(l, today)
                ),
                None,
            )

            if clock_in:
                state = "checked_in"
            elif leave_today:
                state = "on_leave"
            else:
                state = "not_in"

            members.append(
                {
                    "id": emp_id,
                    "name": emp.get_full_name() if emp else "",
                    "job_position": (
                        getattr(wi.job_position_id, "job_position", None)
                        if wi
                        else None
                    ),
                    "state": state,
                    "clock_in": clock_in,
                    "leave_type": leave_today["type"] if leave_today else None,
                    "is_late": "late_come" in flags,
                    "is_early_out": "early_out" in flags,
                    "overtime_seconds": overtime_seconds,
                }
            )

        members.sort(
            key=lambda m: (self._STATE_ORDER[m["state"]], m["name"])
        )

        # Monday-Friday clash strip: names off each weekday.
        week = []
        for i in range(5):
            day = monday + timedelta(days=i)
            off = sorted(
                {
                    l["name"].split(" ")[0]
                    for l in leaves
                    if l["employee_id"] in report_ids and _covers(l, day)
                }
            )
            week.append({"date": day.isoformat(), "off": off})

        return Response({"members": members, "week": week}, status=200)
