# Taller práctico resuelto - FincaData Pro

## Parte 1: exploración del proyecto

### 1. ¿Qué carpetas principales tiene el proyecto?
El proyecto tiene estas carpetas principales:

- `data/`: contiene los archivos CSV usados como entrada del sistema.
- `src/`: contiene el código fuente principal del programa.
- `src/fincadata/`: contiene los módulos internos del sistema: análisis, validación, reportes, respaldos, dashboard, modelos y utilidades.
- `outputs/`: guarda los resultados generados por la ejecución.
- `outputs/reportes/`: guarda los reportes TXT y los resúmenes JSON.
- `outputs/respaldos/`: guarda copias de seguridad de los archivos CSV usados.
- `outputs/dashboard/`: guarda el tablero visual en HTML.
- `outputs/logs/`: guarda los registros técnicos de ejecución.
- `docs/`: contiene documentación de apoyo y guías de aprendizaje.
- `taller/`: contiene la plantilla del taller, bitácora, rúbrica y checklist.
- `ejercicios_estudiante/`: contiene los retos de práctica.
- `tests/`: contiene pruebas automáticas del proyecto.
- `scripts/`: contiene utilidades auxiliares, como limpieza de salidas.

### 2. ¿Cuál archivo se ejecuta para iniciar el programa?
El archivo que inicia el programa es `src/main.py`. Se ejecuta desde la terminal con el comando:

```bash
python src/main.py
```

### 3. ¿Dónde están los datos de entrada?
Los datos de entrada están en la carpeta `data/`. Los archivos principales son:

- `data/produccion_semana.csv`
- `data/produccion_con_errores.csv`
- `data/produccion_reto.csv`

### 4. ¿Dónde se guardan los reportes?
Los reportes se guardan en `outputs/reportes/`. El sistema genera reportes en formato `.txt` y resúmenes estructurados en formato `.json`.

### 5. ¿Dónde se guardan los respaldos?
Los respaldos se guardan en `outputs/respaldos/`. Cada respaldo conserva una copia del CSV utilizado y agrega fecha y hora al nombre del archivo.

---

## Parte 2: ejecución

### Comando ejecutado

```bash
python src/main.py
```

### 1. ¿Qué mensaje apareció en la terminal?
Apareció el mensaje `Proceso finalizado`, seguido por un resumen con totales, promedios, alertas, problemas de validación, recomendación y rutas de los archivos generados.

Resumen obtenido con el archivo principal:

- Total leche: `162.60` litros.
- Promedio leche: `23.23` litros.
- Total maíz: `277.00` kilos.
- Promedio maíz: `39.57` kilos.
- Leche por animal: `1.26` litros/animal.
- Días críticos: `1`.
- Alertas generadas: `4`.
- Problemas de validación: `0`.

### 2. ¿Cuántas alertas se generaron?
Se generaron `4` alertas. Estas alertas permiten identificar eventos que requieren revisión, como baja producción, observaciones importantes o posible impacto de lluvia.

### 3. ¿Qué archivos nuevos aparecieron en `outputs/`?
Aparecieron archivos en las siguientes carpetas:

- `outputs/reportes/`: reporte TXT y resumen JSON.
- `outputs/respaldos/`: copia de seguridad del CSV ejecutado.
- `outputs/dashboard/`: archivo `index.html` con el tablero visual.
- `outputs/logs/`: archivo `.log` con el registro técnico de ejecución.

Ejemplos generados durante la ejecución:

- `reporte_produccion_2026-05-28_19-25-21.txt`
- `resumen_produccion_2026-05-28_19-25-21.json`
- `respaldo_produccion_semana_2026-05-28_19-25-21.csv`
- `outputs/dashboard/index.html`
- `ejecucion_2026-05-28_19-25-21.log`

### 4. ¿Qué información muestra el reporte TXT?
El reporte TXT muestra:

- Resumen ejecutivo de los registros válidos.
- Total y promedio de leche.
- Total y promedio de maíz.
- Promedio de animales observados.
- Promedio de leche por animal.
- Días críticos detectados.
- Días con mayor y menor producción.
- Tendencias de leche y maíz.
- Variación entre el primer y el último registro.
- Alertas operativas.
- Problemas de validación, si existen.
- Recomendación profesional.
- Lectura técnica sobre la utilidad del análisis.

