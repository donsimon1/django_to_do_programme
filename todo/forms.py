from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['task']
        widgets = {
            'task': forms.TextInput(attrs={
                'class': 'w-full border rounded-md p-3 shadow-sm focus:ring-2 focus:ring-blue-500 focus:outline-none',
                'placeholder': 'Add new Task...', 'name': "task"}),
        } 
