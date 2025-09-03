from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view): # type: ignore
        return True if request.method in SAFE_METHODS else bool(request.user and request.user.is_staff)
