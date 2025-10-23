from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Envia qualquer URL que não seja 'admin/' para o app 'incendios'
    path('', include('incendios.urls')), 
]
