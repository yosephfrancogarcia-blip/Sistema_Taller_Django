from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .models import Producto
from .forms import ProductoForm


def inventario(request):

    if request.method == 'POST':
        formulario = ProductoForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('inventario')

    else:
        formulario = ProductoForm()

    productos_lista = Producto.objects.all()

    paginador = Paginator(productos_lista, 10)

    pagina = request.GET.get('page')

    productos = paginador.get_page(pagina)

    return render(
        request,
        'inventario.html',
        {
            'productos': productos,
            'formulario': formulario
        }
    )


def editar_producto(request, id):

    producto = get_object_or_404(Producto, id=id)

    if request.method == 'POST':

        formulario = ProductoForm(request.POST, instance=producto)

        if formulario.is_valid():
            formulario.save()

            return redirect('inventario')

    else:

        formulario = ProductoForm(instance=producto)

    return render(
        request,
        'editar_producto.html',
        {
            'formulario': formulario
        }
    )


def eliminar_producto(request, id):

    producto = get_object_or_404(Producto, id=id)

    if request.method == 'POST':

        producto.delete()

        return redirect('inventario')

    return render(
        request,
        'eliminar_producto.html',
        {
            'producto': producto
        }
    )