"""
Admin registration for the maxhrms_theme app
"""

from django.contrib import admin

from maxhrms_theme.models import CompanyTheme, MaxhrmsColorTheme

# Register your maxhrms_theme models here.
admin.site.register(MaxhrmsColorTheme)
admin.site.register(CompanyTheme)
