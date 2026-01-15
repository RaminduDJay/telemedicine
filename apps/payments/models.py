from django.db import models
from apps.users.models import Patient, Doctor
from django.core.validators import MinValueValidator

class Payment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded'),
        ('cancelled', 'Cancelled'),
    ]
    
    PAYMENT_METHOD = [
        ('credit_card', 'Credit Card'),
        ('debit_card', 'Debit Card'),
        ('insurance', 'Insurance'),
        ('bank_transfer', 'Bank Transfer'),
    ]
    
    appointment = models.OneToOneField('appointments.Appointment', on_delete=models.SET_NULL, 
        null=True, blank=True, related_name='payment')
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='payments')
    doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True, related_name='received_payments')
    
    amount = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    currency = models.CharField(max_length=3, default='USD')
    
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    stripe_payment_id = models.CharField(max_length=255, unique=True, blank=True, null=True)
    transaction_id = models.CharField(max_length=255, unique=True)
    
    description = models.CharField(max_length=255, blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        db_table = 'payments_payment'
        indexes = [
            models.Index(fields=['patient', 'status']),
            models.Index(fields=['appointment']),
        ]
    
    def __str__(self):
        return f"Payment {self.transaction_id} - {self.patient}"

class Insurance(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='insurance_records')
    
    provider_name = models.CharField(max_length=255)
    policy_number = models.CharField(max_length=100)
    group_number = models.CharField(max_length=100, blank=True, null=True)
    member_id = models.CharField(max_length=100)
    
    coverage_start = models.DateField()
    coverage_end = models.DateField()
    
    copay_amount = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    deductible = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    out_of_pocket_max = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'payments_insurance'
        indexes = [
            models.Index(fields=['patient', 'is_active']),
        ]
    
    def __str__(self):
        return f"{self.provider_name} - {self.patient}"
