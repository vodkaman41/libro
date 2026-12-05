"""Banco de 4.3, versión 2: elige con semilla fija fotografías en condiciones ideales.

Uso (desde la raíz de "trabajo de grado"):  py pruebas/cuantitativas-v2/scripts/seleccionar.py

Condición ideal, decidida antes de medir: la fotografía tiene un solo rostro según ML Kit (las
detecciones que el autor corrió en el teléfono para el laboratorio, mlkit_lfw.csv y
mlkit_fairface.csv) y ese rostro está casi de frente y con los ojos abiertos, con límites más
estrechos que los del nivel Normal del aplicativo (30, 20 y 25 grados, ojos 0,4), para que la
fotografía siga pasando el filtro después de atravesar el monitor y la cámara.

Sale en pruebas/cuantitativas-v2/: fotos/, seleccion.csv, secuencias.js, presentar.html y
registrar.html. Volver a correrlo da exactamente la misma selección.
"""
import csv
import json
import random
import shutil
from collections import defaultdict
from pathlib import Path

from PIL import Image

SEMILLA = 20261126
RAIZ = Path(__file__).resolve().parents[3]
SALIDA = RAIZ / "pruebas/cuantitativas-v2"
LAB = RAIZ / "Laboratorio reconocimiento facial"
LFW = LAB / "04_datasets/lfw/lfw"
ATRIBUTOS = LAB / "04_datasets/lfw_attributes/lfw_attributes.txt"
FAIRFACE = LAB / "04_datasets/fairface"
MLKIT_LFW = LAB / "final/resultados/mlkit_lfw.csv"
MLKIT_FF = LAB / "final/resultados/mlkit_fairface.csv"
SELECCION_V1 = RAIZ / "pruebas/cuantitativas/seleccion.csv"

# Condición ideal (más estrecha que el nivel Normal: 30, 20, 25 grados y ojos 0,4).
YAW, PITCH, ROLL, OJOS = 15, 10, 15, 0.8
N_PERSONAS, N_CONSULTAS, DESCONOCIDOS_POR_GRUPO = 10, 10, 50
GRUPOS = ["White", "Black", "Latino_Hispanic", "East Asian", "Southeast Asian", "Indian", "Middle Eastern"]
MENORES = {"0-2", "3-9", "10-19"}
# El atributo Male de LFW se equivoca con algunas personas; solo afecta el nombre que se les pone.
CORRECCIONES_GENERO = {"Jennifer_Capriati": False}
# Revisadas a mano: ML Kit las acepta pero el rostro está tapado (2026-11-25).
EXCLUIR_FOTOS = {"Andre_Agassi_0020.jpg"}
USADAS_EN_42 = {"Abdullah_Gul", "Adam_Sandler", "Abdullah_al-Attiyah", "Aaron_Peirsol", "Aaron_Sorkin",
                "Abdoulaye_Wade", "Abel_Pacheco", "Abdullah", "Abdel_Nasser_Assidi"}
HOMBRES = ["Bruno", "Camilo", "Daniel", "Esteban", "Felipe", "Jorge", "Luis", "Manuel", "Pablo",
           "Rafael", "Sergio", "Mateo", "Hugo", "Alberto", "Fernando", "Gonzalo", "Rodrigo", "Santiago",
           "Emilio", "Javier", "Ricardo", "Pedro", "Alfredo", "Enrique", "Gustavo", "Mauricio"]
MUJERES = ["Ana", "Beatriz", "Carolina", "Clara", "Diana", "Elena", "Gloria", "Isabel", "Julia",
           "Laura", "Marta", "Natalia", "Rosa", "Silvia", "Teresa", "Valeria", "Adriana", "Patricia"]


