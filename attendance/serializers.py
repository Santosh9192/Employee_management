from rest_framework import serializers
from .models import Attendance


class AttendanceSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source='employee.get_full_name', read_only=True)

    class Meta:
        model = Attendance
        fields = [
            'id', 'employee', 'employee_name', 'attendance_date',
            'check_in', 'check_out', 'status', 'remarks',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['employee', 'employee_name', 'created_at', 'updated_at']

    def validate(self, data):
        # Employee can only create their own attendance, not modify others
        request = self.context.get('request')
        if request and hasattr(request, 'user'):
            user = request.user
            employee = data.get('employee')
            # If creating, employee must be the requesting user's employee
            if not self.instance:  # Creating new
                if employee and employee.user != user:
                    raise serializers.ValidationError(
                        'Employees can only create attendance for themselves.'
                    )
            # If modifying, only authorized users can change status/time
            if self.instance and employee and employee.user != user and not user.is_staff:
                raise serializers.ValidationError(
                    'You can only modify your own attendance records.'
                )
        return data