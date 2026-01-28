"""
LEARNING APP - ADMIN
Purpose: Register models in Django admin panel

WHY register models in admin?
- Allows managing categories/notes through admin interface
- Useful for debugging and data management
- Can see all data in one place
"""
from django.contrib import admin
from .models import Category, Note


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """
    WHY customize admin?
    - Better display in admin panel
    - Easier to see and manage data
    """
    list_display = ['name', 'created_by', 'created_at']  # Columns shown in list
    list_filter = ['created_at']  # Filter sidebar
    search_fields = ['name', 'description']  # Search box


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'created_by', 'created_at']
    list_filter = ['created_at', 'category']
    search_fields = ['title', 'content']
