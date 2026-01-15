from rest_framework import serializers
from apps.medical_records.models import MedicalRecord, Prescription, LabTest
from apps.users.serializers import UserSerializer

class MedicalRecordSerializer(serializers.ModelSerializer):
    doctor_name = serializers.CharField(source='doctor.user.get_full_name', read_only=True)
    reviewed_by_name = serializers.CharField(source='reviewed_by.get_full_name', read_only=True)
    
    class Meta:
        model = MedicalRecord
        fields = ['id', 'record_type', 'title', 'description', 'document', 'file_name',
                  'date_recorded', 'date_reviewed', 'doctor_name', 'reviewed_by_name',
                  'is_encrypted', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at', 'doctor_name', 'reviewed_by_name']

class PrescriptionSerializer(serializers.ModelSerializer):
    doctor_name = serializers.CharField(source='doctor.user.get_full_name', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = Prescription
        fields = ['id', 'medication_name', 'dosage', 'frequency', 'duration', 'instructions',
                  'quantity', 'refills_remaining', 'status', 'status_display', 'doctor_name',
                  'created_at', 'expires_at']
        read_only_fields = ['id', 'created_at', 'doctor_name', 'status_display']

class LabTestSerializer(serializers.ModelSerializer):
    doctor_name = serializers.CharField(source='doctor.user.get_full_name', read_only=True)
    reviewed_by_name = serializers.CharField(source='reviewed_by.get_full_name', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = LabTest
        fields = ['id', 'test_name', 'test_code', 'description', 'status', 'status_display',
                  'specimen_collected_at', 'result_available_at', 'result_value',
                  'reference_range', 'unit_of_measurement', 'is_abnormal',
                  'doctor_name', 'reviewed_by_name', 'reviewed_at', 'created_at']
        read_only_fields = ['id', 'created_at', 'doctor_name', 'reviewed_by_name', 'status_display']

class CreatePrescriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prescription
        fields = ['medication_name', 'dosage', 'frequency', 'duration', 'instructions',
                  'quantity', 'refills_remaining', 'expires_at']

class OrderLabTestSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabTest
        fields = ['test_name', 'test_code', 'description']

class LabTestResultSerializer(serializers.Serializer):
    result_value = serializers.CharField()
    reference_range = serializers.CharField(required=False)
    unit_of_measurement = serializers.CharField(required=False)
    is_abnormal = serializers.BooleanField(required=False)
