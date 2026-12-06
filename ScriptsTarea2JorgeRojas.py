# Jorge Leonardo Rojas Estrada
# Variables de inicialización
sistema_activo = True
temperatura = 100.0  # Temperatura inicial de prueba (°C)

# Control de ciclos de muestreo para evitar bucles infinitos
muestra = 1
MAX_MUESTRAS = 15

# Bucle principal de control
while sistema_activo and muestra <= MAX_MUESTRAS:
    if temperatura > 130:
        print(f"[Muestra {muestra}] ALERTA CRÍTICA: Parada de emergencia")
        sistema_activo = False
    elif temperatura < 115:
        print(f"[Muestra {muestra}] Estado: Calentando autoclave")
        temperatura += 2
    elif 115 <= temperatura <= 121:
        print(f"[Muestra {muestra}] Estado: Fase estable de esterilización")
        temperatura += 1
    else:
        print(f"[Muestra {muestra}] Estado: Enfriamiento activo")
        temperatura -= 3
        
    muestra += 1

if muestra > MAX_MUESTRAS and sistema_activo:
    print("Finalización controlada: Se alcanzó el límite máximo de muestras.")
