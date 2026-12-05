"""Rutas únicas del laboratorio. Todo script importa de aquí, nunca escribe rutas a mano."""
import os
from pathlib import Path

FINAL = Path(__file__).resolve().parents[1]
LAB = FINAL.parent
# En Docker los datasets se montan aparte (variable DATASETS, ver Dockerfile).
DATASETS = Path(os.environ.get("DATASETS", LAB / "04_datasets"))
MODELOS = FINAL / "modelos"
RESULTADOS = FINAL / "resultados"
FIGURAS = FINAL / "figuras"
CACHE = FINAL / ".cache"
# Libro LaTeX: figuras_libro.py y tablas_libro.py copian ahí lo que va al libro (prefijo "lab-").
LIBRO = LAB.parent / "libro"

LFW = DATASETS / "lfw" / "lfw"
LFW_PAIRS = LFW / "pairs.txt"
LFW_ATRIBUTOS = DATASETS / "lfw_attributes" / "lfw_attributes.txt"
CFP = DATASETS / "cfp_fp"
WIDER = DATASETS / "wider_face"
FAIRFACE = DATASETS / "fairface"

for _d in (RESULTADOS, FIGURAS, CACHE):
    _d.mkdir(exist_ok=True)
