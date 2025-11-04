from django.urls import path
from . import views

urlpatterns = [
    path('student/<str:roll>/<int:semester_id>/', views.student_result_view, name='student_result'),
    path('student/<str:roll>/cgpa/', views.student_cgpa_view, name='student_cgpa'),

]
