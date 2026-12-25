"""
admin.py
"""

from django.contrib import admin

from maxhrms_audit.models import AuditTag, MaxhrmsAuditInfo, MaxhrmsAuditLog

# Register your models here.

admin.site.register(AuditTag)
