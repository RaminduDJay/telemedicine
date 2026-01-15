from rest_framework import serializers
from django.contrib.auth import authenticate
from apps.users.models import User, Patient, Doctor, DoctorAvailability
from django.utils import timezone
from datetime import timedelta

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'first_name', 'last_name', 'phone_number', 'role', 
                  'is_verified', 'avatar', 'created_at']
        read_only_fields = ['id', 'created_at']

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=12)
    password_confirm = serializers.CharField(write_only=True, min_length=12)
    role = serializers.ChoiceField(choices=['patient', 'doctor'])
    
    class Meta:
        model = User
        fields = ['email', 'password', 'password_confirm', 'first_name', 'last_name', 'role']
    
    def validate(self, data):
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError("Passwords don't match.")
        return data
    
    def create(self, validated_data):
        validated_data.pop('password_confirm')
        password = validated_data.pop('password')
        user = User.objects.create_user(password=password, **validated_data)
        
        if user.role == 'patient':
            Patient.objects.create(user=user)
        elif user.role == 'doctor':
            Doctor.objects.create(user=user)
        
        return user

class UserLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    
    def validate(self, data):
        email = data.get('email')
        password = data.get('password')
        
        user = authenticate(email=email, password=password)
        if not user:
            raise serializers.ValidationError("Invalid email or password.")
        
        data['user'] = user
        return data

class PatientSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Patient
        fields = ['user', 'emergency_contact_name', 'emergency_contact_phone', 
                  'blood_type', 'allergies', 'chronic_conditions', 'current_medications',
                  'street_address', 'city', 'state', 'postal_code', 'country',
                  'preferred_doctor', 'language_preference', 'timezone', 'created_at']
        read_only_fields = ['created_at']

class DoctorAvailabilitySerializer(serializers.ModelSerializer):
    day_name = serializers.CharField(source='get_day_of_week_display', read_only=True)
    
    class Meta:
        model = DoctorAvailability
        fields = ['id', 'day_of_week', 'day_name', 'start_time', 'end_time', 
                  'slot_duration_minutes', 'max_patients_per_slot']

class DoctorSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    availability_schedule = DoctorAvailabilitySerializer(many=True, read_only=True)
    
    class Meta:
        model = Doctor
        fields = ['user', 'license_number', 'license_state', 'license_expiration',
                  'specialties', 'bio', 'years_of_experience', 'education', 'certifications',
                  'office_address', 'office_phone', 'average_rating', 'total_reviews',
                  'total_appointments', 'consultation_fee', 'availability_status',
                  'accepts_insurance', 'is_verified', 'availability_schedule', 'created_at']
        read_only_fields = ['created_at', 'average_rating', 'total_reviews', 'total_appointments']

class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True, min_length=12)
    new_password_confirm = serializers.CharField(write_only=True, min_length=12)
    
    def validate(self, data):
        if data['new_password'] != data['new_password_confirm']:
            raise serializers.ValidationError("New passwords don't match.")
        return data
