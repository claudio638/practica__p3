from django import forms
from django.core.exceptions import ValidationError

from .models import Cliente
from .validators import validar_rut, normalizar_telefono_chile


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ["nombre", "correo", "telefono", "rut"]
        widgets = {
            "nombre": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Ej: Juan Pérez"}
            ),
            "correo": forms.EmailInput(
                attrs={"class": "form-control", "placeholder": "Ej: juan@correo.cl"}
            ),
            "telefono": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: +56 9 8765 4321 o 987654321",
                }
            ),
            "rut": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: 12.345.678-5",
                }
            ),
        }

    def clean_rut(self):
        valor = self.cleaned_data.get("rut", "")
        return validar_rut(valor)

    def clean_telefono(self):
        valor = self.cleaned_data.get("telefono", "")
        return normalizar_telefono_chile(valor)
