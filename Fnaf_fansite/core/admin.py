# core/admin.py
from django.contrib import admin
from .models import Juego, Personaje, Aparicion

class AparicionInline(admin.TabularInline):
    model = Aparicion
    autocomplete_fields = ('personaje', 'juego') 
    extra = 1

@admin.register(Juego)
class JuegoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'anio', 'creador')
    search_fields = ('titulo',)
    list_filter = ('anio', 'creador')
    inlines = [AparicionInline]

@admin.register(Personaje)
class PersonajeAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo', 'rol')
    list_filter = ('tipo', 'rol') 
    search_fields = ('nombre', 'rol')
    ordering = ('nombre',)
    fields = ('nombre', 'tipo', 'rol') 
    
@admin.register(Aparicion)
class AparicionAdmin(admin.ModelAdmin):
    list_display = ('personaje', 'juego', 'dificultad')
    list_filter = ('juego', 'personaje', 'dificultad')
    autocomplete_fields = ('personaje', 'juego')