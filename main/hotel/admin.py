from django.contrib import admin
from .models import Hotel , RoomType , Room

@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ('id','name', 'phone_number', 'email', 'rating')
    search_fields = ('name', 'phone_number', 'email')
    list_filter = ('rating',)
    ordering = ('name',)

@admin.register(RoomType)
class RoomTypeAdmin(admin.ModelAdmin):
    list_display = ('id','name', 'price_per_night', 'capacity')
    search_fields = ('name','capacity')
    list_filter = ('name',)
    ordering = ('name',)

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('id','room_number', 'hotel', 'room_type', 'status')
    search_fields = ('room_number', 'hotel__name', 'room_type__name')
    list_filter = ('room_type__name', 'status')
    ordering = ('room_number',)