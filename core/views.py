from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated,AllowAny
from .models import Department, Role, Employee
from .serializers import DepartmentSerializer, RoleSerializer, EmployeeSerializer




class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [AllowAny]



class RoleViewSet(viewsets.ModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [IsAuthenticated]

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.role == 'employee':
            return Employee.objects.filter(user_id=self.request.user)
        return Employee.objects.all()

    def perform_create(self, serializer):
        return serializer.save(user_id=self.request.user)
