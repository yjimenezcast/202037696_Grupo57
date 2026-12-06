# Jorge Leonardo Rojas Estrada
# CURSO: Lenguajes Interpretados
# GRUPO: 202037696_57
# ESCENARIO 3: Script de Consulta Segura
# Dispositivo: Medidor de Flujo Ultrasónico TUF-2000M
# Diccionario limpio y corregido
modbus_tuf = {
    "0x01": {
        "nombre registro": "caudal instantaneo",
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },
    "0x03": {
        "nombre registro": "velocidad de fluido",
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },
    "0x09": {
        "nombre registro": "totalizador positivo",
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}

def consultar_registros_seguros():
    print("SISTEMA DE CONSULTA MODBUS - TUF-2000M")
    print("Registros disponibles en memoria: 0x01, 0x03, 0x09")
    print("Escriba 'salir' para terminar el programa.\n")
    
    # Control numérico de iteraciones para evitar desbordamientos / bucles infinitos
    intentos_maximos = 5
    contador_intentos = 0
    
    while contador_intentos < intentos_maximos:
        contador_intentos += 1
        print(f"Intento {contador_intentos} de {intentos_maximos}")
        
        # Solicitar entrada al usuario de forma limpia
        entrada_usuario = input("Ingrese la dirección hexadecimal del registro (ej. 0x01): ").strip()
        
        # Condición de salida del ciclo
        if entrada_usuario.lower() == 'salir':
            print("Cerrando el sistema de consulta segura. ¡Hasta luego!")
            break
            
        # Validación de longitud básica para seguridad de memoria en entrada
        if len(entrada_usuario) > 5:
            print("[ADVERTENCIA] La entrada excede los caracteres permitidos. Intente de nuevo.\n")
            continue
            
        # Consulta dinámica utilizando el método seguro .get()
        resultado = modbus_tuf.get(entrada_usuario)
        
        if resultado:
            print(f"\n[ÉXITO] Especificaciones técnicas para el registro {entrada_usuario}:")
            # Iterar sobre las sub-claves ordenadas del diccionario interno
            for clave_tecnica, valor in resultado.items():
                print(f"  - {clave_tecnica}: {valor}")
            print("-" * 45 + "\n")
        else:
            print(f"\n[AVISO] La dirección '{entrada_usuario}' no se encuentra registrada.\n")
            
    else:
        # Se ejecuta si se alcanza el límite del ciclo por seguridad
        print("\n[ALERTA DE SEGURIDAD] Se ha alcanzado el número máximo de consultas permitidas en esta sesión")

# Ejecución de la función principal
if __name__ == "__main__":
    consultar_registros_seguros()
