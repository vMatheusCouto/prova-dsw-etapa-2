from django.views.generic import CreateView
from django.urls import reverse_lazy
from django.contrib.auth.views import LogoutView

from django.contrib.auth.models import User


class SignUpView(CreateView):
    model = User
    fields = ['username', 'password']
    template_name = 'contas/signup.html'
    success_url = reverse_lazy('projetos:index')

class Logout(LogoutView):
    success_url = reverse_lazy('projetos:index')
