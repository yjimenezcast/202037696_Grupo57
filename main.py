"""Menú unificado de las simulaciones educativas de Lenguajes Interpretados."""

from alertas import MonitorCorriente
from caudal import simular_caudal
from eficiencia import evaluar_factor_potencia
from registros import consultar_registro

HISTORIAL_DEMO = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000


def _leer_decimal(mensaje):
    return float(input(mensaje).strip().replace(",", "."))


def main():
    """Permite ejecutar de manera independiente los cuatro ejercicios."""
    monitor = MonitorCorriente(HISTORIAL_DEMO)
    menu = (
        "\n1. Consultar mapa Eastron SDM630\n"
        "2. Probar alerta de sobrecorriente\n"
        "3. Simular control de caudal\n"
        "4. Evaluar factor de potencia\n"
        "0. Salir\n"
    )
    print("PROYECTO ACADÉMICO - NO CONTROLAR EQUIPOS REALES")
    while True:
        opcion = input(menu + "Seleccione: ").strip()
        if opcion == "0":
            print("Programa finalizado.")
            break
        try:
            if opcion == "1":
                direccion, datos = consultar_registro(
                    input("Dirección o nombre: ")
                )
                print(direccion, datos or "Registro no encontrado")
            elif opcion == "2":
                print(monitor.evaluar(_leer_decimal("Corriente (A): ")))
            elif opcion == "3":
                for ciclo, valor, accion in simular_caudal(
                    _leer_decimal("Caudal inicial (L/min): ")
                ):
                    print(ciclo, f"{valor:.2f} L/min", accion)
            elif opcion == "4":
                print(evaluar_factor_potencia(
                    input("Factor de potencia: ")
                ))
            else:
                print("Opción no reconocida.")
        except ValueError as error:
            print(f"Dato inválido: {error}")


if __name__ == "__main__":
    main()
