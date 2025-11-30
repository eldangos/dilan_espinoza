from .models import Juego 

def fnaf_counters(request):

    try:
        count = Juego.objects.count() 
    except Exception:
        count = 0 

    return {
        'total_juegos': count 
    }