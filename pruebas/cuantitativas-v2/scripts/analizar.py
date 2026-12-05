"""Análisis del banco de 4.3, versión 2 (una corrida, galería de 10, fotos ideales).

Uso (desde la raíz de "trabajo de grado"):  py pruebas/cuantitativas-v2/scripts/analizar.py
Lee corridas/corrida1/ (presentación, app.db, voz.txt, diagnóstico), reloj.txt y ram/ si existe.
Escribe resultados/resultados-4.3.md, resultados/por_foto.csv y libro/figuras/banco-distancias.pdf/png.
"""
import csv
import json
import math
import re
import sqlite3
import statistics
from collections import Counter
from datetime import datetime
from pathlib import Path

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter

RAIZ = Path(__file__).resolve().parents[3]
BASE = RAIZ / "pruebas/cuantitativas-v2"
CORRIDA = BASE / "corridas/corrida1"
SALIDA = BASE / "resultados"
FIGURAS = RAIZ / "libro/figuras"
UMBRAL = 0.67
TRAS_FOTO_MS = 500  # una lectura puede llegar hasta ~0,5 s después de apagarse la foto
GRUPOS = ["White", "Black", "Latino_Hispanic", "East Asian", "Southeast Asian", "Indian", "Middle Eastern"]


def wilson(k, n, z=1.96):
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return p, max(0.0, c - m), min(1.0, c + m)


def fmt(k, n):
    p, lo, hi = wilson(k, n)
    s = f"{k}/{n} = {100 * p:.2f} % [{100 * lo:.2f}, {100 * hi:.2f}]"
    return s + (f" (regla del tres < {300 / n:.2f} %)" if k == 0 else "")


def med_p90(v):
    return (statistics.median(v), float(np.percentile(v, 90)), len(v)) if v else (math.nan, math.nan, 0)


