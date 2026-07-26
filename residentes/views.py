from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from .models import Residente
from .forms import ResidenteForm


def inicio(request):
    return render(request, 'inicio.html')


from django.core.paginator import Paginator

def lista_residentes(request):

    lista = Residente.objects.all()

    paginador = Paginator(lista, 10)

    pagina = request.GET.get('page')

    residentes = paginador.get_page(pagina)

    return render(request, 'lista_residentes.html', {
        'residentes': residentes
    })


def agregar_residente(request):

    if request.method == "POST":
        formulario = ResidenteForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_residentes')

    else:
        formulario = ResidenteForm()

    return render(request, 'agregar_residente.html', {
        'formulario': formulario
    })


def editar_residente(request, id):

    residente = Residente.objects.get(id=id)

    if request.method == "POST":
        formulario = ResidenteForm(request.POST, instance=residente)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_residentes')

    else:
        formulario = ResidenteForm(instance=residente)

    return render(request, 'agregar_residente.html', {
        'formulario': formulario
    })


def eliminar_residente(request, id):

    residente = Residente.objects.get(id=id)

    if request.method == "POST":
        residente.delete()
        return redirect('lista_residentes')

    return render(request, 'eliminar_residente.html', {
        'residente': residente
    })