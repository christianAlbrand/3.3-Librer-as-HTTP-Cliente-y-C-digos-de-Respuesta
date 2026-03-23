from django.urls import path
from .views import mercado_global

urlpatterns = [
    path('', mercado_global, name='inicio'),  # raíz del sitio
    path('mercado-global/', mercado_global, name='mercado_global'),
]