def desfase():
    """Desfase teléfono - PC como recta entre las mediciones de reloj.txt."""
    pts = []
    for linea in (BASE / "reloj.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"(\S+) desfase_tel_menos_pc_ms=(-?\d+)", linea)
        if m:
            pts.append((datetime.fromisoformat(m.group(1)).timestamp() * 1000, int(m.group(2))))
    t, d = np.array(pts, float).T
    b, a = np.polyfit(t, d, 1)
    return (lambda x: a + b * x), pts


def main():
    SALIDA.mkdir(exist_ok=True)
    des, pts_reloj = desfase()
    a_pc = lambda tel: tel - des(tel)
    nombres = [r["nombre"] for r in csv.DictReader(open(BASE / "seleccion.csv", encoding="utf-8"))]
    fotos = list(csv.DictReader(open(next(CORRIDA.glob("presentacion_*.csv")), encoding="utf-8")))
    db = sqlite3.connect(next(CORRIDA.glob("db_*/databases/app.db")))
    id_nombre = dict(db.execute("SELECT idPersona, nombre FROM personas"))
    log = [(a_pc(t), res, id_nombre.get(i), dist, lat) for t, res, i, dist, lat in
           db.execute("SELECT timestamp, resultado, idPersona, distancia, latenciaMs FROM log")]
    rech = [(a_pc(t), tipo) for t, tipo in db.execute("SELECT timestamp, tipoRechazo FROM log_rechazos")]
    voz = []
    for linea in open(CORRIDA / "voz.txt", encoding="utf-8"):
        m = re.match(r"\s*([\d.]+).*Empieza a decir: (.*)", linea)
        if m:
            voz.append((a_pc(float(m.group(1)) * 1000), m.group(2).strip()))
    diag = [json.loads(l) for m in CORRIDA.glob("diagnostico_*/files/diagnostico/reconocimiento/*/manifiesto.jsonl")
            for l in open(m, encoding="utf-8")]
    for e in diag:
        e["t"] = a_pc(e["timestamp"])

    en = lambda t, f: int(f["inicio_ms"]) <= t <= int(f["fin_ms"]) + TRAS_FOTO_MS
    con_nombres = lambda x: [n for n in nombres if re.search(rf"\b{re.escape(n)}\b", x)]
    t0, t1 = int(fotos[0]["inicio_ms"]), int(fotos[-1]["fin_ms"]) + TRAS_FOTO_MS

    etapas = {k: [] for k in ("deteccion", "calidad", "preproceso", "inferencia", "decision", "comprobacion")}
    for e in diag:
        if not t0 <= e["t"] <= t1:
            continue
        et = e.get("etapa")
        if et == "DETECCION":
            etapas["deteccion"].append(e["tiempoDeteccionMlkitMs"])
        elif et == "EMBEDDING":
            etapas["calidad"].append(e["tiempoLumaMs"] + e["tiempoLaplacianoMs"])
            etapas["preproceso"].append(e["tiempoPreprocesoMs"])
            etapas["inferencia"].append(e["tiempoInferenciaMs"])
        elif et == "MATCH":
            etapas["decision"].append(e["duracionMs"])
    etapas["comprobacion"] = [r[4] for r in log if t0 <= r[0] <= t1 and r[4] is not None]

    filas, gen, imp, gen_otro = [], [], [], []
    for f in fotos:
        a, b = int(f["inicio_ms"]), int(f["fin_ms"])
        reg = f["tipo"] == "registrado"
        lec = [r for r in log if en(r[0], f)]
        dichos = [(t - a, x) for t, x in voz if a <= t < b + 300 and x != "No veo a nadie"]
        nom = [(t, n) for t, x in dichos for n in con_nombres(x)]
        no_conozco = [t for t, x in dichos if "no conozco" in x]
        if reg:
            otros = [n for _, n in nom if n != f["nombre"]]
            propios = [t for t, n in nom if n == f["nombre"]]
            anuncio = "equivocado" if otros else "correcto" if propios else "desconocido" if no_conozco else "sin respuesta"
            t_aviso = propios[0] if anuncio == "correcto" else None
        else:
            anuncio = "con nombre" if nom else "desconocido" if no_conozco else "sin respuesta"
            t_aviso = no_conozco[0] if anuncio == "desconocido" else None
        for e in diag:
            if e.get("etapa") == "MATCH" and "distancia" in e and en(e["t"], f):
                if not reg:
                    imp.append(e["distancia"])
                elif e.get("nombre") == f["nombre"]:
                    gen.append(e["distancia"])
                else:
                    gen_otro.append(e["distancia"])
        motivo = ""
        if not lec:
            rs = Counter(r[1] for r in rech if en(r[0], f))
            det = any(e.get("etapa") == "DETECCION" and en(e["t"], f) for e in diag)
            motivo = rs.most_common(1)[0][0] if rs else ("detectado, sin lectura" if det else "sin detección")
        filas.append({
            "indice": f["indice"], "foto": f["foto"].split("/")[-1], "tipo": f["tipo"], "nombre": f["nombre"],
            "grupo": f["grupo"], "lecturas": len(lec),
            "lect_ok": sum(r[1] == "conocido" and r[2] == f["nombre"] for r in lec) if reg else "",
            "lect_con_nombre": sum(r[1] == "conocido" for r in lec),
            "dist_min": min((r[3] for r in lec if r[3] is not None), default=""),
            "anuncio": anuncio, "t_aviso_ms": "" if t_aviso is None else round(t_aviso),
            "dicho": " | ".join(x for _, x in dichos), "motivo_sin_lectura": motivo})

    with open(SALIDA / "por_foto.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)

    R = [f for f in filas if f["tipo"] == "registrado"]
    D = [f for f in filas if f["tipo"] == "desconocido"]
    cuenta = lambda fs, v: sum(f["anuncio"] == v for f in fs)
    lec_R, lec_D = sum(f["lecturas"] for f in R), sum(f["lecturas"] for f in D)
    m3 = med_p90([f["t_aviso_ms"] for f in R if f["t_aviso_ms"] != ""])
    m3d = med_p90([f["t_aviso_ms"] for f in D if f["t_aviso_ms"] != ""])

    L = ["# Resultados de 4.3, versión 2", "",
         f"Generado por `scripts/analizar.py` el {datetime.now():%Y-%m-%d %H:%M}. Detalle por foto en `por_foto.csv`.", "",
         f"Fotos presentadas: {len(filas)} ({len(R)} registrados, {len(D)} desconocidos). "
         f"Reloj: {len(pts_reloj)} mediciones, desfase ajustado por recta.", "",
         "## Por anuncio", "",
         f"- TPIR (nombre correcto): {fmt(cuenta(R, 'correcto'), len(R))}",
         f"- Nombre equivocado: {fmt(cuenta(R, 'equivocado'), len(R))}",
         f"- Registrado dicho desconocido: {fmt(cuenta(R, 'desconocido'), len(R))}",
         f"- Registrado sin respuesta: {fmt(cuenta(R, 'sin respuesta'), len(R))}",
         f"- FPIR (desconocido con nombre): {fmt(cuenta(D, 'con nombre'), len(D))}",
         f"- Desconocido dicho desconocido: {fmt(cuenta(D, 'desconocido'), len(D))}",
         f"- Desconocido sin respuesta: {fmt(cuenta(D, 'sin respuesta'), len(D))}", "",
         "## Por lectura", "",
         f"- TPIR: {fmt(sum(f['lect_ok'] for f in R), lec_R)}",
         f"- Nombre equivocado: {fmt(sum(f['lect_con_nombre'] - f['lect_ok'] for f in R), lec_R)}",
         f"- FPIR: {fmt(sum(f['lect_con_nombre'] for f in D), lec_D)}", "",
         "## Fallos de registrados", ""]
    L += [f"- {f['indice']} {f['foto']} {f['nombre']}: {f['anuncio']}, {f['lecturas']} lecturas, dist mín {f['dist_min']}, "
          f"dicho «{f['dicho']}», {f['motivo_sin_lectura']}" for f in R if f["anuncio"] != "correcto"]
    L += ["", "## Desconocidos sin respuesta o con nombre", ""]
    L += [f"- {f['indice']} {f['foto']} {f['grupo']}: {f['anuncio']}, {f['lecturas']} lecturas, {f['motivo_sin_lectura']}, "
          f"dicho «{f['dicho']}»" for f in D if f["anuncio"] != "desconocido"]
    L += ["", "## Por grupo de FairFace", ""]
    L += [f"- {g}: con nombre {cuenta([f for f in D if f['grupo'] == g], 'con nombre')}, sin respuesta "
          f"{cuenta([f for f in D if f['grupo'] == g], 'sin respuesta')} de {sum(f['grupo'] == g for f in D)}" for g in GRUPOS]
    L += ["", "## Por persona (correctos de 10)", ""]
    L += [f"- {n}: {cuenta([f for f in R if f['nombre'] == n], 'correcto')}" for n in nombres]
    L += ["", "## Tiempos (mediana / p90 / n)", "",
          f"- Hasta que empieza el nombre (M3): {m3[0]:.0f} / {m3[1]:.0f} ms / {m3[2]}",
          f"- Hasta que empieza 'no conozco': {m3d[0]:.0f} / {m3d[1]:.0f} ms / {m3d[2]}"]
    L += [f"- Etapa {k}: {v[0]:.1f} / {v[1]:.1f} ms / {v[2]}" for k, v in ((k, med_p90(v)) for k, v in etapas.items())]
    L += ["", "## Distancias (diagnóstico, etapa MATCH)", "",
          f"- Registrados, candidato correcto: {len(gen)} lecturas, mediana {np.median(gen):.3f}, máx {max(gen):.3f}, "
          f"sobre el umbral {sum(np.array(gen) > UMBRAL)}",
          f"- Registrados, candidato de otra persona: {len(gen_otro)}",
          f"- Desconocidos: {len(imp)} lecturas, mediana {np.median(imp):.3f}, mín {min(imp):.3f}, "
          f"bajo el umbral {sum(np.array(imp) <= UMBRAL)}"]

    serie = BASE / "ram/ram_serie.txt"
    if serie.exists():
        kb = np.array([int(l.split()[1]) for l in serie.read_text().splitlines() if l.strip()])
        L += ["", f"## RAM", "", f"- PSS: pico {kb.max() / 1024:.0f} MB, mediana {np.median(kb) / 1024:.0f} MB, {len(kb)} muestras"]
    else:
        L += ["", "## RAM", "", "- Pendiente (paso 5 del protocolo)."]
    (SALIDA / "resultados-4.3.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    figura(np.array(gen), np.array(imp))


def figura(gen, imp):
    """Mismo estilo que las figuras lab-* del Cap. 3."""
    plt.style.use("default")
    mpl.rcParams.update({"savefig.bbox": "tight", "savefig.dpi": 300, "font.size": 10,
                         "axes.formatter.use_locale": False})
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    bins = np.linspace(0.2, 1.0, 41)
    ax.hist(gen, bins, alpha=0.7, label="Registrados")
    ax.hist(imp, bins, alpha=0.7, label="Desconocidos")
    ax.axvline(UMBRAL, color="k", ls="--", lw=1, label="Umbral (0,67)")
    ax.set_xlabel("Distancia coseno")
    ax.set_ylabel("Número de lecturas")
    ax.set_xticks([0.2, 0.4, 0.6, 0.8, 1.0])
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}".replace(".", ",")))
    ax.legend(fontsize=8)
    for ext in ("pdf", "png"):
        fig.savefig(FIGURAS / f"banco-distancias.{ext}")
    plt.close(fig)


if __name__ == "__main__":
    main()
