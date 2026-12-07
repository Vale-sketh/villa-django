import re

from django import forms
from django.core.exceptions import ValidationError
from .models import Solicitud

class SolicitudForm(forms.ModelForm):
    telefono = forms.CharField(
        max_length=32,
        label='Teléfono para WhatsApp',
        widget=forms.TextInput(attrs={
            'type': 'tel',
            'inputmode': 'tel',
            'autocomplete': 'tel',
            'placeholder': '10 dígitos o +código de país',
        }),
    )

    class Meta:
        model = Solicitud
        fields = ['nombre', 'telefono', 'comentarios']
        widgets = {
            'nombre': forms.TextInput(attrs={'placeholder': 'Tu nombre'}),
            'comentarios': forms.Textarea(attrs={'rows': 3 , 'placeholder': 'Comentarios...'}),
        }

    def clean_telefono(self):
        telefono = self.cleaned_data['telefono'].strip()
        if not re.fullmatch(r'\+?[0-9\s().-]+', telefono):
            raise ValidationError('Ingresa un número de teléfono válido.')

        digitos = ''.join(caracter for caracter in telefono if caracter.isdigit())
        if len(digitos) == 10:
            return '52' + digitos
        if len(digitos) == 12 and digitos.startswith('52'):
            return digitos
        if telefono.startswith('+') and 8 <= len(digitos) <= 15:
            return digitos

        raise ValidationError(
            'Ingresa 10 dígitos de México o el número internacional con + y código de país.'
        )