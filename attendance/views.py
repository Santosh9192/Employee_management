from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django_filters.rest_framework import DjangoFilterBackend
from .models import Attendance
from .serializers import AttendanceSerializer
from .filters import AttendanceFilter
from .permissions import IsAdminOrHR


class AttendanceListCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_class = AttendanceFilter

    def get(self, request):
        # Employees can only see their own attendance
        if request.user.is_staff or request.user.groups.filter(name='HR Manager').exists():
            attendances = Attendance.objects.all()
        else:
            # Employee can only see their own attendance
            if hasattr(request.user, 'employee'):
                attendances = Attendance.objects.filter(employee=request.user.employee)
            else:
                attendances = Attendance.objects.none()
        queryset = self.filter_queryset(attendances, AttendanceFilter(request.GET, queryset=attendances))
        from config.pagination import StandardPagination
        paginator = StandardPagination()
        result_page = paginator.paginate_queryset(queryset, request)
        serializer = AttendanceSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)

    def post(self, request):
        serializer = AttendanceSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def filter_queryset(self, queryset, filterset):
        return filterset.qs if filterset.is_valid() else queryset


class AttendanceRetrieveUpdateDeleteView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self, pk):
        try:
            return Attendance.objects.get(pk=pk)
        except Attendance.DoesNotExist:
            return Response({'error': 'Not found.'}, status=status.HTTP_404_NOT_FOUND)

    def get(self, request, pk):
        attendance = self.get_object(pk)
        if isinstance(attendance, Response):
            return attendance
        # Check if user has permission to view this attendance
        if not request.user.is_staff and not request.user.groups.filter(name='HR Manager').exists():
            if hasattr(request.user, 'employee'):
                if attendance.employee != request.user.employee:
                    return Response({'error': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
        serializer = AttendanceSerializer(attendance)
        return Response(serializer.data)

    def patch(self, request, pk):
        attendance = self.get_object(pk)
        if isinstance(attendance, Response):
            return attendance
        # Check permissions
        if not request.user.is_staff and not request.user.groups.filter(name='HR Manager').exists():
            if not hasattr(request.user, 'employee') or attendance.employee != request.user.employee:
                return Response({'error': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
        serializer = AttendanceSerializer(attendance, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        attendance = self.get_object(pk)
        if isinstance(attendance, Response):
            return attendance
        if not request.user.is_staff and not request.user.groups.filter(name='HR Manager').exists():
            return Response({'error': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
        attendance.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)