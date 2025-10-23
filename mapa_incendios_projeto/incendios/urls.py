from django.urls import path
from . import views

urlpatterns = [
    # A rota principal '/' que renderiza o mapa
    path('', views.mapa_view, name='mapa'),
    
    # A rota de API '/api/focos/' que retorna os dados em JSON
    path('api/focos/', views.focos_incendio_api, name='focos_incendio_api'),
]
