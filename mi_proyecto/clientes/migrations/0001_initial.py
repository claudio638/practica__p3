from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Cliente",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                (
                    "nombre",
                    models.CharField(max_length=150, verbose_name="Nombre completo"),
                ),
                (
                    "correo",
                    models.EmailField(
                        max_length=254, unique=True, verbose_name="Correo electrónico"
                    ),
                ),
                (
                    "telefono",
                    models.CharField(
                        help_text="Se guarda como 9 dígitos nacionales (ej: 987654321)",
                        max_length=9,
                        verbose_name="Teléfono",
                    ),
                ),
                (
                    "rut",
                    models.CharField(
                        help_text="Formato: 12345678-5 o 12.345.678-5",
                        max_length=12,
                        unique=True,
                        verbose_name="RUT",
                    ),
                ),
            ],
            options={
                "verbose_name": "Cliente",
                "verbose_name_plural": "Clientes",
                "ordering": ["nombre"],
            },
        ),
    ]
