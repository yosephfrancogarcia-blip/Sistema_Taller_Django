from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .models import Cliente
from .forms import ClienteForm


def clientes(request):

    if request.method == 'POST':

        formulario = ClienteForm(request.POST)

        if formulario.is_valid():
            formulario.save()

            return redirect('clientes')

    else:

        formulario = ClienteForm()

    clientes_lista = Cliente.objects.all()

    paginador = Paginator(clientes_lista, 10)

    pagina = request.GET.get('page')

    clientes = paginador.get_page(pagina)

    return render(
        request,
        'clientes.html',
        {
            'clientes': clientes,
            'formulario': formulario
        }
    )


def editar_cliente(request, id):

    cliente = get_object_or_404(Cliente, id=id)

    if request.method == 'POST':

        formulario = ClienteForm(request.POST, instance=cliente)

        if formulario.is_valid():

            formulario.save()

            return redirect('clientes')

    else:

        formulario = ClienteForm(instance=cliente)

    return render(
        request,
        'editar_cliente.html',
        {
            'formulario': formulario
        }
    )


def eliminar_cliente(request, id):

    cliente = get_object_or_404(Cliente, id=id)

    if request.method == 'POST':

        cliente.delete()

        return redirect('clientes')

    return render(
        request,
        'eliminar_cliente.html',
        {
            'cliente': cliente
        }
    )