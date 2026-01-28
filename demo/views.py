# Create your views here.handles requests and return responses
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User  # Django's built-in User model
from django.contrib.auth import login, authenticate, logout  # For authentication
from django.contrib import messages  # For success/error messages
from .models import Student
from .forms import StudentForm, UserForm

def hello(request):
    return HttpResponse("Hello, Django!")

def home(request):
    data = {"name": "Kvn", "items": ["Python", "Django", "ChatGPT"]}
    return render(request, "home.html", data)

def index(request):
    return render(request, "index.html")

def users(request):
    # Redirect if user is already logged in
    if request.user.is_authenticated:
        return redirect("home")
    
    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            # UserCreationForm's save() method automatically:
            # 1. Hashes the password (never stores plain text)
            # 2. Creates the user in database
            # 3. Returns the created user object
            user = form.save()
            
            # Automatically log in the user after signup
            # authenticate() verifies username and password
            # login() creates a session for the user
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            if user:
                login(request, user)
                messages.success(request, f'Welcome {username}! Your account has been created successfully.')
                return redirect("home")
    else:
        form = UserForm()

    return render(request, "users.html", {"form": form})

def success(request):
    return render(request, "success.html")

# Login view - demonstrates password authentication
def user_login(request):
    # Redirect if user is already logged in
    if request.user.is_authenticated:
        return redirect("home")
    
    if request.method == "POST":
        # Get username and password from form
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # authenticate() checks if username/password is correct
        # Returns User object if valid, None if invalid
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # Password is correct - log the user in
            # login() creates a session so user stays logged in
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            return redirect("home")
        else:
            # Password is incorrect - show error
            return render(request, "login.html", {"error": "Invalid username or password"})
    else:
        return render(request, "login.html")

# Logout view - logs out the current user
def user_logout(request):
    # logout() clears the user's session
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect("index")

#forms
def student_register(request):
    if request.method == "POST":
        form = StudentForm(request.POST)   # fill form with POST data
        if form.is_valid():               # validation step
            form.save()                   # saves to DB
            return redirect("success")    # redirect to success page
    else:
        form = StudentForm()  # empty form for GET request

    return render(request, "student_register.html", {"form": form})