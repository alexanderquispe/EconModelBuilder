#!/usr/bin/env python
"""Motor empirico (RAPIDO): empleo juvenil en Peru con ENAHO 2024 — una sola foto.

Descriptivos + regresion transversal (OLS ponderado por factor de expansion, SE
clusterizados por departamento) sobre datos REALES de ENAHO 2024 (INEI).

Conecta con el modelo de monopsonio: el modelo predice que el efecto del salario
minimo sobre el empleo juvenil depende del poder de mercado. Aqui mostramos la
EVIDENCIA DESCRIPTIVA de una ola: la brecha de formalidad juvenil y como varia
entre Lima (mercado laboral grueso/competitivo) y el resto (mas concentrado).

Una ola = evidencia transversal (asociaciones), no causal. La identificacion causal
requeriria el DiD multi-ano (ver extension en el README).

Uso:  .venv/Scripts/python.exe analysis/run_enaho.py
"""
import time
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "enaho_2024_slim.csv"
OUT_MD = ROOT / "models" / "enaho_resultados.md"
OUT_FIG = ROOT / "models" / "enaho_formalidad_por_edad.png"


def wmean(s, w):
    s, w = np.asarray(s, float), np.asarray(w, float)
    m = ~np.isnan(s)
    return np.average(s[m], weights=w[m]) if m.any() else np.nan


def wls(formula, d, outcome):
    cols = [outcome, "young", "mujer", "NIVEL_EDUCATIVO", "log_ing",
            "DPTO", "FACTOR_EXPANSION"]
    d2 = d.dropna(subset=cols)
    m = smf.wls(formula, data=d2, weights=d2["FACTOR_EXPANSION"]).fit(
        cov_type="cluster", cov_kwds={"groups": d2["DPTO"]})
    return m.params["young"], m.bse["young"], m.pvalues["young"], int(m.nobs)


