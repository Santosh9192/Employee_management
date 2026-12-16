from django.contrib import admin
from .models import Attendance

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('employee', 'attendance_date', 'status', 'check_in', 'check_out')
    list_filter = ('status', 'attendance_date')
    search_fields = ('employee__employee_code',)
    ordering = ('-attendance_date',)