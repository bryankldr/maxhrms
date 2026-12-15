from django.template.loader import render_to_string
from django.utils.translation import gettext_lazy as _

from base.forms import ModelForm

from .models import GeoFencing


class GeoFencingSetupForm(ModelForm):
    verbose_name = _("Geofence Configuration")

    class Meta:
        model = GeoFencing
        exclude = ["company_id"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        company = getattr(self.instance, "company_id", None)
        if company is None and self.instance.pk:
            company = self.instance.company_id
        from base.models import Branch

        if company is not None:
            self.fields["branch"].queryset = Branch.objects.filter(
                company_id=company
            )
        else:
            self.fields["branch"].queryset = Branch.objects.none()
        # The model field has no verbose_name, so the auto label "Unrestricted
        # out" never matches a translation; reuse the table header's msgid.
        self.fields["unrestricted_out"].label = _("Unrestricted checkout")
        # Render order: branch first, then the fence geometry, toggles last.
        order = [
            "branch",
            "name",
            "latitude",
            "longitude",
            "radius_in_meters",
            "start",
            "unrestricted_out",
        ]
        self.fields = {
            key: self.fields[key] for key in order if key in self.fields
        }
