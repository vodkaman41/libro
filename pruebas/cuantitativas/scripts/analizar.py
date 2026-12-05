"""Análisis del banco de 4.3: tasas, tiempos, curva DET, RAM y el Excel para el libro.

Uso: py dev/banco43/analizar.py
Lee pruebas/cuantitativas/ (corridas/, ram/, reloj.txt, seleccion.csv) y escribe
pruebas/cuantitativas/resultados/: resultados-4.3.xlsx, resultados-4.3.md y figuras/.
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

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Font

REPO = Path(__file__).resolve().parents[2]
BASE = REPO / "pruebas/cuantitativas"
SALIDA = BASE / "resultados"
EXCLUIDOS = {"P10"}          # registro que no corresponde a su fotografía
UMBRAL, MARGEN = 0.67, 0.20  # configuración por defecto (Normal)
TRAS_FOTO_MS = 500           # una lectura llega hasta ~0,5 s después de apagarse la foto
CORRIDAS = [  # (nombre, carpeta, galería, fondo, válida)
    ("galeria10", "galeria10", 10, "gris", True),
    ("galeria30", "galeria30_gris", 30, "gris", True),
    ("galeria30_negro", "galeria30_negro|galeria30", 30, "negro", False),
]
GRUPOS = ["White", "Black", "Latino_Hispanic", "East Asian", "Southeast Asian", "Indian", "Middle Eastern"]


# ---------- utilidades ----------
def wilson(k, n, z=1.96):
    if n == 0:
        return (math.nan, math.nan, math.nan)
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return (p, max(0.0, c - m), min(1.0, c + m))


def tasa(k, n):
    p, lo, hi = wilson(k, n)
    regla3 = 3 / n if k == 0 and n else None
    return {"k": k, "n": n, "p": p, "lo": lo, "hi": hi, "regla3": regla3}


def pct(x):
    return "-" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{100 * x:.1f} %"


def fmt_tasa(t):
    s = f"{t['k']}/{t['n']} = {pct(t['p'])} [{pct(t['lo'])}, {pct(t['hi'])}]"
    return s + (f" (regla del tres: < {pct(t['regla3'])})" if t["regla3"] is not None else "")


def mediana_p90(v):
    v = sorted(v)
    if not v:
        return (None, None, 0)
    return (statistics.median(v), float(np.percentile(v, 90)), len(v))


def reloj():
    """Desfase teléfono - PC como recta en el tiempo: el reloj del teléfono se atrasa ~3 ms/min."""
    puntos = []
    for linea in (REPO / "pruebas/reloj.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"(\S+) desfase_tel_menos_pc_ms=(-?\d+) ida_vuelta_ms=(\d+)", linea)
        if not m:
            continue
        t = datetime.fromisoformat(m.group(1)).timestamp() * 1000
        if t >= datetime.fromisoformat("2026-11-24T22:00:00-05:00").timestamp() * 1000:
            puntos.append((t, int(m.group(2))))
    t, d = np.array(puntos, dtype=float).T
    b, a = np.polyfit(t, d, 1)
    return (lambda tel_ms: a + b * tel_ms), puntos, b * 60000


# ---------- una corrida ----------
def analizar_corrida(nombre, carpeta, galeria, fondo, desfase, nombres_todos):
    d = next(BASE / "corridas" / c for c in carpeta.split("|") if (BASE / "corridas" / c).exists())
    fotos = list(csv.DictReader(open(next(d.glob("presentacion_*.csv")), encoding="utf-8")))
    fotos = [f for f in fotos if f["codigo"] not in EXCLUIDOS]
    db = sqlite3.connect(next(d.glob("db_*/databases/app.db")))
    id_nombre = dict(db.execute("SELECT idPersona, nombre FROM personas"))
    a_pc = lambda tel: tel - desfase(tel)
    log = [(a_pc(t), res, id_nombre.get(i), dist, lat) for t, res, i, dist, lat in
           db.execute("SELECT timestamp, resultado, idPersona, distancia, latenciaMs FROM log")]
    rech = [(a_pc(t), tipo, yaw, pitch, roll) for t, tipo, yaw, pitch, roll in
            db.execute("SELECT timestamp, tipoRechazo, yaw, pitch, roll FROM log_rechazos")]
    voz = []
    for linea in open(d / "voz.txt", encoding="utf-8"):
        m = re.match(r"\s*([\d.]+).*Empieza a decir: (.*)", linea)
        if m:
            voz.append((a_pc(float(m.group(1)) * 1000), m.group(2).strip()))
    diag = [json.loads(l) for m in d.glob("diagnostico_*/files/diagnostico/reconocimiento/*/manifiesto.jsonl")
            for l in open(m, encoding="utf-8")]
    for e in diag:
        e["t"] = a_pc(e["timestamp"])

    def en(t, f):
        return int(f["inicio_ms"]) <= t <= int(f["fin_ms"]) + TRAS_FOTO_MS

    def nombres_en(texto):
        return [n for n in nombres_todos if re.search(rf"\b{re.escape(n)}\b", texto)]

    filas, lecturas_det, tiempos = [], [], {k: [] for k in
        ("deteccion", "calidad", "preproceso", "inferencia", "decision", "comprobacion_diag", "comprobacion_log")}
    t0, t1 = int(fotos[0]["inicio_ms"]), int(fotos[-1]["fin_ms"]) + TRAS_FOTO_MS
    for e in diag:
        if not t0 <= e["t"] <= t1:
            continue
        et = e.get("etapa")
        if et == "DETECCION": tiempos["deteccion"].append(e["tiempoDeteccionMlkitMs"])
        elif et == "EMBEDDING":
            tiempos["calidad"].append(e["tiempoLumaMs"] + e["tiempoLaplacianoMs"])
            tiempos["preproceso"].append(e["tiempoPreprocesoMs"])
            tiempos["inferencia"].append(e["tiempoInferenciaMs"])
        elif et == "MATCH":
            tiempos["decision"].append(e["duracionMs"])
            tiempos["comprobacion_diag"].append(e["latenciaTotalMs"])

    for f in fotos:
        a, b = int(f["inicio_ms"]), int(f["fin_ms"])
        lec = [r for r in log if en(r[0], f)]
        tiempos["comprobacion_log"] += [r[4] for r in lec]
        dichos = [(t - a, x) for t, x in voz if a <= t < b + 300 and x != "No veo a nadie"]
        nadie = [t - b for t, x in voz if b <= t <= b + 3000 and x == "No veo a nadie"]
        con_nombre = [(t, n) for t, x in dichos for n in nombres_en(x)]
        no_conozco = [t for t, x in dichos if "no conozco" in x]
        reg = f["tipo"] == "registrado"
        if reg:
            otros = [n for _, n in con_nombre if n != f["nombre"]]
            propios = [t for t, n in con_nombre if n == f["nombre"]]
            anuncio = ("equivocado" if otros else "correcto" if propios
                       else "desconocido" if no_conozco else "sin respuesta")
            m1 = propios[0] if propios and not otros else None
            primero = bool(dichos) and f["nombre"] in nombres_en(dichos[0][1])
        else:
            anuncio = "con nombre" if con_nombre else "desconocido" if no_conozco else "sin respuesta"
            m1 = no_conozco[0] if anuncio == "desconocido" else None
            primero = None
        motivo = ""
        if not lec:
            rs = Counter(r[1] for r in rech if en(r[0], f))
            detect = any(e.get("etapa") == "DETECCION" and en(e["t"], f) for e in diag)
            motivo = rs.most_common(1)[0][0] if rs else ("detectado, sin lectura" if detect else "sin detección")
        por_lectura = Counter(
            ("correcta" if r[1] == "conocido" and r[2] == f["nombre"] else "nombre equivocado" if r[1] == "conocido"
             else "desconocido") if reg else ("con nombre" if r[1] == "conocido" else "desconocido") for r in lec)
        for e in diag:
            if e.get("etapa") == "MATCH" and en(e["t"], f) and "distancia" in e:
                lecturas_det.append((reg, e.get("nombre") == f["nombre"], e["distancia"], e.get("segundaDistancia")))
        filas.append({
            "corrida": nombre, "indice": int(f["indice"]), "foto": f["foto"].split("/")[-1], "tipo": f["tipo"],
            "codigo": f["codigo"], "nombre": f["nombre"], "grupo": f["grupo"], "origen": f["origen"],
            "inicio_pc_ms": a, "lecturas": len(lec), **{f"lect_{k}": v for k, v in por_lectura.items()},
            "dist_min": min((r[3] for r in lec if r[3] is not None), default=None),
            "anuncio": anuncio, "nombre_primero": primero, "dicho": " | ".join(x for _, x in dichos),
            "t_aviso_ms": m1, "t_cambio_ms": nadie[0] if nadie and dichos else None, "motivo_sin_lectura": motivo,
        })

    reg = [f for f in filas if f["tipo"] == "registrado"]
    des = [f for f in filas if f["tipo"] == "desconocido"]
    lr = lambda fs, k: sum(f.get(f"lect_{k}", 0) for f in fs)
    nl = lambda fs: sum(f["lecturas"] for f in fs)
    comparados = [f for f in reg if f["lecturas"]]
    res = {
        "nombre": nombre, "galeria": galeria, "fondo": fondo, "fotos": len(filas),
        "anuncio": {
            "TPIR": tasa(sum(f["anuncio"] == "correcto" for f in reg), len(reg)),
            "TPIR entre comparados": tasa(sum(f["anuncio"] == "correcto" for f in comparados), len(comparados)),
            "Nombre primero (de los correctos)": tasa(sum(bool(f["nombre_primero"]) for f in reg if f["anuncio"] == "correcto"),
                                                     sum(f["anuncio"] == "correcto" for f in reg)),
            "Nombre equivocado": tasa(sum(f["anuncio"] == "equivocado" for f in reg), len(reg)),
            "Registrado dicho desconocido": tasa(sum(f["anuncio"] == "desconocido" for f in reg), len(reg)),
            "Sin respuesta (registrados)": tasa(sum(f["anuncio"] == "sin respuesta" for f in reg), len(reg)),
            "FPIR": tasa(sum(f["anuncio"] == "con nombre" for f in des), len(des)),
            "Sin respuesta (desconocidos)": tasa(sum(f["anuncio"] == "sin respuesta" for f in des), len(des)),
        },
        "lectura": {
            "TPIR": tasa(lr(reg, "correcta"), nl(reg)),
            "Nombre equivocado": tasa(lr(reg, "nombre equivocado"), nl(reg)),
            "FPIR": tasa(lr(des, "con nombre"), nl(des)),
        },
        "fpir_grupo": {g: tasa(sum(f["anuncio"] == "con nombre" for f in des if f["grupo"] == g),
                               sum(f["grupo"] == g for f in des)) for g in GRUPOS},
        "sin_respuesta_grupo": {g: tasa(sum(f["anuncio"] == "sin respuesta" for f in des if f["grupo"] == g),
                                        sum(f["grupo"] == g for f in des)) for g in GRUPOS},
        "motivos": Counter((f["tipo"], f["motivo_sin_lectura"]) for f in filas if f["motivo_sin_lectura"]),
        "m1": mediana_p90([f["t_aviso_ms"] for f in reg if f["t_aviso_ms"] is not None]),
        "m1_desconocido": mediana_p90([f["t_aviso_ms"] for f in des if f["t_aviso_ms"] is not None]),
        "m2": mediana_p90([f["t_cambio_ms"] for f in filas if f["t_cambio_ms"] is not None]),
        "tiempos": {k: mediana_p90(v) for k, v in tiempos.items()},
        "por_persona": {n: "".join({"correcto": "S", "desconocido": "d", "sin respuesta": "-", "equivocado": "X"}[f["anuncio"]]
                                   for f in sorted(reg, key=lambda f: f["origen"]) if f["nombre"] == n)
                        for n in sorted({f["nombre"] for f in reg})},
        "det": lecturas_det,
        "rechazos_pose": [(r[2], r[3], r[4]) for r in rech if t0 <= r[0] <= t1 and r[1] == "pose_invalida"],
    }
    return res, filas


def curva_det(lecturas):
    gen = [(ok, d, s) for es_reg, ok, d, s in lecturas if es_reg]
    imp = [(d, s) for es_reg, _, d, s in lecturas if not es_reg]
    # Solo el umbral: con la regla del margen ningún desconocido pasa a ningún umbral (su primero y su
    # segundo candidato quedan a casi la misma distancia) y la curva no muestra nada.
    pasa = lambda d, s, t: d <= t
    filas = []
    for t in np.round(np.arange(0.30, 1.0001, 0.01), 2):
        fnir = sum(not (ok and pasa(d, s, t)) for ok, d, s in gen) / len(gen)
        fpir = sum(pasa(d, s, t) for d, s in imp) / len(imp)
        filas.append((float(t), fnir, fpir))
    eer = min(filas, key=lambda r: abs(r[1] - r[2]))
    return filas, eer, len(gen), len(imp)


def ram(desfase):
    """Muestras de PSS cada ~2,5 s. Visión hasta la última lectura del log; después, el registro."""
    serie = BASE / "ram/ram_serie.txt"
    if not serie.exists():
        return None
    datos = [tuple(map(int, l.split())) for l in serie.read_text().splitlines() if l.strip()]
    t, kb = np.array(datos).T
    db = sqlite3.connect(next((BASE / "ram").glob("db_*/databases/app.db")))
    fin_vision = db.execute("SELECT max(timestamp) FROM log").fetchone()[0]
    fin_vision = (fin_vision - desfase(fin_vision)) / 1000
    vision, registro = kb[t <= fin_vision + 3], kb[t > fin_vision + 3]
    return {"muestras": len(datos), "pico_mb": kb.max() / 1024, "mediana_mb": float(np.median(kb)) / 1024,
            "pico_vision_mb": vision.max() / 1024, "pico_registro_mb": registro.max() / 1024 if len(registro) else None,
            "serie": datos}


# ---------- salida ----------
def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    (SALIDA / "figuras").mkdir(exist_ok=True)
    desfase, puntos_reloj, deriva = reloj()
    seleccion = list(csv.DictReader(open(BASE / "seleccion.csv", encoding="utf-8")))
    nombres_todos = [s["nombre"] for s in seleccion]
    resultados, todas = [], []
    for c in CORRIDAS:
        r, filas = analizar_corrida(*c[:4], desfase, nombres_todos)
        r["valida"] = c[4]
        resultados.append(r)
        todas += filas
    validas = [r for r in resultados if r["valida"]]
    for r in validas:
        r["det_tabla"], r["eer"], r["n_gen"], r["n_imp"] = curva_det(r["det"])
    mem = ram(desfase)
    almac = (BASE / "almacenamiento.txt").read_text(encoding="utf-8") if (BASE / "almacenamiento.txt").exists() else ""

    # Figuras
    fig, ax = plt.subplots(figsize=(5.5, 4))
    for r in validas:
        t, fnir, fpir = np.array(r["det_tabla"]).T
        ax.plot(100 * fpir, 100 * fnir, label=f"Galería de {r['galeria']}")
        op = next(x for x in r["det_tabla"] if abs(x[0] - UMBRAL) < 1e-6)
        ax.plot(100 * op[2], 100 * op[1], "o", color=ax.lines[-1].get_color())
    ax.set_xlim(0, 5); ax.set_ylim(0, 10)
    ax.set_xlabel("FPIR por lectura (%)"); ax.set_ylabel("FNIR por lectura (%)")
    ax.set_title("Curva DET en el teléfono, solo umbral (punto: 0,67)"); ax.legend(); ax.grid(alpha=.3)
    fig.tight_layout(); fig.savefig(SALIDA / "figuras/det.png", dpi=200); plt.close(fig)

    fig, ax = plt.subplots(figsize=(5.5, 4))
    r10 = validas[0]
    gen = [d for es, ok, d, s in r10["det"] if es and ok]
    imp = [d for es, ok, d, s in r10["det"] if not es]
    ax.hist(gen, bins=40, range=(0, 1.2), alpha=.6, label="Registrados (candidato correcto)")
    ax.hist(imp, bins=40, range=(0, 1.2), alpha=.6, label="Desconocidos")
    ax.axvline(UMBRAL, color="k", ls="--", lw=1); ax.set_xlabel("Distancia coseno al más cercano")
    ax.set_ylabel("Lecturas"); ax.set_title("Distancias, galería de 10"); ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(SALIDA / "figuras/distancias.png", dpi=200); plt.close(fig)

    if mem:
        t, kb = np.array(mem["serie"]).T
        fig, ax = plt.subplots(figsize=(6, 3))
        ax.plot((t - t[0]) / 60, kb / 1024); ax.set_xlabel("Minutos"); ax.set_ylabel("PSS (MB)")
        ax.set_title("Memoria de la app"); ax.grid(alpha=.3)
        fig.tight_layout(); fig.savefig(SALIDA / "figuras/ram.png", dpi=200); plt.close(fig)

    # Excel
    wb = Workbook()
    def hoja(titulo, cabecera, filas):
        ws = wb.create_sheet(titulo)
        ws.append(cabecera)
        for c in ws[1]: c.font = Font(bold=True)
        for f in filas: ws.append(list(f))
        for col in ws.columns:
            ws.column_dimensions[col[0].column_letter].width = min(60, max(10, max(len(str(c.value or "")) for c in col) + 2))
        ws.freeze_panes = "A2"
    wb.remove(wb.active)

    r10, r30 = validas
    metas = [
        ("M1", "El nombre empieza a sonar en 2 s o menos desde que aparece el rostro (mediana)",
         f"{r10['m1'][0]:.0f} ms (p90 {r10['m1'][1]:.0f} ms, n={r10['m1'][2]})", r10["m1"][0] <= 2000),
        ("M2", "El aviso cambia en 2 s o menos desde que el rostro desaparece (mediana)",
         f"{r10['m2'][0]:.0f} ms (p90 {r10['m2'][1]:.0f} ms, n={r10['m2'][2]})", r10["m2"][0] <= 2000),
        ("M3", "Una comprobación se procesa en 300 ms o menos (percentil 90)",
         f"p90 {r10['tiempos']['comprobacion_log'][1]:.0f} ms (mediana {r10['tiempos']['comprobacion_log'][0]:.0f} ms)",
         r10["tiempos"]["comprobacion_log"][1] <= 300),
        ("M4", "Se reconoce al menos al 95 % de los registrados, galería de 10 (por anuncio)",
         fmt_tasa(r10["anuncio"]["TPIR"]), r10["anuncio"]["TPIR"]["p"] >= 0.95),
        ("M5", "Menos del 1 % de los desconocidos recibe un nombre, con 95 % de confianza, galería de 10",
         fmt_tasa(r10["anuncio"]["FPIR"]), (r10["anuncio"]["FPIR"]["regla3"] or r10["anuncio"]["FPIR"]["hi"]) < 0.01),
        ("M6", "La batería baja menos de 15 puntos por hora", "No medida (decisión del autor)", None),
        ("M7", "El pico de memoria RAM es menor que 1 GB",
         f"{mem['pico_mb']:.0f} MB (PSS; Visión {mem['pico_vision_mb']:.0f} MB, registro {mem['pico_registro_mb']:.0f} MB)" if mem else "Pendiente", (mem["pico_mb"] < 1024) if mem else None),
    ]
    hoja("Resumen", ["Meta", "Condición", "Medido", "Cumple"],
         [(m, c, v, "-" if ok is None else "Sí" if ok else "No") for m, c, v, ok in metas])

    prec = []
    for r in resultados:
        for modo in ("anuncio", "lectura"):
            for k, t in r[modo].items():
                prec.append((r["nombre"], r["fondo"], "válida" if r["valida"] else "descartada", modo, k,
                             t["k"], t["n"], t["p"], t["lo"], t["hi"], t["regla3"]))
    hoja("Precisión", ["Corrida", "Fondo", "Estado", "Forma", "Tasa", "k", "n", "Valor", "IC95 inf", "IC95 sup",
                       "Regla del tres"], prec)
    hoja("FPIR por grupo", ["Corrida", "Grupo FairFace", "Con nombre", "n", "FPIR", "IC95 sup", "Regla del tres",
                            "Sin respuesta", "% sin respuesta"],
         [(r["nombre"], g, t["k"], t["n"], t["p"], t["hi"], t["regla3"], r["sin_respuesta_grupo"][g]["k"],
           r["sin_respuesta_grupo"][g]["p"]) for r in validas for g, t in r["fpir_grupo"].items()])
    hoja("Tiempos", ["Corrida", "Medida", "Mediana (ms)", "Percentil 90 (ms)", "n"],
         [(r["nombre"], k, *v) for r in resultados for k, v in
          [("M1 hasta el nombre", r["m1"]), ("Hasta 'no conozco'", r["m1_desconocido"]), ("M2 cambio del aviso", r["m2"])]
          + list(r["tiempos"].items())])
    hoja("Sin respuesta", ["Corrida", "Tipo de foto", "Motivo", "Fotos"],
         [(r["nombre"], t, m, n) for r in resultados for (t, m), n in sorted(r["motivos"].items())])
    hoja("Por persona", ["Corrida", "Nombre", "Fotos 2 a 6 (S correcto, d desconocido, - sin respuesta, X equivocado)",
                         "Correctas"],
         [(r["nombre"], n, s, s.count("S")) for r in resultados for n, s in r["por_persona"].items()])
    hoja("DET", ["Corrida", "Umbral", "FNIR por lectura", "FPIR por lectura"],
         [(r["nombre"], *x) for r in validas for x in r["det_tabla"]])
    cab = ["corrida", "indice", "foto", "tipo", "codigo", "nombre", "grupo", "origen", "inicio_pc_ms", "lecturas",
           "lect_correcta", "lect_nombre equivocado", "lect_desconocido", "lect_con nombre", "dist_min", "anuncio",
           "nombre_primero", "dicho", "t_aviso_ms", "t_cambio_ms", "motivo_sin_lectura"]
    hoja("Por fotografía", cab, [[f.get(k) for k in cab] for f in todas])
    hoja("Reloj", ["Hora (ms PC)", "Desfase teléfono - PC (ms)"], puntos_reloj)
    hoja("Almacenamiento y RAM", ["Dato"], [[l] for l in almac.splitlines()] +
         ([[f"RAM: pico {mem['pico_mb']:.0f} MB, mediana {mem['mediana_mb']:.0f} MB, {mem['muestras']} muestras cada 2 s"]]
          if mem else []))
    if mem:
        hoja("RAM serie", ["epoch_s", "PSS_kB"], mem["serie"])
    wb.save(SALIDA / "resultados-4.3.xlsx")

    # Consolidado en Markdown
    L = ["# Resultados de las pruebas cuantitativas (4.3)", "",
         f"Generado por `dev/banco43/analizar.py` el {datetime.now():%Y-%m-%d %H:%M}. Las cifras y tablas completas "
         "están en `resultados-4.3.xlsx`; las figuras en `figuras/`.", "",
         "## Condiciones", "",
         "- Teléfono Samsung SM-A566E (Galaxy A56), Android 16, APK de depuración, configuración por defecto "
         f"(umbral {UMBRAL}, margen {int(MARGEN * 100)} %, Rendimiento Equilibrado, Exigencia Normal).",
         "- Banco con pantalla: fotos de LFW (recorte central de 150×150) y FairFace en un monitor, 3 s por foto "
         "con 1,5 s de pausa, **fondo gris medio** durante toda la corrida. Teléfono en un soporte improvisado, "
         "con el monitor visto algo inclinado.",
         "- Galería: 9 registrados con la cámara desde el monitor + 20 cargados desde su foto con el mismo detector, "
         "alineación y modelo (solo en la galería de 30). Las mismas 400 fotos en las dos corridas (45 consultas de "
         "registrados, 5 por persona, y 350 desconocidos, 50 por grupo de FairFace), en distinto orden.",
         f"- Relojes: desfase teléfono − PC ajustado por recta ({len(puntos_reloj)} mediciones; deriva {deriva:.1f} ms/min).",
         "- Por lectura = cada fila de la tabla `log`. Por anuncio = lo que dijo la app durante la foto "
         "(registro de voz con la hora de inicio de cada aviso).", "",
         "## Metas", "", "| Meta | Condición | Medido | Cumple |", "|---|---|---|---|"]
    L += [f"| {m} | {c} | {v} | {'-' if ok is None else 'Sí' if ok else 'No'} |" for m, c, v, ok in metas]
    L += ["", "## Precisión", "", "| Tasa | Galería de 10 | Galería de 30 |", "|---|---|---|"]
    for modo in ("anuncio", "lectura"):
        for k in r10[modo]:
            L.append(f"| {k} (por {modo}) | {fmt_tasa(r10[modo][k])} | {fmt_tasa(r30[modo][k])} |")
    L += ["", "Curva DET por lectura, solo con el umbral (con la regla del margen ningún desconocido pasa a ningún "
          "umbral). "
          f"EER galería de 10 = {pct(r10['eer'][1])} en umbral {r10['eer'][0]:.2f}; "
          f"galería de 30 = {pct(r30['eer'][1])} en umbral {r30['eer'][0]:.2f}. "
          f"Lecturas genuinas/impostoras: {r10['n_gen']}/{r10['n_imp']} y {r30['n_gen']}/{r30['n_imp']}.", "",
          "### Por persona (galería de 10 / galería de 30)", "",
          "S correcto, d dijo desconocido, - sin respuesta, X nombre equivocado; fotos 2 a 6 en orden.", "",
          "| Persona | Galería de 10 | Galería de 30 |", "|---|---|---|"]
    L += [f"| {n} | {s} | {r30['por_persona'].get(n, '')} |" for n, s in r10["por_persona"].items()]
    L += ["", "### Sin respuesta, por motivo", "", "| Corrida | Tipo | Motivo | Fotos |", "|---|---|---|---|"]
    L += [f"| {r['nombre']} | {t} | {m} | {n} |" for r in validas for (t, m), n in sorted(r["motivos"].items())]
    L += ["", "### FPIR y sin respuesta por grupo de FairFace (galería de 10)", "",
          "| Grupo | Con nombre | Sin respuesta |", "|---|---|---|"]
    L += [f"| {g} | {fmt_tasa(t)} | {fmt_tasa(r10['sin_respuesta_grupo'][g])} |" for g, t in r10["fpir_grupo"].items()]
    L += ["", "## Tiempos", "", "| Medida | Galería de 10 (mediana / p90) | Galería de 30 |", "|---|---|---|"]
    filas_t = [("M1: hasta que empieza a sonar el nombre", "m1"), ("Hasta que empieza 'no conozco'", "m1_desconocido"),
               ("M2: cambio del aviso al apagarse la foto", "m2")]
    for etiqueta, k in filas_t:
        L.append(f"| {etiqueta} | {r10[k][0]:.0f} / {r10[k][1]:.0f} ms (n={r10[k][2]}) | {r30[k][0]:.0f} / {r30[k][1]:.0f} ms |")
    for k, v in r10["tiempos"].items():
        w = r30["tiempos"][k]
        L.append(f"| Etapa: {k} | {v[0]:.0f} / {v[1]:.0f} ms (n={v[2]}) | {w[0]:.0f} / {w[1]:.0f} ms |")
    negro = next(r for r in resultados if not r["valida"])
    L += ["", "## Corrida descartada: fondo negro", "",
          "La primera galería de 30 se presentó con 1,5 s de negro entre fotos. La cámara subía la exposición en el "
          "negro y las primeras lecturas de cada foto salían sobreexpuestas, de modo que la app decía primero "
          "\"Una persona que no conozco\" y después el nombre. Por eso se cambió a fondo gris y se repitieron las "
          "corridas. Datos de la corrida con negro: "
          f"TPIR por anuncio {fmt_tasa(negro['anuncio']['TPIR'])}; nombre primero en "
          f"{fmt_tasa(negro['anuncio']['Nombre primero (de los correctos)'])} de los correctos; "
          f"M1 {negro['m1'][0]:.0f} / {negro['m1'][1]:.0f} ms.", "",
          "## Almacenamiento y memoria", "", "```", almac.strip(), "```", ""]
    L.append(f"RAM (PSS de `dumpsys meminfo` cada ~2,5 s, APK de depuración, con cable): pico {mem['pico_mb']:.0f} MB; "
             f"en Visión durante una corrida {mem['pico_vision_mb']:.0f} MB, en Agregar persona durante un registro "
             f"{mem['pico_registro_mb']:.0f} MB; mediana {mem['mediana_mb']:.0f} MB. Figura `figuras/ram.png`."
             if mem else "RAM: pendiente.")
    (SALIDA / "resultados-4.3.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
