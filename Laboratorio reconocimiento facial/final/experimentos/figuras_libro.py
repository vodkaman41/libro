"""Las figuras que van al libro, en figuras/libro/ (y copiadas a libro/figuras con prefijo lab-).

Estilo: el de matplotlib por defecto, como en los reportes y tesis de referencia. Una figura por
idea, leyenda estándar, sin rótulos ni cifras dentro del gráfico (eso va en el pie de figura).
Todas las cifras son del flujo básico (src/flujo.py) y agnósticas de la app: no se compara contra
ninguna configuración previa del aplicativo.
"""
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))  # para importar casos.py (python -I no la agrega)
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from matplotlib.ticker import FuncFormatter

import casos  # noqa: E402  (importa estilo; se restablece el estilo por defecto abajo)
from estilo import nombre
from rutas import FIGURAS, LIBRO, RESULTADOS

plt.style.use("default")
mpl.rcParams.update({"savefig.bbox": "tight", "savefig.dpi": 300, "font.size": 10,
                     "axes.formatter.use_locale": False})

ANCHO, ALTO = 5.2, 3.2  # pulgadas; en LaTeX se insertan con width=0.8\linewidth
SALIDA = FIGURAS / "libro"
SALIDA.mkdir(exist_ok=True)
leer = lambda n: json.loads((RESULTADOS / n).read_text(encoding="utf-8"))
cal = leer("07_calibracion.json")
U, M = cal["elegida"]["umbral"], cal["elegida"]["margen"]
pct = FuncFormatter(lambda v, _: f"{100 * v:g}".replace(".", ",") + " %")
num = FuncFormatter(lambda v, _: f"{v:g}".replace(".", ","))
coma = lambda x, d=2: f"{x:.{d}f}".replace(".", ",")


def guardar(fig, archivo):
    for ext in ("pdf", "png"):
        fig.savefig(SALIDA / f"{archivo}.{ext}")
    plt.close(fig)


def procedimiento():
    """Diagrama del procedimiento: etapas del pipeline, alternativas comparadas, bases y métricas."""
    etapas = [("Detección", "SCRFD\nBlazeFace\nHaar Cascade", "WIDER FACE", "Precisión, recall,\nF1 y AP"),
              ("Alineación", "Mínimos cuadrados\nRANSAC", "LFW, CFP-FP", "Exactitud"),
              ("Extracción", "MobileFaceNet\nEdgeFace-XS\nGhostFaceNet V1", "LFW, CFP-FP", "Exactitud y TAR"),
              ("Decisión", "Umbral, margen\ny fotos de registro", "LFW, FairFace", "TPIR y FPIR")]
    fig, ax = plt.subplots(figsize=(7.4, 3.2))
    ax.set_xlim(-0.75, 4); ax.set_ylim(0, 4); ax.axis("off")
    filas = ((2.45, "Se compara"), (1.45, "Datos"), (0.6, "Métricas"))
    for y, titulo in filas:  # rótulos de fila una sola vez, a la izquierda, con una línea tenue
        ax.text(-0.05, y, titulo, ha="right", va="center", fontsize=9, color="0.35", style="italic")
        ax.plot([-0.7, 3.98], [y + 0.45, y + 0.45], color="0.85", lw=0.8)
    for i, (etapa, *celdas) in enumerate(etapas):
        x = i + 0.08
        ax.add_patch(FancyBboxPatch((x, 3.2), 0.84, 0.55, boxstyle="round,pad=0.02", fc="#dbe9f6", ec="#1f77b4"))
        ax.text(x + 0.42, 3.47, etapa, ha="center", va="center", fontsize=10, weight="bold")
        for (y, _), cuerpo in zip(filas, celdas):
            ax.text(x + 0.42, y, cuerpo, ha="center", va="center", fontsize=8.5)
        if i < len(etapas) - 1:
            ax.annotate("", xy=(x + 1.06, 3.47), xytext=(x + 0.88, 3.47),
                        arrowprops=dict(arrowstyle="-|>", color="#1f77b4", lw=1.2))
    guardar(fig, "libro_procedimiento")


def pr_detectores():
    c = np.load(RESULTADOS / "01b_rostros_grandes_curvas.npz")
    fig, ax = plt.subplots(figsize=(ANCHO, ALTO))
    for d in ("SCRFD-500M", "BlazeFace short-range", "BlazeFace full-range", "Haar Cascade"):
        r, p = c[f"{d}|20%|recall"], c[f"{d}|20%|precision"]
        k = r > 0
        ax.plot(r[k], p[k], label=nombre(d))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1.02)
    ax.xaxis.set_major_formatter(pct); ax.yaxis.set_major_formatter(pct)
    ax.set_xlabel("Recall"); ax.set_ylabel("Precisión"); ax.grid(True, alpha=0.3)
    ax.legend(loc="lower left")
    guardar(fig, "libro_pr_detectores")


