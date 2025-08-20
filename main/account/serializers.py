from rest_framework import serializers , status
from .models import Account
from rest_framework_simplejwt.tokens import RefreshToken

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

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        if not email or not password:
            raise serializers.ValidationError("Email and password are required", code=status.HTTP_400_BAD_REQUEST)

        try:
            user = Account.objects.get(email=email)
        except Account.DoesNotExist:
            raise serializers.ValidationError("User with this email does not exist", code=status.HTTP_404_NOT_FOUND)

        if not user.check_password(password):
            raise serializers.ValidationError("Incorrect password", code=status.HTTP_401_UNAUTHORIZED)

        if not user.is_active:
            raise serializers.ValidationError("This account is inactive", code=status.HTTP_403_FORBIDDEN)

        refresh = RefreshToken.for_user(user)

        return {
            "user_id": user.id,
            "email": user.email,
            "access": str(refresh.access_token),
            "refresh": str(refresh)
        }
class ProfileSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False)

    class Meta:
        model = Account
        fields = ('id', 'email', 'first_name', 'last_name', 'phone_number', 'national_id', 'date_joined', 'password')
        read_only_fields = ('id', 'date_joined')
        extra_kwargs = {
            'email': {'required': False},
        }

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        instance = super().update(instance, validated_data)
        if password:
            instance.set_password(password)
            instance.save()
        return instance

