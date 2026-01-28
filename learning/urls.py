"""
LEARNING APP - URLS
Purpose: Define URL routes for categories and notes
"""
from django.urls import path
from . import views

app_name = 'learning'

urlpatterns = [
    # Category URLs
    path('categories/', views.category_list_view, name='category_list'),
    path('categories/create/', views.category_create_view, name='category_create'),
    path('categories/<int:pk>/', views.category_detail_view, name='category_detail'),
    path('categories/<int:pk>/edit/', views.category_update_view, name='category_update'),
    path('categories/<int:pk>/delete/', views.category_delete_view, name='category_delete'),
    
    # Note URLs
    path('categories/<int:category_pk>/notes/create/', views.note_create_view, name='note_create'),
    path('notes/<int:pk>/', views.note_detail_view, name='note_detail'),
    path('notes/<int:pk>/edit/', views.note_update_view, name='note_update'),
    path('notes/<int:pk>/delete/', views.note_delete_view, name='note_delete'),
]
