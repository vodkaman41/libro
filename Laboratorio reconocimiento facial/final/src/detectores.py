"""Detectores faciales con una salida común.

Cada detector recibe una imagen BGR y devuelve una lista de Deteccion con la caja en píxeles
(x1, y1, x2, y2), un puntaje y, si el detector los da, 5 puntos en el orden de la plantilla
ArcFace (ojo izq. en la imagen, ojo der., nariz, comisura izq., comisura der.).
"""
from dataclasses import dataclass, field
from pathlib import Path

import cv2
import numpy as np
import onnxruntime as ort

from rutas import MODELOS


@dataclass
class Deteccion:
    caja: np.ndarray
    puntaje: float
    puntos5: np.ndarray | None = None
    extra: dict = field(default_factory=dict)


def _nms(cajas, puntajes, umbral=0.4):
    idx = cv2.dnn.NMSBoxes(
        [[float(x1), float(y1), float(x2 - x1), float(y2 - y1)] for x1, y1, x2, y2 in cajas],
        puntajes.tolist(), 0.0, umbral)
    return np.array(idx).reshape(-1)


class SCRFD:
    """SCRFD-500M con puntos (det_500m de InsightFace buffalo_sc). Decodificación propia,
    equivalente a insightface/model_zoo/scrfd.py, para no depender del paquete insightface."""
    nombre = "SCRFD-500M"

    def __init__(self, umbral=0.5, tam=640):
        self.umbral, self.tam = umbral, tam
        self.s = ort.InferenceSession(str(MODELOS / "scrfd_500m.onnx"), providers=["CPUExecutionProvider"])
        self.ent = self.s.get_inputs()[0].name
        self.pasos = [8, 16, 32]

    def __call__(self, img):
        h, w = img.shape[:2]
        esc = self.tam / max(h, w)
        nh, nw = int(round(h * esc)), int(round(w * esc))
        lienzo = np.zeros((self.tam, self.tam, 3), np.uint8)
        lienzo[:nh, :nw] = cv2.resize(img, (nw, nh))
        blob = cv2.dnn.blobFromImage(lienzo, 1 / 128, (self.tam, self.tam), (127.5,) * 3, swapRB=True)
        sal = self.s.run(None, {self.ent: blob})
        cajas, puntajes, puntos = [], [], []
        for i, paso in enumerate(self.pasos):
            p, d, k = sal[i].reshape(-1), sal[i + 3] * paso, sal[i + 6] * paso
            g = self.tam // paso
            cy, cx = np.mgrid[:g, :g]
            centros = np.repeat(np.stack([cx, cy], -1).reshape(-1, 2) * paso, 2, axis=0).astype(np.float32)
            d, k = d.reshape(-1, 4), k.reshape(-1, 10)
            sel = p >= self.umbral
            c = centros[sel]
            cajas.append(np.hstack([c - d[sel, :2], c + d[sel, 2:]]))
            puntos.append((np.tile(c, 5) + k[sel]).reshape(-1, 5, 2))
            puntajes.append(p[sel])
        cajas, puntajes, puntos = np.vstack(cajas) / esc, np.concatenate(puntajes), np.vstack(puntos) / esc
        if len(puntajes) == 0:
            return []
        return [Deteccion(cajas[i], float(puntajes[i]), puntos[i]) for i in _nms(cajas, puntajes)]


class Haar:
    nombre = "Haar Cascade"

    def __init__(self):
        self.c = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

    def __call__(self, img):
        gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        cajas, _, pesos = self.c.detectMultiScale3(gris, 1.1, 5, minSize=(20, 20), outputRejectLevels=True)
        return [Deteccion(np.array([x, y, x + w, y + h], float), float(p)) for (x, y, w, h), p in
                zip(cajas, np.ravel(pesos))]


def _mp_imagen(img):
    import mediapipe as mp
    return mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(img[..., ::-1]))


class BlazeFace:
    """MediaPipe Face Detector. Da 6 puntos: ojos, punta de nariz, centro de boca, tragos.
    No da comisuras, así que no se puede alinear con la plantilla de 5 puntos."""

    def __init__(self, variante="short_range", umbral=0.5):
        self.nombre = f"BlazeFace {variante.replace('_', '-')}"
        if variante == "full_range":
            # La API Tasks (FaceDetector) trae las anclas fijas de short-range y falla con
            # blaze_face_full_range.tflite. La API clásica con model_selection=1 usa full-range.
            import mediapipe as mp
            self.legado = mp.solutions.face_detection.FaceDetection(model_selection=1, min_detection_confidence=umbral)
            return
        from mediapipe.tasks.python import BaseOptions, vision
        self.legado = None
        opc = vision.FaceDetectorOptions(
            base_options=BaseOptions(model_asset_buffer=(MODELOS / f"blaze_face_{variante}.tflite").read_bytes()),
            min_detection_confidence=umbral)
        self.d = vision.FaceDetector.create_from_options(opc)

    def __call__(self, img):
        if self.legado is not None:
            h, w = img.shape[:2]
            res = self.legado.process(np.ascontiguousarray(img[..., ::-1]))
            out = []
            for det in res.detections or []:
                b = det.location_data.relative_bounding_box
                x1, y1 = b.xmin * w, b.ymin * h
                out.append(Deteccion(np.array([x1, y1, x1 + b.width * w, y1 + b.height * h], float), float(det.score[0])))
            return out
        res = self.d.detect(_mp_imagen(img))
        out = []
        for det in res.detections:
            b = det.bounding_box
            out.append(Deteccion(np.array([b.origin_x, b.origin_y, b.origin_x + b.width, b.origin_y + b.height], float),
                                 float(det.categories[0].score)))
        return out


