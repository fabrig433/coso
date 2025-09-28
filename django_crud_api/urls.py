# project/urls.py
from django.contrib import admin
from django.urls import path, include
 
urlpatterns = [
    path('admin/', admin.site.urls),
 
    # Rutas de la API
    path('api/tasks/', include('tasks.urls')),        # Endpoints de tareas
    path('api/usuarios/', include('usuarios.urls')),  # Endpoints de login/registro
]
