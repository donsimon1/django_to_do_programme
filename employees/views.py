
from django.shortcuts import get_object_or_404, render
from employees.models import Employee


# Create your views here.


def home(request):
    employees = Employee.objects.all()
    print(employees)
    context = {
        'employees': employees,
    }
    return render(request, 'employees/home.html', context)


def employee_details(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    context = {
        'employee': employee
    }
    return render(request, 'employees/employee_details.html', context)

def modal(request):
    return render(request, 'employees/modal.html')
