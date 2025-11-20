from django.contrib import admin
from .models import Sala, Reserva

@admin.register(Sala)
class SalaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'capacidad_maxima', 'disponible')
    list_filter = ('disponible',)

@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('sala', 'rut_persona', 'fecha_inicio','fecha_termino' )
    readonly_fields = ('fecha_inicio', )
