from rest_framework.permissions import BasePermission


class IsModer(BasePermission):
    """Пользователь состоит в группе модераторов."""

    message = "Требуются права модератора."

    def has_permission(self, request, view):
        return request.user.groups.filter(name="moderators").exists()


class IsOwner(BasePermission):
    """Пользователь является владельцем объекта."""

    message = "Доступ только к собственным объектам."

    def has_object_permission(self, request, view, obj):
        return getattr(obj, "owner", None) == request.user
