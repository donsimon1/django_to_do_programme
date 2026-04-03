from django import forms
from .models import Course


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title", "description", "duration", "instructor"]
        widgets = {
            "title": forms.TextInput(attrs={
                "class": "w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500"
            }),
            "description": forms.Textarea(attrs={
                "class": "w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500",
                "rows": 4
            }),
            "duration": forms.NumberInput(attrs={
                "class": "w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500"
            }),
            "instructor": forms.TextInput(attrs={
                "class": "w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500"
            }),
        }
