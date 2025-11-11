Aquí tienes un ejemplo de cómo llamar a la API proporcionada, extraer sus datos y mostrarlos en tarjetas en un sitio web utilizando Django. Este ejemplo te guiará a través de la creación de un proyecto Django, la configuración de una vista para llamar a la API y la creación de una plantilla HTML para mostrar los datos.

### Paso 1: Crear un Nuevo Proyecto Django

1. **Crea un nuevo directorio para tu proyecto** y navega a él en la terminal.
2. **Crea un entorno virtual** (opcional pero recomendado):
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Windows usa `venv\Scripts\activate`
   ```

3. **Instala Django y Requests**:
   ```bash
   pip install django requests
   ```

4. **Crea un nuevo proyecto Django**:
   ```bash
   django-admin startproject turismo
   cd turismo
   ```

5. **Crea una nueva aplicación Django**:
   ```bash
   python manage.py startapp categorias
   ```

### Paso 2: Configurar el Proyecto Django

1. **Añade la nueva aplicación a `settings.py`**:

import os
from pathlib import Path

    BASE_DIR = Path(__file__).resolve().parent.parent

   Abre `turismo/settings.py` y añade `'categorias'` a la lista de `INSTALLED_APPS`:

   ```python
   INSTALLED_APPS = [
       ...
       'categorias',
   ]
   ```
   STATIC_URL = "static/"

STATICFILES_DIRS = [
                    os.path.join(BASE_DIR, '/categorias/static'),]

                    

### Paso 3: Crear la Vista para Llamar a la API

1. **Abre `categorias/views.py`** y añade el siguiente código:

```python
from django.shortcuts import render
import requests

def object_content_view(request):
    url = 'https://datosabiertos-catastro-apis.buenosaires.gob.ar/getCategorias' 
    data = []  # Inicializar como lista vacía
    try:
        response = requests.get(url, headers={'accept': 'application/json'})
        response.raise_for_status()
        data = response.json().get('categorias', [])  # Extraer categorías
    except requests.exceptions.RequestException as e:
        print(f"Error al llamar a la API: {e}")

    return render(request, 'categorias/datos.html', {'data': data})

def home_view(request):
    return render(request, 'categorias/home.html')

def formulario_view(request):
    return render(request, 'categorias/formulario.html')

def contacto_view(request):
    return render(request, 'categorias/contacto.html')

    '''

### Paso 4: Configurar las URLs

1. **Crea un archivo `urls.py` en la carpeta de la aplicación `categorias`** y añade el siguiente código:

```python
from django.urls import path
from .views import object_content_view, home_view, contacto_view, formulario_view

urlpatterns = [
    path('', object_content_view, name='categorias'),
    path('home/', home_view, name='home'),
    path('contacto/', contacto_view, name='contacto'),
    path('formulario/', formulario_view, name='formulario'),
]
```

2. **Incluye las URLs de la aplicación en `turismo/urls.py`**:

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('categorias/', include('categorias.urls')),  # Incluir las URLs de la aplicación
]
```

### Paso 5: Crear la Plantilla HTML

1. **Crea una carpeta llamada `templates` dentro de la carpeta `categorias`**.
2. **Dentro de la carpeta `templates`, crea otra carpeta llamada `categorias`**.
3. **Crea un archivo llamado `index.html` en `categorias/templates/categorias/`** y añade el siguiente código:

```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Categorías</title>
</head>
<body>
    <h1>Categorías de Catastro</h1>
    <div id="categorias">
        {% for categoria in categorias %}
            <div class="tarjeta">
                <h2>{{ categoria.nombre }}</h2>
                <p>ID: {{ categoria.id }}</p>
                <p>Descripción: {{ categoria.descripcion }}</p>
            </div>
        {% endfor %}
    </div>
</body>
</html>
```

### Paso 6: Ejecutar la Aplicación

1. **Ejecuta las migraciones**:
   ```bash
   python manage.py migrate
   ```

2. **Ejecuta el servidor de desarrollo**:
   ```bash
   python manage.py runserver
   ```

3. **Abre tu navegador** y ve a `http://127.0.0.1:8000/categorias/`. Deberías ver las categorías extraídas de la API mostradas en tarjetas.

### Explicación del Código


- **Requests**: Se utiliza para hacer la llamada a la API y obtener los datos.
- **Renderización de Plantillas**: Django utiliza su sistema de plantillas para renderizar HTML. Los datos obtenidos de la API se pasan a la plantilla `index.html`.
- **HTML y CSS**: Se utiliza HTML para estructurar la página y CSS para dar estilo a las tarjetas.

### Notas Finales

- Asegúrate de que tu entorno virtual esté activado y que todas las dependencias estén instaladas correctamente.
- Puedes personalizar el estilo de las tarjetas y la presentación según tus necesidades.

Con este enfoque, puedes llamar a la API y mostrar los datos de manera efectiva en un sitio web Django. Si tienes alguna pregunta o necesitas más detalles, ¡no dudes en preguntar!



#################################################################################################################################################################################################################################

def registrarse(request):
    if request.method == 'GET':
        return render(request, 'registrarse.html', {
        'form': UserCreationForm
        })
    if request.POST['password1'] == request.POST['password2']:  # comparo si los password son iguales
        try:
            user = User.objects.create_user(username=request.POST['username'],
            password=request.POST['password1'])  # traigo los datos del formulario
            user.save()  # aca estoy guardando en la BD
            login(request, user)# creando un login                
            return redirect('tareas')
        except:
            return render(request, 'registrarse.html', {
                'form': UserCreationForm,
                'error': 'El usuario ya existe'
    })            
    return render(request, 'registrarse.html', {
                'form': UserCreationForm,
                'error': 'Las contraseñas no coinciden'
    }) 

    
def cerrar_sesion(request):
    logout(request)  # Cierra la sesión del usuario
    return redirect( "index")

   
def loguearse(request):
    if request.method == 'GET':# verificamos si esta solicitando un dato 
        return render(request, 'loguearse.html', {
            'form': AuthenticationForm
            })  #si el metodo es GET enviamos el formulario 
    usuario = authenticate(request, username=request.POST['username'],
    password=request.POST['password'])# verificamos si el usuario existe
    if usuario is None:# si el usuario existe lo logueamos 
        return render(request, 'loguearse.html', {
            'form': AuthenticationForm,
            'error': 'Usuario o contraseña incorrectos',
        })
    login(request, usuario)
    return redirect('tareas')
           
