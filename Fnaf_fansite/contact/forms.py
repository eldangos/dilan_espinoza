from django import forms

class ContactoForm(forms.Form):
    nombre = forms.CharField(label="Tu Nombre", max_length=100, required=True)
    email = forms.EmailField(label="Tu Correo Electrónico", required=True)
    mensaje = forms.CharField(label="Mensaje", widget=forms.Textarea, required=True)