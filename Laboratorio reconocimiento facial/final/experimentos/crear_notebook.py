import sys
import nbformat as nbf

nb = nbf.v4.new_notebook()
md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
c = []

c.append(md("""# Resultados del laboratorio de reconocimiento facial

Este notebook **solo lee y muestra**. No calcula nada: todos los números salen de `resultados/*.json`,
que escriben los scripts de `experimentos/`. Si cambias algo, vuelve a correr el script del
experimento y luego este notebook.

| # | Pregunta |
|---|---|
| 1 | ¿Qué detector? ¿Basta uno ligero para el caso de uso de la app? |
| 2 | ¿Qué extractor? |
| 3 | ¿El modelo convertido de la app es fiel? ¿Importa el orden de colores? |
| 4 | ¿Cómo rinde el pipeline completo de la app? |
| 5 | ¿Funciona igual para personas de distintos grupos? |
| 6 | ¿Qué tan livianos y rápidos son los modelos? |
| 7 | ¿Qué umbral, margen y número de fotos de registro conviene usar? |
"""))

c.append(code("""import json
from pathlib import Path

import pandas as pd
from IPython.display import Image, Markdown, display

R = Path("resultados"); F = Path("figuras")
leer = lambda n: json.loads((R / n).read_text(encoding="utf-8"))
existe = lambda n: (R / n).exists()
pd.options.display.float_format = lambda x: f"{x:,.4f}"

def pct(df, cols, d=1):
    return df.style.format({c: (lambda x, d=d: "—" if pd.isna(x) else f"{100 * x:.{d}f} %") for c in cols})

def figura(nombre, ancho=800):
    p = F / f"{nombre}.png"
    display(Image(str(p), width=ancho)) if p.exists() else print("Falta la figura", p)"""))

c.append(md("## 1. Detección"))
c.append(code("""d = leer("01_deteccion.json")
display(Markdown("**LFW**: % de fotos del protocolo en que el detector encuentra el rostro central (umbral 0,5)."))
display(pct(pd.DataFrame(d["lfw"]).set_index("detector"), ["tasa"]))
display(Markdown("**WIDER FACE validación**: AP oficial (IoU ≥ 0,5)."))
display(pct(pd.DataFrame(d["wider"]).set_index("detector"), ["ap_easy", "ap_medium", "ap_hard"]))
if existe("01b_rostros_grandes.json"):
    display(Markdown("**Caso de uso de la app**: AP contando solo rostros de al menos 10 % y 20 % del ancho de la foto."))
    g = pd.DataFrame(leer("01b_rostros_grandes.json")).set_index("detector")
    display(pct(g, [c for c in g if c.startswith("ap")]))
figura("fig_deteccion_wider"); figura("caso_deteccion_escena")"""))

c.append(md("## 2. Extracción"))
c.append(code("""e = pd.DataFrame(leer("02_extraccion.json"))
cols = ["protocolo", "extractor", "exactitud_10f", "exactitud_10f_std", "tar@far=0.001", "tar@far=0.001_ic95", "tar@far=0.01", "imagenes_sin_rostro"]
display(pct(e[cols].set_index(["protocolo", "extractor"]), ["exactitud_10f", "exactitud_10f_std", "tar@far=0.001", "tar@far=0.01"], 2))
figura("fig_extractores_roc")"""))

c.append(md("## 3. Modelo del teléfono y errores de integración de la app"))
c.append(code("""m = leer("03_modelo_app.json")
display(Markdown("**Fidelidad**: ONNX original frente al .tflite float16 (similitud coseno y exactitud)."))
display(pd.DataFrame(m["fidelidad"]).T)
display(Markdown("**Errores de integración** de la app, medidos sobre el mismo modelo."))
v = pd.DataFrame(m["integracion"])[["protocolo", "caso", "exactitud_10f", "tar@far=0.001", "tar@far=0.01"]]
display(pct(v.set_index(["protocolo", "caso"]), ["exactitud_10f", "tar@far=0.001", "tar@far=0.01"], 2))
figura("fig_integracion_app", 600)"""))

