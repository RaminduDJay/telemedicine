from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
import stripe
import logging

from apps.payments.models import Payment, Insurance
from apps.users.permissions import IsPatient, IsDoctor

logger = logging.getLogger(__name__)

class PaymentViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['post'], permission_classes=[IsPatient])
    def create_payment(self, request):
        """Create a payment for an appointment"""
        appointment_id = request.data.get('appointment_id')
        amount = request.data.get('amount')
        payment_method = request.data.get('payment_method', 'credit_card')
        
        try:
            from apps.appointments.models import Appointment
            appointment = Appointment.objects.get(id=appointment_id)
            
            if appointment.patient.user != request.user:
                return Response(
                    {'error': 'You can only pay for your own appointments'},
                    status=status.HTTP_403_FORBIDDEN
                )
            
            # Create payment with Stripe
            payment_intent = stripe.PaymentIntent.create(
                amount=int(float(amount) * 100),  # Convert to cents
                currency='usd',
                metadata={'appointment_id': appointment_id, 'patient_id': appointment.patient.id}
            )
            
            payment = Payment.objects.create(
                appointment=appointment,
                patient=appointment.patient,
                doctor=appointment.doctor,
                amount=amount,
                payment_method=payment_method,
                stripe_payment_id=payment_intent.id,
                transaction_id=str(payment_intent.id),
                status='processing'
            )
            
            return Response({
                'client_secret': payment_intent.client_secret,
                'payment_id': payment.id
            }, status=status.HTTP_201_CREATED)
        except Exception as e:
            logger.error(f"Payment creation failed: {str(e)}")
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'], permission_classes=[IsPatient])
    def confirm_payment(self, request, pk=None):
        """Confirm payment after Stripe processing"""
        payment = Payment.objects.get(id=pk)
        
        try:
            payment_intent = stripe.PaymentIntent.retrieve(payment.stripe_payment_id)
            
            if payment_intent.status == 'succeeded':
                payment.status = 'completed'
                payment.completed_at = timezone.now()
            elif payment_intent.status == 'failed':
                payment.status = 'failed'
            
            payment.save()
            return Response({'status': payment.status})
        except Exception as e:
            logger.error(f"Payment confirmation failed: {str(e)}")
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

class InsuranceViewSet(viewsets.ModelViewSet):
    permission_classes = [IsPatient]
    
    def get_queryset(self):
        return Insurance.objects.filter(patient__user=self.request.user)
