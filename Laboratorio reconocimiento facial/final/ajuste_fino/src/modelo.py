"""MobileFaceNet (w600k_mbf de InsightFace) en PyTorch y cabeza ArcFace.

InsightFace solo publica este modelo en ONNX. onnx2torch lo convierte a un módulo de PyTorch con
los mismos pesos. En ese ONNX las BatchNorm de las convoluciones ya vienen fusionadas en los pesos,
así que la red queda como Conv + PReLU y solo conserva la BatchNorm final del embedding. Por eso
el modelo se deja siempre en modo eval() (la BatchNorm final usa sus estadísticas guardadas) y
los gradientes pasan igual.
"""
import math

import torch
import torch.nn as nn
import torch.nn.functional as F


def cargar_onnx(ruta) -> nn.Module:
    import onnx
    from onnx2torch import convert
    # Se pasa el modelo cargado y no la ruta: con la ruta, onnx2torch crea un temporal que en
    # Windows no se puede reabrir (PermissionError).
    return convert(onnx.load(str(ruta)))


def capas_con_pesos(modelo: nn.Module):
    """Módulos con parámetros en el orden del grafo (de la entrada a la salida)."""
    return [(n, m) for n, m in modelo.named_modules() if any(True for _ in m.parameters(recurse=False))]


def congelar(modelo: nn.Module, descongelar: int):
    """Deja entrenables solo las últimas `descongelar` capas con pesos (contando PReLU, Linear y
    la BatchNorm final). descongelar <= 0 entrena toda la red."""
    capas = capas_con_pesos(modelo)
    entrenables = capas if descongelar <= 0 else capas[-descongelar:]
    for p in modelo.parameters():
        p.requires_grad = False
    for _, m in entrenables:
        for p in m.parameters(recurse=False):
            p.requires_grad = True
    return [n for n, _ in entrenables]


class ArcFace(nn.Module):
    """Cabeza ArcFace (Deng et al. 2019): logit = s·cos(θ + m) para la clase correcta y s·cos(θ)
    para las demás. Se descarta al terminar, solo sirve para entrenar."""

    def __init__(self, dim, clases, s=64.0, m=0.5):
        super().__init__()
        self.s, self.m = s, m
        self.peso = nn.Parameter(torch.randn(clases, dim) * 0.01)

    def forward(self, emb, etiqueta):
        cos = F.linear(F.normalize(emb), F.normalize(self.peso)).clamp(-1 + 1e-7, 1 - 1e-7)
        theta = torch.acos(cos.gather(1, etiqueta[:, None]))
        objetivo = torch.cos(theta + self.m)
        # Si θ + m pasa de π el coseno deja de ser decreciente; se usa la corrección de InsightFace.
        objetivo = torch.where(theta + self.m < math.pi, objetivo, cos.gather(1, etiqueta[:, None]) - self.m * math.sin(self.m))
        logits = cos.scatter(1, etiqueta[:, None], objetivo.to(cos.dtype))
        return self.s * logits
