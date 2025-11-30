from django.shortcuts import render
from .models import Aparicion, Juego, Personaje


def home(request):
    return render(request, "core/home.html")

def foro(request):
    return render(request, "core/foro.html")

def quest(request):
    return render(request, "core/quest.html")

def gallery(request):
    
    juego_id = request.GET.get('filtro_juego') 
    tipo_personaje = request.GET.get('filtro_tipo')

    # Empezamos con TODAS las apariciones
    apariciones = Aparicion.objects.select_related('juego', 'personaje').all()
    if juego_id:
        apariciones = apariciones.filter(juego__id=juego_id)
    if tipo_personaje: 
        apariciones = apariciones.filter(personaje__tipo=tipo_personaje)
    # --- Fin Lógica de Filtros ---

    # --- Contexto ---
    juegos_disponibles = Juego.objects.all()
    tipos_disponibles = Personaje.objects.values_list('tipo', flat=True).distinct()

    context = {
        'apariciones_list': apariciones, # variable clave xaval
        'juegos_disponibles': juegos_disponibles,
        'tipos_disponibles': tipos_disponibles,
        'juego_seleccionado': juego_id, 
        'tipo_seleccionado': tipo_personaje,
    }
    
    return render(request, "core/gallery.html", context)

def error_404_view(request, exception=None):
    return render(request, 'core/404.html', status=404)

def error_403_view(request, exception=None):
    return render(request, 'core/403.html', status=403)