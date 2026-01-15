from django.db import models
from apps.users.models import AuditLog

class ConsentLog(models.Model):
    """Track HIPAA consent for data usage"""
    user = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='consent_logs')
    consent_type = models.CharField(max_length=100)  # medical_records, email_notifications, etc.
    granted = models.BooleanField()
    consent_date = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    ip_address = models.GenericIPAddressField()
    
    class Meta:
        db_table = 'compliance_consent_log'
    
    def __str__(self):
        return f"Consent: {self.consent_type} - {self.user}"

class DataAccessLog(models.Model):
    """Immutable log of all PHI access for audit trail"""
    user = models.ForeignKey('users.User', on_delete=models.CASCADE)
    resource_type = models.CharField(max_length=100)
    resource_id = models.IntegerField()
    action = models.CharField(max_length=50)  # view, download, export, etc.
    timestamp = models.DateTimeField(auto_now_add=True, db_index=True)
    ip_address = models.GenericIPAddressField()
    
    class Meta:
        db_table = 'compliance_data_access_log'
        indexes = [
            models.Index(fields=['user', 'timestamp']),
            models.Index(fields=['resource_type', 'resource_id']),
        ]
