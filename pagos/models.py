from django.db import models

class Pago(models.Model):
    apartamento = models.ForeignKey(
        'apartamentos.Apartamento',
        on_delete=models.CASCADE
    )
    residente = models.ForeignKey(
    'residentes.Residente',
    on_delete=models.CASCADE
)
    fecha_pago = models.DateField()
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    estado = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.residente} - {self.apartamento}"