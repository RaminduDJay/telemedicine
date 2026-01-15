from rest_framework.permissions import BasePermission, IsAuthenticated

class IsPatient(IsAuthenticated):
    def has_permission(self, request, view):
        return super().has_permission(request, view) and request.user.role == 'patient'

class IsDoctor(IsAuthenticated):
    def has_permission(self, request, view):
        return super().has_permission(request, view) and request.user.role == 'doctor'

class IsAdmin(IsAuthenticated):
    def has_permission(self, request, view):
        return super().has_permission(request, view) and (request.user.role == 'admin' or request.user.is_superuser)

class IsPatientOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in ['GET']:
            return True
        return obj.user == request.user

class IsDoctorOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in ['GET']:
            return True
        return obj.user == request.user

class CanViewMedicalRecord(IsAuthenticated):
    def has_object_permission(self, request, view, obj):
        # Patient can view their own records
        if request.user.role == 'patient':
            return obj.patient.user == request.user
        # Doctor can view their patient's records
        elif request.user.role == 'doctor':
            return obj.patient in request.user.doctor_profile.appointments.values_list('patient', flat=True)
        # Admin can view all
        return request.user.is_superuser
