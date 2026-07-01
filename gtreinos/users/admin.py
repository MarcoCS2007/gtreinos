from allauth.account.decorators import secure_admin_login
from django.conf import settings
from django.contrib import admin
from django.contrib.auth import admin as auth_admin
from django.utils.translation import gettext_lazy as _

from .forms import UserAdminChangeForm
from .forms import UserAdminCreationForm
from .models import User, Professor, Aluno

if settings.DJANGO_ADMIN_FORCE_ALLAUTH:
    # Force the `admin` sign in process to go through the `django-allauth` workflow:
    # https://docs.allauth.org/en/latest/common/admin.html#admin
    admin.autodiscover()
    admin.site.login = secure_admin_login(admin.site.login)  # type: ignore[method-assign]


@admin.register(User)
class UserAdmin(auth_admin.UserAdmin):
    form = UserAdminChangeForm
    add_form = UserAdminCreationForm
    fieldsets = (
        (None, {"fields": ("username", "password")}),
        (_("Personal info"), {"fields": ("name", "email")}),
        (
            _("Permissions"),
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                ),
            },
        ),
        (_("Important dates"), {"fields": ("last_login", "date_joined")}),
    )
    list_display = ["username", "name", "is_superuser"]
    search_fields = ["name"]

# A classe UserAdmin do Cookiecutter já vai estar registrada lá em cima.
# Adicione apenas os registros dos seus novos modelos aqui embaixo:

@admin.register(Professor)
class ProfessorAdmin(admin.ModelAdmin):
    list_display = ("user", "cref")
    search_fields = ("user__username", "user__email", "cref")

@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ("user", "professor", "idade", "peso", "altura")
    search_fields = ("user__username", "user__email")
    list_filter = ("sexo", "professor")