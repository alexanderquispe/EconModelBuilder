#!/usr/bin/env python
"""Compila un modelo LaTeX a PDF con pdflatex (MiKTeX o TeX Live).

Uso:
    py compile.py models/mi_modelo.tex

Corre pdflatex dos veces (para resolver referencias) y limpia archivos auxiliares.
"""
import subprocess
import sys
from pathlib import Path


def compile_tex(tex_path: Path) -> int:
    if not tex_path.exists():
        print(f"[error] No existe: {tex_path}")
        return 1
    if tex_path.suffix != ".tex":
        print(f"[error] Se esperaba un archivo .tex, recibido: {tex_path.suffix}")
        return 1

    workdir = tex_path.parent
    # pdflatex dos veces para resolver referencias cruzadas
    for run in (1, 2):
        print(f"[pdflatex] pasada {run}/2 ...")
        proc = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", tex_path.name],
            cwd=workdir,
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            print("[error] pdflatex falló. Últimas líneas del log:")
            print("\n".join(proc.stdout.splitlines()[-25:]))
            return proc.returncode

    pdf = tex_path.with_suffix(".pdf")
    print(f"[ok] PDF generado: {pdf}")

    # Limpieza de auxiliares
    for ext in (".aux", ".log", ".out", ".toc"):
        aux = tex_path.with_suffix(ext)
        if aux.exists():
            aux.unlink()
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(compile_tex(Path(sys.argv[1])))
