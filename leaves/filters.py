import django_filters
from .models import LeaveRequest


class LeaveRequestFilter(django_filters.FilterSet):
    employee = django_filters.NumberFilter(field_name='employee')
    leave_type = django_filters.ChoiceFilter(choices=LeaveRequest.LEAVE_TYPE_CHOICES)
    status = django_filters.ChoiceFilter(choices=LeaveRequest.STATUS_CHOICES)
    start_date = django_filters.DateFilter(field_name='start_date')
    end_date = django_filters.DateFilter(field_name='end_date')
    start_date__gte = django_filters.DateFilter(field_name='start_date', lookup_expr='gte')
    start_date__lte = django_filters.DateFilter(field_name='start_date', lookup_expr='lte')
    end_date__gte = django_filters.DateFilter(field_name='end_date', lookup_expr='gte')
    end_date__lte = django_filters.DateFilter(field_name='end_date', lookup_expr='lte')

    class Meta:
        model = LeaveRequest
        fields = ['employee', 'leave_type', 'status', 'start_date', 'end_date']