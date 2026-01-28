"""
URL configuration for Django_Learning project.

WHY include()?
- Includes URLs from each app
- Keeps URLs organized by app
- Each app manages its own URLs
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings  # WHY? Access settings (MEDIA_URL, DEBUG)
from django.conf.urls.static import static  # WHY? Serve media files in development

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # App URLs - organized by functionality
    path('', include('core.urls')),        # WHY? Home and dashboard
    path('accounts/', include('accounts.urls')),  # WHY? Authentication
    path('learning/', include('learning.urls')),  # WHY? Learning categories and notes
    
    # Old demo app (can be removed later)
    path('demo/', include('demo.urls')),
]

# WHY serve media files in development?
# - In production, web server serves media files
# - In development, Django serves them
# - Allows file uploads to work during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

