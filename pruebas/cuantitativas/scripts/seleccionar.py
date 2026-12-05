"""Elige con semilla fija las fotografías del banco de 4.3 y arma la carpeta de la prueba.

Uso: py dev/banco43/seleccionar.py
Sale en pruebas/cuantitativas/: fotos/, seleccion.csv, secuencias.js y los dos HTML.
Volver a correrlo da exactamente la misma selección.
"""
import csv
import random
import shutil
from pathlib import Path

from PIL import Image

SEMILLA = 20261124
REPO = Path(__file__).resolve().parents[2]
DATASETS = Path.home() / "Documents/trabajo de grado/Laboratorio reconocimiento facial/04_datasets"
LFW = DATASETS / "lfw/lfw"
ATRIBUTOS = DATASETS / "lfw_attributes/lfw_attributes.txt"
FAIRFACE = DATASETS / "fairface"
SALIDA = REPO / "pruebas/cuantitativas"

N_REALES, N_DISTRACTORES, N_CONSULTAS = 10, 20, 5
DESCONOCIDOS_POR_GRUPO = 50
GRUPOS = ["White", "Black", "Latino_Hispanic", "East Asian", "Southeast Asian", "Indian", "Middle Eastern"]
MENORES = {"0-2", "3-9", "10-19"}
USADAS_EN_42 = {"Abdullah_Gul", "Adam_Sandler", "Abdullah_al-Attiyah", "Aaron_Peirsol", "Aaron_Sorkin",
                "Abdoulaye_Wade", "Abel_Pacheco", "Abdullah", "Abdel_Nasser_Assidi"}

# Sin tildes (se escriben fácil con el teclado) y sin pares que suenen parecido.
HOMBRES = ["Bruno", "Camilo", "Daniel", "Esteban", "Felipe", "Jorge", "Luis", "Manuel", "Pablo",
           "Rafael", "Sergio", "Mateo", "Hugo", "Alberto", "Fernando", "Gonzalo", "Rodrigo", "Santiago",
           "Emilio", "Javier", "Ricardo", "Pedro", "Alfredo", "Enrique", "Gustavo", "Mauricio",
           "Orlando", "Ernesto", "Gabriel", "Marcos"]
MUJERES = ["Ana", "Beatriz", "Carolina", "Clara", "Diana", "Elena", "Gloria", "Isabel", "Julia",
           "Laura", "Marta", "Natalia", "Rosa", "Silvia", "Teresa", "Valeria", "Adriana", "Patricia",
           "Victoria", "Carmen", "Pilar", "Susana", "Liliana", "Andrea", "Olga", "Irene", "Lucia",
           "Sara", "Eva", "Noemi"]


def es_hombre_por_persona():
    """Promedio del atributo Male de LFW por persona (positivo = hombre)."""
    suma, n = {}, {}
    with open(ATRIBUTOS, encoding="utf-8") as f:
        for linea in f:
            if linea.startswith("#"):
                continue
            c = linea.rstrip("\n").split("\t")
            persona = c[0].replace(" ", "_")
            suma[persona] = suma.get(persona, 0.0) + float(c[2])
            n[persona] = n.get(persona, 0) + 1
    return {p: suma[p] / n[p] > 0 for p in suma}


def recortar_lfw(origen, destino):
    """Centro de 150x150 de la foto de 250x250: LFW centra a la persona, y así salen los rostros
    vecinos que la app podría tomar por ella."""
    Image.open(origen).crop((50, 50, 200, 200)).save(destino, quality=95)