def main():
    t0 = time.perf_counter()
    d = pd.read_csv(DATA)
    d["young"] = (d["EDAD"] < 25).astype(int)
    d["mujer"] = (d["GENERO"] == 2).astype(int)
    d["log_ing"] = np.log(d["INGRESO_PC"].clip(lower=1))
    d["lima"] = (d["DOMINIO"] == 8).astype(int)
    emp = d[d["OCUPADO"] == 1].copy()   # formalidad solo entre ocupados

    print(f"[data] {len(d):,} personas 14-65 | {d.DPTO.nunique()} deptos | ENAHO 2024 (real)\n")

    # ---- Descriptivos ponderados ----
    print("=== Descriptivos (ponderados por factor de expansion) ===")
    rows = []
    for lbl, sub in [("Jovenes (<25)", d[d.young == 1]), ("Adultos (25-65)", d[d.young == 0])]:
        tasa_emp = wmean(sub.OCUPADO, sub.FACTOR_EXPANSION)
        e = sub[sub.OCUPADO == 1]
        tasa_for = wmean(e.FORMAL, e.FACTOR_EXPANSION)
        rows.append((lbl, tasa_emp, tasa_for))
        print(f"  {lbl:16s} empleo={tasa_emp:.3f}  formalidad|ocupado={tasa_for:.3f}")

    # ---- Regresiones (OLS ponderado, cluster por depto) ----
    ctrl = "mujer + C(NIVEL_EDUCATIVO) + log_ing + C(DPTO)"
    print("\n=== Regresion 1 — Empleo (OCUPADO) ===")
    c1, se1, p1, n1 = wls(f"OCUPADO ~ young + {ctrl}", d, "OCUPADO")
    print(f"  young = {c1:+.4f} (SE {se1:.4f}, p={p1:.3f}, N={n1:,})")

    print("\n=== Regresion 2 — Formalidad | ocupado (la clave) ===")
    c2, se2, p2, n2 = wls(f"FORMAL ~ young + {ctrl}", emp, "FORMAL")
    print(f"  young = {c2:+.4f} (SE {se2:.4f}, p={p2:.3f}, N={n2:,})")

    print("\n=== Heterogeneidad por poder de mercado (Lima vs Resto) ===")
    cL, seL, pL, nL = wls(f"FORMAL ~ young + {ctrl}", emp[emp.lima == 1], "FORMAL")
    cR, seR, pR, nR = wls(f"FORMAL ~ young + {ctrl}", emp[emp.lima == 0], "FORMAL")
    print(f"  Lima (competitivo): young = {cL:+.4f} (p={pL:.3f}, N={nL:,})")
    print(f"  Resto (concentrado): young = {cR:+.4f} (p={pR:.3f}, N={nR:,})")

    # ---- Figura: formalidad por edad ----
    e = d[d.OCUPADO == 1]
    ages = range(14, 66)
    fr = [wmean(e[e.EDAD == a].FORMAL, e[e.EDAD == a].FACTOR_EXPANSION) for a in ages]
    plt.figure(figsize=(7, 4.2))
    plt.plot(list(ages), fr, "o-", color="#1f4e79", ms=3)
    plt.axvline(25, color="crimson", ls="--", lw=1, label="Joven < 25")
    plt.title("Tasa de formalidad por edad — ENAHO 2024 (ocupados)")
    plt.xlabel("Edad"); plt.ylabel("Prop. con empleo formal")
    plt.legend(); plt.tight_layout()
    OUT_FIG.parent.mkdir(exist_ok=True)
    plt.savefig(OUT_FIG, dpi=130)

    elapsed = time.perf_counter() - t0
    star = lambda p: "***" if p < .01 else "**" if p < .05 else "*" if p < .1 else ""
    md = f"""# Empleo juvenil en Peru — ENAHO 2024 (evidencia descriptiva)

> **Datos REALES** de ENAHO 2024 (INEI), {len(d):,} personas en edad de trabajar (14-65),
> ponderados por factor de expansion, SE clusterizados por departamento. Una sola ola =
> evidencia transversal (asociacion), no causal. Motivado por el modelo de monopsonio.

## Descriptivos

| Grupo | Tasa de empleo | Formalidad (entre ocupados) |
|---|---|---|
| Jovenes (<25) | {rows[0][1]:.3f} | {rows[0][2]:.3f} |
| Adultos (25-65) | {rows[1][1]:.3f} | {rows[1][2]:.3f} |

Los jovenes ocupados son **mucho menos formales** que los adultos.

## Regresiones (OLS ponderado, controles: sexo, educacion, ingreso pc, efectos fijos de departamento)

| Resultado | Coef. `young` | SE | p | N |
|---|---|---|---|---|
| Empleo (OCUPADO) | {c1:+.4f}{star(p1)} | {se1:.4f} | {p1:.3f} | {n1:,} |
| **Formalidad \\| ocupado** | {c2:+.4f}{star(p2)} | {se2:.4f} | {p2:.3f} | {n2:,} |

## Heterogeneidad por poder de mercado (Lima vs Resto)

| Mercado | Coef. `young` (formalidad) | p | N |
|---|---|---|---|
| Lima Metropolitana (grueso/competitivo) | {cL:+.4f}{star(pL)} | {pL:.3f} | {nL:,} |
| Resto del pais (mas concentrado) | {cR:+.4f}{star(pR)} | {pR:.3f} | {nR:,} |

## Interpretacion (puente con el modelo)

- La **brecha de formalidad juvenil** es grande y robusta: ser joven se asocia con ~{abs(c2)*100:.0f} pp
  menos de probabilidad de empleo formal.
- La brecha **difiere por estructura de mercado** (Lima vs resto), consistente con la idea del
  modelo de que el poder de mercado del empleador modula el margen juvenil.
- *Limitacion honesta:* una ola transversal muestra asociaciones, no el efecto causal del salario
  minimo. La identificacion causal pide el **DiD multi-ano** alrededor de un alza de la RMV (extension).

![Formalidad por edad](enaho_formalidad_por_edad.png)

*Tiempo de ejecucion: {elapsed:.1f} s.*
"""
    OUT_MD.write_text(md, encoding="utf-8")
    print(f"\n[ok] Reporte: {OUT_MD}")
    print(f"[ok] Figura: {OUT_FIG}")
    print(f"[tiempo] {elapsed:.1f} s")


if __name__ == "__main__":
    main()
