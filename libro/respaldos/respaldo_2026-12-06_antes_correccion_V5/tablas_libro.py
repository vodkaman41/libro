"""Las tablas que van al libro, en LaTeX y con el mismo estilo del Capítulo 2 (\\estilotabla, columnas
L{} con bordes, \\hline, encabezados en negrita). Los números se leen de resultados/, nunca a mano.

Salida: tablas/libro/*.tex, copiadas a libro/tablas/lab-*.tex para usar con \\input{...}.
Pies de tabla sin dos puntos ni punto y coma (regla de puntuación del libro).

Capítulo 3 (selección y configuración del pipeline, agnóstico de la app):
  procedimiento, modelos, detectores, extractores, margenes, grupos, configuracion.
Capítulo 4 (pruebas de integración de la app): integracion.
"""
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from rutas import FINAL, LIBRO, RESULTADOS

SALIDA = FINAL / "tablas" / "libro"
SALIDA.mkdir(parents=True, exist_ok=True)
leer = lambda n: json.loads((RESULTADOS / n).read_text(encoding="utf-8"))
pc = lambda x, d=1: f"{100 * x:.{d}f}".replace(".", ",") + r"\,\%"
num = lambda x, d=1: f"{x:.{d}f}".replace(".", ",")
PCT = r"\,\%"


def tabla(nombre, corto, largo, etiqueta, columnas, encabezado, filas, encabezado_crudo=None, posicion="htbp"):
    # posicion "H" fija la tabla donde se cita (paquete float), para que no pase a la subsección siguiente.
    lineas = [rf"\begin{{table}}[{posicion}]", r"\centering", r"\estilotabla",
              # Título corto en el libro (decisión del autor); lo que dice 'largo' va en el texto.
              # Con punto final y el mismo título sin punto para el índice, como en los Cap. 1 y 2.
              rf"\caption[{corto}]{{{corto}.}}", rf"\label{{{etiqueta}}}",
              r"\begin{tabular}{|" + "|".join(f"L{{{c}}}" for c in columnas) + "|}", r"\hline"]
    lineas += encabezado_crudo or [" & ".join(rf"\textbf{{{h}}}" for h in encabezado) + r" \\", r"\hline"]
    for f in filas:  # una fila es una lista de celdas, o una cadena ya armada (con \multicolumn)
        lineas += [(f if isinstance(f, str) else " & ".join(f)) + r" \\", r"\hline"]
    lineas += [r"\end{tabular}", r"\end{table}", ""]
    (SALIDA / f"{nombre}.tex").write_text("\n".join(lineas), encoding="utf-8")


cal = leer("07_calibracion.json")
efi = leer("06_eficiencia.json")

# 1. Procedimiento: qué se compara en cada etapa, con qué datos, con qué métricas y con qué criterio se elige.
tabla("tabla_procedimiento", "Procedimiento de selección del pipeline",
      "Procedimiento de selección del pipeline, con las alternativas comparadas, las bases de datos, las "
      "métricas y el criterio de elección de cada etapa.",
      "tab:lab-procedimiento", ["2.0cm", "3.0cm", "2.0cm", "2.6cm", "3.8cm"],
      ["Qué se decide", "Se compara", "Bases de datos", "Métricas", "Criterio de elección"],
      [["Detector facial", "SCRFD, BlazeFace, Haar Cascade, ML Kit", "WIDER FACE",
        "Precisión, recall y F1 con rostros cercanos",
        "Encontrar casi todos los rostros cercanos con un modelo ligero y entregar puntos, ángulos, ojos y "
        "seguimiento"],
       # La alineación no es una fila: no se comparó y en el libro va como párrafo del extractor.
       ["Extractor de embeddings", "MobileFaceNet, EdgeFace-XS, GhostFaceNet V1", "LFW, CFP-FP, FairFace",
        "Exactitud, TAR frente a FAR y FAR por grupo demográfico",
        "Poder ejecutarse en el teléfono y, entre los que pueden, el de menos parámetros"],
       ["Decisión de identidad", "Umbral, margen y número de fotografías de registro", "LFW, FairFace",
        "TPIR y FPIR, también por grupo demográfico",
        r"La mayor TPIR con FPIR de 1\,\% o menos en LFW y en cada grupo de FairFace"]])

