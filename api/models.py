from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    profile = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    address = models.TextField()
    salary = models.IntegerField()
    joiningdate = models.DateField()
    managername = models.CharField(max_length=100)

    def __str__(self):
        return self.name + " | " + self.email