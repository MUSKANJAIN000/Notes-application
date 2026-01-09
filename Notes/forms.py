from django import forms
from . models import Notes
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class Registrationform(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class Loginform(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

class Notesform(forms.ModelForm):
    class Meta:
        model = Notes
        fields = ['subject', 'topic', 'title', 'description']
