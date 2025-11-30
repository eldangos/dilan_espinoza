from django.shortcuts import render
from .services import obtener_juegos_api # <--- Importamos el servicio

def lista_juegos_desde_api(request):
    # La vista ya no sabe de URLs ni de requests. Solo pide datos.
    data = obtener_juegos_api()
    
    return render(request, 'consumo_api/lista_externa.html', {
        'juegos_api': data
    })