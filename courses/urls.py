from django.urls import path
from . import views

urlpatterns = [
    path('', views.coursehome, name='coursehome')
]
