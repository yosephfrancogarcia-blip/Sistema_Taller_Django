from django.urls import path
from . import views

urlpatterns = [

    path('', views.ventas, name='ventas'),

    path(
        'editar/<int:id>/',
        views.editar_venta,
        name='editar_venta'
    ),

    path(
        'eliminar/<int:id>/',
        views.eliminar_venta,
        name='eliminar_venta'
    ),

]