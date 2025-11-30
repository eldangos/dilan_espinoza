# web1/urls.py
from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from core.views import error_404_view, error_403_view

urlpatterns = [
    path("admin/", admin.site.urls),
    path('usuarios/', include('usuarios.urls')),
    path('contact/', include('contact.urls')),
    path('', include('core.urls')), 
    path('api/', include('api_fnaf.urls')), 
    path('externo/', include('consumo_api.urls')),
    path('test-403/', error_403_view),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns += [
    re_path(r"^.*$", error_404_view),
]

handler404 = 'core.views.error_404_view'
handler403 = 'core.views.error_403_view'