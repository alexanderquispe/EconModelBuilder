# Etapa 2 — Ideas y selección automática

Ranking por `0.4·novedad + 0.3·factibilidad + 0.3·impacto` (cada componente 1–10).

| # | Idea (pregunta causal) | Identificación | Datos | Novedad | Factib. | Impacto | Score |
|---|---|---|---|---|---|---|---|
| **1** | **¿Cruzar 65 (elegibilidad a Pensión 65) aumenta la adopción de billetera digital?** | **RDD fuzzy en edad=65** | ENAHO 2024 (EDAD, TIENE_BILLETERA) | 8 | 9 | 8 | **8.3** |
| 2 | ¿El efecto difiere por pobreza (los elegibles reales)? | RDD por subgrupo SISFOH | ENAHO 2024 | 7 | 8 | 8 | 7.6 |
| 3 | ¿Pensión 65 aumenta el uso (no solo tenencia) de billetera? | RDD, outcome USA_BILLETERA | ENAHO 2024 | 7 | 7 | 7 | 7.0 |
| 4 | ¿El umbral afecta la tenencia de cuenta bancaria? | RDD, outcome BANCO_PREVIO | ENAHO 2024 | 6 | 8 | 6 | 6.6 |
| 5 | ¿Heterogeneidad urbano/rural del efecto? | RDD × dominio | ENAHO 2024 | 6 | 7 | 7 | 6.6 |

**Selección automática (mayor score): Idea 1.** Es la pregunta causal más limpia y de mayor impacto de
política, con identificación clara (umbral de edad) y datos disponibles. Incorporamos la Idea 2
(heterogeneidad por pobreza) como análisis secundario, porque la elegibilidad real es **fuzzy**
(requiere pobreza) y el modelo predice que el efecto se concentra en los pobres.

→ Siguiente: `/build-model` para formalizar el modelo de adopción.
