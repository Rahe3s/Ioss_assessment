from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('home.urls')),         # Landing page at root
    path('shortener/', include('shortener.urls')),  # URL shortener under /shortener/
]


urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)