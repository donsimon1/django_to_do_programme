from django.contrib import admin
from courses.models import Course

class CourseAdmin(admin.ModelAdmin):
  list_display = ('title', 'description', 'duration', 'instructor' )
# Register your models here.

admin.site.register(Course, CourseAdmin)
