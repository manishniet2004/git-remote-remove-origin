from rest_framework import serializers
from .models import Tenant, EmissionRecord, AuditLog

class TenantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tenant
        fields = ['id', 'name', 'company_code', 'created_at']

class EmissionRecordSerializer(serializers.ModelSerializer):
    tenant_name = serializers.ReadOnlyField(source='tenant.name')
    tenant_code = serializers.ReadOnlyField(source='tenant.company_code')

    class Meta:
        model = EmissionRecord
        fields = [
            'id', 
            'tenant_name', 
            'tenant_code', 
            'scope_type', 
            'source_type', 
            'activity_name', 
            'quantity', 
            'original_unit', 
            'normalized_emissions_mtco2e', 
            'status', 
            'anomaly_reason', 
            'raw_data_snapshot', 
            'created_at', 
            'updated_at'
        ]

class AuditLogSerializer(serializers.ModelSerializer):
    user_username = serializers.ReadOnlyField(source='user.username')

    class Meta:
        model = AuditLog
        fields = ['id', 'record', 'user_username', 'action', 'previous_state', 'new_state', 'timestamp']