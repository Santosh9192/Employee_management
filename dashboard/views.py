import socket
import sys

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from django.db.models import Count, Q, Case, When, IntegerField
from employees.models import Employee
from departments.models import Department
from attendance.models import Attendance
from leaves.models import LeaveRequest
from django.utils import timezone


def check_database():
    """Check if database is responding."""
    try:
        from django.db import connection
        with connection.cursor() as cursor:
            cursor.execute('SELECT 1')
            cursor.fetchone()
        return True
    except Exception:
        return False


def check_redis():
    """Check if Redis is responding (optional)."""
    try:
        import redis
        r = redis.Redis(host='localhost', port=6379, db=0)
        r.ping()
        return True
    except Exception:
        return False  # Redis not critical


def get_system_info():
    """Get basic system information."""
    try:
        import platform
        return {
            'django_version': getattr(platform, 'django_version', '5.2'),
            'python_version': sys.version.split('\'')[0],
        }
    except Exception:
        return {}


class DashboardOverviewView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        total_employees = Employee.objects.count()
        active_employees = Employee.objects.filter(employment_status='Active').count()
        inactive_employees = Employee.objects.filter(employment_status='Inactive').count()
        resigned_employees = Employee.objects.filter(employment_status='Resigned').count()
        total_departments = Department.objects.count()
        return Response({
            'total_employees': total_employees,
            'active_employees': active_employees,
            'inactive_employees': inactive_employees,
            'resigned_employees': resigned_employees,
            'total_departments': total_departments,
        })


class HealthCheckView(APIView):
    """Production health check endpoint."""
    permission_classes = []  # Public endpoint

    def get(self, request):
        checks = {
            'status': 'healthy',
            'database': 'unhealthy' if not check_database() else 'healthy',
            'django': 'ok',
        }

        # Optionally check Redis
        # checks['redis'] = 'healthy' if check_redis() else 'unavailable'

        if checks['database'] != 'healthy':
            checks['status'] = 'unhealthy'

        status_code = 503 if checks['status'] != 'healthy' else 200
        return Response(checks, status=status_code)


class SystemInfoView(APIView):
    """System information for debugging."""
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        return Response(get_system_info())


class DashboardDepartmentsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        departments = Department.objects.annotate(
            employee_count=Count('employees')
        )
        data = [
            {'id': d.id, 'name': d.department_name, 'employee_count': d.employee_count}
            for d in departments
        ]
        return Response(data)


class DashboardAttendanceView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        today = timezone.now().date()
        present = Attendance.objects.filter(attendance_date=today, status='Present').count()
        absent = Attendance.objects.filter(attendance_date=today, status='Absent').count()
        half_day = Attendance.objects.filter(attendance_date=today, status='Half-day').count()
        on_leave = Attendance.objects.filter(attendance_date=today, status='On Leave').count()
        return Response({
            'today_present': present,
            'today_absent': absent,
            'today_half_day': half_day,
            'today_on_leave': on_leave,
        })


class DashboardLeavesView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        pending = LeaveRequest.objects.filter(status='Pending').count()
        approved = LeaveRequest.objects.filter(status='Approved').count()
        rejected = LeaveRequest.objects.filter(status='Rejected').count()
        cancelled = LeaveRequest.objects.filter(status='Cancelled').count()
        return Response({
            'pending_leaves': pending,
            'approved_leaves': approved,
            'rejected_leaves': rejected,
            'cancelled_leaves': cancelled,
        })