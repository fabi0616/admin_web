from django.shortcuts import render, redirect, get_object_or_404
from .models import Pago
from .forms import PagoForm


def lista_pagos(request):
    pagos = Pago.objects.all()
    return render(request, 'lista_pagos.html', {
        'pagos': pagos
    })


def agregar_pago(request):
    if request.method == "POST":
        formulario = PagoForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_pagos')
    else:
        formulario = PagoForm()

    return render(request, 'agregar_pago.html', {
        'formulario': formulario
    })


def editar_pago(request, id):
    pago = get_object_or_404(Pago, id=id)

    if request.method == "POST":
        formulario = PagoForm(request.POST, instance=pago)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_pagos')
    else:
        formulario = PagoForm(instance=pago)

    return render(request, 'agregar_pago.html', {
        'formulario': formulario
    })


def eliminar_pago(request, id):
    pago = get_object_or_404(Pago, id=id)

    if request.method == "POST":
        pago.delete()
        return redirect('lista_pagos')

    return render(request, 'eliminar_pago.html', {
        'pago': pago
    })