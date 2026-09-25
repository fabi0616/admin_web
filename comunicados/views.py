from django.shortcuts import render, redirect, get_object_or_404
from .models import Comunicado
from .forms import ComunicadoForm


def lista_comunicados(request):
    comunicados = Comunicado.objects.all()
    return render(request, 'lista_comunicados.html', {
        'comunicados': comunicados
    })


def agregar_comunicado(request):
    if request.method == "POST":
        formulario = ComunicadoForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_comunicados')
    else:
        formulario = ComunicadoForm()

    return render(request, 'agregar_comunicado.html', {
        'formulario': formulario
    })


def editar_comunicado(request, id):
    comunicado = get_object_or_404(Comunicado, id=id)

    if request.method == "POST":
        formulario = ComunicadoForm(request.POST, instance=comunicado)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_comunicados')
    else:
        formulario = ComunicadoForm(instance=comunicado)

    return render(request, 'agregar_comunicado.html', {
        'formulario': formulario
    })


def eliminar_comunicado(request, id):
    comunicado = get_object_or_404(Comunicado, id=id)

    if request.method == "POST":
        comunicado.delete()
        return redirect('lista_comunicados')

    return render(request, 'eliminar_comunicado.html', {
        'comunicado': comunicado
    })