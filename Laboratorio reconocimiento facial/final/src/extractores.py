"""Extractores de embeddings. Todos reciben recortes alineados 112×112 en BGR (como cv2.imread)
y devuelven embeddings de 512 dimensiones normalizados L2.

El orden de canales y la normalización de cada modelo están en ORIGEN.md.
"""
import numpy as np
import onnxruntime as ort

from rutas import MODELOS


def _l2(x: np.ndarray) -> np.ndarray:
    return x / np.linalg.norm(x, axis=1, keepdims=True)


class ExtractorOnnx:
    def __init__(self, nombre, archivo, rgb, nchw, escala):
        self.nombre, self.rgb, self.nchw, self.escala = nombre, rgb, nchw, escala
        opc = ort.SessionOptions()
        opc.log_severity_level = 3  # el ONNX de InsightFace declara la salida con lote 1 y avisa en cada lote
        self.sesion = ort.InferenceSession(str(MODELOS / archivo), opc, providers=["CPUExecutionProvider"])
        self.entrada = self.sesion.get_inputs()[0].name

    def _preparar(self, lote_bgr: np.ndarray) -> np.ndarray:
        x = lote_bgr[..., ::-1] if self.rgb else lote_bgr
        x = x.astype(np.float32)
        x = (x - 127.5) / 128.0 if self.escala == "insightface" else (x / 255.0 - 0.5) / 0.5
        return np.ascontiguousarray(x.transpose(0, 3, 1, 2) if self.nchw else x)

    def __call__(self, lote_bgr: np.ndarray, tam_lote: int = 64) -> np.ndarray:
        salidas = []
        for i in range(0, len(lote_bgr), tam_lote):
            x = self._preparar(lote_bgr[i:i + tam_lote])
            # Algunos ONNX tienen el lote fijo en 1.
            if self.sesion.get_inputs()[0].shape[0] == 1:
                salidas += [self.sesion.run(None, {self.entrada: x[j:j + 1]})[0] for j in range(len(x))]
            else:
                salidas.append(self.sesion.run(None, {self.entrada: x})[0])
        return _l2(np.concatenate(salidas).astype(np.float32))


class ExtractorTflite:
    """El .tflite float16 que lleva la app. Entrada NHWC, lote 1."""

    def __init__(self, nombre, archivo, rgb):
        import tensorflow as tf
        self.nombre, self.rgb = nombre, rgb
        self.interp = tf.lite.Interpreter(model_path=str(MODELOS / archivo), num_threads=4)
        self.interp.allocate_tensors()
        self.ent = self.interp.get_input_details()[0]["index"]
        self.sal = self.interp.get_output_details()[0]["index"]

    def __call__(self, lote_bgr: np.ndarray, tam_lote: int = 0) -> np.ndarray:
        salidas = []
        for img in lote_bgr:
            x = img[..., ::-1] if self.rgb else img
            x = ((x.astype(np.float32) - 127.5) / 128.0)[None]
            self.interp.set_tensor(self.ent, x)
            self.interp.invoke()
            salidas.append(self.interp.get_tensor(self.sal)[0].copy())
        return _l2(np.stack(salidas))


def mobilefacenet(rgb=True):
    return ExtractorOnnx("MobileFaceNet", "mobilefacenet_w600k_mbf.onnx", rgb, True, "insightface")


def mobilefacenet_ajustado():
    """MobileFaceNet tras el ajuste fino con BUPT-Balancedface (ajuste_fino/, experimento 9)."""
    return ExtractorOnnx("MobileFaceNet ajustado", "mobilefacenet_ajustado.onnx", True, True, "insightface")


def edgeface_xs():
    return ExtractorOnnx("EdgeFace-XS", "edgeface_xs.onnx", True, True, "edgeface")


def ghostfacenet():
    return ExtractorOnnx("GhostFaceNet V1", "ghostfacenet_v1.onnx", True, False, "insightface")


def mobilefacenet_app(rgb=False):
    """rgb=False reproduce lo que hace TensorPreprocessing.kt (canales en orden B, G, R)."""
    return ExtractorTflite("MobileFaceNet app (float16)", "mobilefacenet_app_float16.tflite", rgb)


EXTRACTORES_LAB = {"MobileFaceNet": mobilefacenet, "EdgeFace-XS": edgeface_xs, "GhostFaceNet V1": ghostfacenet}
