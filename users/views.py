from rest_framework import viewsets

from .models import User
from .serializers import UserSerializer


class UserViewSet(viewsets.ModelViewSet):
    """CRUD для пользователей. Через PATCH можно редактировать профиль (доп. задание)."""

    queryset = User.objects.all()
    serializer_class = UserSerializer
