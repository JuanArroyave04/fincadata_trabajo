# Retos resueltos - FincaData Pro

## Reto 1: cambiar datos

Se ejecutó el archivo `data/produccion_reto.csv` con el comando:

```bash
python src/main.py --data data/produccion_reto.csv
```

Resultados principales:

- Total leche: `159.50` litros.
- Promedio leche: `22.79` litros.
- Total maíz: `242.00` kilos.
- Promedio maíz: `34.57` kilos.
- Leche por animal: `1.34` litros/animal.
- Días críticos: `3`.
- Alertas generadas: `8`.
- Problemas de validación: `0`.

Comparación con el archivo principal:

- El archivo principal generó `162.60` litros de leche; el reto generó `159.50` litros.
- El archivo principal generó `277.00` kilos de maíz; el reto generó `242.00` kilos.
- El reto generó más alertas porque tiene menor producción inicial, menos animales observados y observación de lluvia.

## Reto 2: proponer una nueva alerta

Se propuso e implementó una alerta adicional: si los animales observados son menores a `17`, el sistema genera una advertencia. También se agregó una alerta cuando la observación menciona lluvia.

Estas alertas son útiles porque una finca no solo debe revisar leche y maíz. También debe revisar condiciones del lote, conteo de animales y posibles efectos climáticos.

## Reto 3: personalizar el dashboard

Se personalizó el dashboard generado en `outputs/dashboard/index.html`. La mejora incluyó:

- Diseño visual más moderno.
- Tarjetas ejecutivas de métricas.
- Barras comparativas para leche y maíz.
- Sección de alertas más legible.
- Tabla de registros válidos.
- Recomendación profesional visible.
- Mejor adaptación a pantallas pequeñas.

El resultado es una interfaz más clara, profesional y útil para entregar como evidencia de la actividad.
