# RDD: Pensión 65 y adopción de billetera digital — ENAHO 2024

> **Datos REALES** ENAHO 2024 (INEI). RDD sharp (ITT): edad como variable de asignación, cutoff 65,
> lineal local con SE robustos (HC1). Adultos 50–80.

## Tabla 1 — Salto en adopción en el umbral (ITT), por ventana

| Bandwidth | Coef. `treat` (salto en 65) | SE | p | N |
|---|---|---|---|---|
| ±5 años | -0.0087 | 0.0118 | 0.458 | 10,889 |
| ±8 años | -0.0057 | 0.0093 | 0.535 | 16,699 |
| ±10 años | -0.0073 | 0.0083 | 0.378 | 20,493 |

## Tabla 2 — Heterogeneidad por pobreza (±10)

| Grupo | Coef. `treat` | p | N |
|---|---|---|---|
| Pobres (elegibles reales) | +0.0111 | 0.342 | 3,766 |
| No pobres | -0.0115 | 0.235 | 16,727 |

## Interpretación (puente con el modelo)
- **H1:** salto ITT en el umbral = -0.0073 (pequeño / no significativo).
- **H2:** modelo predice mayor efecto en pobres; contraste arriba.
- **H3 (fuzzy):** el ITT sharp subestima el efecto sobre compliers; LATE = ITT / toma.

> **Identificación (honesto):** sección cruzada ⇒ la edad confunde **programa** con **cohorte**.
> El salto local mitiga esto solo si el gradiente de cohorte es continuo en 65.

![RDD](pension65_rdd.png)

*Tiempo: 0.4 s.*
