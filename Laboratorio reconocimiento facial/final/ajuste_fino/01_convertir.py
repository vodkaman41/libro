"""Paso 1. Convierte el ONNX de MobileFaceNet a PyTorch y verifica que da los mismos embeddings.

Compara, sobre los recortes de LFW de datos/validacion.npz, el embedding de onnxruntime con el del
modelo convertido. Si la similitud mínima baja de 0,9999 el script se detiene: no tiene sentido
ajustar un modelo que ya no es el original.
Salida: salidas/mobilefacenet_original.pt
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI / "src"))
import numpy as np
import onnxruntime as ort
import torch

from modelo import cargar_onnx
from rec import preparar

ONNX = AQUI / "modelos" / "mobilefacenet_w600k_mbf.onnx"


def main():
    v = np.load(AQUI / "datos" / "validacion.npz")
    x = preparar(v["LFW_recortes"][:512])

    sesion = ort.InferenceSession(str(ONNX), providers=["CPUExecutionProvider"])
    ref = sesion.run(None, {sesion.get_inputs()[0].name: x})[0]

    modelo = cargar_onnx(ONNX).eval()
    with torch.no_grad():
        nuevo = modelo(torch.from_numpy(x)).numpy()

    l2 = lambda e: e / np.linalg.norm(e, axis=1, keepdims=True)
    sim = (l2(ref) * l2(nuevo)).sum(1)
    print(f"similitud ONNX vs PyTorch: mínima {sim.min():.6f}, media {sim.mean():.6f}")
    print(f"parámetros: {sum(p.numel() for p in modelo.parameters()):,}")
    if sim.min() < 0.9999:
        sys.exit("La conversión no reproduce el modelo original. No seguir.")
    (AQUI / "salidas").mkdir(exist_ok=True)
    torch.save(modelo, AQUI / "salidas" / "mobilefacenet_original.pt")
    print("Guardado salidas/mobilefacenet_original.pt")


if __name__ == "__main__":
    main()
