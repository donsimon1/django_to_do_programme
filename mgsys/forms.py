from django import forms
from .models import Contact
from .models import Employee


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['subject', 'message', 'sender', 'cc_myself']

        widgets = {
            "subject": forms.TextInput(attrs={
                "class": "w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-blue-500 focus:outline-none",
                "placeholder": "Enter subject"
            }),
            "message": forms.Textarea(attrs={
                "class": "w-full border border-gray-300 rounded-lg px-4 py-2 h-32 focus:ring-2 focus:ring-blue-500 focus:outline-none",
                "placeholder": "Enter message"
            }),
            "sender": forms.EmailInput(attrs={
                "class": "w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-blue-500 focus:outline-none",
                "placeholder": "Email"
            }),
            "cc_myself": forms.CheckboxInput(attrs={
                "class": "h-4 w-4 text-blue-600 border-gray-300 rounded focus:ring-2 focus:ring-blue-500"
            }),

        }


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['first_name', 'last_name', 'photo',
                  'designation', 'email_address', 'phone_number']

        widgets = {
            "first_name": forms.TextInput(attrs={
                "class": "w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-blue-500 focus:outline-none",
                "placeholder": "First Name"
            }),
            "last_name": forms.TextInput(attrs={
                "class": "w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-blue-500 focus:outline-none",
                "placeholder": "Last Name"
            }),
            "photo": forms.FileInput(attrs={
                "class": "w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-blue-500 focus:outline-none",
            }),
            "designation": forms.TextInput(attrs={
                "class": "w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-blue-500 focus:outline-none",
                "placeholder": "Designation"
            }),
            "email_address": forms.EmailInput(attrs={
                "class": "w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-blue-500 focus:outline-none",
                "placeholder": "Email Address"
            }),
            "phone_number": forms.TextInput(attrs={
                "class": "w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-blue-500 focus:outline-none",
                "placeholder": "Phone Number"
            }),
            
        }
