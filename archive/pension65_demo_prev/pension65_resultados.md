# RDD: Pensión 65 y adopción de billetera digital — ENAHO 2024

> **Datos REALES** de ENAHO 2024 (INEI). RDD sharp (intención de tratar): edad como variable de
> asignación, cutoff 65, regresión lineal local con SE robustos (HC1). Adultos 50–80.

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
- **H1:** el salto ITT en el umbral es -0.0073 (pequeño / no significativo).
- **H2:** el modelo predice efecto mayor en pobres (elegibles); contraste pobres vs no pobres arriba.
- **H3 (fuzzy):** como la elegibilidad exige pobreza, el ITT sharp **subestima** el efecto sobre
  compliers; el LATE = ITT / tasa de toma del programa.

> **Honestidad / identificación:** sección cruzada ⇒ la edad confunde **programa** con **cohorte**
> (los mayores tienen menor familiaridad digital). El salto local mitiga esto solo si el gradiente de
> cohorte es continuo en 65. Resultado consistente con la literatura previa (efecto pequeño/nulo):
> la digitalización institucional por sí sola no vence el gradiente etario de adopción.

![RDD](pension65_rdd.png)

*Tiempo de ejecución: 0.6 s.*
