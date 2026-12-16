from rest_framework import serializers
from .models import Department


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ['id', 'department_name', 'department_code', 'description', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

    def validate_department_name(self, value):
        if Department.objects.filter(department_name=value).exclude(pk=self.instance.pk if self.instance else None).exists():
            raise serializers.ValidationError('Department name must be unique.')
        return value

    def validate_department_code(self, value):
        if Department.objects.filter(department_code=value).exclude(pk=self.instance.pk if self.instance else None).exists():
            raise serializers.ValidationError('Department code must be unique.')
        return value