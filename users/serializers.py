from rest_framework import serializers

from .models import Payment, User


class UserSerializer(serializers.ModelSerializer):
    """Сериализатор для CRUD пользователей."""

    class Meta:
        model = User
        fields = ("id", "email", "phone", "city", "avatar")


class PaymentSerializer(serializers.ModelSerializer):
    """Сериализатор для списка платежей."""

    class Meta:
        model = Payment
        fields = "__all__"


class PaymentHistorySerializer(serializers.ModelSerializer):
    """Сокращённая версия платежа для истории в профиле."""

    class Meta:
        model = Payment
        fields = [
            "paid_course",
            "paid_lesson",
            "amount",
            "payment_method",
            "payment_date",
        ]


class UserProfileSerializer(serializers.ModelSerializer):
    """Профиль пользователя с историей платежей (доп. задание)."""

    payments = PaymentHistorySerializer(many=True, read_only=True)

    class Meta:
        model = User
        fields = ("id", "email", "phone", "city", "avatar", "payments")
