from __future__ import annotations

import json
from dataclasses import asdict
from datetime import datetime
from pathlib import Path

from fincadata.config import TIMESTAMP_FORMAT
from fincadata.models import AnalisisProduccion, ProblemaValidacion, RegistroProduccion


def generar_reporte_txt(
    analisis: AnalisisProduccion,
    registros: list[RegistroProduccion],
    problemas: list[ProblemaValidacion],
    carpeta_reportes: Path,
) -> Path:
    """Genera un reporte ejecutivo en texto plano con indicadores, alertas y acciones."""
    timestamp = datetime.now().strftime(TIMESTAMP_FORMAT)
    ruta = carpeta_reportes / f"reporte_produccion_{timestamp}.txt"

    lineas = [
        "REPORTE SEMANAL - FINCADATA PRO",
        "=" * 52,
        f"Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "1. Resumen ejecutivo",
        f"- Registros válidos analizados: {len(registros)}",
        f"- Total de leche: {analisis.total_leche:.2f} litros",
        f"- Promedio diario de leche: {analisis.promedio_leche:.2f} litros",
        f"- Total de maíz: {analisis.total_maiz:.2f} kilos",
        f"- Promedio diario de maíz: {analisis.promedio_maiz:.2f} kilos",
        f"- Promedio de animales observados: {analisis.promedio_animales:.1f}",
        f"- Promedio de leche por animal: {analisis.promedio_leche_por_animal:.2f} litros/animal",
        f"- Días críticos detectados: {analisis.dias_criticos}",
        "",
        "2. Días destacados",
        f"- Mayor producción de leche: {analisis.max_leche_dia} ({analisis.max_leche_valor:.2f} L)",
        f"- Menor producción de leche: {analisis.min_leche_dia} ({analisis.min_leche_valor:.2f} L)",
        f"- Mayor cosecha de maíz: {analisis.max_maiz_dia} ({analisis.max_maiz_valor:.2f} kg)",
        f"- Menor cosecha de maíz: {analisis.min_maiz_dia} ({analisis.min_maiz_valor:.2f} kg)",
        "",
        "3. Tendencias y variación semanal",
        f"- Leche: {analisis.tendencia_leche}",
        f"- Maíz: {analisis.tendencia_maiz}",
        f"- Diferencia de leche entre primer y último registro: {analisis.diferencia_leche_semana:+.2f} L",
        f"- Diferencia de maíz entre primer y último registro: {analisis.diferencia_maiz_semana:+.2f} kg",
        "",
        "4. Alertas operativas",
    ]

    if analisis.alertas:
        lineas.extend(f"- {alerta}" for alerta in analisis.alertas)
    else:
        lineas.append("- No se encontraron alertas relevantes.")

    lineas.extend(["", "5. Problemas de validación"])
    if problemas:
        lineas.extend(f"- Fila {p.fila}: {p.mensaje}" for p in problemas)
    else:
        lineas.append("- No se detectaron problemas en el archivo de entrada.")

    lineas.extend(
        [
            "",
            "6. Recomendación profesional",
            f"- {analisis.recomendacion_general}",
            "",
            "7. Lectura técnica",
            "- Este reporte convierte datos sueltos en información útil para seguimiento, trazabilidad y toma de decisiones.",
            "- El respaldo conserva una copia del archivo usado, mientras el reporte resume resultados y hallazgos.",
            "- La validación evita que datos negativos, fechas inválidas o tipos incorrectos afecten el análisis.",
        ]
    )

    ruta.write_text("\n".join(lineas), encoding="utf-8")
    return ruta


def generar_reporte_json(
    analisis: AnalisisProduccion,
    registros: list[RegistroProduccion],
    problemas: list[ProblemaValidacion],
    carpeta_reportes: Path,
) -> Path:
    """Genera un resumen JSON útil para integraciones, auditoría o dashboards."""
    timestamp = datetime.now().strftime(TIMESTAMP_FORMAT)
    ruta = carpeta_reportes / f"resumen_produccion_{timestamp}.json"

    contenido = {
        "generado_en": datetime.now().isoformat(timespec="seconds"),
        "registros_validos": len(registros),
        "total_alertas": len(analisis.alertas),
        "analisis": asdict(analisis),
        "problemas_validacion": [asdict(p) for p in problemas],
        "registros": [
            {
                "fila": r.fila,
                "fecha": r.fecha.isoformat(),
                "dia": r.dia,
                "leche_litros": r.leche_litros,
                "maiz_kilos": r.maiz_kilos,
                "animales_observados": r.animales_observados,
                "observacion": r.observacion,
            }
            for r in registros
        ],
    }

    ruta.write_text(json.dumps(contenido, ensure_ascii=False, indent=2), encoding="utf-8")
    return ruta
