"""Corrección de TypeError por entrada de texto (ejercicio adicional)."""

from math import isfinite

FACTOR_POTENCIA_REFERENCIA = 0.85


def evaluar_factor_potencia(lectura):
    """Convierte la entrada y compara contra el valor académico 0.85."""
    if isinstance(lectura, bool):
        raise ValueError("El factor debe ser numérico.")
    try:
        valor = float(str(lectura).strip().replace(",", "."))
    except (ValueError, TypeError) as exc:
        raise ValueError("Ingrese un factor numérico.") from exc
    if not isfinite(valor) or not 0 <= valor <= 1:
        raise ValueError("El factor debe estar entre 0 y 1.")
    return {
        "factor": valor,
        "bajo_estandar": valor < FACTOR_POTENCIA_REFERENCIA,
    }
