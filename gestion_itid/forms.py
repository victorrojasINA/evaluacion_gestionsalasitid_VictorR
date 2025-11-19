from django import forms
from .models import Reserva

# Aqui lo que hago es crear el formulario para hacer las reservas
class ReservaForm(forms.ModelForm):
    class Meta:

        # Aqui ocupamos esta funcion para conectar el formulario directamente a la tabla reservas
        model = Reserva

        # Aqui es el campo que quiero mostrar y pedir, en este caso sera el RUT solamente
        fields = ['rut_usuario']


        widgets = {
            # Se ocupa bootstrap aqui y se le aplica un place holder para darle un ejemplo al usuario de como rellenar el campo
            'rut_usuario': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 12.123.123-3'})
        }

        # Este sirve para cambiar el nombre y que aparezca como RUT del Solicitante en la base de datos
        labels = {
            'rut_usuario': 'RUT del Solicitante'
        }