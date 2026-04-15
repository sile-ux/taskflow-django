from django import forms
from .models import Task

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

class TaskProofForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['image_proof', 'file_proof']