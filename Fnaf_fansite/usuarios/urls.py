# usuarios/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views

from . import views

urlpatterns = [
    # Login y Logout
    path('login/', auth_views.LoginView.as_view(template_name='usuarios/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

    # Registros
    path('registro/guardia/', views.registro_guardia, name='registro_guardia'),
    path('registro/tecnico/', views.registro_tecnico, name='registro_tecnico'),
    path('lista/', views.lista_usuarios, name='lista'),
    
    # HE BORRADO LA LÍNEA DE 'lista_usuarios' PORQUE ESA VISTA NO EXISTE
]