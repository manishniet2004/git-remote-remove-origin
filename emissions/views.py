from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Sum
from .models import Tenant, EmissionRecord, AuditLog
from .serializers import TenantSerializer, EmissionRecordSerializer, AuditLogSerializer
from .services import DataIngestionService

class EmissionIngestionView(APIView):
    """
    Endpoint: POST /api/emissions/ingest/
    Handles data ingestion pipelines from multiple tenants.
    """
    def post(self, request):
        tenant_code = request.data.get('tenant_code')
        raw_payload = request.data.get('data')

        if not tenant_code or not raw_payload:
            return Response(
                {"error": "Both 'tenant_code' and 'data' payloads are strictly required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            record = DataIngestionService.ingest_raw_record(
                tenant_code=tenant_code,
                user=request.user,
                raw_data=raw_payload
            )
            serializer = EmissionRecordSerializer(record)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": "An unexpected server error occurred."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class EmissionAnalyticsView(APIView):
    """
    Endpoint: GET /api/emissions/analytics/?tenant_code=XYZ
    Provides grouped metrics for dashboards.
    """
    def get(self, request):
        tenant_code = request.query_params.get('tenant_code')
        
        records = EmissionRecord.objects.all()
        if tenant_code:
            records = records.filter(tenant__company_code=tenant_code)

        # Aggregate total calculations split by Scope 1, 2, and 3
        analytics_data = records.values('scope_type').annotate(
            total_emissions=Sum('normalized_emissions_mtco2e'),
            record_count=Sum(1)
        )

        return Response({
            "tenant_code": tenant_code if tenant_code else "All Tenants",
            "summary": list(analytics_data)
        }, status=status.HTTP_200_OK)

class EmissionListView(APIView):
    """
    Endpoint: GET /api/emissions/list/
    Retrieves all records.
    """
    def get(self, request):
        records = EmissionRecord.objects.all().order_by('-created_at')
        serializer = EmissionRecordSerializer(records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)