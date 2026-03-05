from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path("create_employee/", views.create_employee, name="create_employee"),
    path("employees_list/", views.employees_list, name="employees_list"),
    path("employee_detail/<int:pk>/",
         views.employee_detail, name="employee_detail"),
]
