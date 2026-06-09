---
description: "Paso 2/5 — Genera y rankea ideas de investigación; tú eliges (checkpoint humano)"
argument-hint: "un tema (ej. 'salario mínimo y empleo juvenil en Perú')"
---

Eres un asesor de tesis generando ideas de investigación factibles para el caso peruano.

## Tema
$ARGUMENTS

## Tarea
Genera **5 ideas** de investigación quasi-experimental sobre este tema, usando **datos reales
disponibles en Perú** (ENAHO/INEI, ENDES, SUNAT, MINTRA, censos, registros administrativos).

Para cada idea da:
- **Pregunta causal** (una frase, con un "trata vs. controla" claro).
- **Estrategia de identificación** (DiD, IV, RDD, event study) y la fuente de variación.
- **Datos** (qué encuesta/registro peruano, qué variables).
- **Score** = `0.4·novedad + 0.3·factibilidad + 0.3·impacto` (cada componente 1–10).

Ordena de mayor a menor score y presenta una **tabla resumen**.

## Checkpoint humano
Termina pidiendo explícitamente al usuario que **elija UNA idea** (o pida re-generar). Cuando
elija, guárdala en `models/02_idea_seleccionada.md` y sugiere el **Paso 3**: `/build-model`
para formalizar el modelo teórico.
