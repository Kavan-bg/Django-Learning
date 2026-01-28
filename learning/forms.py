"""
LEARNING APP - FORMS
Purpose: Handle forms for creating/editing categories and notes

WHY ModelForm?
- Automatically creates form from model
- Handles validation based on model fields
- Saves directly to database with form.save()
"""
from django import forms
from .models import Category, Note


class CategoryForm(forms.ModelForm):
    """
    CATEGORY FORM
    Purpose: Form for creating/editing learning categories
    
    WHY ModelForm?
    - Automatically generates form fields from Category model
    - Handles validation
    - Easy to save: form.save() creates/updates category
    """
    class Meta:
        model = Category
        fields = ['name', 'description']  # WHY? Only these fields in form
        # created_by, created_at are set automatically in view
    
    def __init__(self, *args, **kwargs):
        """
        WHY override __init__?
        - Add CSS classes to form fields
        - Customize field appearance
        """
        super().__init__(*args, **kwargs)
        # Add CSS classes for styling
        self.fields['name'].widget.attrs.update({'class': 'form-control'})
        self.fields['description'].widget.attrs.update({
            'class': 'form-control',
            'rows': 4
        })


class NoteForm(forms.ModelForm):
    """
    NOTE FORM
    Purpose: Form for creating/editing learning notes with file upload
    
    WHY ModelForm?
    - Handles file uploads automatically
    - Validates file types and sizes
    - Saves file to media folder
    """
    class Meta:
        model = Note
        fields = ['title', 'content', 'file']  # WHY? User fills these
        # category, created_by set automatically in view
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add CSS classes
        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['content'].widget.attrs.update({
            'class': 'form-control',
            'rows': 6
        })
        self.fields['file'].widget.attrs.update({'class': 'form-control'})
        
        # WHY help_text?
        # - Guides user on what file types to upload
        self.fields['file'].help_text = 'Upload PDF, images, or other learning materials'
