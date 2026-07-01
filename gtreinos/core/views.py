from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def dashboard(request):
    if not (hasattr(request.user, 'aluno') or hasattr(request.user, 'professor')):
        return redirect('users:escolher_perfil')
    return render(request, 'core/home.html')