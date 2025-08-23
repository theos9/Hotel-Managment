from django.core.validators import MinValueValidator , MaxValueValidator
from django.db import models

class Hotel(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=11)
    email = models.EmailField(max_length=254, blank=True, null=True)
    rating = models.PositiveIntegerField(default=5,validators=[MinValueValidator(1), MaxValueValidator(5)])

    class Meta:
        verbose_name = "Hotel"
        verbose_name_plural = "Hotels"
    def __str__(self):
        return self.name

class RoomType(models.Model):
    ROOME_CHOICES=[
        ("single", "Single"),
        ("double", "Double"),
        ("twin", "Twin"),
        ("suite", "Suite"),
        ("deluxe", "Deluxe"),
        ("family", "Family"),
        ("presidential", "Presidential Suite"),
    ]
    name= models.CharField(max_length=20,choices=ROOME_CHOICES,unique=True)
    description= models.TextField(blank=True,null=True)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    capacity = models.PositiveIntegerField()

    class Meta:
        verbose_name = "Room Type"
        verbose_name_plural = "Room Types"

    def __str__(self):
        return f"{self.name} - {self.price_per_night}"

class Room(models.Model):
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('booked', 'Booked'),
        ('maintenance', 'Maintenance'),
        ('cleaning', 'Cleaning'),
    ]
    room_number = models.CharField(max_length=10, unique=True)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='rooms_hotel')
    room_type = models.ForeignKey(RoomType, on_delete=models.CASCADE, related_name='rooms_room_type')
    status = models.CharField(choices=STATUS_CHOICES, max_length=15, default='available')

    class Meta:
        verbose_name = "Room"
        verbose_name_plural = "Rooms"

    def __str__(self):
        return f"{self.hotel} - {self.room_type} = {self.room_number}"