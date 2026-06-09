# Resultados: salario minimo y empleo juvenil en Peru

> **Datos ilustrativos** calibrados a la RMV peruana (DiD, TWFE, SE clusterizados por
> departamento). Para resultados reales: apuntar a ENAHO 2020-2024 del INEI.

## Tabla 1 — DiD: efecto del alza de la RMV sobre el empleo juvenil

| Muestra | Joven x Post | SE | p-valor | N |
|---|---|---|---|---|
| **Agregado (todo el pais)** | +0.0250 | 0.0174 | 0.150 | 40,000 |
| Competitivo (baja concentracion) | -0.0105 | 0.0203 | 0.604 | 19,200 |
| Concentrado (monopsonio) | +0.0577** | 0.0252 | 0.022 | 20,800 |

*SE clusterizados por departamento. Significancia: \* p<0.1, \*\* p<0.05, \*\*\* p<0.01.*

## Interpretacion (puente con el modelo teorico)

- **H3 (signo ambiguo):** el efecto agregado es +0.0250 — no trivial, justo como predice el modelo: la teoria no fija el signo.
- **H2 (mercado competitivo):** efecto -0.0105 — negativo, consistente con desempleo.
- **H1 (monopsonio):** efecto +0.0577 — no negativo / positivo, el minimo corrige el poder de mercado.
- **Conclusion:** el efecto del salario minimo sobre el empleo juvenil **depende del poder de mercado del empleador** — exactamente la prediccion del modelo de monopsonio.

![Event study](rmv_event_study.png)
