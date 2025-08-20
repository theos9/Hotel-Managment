from django.urls import path
from .views import HotelListView, RoomDetailView, RoomTypeListView , HotelDetailView , RoomListView
urlpatterns = [
    path('hotels/', HotelListView.as_view(), name='hotel-list'),
    path('hotels/<int:id>/', HotelDetailView.as_view(), name='hotel-detail'),
    path('rooms/', RoomListView.as_view(), name='room-list'),
    path('rooms/<int:id>/', RoomDetailView.as_view(), name='room-detail'),
    path('room-types/', RoomTypeListView.as_view(), name='room-type-list'),
]
