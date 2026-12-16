from rest_framework import permissions


class IsEmployeeOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.user == request.user


class IsAdminOrHR(permissions.BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_staff
            or request.user.groups.filter(name='HR Manager').exists()
        )


class IsSelfOrAbove(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # Employee can view own profile, HR/Admin can view any
        if request.user.is_staff or request.user.groups.filter(name='HR Manager').exists():
            return True
        return obj.user == request.user