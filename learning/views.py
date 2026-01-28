"""
LEARNING APP - VIEWS
Purpose: Handle CRUD operations for categories and notes

CRUD EXPLANATION:
- Create: Add new category/note
- Read: View list/detail of categories/notes
- Update: Edit existing category/note
- Delete: Remove category/note

WHY @login_required on all views?
- Only authenticated users can manage learning content
- Prevents unauthorized access
- request.user automatically available (current logged-in user)

WHY check created_by == request.user?
- Users can only edit/delete their own content
- Security: prevents users from modifying others' content
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Category, Note
from .forms import CategoryForm, NoteForm


# ==================== CATEGORY VIEWS ====================

@login_required
def category_list_view(request):
    """
    CATEGORY LIST VIEW
    Purpose: Show all learning categories
    
    WHY filter by created_by?
    - Users see only their own categories
    - Personal learning space
    """
    # WHY filter? Show only current user's categories
    categories = Category.objects.filter(created_by=request.user)
    context = {'categories': categories}
    return render(request, 'learning/category_list.html', context)


@login_required
def category_detail_view(request, pk):
    """
    CATEGORY DETAIL VIEW
    Purpose: Show category details and its notes
    
    WHY get_object_or_404?
    - Gets category if exists, shows 404 if not
    - Prevents errors if invalid ID
    
    WHY check created_by?
    - Users can only view their own categories
    - Security: prevents unauthorized access
    """
    category = get_object_or_404(Category, pk=pk)
    
    # WHY check? Only creator can view
    if category.created_by != request.user:
        messages.error(request, 'You do not have permission to view this category.')
        return redirect('learning:category_list')
    
    # WHY filter notes? Show only notes in this category
    notes = category.notes.all()
    context = {
        'category': category,
        'notes': notes
    }
    return render(request, 'learning/category_detail.html', context)


@login_required
def category_create_view(request):
    """
    CATEGORY CREATE VIEW
    Purpose: Create a new learning category
    
    HOW it works:
    1. GET request → Show empty form
    2. POST request → Validate form → Save category → Redirect
    
    WHY set created_by manually?
    - Form doesn't include created_by field (security)
    - We set it to current user in view
    """
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            # WHY commit=False?
            # - Creates object but doesn't save to database yet
            # - Allows us to set created_by before saving
            category = form.save(commit=False)
            category.created_by = request.user  # WHY? Set creator to current user
            category.save()  # NOW save to database
            messages.success(request, f'Category "{category.name}" created successfully!')
            return redirect('learning:category_detail', pk=category.pk)
    else:
        form = CategoryForm()
    
    return render(request, 'learning/category_form.html', {
        'form': form,
        'title': 'Create Category'
    })


@login_required
def category_update_view(request, pk):
    """
    CATEGORY UPDATE VIEW
    Purpose: Edit an existing category
    
    WHY check created_by?
    - Only creator can edit
    - Security: prevents unauthorized editing
    """
    category = get_object_or_404(Category, pk=pk)
    
    # WHY check? Only creator can edit
    if category.created_by != request.user:
        messages.error(request, 'You do not have permission to edit this category.')
        return redirect('learning:category_list')
    
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, f'Category "{category.name}" updated successfully!')
            return redirect('learning:category_detail', pk=category.pk)
    else:
        form = CategoryForm(instance=category)
    
    return render(request, 'learning/category_form.html', {
        'form': form,
        'category': category,
        'title': 'Edit Category'
    })


@login_required
def category_delete_view(request, pk):
    """
    CATEGORY DELETE VIEW
    Purpose: Delete a category
    
    WHY check created_by?
    - Only creator can delete
    - Security: prevents unauthorized deletion
    
    NOTE: Deleting category also deletes all its notes (CASCADE)
    """
    category = get_object_or_404(Category, pk=pk)
    
    # WHY check? Only creator can delete
    if category.created_by != request.user:
        messages.error(request, 'You do not have permission to delete this category.')
        return redirect('learning:category_list')
    
    if request.method == 'POST':
        category_name = category.name
        category.delete()  # WHY? Also deletes all notes (CASCADE)
        messages.success(request, f'Category "{category_name}" deleted successfully!')
        return redirect('learning:category_list')
    
    return render(request, 'learning/category_confirm_delete.html', {
        'category': category
    })


# ==================== NOTE VIEWS ====================

@login_required
def note_create_view(request, category_pk):
    """
    NOTE CREATE VIEW
    Purpose: Create a new note in a category
    
    WHY category_pk parameter?
    - Note must belong to a category
    - We get category from URL parameter
    """
    category = get_object_or_404(Category, pk=category_pk)
    
    # WHY check? Only category creator can add notes
    if category.created_by != request.user:
        messages.error(request, 'You do not have permission to add notes to this category.')
        return redirect('learning:category_list')
    
    if request.method == 'POST':
        # WHY request.FILES?
        # - FileField requires request.FILES for file uploads
        form = NoteForm(request.POST, request.FILES)
        if form.is_valid():
            note = form.save(commit=False)
            note.category = category  # WHY? Set category
            note.created_by = request.user  # WHY? Set creator
            note.save()  # Saves note AND file to media folder
            messages.success(request, f'Note "{note.title}" created successfully!')
            return redirect('learning:category_detail', pk=category.pk)
    else:
        form = NoteForm()
    
    return render(request, 'learning/note_form.html', {
        'form': form,
        'category': category,
        'title': 'Create Note'
    })


@login_required
def note_detail_view(request, pk):
    """
    NOTE DETAIL VIEW
    Purpose: Show note details
    """
    note = get_object_or_404(Note, pk=pk)
    
    # WHY check? Only creator can view
    if note.created_by != request.user:
        messages.error(request, 'You do not have permission to view this note.')
        return redirect('learning:category_list')
    
    return render(request, 'learning/note_detail.html', {'note': note})


@login_required
def note_update_view(request, pk):
    """
    NOTE UPDATE VIEW
    Purpose: Edit an existing note
    """
    note = get_object_or_404(Note, pk=pk)
    
    # WHY check? Only creator can edit
    if note.created_by != request.user:
        messages.error(request, 'You do not have permission to edit this note.')
        return redirect('learning:category_list')
    
    if request.method == 'POST':
        # WHY request.FILES?
        # - Needed if user uploads new file
        form = NoteForm(request.POST, request.FILES, instance=note)
        if form.is_valid():
            form.save()
            messages.success(request, f'Note "{note.title}" updated successfully!')
            return redirect('learning:category_detail', pk=note.category.pk)
    else:
        form = NoteForm(instance=note)
    
    return render(request, 'learning/note_form.html', {
        'form': form,
        'note': note,
        'category': note.category,
        'title': 'Edit Note'
    })


@login_required
def note_delete_view(request, pk):
    """
    NOTE DELETE VIEW
    Purpose: Delete a note
    """
    note = get_object_or_404(Note, pk=pk)
    
    # WHY check? Only creator can delete
    if note.created_by != request.user:
        messages.error(request, 'You do not have permission to delete this note.')
        return redirect('learning:category_list')
    
    if request.method == 'POST':
        category_pk = note.category.pk
        note_title = note.title
        note.delete()  # WHY? Also deletes uploaded file from media folder
        messages.success(request, f'Note "{note_title}" deleted successfully!')
        return redirect('learning:category_detail', pk=category_pk)
    
    return render(request, 'learning/note_confirm_delete.html', {
        'note': note
    })
