from django.db import models

# MODULO PARA LOS MODELS. ACA VEMOS ENTIDADES

from django.db import models

class Autor(models.Model):
    nombre = models.CharField(max_length=30)
    apellido = models.CharField(max_length=30)
    email = models.EmailField()

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Categoria(models.Model):
    nombre = models.CharField(max_length=30)

    def __str__(self):
        return self.nombre

class Post(models.Model):
    titulo = models.CharField(max_length=50)
    sub_titulo = models.CharField(max_length=50)
    contenido = models.TextField()

    def __str__(self):
        return self.titulo
    
    