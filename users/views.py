from rest_framework import generics, viewsets
from rest_framework.permissions import AllowAny

from .models import User
from .serializers import UserRegisterSerializer, UserSerializer


class UserViewSet(viewsets.ModelViewSet):
    """CRUD для пользователей. Через PATCH можно редактировать профиль."""

    queryset = User.objects.all()
    serializer_class = UserSerializer


class UserRegisterAPIView(generics.CreateAPIView):
    """Регистрация пользователя. Доступна без авторизации."""

    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    permission_classes = [AllowAny]
