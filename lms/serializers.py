from rest_framework import serializers
from .models import Course, Lesson

class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ("id", "title", "preview", "description", "owner", "course", "video_url")
        read_only_fields = ("owner",)


class CourseSerializer(serializers.ModelSerializer):
    lessons = LessonSerializer(many=True, read_only=True)

    class Meta:
        model = Course
        fields = ("id", "title", "preview", "description", "owner", "lessons")
        read_only_fields = ("owner",)

