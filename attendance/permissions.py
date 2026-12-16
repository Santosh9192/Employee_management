from rest_framework import permissions


class IsAdminOrHR(permissions.BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_staff
            or request.user.groups.filter(name='HR Manager').exists()
        )


class IsEmployeeOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # Employee can only view/modify their own attendance
        if hasattr(obj, 'employee') and hasattr(request.user, 'employee'):
            return obj.employee.user == request.user
        return False