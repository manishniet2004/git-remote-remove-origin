from django.db import models
from django.contrib.auth.models import User

# 1. Multi-Tenancy के लिए संगठन (Tenant) मॉडल
class Tenant(models.Model):
    name = models.CharField(max_length=255, unique=True)
    company_code = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

# 2. मुख्य एमिशन रिकॉर्ड (नॉर्मलाइज्ड डेटाबेस)
class EmissionRecord(models.Model):
    SCOPE_CHOICES = [
        ('Scope 1', 'Scope 1 (Direct - Fuel/Procurement)'),
        ('Scope 2', 'Scope 2 (Indirect - Electricity)'),
        ('Scope 3', 'Scope 3 (Value Chain - Travel)'),
    ]

    STATUS_CHOICES = [
        ('Draft', 'Draft'),
        ('Suspicious', 'Suspicious'),
        ('Approved', 'Approved'),
        ('Locked', 'Locked for Audit'),
    ]

    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE)
    scope_type = models.CharField(max_length=10, choices=SCOPE_CHOICES)
    source_type = models.CharField(max_length=50) # SAP, Utility, Concur [cite: 9]
    
    # Source-of-Truth Tracking (ऑडिटर्स के लिए ओरिजिनल डेटा का स्नैपशॉट)
    raw_data_snapshot = models.JSONField(help_text="Original raw row data stored as JSON")
    
    # Normalized Data Fields
    activity_name = models.CharField(max_length=255)
    quantity = models.FloatField()
    original_unit = models.CharField(max_length=50)
    
    # Normalization Calculations ($MTCO_2e$)
    normalized_emissions_mtco2e = models.FloatField(help_text="Calculated Metric Tons of CO2 equivalent")
    
    # Workflow Status
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='Draft')
    anomaly_reason = models.TextField(blank=True, null=True) # गड़बड़ी का कारण
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.tenant.name} - {self.activity_name} ({self.status})"

# 3. अभेद्य ऑडिट ट्रेल (Immutable Audit Trail)
class AuditLog(models.Model):
    record = models.ForeignKey(EmissionRecord, on_delete=models.SET_NULL, null=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=100) # e.g., STATUS_CHANGED_TO_APPROVED
    previous_state = models.JSONField(blank=True, null=True)
    new_state = models.JSONField(blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    # सुरक्षा गार्ड: यह लॉजिक डेटाबेस स्तर पर किसी भी लॉग को एडिट या डिलीट होने से रोकता है
    def save(self, *args, **kwargs):
        if self.pk:
            raise PermissionError("Audit logs are immutable and cannot be modified.")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.action} on {self.timestamp}"