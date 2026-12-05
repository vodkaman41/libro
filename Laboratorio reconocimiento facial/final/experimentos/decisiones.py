"""Aplica las reglas de selección a los resultados y escribe resultados/decisiones.md.

Las reglas están escritas aquí, antes de los números, y el script solo las ejecuta.

DETECTOR
  1. Filtro de requisitos de la app (sin INTERNET, 5 puntos para alinear, ángulos de la cabeza,
     ojos abiertos, ID de seguimiento). Los que no cumplen quedan descartados para la app, aunque
     sean más precisos.
  2. Entre los que se pueden medir en el PC, se reporta la precisión en el caso de uso (rostros de
     al menos 20 % del ancho) y la eficiencia, para mostrar cuánto se pierde o no al elegir por
     requisitos.

EXTRACTOR
  1. Requisito: poder ejecutarse en el teléfono, es decir, convertirse a TensorFlow Lite sin
     operaciones especiales. (Agregado el 2026-10-27, al ver que con la alineación estándar los tres
     extractores empatan. Faltaba el paso de requisitos que el detector sí tenía. El dato de la
     conversión es anterior: 02_laboratorio/conversion_tflite, mayo de 2026.)
  2. Entre los que cumplen, métrica principal: TAR a FAR = 0,1 % en CFP-FP (pose, el caso difícil;
     LFW está saturado). Se elige el de mayor TAR. Excepción: si otro modelo que cumple cae dentro
     del intervalo de confianza del primero y pesa como máximo el 60 % que él, se elige el más liviano.

CONFIGURACIÓN
  La regla del experimento 7 (máximo TPIR con FPIR <= 1 % en LFW y en cada grupo).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from rutas import RESULTADOS

leer = lambda n: json.loads((RESULTADOS / n).read_text(encoding="utf-8"))
p = lambda x, d=1: "—" if x is None else f"{100 * x:.{d}f} %".replace(".", ",")
n = lambda x, d=1: "—" if x is None else f"{x:.{d}f}".replace(".", ",")
lineas = ["# Decisiones del laboratorio", "", "Generado por `experimentos/decisiones.py`. No editar a mano.", ""]

# ---------------- Detector
REQ = ["Sin INTERNET", "5 puntos", "Ángulos de cabeza", "Ojos abiertos", "ID de seguimiento"]
CUMPLE = {"SCRFD-500M": [1, 1, 0, 0, 0], "BlazeFace short-range": [1, 0, 0, 0, 0],
          "BlazeFace full-range": [1, 0, 0, 0, 0], "Haar Cascade": [1, 0, 0, 0, 0],
          "Face Landmarker": [1, 1, 1, 1, 0], "ML Kit (app)": [1, 1, 1, 1, 1]}
det = leer("01_deteccion.json")
lfw_tasa = {f["detector"]: f["tasa"] for f in det["lfw"]}
wider_ap = {f["detector"]: f for f in det["wider"]}
grandes = {f["detector"]: f for f in leer("01b_rostros_grandes.json")} if (RESULTADOS / "01b_rostros_grandes.json").exists() else {}
efi = leer("06_eficiencia.json") if (RESULTADOS / "06_eficiencia.json").exists() else {"detectores": [], "extractores": []}
efi_d = {f["detector"]: f for f in efi["detectores"]}

lineas += ["## Detector", "", "### Paso 1. Requisitos de la app", "",
           "| Detector | " + " | ".join(REQ) + " | Cumple todo |", "|---" * (len(REQ) + 2) + "|"]
for d, c in CUMPLE.items():
    lineas.append(f"| {d} | " + " | ".join("sí" if x else "no" for x in c) + f" | **{'sí' if all(c) else 'no'}** |")
lineas += ["", "### Paso 2. Precisión y eficiencia de los que se pueden medir en el PC", "",
           "| Detector | LFW detectados | WIDER Fácil/Media/Difícil | WIDER rostros ≥ 20 % del ancho | Tamaño | Latencia LFW / WIDER (1 hilo) |",
           "|---|---|---|---|---|---|"]
for d in ["SCRFD-500M", "BlazeFace short-range", "BlazeFace full-range", "Haar Cascade", "Face Landmarker"]:
    w, g, e = wider_ap.get(d), grandes.get(d), efi_d.get(d)
    lineas.append(f"| {d} | {p(lfw_tasa.get(d))} | "
                  + (" / ".join(n(100 * w[k], 0) for k in ("ap_easy", "ap_medium", "ap_hard")) if w else "no aplica") + " | "
                  + (p(g["ap_rostros_>=20%"]) if g else "—") + " | "
                  + (f"{n(e['tamano_mb'], 2)} MB" if e else "—") + " | "
                  + (f"{n(e['lfw']['mediana_ms'])} / {n(e['wider']['mediana_ms'])} ms" if e else "—") + " |")
lineas += ["", "**Decisión.** ML Kit es el único que cumple los cinco requisitos. Desde el 2026-10-29 los "
           "experimentos 4, 5 y 7 usan sus detecciones reales en el teléfono (resultados/mlkit_*.csv), que "
           "reemplazaron a Face Landmarker como referencia.", ""]

# ---------------- Extractor
ext = {f["extractor"]: f for f in leer("02_extraccion.json") if f["protocolo"] == "CFP-FP"}
ext_lfw = {f["extractor"]: f for f in leer("02_extraccion.json") if f["protocolo"] == "LFW"}
efi_e = {f["extractor"]: f for f in efi["extractores"]}
k = "tar@far=0.001"
# Paso 1. Ejecutable en el teléfono (TFLite). Fuente: 02_laboratorio/conversion_tflite y el exp. 3.
TFLITE = {"MobileFaceNet": ("sí", "Convertido y verificado (exp. 3)"),
          "EdgeFace-XS": ("no", "onnx2tf falló al convertirlo (mayo de 2026)"),
          "GhostFaceNet V1": ("sí, en principio", "Modelo Keras, convertible con TensorFlow; no se probó")}
cumple = [m_ for m_ in ext if TFLITE[m_][0] != "no"]
orden = sorted(ext, key=lambda m: -ext[m][k])
cand = [m_ for m_ in orden if m_ in cumple]
mejor = cand[0]
elegido = mejor
for otro in cand[1:]:
    if ext[otro][k] >= ext[mejor][f"{k}_ic95"][0] and efi_e[otro]["tamano_mb"] <= 0.6 * efi_e[mejor]["tamano_mb"]:
        elegido = otro; break
lineas += ["## Extractor", "", "| Extractor | LFW exactitud | CFP-FP exactitud | CFP-FP TAR a FAR 0,1 % (IC 95 %) | Tamaño | Latencia (1 hilo) | Ejecutable en el teléfono |",
           "|---|---|---|---|---|---|---|"]
for m_ in orden:
    e, ic = efi_e.get(m_), ext[m_][f"{k}_ic95"]
    lineas.append(f"| {m_} | {p(ext_lfw[m_]['exactitud_10f'], 2)} | {p(ext[m_]['exactitud_10f'], 2)} | "
                  f"{p(ext[m_][k])} ({p(ic[0])} a {p(ic[1])}) | "
                  + (f"{n(e['tamano_mb'], 1)} MB | {n(e['latencia']['mediana_ms'])} ms" if e else "— | —")
                  + f" | {TFLITE[m_][0]}, {TFLITE[m_][1]} |")
empatan = [m_ for m_ in orden if m_ != mejor and ext[m_][k] >= ext[mejor][f"{k}_ic95"][0]]
lineas += ["", f"**Decisión.** {elegido}. Entre los ejecutables en el teléfono es el de mayor TAR en CFP-FP"
           + (f". {', '.join(empatan)} cae(n) dentro de su intervalo de confianza, así que la precisión es "
              "equivalente; EdgeFace-XS sería la opción más liviana si se lograra convertir." if empatan else ".")
           , ""]

# ---------------- Configuración (flujo básico)
if (RESULTADOS / "07_calibracion.json").exists():
    cal = leer("07_calibracion.json")
    lineas += ["## Configuración de decisión del flujo básico", "", f"Regla: {cal['regla']}. Cifras en la mitad de prueba.", "",
               "| Configuración | Umbral | Margen | Registrado reconocido (TPIR) | Registrado como desconocido | Otro nombre | Extraño con nombre (FPIR) | FPIR peor grupo |",
               "|---|---|---|---|---|---|---|---|"]
    for c, x in cal["prueba"].items():
        lineas.append(f"| {c} | {n(x['umbral'], 2)} | {p(x['margen'], 0)} | {p(x['tpir'])} | {p(x['fnir'])} | "
                      f"{p(x['error_nombre'], 2)} | {p(x['fpir'], 2)} | {p(x['fpir_peor_grupo'], 2)} |")
    lineas += ["", "Fotos de registro (configuración elegida): " + ", ".join(
        f"{f} → TPIR {p(x['tpir'])}, FPIR {p(x['fpir'], 2)}" for f, x in cal["fotos_registro"].items()), ""]

# ---------------- Sesgo por grupo (cómo lo resumen NIST y el Handbook)
# Razón peor/mejor grupo: como NISTIR 8280 (Grother, Ngan y Hanaoka 2019). Desviación estándar entre
# grupos: la "biasness" del Handbook of Face Recognition, cap. 12 (Gong, Liu y Jain).
import statistics as st
div = leer("05_diversidad.json")
x = div["falsas_aceptaciones"]
lineas += ["## Sesgo por grupo demográfico (FairFace, falsas aceptaciones dentro de cada grupo)", "",
           "| Umbral | FAR mínimo (grupo) | FAR máximo (grupo) | Razón máx./mín. | Desviación estándar entre grupos |",
           "|---|---|---|---|---|"]
for clave, etq in (("far_Equilibrada", "0,84"), ("far_Estricta", "0,70"), ("far_umbral_comun", f"común ({n(x['umbral_far_0.1%_total'], 3)})")):
    vals = {k: z[clave] for k, z in x["por_grupo"].items()}
    lo, hi = min(vals, key=vals.get), max(vals, key=vals.get)
    lineas.append(f"| {etq} | {p(vals[lo], 2)} ({lo}) | {p(vals[hi], 2)} ({hi}) | "
                  f"{n(vals[hi] / vals[lo] if vals[lo] else float('nan'), 1)} | {p(st.pstdev(vals.values()), 2)} |")
if (RESULTADOS / "07_calibracion.json").exists():
    vals = leer("07_calibracion.json")["prueba"]["Elegida"]["fpir_por_grupo"]
    lo, hi = min(vals, key=vals.get), max(vals, key=vals.get)
    lineas += ["", f"Con la configuración elegida (exp. 7, mitad de prueba): FPIR de {p(vals[lo], 2)} ({lo}) a "
               f"{p(vals[hi], 2)} ({hi}), razón {n(vals[hi] / vals[lo] if vals[lo] else float('nan'), 1)}, "
               f"desviación estándar {p(st.pstdev(vals.values()), 2)}"]
lineas.append("")

(RESULTADOS / "decisiones.md").write_text("\n".join(lineas), encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8")  # la consola de Windows no imprime "≥" con cp1252
print("\n".join(lineas))
