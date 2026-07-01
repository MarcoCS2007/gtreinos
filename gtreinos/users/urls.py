from django.urls import path
from . import views
from gtreinos.users.views import user_detail_view, user_redirect_view, user_update_view

app_name = "users"

urlpatterns = [
    # ==========================================
    # SUAS ROTAS (Projeto Original)
    # ==========================================
    path("", views.home, name="home"),
    path("cadastro/escolha/", views.escolher_perfil, name="escolher_perfil"),
    path("cadastro/aluno/", views.cadastro_aluno, name="cadastro_aluno"),
    path("cadastro/professor/", views.cadastro_professor, name="cadastro_professor"),

    # ==========================================
    # ROTAS DO COOKIECUTTER (Não Apague)
    # ==========================================
    path("~redirect/", view=user_redirect_view, name="redirect"),
    path("~update/", view=user_update_view, name="update"),
    
    # IMPORTANTE: Deixe a rota de 'detail' por último. 
    # Como ela captura qualquer <str:username>, se ficar no topo ela pode 
    # engolir acidentalmente as rotas como 'cadastro/aluno/'
    path("<str:username>/", view=user_detail_view, name="detail"),
]