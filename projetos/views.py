from django.views.generic.list import ListView
from django.views.generic import CreateView, DeleteView, DetailView, UpdateView
from django.urls import reverse_lazy
from django.views.generic.edit import ModelFormMixin
from django.contrib.auth.mixins import LoginRequiredMixin



from .models import Projeto
from projetos.forms import ProjetoForm, IntegranteFormSet


class ProjetoListView(ListView):
    model = Projeto
    template_name = "projetos/index.html"
    context_object_name = 'projetos'

class ProjetoDetailView(DetailView):
    model = Projeto

class ProjetoCreateView(LoginRequiredMixin, CreateView, ModelFormMixin):
    model = Projeto
    form = ProjetoForm
    fields = "__all__"
    success_url = reverse_lazy('projetos:index')

class ProjetoUpdateView(LoginRequiredMixin, UpdateView):
    model = Projeto
    form = ProjetoForm
    fields = "__all__"
    success_url = reverse_lazy('projetos:index')

class ProjetoDeleteView(LoginRequiredMixin, DeleteView):
    model = Projeto
    success_url = reverse_lazy('projetos:index')