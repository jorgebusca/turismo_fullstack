from django.shortcuts import render
import requests

# Create your views here.

def categorias_view(request):
    url = 'https://datosabiertos-catastro-apis.buenosaires.gob.ar/getCategorias' 
    
    data = [] # Lista vacía para almacenar los datos obtenidos
    
    try:
        response = requests.get(url, headers={'Accept': 'application/json'})
        response.raise_for_status()  # Verifica si la solicitud fue exitosa
        data = response.json()  # Convierte la respuesta JSON en un objeto de Python
    except requests.exceptions.RequestException as e:
        print(f"Error al obtener los datos: {e}")
        
    return render(request, 'categorias/categorias.html', {'data': data})
        
def index(request):
    return render(request, 'categorias/index.html')

def nosotros(request):
    return render(request, 'categorias/nosotros.html')

def contacto(request):
    return render(request, 'categorias/contacto.html')

def formulario_contacto(request):
    return render(request, 'categorias/formulario_contacto.html')

def usuarios(request):
    return render(request, 'categorias/usuarios.html')

def loguearse(request):
    return render(request, 'categorias/loguearse.html')

def registrarse(request):
    return render(request, 'categorias/registrarse.html')

def tareas(request):
    return render(request, 'categorias/tareas.html')

def crear_tarea(request):
    return render(request, 'categorias/crear_tarea.html')
