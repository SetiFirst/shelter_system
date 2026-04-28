from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from animals.api_views import AnimalViewSet
from blog.api_views import ArticleViewSet

router = DefaultRouter()
router.register(r'animals', AnimalViewSet)
router.register(r'articles', ArticleViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('ckeditor5/', include('django_ckeditor_5.urls')),
    path('', include('public.urls')), 
    path('shop/', include('shop.urls')),
]

# Для отдачи медиафайлов при DEBUG=True
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)