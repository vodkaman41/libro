"""Experimento 4. El flujo básico completo (src/flujo.py): detector tipo ML Kit, alineación estándar,
extractor elegido en el formato del teléfono.

1) Verificación 1:1 con protocolo oficial (LFW y CFP-FP), y qué FAR/TAR dan los umbrales que trae la
   app hoy (0,84 y 0,70), para ubicar la configuración original.
2) Cuántas fotos de LFW pasan el filtro de pose y ojos de la app.
3) Identificación abierta con las reglas de la app (galería de 10 personas con 3 fotos fusionadas,
   50 extraños, margen 10 %), barriendo el umbral, sobre todo LFW con el filtro aplicado.
La elección del umbral y del margen se hace en el experimento 7.
Salida: resultados/04_pipeline_app.json y 04_pipeline_app_curvas.npz
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import numpy as np

import flujo
import metricas as m
from identificacion import UMBRALES_APP, simular
from recortes import recortar
from rutas import LFW, RESULTADOS
from verificacion import embeddings, evaluar

det = flujo.detector()
salida = {"flujo": flujo.NOMBRE, "verificacion": [], "identificacion": {}, "filtro_pose": {}}
curvas = {}

for protocolo in flujo.PROTOCOLOS:  # con ML Kit solo LFW (CFP-FP no se corrió en el teléfono)
    res, c = evaluar(protocolo, det, flujo.ETQ_DETECTOR, flujo.extractor(), flujo.ETQ_EXTRACTOR, flujo.METODO)
    for perfil, u in UMBRALES_APP.items():
        res[f"far_app_{perfil}"], res[f"tar_app_{perfil}"] = m.tasas_en_umbral(c["dist"], c["mismo"], u)
    salida["verificacion"].append(res)
    curvas.update({f"{protocolo}|{k}": v for k, v in c.items()})
    print(f"{protocolo:7s} exactitud={res['exactitud_10f']:.4f} TAR@FAR=1e-3={res['tar@far=0.001']:.4f} "
          f"sin_rostro={res['imagenes_sin_rostro']}", flush=True)

imagenes = sorted(LFW.glob("*/*.jpg"))
persona = np.array([p.parent.name for p in imagenes])
recortes, ok, extra = recortar(imagenes, det, f"LFWtodo_{flujo.ETQ_DETECTOR}", flujo.METODO)
emb = embeddings(recortes, flujo.extractor(), f"LFWtodo_{flujo.ETQ_DETECTOR}_{flujo.METODO}_{flujo.ETQ_EXTRACTOR}")
valido = ok & np.array([flujo.pasa_filtro(e) for e in extra])
salida["filtro_pose"] = {"imagenes": len(imagenes), "con_rostro": int(ok.sum()), "pasan_filtro": int(valido.sum())}
umbrales = np.round(np.arange(0.30, 1.01, 0.02), 2).tolist() + list(UMBRALES_APP.values())
salida["identificacion"] = simular(emb, persona, umbrales, valido=valido)
print("filtro", salida["filtro_pose"], "| 0.84 ->", salida["identificacion"][0.84], flush=True)

(RESULTADOS / "04_pipeline_app.json").write_text(json.dumps(salida, indent=2, ensure_ascii=False), encoding="utf-8")
np.savez_compressed(RESULTADOS / "04_pipeline_app_curvas.npz", **curvas)
