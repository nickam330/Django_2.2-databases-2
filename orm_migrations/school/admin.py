from django.contrib import admin

from .models import Teacher, TeacherStudent, Student


class TeacherStudentInline(admin.TabularInline):
    model = TeacherStudent
    extra = 0


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'group']
    inlines = [TeacherStudentInline, ]


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['name', 'subject']
