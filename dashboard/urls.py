from django.urls import path
from .views import DashboardOverviewView, DashboardDepartmentsView, DashboardAttendanceView, DashboardLeavesView, HealthCheckView, SystemInfoView

urlpatterns = [
    path('overview/', DashboardOverviewView.as_view(), name='dashboard-overview'),
    path('departments/', DashboardDepartmentsView.as_view(), name='dashboard-departments'),
    path('attendance/', DashboardAttendanceView.as_view(), name='dashboard-attendance'),
    path('leaves/', DashboardLeavesView.as_view(), name='dashboard-leaves'),
    path('health/', HealthCheckView.as_view(), name='health-check'),
    path('system/', SystemInfoView.as_view(), name='system-info'),
]