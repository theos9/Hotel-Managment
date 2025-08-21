import django_filters
from .models import Hotel, Room , RoomType
class HotelFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(field_name='name', lookup_expr='icontains')
    address = django_filters.CharFilter(field_name='address', lookup_expr='icontains')
    phone_number = django_filters.CharFilter(field_name='phone_number', lookup_expr='icontains')
    email = django_filters.CharFilter(field_name='email', lookup_expr='icontains')
    rating = django_filters.NumberFilter(field_name='rating')

    class Meta:
        model = Hotel
        fields = ['name', 'address', 'phone_number', 'email', 'rating']

class RoomFilter(django_filters.FilterSet):
    room_type = django_filters.ChoiceFilter(choices=RoomType.ROOME_CHOICES, field_name='room_type__name', lookup_expr='exact')
    status = django_filters.ChoiceFilter(choices=Room.STATUS_CHOICES, field_name='status', lookup_expr='exact')
    price = django_filters.RangeFilter(field_name='room_type__price_per_night')
    capacity = django_filters.RangeFilter(field_name='room_type__capacity', lookup_expr='gte')

    class Meta:
        model = Room
        fields = ['room_type', 'status', 'price', 'capacity']