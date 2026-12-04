# Auditoría PEP 8 y limitaciones de ingeniería

**Problemas iniciales identificados en documentos:**
- Variables extensas en MAYÚSCULAS y código en una sola línea.
- Búsqueda lineal sobre 30.000 lecturas para cada consulta.
- Diccionario de registros con claves repetidas y tipos incorrectos.
- Indentación inconsistente en el bucle y los condicionales de caudal.
- Comparación inválida de str con float tras usar input().

**Correcciones del prototipo:**
- Cuatro espacios de indentación, snake_case y líneas de 79 caracteres.
- Un diccionario por dirección hexadecimal, con Float32 y umbrales numéricos.
- Índice set construido una vez para reducir las consultas repetidas.
- Alarma por lectura >25 A aunque el valor no figure en el historial.
- Conversión explícita del factor de potencia, con validación.
- Condicional prioritario de parada en caudal >25 L/min.
- Validación de entradas NaN y fuera del rango.

**Limitaciones:** se consume RAM adicional para construir el set.
No se mide aquí la adquisición del sensor, el tráfico Modbus ni una
respuesta en tiempo real. Los límites de los ejercicios no deben
interpretarse como normas del fabricante o protecciones industriales.
