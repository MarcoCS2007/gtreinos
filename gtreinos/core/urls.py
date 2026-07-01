from django.urls import path
from gtreinos.core.views import dashboard

app_name = 'core'

urlpatterns = [
    path('', dashboard, name='home')
]