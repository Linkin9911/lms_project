from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import PaymentListAPIView, UserProfileAPIView, UserViewSet

router = DefaultRouter()
router.register(r"users", UserViewSet)

urlpatterns = router.urls + [
    path("payments/", PaymentListAPIView.as_view(), name="payment-list"),
    path("users/<int:pk>/profile/", UserProfileAPIView.as_view(), name="user-profile"),
]
