import uuid
from django.db import models
from django.contrib.auth.models import User


class Solicitud(models.Model):
    usuario = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='solicitudes'
    )

    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=15)
    boleto_token = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
    )
    comentarios = models.TextField(blank=True)
    fecha = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.nombre} - {self.comentarios} - {self.fecha}"