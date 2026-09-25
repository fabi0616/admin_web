from django.db import models


class PQRS(models.Model):
    residente = models.ForeignKey(
        'residentes.Residente',
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    tipo = models.CharField(max_length=50)
    descripcion = models.TextField()
    fecha = models.DateField()

    def __str__(self):
        return f"{self.tipo} - {self.residente}"