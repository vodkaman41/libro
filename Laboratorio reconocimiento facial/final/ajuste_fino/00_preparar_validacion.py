"""Paso 0. SE CORRE EN EL PC DEL LABORATORIO (con el .venv de final/), no en el de entrenamiento.

Empaqueta los recortes ya alineados de LFW y CFP-FP (SCRFD + alineación estándar, los mismos de
los experimentos 2 y 4) con sus pares oficiales en datos/validacion.npz, para que el PC de
entrenamiento pueda vigilar que el modelo no empeore sin tener las bases ni el detector.
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "src"))  # src/ del laboratorio
import numpy as np

from datos import PROTOCOLOS
from detectores import SCRFD
from recortes import recortar


def main():
    salida = {}
    det = SCRFD()
    for nombre in ("LFW", "CFP-FP"):
        imagenes, pares = PROTOCOLOS[nombre]()
        recortes, ok, _ = recortar(imagenes, det, f"{nombre}_scrfd")  # usa la caché si existe
        clave = nombre.replace("-", "")
        salida[f"{clave}_recortes"] = recortes
        salida[f"{clave}_a"] = pares["a"].to_numpy()
        salida[f"{clave}_b"] = pares["b"].to_numpy()
        salida[f"{clave}_mismo"] = pares["mismo"].to_numpy()
        print(nombre, recortes.shape, "pares", len(pares), "sin rostro", int((~ok).sum()))
    np.savez_compressed(AQUI / "datos" / "validacion.npz", **salida)


if __name__ == "__main__":
    main()
