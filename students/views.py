from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Student

@login_required
def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})
# Create your views here.
@login_required
def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        surname = request.POST['surname']
        email = request.POST['email']
        grade = request.POST['grade']

        Student.objects.create(
            name=name,
            surname=surname,
            email=email,
            grade=grade
        )

        return redirect('student_list')

    return render(request, 'students/add_student.html')
@login_required
def edit_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == 'POST':
        student.name = request.POST['name']
        student.surname = request.POST['surname']
        student.email = request.POST['email']
        student.grade = request.POST['grade']
        student.save()

        return redirect('student_list')

    return render(request, 'students/edit_student.html', {'student': student})

@login_required
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()

    return redirect('student_list')