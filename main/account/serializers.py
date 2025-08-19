from rest_framework import serializers , status
from .models import Account

class RegisterSerializer(serializers.ModelSerializer):
    password_confirm = serializers.CharField(write_only=True)
    class Meta:
        model = Account
        fields = ('email', 'password', 'password_confirm')
        extra_kwargs = {
            'password': {'write_only': True}
        }
    def validate(self, data):
        if Account.objects.filter(email=data['email']).exists():
            raise serializers.ValidationError("Email already exists", code=status.HTTP_400_BAD_REQUEST)
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError("Passwords do not match",code=status.HTTP_400_BAD_REQUEST)
        return data

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        return Account.objects.create_user(**validated_data)


