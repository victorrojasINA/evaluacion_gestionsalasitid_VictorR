from django.db import models
from django.utils import timezone
from datetime import timedelta


# Aqui lo que hago es crear la tabla practicamente y los campos que deben tener
class Sala(models.Model):
    nombre = models.CharField(max_length=100)
    capacidad = models.IntegerField()
    
    # Esto nos ayuda a mostrar y definir si la sala esta disponible o no :D
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre
 
# Aqui creamos el modelo de la tabla para guardar despues quien pidio una sala y cuando 
class Reserva(models.Model):
    
    # Aqui lo que hago es conectarla directamente a una sala de la tabla de arriba
    # Por ejemplo si se borra una sala de la tabla de arriba tambien se borran las reservas
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    rut_usuario = models.CharField(max_length=12)
    
    # Aqui hacemos que la fecha de inicio sea o inicie cuando se hace la reserva
    fecha_inicio = models.DateTimeField(auto_now_add=True)
    fecha_termino = models.DateTimeField()


    # Esto es para hacer que el INSERT y UPDATE en vez de ser directo pase por el proceso de las horas o añada las horas al proceso 
    def save(self, *args, **kwargs):

        # Aqui esto funciona como por ejemplo, es una reserva nueva? si no contiene id, es una reserva nueva
        if not self.id:

            # Este es el calculo de las 2 horas donde se toman las horas actuales y se le suman las 2 horas
            self.fecha_termino = timezone.now() + timedelta(hours=2)

            # Apenas se reserva la sala lo que se hace aqui es bloquearla, es decir otro usuario o cliente no puede reservarla hasta que pasen las 2 horas
            self.sala.disponible = False

            # Guardamos los cambios
            self.sala.save()
        
        # Se guarda la reserva completa en la base de datos
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Reserva {self.rut_usuario}"