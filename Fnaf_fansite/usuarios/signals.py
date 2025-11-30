    # usuarios/signals.py
from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import PerfilUsuario

@receiver(post_save, sender=User)
def crear_perfil(sender, instance, created, **kwargs):
    """
    Se ejecuta automáticamente cada vez que se guarda un User.
    Si el usuario es nuevo (created=True), le crea un PerfilUsuario.
    """
    if created:
        PerfilUsuario.objects.create(user=instance)

@receiver(post_save, sender=User)
def guardar_perfil(sender, instance, **kwargs):
    """
    Se asegura de guardar el perfil cuando se guarda el usuario.
    """
    try:
        instance.perfilusuario.save()
    except PerfilUsuario.DoesNotExist:
        # Si por alguna razón el perfil no existe, lo crea
        PerfilUsuario.objects.create(user=instance)