from django import forms
from .models import MaterialEntry


class MaterialEntryForm(forms.ModelForm):
    class Meta:
        model = MaterialEntry
        fields = ['category', 'brand', 'unit', 'quantity_per_pole']
        widgets = {
            'category': forms.Select(attrs={'class': 'input'}),
            'brand': forms.TextInput(attrs={'class': 'input', 'placeholder': 'Марка / Назва'}),
            'unit': forms.Select(attrs={'class': 'input'}),
            'quantity_per_pole': forms.NumberInput(attrs={'class': 'input', 'step': '0.01', 'min': '0'}),
        }