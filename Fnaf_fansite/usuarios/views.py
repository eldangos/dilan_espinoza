# usuarios/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.contrib import messages
from .forms import RegistroUsuarioForm
from core.models import Juego, Personaje, Aparicion # Importamos tus modelos
from django.contrib.auth.models import User
from django.core.paginator import Paginator

# --- FUNCIÓN AUXILIAR PARA CREAR GRUPOS ---
def asegurar_grupo_guardias():
    """Crea el grupo 'Guardias' y le asigna permisos si no existe."""
    grupo, created = Group.objects.get_or_create(name='Guardias')
    if created:
        # Si se acaba de crear, le damos permisos limitados
        # 1. Obtener el 'tipo de contenido' de tus modelos
        ct_juego = ContentType.objects.get_for_model(Juego)
        ct_personaje = ContentType.objects.get_for_model(Personaje)
        ct_aparicion = ContentType.objects.get_for_model(Aparicion)
        
        # 2. Buscar los permisos específicos
        permisos = [
            Permission.objects.get(codename='view_juego', content_type=ct_juego),
            Permission.objects.get(codename='view_personaje', content_type=ct_personaje),
            Permission.objects.get(codename='add_aparicion', content_type=ct_aparicion),
            Permission.objects.get(codename='view_aparicion', content_type=ct_aparicion),
        ]
        # 3. Asignar permisos al grupo
        grupo.permissions.set(permisos)
    return grupo

def asegurar_grupo_tecnicos():
    """Crea el grupo 'Tecnicos' con permisos avanzados."""
    grupo, created = Group.objects.get_or_create(name='Tecnicos')
    if created:
        # Permisos completos para Juegos y Personajes
        ct_juego = ContentType.objects.get_for_model(Juego)
        ct_personaje = ContentType.objects.get_for_model(Personaje)
        
        # Obtenemos TODOS los permisos de esos modelos (add, change, delete, view)
        permisos = Permission.objects.filter(content_type__in=[ct_juego, ct_personaje])
        grupo.permissions.set(permisos)
    return grupo


# --- VISTAS DE REGISTRO ---

def registro_guardia(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_staff = True # ¡REQUISITO: Acceso al panel de admin!
            user.save()
            
            # Lógica de Grupos
            grupo = asegurar_grupo_guardias() # Crea o obtiene el grupo
            user.groups.add(grupo) # Añade usuario al grupo
            
            messages.success(request, f"Guardia {user.username} registrado correctamente.")
            return redirect('login') # Asegúrate de tener una URL llamada 'login' o cambia esto
    else:
        form = RegistroUsuarioForm()
    
    return render(request, 'usuarios/registro_guardia.html', {'form': form})

def registro_tecnico(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_staff = True # Acceso al panel
            user.save()
            
            grupo = asegurar_grupo_tecnicos()
            user.groups.add(grupo)
            
            messages.success(request, f"Técnico {user.username} registrado correctamente.")
            return redirect('login')
    else:
        form = RegistroUsuarioForm()
    
    return render(request, 'usuarios/registro_tecnico.html', {'form': form})

def lista_usuarios(request):
    # 1. Obtenemos todos los usuarios ordenados
    todos_los_usuarios = User.objects.all().order_by('-date_joined')
    
    # 2. Configurar la paginación (5 usuarios por página)
    paginator = Paginator(todos_los_usuarios, 5) 
    
    # 3. Obtener el número de página de la URL (?page=1)
    page_number = request.GET.get('page')
    
    # 4. Obtener los usuarios de ESA página específica
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'usuarios/lista_usuarios.html', {
        'usuarios': page_obj # Enviamos el objeto paginado, no la lista completa
    })