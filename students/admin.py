from django.contrib import admin
from students.models import Student

class StudentAdmin(admin.ModelAdmin):
  list_display = ('student_number', 'first_name', 'last_name', 'email', 'field_of_study')

# Register your models here.
admin.site.register(Student, StudentAdmin)
