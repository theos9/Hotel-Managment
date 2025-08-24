from django.contrib import admin
from .models import Booking, Payment

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id','user', 'room', 'check_in_date', 'check_out_date', 'total_price', 'status')
    list_filter = ('status', 'check_in_date', 'check_out_date')
    search_fields = ('user__email', 'room__room_number')
    ordering = ('-check_in_date',)

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id','booking', 'amount', 'method', 'status', 'payment_date')
    list_filter = ('status', 'method', 'payment_date')
    search_fields = ('booking__user__email', 'booking__room__room_number','booking__id')
    ordering = ('-payment_date',)
