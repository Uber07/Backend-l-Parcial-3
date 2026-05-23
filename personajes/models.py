from django.db import models

# Create your models here.
class Personaje(models.Model):
    nombre_personaje = models.CharField(max_length=100, unique=True)
    descripcion = models.CharField(max_length=300)
    imagen = models.ImageField(upload_to='personajes_images/', blank=True, null=True)
    fecha_creacion = models.DateField(auto_now_add=True)

    # Atributos personalizados FATE
    age = models.IntegerField(null=True, blank=True)
    school = models.CharField(max_length = 100)
    role = models.CharField(max_length = 100)
    damage_type = models.CharField(max_length = 100)
    combat_class = models.CharField(max_length = 100)

    def __str__(self):
        return f"{self.nombre_personaje} ({self.school})"