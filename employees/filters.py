import django_filters
from .models import Employee


class EmployeeFilter(django_filters.FilterSet):
    department = django_filters.NumberFilter(field_name='department')
    designation = django_filters.CharFilter(field_name='designation', lookup_expr='icontains')
    employment_status = django_filters.ChoiceFilter(choices=Employee.EMPLOYMENT_STATUS_CHOICES)
    employment_type = django_filters.ChoiceFilter(choices=Employee.EMPLOYMENT_TYPE_CHOICES)
    date_of_joining = django_filters.DateFilter(field_name='date_of_joining')
    date_of_joining__gte = django_filters.DateFilter(field_name='date_of_joining', lookup_expr='gte')
    date_of_joining__lte = django_filters.DateFilter(field_name='date_of_joining', lookup_expr='lte')

    class Meta:
        model = Employee
        fields = ['department', 'designation', 'employment_status', 'employment_type', 'date_of_joining']