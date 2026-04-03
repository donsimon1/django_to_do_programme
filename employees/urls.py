from django.urls import path
from employees import views

urlpatterns = [
    path('', views.home, name='home'),
    path('modal/', views.modal, name='modal'),
    path('<int:pk>/', views.employee_details, name='employee_detail')
]
