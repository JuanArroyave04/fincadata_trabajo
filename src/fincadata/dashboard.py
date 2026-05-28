from __future__ import annotations

from datetime import datetime
from html import escape
from pathlib import Path

from fincadata.models import AnalisisProduccion, ProblemaValidacion, RegistroProduccion


def generar_dashboard_html(
    analisis: AnalisisProduccion,
    registros: list[RegistroProduccion],
    problemas: list[ProblemaValidacion],
    carpeta_dashboard: Path,
) -> Path:
    """Genera un dashboard HTML autocontenido, responsive y sin dependencias externas."""
    ruta = carpeta_dashboard / "index.html"
    max_leche = max(r.leche_litros for r in registros)
    max_maiz = max(r.maiz_kilos for r in registros)
    barras_leche = construir_barras(registros, "leche_litros", max_leche)
    barras_maiz = construir_barras(registros, "maiz_kilos", max_maiz)
    tabla_html = construir_tabla_registros(registros)
    alertas_html = construir_lista(analisis.alertas, "No se encontraron alertas operativas.", "alert")
    problemas_html = construir_lista(
        [f"Fila {p.fila}: {p.mensaje}" for p in problemas],
        "No se detectaron problemas de validación.",
        "problem",
    )

    html = f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>FincaData Pro - Dashboard Ejecutivo</title>
  <style>
    :root {{
      color-scheme: dark;
      --bg: #07111f;
      --bg-soft: #0f1d2e;
      --card: rgba(15, 29, 46, .88);
      --card-strong: rgba(18, 36, 57, .96);
      --border: rgba(178, 234, 197, .16);
      --text: #f4f7fb;
      --muted: #a8b7c7;
      --accent: #2dd36f;
      --accent-2: #63e6be;
      --blue: #70c7ff;
      --warning: #ffd166;
      --danger: #ff6b6b;
      --shadow: 0 22px 70px rgba(0, 0, 0, .34);
    }}
    * {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      margin: 0;
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background:
        radial-gradient(circle at 12% 8%, rgba(45, 211, 111, .24), transparent 30%),
        radial-gradient(circle at 88% 12%, rgba(112, 199, 255, .18), transparent 28%),
        linear-gradient(135deg, #06101d 0%, #0b1727 42%, #050a12 100%);
      color: var(--text);
      min-height: 100vh;
    }}
    header, main {{ max-width: 1180px; margin: auto; }}
    header {{ padding: 44px 22px 22px; }}
    .hero {{
      display: grid;
      grid-template-columns: 1.35fr .65fr;
      gap: 22px;
      align-items: stretch;
    }}
    .panel, .card {{
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 28px;
      box-shadow: var(--shadow);
      backdrop-filter: blur(16px);
    }}
    .panel {{ padding: 30px; }}
    .eyebrow {{
      color: var(--accent-2);
      text-transform: uppercase;
      letter-spacing: 2.4px;
      font-size: 12px;
      font-weight: 800;
    }}
    h1 {{ margin: 12px 0; font-size: clamp(38px, 6vw, 70px); line-height: .96; letter-spacing: -2.2px; }}
    h2 {{ margin: 0 0 16px; font-size: 22px; }}
    p {{ color: var(--muted); line-height: 1.65; }}
    .subtitle {{ max-width: 760px; font-size: 18px; }}
    .badge-row {{ display: flex; flex-wrap: wrap; gap: 10px; margin-top: 18px; }}
    .badge {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      border-radius: 999px;
      padding: 8px 12px;
      background: rgba(45, 211, 111, .12);
      border: 1px solid rgba(45, 211, 111, .22);
      color: #bff8d1;
      font-size: 13px;
      font-weight: 700;
    }}
    .summary-box {{ display: grid; gap: 14px; padding: 22px; }}
    .status-number {{ font-size: 46px; font-weight: 900; letter-spacing: -1px; }}
    .status-label {{ color: var(--muted); }}
    main {{ padding: 20px 22px 46px; }}
    .grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }}
    .two {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
    .section {{ margin-top: 18px; }}
    .card {{ padding: 21px; overflow: hidden; }}
    .metric {{ font-size: 32px; font-weight: 900; margin: 7px 0 2px; letter-spacing: -.8px; }}
    .label {{ color: var(--muted); font-size: 13px; font-weight: 700; text-transform: uppercase; letter-spacing: 1.1px; }}
    .metric small {{ color: var(--muted); font-size: 16px; font-weight: 700; }}
    .bar-row {{ display: grid; grid-template-columns: 98px 1fr 78px; gap: 12px; align-items: center; margin: 13px 0; }}
    .bar-day {{ color: #dbeafe; font-weight: 700; text-transform: capitalize; }}
    .bar-value {{ color: var(--muted); text-align: right; font-variant-numeric: tabular-nums; }}
    .bar-bg {{ height: 18px; border-radius: 999px; background: rgba(255,255,255,.08); overflow: hidden; }}
    .bar {{ height: 100%; border-radius: 999px; background: linear-gradient(90deg, var(--accent), var(--blue)); box-shadow: 0 0 18px rgba(45, 211, 111, .32); }}
    .list {{ list-style: none; margin: 0; padding: 0; display: grid; gap: 10px; }}
    .list li {{ padding: 12px 14px; border-radius: 16px; background: rgba(255,255,255,.055); border: 1px solid rgba(255,255,255,.07); color: #edf7ff; }}
    .list.alert li {{ border-color: rgba(255, 209, 102, .24); background: rgba(255, 209, 102, .08); }}
    .list.problem li {{ border-color: rgba(255, 107, 107, .25); background: rgba(255, 107, 107, .08); }}
    .table-wrap {{ overflow-x: auto; }}
    table {{ width: 100%; border-collapse: collapse; min-width: 780px; }}
    th, td {{ padding: 13px 12px; border-bottom: 1px solid rgba(255,255,255,.08); text-align: left; }}
    th {{ color: #bff8d1; font-size: 12px; text-transform: uppercase; letter-spacing: 1px; }}
    td {{ color: #e8eef7; }}
    .recommendation {{
      border-left: 4px solid var(--accent);
      background: linear-gradient(90deg, rgba(45, 211, 111, .12), rgba(112, 199, 255, .06));
    }}
    footer {{ color: var(--muted); text-align: center; padding: 28px; }}
    @media (max-width: 980px) {{
      .hero, .grid, .two {{ grid-template-columns: 1fr; }}
      header {{ padding-top: 24px; }}
      .bar-row {{ grid-template-columns: 82px 1fr 72px; }}
    }}
  </style>
</head>
<body>
  <header>
    <section class="hero">
      <div class="panel">
        <div class="eyebrow">Dashboard ejecutivo generado por Python</div>
        <h1>FincaData Pro</h1>
        <p class="subtitle">Seguimiento visual de producción rural con validación de datos, alertas, reportes y respaldo automático. Este tablero se genera sin internet y queda listo para entregar como evidencia técnica.</p>
        <div class="badge-row">
          <span class="badge">Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</span>
          <span class="badge">Registros válidos: {len(registros)}</span>
          <span class="badge">Alertas: {len(analisis.alertas)}</span>
        </div>
      </div>
      <aside class="panel summary-box">
        <div>
          <div class="status-number">{analisis.dias_criticos}</div>
          <div class="status-label">días críticos detectados</div>
        </div>
        <p>{escape(analisis.recomendacion_general)}</p>
      </aside>
    </section>
  </header>

  <main>
    <section class="grid">
      <div class="card"><div class="label">Total leche</div><div class="metric">{analisis.total_leche:.1f} <small>L</small></div></div>
      <div class="card"><div class="label">Promedio leche</div><div class="metric">{analisis.promedio_leche:.1f} <small>L/día</small></div></div>
      <div class="card"><div class="label">Total maíz</div><div class="metric">{analisis.total_maiz:.1f} <small>kg</small></div></div>
      <div class="card"><div class="label">Leche por animal</div><div class="metric">{analisis.promedio_leche_por_animal:.2f} <small>L</small></div></div>
    </section>

    <section class="two section">
      <div class="card">
        <h2>Producción de leche por día</h2>
        {barras_leche}
      </div>
      <div class="card">
        <h2>Cosecha de maíz por día</h2>
        {barras_maiz}
      </div>
    </section>

    <section class="two section">
      <div class="card recommendation">
        <h2>Lectura técnica</h2>
        <p><strong>Tendencia de leche:</strong> {escape(analisis.tendencia_leche)}</p>
        <p><strong>Tendencia de maíz:</strong> {escape(analisis.tendencia_maiz)}</p>
        <p><strong>Variación leche:</strong> {analisis.diferencia_leche_semana:+.1f} L entre primer y último registro.</p>
        <p><strong>Variación maíz:</strong> {analisis.diferencia_maiz_semana:+.1f} kg entre primer y último registro.</p>
      </div>
      <div class="card">
        <h2>Alertas operativas</h2>
        {alertas_html}
      </div>
    </section>

    <section class="section card">
      <h2>Detalle de registros válidos</h2>
      <div class="table-wrap">{tabla_html}</div>
    </section>

    <section class="section card">
      <h2>Problemas de validación</h2>
      {problemas_html}
    </section>
  </main>
  <footer>FincaData Pro - Artefacto del entorno - Semana 12</footer>
</body>
</html>"""

    ruta.write_text(html, encoding="utf-8")
    return ruta


def construir_barras(registros: list[RegistroProduccion], campo: str, maximo: float) -> str:
    """Construye barras HTML proporcionales al valor máximo."""
    partes: list[str] = []
    for registro in registros:
        valor = getattr(registro, campo)
        porcentaje = 0 if maximo == 0 else (valor / maximo) * 100
        unidad = "L" if campo == "leche_litros" else "kg"
        partes.append(
            f'<div class="bar-row"><span class="bar-day">{escape(registro.dia)}</span>'
            f'<div class="bar-bg"><div class="bar" style="width:{porcentaje:.1f}%"></div></div>'
            f'<span class="bar-value">{valor:.1f} {unidad}</span></div>'
        )
    return "\n".join(partes)


def construir_tabla_registros(registros: list[RegistroProduccion]) -> str:
    """Construye una tabla HTML con los registros válidos."""
    filas = []
    for registro in registros:
        filas.append(
            "<tr>"
            f"<td>{registro.fecha.isoformat()}</td>"
            f"<td>{escape(registro.dia.title())}</td>"
            f"<td>{registro.leche_litros:.1f} L</td>"
            f"<td>{registro.maiz_kilos:.1f} kg</td>"
            f"<td>{registro.animales_observados}</td>"
            f"<td>{escape(registro.observacion)}</td>"
            "</tr>"
        )
    return (
        "<table>"
        "<thead><tr><th>Fecha</th><th>Día</th><th>Leche</th><th>Maíz</th><th>Animales</th><th>Observación</th></tr></thead>"
        f"<tbody>{''.join(filas)}</tbody>"
        "</table>"
    )


def construir_lista(items: list[str], mensaje_vacio: str, clase: str) -> str:
    """Convierte una lista de textos en HTML seguro."""
    if not items:
        return f"<p>{escape(mensaje_vacio)}</p>"
    return f'<ul class="list {clase}">' + "".join(f"<li>{escape(item)}</li>" for item in items) + "</ul>"
