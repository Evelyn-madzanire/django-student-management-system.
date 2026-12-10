from django.db import models
class Student(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    email = models.EmailField()
    grade = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.name} {self.surname}"
# Create your models here.
