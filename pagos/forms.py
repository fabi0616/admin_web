from django import forms
from .models import Pago


class PagoForm(forms.ModelForm):
    valor = forms.DecimalField(
        max_digits=10,
        decimal_places=2,
        min_value=0
    )

    class Meta:
        model = Pago
        fields = ['apartamento', 'residente', 'fecha_pago', 'valor', 'estado']