from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from django.core.files.storage import default_storage
from django.conf import settings
import logging

from apps.medical_records.models import MedicalRecord, Prescription, LabTest
from apps.medical_records.serializers import (
    MedicalRecordSerializer, PrescriptionSerializer, LabTestSerializer,
    CreatePrescriptionSerializer, OrderLabTestSerializer, LabTestResultSerializer
)
from apps.users.permissions import IsPatient, IsDoctor, CanViewMedicalRecord
from apps.compliance.models import AuditLog, DataAccessLog

logger = logging.getLogger(__name__)

class MedicalRecordViewSet(viewsets.ModelViewSet):
    serializer_class = MedicalRecordSerializer
    permission_classes = [IsAuthenticated, CanViewMedicalRecord]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'patient':
            return MedicalRecord.objects.filter(patient__user=user)
        elif user.role == 'doctor':
            # Doctor can see records of their patients
            return MedicalRecord.objects.filter(
                patient__in=user.doctor_profile.appointments.values_list('patient', flat=True)
            )
        return MedicalRecord.objects.none()
    
    def retrieve(self, request, *args, **kwargs):
        """Override to log PHI access"""
        response = super().retrieve(request, *args, **kwargs)
        
        record = self.get_object()
        DataAccessLog.objects.create(
            user=request.user,
            resource_type='MedicalRecord',
            resource_id=record.id,
            action='view',
            ip_address=self._get_client_ip(request)
        )
        
        return response
    
    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Get summary of medical records"""
        user = request.user
        
        if user.role != 'patient':
            return Response({'error': 'Only patients can view their summary'},
                status=status.HTTP_403_FORBIDDEN)
        
        patient = user.patient_profile
        records = MedicalRecord.objects.filter(patient=patient)
        
        summary = {
            'total_records': records.count(),
            'by_type': {},
            'recent_records': []
        }
        
        # Group by type
        for record_type, label in MedicalRecord.RECORD_TYPE_CHOICES:
            count = records.filter(record_type=record_type).count()
            if count > 0:
                summary['by_type'][label] = count
        
        # Recent records
        recent = records.order_by('-date_recorded')[:5]
        summary['recent_records'] = MedicalRecordSerializer(recent, many=True).data
        
        return Response(summary)
    
    @action(detail=False, methods=['get'])
    def by_type(self, request):
        """Filter records by type"""
        record_type = request.query_params.get('type')
        if not record_type:
            return Response({'error': 'Type parameter required'},
                status=status.HTTP_400_BAD_REQUEST)
        
        records = self.get_queryset().filter(record_type=record_type)
        serializer = self.get_serializer(records, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'], permission_classes=[IsDoctor])
    def mark_reviewed(self, request, pk=None):
        """Doctor marks record as reviewed"""
        record = self.get_object()
        
        if record.reviewed_by and record.reviewed_by != request.user:
            return Response(
                {'error': 'Record already reviewed by another doctor'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        record.reviewed_by = request.user
        record.date_reviewed = timezone.now().date()
        record.save()
        
        AuditLog.objects.create(
            user=request.user,
            action='view_phi',
            resource_type='MedicalRecord',
            resource_id=record.id,
            description=f'Reviewed medical record: {record.title}',
            ip_address=self._get_client_ip(request),
            user_agent=request.META.get('HTTP_USER_AGENT', '')
        )
        
        return Response(MedicalRecordSerializer(record).data)
    
    def _get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            return x_forwarded_for.split(',')[0]
        return request.META.get('REMOTE_ADDR')

class PrescriptionViewSet(viewsets.ModelViewSet):
    serializer_class = PrescriptionSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'patient':
            return Prescription.objects.filter(patient__user=user)
        elif user.role == 'doctor':
            return Prescription.objects.filter(doctor__user=user)
        return Prescription.objects.none()
    
    @action(detail=False, methods=['post'], permission_classes=[IsDoctor])
    def create_prescription(self, request):
        """Doctor creates a prescription"""
        serializer = CreatePrescriptionSerializer(data=request.data)
        if serializer.is_valid():
            patient_id = request.data.get('patient_id')
            appointment_id = request.data.get('appointment_id')
            
            try:
                from apps.users.models import Patient
                from apps.appointments.models import Appointment
                
                patient = Patient.objects.get(id=patient_id)
                appointment = None
                if appointment_id:
                    appointment = Appointment.objects.get(id=appointment_id)
                
                prescription = Prescription.objects.create(
                    patient=patient,
                    doctor=request.user.doctor_profile,
                    appointment=appointment,
                    **serializer.validated_data
                )
                
                AuditLog.objects.create(
                    user=request.user,
                    action='modify_phi',
                    resource_type='Prescription',
                    resource_id=prescription.id,
                    description=f'Created prescription: {prescription.medication_name}',
                    ip_address=self._get_client_ip(request),
                    user_agent=request.META.get('HTTP_USER_AGENT', '')
                )
                
                return Response(
                    PrescriptionSerializer(prescription).data,
                    status=status.HTTP_201_CREATED
                )
            except Exception as e:
                return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def active(self, request):
        """Get active prescriptions"""
        prescriptions = self.get_queryset().filter(status='active')
        serializer = self.get_serializer(prescriptions, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'], permission_classes=[IsPatient])
    def mark_filled(self, request, pk=None):
        """Patient marks prescription as filled"""
        prescription = self.get_object()
        
        if prescription.patient.user != request.user:
            return Response(
                {'error': 'You can only modify your own prescriptions'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        prescription.status = 'filled'
        prescription.pharmacy_filled_at = timezone.now()
        prescription.save()
        
        return Response(PrescriptionSerializer(prescription).data)
    
    def _get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            return x_forwarded_for.split(',')[0]
        return request.META.get('REMOTE_ADDR')

class LabTestViewSet(viewsets.ModelViewSet):
    serializer_class = LabTestSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'patient':
            return LabTest.objects.filter(patient__user=user)
        elif user.role == 'doctor':
            return LabTest.objects.filter(doctor__user=user)
        return LabTest.objects.none()
    
    @action(detail=False, methods=['post'], permission_classes=[IsDoctor])
    def order(self, request):
        """Doctor orders a lab test"""
        serializer = OrderLabTestSerializer(data=request.data)
        if serializer.is_valid():
            patient_id = request.data.get('patient_id')
            
            try:
                from apps.users.models import Patient
                patient = Patient.objects.get(id=patient_id)
                
                lab_test = LabTest.objects.create(
                    patient=patient,
                    doctor=request.user.doctor_profile,
                    **serializer.validated_data,
                    status='ordered'
                )
                
                AuditLog.objects.create(
                    user=request.user,
                    action='modify_phi',
                    resource_type='LabTest',
                    resource_id=lab_test.id,
                    description=f'Ordered lab test: {lab_test.test_name}',
                    ip_address=self._get_client_ip(request),
                    user_agent=request.META.get('HTTP_USER_AGENT', '')
                )
                
                return Response(
                    LabTestSerializer(lab_test).data,
                    status=status.HTTP_201_CREATED
                )
            except Exception as e:
                return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'], permission_classes=[IsDoctor])
    def add_result(self, request, pk=None):
        """Doctor adds lab test results"""
        lab_test = self.get_object()
        
        if lab_test.doctor.user != request.user:
            return Response(
                {'error': 'Only the ordering doctor can add results'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer = LabTestResultSerializer(data=request.data)
        if serializer.is_valid():
            lab_test.result_value = serializer.validated_data['result_value']
            lab_test.reference_range = serializer.validated_data.get('reference_range')
            lab_test.unit_of_measurement = serializer.validated_data.get('unit_of_measurement')
            lab_test.is_abnormal = serializer.validated_data.get('is_abnormal', False)
            lab_test.status = 'completed'
            lab_test.result_available_at = timezone.now()
            lab_test.save()
            
            AuditLog.objects.create(
                user=request.user,
                action='modify_phi',
                resource_type='LabTest',
                resource_id=lab_test.id,
                description=f'Added results for lab test: {lab_test.test_name}',
                ip_address=self._get_client_ip(request),
                user_agent=request.META.get('HTTP_USER_AGENT', '')
            )
            
            return Response(LabTestSerializer(lab_test).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'], permission_classes=[IsDoctor])
    def mark_reviewed(self, request, pk=None):
        """Doctor marks lab test as reviewed"""
        lab_test = self.get_object()
        
        lab_test.reviewed_by = request.user
        lab_test.reviewed_at = timezone.now()
        lab_test.status = 'reviewed'
        lab_test.save()
        
        AuditLog.objects.create(
            user=request.user,
            action='view_phi',
            resource_type='LabTest',
            resource_id=lab_test.id,
            description=f'Reviewed lab test: {lab_test.test_name}',
            ip_address=self._get_client_ip(request),
            user_agent=request.META.get('HTTP_USER_AGENT', '')
        )
        
        return Response(LabTestSerializer(lab_test).data)
    
    def _get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            return x_forwarded_for.split(',')[0]
        return request.META.get('REMOTE_ADDR')
