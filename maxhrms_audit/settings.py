"""
maxhrms_audit/settings.py

This module is used to write settings contents related to payroll app
"""

from maxhrms.settings import TEMPLATES

TEMPLATES[0]["OPTIONS"]["context_processors"].append(
    "maxhrms_audit.context_processors.history_form",
)
