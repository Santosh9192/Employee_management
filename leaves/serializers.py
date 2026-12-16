from rest_framework import serializers
from .models import LeaveRequest


class LeaveRequestSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source='employee.get_full_name', read_only=True)

    class Meta:
        model = LeaveRequest
        fields = [
            'id', 'employee', 'employee_name', 'leave_type', 'start_date',
            'end_date', 'reason', 'status', 'reviewed_by', 'reviewed_at',
            'admin_remarks', 'created_at', 'updated_at'
        ]
        read_only_fields = ('employee', 'reviewed_by', 'reviewed_at', 'admin_remarks')

    def validate(self, data):
        # Validate date range
        if data['end_date'] < data['start_date']:
            raise serializers.ValidationError(
                'End date cannot be earlier than start date.'
            )
        # Check for overlapping leave requests
        employee = data['employee']
        start_date = data['start_date']
        end_date = data['end_date']
        overlapping = LeaveRequest.objects.filter(
            employee=employee,
            start_date__lte=end_date,
            end_date__gte=start_date,
        ).exclude(pk=self.instance.pk if self.instance else None)
        if overlapping.exists():
            raise serializers.ValidationError(
                'Overlapping leave request exists. '
                'An employee cannot have overlapping leave requests.'
            )
        return data