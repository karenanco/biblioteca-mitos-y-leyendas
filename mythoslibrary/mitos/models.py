from django.db import models


class Continente(models.Model):
    NOMBRE_CHOICES = [
        ('AF', 'África'),
        ('AS', 'Asia'),
        ('EU', 'Europa'),
        ('AM', 'América'),
        ('OC', 'Oceanía'),
        ('OT', 'Territorios/Otros'),
    ]
    nombre = models.CharField(max_length=2, choices=NOMBRE_CHOICES, unique=True)

    def __str__(self):
        return self.get_nombre_display()

    class Meta:
        verbose_name = "Continente"
        verbose_name_plural = "Continentes"


class Pais(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    continente = models.ForeignKey(
        Continente, on_delete=models.CASCADE, related_name='paises'
    )
    codigo_iso = models.CharField(
        max_length=3, blank=True, null=True,
        help_text="Código ISO 3166-1 alpha-3 para banderas"
    )

    class Meta:
        verbose_name = "País"
        verbose_name_plural = "Países"

    def __str__(self):
        return self.nombre


class MitoLeyenda(models.Model):
    titulo = models.CharField(max_length=150)
    pais = models.ForeignKey(
        Pais, on_delete=models.CASCADE, related_name='mitos'
    )
    descripcion = models.TextField(
        help_text="Breve e interesante descripción del mito."
    )

    class Meta:
        verbose_name = "Mito o Leyenda"
        verbose_name_plural = "Mitologías y Leyendas"

    def __str__(self):
        return f"{self.titulo} ({self.pais.nombre})"
