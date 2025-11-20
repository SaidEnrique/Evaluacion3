from django.db import models
from django.utils import timezone
from datetime import timedelta

class Sala(models.Model):
    nombre = models.CharField(max_length=100)
    capacidad_maxima = models.IntegerField()
    disponible = models.BooleanField(default=True, verbose_name="Habilitada")

    def __str__(self):
        return self.nombre

    def esta_ocupada_ahora(self):
        ahora = timezone.now()
        return self.reservas.filter(fecha_inicio__lte=ahora, fecha_termino__gte=ahora).first()

class Reserva(models.Model):
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE, related_name='reservas')
    rut_persona = models.CharField(max_length=12, verbose_name="RUT Solicitante")
    fecha_inicio = models.DateTimeField(default=timezone.now)
    fecha_termino = models.DateTimeField(editable=True)

    def save(self, *args, **kwargs):
        if not self.fecha_termino:
            self.fecha_termino = self.fecha_inicio + timedelta(hours=2)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.rut_persona} en {self.sala}"
