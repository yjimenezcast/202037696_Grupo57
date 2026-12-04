# Resultados y metodología del Grupo 57

Se integraron:
1. `caudal.py`: control de caudal simulado (50 ciclos).
2. `registros.py`: registros 0x00, 0x06 y 0x46 del Eastron SDM630.
3. `alertas.py`: historial de 30.000 lecturas y alerta independiente.
4. `eficiencia.py`: conversión explícita de datos numéricos.
5. `main.py`: menú; `pruebas.py`: 18 casos con unittest.

Las pruebas locales se han ejecutado correctamente en Python. La versión
anterior del ejercicio registró una búsqueda lineal de 544,233 µs por
consulta y una consulta con set de 0,304 µs por consulta, una reducción
aproximada del 99,944 %. **Estas cifras son resultados de referencia de
un entorno local anterior; no son mediciones realizadas en Colab ni
una validación de hardware industrial.** Las mediciones excluyen el costo
de construir el set y cambian según el equipo.

### Procedimiento reproducible
```bash
python pruebas.py
python rendimiento.py
```
Para cumplir con la guía, reproducirlo en Google Colab, registrar
tiempos con los mismos parámetros y adjuntar capturas auténticas.

### Seguridad y alcance
Los umbrales 25 A y 12–25 L/min se basan en los ejercicios académicos.
No corresponden a límites operacionales certificados del fabricante.
No controlar una planta física con estas simulaciones.
