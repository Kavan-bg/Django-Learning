"""
ACCOUNTS APP - VIEWS
Purpose: Handle user authentication (registration, login, logout)

AUTHENTICATION FLOW EXPLANATION:
1. Registration: User creates account → password hashed → user saved → auto-login
2. Login: User enters credentials → authenticate() verifies → login() creates session
3. Logout: logout() destroys session → user must login again

WHY use @login_required decorator?
- Protects views so only logged-in users can access them
- Automatically redirects to login if user not authenticated
"""
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegistrationForm


def register_view(request):
    """
    REGISTRATION VIEW
    
    WHY check if user is already logged in?
    - Prevents logged-in users from accessing registration page
    - Better UX - redirect them to dashboard instead
    
    HOW it works:
    1. GET request → Show empty registration form
    2. POST request → Validate form → Create user → Auto-login → Redirect
    """
    # Redirect if user is already logged in
    if request.user.is_authenticated:
        messages.info(request, 'You are already logged in!')
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        # Create form with submitted data
        form = UserRegistrationForm(request.POST)
        
        if form.is_valid():
            # WHY form.save()?
            # - UserCreationForm's save() automatically:
            #   1. Hashes the password (PBKDF2 algorithm)
            #   2. Creates User object in database
            #   3. Returns the created user object
            user = form.save()
            
            # WHY auto-login after registration?
            # - Better UX - user doesn't need to login again
            # - authenticate() verifies credentials
            # - login() creates session (user stays logged in)
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            authenticated_user = authenticate(request, username=username, password=password)
            
            if authenticated_user:
                login(request, authenticated_user)
                messages.success(request, f'Welcome {username}! Your account has been created.')
                return redirect('core:dashboard')
    else:
        # GET request - show empty form
        form = UserRegistrationForm()
    
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    """
    LOGIN VIEW
    
    HOW authentication works:
    1. User submits username and password
    2. authenticate() checks credentials against database
    3. If valid → returns User object
    4. If invalid → returns None
    5. login() creates session so user stays logged in
    
    WHY use messages?
    - Give feedback to user (success/error)
    - Better UX than silent failures
    """
    # Redirect if already logged in
    if request.user.is_authenticated:
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        # Get credentials from form
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # WHY authenticate()?
        # - Verifies username/password combination
        # - Returns User object if valid, None if invalid
        # - This is how Django checks passwords (compares hash)
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # Credentials are correct
            # WHY login()?
            # - Creates a session for the user
            # - Session stored in database/cookies
            # - User stays logged in across requests
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            return redirect('core:dashboard')
        else:
            # Credentials are incorrect
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'accounts/login.html')


@login_required  # WHY decorator? Only logged-in users can access
def logout_view(request):
    """
    LOGOUT VIEW
    
    WHY logout()?
    - Destroys the user's session
    - User must login again to access protected pages
    - Security best practice
    """
    # Get username before logout (for message)
    username = request.user.username
    
    # WHY logout()?
    # - Clears session data
    # - User is no longer authenticated
    logout(request)
    
    messages.success(request, f'You have been logged out, {username}.')
    return redirect('core:home')
