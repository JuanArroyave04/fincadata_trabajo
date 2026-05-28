from datetime import date

import pytest

from fincadata.analytics import analizar_produccion, calcular_tendencia
from fincadata.models import RegistroProduccion


def test_analizar_produccion_calcula_totales_y_alertas():
    registros = [
        RegistroProduccion(2, date(2026, 1, 1), "lunes", 10, 20, 5, "ok"),
        RegistroProduccion(3, date(2026, 1, 2), "martes", 20, 30, 18, "lluvia leve"),
    ]

    resultado = analizar_produccion(registros, umbral_leche=15, umbral_maiz=25, umbral_animales=17)

    assert resultado.total_leche == 30
    assert resultado.promedio_leche == 15
    assert resultado.total_maiz == 50
    assert resultado.promedio_maiz == 25
    assert resultado.dias_criticos == 1
    assert resultado.promedio_leche_por_animal == pytest.approx(1.3043, rel=1e-3)
    assert len(resultado.alertas) == 4


def test_calcular_tendencia_detecta_aumento_y_disminucion():
    assert calcular_tendencia([10, 11, 18, 20]) == "tendencia al aumento"
    assert calcular_tendencia([20, 18, 11, 10]) == "tendencia a la disminución"
    assert calcular_tendencia([10, 10.2, 10.3, 10.4]) == "tendencia estable"
