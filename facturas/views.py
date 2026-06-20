from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .models import Factura
from .forms import FacturaForm


def facturas(request):

    if request.method == 'POST':

        formulario = FacturaForm(request.POST)

        if formulario.is_valid():

            formulario.save()

            return redirect('facturas')

    else:

        formulario = FacturaForm()

    facturas_lista = Factura.objects.all()

    paginador = Paginator(facturas_lista, 10)

    pagina = request.GET.get('page')

    facturas = paginador.get_page(pagina)

    return render(
        request,
        'facturas.html',
        {
            'facturas': facturas,
            'formulario': formulario
        }
    )


def editar_factura(request, id):

    factura = get_object_or_404(Factura, id=id)

    if request.method == 'POST':

        formulario = FacturaForm(request.POST, instance=factura)

        if formulario.is_valid():

            formulario.save()

            return redirect('facturas')

    else:

        formulario = FacturaForm(instance=factura)

    return render(
        request,
        'editar_factura.html',
        {
            'formulario': formulario
        }
    )


def eliminar_factura(request, id):

    factura = get_object_or_404(Factura, id=id)

    if request.method == 'POST':

        factura.delete()

        return redirect('facturas')

    return render(
        request,
        'eliminar_factura.html',
        {
            'factura': factura
        }
    )