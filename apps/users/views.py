from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.utils import timezone
from datetime import timedelta
import logging

from apps.users.models import User, Patient, Doctor
from apps.users.serializers import (
    UserSerializer, UserRegistrationSerializer, UserLoginSerializer,
    PatientSerializer, DoctorSerializer, ChangePasswordSerializer
)
from apps.users.permissions import IsPatient, IsDoctor
from apps.compliance.models import AuditLog

logger = logging.getLogger(__name__)

class AuthViewSet(viewsets.ViewSet):
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['post'])
    def register(self, request):
        """User registration endpoint"""
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            AuditLog.objects.create(
                user=user,
                action='user_created',
                resource_type='User',
                resource_id=user.id,
                description=f'New {user.role} registered',
                ip_address=self._get_client_ip(request),
                user_agent=request.META.get('HTTP_USER_AGENT', '')
            )
            return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['post'])
    def login(self, request):
        """User login endpoint with JWT token generation"""
        serializer = UserLoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            
            # Check if account is locked
            if user.is_locked:
                return Response({'error': 'Account is locked. Please contact support.'}, 
                    status=status.HTTP_403_FORBIDDEN)
            
            # Reset failed login attempts
            user.failed_login_attempts = 0
            user.last_login_ip = self._get_client_ip(request)
            user.save()
            
            # Generate tokens
            refresh = RefreshToken.for_user(user)
            
            # Log successful login
            AuditLog.objects.create(
                user=user,
                action='login',
                resource_type='User',
                resource_id=user.id,
                description='User logged in',
                ip_address=self._get_client_ip(request),
                user_agent=request.META.get('HTTP_USER_AGENT', '')
            )
            
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'user': UserSerializer(user).data
            }, status=status.HTTP_200_OK)
        
        # Handle failed login - increment attempts
        email = request.data.get('email')
        try:
            user = User.objects.get(email=email)
            user.failed_login_attempts += 1
            if user.failed_login_attempts >= 5:
                user.is_locked = True
            user.save()
        except User.DoesNotExist:
            pass
        
        return Response(serializer.errors, status=status.HTTP_401_UNAUTHORIZED)
    
    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def logout(self, request):
        """User logout endpoint"""
        try:
            refresh_token = request.data.get('refresh')
            token = RefreshToken(refresh_token)
            token.blacklist()
            
            AuditLog.objects.create(
                user=request.user,
                action='logout',
                resource_type='User',
                resource_id=request.user.id,
                description='User logged out',
                ip_address=self._get_client_ip(request),
                user_agent=request.META.get('HTTP_USER_AGENT', '')
            )
            
            return Response({'message': 'Logged out successfully'}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def refresh_token(self, request):
        """Refresh access token"""
        try:
            refresh = RefreshToken(request.data.get('refresh'))
            return Response({'access': str(refresh.access_token)}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_401_UNAUTHORIZED)
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def me(self, request):
        """Get current user profile"""
        user = request.user
        user_data = UserSerializer(user).data
        
        # Add role-specific profile data
        if user.role == 'patient':
            try:
                patient = user.patient_profile
                user_data['profile'] = PatientSerializer(patient).data
            except Patient.DoesNotExist:
                pass
        elif user.role == 'doctor':
            try:
                doctor = user.doctor_profile
                user_data['profile'] = DoctorSerializer(doctor).data
            except Doctor.DoesNotExist:
                pass
        
        return Response(user_data)
    
    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def change_password(self, request):
        """Change user password"""
        user = request.user
        serializer = ChangePasswordSerializer(data=request.data)
        
        if serializer.is_valid():
            if not user.check_password(serializer.validated_data['old_password']):
                return Response({'error': 'Old password is incorrect'}, 
                    status=status.HTTP_400_BAD_REQUEST)
            
            user.set_password(serializer.validated_data['new_password'])
            user.save()
            
            AuditLog.objects.create(
                user=user,
                action='password_changed',
                resource_type='User',
                resource_id=user.id,
                description='User changed password',
                ip_address=self._get_client_ip(request),
                user_agent=request.META.get('HTTP_USER_AGENT', '')
            )
            
            return Response({'message': 'Password changed successfully'}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def _get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            return x_forwarded_for.split(',')[0]
        return request.META.get('REMOTE_ADDR')

class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [IsPatient]
    
    def get_queryset(self):
        return Patient.objects.filter(user=self.request.user)
    
    def get_object(self):
        return self.request.user.patient_profile

class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [IsDoctor]
    
    def get_queryset(self):
        return Doctor.objects.filter(user=self.request.user)
    
    def get_object(self):
        return self.request.user.doctor_profile
