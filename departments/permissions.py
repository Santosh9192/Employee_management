from rest_framework import permissions


class IsAdminOrHR(permissions.BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_staff
            or request.user.groups.filter(name='HR Manager').exists()
        )