def main():
    rnd = random.Random(SEMILLA)
    hombre = es_hombre_por_persona()

    candidatas = sorted(
        p.name for p in LFW.iterdir()
        if p.is_dir() and p.name not in USADAS_EN_42 and p.name in hombre
        and len(list(p.glob("*.jpg"))) >= 1 + N_CONSULTAS
    )
    personas = rnd.sample(candidatas, N_REALES + N_DISTRACTORES)
    nombres_h, nombres_m = rnd.sample(HOMBRES, len(HOMBRES)), rnd.sample(MUJERES, len(MUJERES))

    if SALIDA.exists():
        shutil.rmtree(SALIDA / "fotos", ignore_errors=True)
    for sub in ("registro", "consultas", "desconocidos", "sembrar"):
        (SALIDA / "fotos" / sub).mkdir(parents=True, exist_ok=True)

    filas, consultas = [], []
    for i, persona in enumerate(personas):
        codigo = f"P{i + 1:02d}"
        nombre = (nombres_h if hombre[persona] else nombres_m).pop()
        rol = "real" if i < N_REALES else "distractor"
        fotos = sorted((LFW / persona).glob("*.jpg"))
        registro = f"{codigo}_{nombre}.jpg"
        recortar_lfw(fotos[0], SALIDA / "fotos/registro" / registro)
        if rol == "distractor":
            # El nombre del archivo es el nombre que se guarda en la app.
            recortar_lfw(fotos[0], SALIDA / "fotos/sembrar" / f"{nombre}.jpg")
        else:
            for k, foto in enumerate(fotos[1:1 + N_CONSULTAS], start=2):
                archivo = f"{codigo}_{k}.jpg"
                recortar_lfw(foto, SALIDA / "fotos/consultas" / archivo)
                consultas.append({"foto": f"fotos/consultas/{archivo}", "tipo": "registrado",
                                  "codigo": codigo, "nombre": nombre, "grupo": "", "origen": foto.name})
        filas.append({"codigo": codigo, "nombre": nombre, "rol": rol,
                      "genero": "hombre" if hombre[persona] else "mujer",
                      "persona_lfw": persona, "foto_registro": fotos[0].name})

    with open(FAIRFACE / "fairface_label_val.csv", encoding="utf-8") as f:
        adultos = [r for r in csv.DictReader(f) if r["age"] not in MENORES]
    desconocidos = []
    for grupo in GRUPOS:
        del_grupo = sorted((r for r in adultos if r["race"] == grupo), key=lambda r: r["file"])
        for r in rnd.sample(del_grupo, DESCONOCIDOS_POR_GRUPO):
            archivo = f"D_{Path(r['file']).stem}.jpg"
            shutil.copy(FAIRFACE / r["file"], SALIDA / "fotos/desconocidos" / archivo)
            desconocidos.append({"foto": f"fotos/desconocidos/{archivo}", "tipo": "desconocido",
                                 "codigo": "", "nombre": "", "grupo": grupo, "origen": r["file"]})

    with open(SALIDA / "seleccion.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)

    # Las dos corridas presentan las mismas 400 fotos; solo cambia el orden y la galería.
    corridas = {}
    for nombre_corrida, semilla in (("galeria10", SEMILLA + 10), ("galeria30", SEMILLA + 30)):
        orden = consultas + desconocidos
        random.Random(semilla).shuffle(orden)
        corridas[nombre_corrida] = orden
    corridas["ensayo"] = random.Random(SEMILLA).sample(consultas, 4) + random.Random(SEMILLA).sample(desconocidos, 4)

    import json
    registro = [{"foto": f"fotos/registro/{r['codigo']}_{r['nombre']}.jpg", **r} for r in filas]
    (SALIDA / "secuencias.js").write_text(
        "// Generado por dev/banco43/seleccionar.py. No editar a mano.\n"
        f"const SEMILLA = {SEMILLA};\n"
        f"const CORRIDAS = {json.dumps(corridas, ensure_ascii=False, indent=1)};\n"
        f"const REGISTRO = {json.dumps(registro, ensure_ascii=False, indent=1)};\n",
        encoding="utf-8")

    for html in ("presentar.html", "registrar.html"):
        shutil.copy(Path(__file__).parent / html, SALIDA / html)

    print(f"{len(filas)} registrados ({N_REALES} reales), {len(consultas)} consultas, "
          f"{len(desconocidos)} desconocidos -> {SALIDA}")
    for r in filas:
        print(f"  {r['codigo']} {r['rol']:<10} {r['nombre']:<10} {r['genero']:<6} {r['persona_lfw']}")


if __name__ == "__main__":
    main()
