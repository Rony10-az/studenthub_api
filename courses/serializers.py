from rest_framework import serializers
from .models import Course

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = [
            'id',
            'name',
            'teacher',
            'description',
            'credits',
            'is_active',
            'start_date',
            'created_at'
        ]