def detecciones(ruta_csv):
    """imagen -> lista de detecciones de ML Kit (una fila por rostro)."""
    por_imagen = defaultdict(list)
    with open(ruta_csv, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            por_imagen[r["imagen"]].append(r)
    return por_imagen


def ideal(dets):
    if len(dets) != 1:
        return False
    d = dets[0]
    return (abs(float(d["yaw"])) < YAW and abs(float(d["pitch"])) < PITCH and abs(float(d["roll"])) < ROLL
            and min(float(d["ojo_izq"]), float(d["ojo_der"])) >= OJOS)


def frontalidad(d):
    return abs(float(d["yaw"])) + abs(float(d["pitch"])) + abs(float(d["roll"]))


def es_hombre_por_persona():
    suma, n = {}, {}
    with open(ATRIBUTOS, encoding="utf-8") as f:
        for linea in f:
            if linea.startswith("#"):
                continue
            c = linea.rstrip("\n").split("\t")
            p = c[0].replace(" ", "_")
            suma[p] = suma.get(p, 0.0) + float(c[2])
            n[p] = n.get(p, 0) + 1
    hombre = {p: suma[p] / n[p] > 0 for p in suma}
    hombre.update(CORRECCIONES_GENERO)
    return hombre


def recortar_lfw(origen, destino):
    """Centro de 150x150 de la foto de 250x250, como en la versión 1."""
    Image.open(origen).crop((50, 50, 200, 200)).save(destino, quality=95)


def main():
    rnd = random.Random(SEMILLA)
    hombre = es_hombre_por_persona()
    usadas_v1 = {r["persona_lfw"] for r in csv.DictReader(open(SELECCION_V1, encoding="utf-8"))}

    det_lfw = detecciones(MLKIT_LFW)
    buenas = defaultdict(list)  # persona -> [(imagen, deteccion)]
    for img, dets in det_lfw.items():
        if ideal(dets) and img.split("/")[-1] not in EXCLUIR_FOTOS:
            buenas[img.split("/")[0]].append((img, dets[0]))
    candidatas = sorted(p for p, fs in buenas.items()
                        if len(fs) >= 1 + N_CONSULTAS and p in hombre and p not in USADAS_EN_42 | usadas_v1)
    print(f"Personas de LFW con al menos {1 + N_CONSULTAS} fotografías ideales: {len(candidatas)}")
    personas = rnd.sample(candidatas, N_PERSONAS)
    nh, nm = rnd.sample(HOMBRES, len(HOMBRES)), rnd.sample(MUJERES, len(MUJERES))

    shutil.rmtree(SALIDA / "fotos", ignore_errors=True)
    for sub in ("registro", "consultas", "desconocidos"):
        (SALIDA / "fotos" / sub).mkdir(parents=True, exist_ok=True)

    filas, consultas = [], []
    for i, persona in enumerate(personas):
        codigo, nombre = f"P{i + 1:02d}", (nh if hombre[persona] else nm).pop()
        fotos = sorted(buenas[persona], key=lambda x: x[0])
        reg = min(fotos, key=lambda x: frontalidad(x[1]))  # se registra con la más de frente
        resto = [f for f in fotos if f is not reg]
        elegidas = sorted(rnd.sample(resto, N_CONSULTAS), key=lambda x: x[0])
        recortar_lfw(LFW / reg[0], SALIDA / "fotos/registro" / f"{codigo}_{nombre}.jpg")
        for k, (img, _) in enumerate(elegidas, start=1):
            archivo = f"{codigo}_{k:02d}.jpg"
            recortar_lfw(LFW / img, SALIDA / "fotos/consultas" / archivo)
            consultas.append({"foto": f"fotos/consultas/{archivo}", "tipo": "registrado", "codigo": codigo,
                              "nombre": nombre, "grupo": "", "origen": img.split("/")[-1]})
        filas.append({"codigo": codigo, "nombre": nombre, "genero": "hombre" if hombre[persona] else "mujer",
                      "persona_lfw": persona, "foto_registro": reg[0].split("/")[-1],
                      "fotos_ideales": len(fotos)})

    det_ff = detecciones(MLKIT_FF)
    with open(FAIRFACE / "fairface_label_val.csv", encoding="utf-8") as f:
        adultos = [r for r in csv.DictReader(f) if r["age"] not in MENORES and ideal(det_ff.get(r["file"], []))]
    desconocidos = []
    for grupo in GRUPOS:
        del_grupo = sorted((r for r in adultos if r["race"] == grupo), key=lambda r: r["file"])
        print(f"  FairFace {grupo}: {len(del_grupo)} fotografías ideales de adultos")
        for r in rnd.sample(del_grupo, DESCONOCIDOS_POR_GRUPO):
            archivo = f"D_{Path(r['file']).stem}.jpg"
            shutil.copy(FAIRFACE / r["file"], SALIDA / "fotos/desconocidos" / archivo)
            desconocidos.append({"foto": f"fotos/desconocidos/{archivo}", "tipo": "desconocido", "codigo": "",
                                 "nombre": "", "grupo": grupo, "origen": r["file"]})

    with open(SALIDA / "seleccion.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)

    corridas = {}
    for nombre, semilla in (("corrida1", SEMILLA + 1),):  # una sola corrida (autor, 2026-11-25)
        orden = consultas + desconocidos
        random.Random(semilla).shuffle(orden)
        corridas[nombre] = orden
    corridas["ensayo"] = random.Random(SEMILLA).sample(consultas, 4) + random.Random(SEMILLA).sample(desconocidos, 4)
    registro = [{"foto": f"fotos/registro/{r['codigo']}_{r['nombre']}.jpg", **r} for r in filas]
    (SALIDA / "secuencias.js").write_text(
        "// Generado por scripts/seleccionar.py. No editar a mano.\n"
        f"const SEMILLA = {SEMILLA};\n"
        f"const CORRIDAS = {json.dumps(corridas, ensure_ascii=False, indent=1)};\n"
        f"const REGISTRO = {json.dumps(registro, ensure_ascii=False, indent=1)};\n", encoding="utf-8")
    for html in ("presentar.html", "registrar.html"):
        shutil.copy(Path(__file__).parent / html, SALIDA / html)

    print(f"{len(filas)} registrados, {len(consultas)} consultas, {len(desconocidos)} desconocidos -> {SALIDA}")
    for r in filas:
        print(f"  {r['codigo']} {r['nombre']:<10} {r['genero']:<6} {r['persona_lfw']:<28} "
              f"registro {r['foto_registro']} ({r['fotos_ideales']} ideales)")


if __name__ == "__main__":
    main()
