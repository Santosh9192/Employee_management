from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError


class Employee(models.Model):
    EMPLOYMENT_TYPE_CHOICES = [
        ('Full-time', 'Full-time'),
        ('Part-time', 'Part-time'),
        ('Contract', 'Contract'),
        ('Intern', 'Intern'),
    ]
    EMPLOYMENT_STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
        ('Resigned', 'Resigned'),
    ]
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    employee_code = models.CharField(max_length=20, unique=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='employee')
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    department = models.ForeignKey(
        'departments.Department', on_delete=models.PROTECT, related_name='employees'
    )
    designation = models.CharField(max_length=100)
    date_of_joining = models.DateField()
    employment_type = models.CharField(max_length=20, choices=EMPLOYMENT_TYPE_CHOICES)
    salary = models.DecimalField(
        max_digits=12, decimal_places=2, default=0.00,
        validators=[MinValueValidator(0)]
    )
    employment_status = models.CharField(
        max_length=20, choices=EMPLOYMENT_STATUS_CHOICES, default='Active'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['first_name', 'last_name']
        indexes = [
            models.Index(fields=['employee_code']),
            models.Index(fields=['email']),
            models.Index(fields=['department']),
        ]

    def clean(self):
        from django.utils import timezone
        if self.date_of_joining and self.date_of_joining > timezone.now().date():
            raise ValidationError({'date_of_joining': 'Joining date cannot be in the future.'})
        if self.salary is not None and self.salary < 0:
            raise ValidationError({'salary': 'Salary cannot be negative.'})

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.employee_code})"

    def get_leave_balance(self):
        """Calculate leave balance for the employee."""
        from leaves.models import LeaveRequest
        from datetime import timedelta
        from django.db.models import F, Sum

        # Total leave entitlement per year (default 20 days)
        total_entitlement = 20
        approved_leaves = LeaveRequest.objects.filter(
            employee=self, status='Approved'
        )
        used_days = 0
        for leave in approved_leaves:
            delta = (leave.end_date - leave.start_date).days + 1
            used_days += delta
        return {
            'total_entitlement': total_entitlement,
            'used_days': used_days,
            'remaining_days': max(0, total_entitlement - used_days),
            'pending_requests': LeaveRequest.objects.filter(
                employee=self, status='Pending'
            ).count()
        }