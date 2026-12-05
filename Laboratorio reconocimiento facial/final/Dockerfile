# Entorno reproducible del laboratorio. Mismas versiones que requirements.txt.
#
#   docker build -t lab-facial .
#   docker run --rm -v "<ruta>/04_datasets:/datasets:ro" -v "${PWD}:/final" lab-facial \
#       python -I experimentos/01_deteccion/correr.py
#
# src/rutas.py busca los datasets en ../04_datasets; dentro del contenedor esa ruta se reemplaza
# con la variable DATASETS.
FROM python:3.11-slim

RUN apt-get update && apt-get install -y --no-install-recommends libgl1 libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /final
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

ENV DATASETS=/datasets PYTHONIOENCODING=utf-8 TF_CPP_MIN_LOG_LEVEL=3 GLOG_minloglevel=2