# 2. Modelos comparados: para dimensionarlos antes de ver resultados.
par_det = {"SCRFD-500M": 626_332, "BlazeFace short-range": 101_390, "BlazeFace full-range": 514_069}
par_ext = {f["extractor"]: f["parametros"] for f in efi["extractores"] if f["parametros"]}
tam = {**{f["detector"]: f["tamano_mb"] for f in efi["detectores"]}, **{f["extractor"]: f["tamano_mb"] for f in efi["extractores"]}}
mill = lambda n: num(n / 1e6, 2) + r"\,M"  # espacio fino, como en el resto del libro
tabla("tabla_modelos", "Modelos candidatos",
      "Modelos comparados. Ninguno se reentrenó, todos se usaron con los pesos que publican sus autores.",
      "tab:lab-modelos", ["3.2cm", "1.6cm", "1.8cm", "1.4cm", "5.3cm"],
      ["Modelo", "Etapa", "Parámetros", "Tamaño", "Datos de entrenamiento"],
      [[r"SCRFD \cite{guo2022scrfd}", "Detección", mill(par_det["SCRFD-500M"]), num(tam["SCRFD-500M"]) + " MB",
        r"WIDER FACE \cite{yang2016widerface}"],
       [r"BlazeFace, corto alcance \cite{bazarevsky2019blazeface}", "Detección", mill(par_det["BlazeFace short-range"]),
        num(tam["BlazeFace short-range"]) + " MB", "No publicados"],
       ["BlazeFace, largo alcance", "Detección", mill(par_det["BlazeFace full-range"]),
        num(tam["BlazeFace full-range"]) + " MB", "No publicados"],
       [r"Haar Cascade \cite{viola2001rapid}", "Detección", "No aplica, cascada de clasificadores",
        num(tam["Haar Cascade"]) + " MB", "No publicados, rostros frontales"],
       [r"MobileFaceNet \cite{chen2018mobilefacenets}", "Extracción", mill(par_ext["MobileFaceNet"]),
        num(tam["MobileFaceNet"]) + " MB", r"WebFace600K, tomado de WebFace260M \cite{zhu2021webface260m}"],
       [r"EdgeFace-XS \cite{george2024edgeface}", "Extracción", mill(par_ext["EdgeFace-XS"]),
        num(tam["EdgeFace-XS"]) + " MB", "WebFace4M y WebFace12M, tomados de WebFace260M"],
       [r"GhostFaceNet V1 \cite{alansari2023ghostfacenets}", "Extracción", mill(par_ext["GhostFaceNet V1"]),
        num(tam["GhostFaceNet V1"]) + " MB", r"MS1MV3, derivado de MS-Celeb-1M \cite{guo2016msceleb1m}"]])

# 3. Detectores: precisión, recall y F1 con rostros cercanos (al menos 20 % del ancho de la foto).
grandes = {f["detector"]: f for f in leer("01b_rostros_grandes.json")}
# BlazeFace full-range se midió pero no va al libro desde el 2026-11-02 (ya no sostiene ninguna decisión).
nombres = {"SCRFD-500M": "SCRFD", "BlazeFace short-range": "BlazeFace, corto alcance",
           "Haar Cascade": "Haar Cascade", "ML Kit accurate": "ML Kit, modo preciso"}
filas = []
citas_det = {"SCRFD-500M": r" \cite{guo2022scrfd}", "BlazeFace short-range": r" \cite{bazarevsky2019blazeface}",
             "BlazeFace full-range": "", "Haar Cascade": r" \cite{viola2001rapid}",
             "ML Kit accurate": r" \cite{mlkitface}"}
