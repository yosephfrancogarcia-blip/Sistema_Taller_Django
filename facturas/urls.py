from django.urls import path
from . import views

urlpatterns = [

    path('', views.facturas, name='facturas'),

    path(
        'editar/<int:id>/',
        views.editar_factura,
        name='editar_factura'
    ),

    path(
        'eliminar/<int:id>/',
        views.eliminar_factura,
        name='eliminar_factura'
    ),

]