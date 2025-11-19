from django.urls import path
from . import views


# Aqui estan las urls o direccionamientos de nuestra pagina
urlpatterns = [
    # Esta es la ruta de la pagina principal es decir la default
    path('', views.lista_salas, name='lista_salas'),

    # Esta ruta es la ruta de las salas, es decir cuando entras a una ocupara siempre sala pero se le añade el identificador para saber si es la sala/1 o la sala/20
    path('sala/<int:sala_id>/', views.detalle_sala, name='detalle_sala'),
]