# ML Kit se corrió en Android (experimento 1c, mlkit.py). Google no publica sus parámetros.
sin_par = {"Haar Cascade": "No es una red neuronal", "ML Kit accurate": "No publicados"}
for d, n in nombres.items():
    c = grandes[d]["en_umbral_>=20%"]
    filas.append([n + citas_det[d], mill(par_det[d]) if d in par_det else sin_par[d],
                  pc(c["precision"]), pc(c["recall"]), pc(c["f1"])])
tabla("tabla_detectores", "Detectores con rostros cercanos",
      "Resultados de los detectores en WIDER FACE con los rostros que ocupan al menos el 20\\,\\% del ancho de la "
      "fotografía, con el umbral de trabajo de cada detector. El F1 es la media armónica de la precisión y el recall.",
      "tab:lab-detectores", ["4.4cm", "2.2cm", "2.2cm", "2.2cm", "2.2cm"],
      ["Detector", "Parámetros", "Precisión", "Recall", "F1"], filas)

# 3b. Lo que entrega cada detector además de la caja (según su documentación), para justificar ML Kit.
tabla("tabla_detectores_salidas", "Salidas de cada detector",
      "Lo que entrega cada detector además de la caja del rostro, según su documentación. Los cinco puntos son los "
      "centros de los ojos, la punta de la nariz y las comisuras de la boca.",
      "tab:lab-detectores-salidas", ["3.2cm", "1.9cm", "1.9cm", "1.9cm", "1.9cm", "1.9cm"],
      ["Detector", "Cinco puntos", "Ángulos de la cabeza", "Apertura de los ojos", "Seguimiento entre cuadros",
       "Se ejecuta en Android"],
      [["SCRFD", "Sí", "No", "No", "No", "Si se convierte a TensorFlow Lite"],
       ["BlazeFace", "No, seis puntos sin comisuras", "No", "No", "No", "Sí"],
       ["Haar Cascade", "No", "No", "No", "No", "Sí"],
       [r"ML Kit \cite{mlkitface}", "Sí", "Sí", "Sí", "Sí", "Sí"]], posicion="H")

# 4. Extractores: exactitud y TAR con su intervalo de confianza, para ver que se solapan.
ext = leer("02_extraccion.json")
lfw = {f["extractor"]: f for f in ext if f["protocolo"] == "LFW"}
cfp = {f["extractor"]: f for f in ext if f["protocolo"] == "CFP-FP"}
filas = []
citas_ext = {"MobileFaceNet": r" \cite{chen2018mobilefacenets}", "EdgeFace-XS": r" \cite{george2024edgeface}",
             "GhostFaceNet V1": r" \cite{alansari2023ghostfacenets}"}
for m in sorted(cfp, key=lambda m: -cfp[m]["tar@far=0.001"]):
    ic = cfp[m]["tar@far=0.001_ic95"]
    # Un decimal, como en las demás tablas propias (criterio de cifras del 2026-11-10).
    filas.append([m + citas_ext[m], mill(par_ext[m]), pc(lfw[m]["exactitud_10f"]), pc(cfp[m]["exactitud_10f"]),
                  f"{pc(cfp[m]['tar@far=0.001'])}, de {num(100 * ic[0])} a {pc(ic[1])}"])
tabla("tabla_extractores", "Extractores en LFW y CFP-FP",
      "Resultados de los extractores con el protocolo oficial de cada base. La TAR se mide cuando se tolera "
      "aceptar por error una de cada mil comparaciones entre personas distintas, con su intervalo de confianza del 95\\,\\%.",
      "tab:lab-extractores", ["3.4cm", "1.8cm", "2.1cm", "2.1cm", "4.0cm"],
      ["Extractor", "Parámetros", "Exactitud en LFW", "Exactitud en CFP-FP",
       "TAR en CFP-FP con FAR de 0,1\\,\\% e intervalo de confianza del 95\\,\\%"],
      filas)

