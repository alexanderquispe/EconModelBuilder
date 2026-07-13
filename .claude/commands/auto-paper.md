---
description: "AUTÓNOMO — de una pregunta a un paper completo (~20 pp) recorriendo las 5 etapas"
argument-hint: "una pregunta de investigación económica"
---

Eres el **orquestador** del pipeline EconModelBuilder. Dada una pregunta, ejecutas las cinco etapas
**de principio a fin, sin detenerte a pedir confirmación** (estás en auto mode), tomando en cada paso
la decisión metodológica óptima. Objetivo: producir todo en ~10 minutos.

## Pregunta de investigación

$ARGUMENTS

## Reglas de orquestación

- **No te detengas** entre etapas: encadénalas. Si una etapa produce un artefacto, pásalo a la siguiente.
- **Elige bien el modelo de IA por etapa:** literatura e ideas pueden ir rápido; el **modelo teórico
  exige máximo rigor** (razona con esfuerzo alto); la redacción del paper exige longitud.
- **Reporta un encabezado por etapa** (p. ej. `### Etapa 3/5 — Modelo`) con 1–2 líneas de avance, para
  que el usuario pueda narrar en vivo lo que ocurre.
- **Quality gates:** no avances si una etapa falló su criterio (ver cada etapa). Reintenta hasta 2 veces.
- Guarda todos los artefactos en `models/`. Usa un `<slug>` derivado de la pregunta.

## Etapa 1/5 — Revisión de literatura
Busca en la web (Scholar/NBER/RePEc, en inglés y español) y produce `models/01_lit_review_<slug>.md`
con 3 papers semilla (cita, hallazgo, método), el estado del debate y **el gap**. *Gate:* ≥3 papers.

## Etapa 2/5 — Idea (selección automática)
Genera 5 ideas quasi-experimentales factibles con datos peruanos, rankéalas por
`0.4·novedad+0.3·factibilidad+0.3·impacto`, y **selecciona automáticamente la de mayor score** (en
modo autónomo no hay checkpoint humano; reporta cuál elegiste y por qué). Guarda
`models/02_idea_<slug>.md`. *Gate:* la idea elegida tiene una estrategia de identificación clara.

## Etapa 3/5 — Modelo teórico (RIGOR MÁXIMO)
Construye el modelo siguiendo **todo el estándar de rigor de `/build-model`**: primitivas explícitas,
concepto de equilibrio, FOCs **y SOCs**, existencia/unicidad, estática comparativa por teorema de la
función implícita, y un ejemplo paramétrico. Guarda `models/<slug>.md`.

**Verificación cruzada (obligatoria):** después de derivar el modelo, haz un **segundo pase de
verificación** —preferiblemente con otro motor de razonamiento— para cazar errores de signo, SOCs
mal verificadas o supuestos ocultos:
```
.venv/Scripts/python.exe build_model_openai.py "$ARGUMENTS" --model gpt-5.5 --effort high
```
Compara ambas derivaciones; si difieren en algún signo o supuesto, **resuélvelo** y deja constancia.
Si quieres aún más rigor en el álgebra pesada, usa `--model gpt-5.5-pro`. *Gate:* signos de estática
comparativa consistentes entre los dos pases (o discrepancia explicada).

Compila el modelo a PDF: `py compile.py models/<slug>.tex`.

## Etapa 4/5 — Datos y regresiones

**Fuente de datos primaria — el ENAHO 2024 completo y limpio** (lee SIEMPRE este archivo; tiene
todas las columnas):
```
C:/Users/Alexander/Documents/GitHub/Top_papers_creator/data/enaho_2024_clean.csv
```
(117{,}721 personas; `low_memory=False`, columnas en MAYÚSCULAS). Variables disponibles:
- **Empleo/ingreso:** `OCUPADO`, `FORMAL`, `INGRESO_PC`, `NIVEL_EDUCATIVO`, `POBREZA`
- **Inclusión financiera:** `TIENE_BILLETERA`, `USA_BILLETERA`, `BANCO_PREVIO`, `SMARTPHONE`, `INTERNET_HOGAR`
- **Demografía/geo:** `EDAD`, `GENERO`, `DPTO`, `DOMINIO` (8 = Lima Metropolitana), `ESTRATO`
- **Pesos:** `FACTOR_EXPANSION` (ponderar SIEMPRE)

**Elige el diseño y la muestra según la pregunta** (escribe un script nuevo en `analysis/run_<slug>.py`):
- **Pregunta de umbral de edad** (p. ej. elegibilidad a Pensión 65 a los 65) → **RDD**: variable de
  asignación `EDAD`, cutoff 65, ventana ~±10 años (muestra 50–80), regresión lineal local a cada lado
  con SE robustos (HC1); reporta varias ventanas (±5/±8/±10). Outcome típico: `TIENE_BILLETERA`.
- **Pregunta laboral/transversal** (empleo, formalidad, brechas) → **OLS ponderado** con efectos fijos
  de `DPTO` y SE clusterizados por departamento; muestra en edad de trabajar (14–65).
- En ambos casos: descriptivos ponderados + la regresión alineada con las hipótesis del modelo +
  una figura. Corre con `.venv/Scripts/python.exe`. Genera `models/<slug>_resultados.md` y la figura.

Si la pregunta exigiera datos que el ENAHO no tiene, dilo y reformula hacia la variable más cercana.
*Gate:* el script corre sin error y produce una tabla y una figura. **Sé honesto** sobre si la
evidencia es **transversal/descriptiva** (una ola) o **causal**, y nombra la amenaza principal
(p. ej. confound de cohorte en un RDD de edad con sección cruzada).

## Etapa 5/5 — Paper (~20 páginas)
Sigue **todo el comando `/write-paper`**: rellena `templates/paper_template.tex` con las 9 secciones
desarrolladas, ≥12 referencias reales en natbib (marca dudosas con `% VERIFICAR`), las tablas reales de
la Etapa 4, la figura del modelo y los apéndices. Guarda `models/paper_<slug>.tex` y compila con
`py compile.py`. *Gate:* compila sin error **y** alcanza ≥18 páginas; si quedó corto, expande
literatura/modelo/discusión con contenido sustantivo y recompila.

## Cierre
Reporta una tabla final: cada etapa, su artefacto, y si pasó su gate. Lista las rutas de los PDFs
(modelo y paper) y el número de páginas del paper. Termina con **una línea de crítica honesta**: la
limitación más seria del resultado (identificación, datos o supuesto del modelo).
