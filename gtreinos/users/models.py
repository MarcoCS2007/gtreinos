from django.contrib.auth.models import AbstractUser
from django.db.models import CharField
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django.db import models  # <--- ESSA LINHA É A QUE FALTA

class User(AbstractUser):
    """Default custom user model for gtreinos."""

    # Campos que o Cookiecutter já traz por padrão
    name = models.CharField(_("Name of User"), blank=True, max_length=255)
    first_name = None  # type: ignore[assignment]
    last_name = None  # type: ignore[assignment]
    
    # Seus campos de controle de tempo
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def get_absolute_url(self) -> str:
        return reverse("users:detail", kwargs={"username": self.username})
        
    def __str__(self):
        return self.username


# Suas tabelas de perfil conectadas ao User

class Professor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    cref = models.CharField(max_length=20, null=False, blank=False)

    def __str__(self):
        return self.user.username


class Aluno(models.Model):
    SEXO_CHOICES = [
        ('M', 'Masculino'), 
        ('F', 'Feminino'), 
        ('O', 'Outro'), 
        ('N', 'Não informar') # Ajustei o texto de 'Null' para ficar mais amigável na interface
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    peso = models.FloatField(null=False, blank=False)
    altura = models.FloatField(null=False, blank=False)
    idade = models.IntegerField(null=False, blank=False)
    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES, null=False, blank=False)
    
    professor = models.ForeignKey(
        Professor, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='alunos'
    )

    def __str__(self):
        return self.user.username