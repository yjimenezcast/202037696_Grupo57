# Artículo de sustentación técnica — Tarea 5 · Grupo 57

## Integración modular de simulaciones de monitoreo industrial en Python mediante GitHub y PEP 8

### Resumen
El proyecto consolida cuatro ejercicios académicos de ingeniería
desarrollados en Python: simulación de control de caudal WIKA,
mapa de registros Eastron SDM630, alertas de sobrecorriente y
validación del factor de potencia. Se emplean módulos independientes
unidos por un menú común; se normaliza el código según PEP 8,
se documentan commits y una Pull Request de integración, y se
ejecutan 18 pruebas automáticas. La búsqueda de un historial de
30.000 lecturas se acelera mediante un conjunto (set), sin condicionar
la alarma a que la lectura esté registrada.

**Palabras clave:** Python; PEP 8; GitHub; ABR; control; eficiencia.

### I. Introducción
En los procesos industriales simulados, la claridad del código y el
tiempo de respuesta influyen en la interpretación de las mediciones.
Los ejercicios muestran cuatro tipos de problemas: búsqueda lineal
innecesaria, un diccionario de registros mal construido, control
condicional con errores de indentación y comparación inválida entre
str y float. La integración conserva cada escenario como un módulo,
sin afirmar que sus sensores formen un único sistema físico.

### II. Metodología
Bajo la metodología Aprendizaje Basado en Retos (ABR), se
identificaron fallas, diseñaron soluciones, normalizaron estilos,
integraron módulos y prepararon pruebas de validación. El mapa
Eastron SDM630 conserva 0x00, 0x06 y 0x46; el control de caudal
se ejecuta por hasta 50 ciclos; la detección de sobrecorriente compara
lecturas contra un umbral de 25 A propio del ejercicio; y el factor de
potencia se convierte explícitamente a float.

Se creó la rama integracion-tarea5 y se fusionó a main mediante la
Pull Request #1. La medición del tiempo de CPU se efectuó localmente
con time.process_time(), 30.000 lecturas y siete series de 400
consultas. El conjunto se construyó previamente; ese costo de
memoria y tiempo inicial no se incluye en la métrica de consulta.
Los resultados deben reproducirse en Google Colab.

### III. Resultados y discusión
Las 18 pruebas automáticas verifican consultas válidas e inválidas,
alarmas correctas para 12,8 A, 30,2 A y 31,0 A, estados de caudal
y conversión numérica. La prueba local de referencia produjo
544,233 microsegundos por consulta lineal frente a 0,304
microsegundos por consulta con el índice precalculado, equivalente
a una reducción aproximada del 99,944 %. Estas cifras no son
mediciones verificadas en Google Colab y varían entre equipos.
El índice reduce las búsquedas promedio de O(n) a O(1), con mayor
uso de memoria. El flujo de control y los umbrales ilustrativos
deben revisarse contra especificaciones reales antes de cualquier
uso físico.

### IV. Conclusiones
La modularidad facilitó conservar los escenarios y validar por
separado sus responsabilidades. El uso de PEP 8 mejoró la
legibilidad; los diccionarios anidados permitieron consultar
registros por dirección y nombre; y el uso de conjuntos disminuyó
el tiempo de búsqueda. El historial verificable de commits y
la Pull Request hacen trazable la integración, pero no sustituyen
las contribuciones reales de los demás estudiantes ni las capturas
del foro UNAD.

### Reflexión DUA
El proyecto utiliza nombres comprensibles, unidades explícitas y
mensajes que no dependen únicamente del color. El menú agrupa
las prácticas y permite ingresar decimales con coma o punto. Las
simulaciones se mantienen separadas para adaptarse a distintos
ritmos de aprendizaje, aunque su accesibilidad debe evaluarse
con usuarios reales.

## Referencias
- Eastron Electronic. (2021). SDM630-Modbus V2 user manual.
- Python Software Foundation. (s. f.). PEP 8: Style guide for Python code.
  https://peps.python.org/pep-0008/
- Python Software Foundation. (s. f.). time: Time access and conversions.
  https://docs.python.org/3/library/time.html
- Universidad Nacional Abierta y a Distancia. (2026).
  Guía de aprendizaje Tarea 5. Lenguajes Interpretados, 202037696.
- Documentos de trabajo compartidos: INFORME 2, Tarea3_Escenario4,
  ejercicio de python y componente práctico Fase 4.

**Nota:** texto técnico redactado con base en los archivos aportados.
La coevaluación, las capturas de Contributors, el nombre del tutor no han sido aportados ni comprobados.

**Nota de nueva cuenta:** se migraron los archivos a
`yjimenezcast/202037696_Grupo57`. Los benchmarks registrados proceden
de un entorno local anterior y requieren repetición en Google Colab.
