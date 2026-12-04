"""Control SIMULADO de caudal basado en la actividad de Tarea 2.

Los valores 12, 18 y 25 L/min son del ejercicio académico; no
representan especificaciones verificadas del equipo WIKA.
"""

from math import isfinite

LIMITE_CRITICO_L_MIN = 25.0
LIMITE_BAJO_L_MIN = 12.0
LIMITE_OPTIMO_L_MIN = 18.0
MAX_CICLOS = 50


def simular_caudal(caudal_inicial=8.0, max_ciclos=MAX_CICLOS):
    """Registra la evolución y detiene el lazo al superar 25 L/min."""
    if (
        isinstance(caudal_inicial, bool)
        or not isinstance(caudal_inicial, (int, float))
        or not isfinite(caudal_inicial)
    ):
        raise ValueError("El caudal debe ser un número finito.")
    if not isinstance(max_ciclos, int) or not 1 <= max_ciclos <= 50:
        raise ValueError("El número de ciclos debe estar entre 1 y 50.")

    caudal = float(caudal_inicial)
    historial = []
    for ciclo in range(1, max_ciclos + 1):
        if caudal > LIMITE_CRITICO_L_MIN:
            historial.append((ciclo, caudal, "PARADA POR ALARMA"))
            break
        if caudal < LIMITE_BAJO_L_MIN:
            accion = "Abrir electroválvula"
            nuevo_caudal = caudal + 1.5
        elif caudal <= LIMITE_OPTIMO_L_MIN:
            accion = "Mantener zona óptima"
            nuevo_caudal = caudal + 0.1
        else:
            accion = "Cerrar parcialmente compuerta"
            nuevo_caudal = caudal - 2.0
        historial.append((ciclo, caudal, accion))
        caudal = nuevo_caudal
    return historial
