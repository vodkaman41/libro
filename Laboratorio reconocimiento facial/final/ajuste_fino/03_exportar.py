"""Paso 3. Elige la época y la exporta a ONNX con la misma entrada que el modelo original.

Regla para elegir la época (fijada ANTES de entrenar, para no acomodarla a los resultados):
  1. Descartar las épocas que empeoran el desempeño general frente a la época 0 (original):
     exactitud en LFW más de 0,3 puntos abajo, o TAR a FAR 0,1 % en CFP-FP más de 1 punto abajo.
  2. Entre las que quedan, la de mayor TAR del peor grupo en las personas apartadas, con el umbral
     que deja a los cuatro grupos con FAR <= 0,1 % (misma lógica que la calibración del laboratorio).
  3. Si ninguna época supera a la 0, se reporta así y se exporta igual la mejor para documentarlo.
Se puede forzar otra época con --epoca N.

Salida: salidas/mobilefacenet_ajustado.onnx y salidas/eleccion.json
"""
import argparse
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI / "src"))
import numpy as np
import onnxruntime as ort
import torch

from rec import preparar


def elegir(registro):
    e0 = registro["epocas"][0]
    candidatas = []
    for e in registro["epocas"][1:]:
        ok = (e["LFW"]["exactitud"] >= e0["LFW"]["exactitud"] - 0.003 and
              e["CFPFP"]["tar@far=0.001"] >= e0["CFPFP"]["tar@far=0.001"] - 0.01)
        candidatas.append((ok, e["Balancedface_apartadas"]["tar_peor_seguro"], e["epoca"]))
    validas = [c for c in candidatas if c[0]] or candidatas
    _, tar, epoca = max(validas, key=lambda c: c[1])
    return epoca, {"cumple_regla_general": bool([c for c in candidatas if c[0]]),
                   "tar_peor_seguro_original": e0["Balancedface_apartadas"]["tar_peor_seguro"],
                   "tar_peor_seguro_elegida": tar, "mejora_sobre_original": tar > e0["Balancedface_apartadas"]["tar_peor_seguro"]}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--salidas", default=str(AQUI / "salidas"))
    p.add_argument("--epoca", type=int, default=0, help="forzar una época (0 = aplicar la regla)")
    args = p.parse_args()
    salidas = Path(args.salidas)

    registro = json.loads((salidas / "registro.json").read_text(encoding="utf-8"))
    if args.epoca:
        epoca, detalle = args.epoca, {"forzada": True}
    else:
        epoca, detalle = elegir(registro)
    print("época elegida:", epoca, detalle)

    modelo = torch.load(salidas / "mobilefacenet_original.pt", weights_only=False)
    modelo.load_state_dict(torch.load(salidas / f"epoca_{epoca:02d}.pt", map_location="cpu"))
    modelo.eval()

    destino = salidas / "mobilefacenet_ajustado.onnx"
    x = torch.zeros(1, 3, 112, 112)
    torch.onnx.export(modelo, x, str(destino), input_names=["input.1"], output_names=["embedding"],
                      dynamic_axes={"input.1": {0: "lote"}, "embedding": {0: "lote"}}, opset_version=13,
                      dynamo=False)

    # Verificación: el ONNX exportado da lo mismo que PyTorch
    v = np.load(AQUI / "datos" / "validacion.npz")
    xs = preparar(v["LFW_recortes"][:256])
    with torch.no_grad():
        ref = modelo(torch.from_numpy(xs)).numpy()
    s = ort.InferenceSession(str(destino), providers=["CPUExecutionProvider"])
    sal = s.run(None, {"input.1": xs})[0]
    l2 = lambda e: e / np.linalg.norm(e, axis=1, keepdims=True)
    sim = float((l2(ref) * l2(sal)).sum(1).min())
    print(f"similitud mínima PyTorch vs ONNX exportado: {sim:.6f}")
    if sim < 0.9999:
        sys.exit("El ONNX exportado no coincide con PyTorch.")

    eleccion = {"epoca": epoca, **detalle, "similitud_exportacion": sim,
                "metricas": registro["epocas"][epoca], "original": registro["epocas"][0]}
    (salidas / "eleccion.json").write_text(json.dumps(eleccion, indent=2, ensure_ascii=False), encoding="utf-8")
    print("Guardado", destino.name, "y eleccion.json")


if __name__ == "__main__":
    main()
