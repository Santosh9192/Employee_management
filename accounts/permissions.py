from rest_framework import permissions


class IsAuthenticatedAndActive(permissions.BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.is_active
        )


class IsAdminUser(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_staff


class IsHROrAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_staff
            or request.user.groups.filter(name='HR Manager').exists()
        )


class IsEmployeeOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # Employee can only access their own resources
        return obj.user == request.user