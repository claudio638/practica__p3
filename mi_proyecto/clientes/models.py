from django.db import models


class Cliente(models.Model):
    nombre = models.CharField(max_length=150, verbose_name="Nombre completo")
    correo = models.EmailField(unique=True, verbose_name="Correo electrónico")
    telefono = models.CharField(
        max_length=13,
        verbose_name="Teléfono",
        help_text="Se guarda como 9 dígitos nacionales (ej: 987654321)",
    )
    rut = models.CharField(
        max_length=12,
        unique=True,
        verbose_name="RUT",
        help_text="Formato: 12345678-5 o 12.345.678-5",
    )

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.nombre} ({self.rut})"
