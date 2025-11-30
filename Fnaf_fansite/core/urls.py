# core/urls.py
from django.urls import path
from . import views

app_name = 'core' 

urlpatterns = [

    path("", views.home, name="home"),
    path("foro/", views.foro, name="foro"),
    path("gallery/", views.gallery, name="gallery"),
    path("quest/", views.quest, name="quest"),
]