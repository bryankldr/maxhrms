from django.contrib import messages
from django.contrib.auth.decorators import permission_required
from django.http import HttpResponse, QueryDict
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.decorators import method_decorator
from django.utils.translation import gettext_lazy as _
from rest_framework import serializers, status
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from base.models import Company
from geofencing.forms import GeoFencingSetupForm
from horilla.decorators import login_required

from .models import GeoFencing
from .serializers import EmployeeLocationSerializer, GeoFencingSetupSerializer


class GeoFencingSetupGetPostAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(
        permission_required("geofencing.view_geofencing", raise_exception=True),
        name="dispatch",
    )
    def get(self, request):
        company = request.user.employee_get.get_company()
        if company is None:
            fences = GeoFencing.objects.filter(company_id__isnull=True)
        else:
            fences = GeoFencing.objects.filter(company_id=company)
        serializer = GeoFencingSetupSerializer(fences, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @method_decorator(
        permission_required("geofencing.add_geofencing", raise_exception=True),
        name="dispatch",
    )
    def post(self, request):
        data = request.data
        if not request.user.is_superuser:
            if isinstance(data, QueryDict):
                data = data.dict()
            company = request.user.employee_get.get_company()
            if company:
                data["company_id"] = company.id
        serializer = GeoFencingSetupSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GeoFencingSetupPutDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_location(self, pk):
        try:
            return GeoFencing.objects.get(pk=pk)
        except Exception as e:
            raise serializers.ValidationError(e)

    @method_decorator(
        permission_required("geofencing.change_geofencing", raise_exception=True),
        name="dispatch",
    )
    def put(self, request, pk):
        location = self.get_location(pk)
        company = request.user.employee_get.get_company()
        if request.user.is_superuser or company == location.company_id:
            serializer = GeoFencingSetupSerializer(
                location, data=request.data, partial=True
            )
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        raise serializers.ValidationError(_("Access Denied.."))

    @method_decorator(
        permission_required("geofencing.delete_geofencing", raise_exception=True),
        name="dispatch",
    )
    def delete(self, request, pk):
        location = self.get_location(pk)
        company = request.user.employee_get.get_company()
        if request.user.is_superuser or company == location.company_id:
            location.delete()
            return Response(
                {"message": "GeoFencing location deleted successfully"},
                status=status.HTTP_200_OK,
            )
        raise serializers.ValidationError(_("Access Denied.."))


class GeoFencingEmployeeLocationCheckAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_company(self, request):
        try:
            company = request.user.employee_get.get_company()
            return company
        except Exception as e:
            raise serializers.ValidationError(e)

    def get_company_locations(self, request):
        """Every fence applying to the employee's company (own set, else global)."""
        company = self.get_company(request)
        fences = GeoFencing.fences_for_company(company)
        if not fences:
            raise serializers.ValidationError(_("No geofencing is configured."))
        return fences

    def post(self, request, clocking_in=True):
        serializer = EmployeeLocationSerializer(data=request.data)
        fences = [
            f for f in self.get_company_locations(request) if f.start
        ]
        if not clocking_in:
            fences = [f for f in fences if not f.unrestricted_out]
        if not fences:
            raise serializers.ValidationError(_("Geofencing is not yet started.."))
        if serializer.is_valid():
            employee_location = (
                serializer.validated_data["latitude"],
                serializer.validated_data["longitude"],
            )
            if GeoFencing.point_within_any(fences, *employee_location):
                return Response(
                    {"message": _("Inside the geofence")},
                    status=status.HTTP_200_OK,
                )
            return Response(
                {"message": _("Outside the geofence")},
                status=status.HTTP_400_BAD_REQUEST,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GeoFencingSetUpPermissionCheck(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(
        permission_required("geofencing.view_geofencing", raise_exception=True),
        name="dispatch",
    )
    def get(self, request):
        return Response(status=200)


def get_company(request):
    try:
        selected_company = request.session.get("selected_company")
        if selected_company == "all":
            return None
        company = Company.objects.get(id=selected_company)
        return company
    except Exception as e:
        raise serializers.ValidationError(e)


@login_required
@permission_required("geofencing.add_localbackup")
def geo_location_config(request):
    """
    Manage the geofences of the selected company - several are allowed, one per
    branch - or the single global fence when "all companies" is selected. Every
    POST adds a new fence; ``delete_fence=<pk>`` removes one. The instance is
    given its company *before* the form is validated: the model's clean() allows
    only one fence without a company, so validating a company's new fence while
    its company was still empty was rejected ("Not valid") as soon as a global
    fence existed.
    """
    try:
        company = get_company(request)
    except serializers.ValidationError:
        messages.error(request, _("Select a company first."))
        return render(request, "geo_config.html", {"form": GeoFencingSetupForm()})
    fences = GeoFencing.objects.filter(company_id=company).order_by("name", "id")
    edit_id = request.GET.get("edit") or request.POST.get("fence_id")
    fragment = request.GET.get("fragment") or request.POST.get("fragment")
    instance = None
    if edit_id:
        instance = get_object_or_404(
            GeoFencing.objects.filter(company_id=company), pk=edit_id
        )
    elif company is None:
        # the global scope holds at most one fence: edit it in place
        instance = fences.first()
    if request.method == "POST":
        delete_pk = request.POST.get("delete_fence")
        if delete_pk:
            fence = get_object_or_404(GeoFencing, pk=delete_pk)
            if fence.company_id == company or (
                company is None and fence.company_id is None
            ):
                fence.delete()
                messages.success(request, _("Geofence deleted."))
            else:
                messages.error(request, _("Access Denied.."))
            return redirect(request.path)
        if instance is None:
            # company_id must be set BEFORE validation: clean() treats a
            # company-less fence as the (single) global one
            instance = GeoFencing(company_id=company)
        form = GeoFencingSetupForm(request.POST, instance=instance)
        if form.is_valid():
            fence = form.save(commit=False)
            fence.company_id = company
            fence.save()
            messages.success(request, _("Geofencing config created successfully."))
            if fragment == "form":
                # Modal form: 204 tells htmx to swap nothing; the after-request
                # handler closes the modal and reloads the fence list.
                return HttpResponse(status=204)
            return redirect(request.path)
        if fragment == "form":
            # Re-render the modal form so field errors stay visible.
            return render(request, "geo_form.html", {"form": form})
        messages.info(request, _("Not valid"))
    else:
        # A new fence still needs its company on the instance: the form scopes
        # the branch dropdown by it, and an empty instance would show no branches.
        form = GeoFencingSetupForm(
            instance=instance
            if instance is not None
            else GeoFencing(company_id=company)
        )
        if fragment == "form":
            return render(request, "geo_form.html", {"form": form})
    return render(
        request,
        "geo_config.html",
        {"form": form, "fences": fences, "company": company},
    )
