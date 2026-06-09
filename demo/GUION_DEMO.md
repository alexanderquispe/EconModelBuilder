# Guion de demo en vivo — "Los dos motores de la investigación"

**Evento:** Ciclo de Conferencias, UNFV — 09 jun 2026, 16:00–16:35.
**Pregunta:** ¿El salario mínimo reduce el empleo juvenil en Perú?
**Tesis:** el modelo (monopsonio) predice un signo **ambiguo**; los datos reales de la ENAHO 2024
muestran de qué depende la brecha juvenil.

---

## La estrategia para que sea DINÁMICO y RÁPIDO

**Todo está pre-construido.** Cada etapa no "calcula desde cero" en vivo (eso sería lento e
incierto): **revela un artefacto ya listo** y corre solo el pedacito rápido. Así cada paso tarda
segundos, no minutos. Los artefactos viven en `models/` y ya están commiteados.

| Artefacto pre-construido | Archivo |
|---|---|
| Revisión de literatura | `models/01_lit_review.md` |
| Modelo teórico + PDF | `models/salario_minimo_empleo_juvenil.{md,pdf}` |
| Resultados ENAHO + figura | `models/enaho_resultados.md`, `models/enaho_formalidad_por_edad.png` |
| Paper final + PDF | `models/paper_rmv.{tex,pdf}` |
| Extracto ENAHO liviano | `data/enaho_2024_slim.csv` (4.6 MB, carga <1 s) |

---

## Tiempos por etapa (medidos)

| # | Etapa | Comando | Qué muestras | **Tiempo en vivo** |
|---|---|---|---|---|
| 1 | **Literatura** | `/lit-review "..."` | Abre `01_lit_review.md`: 3 papers + el gap. *(En vivo real: búsqueda web ~1–2 min — opcional.)* | **~5 s** (reveal) |
| 2 | **Idea** | `/ideas "..."` | Muestra 5 ideas rankeadas; eliges la del salario mínimo | **~20 s** |
| 3 | **Modelo** ⭐ | `py compile.py models/salario_minimo_empleo_juvenil.tex` | **Compilas el PDF en vivo** y lo abres: supuestos → FOCs → hipótesis | **~5 s** |
| 3b | *(opcional) 2.º motor* | `build_model_openai.py "..." --model gpt-5.5` | El mismo problema por **GPT-5.5** → comparar las dos IAs | **~40–90 s** |
| 4 | **Empírica** ⭐ | `.venv/Scripts/python.exe analysis/run_enaho.py` | **ENAHO 2024 real**: descriptivos + regresión + figura | **~2 s** |
| 5 | **Paper PDF** | `py compile.py models/paper_rmv.tex` | Compila y abre el **paper final** (teoría + datos) | **~6 s** |

**Cómputo total en vivo: < 30 s** (sin contar lo que tú hablas). Cabe holgado en 35 min.

> El paso 3b (GPT-5.5) es el único lento. Úsalo solo si quieres el momento "dos IAs"; si no, sáltalo.

---

## El arco que propusiste

1. **Corres lit review → ya está todo construido.** Muestras los papers y el gap en segundos.
2. **Corres el modelo → compilas y enseñas el PDF** (FOCs, hipótesis). Los dos motores, opcional.
3. **Corres la parte empírica → ENAHO real en 2 s**, con los números clave.
4. **Muestras el paper final** ya compilado.

## Los números que aterrizan la tesis (paso 4)

> *"Miren los datos reales de la ENAHO: los jóvenes tienen **41% de empleo vs 80%** los adultos, y
> entre los que trabajan, **solo 11% son formales vs 19%**. Controlando todo, ser joven resta
> **8 puntos** de formalidad. Y la brecha es **−4 pp en Lima** pero **−10 pp fuera de Lima**, donde
> el mercado es más concentrado. El modelo predijo que el poder de mercado importaría; los datos
> peruanos lo confirman."*

---

## Cierre (tema del evento)

- **Oportunidad:** un estudiante hace en una tarde —teoría + datos reales + paper— lo que tomaba meses.
- **Desafío:** la IA puede equivocarse en un signo o un supuesto, y una sola ola **no prueba
  causalidad**. Verificar las FOCs a mano y cuestionar la identificación sigue siendo la habilidad
  que hay que enseñar. La IA acelera el oficio; no reemplaza el juicio económico.

---

## Checklist 5 minutos antes

- [ ] Claude Code abierto en `EconModelBuilder`, modo auto activo (Shift+Tab)
- [ ] PDFs de respaldo abiertos en pestañas: `salario_minimo_empleo_juvenil.pdf`, `paper_rmv.pdf`
- [ ] `data/enaho_2024_slim.csv` presente; `run_enaho.py` corre en ~2 s
- [ ] `.env` con OPENAI_API_KEY (solo si harás el paso 3b)

## Comandos de emergencia (copia-pega)

```powershell
.venv\Scripts\python.exe analysis\prepare_enaho.py     # regenera el extracto ENAHO
.venv\Scripts\python.exe analysis\run_enaho.py         # descriptivos + regresión (real, ~2 s)
py compile.py models\salario_minimo_empleo_juvenil.tex # PDF del modelo
py compile.py models\paper_rmv.tex                     # PDF del paper final
.venv\Scripts\python.exe build_model_openai.py "¿El salario mínimo reduce el empleo juvenil?" --model gpt-5.5
```
