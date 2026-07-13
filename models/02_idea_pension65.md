# Etapa 2 — Ideas y selección automática

Ranking por `0.4·novedad + 0.3·factibilidad + 0.3·impacto`.

| # | Idea (pregunta causal) | Identificación | Datos | Score |
|---|---|---|---|---|
| **1** | **¿Cruzar 65 (elegibilidad a Pensión 65) aumenta la tenencia de billetera?** | **RDD fuzzy en edad=65** | ENAHO 2024 (EDAD, TIENE_BILLETERA) | **8.3** |
| 2 | ¿El efecto difiere por pobreza (elegibles reales)? | RDD por subgrupo SISFOH | + POBREZA | 7.6 |
| 3 | ¿Pensión 65 aumenta el uso (no solo tenencia)? | RDD, outcome USA_BILLETERA | ENAHO 2024 | 7.0 |
| 4 | ¿Afecta la tenencia de cuenta bancaria? | RDD, outcome BANCO_PREVIO | ENAHO 2024 | 6.6 |
| 5 | ¿Heterogeneidad urbano/rural? | RDD × dominio | ENAHO 2024 | 6.6 |

**Selección automática (mayor score): Idea 1**, con la Idea 2 (heterogeneidad por pobreza) como
análisis secundario, porque la elegibilidad real es **fuzzy** y el modelo predice que el efecto se
concentra en los pobres.

→ Siguiente: `/build-model`.
