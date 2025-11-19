"""
URL configuration for Parayilwebsite project.
"""
from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Keep Django admin accessible at a different path to avoid conflict with custom admin
    path('dj-admin/', admin.site.urls),

    # Public site and custom admin
    path('', include('borewells.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
