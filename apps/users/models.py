from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator
from django.utils import timezone
from cryptography.fernet import Fernet
import os

class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Email is required')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)

class User(AbstractUser):
    ROLE_CHOICES = [
        ('patient', 'Patient'),
        ('doctor', 'Doctor'),
        ('admin', 'Administrator'),
        ('staff', 'Staff'),
    ]
    
    username = None
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True,
        validators=[RegexValidator(r'^\+?1?\d{9,15}$')])
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    is_verified = models.BooleanField(default=False)
    date_of_birth = models.DateField(blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/%Y/%m/%d/', null=True, blank=True)
    last_login_ip = models.GenericIPAddressField(blank=True, null=True)
    failed_login_attempts = models.IntegerField(default=0)
    is_locked = models.BooleanField(default=False)
    password_changed_at = models.DateTimeField(null=True, blank=True)
    
    # HIPAA compliance fields
    consent_medical_records = models.BooleanField(default=False)
    consent_email_notifications = models.BooleanField(default=True)
    consent_sms_notifications = models.BooleanField(default=True)
    data_sharing_consent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    objects = UserManager()
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []
    
    class Meta:
        db_table = 'users_user'
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['role']),
            models.Index(fields=['is_verified']),
        ]
    
    def __str__(self):
        return self.email
    
    def set_password(self, raw_password):
        super().set_password(raw_password)
        self.password_changed_at = timezone.now()

class Patient(models.Model):
    BLOOD_TYPE_CHOICES = [
        ('O+', 'O+'),
        ('O-', 'O-'),
        ('A+', 'A+'),
        ('A-', 'A-'),
        ('B+', 'B+'),
        ('B-', 'B-'),
        ('AB+', 'AB+'),
        ('AB-', 'AB-'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='patient_profile')
    emergency_contact_name = models.CharField(max_length=100, blank=True, null=True)
    emergency_contact_phone = models.CharField(max_length=20, blank=True, null=True,
        validators=[RegexValidator(r'^\+?1?\d{9,15}$')])
    emergency_contact_relationship = models.CharField(max_length=50, blank=True, null=True)
    
    blood_type = models.CharField(max_length=3, choices=BLOOD_TYPE_CHOICES, blank=True, null=True)
    allergies = models.TextField(blank=True, null=True)
    chronic_conditions = models.TextField(blank=True, null=True)
    current_medications = models.TextField(blank=True, null=True)
    
    # Insurance information (encrypted in separate PHI database)
    insurance_provider = models.CharField(max_length=100, blank=True, null=True)
    insurance_policy_number = models.CharField(max_length=100, blank=True, null=True)
    insurance_group_number = models.CharField(max_length=100, blank=True, null=True)
    
    # Address information
    street_address = models.CharField(max_length=255, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    state = models.CharField(max_length=2, blank=True, null=True)
    postal_code = models.CharField(max_length=10, blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)
    
    # Medical preferences
    preferred_doctor = models.ForeignKey('Doctor', on_delete=models.SET_NULL, null=True, blank=True)
    language_preference = models.CharField(max_length=2, default='en')
    timezone = models.CharField(max_length=50, default='UTC')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'users_patient'
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['insurance_provider']),
        ]
    
    def __str__(self):
        return f"Patient: {self.user.email}"

class Doctor(models.Model):
    SPECIALTIES = [
        ('cardiology', 'Cardiology'),
        ('dermatology', 'Dermatology'),
        ('psychiatry', 'Psychiatry'),
        ('orthopedics', 'Orthopedics'),
        ('neurology', 'Neurology'),
        ('pediatrics', 'Pediatrics'),
        ('general', 'General Practice'),
        ('ophthalmology', 'Ophthalmology'),
        ('otolaryngology', 'Otolaryngology'),
        ('urology', 'Urology'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='doctor_profile')
    license_number = models.CharField(max_length=50, unique=True)
    license_state = models.CharField(max_length=2)
    license_expiration = models.DateField()
    
    specialties = models.CharField(max_length=50, choices=SPECIALTIES)
    bio = models.TextField(blank=True, null=True)
    years_of_experience = models.IntegerField(validators=[MinValueValidator(0)])
    
    education = models.TextField(blank=True, null=True)  # Medical schools attended
    certifications = models.TextField(blank=True, null=True)  # Board certifications
    
    office_address = models.CharField(max_length=255, blank=True, null=True)
    office_phone = models.CharField(max_length=20, blank=True, null=True)
    
    # Ratings and reviews
    average_rating = models.DecimalField(max_digits=3, decimal_places=2, default=0,
        validators=[MinValueValidator(0), MaxValueValidator(5)])
    total_reviews = models.IntegerField(default=0)
    total_appointments = models.IntegerField(default=0)
    
    # Availability
    consultation_fee = models.DecimalField(max_digits=10, decimal_places=2)
    availability_status = models.BooleanField(default=True)
    
    # Insurance accepted
    accepts_insurance = models.BooleanField(default=True)
    accepted_insurance_providers = models.TextField(blank=True, null=True)  # Comma-separated
    
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'users_doctor'
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['specialties']),
            models.Index(fields=['average_rating']),
            models.Index(fields=['license_number']),
        ]
    
    def __str__(self):
        return f"Dr. {self.user.first_name} {self.user.last_name} - {self.get_specialties_display()}"

class DoctorAvailability(models.Model):
    DAY_CHOICES = [
        (0, 'Monday'),
        (1, 'Tuesday'),
        (2, 'Wednesday'),
        (3, 'Thursday'),
        (4, 'Friday'),
        (5, 'Saturday'),
        (6, 'Sunday'),
    ]
    
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='availability_schedule')
    day_of_week = models.IntegerField(choices=DAY_CHOICES)
    start_time = models.TimeField()
    end_time = models.TimeField()
    slot_duration_minutes = models.IntegerField(default=30)
    max_patients_per_slot = models.IntegerField(default=1)
    
    class Meta:
        db_table = 'users_doctor_availability'
        unique_together = ['doctor', 'day_of_week']
        indexes = [
            models.Index(fields=['doctor', 'day_of_week']),
        ]
    
    def __str__(self):
        return f"{self.doctor} - {self.get_day_of_week_display()}"

class AuditLog(models.Model):
    ACTION_TYPES = [
        ('login', 'User Login'),
        ('logout', 'User Logout'),
        ('view_phi', 'View PHI'),
        ('modify_phi', 'Modify PHI'),
        ('delete_record', 'Delete Record'),
        ('export_data', 'Export Data'),
        ('user_created', 'User Created'),
        ('password_changed', 'Password Changed'),
        ('permission_changed', 'Permission Changed'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=50, choices=ACTION_TYPES)
    resource_type = models.CharField(max_length=100)
    resource_id = models.IntegerField(null=True, blank=True)
    description = models.TextField()
    ip_address = models.GenericIPAddressField()
    user_agent = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, default='success')  # success, failure
    timestamp = models.DateTimeField(auto_now_add=True, db_index=True)
    
    class Meta:
        db_table = 'compliance_audit_log'
        indexes = [
            models.Index(fields=['user', 'timestamp']),
            models.Index(fields=['action', 'timestamp']),
            models.Index(fields=['resource_type', 'resource_id']),
        ]
    
    def __str__(self):
        return f"{self.action} by {self.user} at {self.timestamp}"
