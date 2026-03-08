from django.shortcuts import get_object_or_404, redirect, render
from .forms import ContactForm
from django.contrib import messages
from .forms import EmployeeForm
from .models import Employee


# Create your views here.


def index(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request, "Your message has been sent successfully.")

            form = ContactForm()  # Clear the form after saving
    else:
        form = ContactForm()

    return render(request, "mgsys/index.html", {"form": form})


def create_employee(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Employee created successfully.")
            # return redirect('employees_list')
            form = EmployeeForm()  # Clear the form after saving
    else:
        form = EmployeeForm()
    return render(request, "mgsys/create_employee.html", {"form": form})


def employees_list(request):
    employees = Employee.objects.all()
    return render(request, "mgsys/employees_list.html", {"employees": employees})


def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    context = {
        'employee': employee
    }
    return render(request, "mgsys/employee_detail.html", context)
