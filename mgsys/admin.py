from django.contrib import admin
from .models import Contact
from .models import Employee


class ContactAdmin(admin.ModelAdmin):
    list_display = ('subject', 'sender', 'cc_myself')
    list_per_page = 5


class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email_address',
                    'phone_number', 'designation')
    search_fields = ('first_name', 'last_name')

# Register your models here.


admin.site.register(Contact, ContactAdmin)
admin.site.register(Employee, EmployeeAdmin)
