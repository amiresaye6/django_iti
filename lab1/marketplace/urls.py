from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('products/', include('products.urls')),
    path('categories/', include('categories.urls')),
    path('contact/', include('contactUs.urls')),
    path('about/', include('aboutUs.urls')),
     path('api/products/', include('products.api.urls')),
    path('api/categories/', include('categories.api.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)