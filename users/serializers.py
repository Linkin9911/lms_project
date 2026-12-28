from rest_framework import serializers

from .models import User


class UserSerializer(serializers.ModelSerializer):
    """Сериализатор для CRUD пользователей."""

    class Meta:
        model = User
        fields = ("id", "email", "phone", "city", "avatar")


class UserRegisterSerializer(serializers.ModelSerializer):
    """Регистрация нового пользователя. Пароль не отдается наружу."""

    class Meta:
        model = User
        fields = ("email", "password", "phone", "city", "avatar")
        extra_kwargs = {"password": {"write_only": True}}

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "Пользователь с такой почтой уже зарегистрирован."
            )
        return value

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)
