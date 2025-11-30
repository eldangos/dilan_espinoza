from django.db import models
from django.contrib.auth.models import User

class PerfilUsuario(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    biografia = models.TextField(blank=True, null=True)
    avatar = models.ImageField(upload_to="avatares/", blank=True, null=True)

    # Atributos de trazabilidad
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)
    activo = models.BooleanField(default=True)
    eliminado = models.BooleanField(default=False)         

    def __str__(self):
        return self.user.username

