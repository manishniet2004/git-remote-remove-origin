import json
from .models import Tenant, EmissionRecord, AuditLog

EMISSION_FACTORS = {
    'Scope 1': {
        'Natural Gas': 0.0053,
        'Diesel': 0.00268,
    },
    'Scope 2': {
        'Electricity': 0.00085,
    },
    'Scope 3': {
        'Business Travel': 0.00012,
    }
}

class CarbonCalculationService:
    @staticmethod
    def calculate_emissions(scope_type, activity_name, quantity):
        scope_factors = EMISSION_FACTORS.get(scope_type, {})
        factor = scope_factors.get(activity_name, 0.001)
        return round(float(quantity) * factor, 4)

class DataIngestionService:
    @staticmethod
    def ingest_raw_record(tenant_code, user, raw_data):
        try:
            tenant = Tenant.objects.get(company_code=tenant_code)
        except Tenant.DoesNotExist:
            raise ValueError(f"Tenant with code {tenant_code} does not exist.")

        scope_type = raw_data.get('scope_type')
        source_type = raw_data.get('source_type')
        activity_name = raw_data.get('activity_name')
        quantity = raw_data.get('quantity', 0)
        original_unit = raw_data.get('original_unit')

        normalized_value = CarbonCalculationService.calculate_emissions(
            scope_type, activity_name, quantity
        )

        status = 'Draft'
        anomaly_reason = None
        if float(quantity) <= 0:
            status = 'Suspicious'
            anomaly_reason = "Quantity reported is zero or negative."

        record = EmissionRecord.objects.create(
            tenant=tenant,
            scope_type=scope_type,
            source_type=source_type,
            raw_data_snapshot=raw_data,
            activity_name=activity_name,
            quantity=quantity,
            original_unit=original_unit,
            normalized_emissions_mtco2e=normalized_value,
            status=status,
            anomaly_reason=anomaly_reason
        )

        AuditLog.objects.create(
            record=record,
            user=user if user.is_authenticated else None,
            action="RECORD_INGESTED",
            previous_state=None,
            new_state={
                "id": record.id,
                "quantity": quantity,
                "normalized_value": normalized_value,
                "status": status
            }
        )

        return record