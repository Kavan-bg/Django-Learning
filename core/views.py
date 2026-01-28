"""
CORE APP - VIEWS
Purpose: Handle public pages (home) and protected pages (dashboard)

WHY separate core app?
- Keeps project organized
- Home page is public (no login required)
- Dashboard is protected (login required)
- Follows Django best practice of app separation
"""
from django.shortcuts import render
from django.contrib.auth.decorators import login_required


def home_view(request):
    """
    HOME VIEW - Public page
    
    WHY no @login_required?
    - Home page should be accessible to everyone
    - Public landing page for the website
    - Users can see what the site offers before registering
    """
    context = {
        'is_public': True,  # For template logic if needed
    }
    return render(request, 'core/home.html', context)


@login_required  # WHY? Only logged-in users can access dashboard
def dashboard_view(request):
    """
    DASHBOARD VIEW - Protected page
    
    WHY @login_required decorator?
    - Protects the view from unauthorized access
    - If user not logged in → redirects to login page
    - request.user is automatically available (current logged-in user)
    
    HOW to access current user?
    - request.user = current logged-in User object
    - request.user.is_authenticated = True if logged in
    - request.user.username = username of logged-in user
    """
    # WHY pass user to template?
    # - Display user info in dashboard
    # - Show personalized content
    context = {
        'user': request.user,  # Current logged-in user
    }
    return render(request, 'core/dashboard.html', context)
