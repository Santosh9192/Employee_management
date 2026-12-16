from django.shortcuts import render
from django.views.generic import TemplateView


class IndexView(TemplateView):
    template_name = 'dashboard.html'


class LoginView(TemplateView):
    template_name = 'login.html'


class RegisterView(TemplateView):
    template_name = 'register.html'


class EmployeesView(TemplateView):
    template_name = 'employees.html'


class DepartmentsView(TemplateView):
    template_name = 'departments.html'


class AttendanceView(TemplateView):
    template_name = 'attendance.html'


class LeavesView(TemplateView):
    template_name = 'leaves.html'