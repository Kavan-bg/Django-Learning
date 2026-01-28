from django.contrib import admin
from django.contrib.auth.models import User  # Django's built-in User
from .models import Student

admin.site.register(Student)
# Django's User model is already registered in admin by default
# No need to register it again
