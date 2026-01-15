from django.urls import path, include
from rest_framework import routers
from .views import InstructorViewSet, CourseViewSet, EnrollmentViewSet

router = routers.DefaultRouter()
router.register(r"instructors", InstructorViewSet)
router.register(r"courses", CourseViewSet)
router.register(r"enrollments", EnrollmentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]