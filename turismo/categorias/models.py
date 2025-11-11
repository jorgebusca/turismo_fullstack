from django.db import models

# Create your models here.
class usuarios(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    celular = models.CharField(max_length=15)
    clave = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre, self.email