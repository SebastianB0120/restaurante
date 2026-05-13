from django import forms

from .models import Plato


class PlatoForm(forms.ModelForm):
    class Meta:
        model = Plato
        fields = ['nombre_plato', 'descripcion', 'precio', 'categoria', 'disponible']
        labels = {
            'nombre_plato': 'Nombre',
            'descripcion': 'Descripción',
            'precio': 'Precio',
            'categoria': 'Categoría',
            'disponible': 'Disponible',
        }
        widgets = {
            'precio': forms.NumberInput(attrs={'step': '0.01'}),
            'disponible': forms.CheckboxInput(),
        }
