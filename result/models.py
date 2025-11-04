from django.db import models
from django.contrib.auth.models import User

class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Semester(models.Model):
    name = models.CharField(max_length=50)  # e.g. 'Spring 2025'

    def __str__(self):
        return self.name


class Course(models.Model):
    code = models.CharField(max_length=10)
    title = models.CharField(max_length=100)
    credit = models.FloatField()

    def __str__(self):
        return f"{self.code} - {self.title}"


class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    session = models.CharField(max_length=20)
    roll = models.CharField(max_length=20, unique=True)
    

    def __str__(self):
        return self.user.get_full_name()


class Result(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE)
    assignment_marks = models.FloatField(default=0)
    class_test_marks = models.FloatField(default=0)
    mid_marks = models.FloatField(default=0)
    final_marks = models.FloatField(default=0)

    @property
    def total_marks(self):
        return self.assignment_marks + self.class_test_marks + self.mid_marks + self.final_marks

    @property
    def grade_point(self):
        total = self.total_marks
        if total >= 80:
            return 4.0
        elif total >= 70:
            return 3.5
        elif total >= 60:
            return 3.0
        elif total >= 50:
            return 2.5
        elif total >= 40:
            return 2.0
        else:
            return 0.0

    def __str__(self):
        return f"{self.student} - {self.course}"
