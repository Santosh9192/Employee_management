from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import PageNumberPagination
from .models import Employee
from .serializers import EmployeeSerializer, EmployeeDetailSerializer
from .filters import EmployeeFilter
from .permissions import IsAdminOrHR, IsEmployeeOwner
import csv
from django.http import HttpResponse


class StandardPagination(PageNumberPagination):
    page_size = 10
    max_page_size = 100
    page_size_query_param = 'page_size'


class EmployeeListCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_class = EmployeeFilter
    pagination_class = StandardPagination

    def get(self, request):
        employees = Employee.objects.all()
        queryset = self.filter_queryset(employees, EmployeeFilter(request.GET, queryset=employees))
        paginator = StandardPagination()
        result_page = paginator.paginate_queryset(queryset, request)
        serializer = EmployeeSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)

    def post(self, request):
        serializer = EmployeeSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def filter_queryset(self, queryset, filterset):
        return filterset.qs if filterset.is_valid() else queryset


class EmployeeRetrieveUpdateDeleteView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsAdminOrHR]

    def get_object(self, pk):
        try:
            return Employee.objects.get(pk=pk)
        except Employee.DoesNotExist:
            return Response({'error': 'Not found.'}, status=status.HTTP_404_NOT_FOUND)

    def get(self, request, pk):
        employee = self.get_object(pk)
        if isinstance(employee, Response):
            return employee
        serializer = EmployeeDetailSerializer(employee)
        return Response(serializer.data)

    def put(self, request, pk):
        employee = self.get_object(pk)
        if isinstance(employee, Response):
            return employee
        serializer = EmployeeSerializer(employee, data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        employee = self.get_object(pk)
        if isinstance(employee, Response):
            return employee
        serializer = EmployeeSerializer(employee, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        employee = self.get_object(pk)
        if isinstance(employee, Response):
            return employee
        employee.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class EmployeeExportView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="employees.csv"'

        writer = csv.writer(response)
        writer.writerow([
            'ID', 'Employee Code', 'First Name', 'Last Name', 'Email',
            'Department', 'Designation', 'Employment Type', 'Status',
            'Date of Joining'
        ])

        for emp in Employee.objects.all():
            writer.writerow([
                emp.id, emp.employee_code, emp.first_name, emp.last_name,
                emp.email, emp.department.department_name, emp.designation,
                emp.employment_type, emp.employment_status, emp.date_of_joining
            ])
        return response