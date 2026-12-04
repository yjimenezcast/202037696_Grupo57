"""Medición reproducible de tiempo de CPU en una máquina local."""

from statistics import median
from time import process_time

from alertas import MonitorCorriente, buscar_lineal

HISTORIAL = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000
SERIES = 7
REPETICIONES = 400
LECTURA_PRUEBA = 12.8


def medir_cpu(funcion):
    """Calcula mediana de microsegundos por consulta (7 series)."""
    series = []
    for _ in range(SERIES):
        inicio = process_time()
        for _ in range(REPETICIONES):
            funcion()
        series.append(
            (process_time() - inicio) * 1_000_000 / REPETICIONES
        )
    return median(series)


def main():
    """Compara lectura lineal y consulta de conjunto precalculado."""
    monitor = MonitorCorriente(HISTORIAL)
    original = medir_cpu(
        lambda: buscar_lineal(HISTORIAL, LECTURA_PRUEBA)
    )
    optimizado = medir_cpu(lambda: monitor.evaluar(LECTURA_PRUEBA))
    reduccion = (1 - optimizado / original) * 100
    print(f"N = {len(HISTORIAL)} lecturas")
    print(f"Original: {original:.3f} µs/consulta (CPU local)")
    print(f"Optimizado: {optimizado:.3f} µs/consulta (CPU local)")
    print(f"Reducción local de tiempo: {reduccion:.3f} %")
    print("Excluye construcción del set; no es prueba en Colab.")


if __name__ == "__main__":
    main()
