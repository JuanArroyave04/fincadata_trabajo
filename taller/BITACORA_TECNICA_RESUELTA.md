# Bitácora técnica resuelta - Actividad 3

## 1. Datos generales

- Nombre: ______________________________
- Grupo: _______________________________
- Fecha: 28 de mayo de 2026
- Actividad: Actividad 3 - Artefacto del entorno de programación
- Integrantes, si aplica: Trabajo individual

## 2. Objetivo de la práctica

El objetivo de la práctica fue ejecutar, analizar y mejorar un artefacto de programación desarrollado en Python. El proyecto automatiza una tarea repetitiva relacionada con la producción rural: leer datos desde archivos CSV, validar registros, calcular indicadores, generar reportes, crear respaldos automáticos y producir un dashboard HTML para revisar los resultados de manera visual.

## 3. Comandos ejecutados

```bash
python src/diagnostico_entorno.py
python src/main.py
python src/main.py --data data/produccion_con_errores.csv
python src/main.py --data data/produccion_reto.csv
pytest -q
```

## 4. Descripción del proceso

Primero abrí el proyecto y revisé su estructura para identificar las carpetas principales, los archivos de entrada, el código fuente, las salidas generadas y los documentos del taller. Después ejecuté el diagnóstico del entorno para confirmar que las carpetas y archivos principales existieran correctamente.

Luego ejecuté el programa principal con el archivo `data/produccion_semana.csv`. El sistema leyó los datos, validó los registros, calculó indicadores de producción de leche y maíz, generó alertas, creó reportes, realizó respaldo del CSV y construyó el dashboard visual.

Después ejecuté el programa con `data/produccion_con_errores.csv` para comprobar la validación. El sistema detectó errores de tipo, valores negativos, fecha inválida, valores fuera de rango y datos no numéricos. Aun así, separó las filas correctas y continuó el análisis con los registros válidos.

También ejecuté el archivo `data/produccion_reto.csv` para comparar resultados con otro conjunto de datos. Finalmente, ejecuté las pruebas automáticas con `pytest -q` para verificar que la lógica principal del análisis funcionara correctamente.

## 5. Evidencias

Las evidencias de ejecución quedaron organizadas dentro de la carpeta `evidencias/texto/`:

1. `01_diagnostico_entorno.txt`: salida del diagnóstico del entorno.
2. `02_ejecucion_principal.txt`: salida de la ejecución principal.
3. `03_validacion_errores.txt`: salida de la ejecución con datos incorrectos.
4. `04_ejecucion_reto.txt`: salida de la ejecución con el dataset reto.
5. `05_pruebas_pytest.txt`: resultado de las pruebas automáticas.

Además, el programa generó evidencias funcionales en:

- `outputs/reportes/`: reportes TXT y resúmenes JSON.
- `outputs/respaldos/`: copias de seguridad de los CSV usados.
- `outputs/dashboard/index.html`: dashboard visual generado.
- `outputs/logs/`: registros técnicos de ejecución.

## 6. Errores o advertencias encontradas

Al ejecutar el archivo `data/produccion_con_errores.csv`, el sistema detectó estas advertencias:

- Una fila tenía texto donde debía haber un número de litros de leche.
- Una fila tenía maíz negativo.
- Una fila tenía fecha con formato incorrecto.
- Una fila tenía una cantidad de leche fuera de un rango razonable.
- Una fila tenía texto donde debía haber un número de animales observados.

Estas advertencias muestran la importancia de validar datos antes de calcular resultados. Sin validación, el sistema podría generar promedios, totales y decisiones incorrectas.

También se corrigió un problema técnico de pruebas: `pytest` no encontraba el paquete `fincadata` si se ejecutaba directamente desde la raíz del proyecto. Se solucionó agregando configuración de rutas para pruebas.

## 7. Mejora realizada

Realicé una mejora completa del artefacto en dos niveles: lógica interna y presentación visual.

### Mejoras de lógica interna

- Se agregó alerta por bajo número de animales observados.
- Se agregó alerta por observaciones que mencionen lluvia.
- Se calculó la leche promedio por animal.
- Se calcularon los días críticos.
- Se calculó la variación de leche y maíz entre el primer y último registro.
- Se agregó una recomendación profesional automática.
- Se mejoró el reporte TXT con lectura técnica, alertas y recomendaciones.
- Se mejoró el JSON para incluir información más completa.
- Se corrigió la configuración de pruebas automáticas.

### Mejoras de interfaz

- Se rediseñó el dashboard HTML.
- Se agregaron tarjetas de métricas más claras.
- Se agregaron barras visuales de leche y maíz.
- Se agregó una tabla con registros válidos.
- Se mejoró la sección de alertas y problemas de validación.
- Se mejoró la adaptación a pantallas pequeñas.
- Se dejó un estilo visual más profesional y moderno.

## 8. Conclusión

Aprendí que un script permite automatizar tareas repetitivas y convertir datos manuales en información útil. También comprendí que los respaldos son importantes porque protegen los datos originales usados en cada ejecución, mientras que los reportes sirven para interpretar resultados.

La actividad se relaciona con problemas reales porque muchas fincas, negocios o comunidades necesitan registrar información, analizarla y conservar evidencias. Un artefacto como este ayuda a reducir errores, ahorrar tiempo y tomar decisiones con mayor claridad.
