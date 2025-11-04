from django.contrib import admin
from .models import Department, Semester, Course, Student, Result


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('id',)
    list_per_page = 10


@admin.register(Semester)
class SemesterAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('id',)
    list_per_page = 10


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'code', 'title', 'credit')
    search_fields = ('code', 'title')
    list_filter = ('credit',)
    ordering = ('id',)
    list_per_page = 10


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'roll', 'department', 'session')
    search_fields = ('user__username', 'roll', 'session')
    list_filter = ('department', 'session')
    ordering = ('id',)
    list_per_page = 10


@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'student', 'course', 'semester',
        'assignment_marks', 'class_test_marks',
        'mid_marks', 'final_marks',
        'total_marks', 'grade_point'
    )
    search_fields = ('student__user__username', 'course__title', 'semester__name')
    list_filter = ('semester', 'course')
    ordering = ('id',)
    list_per_page = 10

    # Read-only fields for computed properties
    readonly_fields = ('total_marks', 'grade_point')
