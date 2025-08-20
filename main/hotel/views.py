from rest_framework import generics, status
from rest_framework.response import Response
from .models import Hotel, RoomType, Room
from .serializers import HotelSerializer, RoomSerializer, RoomTypeSerializer


class HotelListView(generics.ListAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer


class HotelDetailView(generics.RetrieveAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer
    lookup_field = 'id'


class RoomListView(generics.ListAPIView):
    allowed_statuses = ['available', 'cleaning']
    queryset = Room.objects.filter(status__in=allowed_statuses)
    serializer_class = RoomSerializer


class RoomDetailView(generics.RetrieveAPIView):
    # queryset = Room.objects.filter(status='available')
    serializer_class = RoomSerializer
    lookup_field = 'id'

    def retrieve(self, request, *args, **kwargs):
        room_id = self.kwargs.get('id')
        allowed_statuses = ['available', 'cleaning']
        room = Room.objects.filter(id=room_id, status__in=allowed_statuses).first()
        if not room:
            return Response({"error": "this room does not exist"}, status=status.HTTP_400_BAD_REQUEST)
        serializer = self.get_serializer(room)
        return Response(serializer.data)


class RoomTypeListView(generics.ListAPIView):
    queryset = RoomType.objects.all()
    serializer_class = RoomTypeSerializer
