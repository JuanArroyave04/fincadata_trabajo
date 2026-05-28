from __future__ import annotations

from statistics import mean

from fincadata.models import AnalisisProduccion, RegistroProduccion


PALABRAS_OBSERVACION_IMPORTANTE = ("baja", "revisar", "riesgo", "alerta", "enfermedad")


def analizar_produccion(
    registros: list[RegistroProduccion],
    umbral_leche: float,
    umbral_maiz: float,
    umbral_animales: int = 17,
) -> AnalisisProduccion:
    """Calcula indicadores productivos, alertas y una recomendación ejecutiva.

    La función recibe únicamente registros ya validados. Si la lista llega vacía,
    se detiene con un error explícito para evitar divisiones por cero y reportes
    técnicamente incorrectos.
    """
    if not registros:
        raise ValueError("se requiere al menos un registro válido para analizar")

    total_leche = sum(r.leche_litros for r in registros)
    total_maiz = sum(r.maiz_kilos for r in registros)
    promedio_leche = total_leche / len(registros)
    promedio_maiz = total_maiz / len(registros)
    promedio_animales = mean(r.animales_observados for r in registros)
    promedio_leche_por_animal = promedio_leche / promedio_animales if promedio_animales else 0.0

    max_leche = max(registros, key=lambda r: r.leche_litros)
    min_leche = min(registros, key=lambda r: r.leche_litros)
    max_maiz = max(registros, key=lambda r: r.maiz_kilos)
    min_maiz = min(registros, key=lambda r: r.maiz_kilos)

    diferencia_leche_semana = registros[-1].leche_litros - registros[0].leche_litros
    diferencia_maiz_semana = registros[-1].maiz_kilos - registros[0].maiz_kilos
    alertas = construir_alertas(registros, umbral_leche, umbral_maiz, umbral_animales)
    dias_criticos = contar_dias_criticos(registros, umbral_leche, umbral_maiz, umbral_animales)
    tendencia_leche = calcular_tendencia([r.leche_litros for r in registros])
    tendencia_maiz = calcular_tendencia([r.maiz_kilos for r in registros])

    return AnalisisProduccion(
        total_leche=total_leche,
        total_maiz=total_maiz,
        promedio_leche=promedio_leche,
        promedio_maiz=promedio_maiz,
        max_leche_dia=max_leche.dia,
        max_leche_valor=max_leche.leche_litros,
        min_leche_dia=min_leche.dia,
        min_leche_valor=min_leche.leche_litros,
        max_maiz_dia=max_maiz.dia,
        max_maiz_valor=max_maiz.maiz_kilos,
        min_maiz_dia=min_maiz.dia,
        min_maiz_valor=min_maiz.maiz_kilos,
        promedio_animales=promedio_animales,
        promedio_leche_por_animal=promedio_leche_por_animal,
        diferencia_leche_semana=diferencia_leche_semana,
        diferencia_maiz_semana=diferencia_maiz_semana,
        dias_criticos=dias_criticos,
        alertas=alertas,
        tendencia_leche=tendencia_leche,
        tendencia_maiz=tendencia_maiz,
        recomendacion_general=construir_recomendacion(tendencia_leche, tendencia_maiz, dias_criticos, len(alertas)),
    )


def construir_alertas(
    registros: list[RegistroProduccion],
    umbral_leche: float,
    umbral_maiz: float,
    umbral_animales: int = 17,
) -> list[str]:
    """Genera alertas operativas cuando un valor cae por debajo del umbral esperado."""
    alertas: list[str] = []

    for registro in registros:
        observacion = registro.observacion.lower()
        if registro.leche_litros < umbral_leche:
            alertas.append(
                f"{registro.dia}: leche baja ({registro.leche_litros:.1f} L). Revisar alimentación, hidratación y salud del hato."
            )
        if registro.maiz_kilos < umbral_maiz:
            alertas.append(
                f"{registro.dia}: cosecha de maíz baja ({registro.maiz_kilos:.1f} kg). Revisar clima, registro y manejo del cultivo."
            )
        if registro.animales_observados < umbral_animales:
            alertas.append(
                f"{registro.dia}: animales observados por debajo del mínimo ({registro.animales_observados}). Verificar conteo y novedades del lote."
            )
        if any(palabra in observacion for palabra in PALABRAS_OBSERVACION_IMPORTANTE):
            alertas.append(f"{registro.dia}: observación importante registrada: {registro.observacion}.")
        if "lluvia" in observacion:
            alertas.append(f"{registro.dia}: posible impacto climático por lluvia. Comparar con la producción de los días siguientes.")

    return alertas


def contar_dias_criticos(
    registros: list[RegistroProduccion],
    umbral_leche: float,
    umbral_maiz: float,
    umbral_animales: int,
) -> int:
    """Cuenta días que incumplen al menos un umbral productivo."""
    return sum(
        1
        for registro in registros
        if registro.leche_litros < umbral_leche
        or registro.maiz_kilos < umbral_maiz
        or registro.animales_observados < umbral_animales
    )


def calcular_tendencia(valores: list[float]) -> str:
    """Compara la primera mitad de la semana con la segunda mitad."""
    if len(valores) < 2:
        return "sin datos suficientes"

    mitad = len(valores) // 2
    promedio_inicial = sum(valores[:mitad]) / len(valores[:mitad])
    promedio_final = sum(valores[mitad:]) / len(valores[mitad:])
    diferencia = promedio_final - promedio_inicial

    if diferencia > 1:
        return "tendencia al aumento"
    if diferencia < -1:
        return "tendencia a la disminución"
    return "tendencia estable"


def construir_recomendacion(
    tendencia_leche: str,
    tendencia_maiz: str,
    dias_criticos: int,
    total_alertas: int,
) -> str:
    """Produce una lectura ejecutiva breve para el reporte y el dashboard."""
    if dias_criticos == 0 and total_alertas == 0:
        return "La semana muestra estabilidad operativa. Se recomienda mantener el seguimiento diario y conservar respaldos."
    if "disminución" in tendencia_leche or "disminución" in tendencia_maiz or dias_criticos >= 3:
        return "La semana requiere seguimiento prioritario. Conviene revisar causas climáticas, alimentación, registros y manejo del cultivo."
    return "La operación es funcional, pero existen alertas puntuales que deben revisarse antes de tomar decisiones productivas."
