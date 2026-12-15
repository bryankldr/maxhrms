from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q
from django.utils.translation import gettext_lazy as _
from geopy.distance import geodesic
from geopy.geocoders import Nominatim


class GeoFencing(models.Model):
    name = models.CharField(max_length=100, blank=True)
    latitude = models.FloatField()
    longitude = models.FloatField()
    radius_in_meters = models.IntegerField()
    company_id = models.ForeignKey(
        "base.Company",
        related_name="geo_fences",
        on_delete=models.CASCADE,
        blank=True,
        null=True,
    )
    start = models.BooleanField(default=False)
    unrestricted_out = models.BooleanField(default=False)
    branch = models.ForeignKey(
        "base.Branch",
        related_name="geofences",
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        verbose_name=_("Branch"),
    )

    def __str__(self):
        if self.branch_id:
            return self.branch.name
        return self.name or str(self.pk)

    @classmethod
    def fences_for_company(cls, company):
        """
        All fences applying to ``company``: its own set when it has any, else the
        global fence (``company_id IS NULL``), else an empty list. A company's own
        fences override the global ones entirely - including fences switched off
        (``start=False``), which turn geofencing off for that company.
        """
        if company is not None:
            fences = list(cls.objects.filter(company_id=company))
            if fences:
                return fences
        global_fence = cls.objects.filter(company_id__isnull=True).first()
        return [global_fence] if global_fence else []

    @classmethod
    def for_company(cls, company):
        """First applicable fence - kept for legacy single-fence callers."""
        fences = cls.fences_for_company(company)
        return fences[0] if fences else None

    @classmethod
    def enabled_fences_for_company(cls, company):
        return [f for f in cls.fences_for_company(company) if f.start]

    @classmethod
    def punch_fences(cls, company, clocking_in=True):
        """
        Enabled fences that restrict this punch. For check-out, fences marked
        ``unrestricted_out`` do not restrict; when every enabled fence is
        unrestricted the checkout is not checked at all.
        """
        fences = cls.enabled_fences_for_company(company)
        if not clocking_in:
            fences = [f for f in fences if not f.unrestricted_out]
        return fences

    @classmethod
    def matching_fence(cls, fences, latitude, longitude):
        """The fence containing the point, or None when outside all of them."""
        for fence in fences:
            distance = geodesic(
                (fence.latitude, fence.longitude), (latitude, longitude)
            ).meters
            if distance <= fence.radius_in_meters:
                return fence
        return None

    @staticmethod
    def point_within_any(fences, latitude, longitude):
        """True when the point is inside at least one fence's radius."""
        return GeoFencing.matching_fence(fences, latitude, longitude) is not None

    def clean(self):
        if self.company_id is None:
            qs = GeoFencing.objects.filter(company_id__isnull=True)
            if self.pk:
                qs = qs.exclude(pk=self.pk)
            if qs.exists():
                raise ValidationError(
                    _("Only one GeoFencing can have a null company_id.")
                )

        geolocator = Nominatim(user_agent="geo_checker_unique")
        try:
            location = geolocator.reverse(
                (self.latitude, self.longitude), exactly_one=True
            )
            if not location:
                raise ValidationError(_("Invalid location coordinates."))
        except Exception as e:
            raise ValidationError(f"Geolocation error: {e}")

        return super().clean()

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["company_id"],
                name="unique_global_geofencing",
                condition=Q(company_id=None),
            )
        ]
