from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from .models import Sala, Reserva
from .forms import ReservaForm


# Esta vista se encarga de mostrar las salas o catalogo de las salas
def lista_salas(request):

    # Aqui buscamos las salas si el tiempo de termino es menor a ahora y la sala sigue ocupada
    reservas_vencidas = Reserva.objects.filter(
        fecha_termino__lte=timezone.now(),
        sala__disponible=False
    )
    
    # Si se encuentra alguna sala que ya paso su tiempo, entonces la liberamos o dejamos disponible
    for reserva in reservas_vencidas:
        sala = reserva.sala
        sala.disponible = True
        sala.save()

    # Una vez hecho lo anterior volvemos a pedir las salas a la base de datos y actualizamos en la pagina
    salas = Sala.objects.all()
    return render(request, 'lista_salas.html', {'salas': salas})


# Esta vista muestra los detalles de las salas (en especifico por ejemplo sala/1 muestra los detalles de esta misma) y ademas maneja el formulario de reserva
def detalle_sala(request, sala_id):

    # Una vez buscada la sala por su id si esta no se encuentra entonces tira un error 404 que es lo que importamos para generar errores de manera correcta
    sala = get_object_or_404(Sala, pk=sala_id)
    reserva_activa = None

    # Si la sala esta ocupada aqui podemos saber hasta que hora esta ocupada, asi que lo que hace esta parte es 
    # Buscar la reserva que este activa en este momento
    if not sala.disponible:
        reserva_activa = Reserva.objects.filter(
            sala=sala, 
            fecha_termino__gt=timezone.now()
        ).last()

    # Aqui se procesa el formulario solo si la sala esta disponible, si no este no se procesa
    if request.method == 'POST' and sala.disponible:
        form = ReservaForm(request.POST)
        
        if form.is_valid():
            # Esto de commit false lo uso para preparar la reserva PERO no guardarla aun
            reserva = form.save(commit=False)
            
            # Se le asigna la sala a la reserva
            reserva.sala = sala

            # Y aqui guardamos de una vez por todas, donde tambien se activa la logica de las 2 horas de limite para disponibilizar la sala (la logica del modelo)
            reserva.save()
            
            # Si resulta bien el usuario vuelve a la lista
            return redirect('lista_salas')
    else:
        # Si el usuario entra por primera vez a la pagina y no ha enviado nada creamos el formulario en blanco para que pueda escribir
        form = ReservaForm()

    # Aqui mostramos la pagina con toda la informacion preparada
    return render(request, 'detalle_sala.html', {
        'sala': sala,
        'form': form,
        'reserva_activa': reserva_activa
    })