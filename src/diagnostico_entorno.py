from __future__ import annotations

from pathlib import Path
import sys


def main() -> None:
    print("Diagnóstico del entorno FincaData Pro")
    print("-" * 52)
    print(f"Python detectado: {sys.version.split()[0]}")
    print(f"Carpeta actual: {Path.cwd()}")

    rutas_necesarias = [
        Path("data"),
        Path("src"),
        Path("outputs"),
        Path("outputs/reportes"),
        Path("outputs/respaldos"),
        Path("outputs/dashboard"),
        Path("outputs/logs"),
        Path("tests"),
    ]

    for ruta in rutas_necesarias:
        if ruta.exists():
            print(f"OK       {ruta}")
        else:
            print(f"CREANDO  {ruta}")
            ruta.mkdir(parents=True, exist_ok=True)

    archivos_clave = [
        Path("data/produccion_semana.csv"),
        Path("src/main.py"),
        Path("src/fincadata/analytics.py"),
        Path("src/fincadata/dashboard.py"),
    ]

    for archivo in archivos_clave:
        if archivo.exists():
            print(f"OK       Archivo encontrado: {archivo}")
        else:
            print(f"ERROR    No se encontró el archivo: {archivo}")

    print("\nComandos recomendados:")
    print("python src/main.py")
    print("python src/main.py --data data/produccion_con_errores.csv")
    print("python src/main.py --data data/produccion_reto.csv")
    print("pytest -q")


if __name__ == "__main__":
    main()
