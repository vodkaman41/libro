"""Genera todas las figuras del libro a partir de resultados/. No calcula nada nuevo.

Salida en figuras/ (PDF para LaTeX y PNG para revisar).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter

from estilo import ANCHO, COLOR, PALETA, TINTA_2, coma, guardar, nombre
from rutas import RESULTADOS

pct = FuncFormatter(lambda v, _: coma(100 * v, 0) + " %")
# Porcentaje sin ceros sobrantes: 0,01 % · 0,1 % · 1 % · 10 % · 100 %
far_fmt = FuncFormatter(lambda v, _: f"{100 * v:.3f}".rstrip("0").rstrip(".").replace(".", ",") + " %")
num = FuncFormatter(lambda v, _: f"{v:g}".replace(".", ","))
leer = lambda n: json.loads((RESULTADOS / n).read_text(encoding="utf-8"))
curvas = lambda n: np.load(RESULTADOS / n)


def deteccion_wider():
    filas = leer("01_deteccion.json")["wider"]
    difs = [("ap_easy", "Fácil"), ("ap_medium", "Media"), ("ap_hard", "Difícil")]
    fig, ax = plt.subplots(figsize=(ANCHO, 2.6))
    ancho = 0.8 / len(filas)
    for i, f in enumerate(filas):
        x = np.arange(len(difs)) + (i - (len(filas) - 1) / 2) * ancho
        v = [f[k] for k, _ in difs]
        ax.bar(x, v, ancho * 0.9, color=COLOR[f["detector"]], label=nombre(f["detector"]))
        for xi, vi in zip(x, v):
            ax.text(xi, vi + 0.015, coma(100 * vi, 0), ha="center", va="bottom", fontsize=7, color=TINTA_2)
    ax.set_xticks(range(len(difs)), [n for _, n in difs])
    ax.set_xlabel("Dificultad de WIDER FACE (validación)")
    ax.set_ylabel("Precisión media (AP)")
    ax.yaxis.set_major_formatter(pct); ax.set_ylim(0, 1.05); ax.grid(axis="x", visible=False)
    ax.legend(ncol=2, loc="lower center", bbox_to_anchor=(0.5, 1.0))
    guardar(fig, "fig_deteccion_wider")


def _roc(ax, c, prefijo, nombres, titulo):
    for n in nombres:
        far, tar = c[f"{prefijo}|{n}|far"], c[f"{prefijo}|{n}|tar"]
        m = far > 0
        ax.plot(far[m], tar[m], color=COLOR[n], label=n)
    ax.set_xscale("log"); ax.set_xlim(1e-4, 1); ax.xaxis.set_major_formatter(far_fmt)
    ax.yaxis.set_major_formatter(pct)
    ax.set_xlabel("Tasa de falsa aceptación (FAR)"); ax.set_title(titulo)


def extractores_roc():
    c = curvas("02_extraccion_curvas.npz")
    nombres = ["MobileFaceNet", "EdgeFace-XS", "GhostFaceNet V1"]
    fig, axs = plt.subplots(1, 2, figsize=(ANCHO, 2.7))
    _roc(axs[0], c, "LFW", nombres, "LFW"); axs[0].set_ylim(0.9, 1.002)
    _roc(axs[1], c, "CFP-FP", nombres, "CFP-FP (frontal contra perfil)"); axs[1].set_ylim(0.4, 1.0)
    axs[0].set_ylabel("Tasa de aceptación verdadera (TAR)")
    axs[1].legend(loc="lower right")
    fig.subplots_adjust(wspace=0.35)
    guardar(fig, "fig_extractores_roc")


def canales():
    """ROC en CFP-FP del modelo del teléfono con y sin los dos errores de integración de la app."""
    c = curvas("03_modelo_app_curvas.npz")
    casos = [("Flujo básico", PALETA[0], "-"), ("Orden de colores de la app", PALETA[1], "--"),
             ("Alineación de la app", PALETA[2], "-."), ("Los dos, como la app actual", TINTA_2, ":")]
    fig, ax = plt.subplots(figsize=(ANCHO * 0.7, 2.8))
    for n, col, ls in casos:
        far, tar = c[f"CFP-FP|{n}|far"], c[f"CFP-FP|{n}|tar"]
        m = far > 0
        ax.plot(far[m], tar[m], color=col, ls=ls, label=n)
    ax.set_xscale("log"); ax.set_xlim(1e-4, 1); ax.set_ylim(0.4, 1)
    ax.xaxis.set_major_formatter(far_fmt); ax.yaxis.set_major_formatter(pct)
    ax.set_xlabel("FAR"); ax.set_ylabel("TAR")
    ax.legend(loc="lower right", fontsize=7)
    guardar(fig, "fig_integracion_app")


def distancias_app():
    c = curvas("04_pipeline_app_curvas.npz")
    fig, axs = plt.subplots(1, 2, figsize=(ANCHO, 2.7), sharey=False)
    for ax, prot in zip(axs, ("LFW", "CFP-FP")):
        d, s = c[f"{prot}|dist"], c[f"{prot}|mismo"].astype(bool)
        bins = np.linspace(0, 1.4, 57)
        ax.hist(d[s], bins, color=PALETA[0], alpha=0.75, label="Misma persona", edgecolor="white", linewidth=0.5)
        ax.hist(d[~s], bins, color=PALETA[1], alpha=0.75, label="Personas distintas", edgecolor="white", linewidth=0.5)
        ax.set_title(prot, pad=4); ax.set_xlabel("Distancia coseno"); ax.grid(axis="x", visible=False)
        ax.xaxis.set_major_formatter(num)
    axs[0].set_ylabel("Número de pares")
    fig.legend(*axs[0].get_legend_handles_labels(), loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.07))
    guardar(fig, "fig_distancias_app")


def _identificacion():
    ide = leer("04_pipeline_app.json")["identificacion"]
    r = sorted(((float(u), x) for u, x in ide.items()), key=lambda t: t[0])
    return np.array([u for u, _ in r]), np.array([x["fpir"] for _, x in r]), np.array([x["fnir"] for _, x in r])


def umbral_identificacion():
    u, fpir, fnir = _identificacion()
    fig, ax = plt.subplots(figsize=(ANCHO, 2.8))
    m = fpir > 0
    ax.plot(u[m], fpir[m], color=PALETA[0], label="Extraño recibe un nombre (FPIR)")
    ax.plot(u, fnir, color=PALETA[1], ls="--", label="Registrado queda como desconocido")
    ax.set_yscale("log"); ax.set_ylim(1e-3, 1); ax.yaxis.set_major_formatter(far_fmt)
    ax.xaxis.set_major_formatter(num)
    ax.set_xlabel("Umbral de distancia (margen 10 %)"); ax.set_ylabel("Tasa de error")
    ax.legend(fontsize=8)
    guardar(fig, "fig_umbral_identificacion")


def det_identificacion():
    """Curva DET de identificación abierta (Wang y Deng 2021, §5.3; NIST FRVT parte 2)."""
    u, fpir, fnir = _identificacion()
    fig, ax = plt.subplots(figsize=(ANCHO * 0.62, 3.0))
    m = (fpir > 0) & (fnir > 0)
    ax.plot(fpir[m], fnir[m], color=PALETA[0])
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.xaxis.set_major_formatter(far_fmt); ax.yaxis.set_major_formatter(far_fmt)
    # 0,01 % es el piso de resolución: 200 repeticiones × 50 extraños = 10 000 búsquedas.
    ax.set_xlabel("Extraño recibe un nombre (FPIR)"); ax.set_ylabel("Registrado como desconocido (FNIR)")
    guardar(fig, "fig_det_identificacion")


def diversidad():
    fa = leer("05_diversidad.json")["falsas_aceptaciones"]["por_grupo"]
    grupos = sorted(fa, key=lambda g: fa[g]["far_Equilibrada"])
    fig, axs = plt.subplots(1, 2, figsize=(ANCHO, 2.6), sharey=True)
    y = np.arange(len(grupos))
    for ax, clave, titulo in ((axs[0], "far_Equilibrada", "Umbral 0,84"), (axs[1], "far_Estricta", "Umbral 0,70")):
        x = [fa[g][clave] for g in grupos]
        ax.hlines(y, 0, x, color=PALETA[0], lw=1.6); ax.plot(x, y, "o", color=PALETA[0], ms=5)
        for xi, yi in zip(x, y):
            ax.text(xi, yi, "  " + coma(100 * xi, 2) + " %", va="center", fontsize=7, color=TINTA_2)
        ax.set_title(titulo); ax.xaxis.set_major_formatter(far_fmt); ax.set_xlim(0, max(max(x) * 1.45, 1e-4))
        ax.grid(axis="y", visible=False)
    axs[0].set_yticks(y, [nombre(g) for g in grupos])
    fig.supxlabel("Falsa aceptación entre dos personas distintas del mismo grupo (FAR)", fontsize=9, y=-0.04)
    guardar(fig, "fig_diversidad_far")


if __name__ == "__main__":
    for f in (deteccion_wider, extractores_roc, canales, distancias_app, umbral_identificacion, det_identificacion,
              diversidad):
        try:
            f(); print("OK", f.__name__)
        except FileNotFoundError as e:
            print("FALTA", f.__name__, e.filename)
