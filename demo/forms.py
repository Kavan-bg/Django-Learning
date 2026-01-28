# demo/forms.py
from django import forms
from django.contrib.auth.models import User  # Django's built-in User model
from django.contrib.auth.forms import UserCreationForm  # Built-in form for user creation
from .models import Student

# ModelForm (directly connected to DB model)
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'age', 'course']

# Using Django's built-in User model with password handling
# UserCreationForm automatically handles password hashing and validation
class UserForm(UserCreationForm):
    # Add first_name and last_name fields to the form
    first_name = forms.CharField(max_length=100, required=True)
    last_name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User  # Using Django's built-in User model
        # UserCreationForm already includes username, password1, password2
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']
        # password1 = password, password2 = password confirmation

# Normal Form (not directly connected to DB)
class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)
