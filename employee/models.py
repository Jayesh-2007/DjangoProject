from django.db import models

# Create your models here.
class Employee(models.Model):
    id = models.IntegerField(primary_key=True)
    first_name = models.CharField(max_length = 100)
    last_name = models.CharField(max_length = 100)
    email = models.EmailField(max_length = 100,unique = True)
    phone = models.CharField(max_length = 10)
    destination = models.CharField(max_length = 50)
    created_at = models.DateTimeField(auto_now_add = True)
    modified_at = models.DateTimeField(auto_now = True)
    photo = models.ImageField(upload_to='uploads')

    def __str__(self):
        return self.first_name + " " + self.last_name
    
class Student(models.Model):
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
