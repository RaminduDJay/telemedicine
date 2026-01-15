from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from apps.users.models import Patient, Doctor

User = get_user_model()

class AuthenticationTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user_data = {
            'email': 'test@example.com',
            'password': 'TestPassword123!',
            'password_confirm': 'TestPassword123!',
            'first_name': 'Test',
            'last_name': 'User',
            'role': 'patient'
        }
    
    def test_user_registration(self):
        """Test user registration endpoint"""
        response = self.client.post('/api/v1/auth/register/', self.user_data)
        self.assertEqual(response.status_code, 201)
        self.assertTrue(User.objects.filter(email=self.user_data['email']).exists())
    
    def test_user_login(self):
        """Test user login endpoint"""
        User.objects.create_user(**self.user_data)
        
        response = self.client.post('/api/v1/auth/login/', {
            'email': self.user_data['email'],
            'password': self.user_data['password']
        })
        
        self.assertEqual(response.status_code, 200)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)
    
    def test_invalid_login(self):
        """Test login with invalid credentials"""
        response = self.client.post('/api/v1/auth/login/', {
            'email': 'invalid@example.com',
            'password': 'wrongpassword'
        })
        
        self.assertEqual(response.status_code, 401)
    
    def test_password_change(self):
        """Test password change endpoint"""
        user = User.objects.create_user(**self.user_data)
        self.client.force_authenticate(user)
        
        response = self.client.post('/api/v1/auth/change_password/', {
            'old_password': self.user_data['password'],
            'new_password': 'NewPassword456!',
            'new_password_confirm': 'NewPassword456!'
        })
        
        self.assertEqual(response.status_code, 200)
        user.refresh_from_db()
        self.assertTrue(user.check_password('NewPassword456!'))

class PatientProfileTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email='patient@example.com',
            password='Password123!',
            role='patient'
        )
        self.patient = self.user.patient_profile
        self.client = APIClient()
        self.client.force_authenticate(self.user)
    
    def test_get_patient_profile(self):
        """Test getting patient profile"""
        response = self.client.get('/api/v1/users/patients/')
        self.assertEqual(response.status_code, 200)
    
    def test_update_patient_profile(self):
        """Test updating patient profile"""
        response = self.client.patch(f'/api/v1/users/patients/{self.patient.id}/', {
            'blood_type': 'O+',
            'allergies': 'Penicillin'
        })
        
        self.assertEqual(response.status_code, 200)
        self.patient.refresh_from_db()
        self.assertEqual(self.patient.blood_type, 'O+')
