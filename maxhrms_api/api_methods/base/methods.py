from collections import Counter

from django.db.models import Q
from django.http import QueryDict
from rest_framework.pagination import PageNumberPagination

from employee.models import EmployeeWorkInformation


def get_filter_url(current_url, request):
    url_parts = current_url.split("?")
    base_url = request.path
    query_params = QueryDict(url_parts[1], mutable=True)
    query_params.pop("groupby_field", None)
    return base_url + "?" + query_params.urlencode()


def groupby_queryset(request, url, field_name, queryset):
    queryset_with_counts = queryset.values(field_name)

    counts = Counter(item[field_name] for item in queryset_with_counts)

    result_list = []
    for i in counts:
        result_list.append({field_name: i, "count": counts[i]})

    counts_and_objects = []
    url = get_filter_url(url, request)
    for item in result_list:
        count = item["count"]
        related_fields = field_name.split("__")
        if item[field_name]:
            related_obj = queryset.filter(**{field_name: item[field_name]}).first()
            for field in related_fields:
                related_obj = getattr(related_obj, field)
            counts_and_objects.append(
                {
                    "count": count,
                    "name": str(related_obj),
                    "filter_url": f"{url}&{field_name}={item[field_name]}",
                }
            )
    pagination = PageNumberPagination()
    page = pagination.paginate_queryset(counts_and_objects, request)
    return pagination.get_paginated_response(page)


def permission_based_queryset(user, perm, queryset, user_obj=None):
    # Handle AnonymousUser during schema generation
    if not user.is_authenticated:
        return queryset.none()

    if user.has_perm(perm):
        return queryset

    employee = user.employee_get

    # Every narrowing branch below filters on employee_id, but 30 of the
    # models routed through this helper have no such field -- LinkedInAccount,
    # Recruitment, Objective, Project and the onboarding/offboarding stage
    # and task models among them. Those filters raise FieldError, so a user
    # *without* the permission got a 500 instead of a restricted list. There
    # is no per-employee predicate to apply on such a model, and returning
    # the unfiltered queryset would hand a permissionless caller everything,
    # so the correct answer is an empty queryset.
    if not any(f.name == "employee_id" for f in queryset.model._meta.fields):
        return queryset.none()

    is_manager = EmployeeWorkInformation.objects.filter(
        reporting_manager_id=employee
    ).exists()
    if is_manager:
        if user_obj:
            return queryset.filter(
                Q(employee_id=employee)
                | Q(employee_id__employee_work_info__reporting_manager_id=employee)
            )
        manager_filter = Q(employee_id=employee)
        subordinates_filter = Q(
            employee_id__employee_work_info__reporting_manager_id=employee
        )
        merged_filter = manager_filter | subordinates_filter
        merged_queryset = queryset.filter(merged_filter)
        return merged_queryset

    return queryset.filter(employee_id=employee)


def pending_overtime_queryset(user):
    """
    Attendance rows whose overtime still awaits the user's approval.

    One definition shared by the pending-OT list endpoint and the mobile
    approvals badge so the two can never disagree: at/above the configured
    minimum overtime, unapproved, inside the company's default expiry
    window (Settings > System Preferences > Default Umum), on the user's
    reporting line, and visible under ``attendance.view_attendance``.
    """
    from datetime import timedelta

    from django.utils import timezone

    from attendance.methods.utils import strtime_seconds
    from attendance.models import (
        Attendance,
        AttendanceValidationCondition,
    )
    from base.models import AnnouncementExpire

    condition = AttendanceValidationCondition.objects.first()
    min_ot = (
        strtime_seconds(condition.minimum_overtime_to_approve)
        if condition is not None
        else strtime_seconds("00:30")
    )

    expire_days = 30
    company = None
    try:
        company = user.employee_get.get_company()
        row = (
            AnnouncementExpire.objects.filter(company_id=company).first()
            or AnnouncementExpire.objects.filter(company_id__isnull=True).first()
        )
        if row is not None and row.days:
            expire_days = row.days
    except Exception:
        pass

    cutoff = timezone.now().date() - timedelta(days=expire_days)
    common_filters = dict(
        overtime_second__gte=min_ot,
        attendance_overtime_approve=False,
        attendance_overtime_rejected=False,
        attendance_date__gte=cutoff,
    )
    queryset = Attendance.objects.filter(
        **common_filters,
        employee_id__employee_work_info__reporting_manager_id__employee_user_id=user,
    )
    # Overtime whose owner has no reachable manager still needs an approver:
    # surface it to superusers so it never sits invisible (mirrors the
    # notification fallback in Attendance.save()). Superusers with a
    # resolved company are scoped to it; those without one see all orphans.
    if getattr(user, "is_superuser", False):
        no_reachable_manager = (
            Q(
                employee_id__employee_work_info__reporting_manager_id__isnull=True
            )
            | Q(
                employee_id__employee_work_info__reporting_manager_id__employee_user_id__isnull=True
            )
        )
        orphan_filters = dict(common_filters)
        if company is not None:
            orphan_filters[
                "employee_id__employee_work_info__company_id"
            ] = company
        queryset = queryset | Attendance.objects.filter(
            no_reachable_manager, **orphan_filters
        )
    return permission_based_queryset(
        user, "attendance.view_attendance", queryset, user_obj=True
    )


def reject_reason_from(request):
    """
    The optional ``reason`` a reject call carries, trimmed, or None.

    Reject endpoints took no reason at all, so an employee learned only that
    a request was rejected, never why. Optional, so existing clients that
    send no body keep working unchanged.
    """
    reason = request.data.get("reason") if hasattr(request, "data") else None
    if not isinstance(reason, str):
        return None
    reason = reason.strip()
    return reason[:1000] or None