c.append(md("""## 4. Flujo básico completo

Detector tipo ML Kit (Face Landmarker), alineación estándar, extractor elegido en formato del teléfono."""))
c.append(code("""p4 = leer("04_pipeline_app.json")
v = pd.DataFrame(p4["verificacion"])[["protocolo", "exactitud_10f", "tar@far=0.001", "far_app_Equilibrada", "tar_app_Equilibrada", "far_app_Estricta", "tar_app_Estricta", "imagenes_sin_rostro"]]
display(pct(v.set_index("protocolo"), [c for c in v.columns if c.startswith(("exac", "tar", "far"))], 2))
display(Markdown("**Filtro de pose y ojos** (todas las fotos de LFW)")); display(pd.Series(p4["filtro_pose"]))
filas = [{"umbral": u, **r} for u, r in p4["identificacion"].items() if float(u) in (0.70, 0.84)]
display(pct(pd.DataFrame(filas).set_index("umbral"), ["tpir", "fnir", "error_nombre", "fpir"], 2))
figura("caso_distancias_pares"); figura("fig_distancias_app"); figura("fig_umbral_identificacion"); figura("fig_det_identificacion", 550)
figura("caso_alineacion", 600); figura("caso_errores_umbral"); figura("caso_filtro_pose")"""))

c.append(md("## 5. Diversidad"))
c.append(code("""r5 = leer("05_diversidad.json")
det = pd.DataFrame(r5["deteccion"]["por_grupo"]).T.rename(columns={"ok": "detectado", "filtro": "pasa filtro"})
fa = pd.DataFrame(r5["falsas_aceptaciones"]["por_grupo"]).T
display(Markdown("Detección y falsas aceptaciones por grupo (FairFace val)"))
display(pct(det.join(fa), ["detectado", "pasa filtro", "far_Equilibrada", "far_Estricta", "far_umbral_comun"], 2))
display(Markdown("Falsos rechazos por grupo (LFW + atributos)"))
display(pct(pd.DataFrame(r5["falsos_rechazos"]).T, ["tar_Equilibrada", "tar_Estricta", "tar_umbral_comun"]))
figura("fig_diversidad_far")"""))

c.append(md("## 6. Eficiencia (CPU del PC, un hilo)"))
c.append(code("""if existe("06_eficiencia.json"):
    ef = leer("06_eficiencia.json")
    display(pd.json_normalize(ef["detectores"]).set_index("detector"))
    display(pd.json_normalize(ef["extractores"]).set_index("extractor"))
else:
    print("Falta correr experimentos/06_eficiencia/correr.py")"""))

c.append(md("## 7. Calibración del flujo básico"))
c.append(code("""if existe("07_calibracion.json"):
    cal = leer("07_calibracion.json"); display(Markdown(f"Regla: **{cal['regla']}**. Elegida: **{cal['elegida']}**"))
    t = pd.DataFrame(cal["prueba"]).T.drop(columns="fpir_por_grupo")
    display(pct(t, ["tpir", "fnir", "error_nombre", "fpir", "fpir_peor_grupo"], 2))
    display(pd.DataFrame(cal["fotos_registro"]).T)
    display(pd.concat({k: pd.DataFrame(x).T for k, x in cal["limite_yaw"].items()}))
    for f in ("libro_curva_umbral", "libro_grupos", "libro_distancias"):
        p = F / "libro" / f"{f}.png"; display(Image(str(p), width=650)) if p.exists() else None
else:
    print("Falta correr experimentos/07_calibracion/correr.py")"""))

c.append(md("## Decisiones"))
c.append(code("""display(Markdown((R / "decisiones.md").read_text(encoding="utf-8")) if existe("decisiones.md") else "Falta correr experimentos/decisiones.py")"""))

nb["cells"] = c
nb["metadata"]["kernelspec"] = {"name": "python3", "display_name": "Python 3 (.venv)", "language": "python"}
nbf.write(nb, sys.argv[1])
