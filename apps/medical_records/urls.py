from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.medical_records.views import MedicalRecordViewSet, PrescriptionViewSet, LabTestViewSet

router = DefaultRouter()
router.register(r'records', MedicalRecordViewSet, basename='medical-record')
router.register(r'prescriptions', PrescriptionViewSet, basename='prescription')
router.register(r'lab-tests', LabTestViewSet, basename='lab-test')

urlpatterns = [
    path('', include(router.urls)),
]
