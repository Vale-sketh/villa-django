from django.contrib import admin
from .models import Solicitud

@admin.register(Solicitud)
class SolicitudAdmin(admin.ModelAdmin):
    list_display = ('id', 'municipio', 'codigo_postal', 'tipo_servicio', 'fecha')
    search_fields = ('municipio', 'codigo_postal', 'tipo_servicio')
    list_filter = ('tipo_servicio', 'fecha')
    ordering = ('-fecha',)