def roc_extractores():
    c = np.load(RESULTADOS / "02_extraccion_curvas.npz")
    fig, ax = plt.subplots(figsize=(ANCHO, ALTO))
    for m in ("MobileFaceNet", "EdgeFace-XS", "GhostFaceNet V1"):
        far, tar = c[f"CFP-FP|{m}|far"], c[f"CFP-FP|{m}|tar"]
        k = far > 0
        ax.plot(far[k], tar[k], label=m)
    ax.set_xscale("log"); ax.set_xlim(1e-4, 1); ax.set_ylim(0.8, 1.0)
    ax.xaxis.set_major_formatter(pct); ax.yaxis.set_major_formatter(pct)
    ax.set_xlabel("FAR"); ax.set_ylabel("TAR"); ax.grid(True, which="both", alpha=0.3)
    ax.legend(loc="lower right")
    guardar(fig, "libro_roc_extractores")


def distancias():
    c = np.load(RESULTADOS / "04_pipeline_app_curvas.npz")
    d, s = c["LFW|dist"], c["LFW|mismo"].astype(bool)
    fig, ax = plt.subplots(figsize=(ANCHO, ALTO))
    bins = np.linspace(0, 1.3, 53)
    ax.hist(d[s], bins, alpha=0.7, label="Misma persona")
    ax.hist(d[~s], bins, alpha=0.7, label="Personas distintas")
    ax.axvline(U, color="k", ls="--", lw=1, label=f"Umbral elegido ({coma(U)})")
    ax.set_xlabel("Distancia coseno"); ax.set_ylabel("Número de pares")
    ax.xaxis.set_major_formatter(num)
    ax.legend()
    guardar(fig, "libro_distancias")


def curva_umbral():
    cu = cal["curva_prueba"]
    u = np.array(sorted(map(float, cu)))
    r = [cu[k] for k in sorted(cu, key=float)]
    fpir = np.array([x["fpir_peor_grupo"] for x in r]); fnir = np.array([x["fnir"] for x in r])
    fig, ax = plt.subplots(figsize=(ANCHO, ALTO))
    k = fpir > 0
    ax.plot(u, fnir, label="Registrados como desconocidos")  # sin la sigla FNIR (autor, 2026-11-20)
    ax.plot(u[k], fpir[k], label="Desconocidos con nombre, peor grupo (FPIR)")
    ax.axhline(0.01, color="gray", ls=":", lw=1, label="Límite de la regla (1 %)")
    ax.axvline(U, color="k", ls="--", lw=1, label=f"Umbral elegido ({coma(U)})")
    ax.set_yscale("log"); ax.set_ylim(5e-4, 1); ax.set_xlim(0.4, 1.0)
    ax.yaxis.set_major_formatter(pct); ax.xaxis.set_major_formatter(num)
    ax.set_xlabel("Umbral de distancia"); ax.set_ylabel("Tasa de error"); ax.grid(True, which="both", alpha=0.3)
    ax.legend(fontsize=8)
    guardar(fig, "libro_curva_umbral")


GRUPOS = {"White": "Blanco", "Black": "Afrodescendiente", "East Asian": "Asiático oriental", "Southeast Asian": "Sudeste asiático",
          "Indian": "Sur de Asia", "Middle Eastern": "Medio Oriente", "Latino_Hispanic": "Latino o hispano"}


def grupos_extractores():
    """Falsas aceptaciones por grupo de FairFace de cada extractor, con un umbral común (FAR global 0,1 %)."""
    dx = leer("05b_diversidad_extractores.json")
    mods = list(dx["extractores"])
    far = {m: dx["extractores"][m]["far_por_grupo"] for m in mods}
    orden = sorted(GRUPOS, key=lambda g: far["MobileFaceNet"][g])
    y, h = np.arange(len(orden)), 0.27
    fig, ax = plt.subplots(figsize=(ANCHO, ALTO + 0.6))
    for i, m in enumerate(mods):
        ax.barh(y + (1 - i) * h, [far[m][g] for g in orden], h, label=m)
    ax.axvline(dx["far_global"], color="gray", ls=":", lw=1, label="FAR del total de los grupos (0,1 %)")
    ax.set_yticks(y, [GRUPOS[g] for g in orden])
    ax.xaxis.set_major_formatter(pct)
    ax.set_xlabel("Falsas aceptaciones (FAR)")
    ax.legend(loc="lower right", fontsize=8)
    guardar(fig, "libro_grupos_extractores")


