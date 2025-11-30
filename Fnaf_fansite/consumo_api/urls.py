# consumo_api/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('lista-externa/', views.lista_juegos_desde_api, name='consumo_list'),
]