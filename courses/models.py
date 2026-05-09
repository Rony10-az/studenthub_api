from django.db import models

class Course(models.Model):
    name = models.CharField(max_length=150)
    teacher = models.CharField(max_length=150)
    description = models.TextField()
    credits = models.IntegerField()
    is_active = models.BooleanField(default=True)
    start_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name