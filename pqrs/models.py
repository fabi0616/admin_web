from django.db import models

class PQRS(models.Model):
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=50)
    descripcion = models.TextField()
    fecha = models.DateField()

    def __str__(self):
        return f"{self.tipo} - {self.nombre}"