# 5. Margen: el mejor umbral que cumple la regla para cada margen.
filas = []
for mg, x in cal["por_margen"].items():
    if x is None:
        filas.append([pc(float(mg), 0), r"\multicolumn{4}{l|}{Ningún umbral cumple la regla}"]); continue
    marca = (lambda s: rf"\textbf{{{s}}}") if float(mg) == cal["elegida"]["margen"] else (lambda s: s)
    filas.append([marca(pc(float(mg), 0)), marca(num(x["umbral"], 2)), marca(pc(x["tpir"], 2)),
                  marca(pc(x["fpir"], 2)), marca(pc(x["fpir_peor_grupo"], 2))])
tabla("tabla_margenes", "Mejor umbral para cada margen",
      "Mejor umbral que cumple la regla para cada margen y su resultado en personas que no se usaron para elegirlo. "
      "TPIR y FPIR se miden con LFW, y el peor grupo con FairFace. En negrilla, la combinación elegida.",
      "tab:lab-margenes", ["1.6cm", "1.6cm", "3.2cm", "3.2cm", "3.6cm"],
      ["Margen", "Umbral", "Registrados reconocidos (TPIR)", "Desconocidos con nombre (FPIR)",
       "Desconocidos con nombre, peor grupo"], filas)

# 6. Revisión por grupos: detección y decisión en cada grupo de FairFace, con la configuración elegida.
det_g = leer("05_diversidad.json")["deteccion"]["por_grupo"]
fpir_g = cal["prueba"]["Elegida"]["fpir_por_grupo"]
nom_g = {"White": "Blanco", "Black": "Negro", "East Asian": "Asiático oriental", "Southeast Asian": "Sudeste asiático",
         "Indian": "Sur de Asia", "Middle Eastern": "Medio Oriente", "Latino_Hispanic": "Latino o hispano"}
tabla("tabla_grupos", "Resultados por grupo de FairFace",
      "Resultados por grupo de FairFace con la configuración elegida. La detección se hizo con ML Kit, en el teléfono."
      "Los grupos son las categorías que define la base.",
      "tab:lab-grupos", ["4.0cm", "4.2cm", "4.6cm"],
      ["Grupo", "Fotografías con rostro detectado", "Desconocidos que reciben un nombre (FPIR)"],
      [[nom_g[g], pc(det_g[g]["ok"]), pc(fpir_g[g], 2)] for g in sorted(fpir_g, key=lambda g: nom_g[g])])

# 6b. Revisión por grupos de los extractores (exp. 5b): FAR por grupo con un umbral común por modelo.
if (RESULTADOS / "05b_diversidad_extractores.json").exists():
    dx = leer("05b_diversidad_extractores.json")
    mods = list(dx["extractores"])
    filas = [[nom_g[g]] + [pc(dx["extractores"][m]["far_por_grupo"][g], 2) for m in mods]
             for g in sorted(nom_g, key=lambda g: nom_g[g])]
    filas.append([r"\textit{Razón entre el grupo con más y con menos errores}"]
                 + [num(dx["extractores"][m]["razon_max_min"], 1) for m in mods])
    tabla("tabla_grupos_extractores", "Falsas aceptaciones por grupo de cada extractor",
          "Falsas aceptaciones entre dos personas distintas del mismo grupo de FairFace, para cada extractor. El umbral "
          "de cada extractor acepta por error una de cada mil de esas comparaciones en el total de los grupos.",
          "tab:lab-grupos-extractores", ["4.4cm", "3.0cm", "3.0cm", "3.0cm"],
          ["Grupo"] + mods, filas)

