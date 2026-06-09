# Datos

Este repositorio **no incluye microdatos individuales** de la ENAHO. El extracto
`enaho_2024_slim.csv` (datos a nivel de persona) está en `.gitignore` y debe **regenerarse
localmente** desde la fuente oficial del INEI:

```bash
.venv/Scripts/python.exe analysis/prepare_enaho.py
```

El script lee el ENAHO 2024 limpio (ver la ruta `SRC` dentro de `prepare_enaho.py`) y construye el
extracto liviano con las columnas necesarias para el análisis de empleo juvenil. Descarga la ENAHO
2024 desde el portal de microdatos del INEI: <https://proyectos.inei.gob.pe/microdatos/>.

El panel sintético `enaho_rmv_panel.csv` (ilustrativo, para la extensión DiD) sí se versiona porque no
contiene datos reales; se regenera con `analysis/generate_panel.py`.
