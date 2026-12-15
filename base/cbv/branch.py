"""
this page is handling the cbv methods for branch in settings
"""

from typing import Any

from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import render
from django.urls import reverse
from django.utils.decorators import method_decorator
from django.utils.translation import gettext_lazy as _

from base.filters import BranchFilter
from base.forms import BranchForm
from base.models import Branch
from horilla_views.cbv_methods import login_required, permission_required
from horilla_views.forms import DynamicBulkUpdateForm
from horilla_views.generic.cbv.views import (
    HorillaFormView,
    HorillaListView,
    HorillaNavView,
)


@method_decorator(login_required, name="dispatch")
@method_decorator(permission_required(perm="base.view_branch"), name="dispatch")
class BranchListView(HorillaListView):
    """
    list view for branch in settings
    """

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.search_url = reverse("branch-list")
        self.actions = []
        if self.request.user.has_perm("base.change_branch"):
            self.actions.append(
                {
                    "action": _("Edit"),
                    "icon": "create-outline",
                    "attrs": """
                        class="oh-btn oh-btn--light-bkg oh-btn--sq-sm"
                        hx-get='{get_update_url}?instance_ids={ordered_ids}'
									hx-target="#genericModalBody"
									data-toggle="oh-modal-toggle"
									data-target="#genericModal"
                      """,
                }
            )
        if self.request.user.has_perm("base.delete_branch"):
            self.actions.append(
                {
                    "action": _("Delete"),
                    "icon": "trash-outline",
                    "attrs": """
                            class="oh-btn oh-btn--danger oh-btn--sq-sm"
                            hx-get="{get_delete_url}?model=base.branch&pk={pk}"
                            data-toggle="oh-modal-toggle"
                            data-target="#deleteConfirmation"
                            hx-target="#deleteConfirmationBody"
                        """,
                }
            )

    model = Branch
    filter_class = BranchFilter
    selected_instances_key_id = "selectedInstance"
    bulk_update_fields = ["city"]

    def get_bulk_form(self):
        """
        Bulk from generating method
        """

        form = DynamicBulkUpdateForm(
            root_model=Branch, bulk_update_fields=self.bulk_update_fields
        )
        return form

    columns = [
        (_("Branch"), "name"),
        (_("Company"), "company_id"),
        (_("Address"), "address"),
        (_("City"), "city"),
        (_("Phone"), "phone"),
    ]

    sortby_mapping = [
        (_("Branch"), "name"),
        (_("Company"), "company_id__company"),
        (_("City"), "city"),
        (_("Phone"), "phone"),
    ]

    row_attrs = """
                id="branchTr{get_delete_instance}"
                """

    header_attrs = {
        "name": """ style="width:180px !important" """,
        "action": """ style="width:180px !important" """,
    }


@method_decorator(login_required, name="dispatch")
@method_decorator(permission_required(perm="base.view_branch"), name="dispatch")
class BranchNavView(HorillaNavView):
    """
    nav bar of the branch view
    """

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.search_url = reverse("branch-list")
        if self.request.user.has_perm("base.add_branch"):
            self.create_attrs = f"""
                                onclick = "event.stopPropagation();"
                                data-toggle="oh-modal-toggle"
                                data-target="#genericModal"
                                hx-target="#genericModalBody"
                                hx-get="{reverse('branch-create-form')}"
                                """

    nav_title = _("Branches")
    search_swap_target = "#listContainer"
    filter_instance = BranchFilter()


@method_decorator(login_required, name="dispatch")
@method_decorator(permission_required(perm="base.add_branch"), name="dispatch")
class BranchCreateForm(HorillaFormView):
    """
    form view for creating and editing branch in settings
    """

    model = Branch
    form_class = BranchForm
    new_display_title = _("Create Branch")
    template_name = "cbv/branch/branch_form.html"

    def get_form(self, form_class=None):
        form = super().get_form(form_class)

        if self.form.instance and getattr(self.form.instance, "pk", None):
            self.form_class.verbose_name = _("Update Branch")

        return form

    def form_invalid(self, form: Any) -> HttpResponse:
        """
        Handles and renders form errors or defers to superclass.
        """

        if self.form.instance and getattr(self.form.instance, "pk", None):
            self.form_class.verbose_name = _("Update Branch")

        if not form.is_valid():
            errors = form.errors.as_data()
            return render(
                self.request, self.template_name, {"form": form, "errors": errors}
            )
        return super().form_invalid(form)

    def form_valid(self, form: BranchForm) -> HttpResponse:
        if form.is_valid():
            form.save()
            if getattr(self.form.instance, "pk", None):
                messages.success(
                    self.request, _("Branch have been successfully updated.")
                )
            else:
                messages.success(
                    self.request, _("Branch have been successfully created.")
                )
            return self.HttpResponse()

        return super().form_valid(form)
