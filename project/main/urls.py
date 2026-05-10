from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('course/<int:course_id>/', views.course_filter, name='course_filter'),
    path('student/<int:student_id>/', views.student_detail, name='student_detail'),
]