from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, generics, viewsets

from .filters import PaymentFilter
from .models import Payment, User
from .serializers import PaymentSerializer, UserSerializer, UserProfileSerializer


class UserViewSet(viewsets.ModelViewSet):
    """CRUD для пользователей. Через PATCH можно редактировать профиль (доп. задание)."""

    queryset = User.objects.all()
    serializer_class = UserSerializer


class PaymentListAPIView(generics.ListAPIView):
    """Список платежей с фильтрацией и сортировкой."""

    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = PaymentFilter
    ordering_fields = ["payment_date"]

class UserProfileAPIView(generics.RetrieveAPIView):
    """Профиль пользователя с историей платежей (доп. задание)."""

    queryset = User.objects.all()
    serializer_class = UserProfileSerializer
