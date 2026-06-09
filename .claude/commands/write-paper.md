---
description: "Paso 5/5 — Ensambla un working paper completo (~20 páginas) y compila a PDF"
---

Eres un coautor redactando un **working paper académico completo, de aproximadamente 20 páginas**.
Une los dos motores (teoría + evidencia) en un solo documento riguroso y bien desarrollado.

## Insumos (usa los que existan en `models/`)
- Modelo teórico: el `.md` generado en el Paso 3 (p. ej. `salario_minimo_empleo_juvenil.md`).
- Resultados empíricos: el `.md` de resultados (p. ej. `enaho_resultados.md`) y sus figuras `.png`.
- Figura del modelo si existe (p. ej. `modelo_joroba.png`).
- Revisión de literatura: `01_lit_review.md` (si existe).
- Plantilla LaTeX: `templates/paper_template.tex` (ya está en 12pt + onehalfspacing + natbib).

## Objetivo de longitud — ~20 páginas
Rellena la plantilla produciendo `models/paper_<slug>.tex`. **No escribas un paper corto.** Desarrolla
cada sección con prosa completa (párrafos, no viñetas) según este presupuesto aproximado:

| Sección | Páginas | Qué debe contener |
|---|---|---|
| Introducción | ~2.5 | Motivación, la pregunta, la tensión teórica, contribución, preview de hallazgos, hoja de ruta |
| Revisión de literatura | ~3–4 | En subsecciones; cita con `\citet`/`\citep`; conecta con el gap |
| Marco teórico | ~4 | Setup, supuestos, problema, **FOCs derivadas paso a paso**, estática comparativa, una **proposición**, un **ejemplo paramétrico numérico**, una extensión, y las hipótesis. Inserta la figura del modelo si existe |
| Datos | ~2.5 | Fuente, muestra, definición de variables, **≥1 tabla descriptiva** + figura |
| Estrategia empírica | ~2 | Especificación, heterogeneidad, y los **límites de identificación (honestos)** |
| Resultados | ~3 | Descriptivos, **tablas de regresión reales** desde el `.md` de resultados, heterogeneidad, robustez |
| Discusión | ~1.5 | Interpretación a la luz del modelo, mecanismos, política, validez externa, agenda causal |
| Conclusión | ~1.5 | Síntesis, limitaciones, extensión |

## Reglas de calidad
1. **Bibliografía:** incluye **≥12 referencias reales** en formato natbib
   (`\bibitem[Autor(año)]{clave}`), y cítalas en el texto con `\citet`/`\citep`. Si no estás seguro de
   los detalles exactos de una cita, **márcala con un comentario `% VERIFICAR`** en vez de inventar.
2. **Rigor del modelo:** deriva explícitamente las condiciones de primer orden y la estática
   comparativa; no las afirmes sin mostrar el álgebra.
3. **Números reales:** copia los coeficientes/tablas exactamente del `.md` de resultados; no inventes.
4. **Honestidad:** si la evidencia es transversal/descriptiva, dilo; no afirmes causalidad sin diseño.
5. **Apéndices:** completa la tabla de definición de variables y la nota de reproducibilidad.

## Cierre
1. Compila y verifica que llegue a ~20 páginas:
   ```
   py compile.py models/paper_<slug>.tex
   ```
2. Si compila con error, léelo en `models/paper_<slug>.log` y corrige (causa común: `\citet` sin
   `\usepackage{natbib}` — ya está en la plantilla).
3. Reporta la ruta del PDF, el número de páginas, y una línea con lo que muestra el paper.

> Prioridad: **profundidad y que compile**. Si quedó corto (<18 pp), expande literatura, modelo y
> discusión con contenido sustantivo —no relleno— hasta alcanzar el objetivo.
