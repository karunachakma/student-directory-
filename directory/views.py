from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentForm


def home(request):
    students = Student.objects.all()
    return render(request, 'home.html', {'students': students})


def add_student(request):
    form = StudentForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('home')

    return render(request, 'add_student.html', {'form': form})