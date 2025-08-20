from rest_framework import serializers
from .models import Hotel, RoomType, Room

class RoomTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomType
        fields = '__all__'

class RoomSerializer(serializers.ModelSerializer):
    room_type = RoomTypeSerializer(read_only=True)
    
    class Meta:
        model = Room
        fields = ['id','room_number','status','hotel','room_type']
        

class HotelSerializer(serializers.ModelSerializer):
    rooms = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ['id','name','address','phone_number','email','rating','rooms']

    def get_rooms(self, obj):
        allowed_statuses = ['available', 'cleaning']
        available_rooms = obj.rooms_hotel.filter(status__in=allowed_statuses)
        return RoomSerializer(available_rooms, many=True).data