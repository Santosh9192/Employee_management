from rest_framework import permissions


class IsHROrAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_staff
            or request.user.groups.filter(name='HR Manager').exists()
        )


class IsEmployeeOwnerOrAdminOrHR(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.is_staff:
            return True
        if request.user.groups.filter(name='HR Manager').exists():
            return True
        return obj.employee.user == request.user