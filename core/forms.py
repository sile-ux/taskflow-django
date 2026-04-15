from django import forms
from tasks.models import Task


class TaskSubmissionForm(forms.ModelForm):
    class Meta:
        model = Task

        fields = ['image_proof', 'file_proof']

        widgets = {
            'image_proof': forms.ClearableFileInput(attrs={
                'class': 'block w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4'
                        ' file:rounded-full file:border-0 file:text-sm file:font-semibold '
                         'file:bg-sky-50 file:text-sky-700 hover:file:bg-sky-100',
                'accept': 'image/*'
            }),
            'file_proof': forms.ClearableFileInput(attrs={
                'class': 'block w-full text-sm text-gray-500 file:mr-4 file:py-2'
                         ' file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-red-50 file:text-red-700 hover:file:bg-red-100',
                'accept': '.pdf'
            }),
        }