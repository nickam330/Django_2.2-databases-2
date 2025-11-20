from django.views.generic import ListView
from django.shortcuts import render

from school.models import Student


def students_list(request):
    ordering = 'group'
    template = 'school/students_list.html'
    students = Student.objects.all().order_by(ordering)
    context = {'students': students}

    return render(request, template, context)
