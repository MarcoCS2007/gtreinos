from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django.views.generic import DetailView, RedirectView, UpdateView

# === SEUS IMPORTS ===
from django.shortcuts import render, HttpResponse, redirect
from django.contrib.auth.decorators import login_required
from .models import Professor, Aluno
from .forms import ProfessorForm, AlunoForm

User = get_user_model()


# ==========================================
# VIEWS PADRÃO DO COOKIECUTTER (NÃO APAGUE)
# ==========================================

class UserDetailView(LoginRequiredMixin, DetailView):
    model = User
    slug_field = "username"
    slug_url_kwarg = "username"

class UserUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = User
    fields = ["name"]
    success_message = _("Information successfully updated")

    def get_success_url(self):
        assert self.request.user.is_authenticated
        return self.request.user.get_absolute_url()

    def get_object(self):
        return self.request.user

class UserRedirectView(LoginRequiredMixin, RedirectView):
    permanent = False

    def get_redirect_url(self):
        return reverse("users:detail", kwargs={"username": self.request.user.username})


# ==========================================
# SUAS VIEWS CUSTOMIZADAS (COLADAS AQUI)
# ==========================================

@login_required
def home(request):
    if not (hasattr(request.user, 'aluno') or hasattr(request.user, 'professor')):
        return redirect('users:escolher_perfil')
    return redirect('core:home')

@login_required
def escolher_perfil(request):
    if hasattr(request.user, 'aluno') or hasattr(request.user, 'professor'):
        return redirect('users:home')
    return render(request, 'users/escolher_perfil.html')

@login_required
def cadastro_aluno(request):
    if request.method == 'POST':
        form = AlunoForm(request.POST)

        if form.is_valid():
            perfil_aluno = form.save(commit=False)
            perfil_aluno.user = request.user
            perfil_aluno.save()
            return redirect('users:home')
    else:
        form = AlunoForm()
        return render(request, 'users/cadastro_aluno.html', {'form': form})

@login_required
def cadastro_professor(request):
    if request.method == 'POST':
        form = ProfessorForm(request.POST)

        if form.is_valid():
            perfil_professor = form.save(commit=False)
            perfil_professor.user = request.user
            perfil_professor.save()
            return redirect('users:home')
    else:
        form = ProfessorForm()
        return render(request, 'users/cadastro_professor.html', {'form': form})
    
# Adicione isso ao final do arquivo gtreinos/users/views.py:

user_detail_view = UserDetailView.as_view()
user_update_view = UserUpdateView.as_view()
user_redirect_view = UserRedirectView.as_view()