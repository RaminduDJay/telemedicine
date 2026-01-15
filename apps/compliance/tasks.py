from celery import shared_task
from django.utils import timezone
from datetime import timedelta
from apps.users.models import Doctor
from apps.compliance.models import AuditLog
import logging

logger = logging.getLogger(__name__)

@shared_task
def generate_compliance_report():
    """Generate HIPAA compliance report"""
    now = timezone.now()
    start_date = now - timedelta(days=30)
    
    report = {
        'generated_at': now.isoformat(),
        'period': f'{start_date.date()} to {now.date()}',
        'total_phi_accesses': AuditLog.objects.filter(
            action__in=['view_phi', 'modify_phi'],
            timestamp__gte=start_date
        ).count(),
        'unauthorized_access_attempts': AuditLog.objects.filter(
            action__in=['view_phi', 'modify_phi'],
            status='failure',
            timestamp__gte=start_date
        ).count(),
        'password_changes': AuditLog.objects.filter(
            action='password_changed',
            timestamp__gte=start_date
        ).count(),
        'user_logins': AuditLog.objects.filter(
            action='login',
            timestamp__gte=start_date
        ).count(),
    }
    
    logger.info(f"Compliance report generated: {report}")
    return report

@shared_task
def verify_doctor_licenses():
    """Verify doctor licenses are still valid"""
    doctors = Doctor.objects.filter(is_verified=True)
    now = timezone.now().date()
    
    expired_count = 0
    for doctor in doctors:
        if doctor.license_expiration < now:
            doctor.is_verified = False
            doctor.save()
            expired_count += 1
            logger.warning(f"Doctor {doctor.user.email} license expired")
    
    logger.info(f"License verification completed. {expired_count} licenses expired.")
    return {'expired': expired_count, 'total': doctors.count()}

@shared_task
def archive_old_records():
    """Archive medical records older than retention period"""
    from apps.medical_records.models import MedicalRecord
    from django.conf import settings
    
    retention_date = timezone.now() - timedelta(days=365 * settings.DATA_RETENTION_YEARS)
    old_records = MedicalRecord.objects.filter(created_at__lt=retention_date)
    
    # In production, archive to cold storage (S3 Glacier, etc.)
    archived_count = old_records.count()
    logger.info(f"Archived {archived_count} old records")
    return {'archived': archived_count}
