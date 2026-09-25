from django import forms
from .models import Apartamento

class ApartamentoForm(forms.ModelForm):
    class Meta:
        model = Apartamento
        fields = ['torre', 'piso', 'numero', 'valor_administracion', 'estado']
