"""
LEARNING APP - MODELS
Purpose: Define database structure for learning categories and notes

MODEL RELATIONSHIPS EXPLANATION:
1. Category (one) → Notes (many) = One-to-Many relationship
   - One category can have many notes
   - Each note belongs to one category
   - This is a ForeignKey relationship

2. User (one) → Categories/Notes (many) = One-to-Many relationship
   - One user can create many categories/notes
   - Each category/note belongs to one user (creator)
   - This tracks who created what (for permissions)

WHY use ForeignKey?
- Links models together (Category → Note)
- Django automatically creates database relationships
- Easy to query: category.notes.all() gets all notes in a category
"""
from django.db import models
from django.contrib.auth.models import User  # Django's built-in User model
from django.urls import reverse  # For generating URLs


class Category(models.Model):
    """
    CATEGORY MODEL
    Purpose: Organize learning content into topics (e.g., "Django Basics", "Authentication")
    
    WHY these fields?
    - name: What the category is called
    - description: What it's about
    - created_by: Who created it (for permissions - only creator can edit/delete)
    - created_at: When it was created (automatic timestamp)
    """
    name = models.CharField(
        max_length=200,
        help_text='Name of the learning category (e.g., "Django Basics")'
    )
    description = models.TextField(
        blank=True,
        help_text='Description of what this category covers'
    )
    # WHY ForeignKey to User?
    # - Links category to the user who created it
    # - on_delete=models.CASCADE = if user deleted, delete their categories
    # - related_name = how to access from User: user.categories.all()
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,  # WHY? If user deleted, delete their categories
        related_name='categories'  # WHY? user.categories.all() gets all user's categories
    )
    created_at = models.DateTimeField(
        auto_now_add=True  # WHY? Automatically set when created
    )
    updated_at = models.DateTimeField(
        auto_now=True  # WHY? Automatically updated when saved
    )
    
    class Meta:
        # WHY Meta class?
        # - Configures model behavior
        # - verbose_name_plural = how it appears in admin
        # - ordering = default sorting
        verbose_name_plural = 'Categories'
        ordering = ['-created_at']  # WHY? Newest first
    
    def __str__(self):
        """
        WHY __str__?
        - How the object appears when printed
        - Shows in Django admin, shell, etc.
        """
        return self.name
    
    def get_absolute_url(self):
        """
        WHY get_absolute_url?
        - Django convention for getting object's detail page URL
        - Used by forms, admin, etc. to redirect after save
        """
        return reverse('learning:category_detail', kwargs={'pk': self.pk})


class Note(models.Model):
    """
    NOTE MODEL
    Purpose: Store learning notes and files within a category
    
    WHY these fields?
    - title: Note title
    - content: Note text content
    - category: Which category this note belongs to (ForeignKey)
    - file: Uploaded file (PDF, image, etc.) - optional
    - created_by: Who created it (for permissions)
    - timestamps: When created/updated
    """
    title = models.CharField(max_length=200)
    content = models.TextField(
        blank=True,
        help_text='Your learning notes (text content)'
    )
    
    # WHY ForeignKey to Category?
    # - Links note to a category
    # - on_delete=models.CASCADE = if category deleted, delete its notes
    # - related_name = category.notes.all() gets all notes in category
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,  # WHY? If category deleted, delete its notes
        related_name='notes'  # WHY? category.notes.all() gets all notes
    )
    
    # WHY FileField?
    # - Allows uploading files (PDFs, images, etc.)
    # - upload_to = where files are stored (media/learning_files/)
    # - blank=True = file is optional (notes can be text-only)
    file = models.FileField(
        upload_to='learning_files/',  # WHY? Organizes uploads in media folder
        blank=True,
        null=True,
        help_text='Upload learning materials (PDF, images, etc.)'
    )
    
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notes'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']  # WHY? Newest first
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('learning:note_detail', kwargs={'pk': self.pk})
