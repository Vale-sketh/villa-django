from django.contrib import admin
from .models import Solicitud

@admin.register(Solicitud)
class SolicitudAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'comentarios', 'fecha')
    list_filter = ( 'fecha',)
    search_fields = ('comentarios', )
    
    
