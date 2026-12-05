"""Evaluación oficial de WIDER FACE (validación) en Python.

Port de eval_tools/evaluation.m (Yang et al. 2016), igual al que usan RetinaFace y SCRFD:
puntajes normalizados a [0, 1] entre todas las predicciones, IoU >= 0,5, las caras que no
pertenecen a la dificultad evaluada se ignoran, AP por la fórmula de VOC.
"""
import numpy as np
from scipy.io import loadmat

from rutas import WIDER

GT = WIDER / "eval_tools_descarga" / "eval_tools" / "ground_truth"
TOLERANCIA_TAMANO = 0.8
IMAGENES = WIDER / "WIDER_val" / "WIDER_val" / "images"


def cargar():
    """Lista de (ruta, cajas_gt xyxy, {dificultad: índices que cuentan})."""
    base = loadmat(GT / "wider_face_val.mat")
    dif = {d: loadmat(GT / f"wider_{d}_val.mat")["gt_list"] for d in ("easy", "medium", "hard")}
    salida = []
    for e, evento in enumerate(base["event_list"]):
        for i, archivo in enumerate(base["file_list"][e][0]):
            nombre = archivo[0][0]
            cajas = base["face_bbx_list"][e][0][i][0].astype(float)
            cajas[:, 2:] += cajas[:, :2]
            claves = {d: dif[d][e][0][i][0].reshape(-1) - 1 for d in dif}
            salida.append((IMAGENES / evento[0][0] / f"{nombre}.jpg", cajas, claves))
    return salida


def _iou(caja, cajas):
    x1 = np.maximum(caja[0], cajas[:, 0]); y1 = np.maximum(caja[1], cajas[:, 1])
    x2 = np.minimum(caja[2], cajas[:, 2]); y2 = np.minimum(caja[3], cajas[:, 3])
    inter = np.clip(x2 - x1 + 1, 0, None) * np.clip(y2 - y1 + 1, 0, None)
    area = lambda c: (c[..., 2] - c[..., 0] + 1) * (c[..., 3] - c[..., 1] + 1)
    return inter / (area(caja) + area(cajas) - inter)


def _imagen(pred, gt, cuenta, umbral_iou=0.5):
    recall = np.zeros(len(gt))
    prop = np.ones(len(pred))
    acumulado = np.zeros(len(pred))
    for h in range(len(pred)):
        if len(gt):
            iou = _iou(pred[h, :4], gt)
            j = int(iou.argmax())
            if iou[j] >= umbral_iou:
                if not cuenta[j]:
                    recall[j], prop[h] = -1, 0
                elif recall[j] == 0:
                    recall[j] = 1
        acumulado[h] = (recall == 1).sum()
    return prop, acumulado


def pr_en_umbral(predicciones, datos, umbral, fraccion_min=None, anchos=None, dificultad="hard", umbral_iou=0.5):
    """Precisión, recall y F1 con las detecciones de puntaje >= umbral (el umbral de trabajo del
    detector, sin normalizar). Mismas reglas que ap(): IoU >= 0,5, cada rostro cuenta una vez, y las
    detecciones sobre rostros ignorados (fuera de la dificultad o más pequeños que fraccion_min) no
    cuentan como acierto ni como error."""
    vp = fp = total = 0
    for k, (p, (_, gt, claves)) in enumerate(zip(predicciones, datos)):
        cuenta = np.zeros(len(gt), bool)
        cuenta[claves[dificultad]] = True
        if fraccion_min is not None:
            cuenta &= (gt[:, 2] - gt[:, 0]) >= fraccion_min * anchos[k]
        total += cuenta.sum()
        p = p[p[:, 4] >= umbral] if len(p) else p
        if fraccion_min is not None and len(p):
            # Como setMinFaceSize de ML Kit: se descartan las detecciones más pequeñas que el mínimo.
            # Tolerancia de 0,8 porque la caja del detector puede salir algo menor que la anotada.
            p = p[(p[:, 2] - p[:, 0]) >= TOLERANCIA_TAMANO * fraccion_min * anchos[k]]
        if not len(p):
            continue
        p = p[np.argsort(-p[:, 4])]
        usado = np.zeros(len(gt), bool)
        for h in range(len(p)):
            if len(gt):
                iou = _iou(p[h, :4], gt)
                j = int(iou.argmax())
                if iou[j] >= umbral_iou:
                    if not cuenta[j]:
                        continue  # cae sobre un rostro ignorado
                    if not usado[j]:
                        usado[j] = True; vp += 1
                        continue
            fp += 1
    precision = vp / max(vp + fp, 1); recall = vp / max(total, 1)
    f1 = 2 * precision * recall / max(precision + recall, 1e-12)
    return {"precision": precision, "recall": recall, "f1": f1, "rostros": int(total), "detecciones_validas": int(vp + fp)}


def ap(predicciones, datos, dificultad, n_umbrales=1000, fraccion_min=None, anchos=None):
    """predicciones: lista alineada con datos, cada una un array (n, 5) con x1, y1, x2, y2, puntaje.

    fraccion_min y anchos (ancho de cada imagen): si se dan, solo cuentan los rostros cuyo ancho es al
    menos esa fracción del ancho de la foto; los demás se ignoran (como hace la app con
    setMinFaceSize de ML Kit). Se usa con dificultad="hard", que incluye todos los rostros válidos.
    """
    todos = np.concatenate([p[:, 4] for p in predicciones if len(p)]) if any(len(p) for p in predicciones) else np.zeros(1)
    lo, hi = todos.min(), todos.max()
    pr = np.zeros((n_umbrales, 2))
    total_caras = 0
    for k, (p, (_, gt, claves)) in enumerate(zip(predicciones, datos)):
        cuenta = np.zeros(len(gt), bool)
        cuenta[claves[dificultad]] = True
        if fraccion_min is not None:
            cuenta &= (gt[:, 2] - gt[:, 0]) >= fraccion_min * anchos[k]
            if len(p):
                p = p[(p[:, 2] - p[:, 0]) >= TOLERANCIA_TAMANO * fraccion_min * anchos[k]]
        total_caras += cuenta.sum()
        if not len(p) or not len(gt):
            continue
        p = p[np.argsort(-p[:, 4])].copy()
        p[:, 4] = (p[:, 4] - lo) / (hi - lo + 1e-12)
        prop, acumulado = _imagen(p, gt, cuenta)
        for t in range(n_umbrales):
            u = 1 - (t + 1) / n_umbrales
            idx = np.where(p[:, 4] >= u)[0]
            if len(idx):
                k = idx[-1]
                pr[t, 0] += prop[:k + 1].sum()
                pr[t, 1] += acumulado[k]
    precision = pr[:, 1] / np.maximum(pr[:, 0], 1)
    recall = pr[:, 1] / max(total_caras, 1)
    mrec = np.concatenate([[0], recall, [1]]); mpre = np.concatenate([[0], precision, [0]])
    for i in range(len(mpre) - 2, -1, -1):
        mpre[i] = max(mpre[i], mpre[i + 1])
    i = np.where(mrec[1:] != mrec[:-1])[0]
    return float(np.sum((mrec[i + 1] - mrec[i]) * mpre[i + 1])), precision, recall
