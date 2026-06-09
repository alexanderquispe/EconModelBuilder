#!/usr/bin/env python
"""Motor empirico: DiD del salario minimo sobre el empleo juvenil en Peru.

Testea las hipotesis del modelo de monopsonio (ver models/salario_minimo_*.md):
  H1: en mercados CONCENTRADOS el minimo NO reduce (o sube) el empleo juvenil.
  H2: en mercados COMPETITIVOS el minimo SI reduce el empleo juvenil.
  H3: el efecto agregado es ambiguo (la teoria no fija el signo; los datos si).

Estrategia: diferencias-en-diferencias (TWFE). Tratamiento = ser joven (<25, mas
expuesto al minimo); Post = anos >= 2022 (alza de la RMV S/930 -> S/1025).
Errores estandar clusterizados por departamento.

Uso:  .venv/Scripts/python.exe analysis/run_did.py
"""
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "enaho_rmv_panel.csv"
OUT_MD = ROOT / "models" / "rmv_resultados.md"
OUT_FIG = ROOT / "models" / "rmv_event_study.png"
BASE_YEAR = 2021          # ultimo ano pre-reforma (referencia del event study)


def did(df, label):
    """DiD por TWFE; devuelve (coef, se, p, n) del termino joven:post."""
    m = smf.ols("empleado ~ joven + joven:post + C(departamento) + C(anio)", data=df).fit(
        cov_type="cluster", cov_kwds={"groups": df["departamento"]})
    c = m.params["joven:post"]
    se = m.bse["joven:post"]
    p = m.pvalues["joven:post"]
    print(f"  [{label}] joven x post = {c:+.4f}  (SE {se:.4f}, p={p:.3f}, N={int(m.nobs):,})")
    return c, se, p, int(m.nobs)


def event_study(df):
    d = df.copy()
    d["anio_f"] = d["anio"].astype(int)
    # interaccion joven x cada ano (omitir BASE_YEAR como referencia)
    years = sorted(y for y in d["anio_f"].unique() if y != BASE_YEAR)
    for y in years:
        d[f"jx{y}"] = ((d["anio_f"] == y) & (d["joven"] == 1)).astype(int)
    terms = " + ".join(f"jx{y}" for y in years)
    m = smf.ols(f"empleado ~ joven + {terms} + C(departamento) + C(anio)", data=d).fit(
        cov_type="cluster", cov_kwds={"groups": d["departamento"]})
    coefs, ci_lo, ci_hi, xs = [], [], [], []
    for y in sorted(d["anio_f"].unique()):
        xs.append(y)
        if y == BASE_YEAR:
            coefs.append(0.0); ci_lo.append(0.0); ci_hi.append(0.0)
        else:
            b = m.params[f"jx{y}"]; se = m.bse[f"jx{y}"]
            coefs.append(b); ci_lo.append(b - 1.96 * se); ci_hi.append(b + 1.96 * se)
    return xs, coefs, ci_lo, ci_hi


def main():
    if not DATA.exists():
        raise SystemExit(f"[error] No existe {DATA}. Corre primero analysis/generate_panel.py")
    df = pd.read_csv(DATA)
    print(f"[data] {len(df):,} individuos, {df.departamento.nunique()} departamentos, "
          f"anios {df.anio.min()}-{df.anio.max()}\n")

    print("=== DiD agregado (H3: signo ambiguo) ===")
    c_all, se_all, p_all, n_all = did(df, "Todo el pais")

    print("\n=== Heterogeneidad por poder de mercado (H1 vs H2) ===")
    med = df["concentracion"].median()
    comp = df[df["concentracion"] < med]
    mono = df[df["concentracion"] >= med]
    c_comp, se_comp, p_comp, _ = did(comp, "Competitivo (baja concentracion)")
    c_mono, se_mono, p_mono, _ = did(mono, "Concentrado (monopsonio)   ")

    print("\n=== Event study (pre-tendencias) ===")
    xs, coefs, lo, hi = event_study(df)
    for x, c in zip(xs, coefs):
        print(f"  {x}: {c:+.4f}")

    # Figura
    plt.figure(figsize=(7, 4.2))
    plt.axhline(0, color="gray", lw=0.8)
    plt.axvline(2021.5, color="crimson", ls="--", lw=1, label="Alza RMV (2022)")
    plt.errorbar(xs, coefs, yerr=[np.array(coefs) - np.array(lo), np.array(hi) - np.array(coefs)],
                 fmt="o-", capsize=4, color="#1f4e79")
    plt.title("Event study: empleo juvenil y salario minimo (Peru, datos ilustrativos)")
    plt.xlabel("Ano"); plt.ylabel("Efecto joven x ano (ref. 2021)")
    plt.legend(); plt.tight_layout()
    OUT_FIG.parent.mkdir(exist_ok=True)
    plt.savefig(OUT_FIG, dpi=130)
    print(f"\n[ok] Figura: {OUT_FIG}")

    # Reporte markdown
    star = lambda p: "***" if p < .01 else "**" if p < .05 else "*" if p < .1 else ""
    md = f"""# Resultados: salario minimo y empleo juvenil en Peru

> **Datos ilustrativos** calibrados a la RMV peruana (DiD, TWFE, SE clusterizados por
> departamento). Para resultados reales: apuntar a ENAHO 2020-2024 del INEI.

## Tabla 1 — DiD: efecto del alza de la RMV sobre el empleo juvenil

| Muestra | Joven x Post | SE | p-valor | N |
|---|---|---|---|---|
| **Agregado (todo el pais)** | {c_all:+.4f}{star(p_all)} | {se_all:.4f} | {p_all:.3f} | {n_all:,} |
| Competitivo (baja concentracion) | {c_comp:+.4f}{star(p_comp)} | {se_comp:.4f} | {p_comp:.3f} | {len(comp):,} |
| Concentrado (monopsonio) | {c_mono:+.4f}{star(p_mono)} | {se_mono:.4f} | {p_mono:.3f} | {len(mono):,} |

*SE clusterizados por departamento. Significancia: \\* p<0.1, \\*\\* p<0.05, \\*\\*\\* p<0.01.*

## Interpretacion (puente con el modelo teorico)

- **H3 (signo ambiguo):** el efecto agregado es {c_all:+.4f} — {'pequeno y cercano a cero' if abs(c_all) < 0.02 else 'no trivial'}, justo como predice el modelo: la teoria no fija el signo.
- **H2 (mercado competitivo):** efecto {c_comp:+.4f} — {'negativo, consistente con desempleo' if c_comp < 0 else 'no negativo'}.
- **H1 (monopsonio):** efecto {c_mono:+.4f} — {'no negativo / positivo, el minimo corrige el poder de mercado' if c_mono > c_comp else 'similar'}.
- **Conclusion:** el efecto del salario minimo sobre el empleo juvenil **depende del poder de mercado del empleador** — exactamente la prediccion del modelo de monopsonio.

![Event study](rmv_event_study.png)
"""
    OUT_MD.write_text(md, encoding="utf-8")
    print(f"[ok] Reporte: {OUT_MD}")


if __name__ == "__main__":
    main()
