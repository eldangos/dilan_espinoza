# api_fnaf/serializers.py
from rest_framework import serializers
from core.models import Juego

class JuegoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Juego
        # Estos son los campos que se verán en la API
        fields = ['id', 'titulo', 'anio', 'descripcion', 'creador']