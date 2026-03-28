import re
from django.core.exceptions import ValidationError


# ─── RUT ────────────────────────────────────────────────────────────────────

def _calcular_dv(rut_numerico: int) -> str:
    """Calcula el dígito verificador de un RUT usando módulo 11."""
    serie = [2, 3, 4, 5, 6, 7]
    reverso = [int(d) for d in reversed(str(rut_numerico))]
    suma = sum(d * serie[i % 6] for i, d in enumerate(reverso))
    resto = 11 - (suma % 11)
    if resto == 11:
        return "0"
    if resto == 10:
        return "K"
    return str(resto)


def validar_rut(valor: str) -> str:
    """
    Valida y normaliza un RUT chileno.

    Acepta formatos:
        12.345.678-5   12345678-5   12345678   12.345.678-K

    Retorna el RUT normalizado como '12345678-5'.
    Lanza ValidationError si el formato o DV es incorrecto.
    """
    if not valor:
        raise ValidationError("El RUT no puede estar vacío.")

    limpio = valor.upper().strip()
    # Eliminar puntos de miles
    limpio = limpio.replace(".", "")

    # Separar cuerpo y DV
    if "-" in limpio:
        partes = limpio.split("-")
        if len(partes) != 2:
            raise ValidationError("Formato de RUT inválido.")
        cuerpo, dv = partes
    else:
        # Sin guión: último carácter es el DV
        cuerpo, dv = limpio[:-1], limpio[-1]

    if not cuerpo.isdigit():
        raise ValidationError("El cuerpo del RUT debe contener solo dígitos.")
    if dv not in "0123456789K":
        raise ValidationError("El dígito verificador del RUT es inválido.")

    rut_num = int(cuerpo)
    dv_esperado = _calcular_dv(rut_num)

    if dv != dv_esperado:
        raise ValidationError(
            f"El dígito verificador '{dv}' no corresponde al RUT. "
            f"Se esperaba '{dv_esperado}'."
        )

    return f"{rut_num}-{dv_esperado}"


# ─── TELÉFONO ────────────────────────────────────────────────────────────────

def normalizar_telefono_chile(valor: str) -> str:
    """
    Normaliza un teléfono chileno a 9 dígitos nacionales.

    Acepta:
        +56 9 8765 4321   +56987654321   9 8765 4321   987654321
        09 8765 4321  (con 0 delante, formato antiguo)

    Retorna: '987654321'
    Lanza ValidationError si no quedan exactamente 9 dígitos.
    """
    if not valor:
        raise ValidationError("El teléfono no puede estar vacío.")

    # Eliminar espacios y guiones
    limpio = re.sub(r"[\s\-]", "", valor.strip())

    # Quitar prefijo internacional +56 o 56
    if limpio.startswith("+56"):
        limpio = limpio[3:]
    elif limpio.startswith("56") and len(limpio) > 9:
        limpio = limpio[2:]

    # Quitar cero nacional antepuesto (09...)
    if limpio.startswith("0") and len(limpio) == 10:
        limpio = limpio[1:]

    if not limpio.isdigit():
        raise ValidationError("El teléfono solo debe contener dígitos.")

    if len(limpio) != 9:
        raise ValidationError(
            "El teléfono debe tener exactamente 9 dígitos nacionales "
            "(ej: 987654321 o +56 9 8765 4321)."
        )

    return limpio
