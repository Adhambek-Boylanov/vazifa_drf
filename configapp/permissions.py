from rest_framework import permissions
from rest_framework.permissions import BasePermission
class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if user and user.is_authenticated and (user.is_superuser or user.is_staff):
            return True
        return False

class IsAuthorOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.author == request.user
