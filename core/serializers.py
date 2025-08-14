from rest_framework import serializers
from .models import Department, Role, Employee

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ["id", "name", "location"]

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ["id", "name"]

class EmployeeSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=True)
    salary = serializers.IntegerField(required=True)
    bonus = serializers.IntegerField(required=True)
    phone = serializers.CharField(required=True)
    role = serializers.PrimaryKeyRelatedField(queryset=Role.objects.all())
    department = serializers.PrimaryKeyRelatedField(queryset=Department.objects.all())

    class Meta:
        model = Employee
        fields = "__all__"
        read_only_fields = ("user_id",)

    def validate_email(self, value):
        
        if Employee.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exists.")
        return value

    def validate_phone(self, value):
        if not value.isdigit():
            raise serializers.ValidationError("Phone must contain only digits.")
        if len(value) < 11:
            raise serializers.ValidationError("Phone number must be exactly 11 digits.")
        return value

    def validate(self, attrs):

        if not Role.objects.filter(id=attrs.get("role").id).exists():
            raise serializers.ValidationError({"role": "Role not found."})

        # Ensure department exists
        if not Department.objects.filter(id=attrs.get("department").id).exists():
            raise serializers.ValidationError({"department": "Department not found."})

        # Salary and bonus must be positive
        if attrs.get("salary") < 0 or attrs.get("bonus") < 0:
            raise serializers.ValidationError("Salary and bonus must be greater than 0.")

        # Name must start with a letter
        if not attrs.get("firstname")[0].isalpha() or not attrs.get("lastname")[0].isalpha():
            raise serializers.ValidationError("First and last name must start with a letter.")

        return attrs
