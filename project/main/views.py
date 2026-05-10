from django.shortcuts import render, redirect
from .models import Course, Student


def home(request):
    courses = Course.objects.all()
    students = Student.objects.all()
    return render(request, 'index.html', {'courses': courses, 'students': students})


def course_filter(request, course_id):
    course = Course.objects.filter(id=course_id).first()

    if not course:
        return redirect('home')

    students = Student.objects.filter(course=course)
    courses = Course.objects.all()
    return render(request, 'index.html', {'courses': courses, 'students': students, 'selected_course': course})


def student_detail(request, student_id):
    student = Student.objects.filter(id=student_id).first()

    if not student:
        return redirect('home')

    return render(request, 'detail.html', {'student': student})