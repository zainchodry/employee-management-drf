from django.db import models
from accounts.models import User



class Department(models.Model):
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    


class Role(models.Model):
    name = models.CharField(max_length=255)
    def __str__(self):
        return self.name
    



class Employee(models.Model):
    firstname = models.CharField(max_length=255)
    lastname = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    salary = models.IntegerField()
    bonus = models.IntegerField()
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    hire_date = models.DateTimeField(auto_now_add=True)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)


    def __str__(self):
        return "%s %s %s" %(self.firstname, self.lastname, self.email)
    


