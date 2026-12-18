from django import forms
from django.forms import ModelForm, ValidationError, inlineformset_factory  

from .models import Integrante, Projeto

class ProjetoForm(ModelForm):
    model = Projeto
    fields = ['titulo', 'resumo', 'area', 'orientador', 'coorientador', 'banner']

    def clean_titulo(self):
        clean_titulo = self.cleaned_data["titulo"]
        if clean_titulo.upper() == clean_titulo:
            self.add_error("titulo", "O título não pode ser escrito todo em letras maiúsculas.")
        return clean_titulo

IntegranteFormSet = inlineformset_factory(
    parent_model=Projeto,
    model=Integrante,
    fields=["nome", "matricula"],
    extra=2,   
)