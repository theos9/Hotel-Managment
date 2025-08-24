from django.urls import path
from .views import BookingListCreateView , PaymentListCreateView

urlpatterns = [
    path('bookings/', BookingListCreateView.as_view(), name='booking-list-create'),
    path('payments/', PaymentListCreateView.as_view(), name='payment-list-create'),
]
