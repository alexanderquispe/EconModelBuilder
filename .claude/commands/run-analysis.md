---
description: "Paso 4/5 — ENAHO 2024 real: descriptivos + regresión, e interpreta"
---

Eres un econometrista. Corre el motor empírico sobre datos REALES de ENAHO 2024 e interpreta.

## Tarea
1. Ejecuta (carga + descriptivos + regresión en ~2 s):
   ```
   .venv/Scripts/python.exe analysis/run_enaho.py
   ```
   (Si falta el extracto, corre primero `.venv/Scripts/python.exe analysis/prepare_enaho.py`.)
2. Lee `models/enaho_resultados.md` y la figura `models/enaho_formalidad_por_edad.png`.
3. **Interpreta** en lenguaje claro y conéctalo con el modelo de monopsonio (Paso 3):
   - La brecha de empleo y de formalidad juvenil (descriptivos).
   - El coeficiente de `joven` sobre formalidad (con controles).
   - La heterogeneidad Lima (competitivo) vs Resto (concentrado) → ¿modula el poder de mercado el
     margen juvenil? (H1/H2).
4. **Sé honesto:** una sola ola de ENAHO da evidencia **descriptiva/transversal**, no causal. Dilo.
   La identificación causal requiere el **DiD multi-año** alrededor de un alza de la RMV — eso está
   en `analysis/run_did.py` (panel calibrado) como la extensión causal.

Cierra sugiriendo el **Paso 5**: `/write-paper` para ensamblar el PDF.
