from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    age = models.IntegerField()
    salary = models.IntegerField()
    department = models.CharField(max_length=100)
    

    
