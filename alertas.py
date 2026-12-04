"""Procesamiento simulado de lecturas y alarmas de sobrecorriente."""

from math import isfinite

LIMITE_SOBRECORRIENTE_A = 25.0


class MonitorCorriente:
    """Prepara un conjunto para consultar lecturas históricas."""

    def __init__(self, historial):
        lecturas = list(historial)
        if not all(
            isinstance(valor, (int, float))
            and not isinstance(valor, bool)
            and isfinite(valor)
            for valor in lecturas
        ):
            raise ValueError("El historial requiere números finitos.")
        self._historico = set(lecturas)

    def evaluar(self, lectura_actual):
        """Devuelve presencia en historial y alarma independiente."""
        if (
            not isinstance(lectura_actual, (int, float))
            or isinstance(lectura_actual, bool)
            or not isfinite(lectura_actual)
        ):
            raise ValueError("La lectura debe ser un número finito.")
        return {
            "lectura_a": float(lectura_actual),
            "existe_en_historial": lectura_actual in self._historico,
            "alarma": lectura_actual > LIMITE_SOBRECORRIENTE_A,
        }


def buscar_lineal(historial, valor):
    """Recorre todo el historial para comparar rendimiento."""
    existe = False
    for lectura in historial:
        if lectura == valor:
            existe = True
    return existe
