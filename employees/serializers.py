from rest_framework import serializers
from .models import Employee
from departments.models import Department


class EmployeeSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source='department.department_name', read_only=True)
    department_code = serializers.CharField(source='department.department_code', read_only=True)
    leave_balance = serializers.SerializerMethodField()

    class Meta:
        model = Employee
        fields = [
            'id', 'employee_code', 'user', 'first_name', 'last_name', 'email',
            'phone_number', 'date_of_birth', 'gender', 'address', 'department',
            'designation', 'date_of_joining', 'employment_type', 'salary',
            'employment_status', 'created_at', 'updated_at',
            'department_name', 'department_code', 'leave_balance'
        ]
        read_only_fields = [
            'user', 'salary', 'employment_status', 'department',
            'created_at', 'updated_at', 'leave_balance'
        ]

    def get_leave_balance(self, obj):
        return obj.get_leave_balance()

    def validate_salary(self, value):
        if value < 0:
            raise serializers.ValidationError('Salary cannot be negative.')
        return value

    def validate_date_of_joining(self, value):
        from django.utils import timezone
        if value > timezone.now().date():
            raise serializers.ValidationError('Joining date cannot be in the future.')
        return value

    def validate(self, data):
        # Employee cannot change department, salary, or employment status unless HR/Admin
        request = self.context.get('request')
        if request and hasattr(request, 'user') and request.user.is_authenticated:
            user = request.user
            # Check if user has employee profile
            if hasattr(user, 'employee'):
                employee = user.employee
                # Regular employees can only update personal info, not salary/role/department
                if not user.is_staff and not user.groups.filter(name='HR Manager').exists():
                    read_only_fields = ['salary', 'employment_status', 'department']
                    for field in read_only_fields:
                        if field in data:
                            raise serializers.ValidationError(
                                {field: 'This field cannot be modified by regular employees.'}
                            )
        return data


class EmployeeDetailSerializer(serializers.ModelSerializer):
    """Extended serializer with leave balance and attendance summary."""
    department_name = serializers.CharField(source='department.department_name', read_only=True)
    department_code = serializers.CharField(source='department.department_code', read_only=True)
    leave_balance = serializers.SerializerMethodField()
    recent_attendance = serializers.SerializerMethodField()

    class Meta:
        model = Employee
        fields = [
            'id', 'employee_code', 'first_name', 'last_name', 'email',
            'phone_number', 'date_of_birth', 'gender', 'address', 'department',
            'designation', 'date_of_joining', 'employment_type', 'salary',
            'employment_status', 'created_at', 'updated_at',
            'department_name', 'department_code', 'leave_balance', 'recent_attendance'
        ]

    def get_leave_balance(self, obj):
        return obj.get_leave_balance()

    def get_recent_attendance(self, obj):
        from attendance.models import Attendance
        recent = Attendance.objects.filter(employee=obj).order_by('-attendance_date')[:5]
        return [
            {
                'date': a.attendance_date,
                'status': a.status,
                'check_in': str(a.check_in) if a.check_in else None,
                'check_out': str(a.check_out) if a.check_out else None,
            }
            for a in recent
        ]