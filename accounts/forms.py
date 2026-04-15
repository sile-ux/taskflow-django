from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class InscriptionForm(UserCreationForm):
    first_name = forms.CharField(max_length=100, required=True, label="Prénom")
    last_name = forms.CharField(max_length=100, required=True, label="Nom")
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=20, required=True, label="Téléphone")
    address = forms.CharField(widget=forms.Textarea(attrs={'rows': 2}), label="Adresse")

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=User.ROLE_CHOICES, required=True)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email', 'role')

class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email', 'role')

        