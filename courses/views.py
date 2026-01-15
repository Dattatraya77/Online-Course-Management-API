from django.shortcuts import render
from .serializers import InstructorSerializer, CourseSerializer, EnrollmentSerializer
from rest_framework.viewsets import ModelViewSet
from .models import *


class InstructorViewSet(ModelViewSet):
    queryset = Instructor.objects.all().order_by("-created_at")
    serializer_class = InstructorSerializer


class CourseViewSet(ModelViewSet):
    queryset = Course.objects.filter(published=True).order_by("-created_at")
    serializer_class = CourseSerializer


class EnrollmentViewSet(ModelViewSet):
    queryset = Enrollment.objects.all().order_by("-enrolled_on")
    serializer_class = EnrollmentSerializer
