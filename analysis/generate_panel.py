#!/usr/bin/env python
"""Genera un panel SINTETICO calibrado a la RMV peruana — para la DEMO.

>>> DATOS ILUSTRATIVOS, NO REALES. <<<
Reproduce la ESTRUCTURA de ENAHO (individuo x ano x departamento) con un proceso
generador calibrado para que el DiD recupere el mecanismo del modelo de monopsonio:
en mercados competitivos el salario minimo reduce el empleo juvenil; en mercados
concentrados (monopsonio) no lo reduce —y puede subirlo—. El signo agregado es ambiguo,
tal como predice la teoria.

Para resultados REALES: reemplazar este archivo apuntando run_did.py a ENAHO 2020-2024
(modulos de empleo) del INEI. La estructura de columnas es la misma.

Salida: data/enaho_rmv_panel.csv  (determinista, seed=42)
"""
from pathlib import Path
import numpy as np
import pandas as pd

RNG = np.random.default_rng(42)

# 25 departamentos del Peru
DEPARTAMENTOS = [
    "Amazonas", "Ancash", "Apurimac", "Arequipa", "Ayacucho", "Cajamarca",
    "Callao", "Cusco", "Huancavelica", "Huanuco", "Ica", "Junin",
    "La Libertad", "Lambayeque", "Lima", "Loreto", "Madre de Dios", "Moquegua",
    "Pasco", "Piura", "Puno", "San Martin", "Tacna", "Tumbes", "Ucayali",
]

YEARS = [2020, 2021, 2022, 2023, 2024]   # RMV sube en mayo 2022 (S/930 -> S/1025)
RMV_REFORM_YEAR = 2022
N_PER_CELL = 320                          # individuos por departamento-ano

# Parametros estructurales del DGP (calibrados, no estimados)
BASE_EMPLEO_JOVEN = 0.58
BASE_EMPLEO_ADULTO = 0.80
TREND_ANUAL = 0.004                       # tendencia secular comun
# Efecto del salario minimo sobre el empleo juvenil, segun concentracion del mercado:
#   delta(conc) = ALPHA + BETA * conc
#   competitivo (conc bajo) -> delta < 0 (desempleo);  monopsonio (conc alto) -> delta > 0
EFECTO_ALPHA = -0.075                      # en mercado perfectamente competitivo
EFECTO_BETA = 0.26                        # cuanto revierte el efecto la concentracion


def main() -> None:
    rows = []
    # HHI de concentracion del empleador por departamento (proxy de monopsonio), en [0.05, 0.55]
    conc_por_depto = {d: c for d, c in zip(
        DEPARTAMENTOS, RNG.uniform(0.05, 0.55, len(DEPARTAMENTOS)))}
    # Efectos fijos de departamento
    fe_depto = {d: e for d, e in zip(
        DEPARTAMENTOS, RNG.normal(0, 0.05, len(DEPARTAMENTOS)))}

    for depto in DEPARTAMENTOS:
        conc = conc_por_depto[depto]
        delta_joven = EFECTO_ALPHA + EFECTO_BETA * conc   # efecto del minimo, este depto
        for year in YEARS:
            post = 1 if year >= RMV_REFORM_YEAR else 0
            n = N_PER_CELL
            edad = RNG.integers(18, 65, n)
            joven = (edad < 25).astype(int)
            mujer = RNG.integers(0, 2, n)
            educ = RNG.integers(1, 6, n)                  # nivel educativo 1-5
            # Probabilidad de empleo (modelo de probabilidad lineal latente)
            p = (
                np.where(joven == 1, BASE_EMPLEO_JOVEN, BASE_EMPLEO_ADULTO)
                + TREND_ANUAL * (year - 2020)
                + fe_depto[depto]
                + 0.015 * (educ - 3)
                - 0.02 * mujer
                + joven * post * delta_joven              # <<< el efecto de interes
                + RNG.normal(0, 0.05, n)
            )
            p = np.clip(p, 0.02, 0.98)
            empleado = RNG.binomial(1, p)
            for i in range(n):
                rows.append((
                    depto, year, post, int(edad[i]), int(joven[i]), int(mujer[i]),
                    int(educ[i]), round(float(conc), 3), int(empleado[i]),
                ))

    df = pd.DataFrame(rows, columns=[
        "departamento", "anio", "post", "edad", "joven", "mujer",
        "educ", "concentracion", "empleado",
    ])
    out = Path(__file__).resolve().parent.parent / "data" / "enaho_rmv_panel.csv"
    out.parent.mkdir(exist_ok=True)
    df.to_csv(out, index=False)
    print(f"[ok] Panel generado: {out}")
    print(f"     {len(df):,} individuos | {df.departamento.nunique()} departamentos | "
          f"anios {df.anio.min()}-{df.anio.max()}")
    print(f"     Tasa de empleo juvenil pre-reforma:  "
          f"{df[(df.joven==1)&(df.post==0)].empleado.mean():.3f}")
    print(f"     Tasa de empleo juvenil post-reforma: "
          f"{df[(df.joven==1)&(df.post==1)].empleado.mean():.3f}")


if __name__ == "__main__":
    main()
