from django.shortcuts import render, redirect, get_object_or_404
from .models import PQRS
from .forms import PQRSForm


def lista_pqrs(request):
    pqrs = PQRS.objects.all()
    return render(request, 'lista_pqrs.html', {
        'pqrs': pqrs
    })


def agregar_pqrs(request):
    if request.method == "POST":
        formulario = PQRSForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_pqrs')
    else:
        formulario = PQRSForm()

    return render(request, 'agregar_pqrs.html', {
        'formulario': formulario
    })


def editar_pqrs(request, id):
    pqrs = get_object_or_404(PQRS, id=id)

    if request.method == "POST":
        formulario = PQRSForm(request.POST, instance=pqrs)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_pqrs')
    else:
        formulario = PQRSForm(instance=pqrs)

    return render(request, 'agregar_pqrs.html', {
        'formulario': formulario
    })


def eliminar_pqrs(request, id):
    pqrs = get_object_or_404(PQRS, id=id)

    if request.method == "POST":
        pqrs.delete()
        return redirect('lista_pqrs')

    return render(request, 'eliminar_pqrs.html', {
        'pqrs': pqrs
    })