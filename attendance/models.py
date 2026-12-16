from django.db import models

class Attendance(models.Model):
    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Half-day', 'Half-day'),
        ('On Leave', 'On Leave'),
    ]

    employee = models.ForeignKey('employees.Employee', on_delete=models.CASCADE, related_name='emp_attendance')
    attendance_date = models.DateField()
    check_in = models.TimeField(blank=True, null=True)
    check_out = models.TimeField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Present')
    remarks = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.check_in and self.check_out and self.check_out <= self.check_in:
            raise ValidationError({'check_out': 'Check-out time must be after check-in time.'})

    class Meta:
        unique_together = ('employee', 'attendance_date')
        ordering = ['-attendance_date']
        indexes = [
            models.Index(fields=['employee', 'attendance_date']),
        ]

    def __str__(self):
        return f"{self.employee} - {self.attendance_date} - {self.status}"