from django.db import models

class Apartamento(models.Model):
    torre = models.CharField(max_length=10)
    piso = models.IntegerField()
    numero = models.CharField(max_length=10)
    valor_administracion = models.DecimalField(max_digits=10, decimal_places=2)
    estado = models.CharField(max_length=20)

    def __str__(self):
        return f"Torre {self.torre} - Apto {self.numero}"