def grupos():
    """Pipeline completo por grupo de FairFace con la configuración elegida: detección y FPIR."""
    det = leer("05_diversidad.json")["deteccion"]["por_grupo"]
    v = cal["prueba"]["Elegida"]["fpir_por_grupo"]
    orden = sorted(v, key=v.get)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(ANCHO * 1.25, ALTO), sharey=True, gridspec_kw={"wspace": 0.25})
    a1.barh([GRUPOS[g] for g in orden], [det[g]["ok"] for g in orden])
    a1.set_xlim(0, 1); a1.set_xticks([0, 0.5, 1]); a1.xaxis.set_major_formatter(pct)
    a1.set_xlabel("Fotografías con rostro detectado")
    a1.set_title("a)", loc="left"); a2.set_title("b)", loc="left")  # subfiguras citadas así (revisor V4)
    a2.barh([GRUPOS[g] for g in orden], [v[g] for g in orden])
    a2.axvline(0.01, color="gray", ls=":", lw=1)  # límite de la regla, explicado en el pie de figura
    a2.set_xlim(0, 0.012); a2.set_xticks([0, 0.005, 0.01]); a2.xaxis.set_major_formatter(pct)
    a2.set_xlabel("Desconocidos con nombre (FPIR)")
    guardar(fig, "libro_grupos")


def bases_ejemplos():
    """Ejemplos de las cuatro bases para el Cap. 2. Las fotos se eligen con reglas fijas o al azar con
    semilla, nunca a mano. FairFace: un adulto al azar por grupo, rotulado con la categoría de la base."""
    import cv2
    import pandas as pd
    import wider
    from rutas import CFP, FAIRFACE, LFW
    leer_rgb = lambda r: cv2.imread(str(r))[..., ::-1]

    def cuadrada(im, lado=224):  # recorte central, para que todos los retratos midan lo mismo
        h, w = im.shape[:2]
        s = min(h, w)
        y, x = (h - s) // 2, (w - s) // 2
        return cv2.resize(np.ascontiguousarray(im[y:y + s, x:x + s]), (lado, lado))
    escena = next(d[0] for d in wider.cargar() if 6 <= len(d[1]) <= 12)
    ff = pd.read_csv(FAIRFACE / "fairface_label_val.csv")
    ff = ff[ff["age"].isin(["20-29", "30-39", "40-49", "50-59"])]
    rng = np.random.default_rng(0)
    fila_ff = [(GRUPOS[g], FAIRFACE / ff[ff["race"] == g]["file"].iloc[rng.integers((ff["race"] == g).sum())])
               for g in GRUPOS]
    fig = plt.figure(figsize=(7.2, 3.1))
    gs = fig.add_gridspec(2, 7, height_ratios=[1.0, 1.0], hspace=0.3, wspace=0.08)
    arriba = [(gs[0, 0:3], escena, "WIDER FACE"),
              (gs[0, 3], LFW / "Tony_Blair" / "Tony_Blair_0001.jpg", "LFW"),
              (gs[0, 4], LFW / "Tony_Blair" / "Tony_Blair_0002.jpg", "LFW"),
              (gs[0, 5], CFP / "Data" / "Images" / "001" / "frontal" / "01.jpg", "CFP-FP, frente"),
              (gs[0, 6], CFP / "Data" / "Images" / "001" / "profile" / "01.jpg", "CFP-FP, perfil")]
    abajo = [(gs[1, i], ruta, titulo.replace(" ", "\n", 1)) for i, (titulo, ruta) in enumerate(fila_ff)]
    for celda, ruta, titulo in arriba + abajo:
        ax = fig.add_subplot(celda)
        im = leer_rgb(ruta)
        ax.imshow(im if ruta == escena else cuadrada(im)); ax.set_axis_off()
        ax.set_title(titulo, fontsize=7)
    guardar(fig, "libro_bases_ejemplos")


def mosaicos():
    """Los dos mosaicos de fotos, regenerados con el estilo por defecto."""
    casos.guardar = lambda fig, n: (fig.savefig(SALIDA / f"{n}.pdf"), fig.savefig(SALIDA / f"{n}.png"), plt.close(fig))
    casos.deteccion_escena()
    casos.distancias_pares()
    for origen, destino in (("caso_deteccion_escena", "libro_deteccion_casos"),
                            ("caso_distancias_pares", "libro_distancias_pares")):
        for ext in ("pdf", "png"):
            (SALIDA / f"{origen}.{ext}").replace(SALIDA / f"{destino}.{ext}")


def copiar_al_libro():
    for f in SALIDA.glob("libro_*.pdf"):
        shutil.copyfile(f, LIBRO / "figuras" / f.name.replace("libro_", "lab-").replace("_", "-"))


if __name__ == "__main__":
    # pr_detectores se deja para consulta; en el libro repetía la tabla de detectores.
    for f in (procedimiento, roc_extractores, distancias, curva_umbral, grupos_extractores, grupos, mosaicos,
              bases_ejemplos):
        f(); print("OK", f.__name__)
    copiar_al_libro()
    print("Figuras del libro en", SALIDA, "y en", LIBRO / "figuras")
