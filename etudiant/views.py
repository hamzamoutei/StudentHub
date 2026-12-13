from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import StudentRegistrationForm
from .models import Student


def add_show(request):
    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student added successfully.")
            return redirect("addandshow")
    else:
        form = StudentRegistrationForm()

    students = Student.objects.all()
    return render(
        request,
        "etudiant/addandshow.html",
        {"form": form, "students": students, "student_count": students.count()},
    )


def update_data(request, id):
    student = get_object_or_404(Student, pk=id)
    if request.method == "POST":
        form = StudentRegistrationForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student details updated.")
            return redirect("addandshow")
    else:
        form = StudentRegistrationForm(instance=student)

    return render(request, "etudiant/updatestudent.html", {"form": form, "student": student})


@require_POST
def delete_data(request, id):
    student = get_object_or_404(Student, pk=id)
    student.delete()
    messages.success(request, "Student deleted.")
    return redirect("addandshow")
