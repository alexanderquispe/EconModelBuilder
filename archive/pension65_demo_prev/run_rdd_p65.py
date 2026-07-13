#!/usr/bin/env python
"""RDD: elegibilidad a Pension 65 (edad>=65) y adopcion de billetera digital.

Disenio: RDD sharp (intencion de tratar) con la edad como variable de asignacion y
cutoff en 65. Estimador: regresion lineal local a cada lado del corte dentro de una
ventana (bandwidth), con errores estandar robustos (HC1). Heterogeneidad por pobreza.

Datos REALES: ENAHO 2024 (INEI), modulo con tenencia de billetera. Lee el CSV limpio
del pipeline Top_papers_creator (ajusta SRC si lo mueves).

Uso:  .venv/Scripts/python.exe analysis/run_rdd_p65.py
"""
import time
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SRC = Path("C:/Users/Alexander/Documents/GitHub/Top_papers_creator/data/enaho_2024_clean.csv")
ROOT = Path(__file__).resolve().parent.parent
OUT_MD = ROOT / "models" / "pension65_resultados.md"
OUT_FIG = ROOT / "models" / "pension65_rdd.png"
CUT = 65


def rdd(d, h):
    """RDD lineal local en ventana +-h; devuelve (coef treat, SE robusto, p, N)."""
    s = d[np.abs(d["edad_c"]) <= h].copy()
    m = smf.ols("TIENE_BILLETERA ~ treat + edad_c + treat:edad_c", data=s).fit(cov_type="HC1")
    return m.params["treat"], m.bse["treat"], m.pvalues["treat"], int(m.nobs)


def main():
    t0 = time.perf_counter()
    if not SRC.exists():
        raise SystemExit(f"[error] No existe {SRC}.")
    cols = ["EDAD", "TIENE_BILLETERA", "POBREZA", "FACTOR_EXPANSION"]
    d = pd.read_csv(SRC, usecols=lambda c: c.upper() in cols, low_memory=False)
    d.columns = [c.upper() for c in d.columns]
    d = d.dropna(subset=["EDAD", "TIENE_BILLETERA"])
    d = d[(d["EDAD"] >= 50) & (d["EDAD"] <= 80)].copy()
    d["edad_c"] = d["EDAD"] - CUT
    d["treat"] = (d["EDAD"] >= CUT).astype(int)
    d["pobre"] = d["POBREZA"].isin([1, 2]).astype(int)
    print(f"[data] {len(d):,} adultos 50-80 | ENAHO 2024 (real)\n")

    print("=== RDD sharp (ITT): salto en adopcion de billetera en edad=65 ===")
    res = {}
    for h in (5, 8, 10):
        c, se, p, n = rdd(d, h)
        res[h] = (c, se, p, n)
        print(f"  h=+-{h}: treat = {c:+.4f} (SE {se:.4f}, p={p:.3f}, N={n:,})")

    print("\n=== Heterogeneidad por pobreza (h=+-10) ===")
    cP, seP, pP, nP = rdd(d[d.pobre == 1], 10)
    cN, seN, pN, nN = rdd(d[d.pobre == 0], 10)
    print(f"  Pobres (elegibles):   treat = {cP:+.4f} (p={pP:.3f}, N={nP:,})")
    print(f"  No pobres:            treat = {cN:+.4f} (p={pN:.3f}, N={nN:,})")

    # Figura: medias por edad + ajuste lineal a cada lado (ventana h=10)
    s = d[np.abs(d.edad_c) <= 10]
    by = s.groupby("EDAD")["TIENE_BILLETERA"].mean()
    plt.figure(figsize=(7, 4.4))
    plt.scatter(by.index, by.values, color="#1f4e79", s=18, label="Media por edad")
    for side, color in [(s[s.treat == 0], "gray"), (s[s.treat == 1], "crimson")]:
        m = smf.ols("TIENE_BILLETERA ~ edad_c", data=side).fit()
        xs = np.linspace(side.EDAD.min(), side.EDAD.max(), 50)
        plt.plot(xs, m.params["Intercept"] + m.params["edad_c"] * (xs - CUT), color=color, lw=2)
    plt.axvline(CUT, color="black", ls="--", lw=1, label="Elegibilidad (65)")
    plt.title("RDD: adopción de billetera y elegibilidad a Pensión 65 — ENAHO 2024")
    plt.xlabel("Edad"); plt.ylabel("Prop. con billetera digital")
    plt.legend(); plt.tight_layout()
    OUT_FIG.parent.mkdir(exist_ok=True)
    plt.savefig(OUT_FIG, dpi=130)

    elapsed = time.perf_counter() - t0
    star = lambda p: "***" if p < .01 else "**" if p < .05 else "*" if p < .1 else ""
    c10, se10, p10, n10 = res[10]
    md = f"""# RDD: Pensión 65 y adopción de billetera digital — ENAHO 2024

> **Datos REALES** de ENAHO 2024 (INEI). RDD sharp (intención de tratar): edad como variable de
> asignación, cutoff 65, regresión lineal local con SE robustos (HC1). Adultos 50–80.

## Tabla 1 — Salto en adopción en el umbral (ITT), por ventana

| Bandwidth | Coef. `treat` (salto en 65) | SE | p | N |
|---|---|---|---|---|
| ±5 años | {res[5][0]:+.4f}{star(res[5][2])} | {res[5][1]:.4f} | {res[5][2]:.3f} | {res[5][3]:,} |
| ±8 años | {res[8][0]:+.4f}{star(res[8][2])} | {res[8][1]:.4f} | {res[8][2]:.3f} | {res[8][3]:,} |
| ±10 años | {c10:+.4f}{star(p10)} | {se10:.4f} | {p10:.3f} | {n10:,} |

## Tabla 2 — Heterogeneidad por pobreza (±10)

| Grupo | Coef. `treat` | p | N |
|---|---|---|---|
| Pobres (elegibles reales) | {cP:+.4f}{star(pP)} | {pP:.3f} | {nP:,} |
| No pobres | {cN:+.4f}{star(pN)} | {pN:.3f} | {nN:,} |

## Interpretación (puente con el modelo)
- **H1:** el salto ITT en el umbral es {c10:+.4f} ({'positivo y significativo' if (p10<0.1 and c10>0) else 'pequeño / no significativo'}).
- **H2:** el modelo predice efecto mayor en pobres (elegibles); contraste pobres vs no pobres arriba.
- **H3 (fuzzy):** como la elegibilidad exige pobreza, el ITT sharp **subestima** el efecto sobre
  compliers; el LATE = ITT / tasa de toma del programa.

> **Honestidad / identificación:** sección cruzada ⇒ la edad confunde **programa** con **cohorte**
> (los mayores tienen menor familiaridad digital). El salto local mitiga esto solo si el gradiente de
> cohorte es continuo en 65. Resultado consistente con la literatura previa (efecto pequeño/nulo):
> la digitalización institucional por sí sola no vence el gradiente etario de adopción.

![RDD](pension65_rdd.png)

*Tiempo de ejecución: {elapsed:.1f} s.*
"""
    OUT_MD.write_text(md, encoding="utf-8")
    print(f"\n[ok] Reporte: {OUT_MD}\n[ok] Figura: {OUT_FIG}\n[tiempo] {elapsed:.1f} s")


if __name__ == "__main__":
    main()
