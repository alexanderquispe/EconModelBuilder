#!/usr/bin/env python
"""Crea un extracto LIVIANO de ENAHO 2024 para la demo (carga instantánea).

Lee el ENAHO 2024 limpio del pipeline Top_papers_creator, se queda con las columnas
que necesita el análisis de empleo juvenil, y guarda un CSV slim en data/.
Correr UNA vez antes de la charla; luego run_enaho.py carga el slim en <1 s.

Fuente: Top_papers_creator/data/enaho_2024_clean.csv (ENAHO 2024, INEI).
"""
from pathlib import Path
import pandas as pd

# Ruta al ENAHO limpio del otro repo (ajusta si lo mueves).
SRC = Path("C:/Users/Alexander/Documents/GitHub/Top_papers_creator/data/enaho_2024_clean.csv")
DST = Path(__file__).resolve().parent.parent / "data" / "enaho_2024_slim.csv"

COLS = [
    "EDAD", "GENERO", "FACTOR_EXPANSION", "NIVEL_EDUCATIVO",
    "FORMAL", "OCUPADO", "DPTO", "DOMINIO", "ESTRATO", "POBREZA", "INGRESO_PC",
]


def main() -> None:
    if not SRC.exists():
        raise SystemExit(f"[error] No existe {SRC}. Ajusta la ruta SRC.")
    df = pd.read_csv(SRC, usecols=lambda c: c.upper() in COLS, low_memory=False)
    df.columns = [c.upper() for c in df.columns]
    df = df[[c for c in COLS if c in df.columns]]
    # Restringir a edad de trabajar (14–65) para el análisis de empleo
    df = df[(df["EDAD"] >= 14) & (df["EDAD"] <= 65)].copy()
    DST.parent.mkdir(exist_ok=True)
    df.to_csv(DST, index=False)
    print(f"[ok] Extracto guardado: {DST}")
    print(f"     {len(df):,} personas (14–65) | {df.DPTO.nunique()} departamentos")
    print(f"     columnas: {list(df.columns)}")


if __name__ == "__main__":
    main()
