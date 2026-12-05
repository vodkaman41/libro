"""Alineación a 112×112 con la plantilla ArcFace de 5 puntos.

Dos métodos:
  - "estandar": similitud por mínimos cuadrados con los 5 puntos (Umeyama 1991), igual que
    insightface.utils.face_align.norm_crop. Es la alineación del flujo básico y la que usan los
    autores de los extractores. Se usa en todos los experimentos de selección y calibración.
  - "app": réplica de android/.../FaceAligner.kt, cv2.estimateAffinePartial2D con su valor por
    defecto (RANSAC con umbral de 3 píxeles) y la plantilla redondeada de la app. Con rostros de
    perfil RANSAC descarta puntos y tuerce el recorte. Solo se usa para medir ese efecto (exp. 3).
"""
import cv2
import numpy as np

# Orden: ojo izquierdo en la imagen, ojo derecho, nariz, comisura izquierda, comisura derecha.
PLANTILLA_ARCFACE = np.array(
    [[38.2946, 51.6963], [73.5318, 51.5014], [56.0252, 71.7366],
     [41.5493, 92.3655], [70.7299, 92.2041]], dtype=np.float32)

# La app usa la versión redondeada (FaceAligner.kt).
PLANTILLA_APP = np.array(
    [[38.29, 51.69], [73.53, 51.69], [56.02, 71.73],
     [41.54, 92.35], [70.72, 92.35]], dtype=np.float32)

LADO = 112


def similitud_minimos_cuadrados(src: np.ndarray, dst: np.ndarray) -> np.ndarray:
    """Matriz 2×3 de la similitud (rotación, escala uniforme y traslación) que mejor lleva src a dst
    por mínimos cuadrados, usando todos los puntos (Umeyama 1991)."""
    src, dst = np.asarray(src, np.float64), np.asarray(dst, np.float64)
    mu_s, mu_d = src.mean(0), dst.mean(0)
    s, d = src - mu_s, dst - mu_d
    U, S, Vt = np.linalg.svd(d.T @ s / len(src))
    D = np.eye(2)
    if np.linalg.det(U) * np.linalg.det(Vt) < 0:
        D[1, 1] = -1
    R = U @ D @ Vt
    c = (S * np.diag(D)).sum() / s.var(0).sum()
    return np.hstack([c * R, (mu_d - c * R @ mu_s)[:, None]])


def alinear(imagen_bgr: np.ndarray, puntos5: np.ndarray, metodo: str = "estandar") -> np.ndarray | None:
    if metodo == "estandar":
        m = similitud_minimos_cuadrados(puntos5, PLANTILLA_ARCFACE)
    else:
        m, _ = cv2.estimateAffinePartial2D(np.asarray(puntos5, np.float32), PLANTILLA_APP)
        if m is None:
            return None
    return cv2.warpAffine(imagen_bgr, m, (LADO, LADO), borderValue=0)
