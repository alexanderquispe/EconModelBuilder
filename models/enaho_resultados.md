# Empleo juvenil en Peru — ENAHO 2024 (evidencia descriptiva)

> **Datos REALES** de ENAHO 2024 (INEI), 75,501 personas en edad de trabajar (14-65),
> ponderados por factor de expansion, SE clusterizados por departamento. Una sola ola =
> evidencia transversal (asociacion), no causal. Motivado por el modelo de monopsonio.

## Descriptivos

| Grupo | Tasa de empleo | Formalidad (entre ocupados) |
|---|---|---|
| Jovenes (<25) | 0.412 | 0.114 |
| Adultos (25-65) | 0.796 | 0.191 |

Los jovenes ocupados son **mucho menos formales** que los adultos.

## Regresiones (OLS ponderado, controles: sexo, educacion, ingreso pc, efectos fijos de departamento)

| Resultado | Coef. `young` | SE | p | N |
|---|---|---|---|---|
| Empleo (OCUPADO) | -0.3467*** | 0.0076 | 0.000 | 73,225 |
| **Formalidad \| ocupado** | -0.0832*** | 0.0142 | 0.000 | 52,214 |

## Heterogeneidad por poder de mercado (Lima vs Resto)

| Mercado | Coef. `young` (formalidad) | p | N |
|---|---|---|---|
| Lima Metropolitana (grueso/competitivo) | -0.0417*** | 0.000 | 6,257 |
| Resto del pais (mas concentrado) | -0.1021*** | 0.000 | 45,957 |

## Interpretacion (puente con el modelo)

- La **brecha de formalidad juvenil** es grande y robusta: ser joven se asocia con ~8 pp
  menos de probabilidad de empleo formal.
- La brecha **difiere por estructura de mercado** (Lima vs resto), consistente con la idea del
  modelo de que el poder de mercado del empleador modula el margen juvenil.
- *Limitacion honesta:* una ola transversal muestra asociaciones, no el efecto causal del salario
  minimo. La identificacion causal pide el **DiD multi-ano** alrededor de un alza de la RMV (extension).

![Formalidad por edad](enaho_formalidad_por_edad.png)

*Tiempo de ejecucion: 1.4 s.*
