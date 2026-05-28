# FincaData Pro - Actividad 3 resuelta

## Semana 12: artefacto del entorno de programación

Este proyecto automatiza el análisis semanal de producción rural. El sistema lee archivos CSV, valida datos, calcula indicadores, genera reportes, crea respaldos, registra logs y construye un dashboard HTML profesional sin depender de internet.

## Estado de esta entrega

La actividad quedó resuelta y mejorada. Se completaron los documentos del taller, la bitácora técnica, los retos del estudiante y las evidencias de ejecución. También se mejoró la lógica interna del programa y la interfaz del dashboard.

## Comandos principales

```bash
python src/diagnostico_entorno.py
python src/main.py
python src/main.py --data data/produccion_con_errores.csv
python src/main.py --data data/produccion_reto.csv
pytest -q
```

## Qué genera el programa

```text
outputs/reportes/      Reportes TXT y resúmenes JSON
outputs/respaldos/     Copias de seguridad de los CSV usados
outputs/dashboard/     Dashboard HTML autocontenido
outputs/logs/          Registros técnicos de ejecución
```

## Mejoras aplicadas

### Lógica interna

- Alertas por producción baja de leche.
- Alertas por cosecha baja de maíz.
- Alertas por animales observados por debajo del mínimo esperado.
- Alertas por observaciones importantes y lluvia.
- Cálculo de leche promedio por animal.
- Cálculo de días críticos.
- Cálculo de variación semanal entre primer y último registro.
- Recomendación profesional automática.
- Reporte TXT más completo.
- JSON más útil para auditoría o integración.
- Configuración de pruebas corregida con `pyproject.toml` y `tests/conftest.py`.

### Interfaz

- Dashboard visual rediseñado.
- Tarjetas ejecutivas de métricas.
- Barras comparativas de leche y maíz.
- Tabla de registros válidos.
- Alertas y problemas de validación con mejor jerarquía visual.
- Diseño responsive para pantallas pequeñas.
- HTML seguro con escape de textos dinámicos.

## Archivos de respuesta académica

```text
taller/TALLER_PRACTICO_RESUELTO.md
taller/BITACORA_TECNICA_RESUELTA.md
ejercicios_estudiante/RETOS_RESUELTOS.md
CHECKLIST_ENTREGA_RESUELTO.md
entrega_final/Taller_Practico_Resuelto_FincaData.docx
entrega_final/Bitacora_Tecnica_Resuelta_FincaData.docx
entrega_final/Taller_Practico_Resuelto_FincaData.pdf
entrega_final/Bitacora_Tecnica_Resuelta_FincaData.pdf
```

## Resultado de pruebas

Las pruebas automáticas fueron ejecutadas con:

```bash
pytest -q
```

Resultado:

```text
2 passed
```

## Nota para entrega

Los campos de nombre y grupo quedaron en blanco para que el estudiante los complete. Si el docente exige capturas reales, se deben tomar desde el computador del estudiante usando las instrucciones de `evidencias/capturas_pendientes/README.md`.
