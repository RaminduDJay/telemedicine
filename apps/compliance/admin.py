from django.contrib import admin
from apps.compliance.models import ConsentLog, DataAccessLog

@admin.register(ConsentLog)
class ConsentLogAdmin(admin.ModelAdmin):
    list_display = ['user', 'consent_type', 'granted', 'consent_date']
    list_filter = ['granted', 'consent_date']
    readonly_fields = ['user', 'consent_type', 'granted', 'consent_date', 'ip_address']

@admin.register(DataAccessLog)
class DataAccessLogAdmin(admin.ModelAdmin):
    list_display = ['user', 'resource_type', 'action', 'timestamp']
    list_filter = ['action', 'timestamp']
    readonly_fields = ['user', 'resource_type', 'action', 'timestamp']
