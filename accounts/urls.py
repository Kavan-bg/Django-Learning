"""
ACCOUNTS APP - URLS
Purpose: Define URL routes for authentication

WHY app_name?
- Namespaces URLs (accounts:login instead of just login)
- Prevents conflicts if multiple apps have same URL name
- Best practice for Django projects
"""
from django.urls import path
from . import views

app_name = 'accounts'  # WHY? Namespace for URLs (accounts:login)

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
