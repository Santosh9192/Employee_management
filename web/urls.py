from django.urls import path
from . import views

urlpatterns = [
    path('', views.IndexView.as_view(), name='home'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('register/', views.RegisterView.as_view(), name='register'),
    path('employees/', views.EmployeesView.as_view(), name='employees'),
    path('departments/', views.DepartmentsView.as_view(), name='departments'),
    path('attendance/', views.AttendanceView.as_view(), name='attendance'),
    path('leaves/', views.LeavesView.as_view(), name='leaves'),
]