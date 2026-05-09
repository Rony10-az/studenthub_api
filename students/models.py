from django.db import models
from courses.models import Course

class Student(models.Model):
    name = models.CharField(max_length=150)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=255)
    enrollment_date = models.DateField()
    is_active = models.BooleanField(default=True)
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='students'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name