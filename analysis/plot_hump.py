#!/usr/bin/env python
"""Figura del modelo teorico: la relacion en forma de joroba entre salario minimo
y empleo, a partir del ejemplo parametrico (A=2, a=1/2, kappa=1, b=1/2).

Salida: models/modelo_joroba.png
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

A, a, k, b = 2.0, 0.5, 1.0, 0.5
Lm = (A * a / (k * (1 + b))) ** (1 / (1 + b - a))      # empleo de monopsonio
Lc = (A * a / k) ** (1 / (1 + b - a))                  # empleo competitivo
wm = k * Lm ** b                                       # salario de monopsonio
wc = k * Lc ** b                                       # salario competitivo

wbar = np.linspace(0.6, 1.6, 400)
L = np.where(
    wbar < wm, Lm,                                     # piso no vinculante
    np.where(wbar <= wc, (wbar / k) ** (1 / b),        # rama ascendente (oferta)
             (A * a / wbar) ** (1 / (1 - a))))         # rama descendente (demanda)

plt.figure(figsize=(7, 4.4))
plt.plot(wbar, L, color="#1f4e79", lw=2)
plt.axvline(wm, color="gray", ls=":", lw=1)
plt.axvline(wc, color="crimson", ls="--", lw=1)
plt.scatter([wm, wc], [Lm, Lc], color=["gray", "crimson"], zorder=5)
plt.annotate(r"$w_m$ (monopsonio)", (wm, Lm), textcoords="offset points", xytext=(-10, -16), ha="right")
plt.annotate(r"$w_c$ (competitivo)", (wc, Lc), textcoords="offset points", xytext=(8, 6))
plt.title("Empleo y salario mínimo: la relación en forma de joroba")
plt.xlabel(r"Salario mínimo $\bar{w}$"); plt.ylabel(r"Empleo de equilibrio $L^*$")
plt.tight_layout()
out = Path(__file__).resolve().parent.parent / "models" / "modelo_joroba.png"
plt.savefig(out, dpi=130)
print(f"[ok] {out}  (Lm={Lm:.3f}, Lc={Lc:.3f}, wm={wm:.3f}, wc={wc:.3f})")
