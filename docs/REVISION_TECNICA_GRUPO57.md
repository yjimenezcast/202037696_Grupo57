# Revisión técnica — Grupo 57

## Alcance
Revisión de la integración de los ejercicios de Lenguajes Interpretados:
control de caudal, registros SDM630, alertas por sobrecorriente y
conversión numérica para factor de potencia. Se revisan como
**simulaciones independientes** desde un menú común.

## Criterios PEP 8 y seguridad funcional
| Criterio | Comprobación |
|---|---|
| Indentación | Bloques con cuatro espacios |
| Identificadores | Variables y funciones en `snake_case` |
| Constantes | Nombres en mayúsculas |
| Legibilidad | Funciones con docstrings y separación modular |
| Robustez | Validación de entradas y de valores no finitos |
| Sobrecorriente | La alarma no depende de pertenecer al historial |
| Caudal | Detención prioritaria cuando supera 25 L/min |
| Tipo numérico | `float()` antes de comparar con 0,85 |

## Pruebas
El archivo `pruebas.py` incorpora 18 casos de prueba de Python
`unittest`. Se ejecuta con:

```bash
python pruebas.py
```

El archivo `rendimiento.py` mide tiempo local de CPU con
`time.process_time`, siete series de 400 ejecuciones y 30.000 lecturas.
Su resultado es específico del equipo y **no sustituye mediciones en
Google Colab**. El conjunto `set` consume memoria adicional y se
construye antes de la comparación.

## Trazabilidad de esta revisión
Esta revisión se presenta desde una rama independiente y se propone
mediante Pull Request para documentar la fusión a `main`. Todos los
cambios registrados mediante la cuenta conectada son del responsable
de la integración; no se atribuyen aportes a otros integrantes.

## Evidencias externas por aportar
- Captura del foro UNAD con roles, número de grupo y enlace.
- Historial de commits y vista Contributors.
- Capturas de Google Colab con tiempos reproducidos.
- Comentario auténtico de coevaluación de otro grupo.
- Nombre del tutor y participantes confirmados.
