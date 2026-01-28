from django.db import models
# Note: Django has a built-in User model (django.contrib.auth.models.User)
# It includes: username, password (hashed), email, first_name, last_name, etc.
# We're using that instead of creating a custom User model

class Student(models.Model):
    name = models.CharField(max_length=100)   # text field
    age = models.IntegerField()               # number field
    email = models.EmailField(unique=True)    # email, must be unique
    enrolled_date = models.DateField(auto_now_add=True)  # date added automatically
    course = models.CharField(max_length=50, blank=True, null=True)  # course field

    def __str__(self):
        return self.name   # shows name when printed

# Custom User model (commented out - now using Django's built-in User)
# Django's User model handles passwords securely with hashing
# class User(models.Model):
#     first_name = models.CharField(max_length=100)
#     last_name = models.CharField(max_length=100)
#     email = models.EmailField(unique=True)
#     def __str__(self):
#         return f"{self.first_name} {self.last_name}"
