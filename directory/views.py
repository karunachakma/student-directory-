from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from.forms import StudentForm
from .models import Student


def student_list(request):
    search = request.GET.get("search", "").strip()
    department = request.GET.get("department", "All").strip()

    students = Student.objects.all()

    if search:
        students = students.filter(
            Q(name__icontains=search)
            | Q(student_id__icontains=search)
            | Q(email__icontains=search)
            | Q(batch__icontains=search)
        )

    if department and department != "All":
        students = students.filter(department__iexact=department)

    departments = (
        Student.objects.exclude(department__isnull=True)
        .exclude(department__exact="")
        .values_list("department", flat=True)
        .distinct()
        .order_by("department")
    )

    context = {
        "students": students,
        "search": search,
        "department": department,
        "departments": departments,
    }
    return render(request, "list.html", context)


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, "detail.html", {"student": student})


def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentForm()

    return render(
        request,
        "form.html",
        {"form": form, "title": "Add New Student"},
    )


def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect("student_detail", pk=student.pk)
    else:
        form = StudentForm(instance=student)

    return render(
        request,
        "form.html",
        {"form": form, "title": "Update Student"},
    )


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        return redirect("student_list")

    return render(request, "confirm_delete.html", {"student": student})