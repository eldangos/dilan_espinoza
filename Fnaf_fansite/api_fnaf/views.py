from django.shortcuts import render
from rest_framework import generics
from core.models import Juego
from .serializers import JuegoSerializer

# Esta vista maneja GET y POST automáticamente
class JuegoListAPI(generics.ListCreateAPIView):
    queryset = Juego.objects.all()
    serializer_class = JuegoSerializer
    
    # Requisito: "La API no debe solicitar autorización"
    permission_classes = []