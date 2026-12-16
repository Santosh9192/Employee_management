from django.db import models
from django.core.exceptions import ValidationError


class Department(models.Model):
    department_name = models.CharField(max_length=100, unique=True)
    department_code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['department_name']
        indexes = [
            models.Index(fields=['department_code']),
        ]

    def __str__(self):
        return f"{self.department_name} ({self.department_code})"

    def delete(self, *args, **kwargs):
        if self.employees.exists():
            raise ValidationError(
                "Cannot delete a department that has employees assigned. "
                "Reassign employees first."
            )
        super().delete(*args, **kwargs)