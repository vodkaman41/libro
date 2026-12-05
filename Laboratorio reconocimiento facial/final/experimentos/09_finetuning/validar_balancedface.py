"""Experimento 9, paso 0. ¿Sirve el BUPT-Balancedface descargado para el ajuste fino?

Revisa el train.rec (formato MXNet RecordIO de InsightFace) sin instalar mxnet:
  1. Cuántos registros hay y si coinciden con train_balancedface.lst y con el archivo property.
  2. Si cada registro trae una imagen 112×112 legible y si su identidad coincide con la del .lst.
  3. Cuántas personas y fotos hay por grupo (0 caucásico, 1 indio, 2 asiático, 3 africano).
  4. Si la alineación es la misma plantilla ArcFace del laboratorio: se detectan los 5 puntos con
     SCRFD sobre una muestra y se mide la distancia a la plantilla.
  5. Si MobileFaceNet (sin ajustar) separa a la misma persona de personas distintas en la muestra,
     por grupo. Sirve de línea base y confirma que el orden de canales es el correcto.
Salida: resultados/09_validar_balancedface.json
"""
import json
import struct
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
import cv2
import numpy as np

from alineacion import PLANTILLA_ARCFACE
from detectores import SCRFD
from extractores import mobilefacenet
from recortes import detectar_con_borde
from rutas import FINAL, RESULTADOS

REC = FINAL / "ajuste_fino" / "datos" / "balancedface"
LST = REC / "train_balancedface.lst"
GRUPOS = {0: "Caucásico", 1: "Indio", 2: "Asiático", 3: "Africano"}
MAGIA = 0xCED7230A


class LectorRec:
    """Lector mínimo de MXNet RecordIO indexado (train.idx + train.rec)."""

    def __init__(self, carpeta):
        self.pos = {}
        for linea in open(carpeta / "train.idx"):
            k, v = linea.split("\t")
            self.pos[int(k)] = int(v)
        self.f = open(carpeta / "train.rec", "rb")

    def leer(self, clave):
        self.f.seek(self.pos[clave])
        magia, lrec = struct.unpack("<II", self.f.read(8))
        assert magia == MAGIA, f"registro {clave}: magia {magia:#x}"
        datos = self.f.read(lrec & ((1 << 29) - 1))
        bandera, etiqueta, id1, id2 = struct.unpack("<IfQQ", datos[:24])
        datos = datos[24:]
        if bandera > 0:  # etiqueta con varios valores
            etiqueta = np.frombuffer(datos[:4 * bandera], np.float32)
            datos = datos[4 * bandera:]
        return bandera, etiqueta, datos


def main():
    rng = np.random.default_rng(0)
    rep = {}

    # 1. Conteos
    lst = [l.rstrip("\n").split("\t") for l in open(LST, encoding="utf-8")]
    id_lst = np.array([int(x[1]) for x in lst])
    grupo_lst = np.array([int(x[2]) for x in lst])
    rec = LectorRec(REC)
    _, cab, _ = rec.leer(0)  # registro 0 = cabecera de InsightFace: [primer índice, fin de imágenes]
    n_imgs = int(cab[0]) - 1
    prop = (REC / "property").read_text().strip()
    rep["conteos"] = {"lineas_lst": len(lst), "registros_idx": len(rec.pos),
                      "imagenes_segun_cabecera": n_imgs, "property": prop,
                      "personas_lst": int(len(np.unique(id_lst)))}

    # 3. Por grupo
    por_grupo = {}
    for g, nombre in GRUPOS.items():
        m = grupo_lst == g
        fotos_por_persona = np.bincount(id_lst[m])[np.unique(id_lst[m])]
        por_grupo[nombre] = {"personas": int(len(np.unique(id_lst[m]))), "fotos": int(m.sum()),
                             "fotos_por_persona_mediana": float(np.median(fotos_por_persona))}
    grupos_por_id = {i: set() for i in np.unique(id_lst)}
    for i, g in zip(id_lst, grupo_lst):
        grupos_por_id[i].add(g)
    por_grupo["personas_con_mas_de_un_grupo"] = sum(len(s) > 1 for s in grupos_por_id.values())
    rep["por_grupo"] = por_grupo

    # 2. Muestra: 40 personas por grupo, 4 fotos cada una
    muestra = []
    for g in GRUPOS:
        ids = rng.choice(np.unique(id_lst[grupo_lst == g]), 40, replace=False)
        for pid in ids:
            filas = np.flatnonzero(id_lst == pid)
            muestra += [(int(f), int(pid), g) for f in rng.choice(filas, min(4, len(filas)), replace=False)]
    imgs, malas, distinto_id, tamanos = [], 0, 0, Counter()
    for fila, pid, g in muestra:
        _, etq, jpg = rec.leer(fila + 1)  # el registro k corresponde a la línea k-1 del .lst
        img = cv2.imdecode(np.frombuffer(jpg, np.uint8), cv2.IMREAD_COLOR)
        if img is None:
            malas += 1
            img = np.zeros((112, 112, 3), np.uint8)
        tamanos[str(img.shape[:2])] += 1
        distinto_id += int(round(float(np.atleast_1d(etq)[0]))) != pid
        imgs.append(img)
    imgs = np.stack(imgs)
    rep["muestra"] = {"imagenes": len(muestra), "ilegibles": malas, "tamanos": dict(tamanos),
                      "identidad_distinta_al_lst": distinto_id}

    # 4. Alineación: puntos de SCRFD frente a la plantilla
    det = SCRFD()
    errores, sin_rostro = {n: [] for n in GRUPOS.values()}, 0
    for img, (_, _, g) in zip(imgs, muestra):
        d = detectar_con_borde(img, det)
        if d is None:
            sin_rostro += 1
            continue
        errores[GRUPOS[g]].append(float(np.linalg.norm(d.puntos5 - PLANTILLA_ARCFACE, axis=1).mean()))
    rep["alineacion_px"] = {"sin_rostro": sin_rostro, **{
        n: {"mediana": round(float(np.median(e)), 2), "p95": round(float(np.percentile(e, 95)), 2),
            "mas_de_5px": int((np.array(e) > 5).sum()), "n": len(e)} for n, e in errores.items() if e}}

    # 5. MobileFaceNet sin ajustar: similitud coseno misma persona / personas distintas
    sim = {}
    for rgb in (True, False):
        emb = mobilefacenet(rgb=rgb)(imgs)
        s = emb @ emb.T
        pid = np.array([m[1] for m in muestra])
        grp = np.array([m[2] for m in muestra])
        tri = np.triu(np.ones_like(s, bool), 1)
        res = {}
        for g, nombre in GRUPOS.items():
            en_g = (grp[:, None] == g) & (grp[None, :] == g) & tri
            mismo = en_g & (pid[:, None] == pid[None, :])
            otro = en_g & (pid[:, None] != pid[None, :])
            res[nombre] = {"misma_persona": round(float(s[mismo].mean()), 3),
                           "personas_distintas": round(float(s[otro].mean()), 3),
                           "misma_bajo_0.3": round(float((s[mismo] < 0.3).mean()), 3)}
        sim["RGB" if rgb else "BGR"] = res
    rep["similitud_mobilefacenet"] = sim

    salida = RESULTADOS / "09_validar_balancedface.json"
    salida.write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")
    cv2.imwrite(str(RESULTADOS / "09_muestra_balancedface.jpg"),
                np.vstack([np.hstack(imgs[i * 16:(i + 1) * 16]) for i in range(0, len(imgs) // 16, 10)]))
    print(json.dumps(rep, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
