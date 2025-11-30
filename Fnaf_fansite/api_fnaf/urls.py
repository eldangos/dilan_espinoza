# api_fnaf/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # La ruta será: /api/juegos/
    path('juegos/', views.JuegoListAPI.as_view(), name='juego_api_list'),
]