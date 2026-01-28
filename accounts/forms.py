"""
ACCOUNTS APP - FORMS
Purpose: Handle user registration and authentication forms

WHY UserCreationForm?
- Django's built-in form that automatically handles:
  1. Password hashing (never stores plain text)
  2. Password validation (strength checks)
  3. Username uniqueness validation
  4. Password confirmation matching
"""
from django import forms
from django.contrib.auth.models import User  # Django's built-in User model
from django.contrib.auth.forms import UserCreationForm  # Built-in registration form


class UserRegistrationForm(UserCreationForm):
    """
    WHY extend UserCreationForm?
    - We want to add first_name, last_name, email fields
    - UserCreationForm already handles username, password1, password2
    - This is cleaner than creating a form from scratch
    """
    # Add additional fields to the base form
    first_name = forms.CharField(
        max_length=100, 
        required=True,
        help_text='Enter your first name'
    )
    last_name = forms.CharField(
        max_length=100, 
        required=True,
        help_text='Enter your last name'
    )
    email = forms.EmailField(
        required=True,
        help_text='Enter a valid email address'
    )
    
    class Meta:
        # Tell Django which model this form is for
        model = User
        # Specify which fields to include in the form
        # password1 = password, password2 = password confirmation
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']
        
    def __init__(self, *args, **kwargs):
        """
        WHY override __init__?
        - To add CSS classes or customize field appearance
        - Makes forms look better without changing template
        """
        super().__init__(*args, **kwargs)
        # Add CSS classes to make forms look better
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'
