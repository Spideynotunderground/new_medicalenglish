from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponse, FileResponse
from django.views.static import serve
import mimetypes
import os

# Ensure proper MIME types
mimetypes.add_type('application/javascript', '.js')
mimetypes.add_type('text/css', '.css')

def serve_asset(request, path):
    """Serve static assets from frontend/assets folder"""
    frontend_dir = settings.BASE_DIR / 'frontend'
    file_path = frontend_dir / 'assets' / path
    
    if file_path.exists() and file_path.is_file():
        content_type, _ = mimetypes.guess_type(str(file_path))
        return FileResponse(open(file_path, 'rb'), content_type=content_type)
    
    return HttpResponse('Asset not found', status=404)

def serve_frontend(request, path=''):
    """Serve React frontend - index.html for SPA routing"""
    frontend_dir = settings.BASE_DIR / 'frontend'
    index_path = frontend_dir / 'index.html'
    
    # Serve index.html for all SPA routes
    if index_path.exists():
        with open(index_path, 'r', encoding='utf-8') as f:
            return HttpResponse(f.read(), content_type='text/html')
    return HttpResponse('Frontend not built. Run: python build.py', status=404)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
]

# Serve media files
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Serve React frontend
urlpatterns += [
    # Assets with correct MIME types
    re_path(r'^assets/(?P<path>.+)$', serve_asset),
    # SPA - all other routes go to index.html
    re_path(r'^(?!api/|admin/|static/|media/|assets/).*$', serve_frontend),
]
