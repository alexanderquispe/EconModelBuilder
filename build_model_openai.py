#!/usr/bin/env python
"""Motor matematico via OpenAI — el lado teorico con un modelo de razonamiento.

Toma una pregunta economica y genera un modelo formal con hipotesis testables,
usando los mejores modelos de razonamiento de OpenAI (gpt-5.5-pro, gpt-5.5, o3...).

Uso:
    py build_model_openai.py "Por que sube el desempleo cuando sube el salario minimo?"
    py build_model_openai.py "..." --model gpt-5.5-pro
    py build_model_openai.py "..." --model gpt-5.5 --effort high

La key se lee de la variable de entorno OPENAI_API_KEY o del archivo .env.
Sin dependencias externas: usa solo la biblioteca estandar.
"""
import argparse
import json
import re
import sys
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

ENDPOINT = "https://api.openai.com/v1/responses"

# El mismo prompt que el slash command de Claude Code, para que ambos motores
# produzcan la misma estructura.
SYSTEM_PROMPT = """Eres un economista teorico riguroso. Convierte la pregunta de
investigacion en un MODELO MATEMATICO FORMAL, minimalista y correcto, del que se
deriven HIPOTESIS empiricamente contrastables.

Reglas: (1) usa el modelo mas simple que aun genere una prediccion no trivial;
(2) deriva explicitamente toda condicion de primer orden y toda derivada de estatica
comparativa, mostrando el algebra clave; (3) declara el signo de cada derivada y bajo
que supuesto se sostiene; (4) marca los supuestos heroicos; (5) traduce cada hipotesis a
un estimando y una estrategia de identificacion (DiD, IV, RDD, event study) con datos reales.

Estructura tu respuesta en Markdown con estas secciones, en espanol, con matematicas en
LaTeX ($...$ y $$...$$):
0. Intuicion economica
1. Setup (agentes, variables de eleccion, parametros)
2. Supuestos (A1, A2, ...)
3. El problema (funcion objetivo / juego)
4. Solucion: condiciones de primer orden (derivadas paso a paso)
5. Estatica comparativa (derivadas, signos, supuesto que las garantiza; en tabla)
6. Hipotesis testables (H1, H2, ... cada una falsable con signo/magnitud)
7. Mapeo empirico (tabla: hipotesis -> estimando -> identificacion -> dato necesario)
8. Limitaciones y extensiones
Cierra con una critica de una linea: el supuesto que un referee atacaria primero."""


def load_api_key() -> str:
    import os
    key = os.environ.get("OPENAI_API_KEY")
    if key:
        return key.strip()
    env = Path(__file__).parent / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("OPENAI_API_KEY="):
                return line.split("=", 1)[1].strip()
    sys.exit("[error] No encuentro OPENAI_API_KEY (ni en el entorno ni en .env).")


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^\w\s-]", "", text.lower())
    return re.sub(r"[\s-]+", "_", text).strip("_")[:50] or "modelo"


def call_openai(question: str, model: str, effort: str, key: str) -> str:
    payload = {
        "model": model,
        "input": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Pregunta de investigacion:\n{question}"},
        ],
    }
    # Los modelos de razonamiento (gpt-5.x, o-series) aceptan el parametro reasoning.
    if effort and (model.startswith(("gpt-5", "o1", "o3", "o4"))):
        payload["reasoning"] = {"effort": effort}

    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=600) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        sys.exit(f"[error] HTTP {e.code}: {e.read().decode('utf-8', 'ignore')[:500]}")
    except urllib.error.URLError as e:
        sys.exit(f"[error] Red: {e.reason}")

    # Extrae el texto de la respuesta (Responses API).
    if data.get("output_text"):
        return data["output_text"]
    chunks = []
    for item in data.get("output", []):
        if item.get("type") == "message":
            for c in item.get("content", []):
                if c.get("type") == "output_text":
                    chunks.append(c.get("text", ""))
    if not chunks:
        sys.exit(f"[error] Respuesta sin texto. Crudo:\n{json.dumps(data, indent=2)[:800]}")
    return "\n".join(chunks)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("question", help="La pregunta de investigacion economica")
    ap.add_argument("--model", default="gpt-5.5", help="Modelo OpenAI (default: gpt-5.5)")
    ap.add_argument("--effort", default="high", choices=["low", "medium", "high"],
                    help="Esfuerzo de razonamiento (default: high)")
    args = ap.parse_args()

    key = load_api_key()
    print(f"[openai] modelo={args.model} effort={args.effort} — generando (puede tardar)...")
    text = call_openai(args.question, args.model, args.effort, key)

    out = Path(__file__).parent / "models" / f"{slugify(args.question)}_openai.md"
    out.parent.mkdir(exist_ok=True)
    header = f"# Modelo (OpenAI {args.model}): {args.question}\n\n"
    out.write_text(header + text + "\n", encoding="utf-8")
    print(f"[ok] Guardado en {out}\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
