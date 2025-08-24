from rest_framework import generics, status
from rest_framework.response import Response
from .serializers import BookingSerializer, PaymentSerializer
from rest_framework.permissions import IsAuthenticated
from .models import Booking, Payment

class BookingListCreateView(generics.ListCreateAPIView):
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)

class PaymentListCreateView(generics.ListCreateAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Payment.objects.filter(user=self.request.user)
        
