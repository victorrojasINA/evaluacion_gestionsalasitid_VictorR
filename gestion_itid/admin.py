from django.contrib import admin
from .models import Sala, Reserva

# Aqui lo que hacemos es "registrar" el modelo de la Sala para poder gestionarlo con el rol de admin en el Panel de Control
@admin.register(Sala)
class SalaAdmin(admin.ModelAdmin):
    # Aqui estan las columnas que se mostraran en la tabla principal
    list_display = ('nombre', 'capacidad', 'disponible')
    list_filter = ('disponible',)


# Aqui tecnicamente es lo mismo que arriba pero con las Reservas y este se utiliza para ver quien solicito la sala
@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    # Se muestra la sala reservada con los datos necesarios como el RUT y las Fechas que es lo que se pidio
    list_display = ('sala', 'rut_usuario', 'fecha_inicio', 'fecha_termino')