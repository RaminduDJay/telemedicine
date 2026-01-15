from django.db import models
from apps.users.models import Patient, Doctor
import os

class MedicalRecord(models.Model):
    RECORD_TYPE_CHOICES = [
        ('lab_test', 'Lab Test'),
        ('imaging', 'Imaging'),
        ('prescription', 'Prescription'),
        ('diagnosis', 'Diagnosis'),
        ('treatment', 'Treatment'),
        ('vaccination', 'Vaccination'),
        ('allergy', 'Allergy'),
        ('note', 'Clinical Note'),
        ('document', 'Medical Document'),
    ]
    
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='medical_records')
    doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True, related_name='created_records')
    
    record_type = models.CharField(max_length=30, choices=RECORD_TYPE_CHOICES)
    title = models.CharField(max_length=255)
    description = models.TextField()
    
    document = models.FileField(upload_to='medical_records/%Y/%m/%d/', blank=True, null=True)
    file_name = models.CharField(max_length=255, blank=True, null=True)
    file_size = models.IntegerField(blank=True, null=True)  # bytes
    
    date_recorded = models.DateField()
    date_reviewed = models.DateField(blank=True, null=True)
    reviewed_by = models.ForeignKey('users.User', on_delete=models.SET_NULL, 
        null=True, blank=True, related_name='reviewed_records')
    
    is_encrypted = models.BooleanField(default=True)
    access_log = models.TextField(blank=True, null=True)  # JSON format for audit trail
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'medical_records_record'
        indexes = [
            models.Index(fields=['patient', 'date_recorded']),
            models.Index(fields=['record_type']),
            models.Index(fields=['date_recorded']),
        ]
    
    def __str__(self):
        return f"{self.title} - {self.patient}"

class Prescription(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('filled', 'Filled'),
    ]
    
    appointment = models.ForeignKey('appointments.Appointment', on_delete=models.SET_NULL, 
        null=True, blank=True, related_name='prescriptions')
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='prescriptions')
    doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True, related_name='prescriptions')
    
    medication_name = models.CharField(max_length=255)
    dosage = models.CharField(max_length=100)
    frequency = models.CharField(max_length=100)  # e.g., "Once daily", "Twice daily"
    duration = models.CharField(max_length=100)  # e.g., "7 days", "30 days"
    instructions = models.TextField()
    
    quantity = models.IntegerField()
    refills_remaining = models.IntegerField(default=0)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    pharmacy_filled_at = models.DateTimeField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    
    class Meta:
        db_table = 'medical_records_prescription'
        indexes = [
            models.Index(fields=['patient', 'status']),
            models.Index(fields=['expires_at']),
        ]
    
    def __str__(self):
        return f"{self.medication_name} - {self.patient}"

class LabTest(models.Model):
    STATUS_CHOICES = [
        ('ordered', 'Ordered'),
        ('completed', 'Completed'),
        ('pending_review', 'Pending Review'),
        ('reviewed', 'Reviewed'),
    ]
    
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='lab_tests')
    doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True, related_name='ordered_lab_tests')
    
    test_name = models.CharField(max_length=255)
    test_code = models.CharField(max_length=50)  # CPT code
    description = models.TextField(blank=True, null=True)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ordered')
    specimen_collected_at = models.DateTimeField(blank=True, null=True)
    result_available_at = models.DateTimeField(blank=True, null=True)
    
    # Results
    result_value = models.TextField(blank=True, null=True)
    reference_range = models.CharField(max_length=100, blank=True, null=True)
    unit_of_measurement = models.CharField(max_length=50, blank=True, null=True)
    is_abnormal = models.BooleanField(default=False)
    
    reviewed_by = models.ForeignKey('users.User', on_delete=models.SET_NULL, 
        null=True, blank=True, related_name='reviewed_lab_tests')
    reviewed_at = models.DateTimeField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'medical_records_lab_test'
        indexes = [
            models.Index(fields=['patient', 'status']),
            models.Index(fields=['test_code']),
        ]
    
    def __str__(self):
        return f"{self.test_name} - {self.patient}"
