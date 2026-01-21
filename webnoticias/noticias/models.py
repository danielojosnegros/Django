from django.db import models

# Create your models here.

class Noticia(models.Model):
    titulo =  models.CharField(max_length=300)
    texto = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)
