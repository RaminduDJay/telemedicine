from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.payments.views import PaymentViewSet, InsuranceViewSet

router = DefaultRouter()
router.register(r'payments', PaymentViewSet, basename='payment')
router.register(r'insurance', InsuranceViewSet, basename='insurance')

urlpatterns = [
    path('', include(router.urls)),
]
