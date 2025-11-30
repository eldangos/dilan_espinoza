# core/models.py
from django.db import models

class Juego(models.Model):
    titulo = models.CharField(max_length=100)
    anio = models.IntegerField()
    descripcion = models.TextField(blank=True, null=True)
    creador = models.CharField(max_length=100, default="Scott Cawthon")

    def __str__(self):
        return f"{self.titulo} ({self.anio})"


class Personaje(models.Model):
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=100, help_text="Ej: Animatrónico, Humano, Fantasma")
    rol = models.CharField(max_length=100, help_text="Ej: Villano, Protagonista, Secundario")
    juegos = models.ManyToManyField(Juego, through='Aparicion', related_name='personajes')


    def __str__(self):
        return self.nombre


class Aparicion(models.Model):
    juego = models.ForeignKey(Juego, on_delete=models.CASCADE, related_name="apariciones")
    personaje = models.ForeignKey(Personaje, on_delete=models.CASCADE, related_name="apariciones")
    fecha = models.DateField(blank=True, null=True) 
    descripcion = models.TextField(blank=True, null=True) 
    dificultad = models.CharField(max_length=50, default="Normal")

    class Meta:
        unique_together = ('juego', 'personaje')

    def __str__(self):
        return f"{self.personaje.nombre} en {self.juego.titulo}"