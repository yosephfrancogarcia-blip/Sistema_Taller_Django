from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .models import Venta
from .forms import VentaForm


def ventas(request):

    if request.method == 'POST':

        formulario = VentaForm(request.POST)

        if formulario.is_valid():

            formulario.save()

            return redirect('ventas')

    else:

        formulario = VentaForm()

    ventas_lista = Venta.objects.all()

    paginador = Paginator(ventas_lista, 10)

    pagina = request.GET.get('page')

    ventas = paginador.get_page(pagina)

    return render(
        request,
        'ventas.html',
        {
            'ventas': ventas,
            'formulario': formulario
        }
    )


def editar_venta(request, id):

    venta = get_object_or_404(Venta, id=id)

    if request.method == 'POST':

        formulario = VentaForm(request.POST, instance=venta)

        if formulario.is_valid():

            formulario.save()

            return redirect('ventas')

    else:

        formulario = VentaForm(instance=venta)

    return render(
        request,
        'editar_venta.html',
        {
            'formulario': formulario
        }
    )


def eliminar_venta(request, id):

    venta = get_object_or_404(Venta, id=id)

    if request.method == 'POST':

        venta.delete()

        return redirect('ventas')

    return render(
        request,
        'eliminar_venta.html',
        {
            'venta': venta
        }
    )