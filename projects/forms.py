from django import forms

from tasks.models import Task
from .models import Project

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(
                attrs={'class': 'w-full p-3 border rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none'}),
            'description': forms.Textarea(attrs={'class': 'w-full p-3 border rounded-lg h-32 outline-none'}),
        }


class TaskCreateForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'assigned_to', 'status', 'due_date']
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date', 'class': 'w-full p-2 border rounded'}),
            'title': forms.TextInput(attrs={'class': 'w-full p-2 border rounded'}),
            'description': forms.Textarea(attrs={'class': 'w-full p-2 border rounded', 'rows': 3}),
            'assigned_to': forms.Select(attrs={'class': 'w-full p-2 border rounded'}),
            'status': forms.Select(attrs={'class': 'w-full p-2 border rounded'}),
        }