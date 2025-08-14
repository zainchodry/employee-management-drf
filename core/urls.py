from django.urls import path
from . views import *
from rest_framework.routers import DefaultRouter


router = DefaultRouter()

router.register(r'department', DepartmentViewSet, basename='departments')
router.register(r'role', RoleViewSet, basename='roles'),
router.register(r'employee', EmployeeViewSet,basename='employees')


urlpatterns = router.urls


