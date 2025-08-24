from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from .models import Booking, Payment

class BookingSerializer(ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'
        extra_kwargs = {
            'user': {'read_only': True},
            'total_price': {'read_only': True}
        }

    def create(self, validated_data):
        request = self.context.get('request')
        validated_data['user'] = request.user

        nights = (validated_data['check_out_date'] - validated_data['check_in_date']).days + 1
        price_per_night = validated_data['room'].room_type.price_per_night
        validated_data['total_price'] = price_per_night * nights
        return Booking.objects.create(**validated_data)

class PaymentSerializer(ModelSerializer):
    class Meta:
        model = Payment
        fields = '__all__'
        extra_kwargs = {
            'user': {'read_only': True},
            'amount': {'read_only': True},
            'payment_date': {'read_only': True}
        }

    def validate(self, attrs):
        request_user = self.context['request'].user
        booking = attrs.get('booking')

        if booking.user != request_user:
            raise serializers.ValidationError("You cannot create a payment for this booking.")
        return attrs

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        validated_data['amount'] = validated_data['booking'].total_price
        return super().create(validated_data)