### 5. ¿Qué utilidad tiene el dashboard?
El dashboard permite consultar la información de forma visual y rápida. Presenta métricas principales, barras por día, alertas, problemas de validación y una tabla con los registros válidos. Su utilidad principal es facilitar la interpretación de los datos sin revisar manualmente el CSV ni el reporte completo.

---

## Parte 3: validación de errores

### Comando ejecutado

```bash
python src/main.py --data data/produccion_con_errores.csv
```

### 1. ¿Qué errores o advertencias aparecieron?
Aparecieron las siguientes advertencias:

- Fila 3: tipo de dato inválido en leche, porque aparece `no_disponible` en vez de un número.
- Fila 4: el maíz tiene un valor negativo, lo cual no es válido.
- Fila 5: la fecha tiene un formato incorrecto.
- Fila 6: la leche supera un rango razonable para la práctica.
- Fila 7: los animales observados tienen texto en vez de un número.

### 2. ¿Por qué esos datos no son confiables?
No son confiables porque contienen errores de tipo, valores negativos, fechas inválidas y cantidades fuera de rango. Si se aceptaran sin validación, podrían alterar los promedios, totales, alertas y conclusiones del sistema.

### 3. ¿Qué pasaría si generamos decisiones con datos incorrectos?
Si se toman decisiones con datos incorrectos, la finca podría interpretar mal su situación productiva. Por ejemplo, podría creer que hubo una caída o aumento falso, invertir recursos en un problema inexistente, ignorar una alerta real o generar reportes sin respaldo técnico.

### 4. ¿Qué hace el programa con las filas válidas?
El programa separa las filas válidas de las inválidas. Las filas con problemas se reportan como advertencias, pero las filas correctas sí se analizan. Con el archivo de errores, el sistema analizó `2` registros válidos, generó reporte, resumen JSON, respaldo, dashboard y log.

---

## Parte 4: creación propia

### Mejora realizada
Realicé una mejora funcional y visual del proyecto. La mejora consistió en:

- Agregar una alerta cuando los animales observados son menores a `17`.
- Agregar una alerta cuando la observación menciona lluvia.
- Calcular leche promedio por animal.
- Calcular días críticos.
- Calcular variación de leche y maíz entre el primer y último registro.
- Agregar una recomendación profesional automática.
- Rediseñar el dashboard con una interfaz más moderna, clara, responsive y ejecutiva.
- Mejorar el reporte TXT con lectura técnica y recomendación.
- Corregir la configuración de pruebas para que `pytest` funcione correctamente.

### ¿Por qué hice esa mejora?
Hice esta mejora porque el proyecto no solo debe mostrar números, sino también ayudar a interpretar la información. Las alertas nuevas permiten detectar situaciones reales de una finca, como bajo conteo de animales o posible impacto climático por lluvia. El dashboard mejorado facilita revisar los datos de manera visual y profesional.

---

## Parte 5: reflexión

### 1. ¿Qué tarea repetitiva automatiza este proyecto?
Automatiza la lectura de datos de producción, la validación de registros, el cálculo de indicadores, la generación de reportes, la creación de respaldos, la construcción de un dashboard y el registro técnico de cada ejecución.

### 2. ¿Qué diferencia hay entre reporte y respaldo?
El reporte resume y analiza los datos para tomar decisiones. El respaldo conserva una copia del archivo original usado en la ejecución. El reporte sirve para interpretar; el respaldo sirve para proteger la información y mantener trazabilidad.

### 3. ¿Por qué es importante validar datos?
Validar datos es importante porque evita que errores como números negativos, fechas inválidas o textos en campos numéricos afecten los resultados. La validación mejora la confiabilidad del sistema y permite tomar decisiones con información más segura.

### 4. ¿Cómo podrías usar un proyecto similar en tu comunidad?
Se podría usar para llevar control de producción agrícola, ventas de pequeños negocios, asistencia comunitaria, inventarios, gastos familiares o registros de actividades. La misma lógica sirve para convertir datos repetitivos en reportes claros y útiles.

### 5. ¿Qué aprendiste sobre el uso profesional del entorno de programación?
Aprendí que programar profesionalmente no consiste solo en escribir código. También implica ordenar carpetas, validar datos, generar salidas claras, documentar el proceso, crear respaldos, revisar errores, usar pruebas automáticas y entregar evidencia técnica organizada.
