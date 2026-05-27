from django.contrib import admin
from .models import Tenant, EmissionRecord, AuditLog

@admin.register(Tenant)
class TenantAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'company_code', 'created_at')
    search_fields = ('name', 'company_code')

@admin.register(EmissionRecord)
class EmissionRecordAdmin(admin.ModelAdmin):
    list_display = ('id', 'tenant', 'scope_type', 'activity_name', 'quantity', 'normalized_emissions_mtco2e', 'status')
    list_filter = ('scope_type', 'status', 'tenant')
    search_fields = ('activity_name', 'source_type')

@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'record', 'user', 'action', 'timestamp')
    readonly_fields = ('record', 'user', 'action', 'previous_state', 'new_state', 'timestamp')

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False