# 7. Configuración resultante del pipeline.
# Filas en el orden del pipeline. Solo Elemento y Elección: la columna "Por qué" se quitó el 2026-10-29
# porque repetía lo que 3.4 explica. La tabla es la especificación que usa la implementación.
# 2026-11-10 (auditoría): columna con los valores por defecto del aplicativo, verificados en
# ConfiguracionProducto.kt, ParametrosCalibracion.kt y ConfiguracionState.kt (Equilibrado y Normal),
# para que la tabla no parezca contradecir a la implementación.
u, mg = num(cal["elegida"]["umbral"], 2), pc(cal["elegida"]["margen"], 0)
tabla("tabla_configuracion", "Configuración del pipeline en la evaluación y en el aplicativo",
      "Configuración del pipeline con que se eligió con fotografías y la que usa el aplicativo por defecto.",
      "tab:lab-configuracion", ["3.6cm", "4.6cm", "4.6cm"],
      ["Elemento", "En la evaluación con fotografías", "Por defecto en el aplicativo"],
      [["Detector", "ML Kit, modo preciso", "ML Kit, modo rápido"],
       ["Tamaño mínimo del rostro", r"20\,\% del ancho de la imagen", r"15\,\% del ancho de la imagen"],
       ["Filtro de pose", "Giro, inclinación y ladeado menores de 30, 20 y 25 grados, ojos abiertos con "
        "probabilidad de al menos 0,4", "Igual"],
       ["Filtro de calidad de imagen", "No se aplicó", "Brillo, variación de intensidad y nitidez mínimos de "
        "20, 15 y 40"],
       ["Alineación", "Similitud por mínimos cuadrados con cinco puntos", "Igual"],
       ["Extractor", "MobileFaceNet en TensorFlow Lite", "Igual"],
       ["Registro", "Prototipo de tres fotografías", "Prototipo de las capturas del registro"],
       ["Consulta", "Una fotografía", "Fusión de los últimos cuatro embeddings del rostro"],
       ["Umbral de distancia coseno", u, u],
       ["Margen frente al segundo candidato", mg, mg]])
# La fila "Fotografías de registro: Tres" se quitó el 2026-11-04. La app captura 10 y el autor
# decidió no fijar ese número en el libro.

# 8. Capítulo 4, pruebas de integración: efecto de los errores encontrados en la app.
integ = {(r["protocolo"], r["caso"]): r for r in leer("03_modelo_app.json")["integracion"]}
etqs = {"Flujo básico": "Configuración del diseño", "Orden de colores de la app": "Canales en orden azul, verde y rojo",
        "Alineación de la app": "Alineación con RANSAC", "Los dos, como la app actual": "Los dos errores juntos, como estaba el aplicativo"}
tabla("tabla_integracion", "Efecto de los errores de integración encontrados",
      "Efecto de los dos errores de integración encontrados en el aplicativo, medidos sobre el mismo modelo convertido.",
      "tab:lab-integracion", ["5.0cm", "2.4cm", "2.4cm", "3.0cm"],
      ["Caso", "Exactitud en LFW", "Exactitud en CFP-FP", "TAR en CFP-FP con FAR de 0,1\\,\\%"],
      [[e, pc(integ[("LFW", c)]["exactitud_10f"]), pc(integ[("CFP-FP", c)]["exactitud_10f"]),
        pc(integ[("CFP-FP", c)]["tar@far=0.001"])] for c, e in etqs.items()])

# Copia al libro (solo las tablas vigentes; se borran las que ya no se usan).
(LIBRO / "tablas").mkdir(exist_ok=True)
# grupos y grupos_extractores se generan para consulta, pero en el libro van como figuras (figuras_libro.py).
# modelos ya no va: sus parámetros pasaron a las tablas de detectores y extractores.
vigentes = {"procedimiento", "detectores", "detectores_salidas", "extractores", "configuracion", "integracion"}
for f in (LIBRO / "tablas").glob("lab-*.tex"):
    if f.stem.removeprefix("lab-").replace("-", "_") not in vigentes:
        f.unlink(); print("   borrada", f.name)
for f in sorted(SALIDA.glob("*.tex")):
    if f.stem.removeprefix("tabla_") in vigentes:
        shutil.copyfile(f, LIBRO / "tablas" / f.name.replace("tabla_", "lab-").replace("_", "-"))
        print("  ", f.name)
print("Tablas del libro en", LIBRO / "tablas")
