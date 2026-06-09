# EconModelBuilder — el motor teórico de la investigación

> De una **pregunta económica** a un **modelo matemático formal** con **hipótesis testables**, en un minuto — usando IA como copiloto matemático.

[![Powered by Claude Code](https://img.shields.io/badge/Powered%20by-Claude%20Code-D97757)](https://claude.ai/code)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## La idea: la investigación tiene dos motores

Toda buena investigación en economía avanza empujada por **dos motores**:

| Motor | Lógica | Qué produce | Herramienta |
|---|---|---|---|
| **Teórico** | Deductivo | Un modelo formal que genera **predicciones contrastables** | **EconModelBuilder** (este repo) + un modelo de razonamiento (Claude / GPT-5.5 Pro) |
| **Empírico** | Inductivo | Un test con **datos reales** y **quasi-experimentos** | [`Top_papers_creator`](https://github.com/jnichor/Top_papers_creator) |

Se encuentran en el medio: **el modelo te dice qué hipótesis testear; los datos te dicen si es cierto.**

`Top_papers_creator` ya domina el motor empírico de punta a punta. **EconModelBuilder llena el hueco del lado teórico** y entrega hipótesis listas para entrar a ese pipeline.

```
  Pregunta  ──►  [ EconModelBuilder ]  ──►  Hipótesis testables  ──►  [ Top_papers_creator ]  ──►  Paper
              (modelo formal + estática                            (datos + código +
               comparativa, en LaTeX/PDF)                           quasi-experimento)
```

---

## Qué genera

Para cualquier pregunta económica, produce un documento estructurado:

1. **Intuición económica** — en lenguaje llano (2–3 frases).
2. **Setup del modelo** — agentes, variables de elección, parámetros.
3. **Supuestos** (A1, A2, …) — explícitos y discutibles.
4. **Función objetivo / equilibrio** — el problema de optimización o el juego.
5. **Condiciones de primer orden** — la solución.
6. **Estática comparativa** — las derivadas clave (∂y\*/∂x) y sus signos.
7. **Hipótesis testables** (H1, H2, …) — cada una con un signo/magnitud predicho.
8. **Mapeo empírico** — estimando, datos, estrategia de identificación (DiD/IV/RDD) → puente a `Top_papers_creator`.
9. **Limitaciones y extensiones**.

Salida en **Markdown** (siempre funciona) y opcionalmente **LaTeX → PDF**.

---

## El pipeline simple de 5 pasos (demo en vivo)

Versión **enseñable** del pipeline industrial [`Top_papers_creator`](https://github.com/jnichor/Top_papers_creator).
Cada paso es un **slash command** de Claude Code que se ve correr en vivo. Caso peruano de
ejemplo: *¿el alza del salario mínimo redujo el empleo juvenil?* (modelo de monopsonio + DiD con ENAHO).

| Paso | Comando | Habilidad de Claude Code | Tiempo |
|---|---|---|---|
| 1. Revisión de literatura | `/lit-review "pregunta"` | Búsqueda web | 1–2 min |
| 2. Selección de idea | `/ideas "tema"` → eliges | Generación + checkpoint humano | ~30 s |
| 3. **Modelamiento matemático** | `/build-model "pregunta"` | Razonamiento (Claude **o** GPT-5.5) | 30–60 s |
| 4. Datos + regresiones | `/run-analysis` | Descriptivos + regresión sobre **ENAHO 2024 real** | ~2 s |
| 5. Paper LaTeX/PDF | `/write-paper` | Ensambla + compila | ~6 s |

**Setup del entorno** (una sola vez):

```bash
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

El guion completo de la demo, con tiempos y respaldos, está en
[`demo/GUION_DEMO.md`](demo/GUION_DEMO.md).

> **Datos:** el Paso 4 usa **ENAHO 2024 real** (INEI), un extracto liviano en
> `data/enaho_2024_slim.csv` (75 501 personas en edad de trabajar). Una sola ola da evidencia
> **descriptiva/transversal**. Para identificación **causal**, `analysis/run_did.py` trae un DiD
> multi-año (panel calibrado) como extensión; apúntalo a ENAHO 2020–2024 para resultados publicables.

---

## Uso (modelamiento aislado)

### Opción A — Slash command en Claude Code (recomendado para demo en vivo)

Dentro de Claude Code, en esta carpeta:

```
/build-model "¿El salario mínimo reduce el empleo juvenil?"
```

Claude construye el modelo y lo guarda en `models/<slug>.md` (y `.tex` si pides PDF).

### Opción B — Compilar a PDF

```bash
py compile.py models/salario_minimo.tex
```

Genera `models/salario_minimo.pdf` con MiKTeX/TeX Live.

### Opción C — Motor matemático con OpenAI (GPT-5.5 Pro / GPT-5.5)

Para las derivaciones más pesadas (álgebra simbólica, teoría de juegos, dinámica), usa los
modelos de **razonamiento de OpenAI** directamente:

```bash
# Rápido — ideal para demo en vivo
py build_model_openai.py "¿El salario mínimo reduce el empleo juvenil?" --model gpt-5.5

# Máximo razonamiento — para offline (tarda minutos)
py build_model_openai.py "..." --model gpt-5.5-pro --effort high
```

Guarda el modelo en `models/<slug>_openai.md`. **Configura tu key** copiando `.env.example` a
`.env` y pegando tu `OPENAI_API_KEY` (el `.env` está en `.gitignore` — nunca se commitea).

Así usas **cada IA para lo que es mejor**: Claude Code para orquestar, conectar datos y correr
el pipeline empírico; GPT-5.5 Pro como especialista en razonamiento matemático. El prompt es el
mismo en [`.claude/commands/build-model.md`](.claude/commands/build-model.md) (Claude) y en
`build_model_openai.py` (OpenAI), así ambos motores producen la misma estructura.

> ⚠️ **Seguridad:** si tu key se expone alguna vez (la pegaste en un chat, un commit, un log),
> **regenérala** en https://platform.openai.com/api-keys de inmediato.

---

## Estructura del repo

```
EconModelBuilder/
  README.md
  .claude/commands/build-model.md   El prompt que genera el modelo (Claude Code)
  build_model_openai.py              Motor matemático vía OpenAI (gpt-5.5-pro, gpt-5.5, o3...)
  templates/model_template.tex       Esqueleto LaTeX (paper-quality)
  examples/                          Modelos de ejemplo (respaldo para demos)
  models/                            Tus modelos generados van aquí
  compile.py                         .tex -> .pdf
  .env / .env.example                Tu OPENAI_API_KEY (.env gitignored)
```

---

## Para docentes y estudiantes

- **Para enseñar:** el modelo generado es un *punto de partida discutible*, no una verdad. El ejercicio de clase es **criticar los supuestos** (¿A2 es realista? ¿qué pasa si lo relajamos?). La IA acelera la mecánica; el juicio económico sigue siendo del estudiante.
- **Desafíos (honestidad intelectual):** la IA puede producir derivaciones que *parecen* correctas pero tienen errores de signo o supuestos ocultos. **Siempre verificar las FOCs a mano** antes de creerle. Esa verificación es, justamente, la habilidad que hay que enseñar.

---

## Licencia

MIT — libre de usar, adaptar y compartir.
