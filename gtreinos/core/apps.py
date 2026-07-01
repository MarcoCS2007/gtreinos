from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'gtreinos.core'  # <--- Adicione o prefixo gtreinos.