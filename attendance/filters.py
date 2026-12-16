import django_filters
from .models import Attendance


class AttendanceFilter(django_filters.FilterSet):
    employee = django_filters.NumberFilter(field_name='employee')
    status = django_filters.ChoiceFilter(choices=Attendance.STATUS_CHOICES)
    date = django_filters.DateFilter(field_name='attendance_date')
    date__gte = django_filters.DateFilter(field_name='attendance_date', lookup_expr='gte')
    date__lte = django_filters.DateFilter(field_name='attendance_date', lookup_expr='lte')
    department = django_filters.NumberFilter(field_name='employee__department')

    class Meta:
        model = Attendance
        fields = ['employee', 'status', 'date', 'department']