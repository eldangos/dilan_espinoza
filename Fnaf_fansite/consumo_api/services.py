# consumo_api/services.py
import requests

def obtener_juegos_api():

    url = 'http://127.0.0.1:8000/api/juegos/'
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return response.json()
    except requests.RequestException:
        pass # Podrías loguear el error aquí
    
    return [] # Si falla, devuelve lista vacía