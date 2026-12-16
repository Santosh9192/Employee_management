from django.urls import path
from .views import EmployeeListCreateView, EmployeeRetrieveUpdateDeleteView, EmployeeExportView

urlpatterns = [
    path('', EmployeeListCreateView.as_view(), name='employee-list-create'),
    path('export/', EmployeeExportView.as_view(), name='employee-export'),
    path('<int:pk>/', EmployeeRetrieveUpdateDeleteView.as_view(), name='employee-detail'),
]