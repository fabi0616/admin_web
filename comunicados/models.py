from django.db import models

class Comunicado(models.Model):
    titulo = models.CharField(max_length=100)
    contenido = models.TextField()
    fecha = models.DateField()

    def __str__(self):
        return self.titulo