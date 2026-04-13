from django import forms
from .models import Project, PoleType


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'input', 'placeholder': 'Назва проєкту'}),
            'description': forms.Textarea(attrs={'class': 'input', 'rows': 2, 'placeholder': 'Опис (необов\'язково)'}),
        }


class PoleTypeForm(forms.ModelForm):
    class Meta:
        model = PoleType
        fields = ['name', 'quantity', 'notes']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'input', 'placeholder': 'Тип опори (напр. П10)'}),
            'quantity': forms.NumberInput(attrs={'class': 'input', 'min': 0}),
            'notes': forms.TextInput(attrs={'class': 'input', 'placeholder': 'Примітки'}),
        }