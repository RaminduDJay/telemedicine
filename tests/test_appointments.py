from django.test import TestCase
from django.utils import timezone
from datetime import timedelta
from rest_framework.test import APIClient
from apps.users.models import User, Patient, Doctor, DoctorAvailability
from apps.appointments.models import Appointment

class AppointmentTests(TestCase):
    def setUp(self):
        # Create patient
        self.patient_user = User.objects.create_user(
            email='patient@example.com',
            password='Password123!',
            role='patient'
        )
        self.patient = self.patient_user.patient_profile
        
        # Create doctor
        self.doctor_user = User.objects.create_user(
            email='doctor@example.com',
            password='Password123!',
            role='doctor',
            first_name='John',
            last_name='Doe'
        )
        self.doctor = self.doctor_user.doctor_profile
        self.doctor.license_number = 'LIC123456'
        self.doctor.license_state = 'CA'
        self.doctor.license_expiration = timezone.now().date() + timedelta(days=365)
        self.doctor.consultation_fee = 100
        self.doctor.is_verified = True
        self.doctor.save()
        
        # Create doctor availability
        DoctorAvailability.objects.create(
            doctor=self.doctor,
            day_of_week=0,  # Monday
            start_time='09:00',
            end_time='17:00',
            slot_duration_minutes=30
        )
        
        self.client = APIClient()
        self.client.force_authenticate(self.patient_user)
    
    def test_book_appointment(self):
        """Test booking an appointment"""
        tomorrow = timezone.now().date() + timedelta(days=2)
        
        response = self.client.post('/api/v1/appointments/book/', {
            'doctor_id': self.doctor.id,
            'appointment_type': 'telemedicine',
            'scheduled_date': tomorrow,
            'scheduled_time': '10:00',
            'reason_for_visit': 'General checkup'
        })
        
        self.assertEqual(response.status_code, 201)
        self.assertTrue(Appointment.objects.filter(patient=self.patient, doctor=self.doctor).exists())
    
    def test_get_upcoming_appointments(self):
        """Test getting upcoming appointments"""
        appointment = Appointment.objects.create(
            patient=self.patient,
            doctor=self.doctor,
            scheduled_start=timezone.now() + timedelta(days=1),
            scheduled_end=timezone.now() + timedelta(days=1, minutes=30),
            reason_for_visit='Test'
        )
        
        response = self.client.get('/api/v1/appointments/upcoming/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
    
    def test_cancel_appointment(self):
        """Test canceling an appointment"""
        appointment = Appointment.objects.create(
            patient=self.patient,
            doctor=self.doctor,
            scheduled_start=timezone.now() + timedelta(days=1),
            scheduled_end=timezone.now() + timedelta(days=1, minutes=30),
            reason_for_visit='Test',
            status='scheduled'
        )
        
        response = self.client.post(f'/api/v1/appointments/{appointment.id}/cancel/', {
            'cancellation_reason': 'Schedule conflict'
        })
        
        self.assertEqual(response.status_code, 200)
        appointment.refresh_from_db()
        self.assertEqual(appointment.status, 'cancelled')
