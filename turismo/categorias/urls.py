from django.urls import path
from .views import categorias_view, index, nosotros, contacto, formulario_contacto, usuarios, loguearse, registrarse, tareas, crear_tarea

urlpatterns = [
    path('', index, name='index'),
    path('categorias/', categorias_view, name='categorias'),
    path('nosotros/', nosotros, name='nosotros'),
    path('contacto/', contacto, name='contacto'),
    path('formulario_contacto/', formulario_contacto, name='formulario_contacto'),  
    path('usuarios/', usuarios, name='usuarios'),
    path('loguearse/', loguearse, name='loguearse'),
    path('registrarse/', registrarse, name='registrarse'),
    path('tareas/', tareas, name='tareas'),
    path('crear_tarea/', crear_tarea, name='crear_tarea '),
]