from django.shortcuts import render, redirect, get_object_or_404
from .models import Apartamento
from .forms import ApartamentoForm


def lista_apartamentos(request):
    apartamentos = Apartamento.objects.all()
    return render(request, 'lista_apartamentos.html', {
        'apartamentos': apartamentos
    })


def agregar_apartamento(request):
    if request.method == "POST":
        formulario = ApartamentoForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_apartamentos')
    else:
        formulario = ApartamentoForm()

    return render(request, 'agregar_apartamento.html', {
        'formulario': formulario
    })


def editar_apartamento(request, id):
    apartamento = get_object_or_404(Apartamento, id=id)

    if request.method == "POST":
        formulario = ApartamentoForm(request.POST, instance=apartamento)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_apartamentos')
    else:
        formulario = ApartamentoForm(instance=apartamento)

    return render(request, 'agregar_apartamento.html', {
        'formulario': formulario
    })


def eliminar_apartamento(request, id):
    apartamento = get_object_or_404(Apartamento, id=id)

    if request.method == "POST":
        apartamento.delete()
        return redirect('lista_apartamentos')

    return render(request, 'eliminar_apartamento.html', {
        'apartamento': apartamento
    })
