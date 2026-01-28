"""
CORE APP - URLS
Purpose: Define URL routes for public and protected pages
"""
from django.urls import path
from . import views

app_name = 'core'  # WHY? Namespace for URLs (core:home, core:dashboard)

urlpatterns = [
    path('', views.home_view, name='home'),  # Public home page
    path('dashboard/', views.dashboard_view, name='dashboard'),  # Protected dashboard
]
