"""
URL configuration for itid_principal project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include


# Aqui lo que hago es definir las rutas principales del proyecto 
urlpatterns = [
    
    # Aqui se habilita la url para el admin/ asi el superusuario en este caso admin puede entrar al panel de control y gestionar todo
    path('admin/', admin.site.urls),

    # Esta ruta lo que hace es hacer de pagina principal, donde se conectan las rutas por asi decirlo de gestion y itid 
    path('', include('gestion_itid.urls')),
]