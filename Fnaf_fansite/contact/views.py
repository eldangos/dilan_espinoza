# contact/views.py
from django.shortcuts import render, redirect
from django.urls import reverse
from django.http import HttpResponseRedirect
from .forms import ContactoForm
from django.core.mail import send_mail # <--- ¡ESTO ES LO NUEVO!

def contact_view(request):
    success_flag = False

    if request.method == 'POST':
        form = ContactoForm(request.POST)
        if form.is_valid():
            
            # 1. Extraer los datos
            nombre = form.cleaned_data['nombre']
            email_usuario = form.cleaned_data['email']
            mensaje_texto = form.cleaned_data['mensaje']

            # 2. ENVIAR EL CORREO A MAILTRAP
            try:
                send_mail(
                    subject=f"Nuevo mensaje de {nombre}", # Asunto
                    message=f"Remitente: {email_usuario}\n\nMensaje:\n{mensaje_texto}", # Cuerpo
                    from_email=email_usuario, 
                    recipient_list=['admin@fnafsite.com'], # Destinatario (llegará a Mailtrap)
                    fail_silently=False,
                )
            except Exception as e:
                print(f"Error enviando correo: {e}")

            # 3. Redirigir con éxito
            base_url = reverse('contact:contact_page')
            return HttpResponseRedirect(f"{base_url}?ok")
            
    else:
        form = ContactoForm()
        if 'ok' in request.GET:
            success_flag = True

    context = {
        'form': form,
        'success': success_flag
    }
    
    return render(request, 'contact/contact.html', context)