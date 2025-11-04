from django.shortcuts import render, get_object_or_404
from .models import Student, Result, Semester

def student_result_view(request, roll, semester_id):
    student = get_object_or_404(Student, roll=roll)
    semester = get_object_or_404(Semester, id=semester_id)
    results = Result.objects.filter(student=student, semester=semester)

    total_credit = 0
    total_grade_points = 0
    for res in results:
        total_credit += res.course.credit
        total_grade_points += res.grade_point * res.course.credit

    gpa = round(total_grade_points / total_credit, 2) if total_credit else 0

    context = {
        'student': student,
        'semester': semester,
        'results': results,
        'gpa': gpa
    }
    return render(request, 'results/student_result.html', context)


from django.shortcuts import render, get_object_or_404
from .models import Student, Result, Semester

def student_cgpa_view(request, roll):
    student = get_object_or_404(Student, roll=roll)
    semesters = Semester.objects.all().order_by('id')
    
    semester_results = []
    total_credit = 0
    total_weighted_gpa = 0

    for sem in semesters:
        results = Result.objects.filter(student=student, semester=sem)
        if not results.exists():
            continue

        sem_credit = 0
        sem_weighted_gpa = 0

        for res in results:
            sem_credit += res.course.credit
            sem_weighted_gpa += res.grade_point * res.course.credit

        gpa = round(sem_weighted_gpa / sem_credit, 2) if sem_credit else 0
        semester_results.append({
            'semester': sem,
            'gpa': gpa
        })

        total_credit += sem_credit
        total_weighted_gpa += sem_weighted_gpa

    cgpa = round(total_weighted_gpa / total_credit, 2) if total_credit else 0

    context = {
        'student': student,
        'semester_results': semester_results,
        'cgpa': cgpa,
    }
    return render(request, 'results/student_cgpa.html', context)
