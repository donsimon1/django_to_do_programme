from django.shortcuts import render, redirect
from .forms import CourseForm


def coursehome(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("coursehome")  # adjust to your course list view
    else:
        form = CourseForm()
    return render(request, "courses/coursehome.html", {"form": form})
