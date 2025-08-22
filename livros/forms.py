from django import forms

from .models import Livro


class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = ['nome', 'autor', 'ano_publicacao', 'sinopse']
        widgets = {
            'ano' : forms.DateInput(attrs={'type' : 'date'}, format= '%Y-%m-%d'),
        }