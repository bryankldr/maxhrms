"""
Shared Django test helpers for Maxhrms unit tests.

Prefer these factories over copying setUp boilerplate across apps.
"""

from maxhrms.testkit.company import CompanyFilterTestMixin, clear_selected_company
from maxhrms.testkit.factories import make_company, make_employee, make_user

__all__ = [
    "CompanyFilterTestMixin",
    "clear_selected_company",
    "make_company",
    "make_employee",
    "make_user",
]
