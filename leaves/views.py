from django.utils import timezone
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django_filters.rest_framework import DjangoFilterBackend
from .models import LeaveRequest
from .serializers import LeaveRequestSerializer
from .filters import LeaveRequestFilter
from .permissions import IsEmployeeOwnerOrAdminOrHR, IsHROrAdmin


class LeaveListCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_class = LeaveRequestFilter

    def filter_queryset(self, queryset, filterset):
        return filterset.qs if filterset.is_valid() else queryset

    def get(self, request):
        # Employees can only see their own leave requests
        if request.user.is_staff or request.user.groups.filter(name='HR Manager').exists():
            leaves = LeaveRequest.objects.all()
        else:
            if hasattr(request.user, 'employee'):
                leaves = LeaveRequest.objects.filter(employee=request.user.employee)
            else:
                leaves = LeaveRequest.objects.none()
        queryset = self.filter_queryset(leaves, LeaveRequestFilter(request.GET, queryset=leaves))
        from config.pagination import StandardPagination
        paginator = StandardPagination()
        result_page = paginator.paginate_queryset(queryset, request)
        serializer = LeaveRequestSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)

    def post(self, request):
        serializer = LeaveRequestSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            # Set the employee from the authenticated user
            if hasattr(request.user, 'employee'):
                serializer.save(employee=request.user.employee)
            else:
                return Response({'error': 'User has no employee profile.'}, status=status.HTTP_400_BAD_REQUEST)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LeaveRetrieveUpdateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self, pk):
        try:
            return LeaveRequest.objects.get(pk=pk)
        except LeaveRequest.DoesNotExist:
            return Response({'error': 'Not found.'}, status=status.HTTP_404_NOT_FOUND)

    def get(self, request, pk):
        leave = self.get_object(pk)
        if isinstance(leave, Response):
            return leave
        # Check permissions
        if not request.user.is_staff and not request.user.groups.filter(name='HR Manager').exists():
            if leave.employee.user != request.user:
                return Response({'error': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
        serializer = LeaveRequestSerializer(leave)
        return Response(serializer.data)

    def patch(self, request, pk):
        leave = self.get_object(pk)
        if isinstance(leave, Response):
            return leave
        # Check permissions - only HR/Admin can modify status
        if not request.user.is_staff and not request.user.groups.filter(name='HR Manager').exists():
            return Response({'error': 'Only HR/Admin can modify leave requests.'}, status=status.HTTP_403_FORBIDDEN)
        serializer = LeaveRequestSerializer(leave, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LeaveApproveView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsHROrAdmin]

    def post(self, request, pk):
        try:
            leave = LeaveRequest.objects.get(pk=pk)
        except LeaveRequest.DoesNotExist:
            return Response({'error': 'Not found.'}, status=status.HTTP_404_NOT_FOUND)
        # Validate state transition
        if leave.status != 'Pending':
            return Response({'error': 'Only pending leave requests can be approved.'}, status=status.HTTP_400_BAD_REQUEST)
        leave.status = 'Approved'
        leave.reviewed_by = request.user
        leave.reviewed_at = timezone.now()
        leave.save()
        return Response({'status': 'Approved'})


class LeaveRejectView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsHROrAdmin]

    def post(self, request, pk):
        try:
            leave = LeaveRequest.objects.get(pk=pk)
        except LeaveRequest.DoesNotExist:
            return Response({'error': 'Not found.'}, status=status.HTTP_404_NOT_FOUND)
        # Validate state transition
        if leave.status != 'Pending':
            return Response({'error': 'Only pending leave requests can be rejected.'}, status=status.HTTP_400_BAD_REQUEST)
        leave.status = 'Rejected'
        leave.reviewed_by = request.user
        leave.reviewed_at = timezone.now()
        leave.save()
        return Response({'status': 'Rejected'})


class LeaveCancelView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        try:
            leave = LeaveRequest.objects.get(pk=pk)
        except LeaveRequest.DoesNotExist:
            return Response({'error': 'Not found.'}, status=status.HTTP_404_NOT_FOUND)
        # Employees can only cancel their own pending requests
        if not request.user.is_staff and not request.user.groups.filter(name='HR Manager').exists():
            if leave.employee.user != request.user:
                return Response({'error': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
            if leave.status != 'Pending':
                return Response({'error': 'Only pending leave requests can be cancelled.'}, status=status.HTTP_400_BAD_REQUEST)
        leave.status = 'Cancelled'
        leave.save()
        return Response({'status': 'Cancelled'})