from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class RegistroProduccion:
    """Representa una fila válida del archivo CSV de producción rural."""

    fila: int
    fecha: date
    dia: str
    leche_litros: float
    maiz_kilos: float
    animales_observados: int
    observacion: str


@dataclass(frozen=True)
class ProblemaValidacion:
    """Describe un error encontrado en una fila del CSV."""

    fila: int
    mensaje: str


@dataclass(frozen=True)
class AnalisisProduccion:
    """Agrupa indicadores, alertas y recomendaciones generadas por el análisis."""

    total_leche: float
    total_maiz: float
    promedio_leche: float
    promedio_maiz: float
    max_leche_dia: str
    max_leche_valor: float
    min_leche_dia: str
    min_leche_valor: float
    max_maiz_dia: str
    max_maiz_valor: float
    min_maiz_dia: str
    min_maiz_valor: float
    promedio_animales: float
    promedio_leche_por_animal: float
    diferencia_leche_semana: float
    diferencia_maiz_semana: float
    dias_criticos: int
    alertas: list[str]
    tendencia_leche: str
    tendencia_maiz: str
    recomendacion_general: str


@dataclass(frozen=True)
class RutasSalida:
    """Carpetas de salida del proyecto."""

    base: Path
    reportes: Path
    respaldos: Path
    dashboard: Path
    logs: Path
