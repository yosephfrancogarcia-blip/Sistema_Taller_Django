from django.urls import path
from . import views

urlpatterns = [

    path('', views.clientes, name='clientes'),

    path(
        'editar/<int:id>/',
        views.editar_cliente,
        name='editar_cliente'
    ),

    path(
        'eliminar/<int:id>/',
        views.eliminar_cliente,
        name='eliminar_cliente'
    ),

]