# Índices de la malla de 478 puntos de Face Landmarker.
# Ojos: centro del iris (468 y 473). Comisuras: 61 y 291.
# Nariz: 1 = punta (lo que espera la plantilla ArcFace), 2 = base (lo que entrega ML Kit, NOSE_BASE).
_IRIS_A, _IRIS_B, _BOCA_A, _BOCA_B = 468, 473, 61, 291
NARIZ_PUNTA, NARIZ_BASE = 1, 2


class FaceLandmarker:
    """MediaPipe Face Landmarker (BlazeFace short-range + FaceMesh-V2 + blendshapes).
    Sustituto de ML Kit en el PC: entrega los mismos 5 puntos, la pose y la apertura de ojos."""

    def __init__(self, nariz=NARIZ_BASE, max_rostros=1, umbral=0.5):
        from mediapipe.tasks.python import BaseOptions, vision
        self.nombre = "Face Landmarker"
        self.nariz = nariz
        opc = vision.FaceLandmarkerOptions(
            # Se pasan bytes y no la ruta: si antes se creó un detector de la API clásica
            # (full-range), MediaPipe en Windows deja de reconocer rutas absolutas.
            base_options=BaseOptions(model_asset_buffer=(MODELOS / "face_landmarker.task").read_bytes()),
            num_faces=max_rostros, min_face_detection_confidence=umbral,
            output_face_blendshapes=True, output_facial_transformation_matrixes=True)
        self.d = vision.FaceLandmarker.create_from_options(opc)

    def __call__(self, img):
        h, w = img.shape[:2]
        res = self.d.detect(_mp_imagen(img))
        out = []
        for i, lm in enumerate(res.face_landmarks):
            p = np.array([[q.x * w, q.y * h] for q in lm], np.float32)
            ojos = sorted([p[_IRIS_A], p[_IRIS_B]], key=lambda q: q[0])
            boca = sorted([p[_BOCA_A], p[_BOCA_B]], key=lambda q: q[0])
            puntos5 = np.array([ojos[0], ojos[1], p[self.nariz], boca[0], boca[1]], np.float32)
            caja = np.array([*p.min(0), *p.max(0)], float)
            bs = {c.category_name: c.score for c in res.face_blendshapes[i]}
            extra = {"pose": _pose(np.array(res.facial_transformation_matrixes[i])),
                     "parpadeo": (bs.get("eyeBlinkLeft", 0.0), bs.get("eyeBlinkRight", 0.0))}
            out.append(Deteccion(caja, 1.0, puntos5, extra))
        return out


class MLKit:
    """ML Kit, el detector de la app. Solo corre en Android, así que el autor lo ejecutó en el teléfono
    con una prueba instrumentada (configuración de FaceDetector.kt, modo preciso, setMinFaceSize 0,10)
    y dejó un CSV por base en resultados/. Esta clase no detecta: devuelve lo que ML Kit encontró en
    cada foto, buscándola por su ruta (recortes.recortar usa por_ruta en vez de __call__).

    Puntos: ML Kit no da la punta de la nariz sino su base (NOSE_BASE), que es lo que usa la app.
    Ojos y comisuras se ordenan por x, como en FaceLandmarker, porque LEFT_EYE de ML Kit es el ojo
    izquierdo de la persona (a la derecha en la imagen). Apertura de ojos: parpadeo = 1 - probabilidad
    de ojo abierto, para que flujo.pasa_filtro la trate igual que a los blendshapes de MediaPipe."""
    nombre = "ML Kit"

    def __init__(self, bases):
        """bases: lista de (csv, carpeta raíz de las rutas relativas del csv)."""
        import pandas as pd
        self.raices, self.d = [], {}
        for csv, raiz in bases:
            self.raices.append(Path(raiz).resolve())
            for f in pd.read_csv(csv, dtype={"imagen": str}).itertuples():
                ojos = sorted([(f.ojoI_x, f.ojoI_y), (f.ojoD_x, f.ojoD_y)])
                boca = sorted([(f.bocaI_x, f.bocaI_y), (f.bocaD_x, f.bocaD_y)])
                puntos5 = np.array([ojos[0], ojos[1], (f.narizBase_x, f.narizBase_y), boca[0], boca[1]], np.float32)
                extra = {"pose": (float(f.yaw), float(f.pitch), float(f.roll)),
                         "parpadeo": (1 - float(f.ojo_izq), 1 - float(f.ojo_der))}
                clave = str((Path(raiz) / f.imagen).resolve())
                self.d.setdefault(clave, []).append(
                    Deteccion(np.array([f.x1, f.y1, f.x2, f.y2], float), 1.0, puntos5, extra))

    def por_ruta(self, ruta):
        ruta = Path(ruta).resolve()
        if not any(r in ruta.parents for r in self.raices):
            raise KeyError(f"ML Kit no se corrió sobre {ruta}")
        return self.d.get(str(ruta), [])


def _pose(m):
    """Ángulos (yaw, pitch, roll) en grados desde la matriz de transformación facial."""
    r = m[:3, :3] / np.linalg.norm(m[:3, :3], axis=0)
    yaw = np.degrees(np.arcsin(-np.clip(r[2, 0], -1, 1)))
    pitch = np.degrees(np.arctan2(r[2, 1], r[2, 2]))
    roll = np.degrees(np.arctan2(r[1, 0], r[0, 0]))
    return float(yaw), float(pitch), float(roll)
