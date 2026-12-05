"""Vista general de la encuesta de la prueba con usuarios (Cap. 4, 4.4), una barra por aspecto.

Uso, desde la raíz del trabajo de grado:  py pruebas/usuarios-real/figura_encuesta.py
La figura es la vista general y la tabla de la encuesta del libro es el detalle por pregunta
(autor, 2026-11-30, "como un dashboard"). Cada barra es el porcentaje de las respuestas del
aspecto, nunca de participantes, porque cada participante responde varias preguntas. Solo aparecen
las categorías que alguien eligió; nadie estuvo en desacuerdo, y eso lo dice el texto.
Estilo estándar de matplotlib, con azules y gris (aptos para daltonismo).
"""
import csv
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "pruebas" / "usuarios-real" / "encuesta" / "Evaluación de la Aplicación DimeQuién.csv"
FIGURAS = RAIZ / "libro" / "figuras"

GRUPOS = [("Funcionamiento", 0, 10), ("Usabilidad", 10, 16), ("Rendimiento", 16, 19)]
CATEGORIAS = [(3, "Ni de acuerdo ni en desacuerdo", "0.7"),
              (4, "De acuerdo", "#9ecae1"),
              (5, "Totalmente de acuerdo", "C0")]


def pct(v):
    return f"{v:.1f}".replace(".", ",") + " %"


def main():
    with DATOS.open(encoding="utf-8") as f:
        filas = list(csv.reader(f))[1:]
    plt.style.use("default")
    mpl.rcParams.update({"savefig.bbox": "tight", "savefig.dpi": 300, "font.size": 10,
                         "axes.formatter.use_locale": False})
    fig, ax = plt.subplots(figsize=(5.2, 2.6))
    nombres = [f"{n}\n({b - a} preguntas)" for n, a, b in GRUPOS]
    izq = np.zeros(len(GRUPOS))
    for valor, rotulo, color in CATEGORIAS:
        p = []
        for nombre, a, b in GRUPOS:
            resp = [fi[i + 1] for fi in filas for i in range(a, b) if fi[i + 1]]
            p.append(100 * resp.count(str(valor)) / len(resp))
        p = np.array(p)
        print(rotulo, [round(x, 1) for x in p])
        barras = ax.barh(nombres, p, left=izq, height=0.6, color=color, label=rotulo)
        ax.bar_label(barras, labels=[pct(x) if x >= 10 else "" for x in p], label_type="center",
                     fontsize=9, color="white" if color == "C0" else "black")
        izq += p
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel("Respuestas (%)")
    ax.legend(ncols=3, bbox_to_anchor=(0.5, 1.02), loc="lower center", fontsize=8)
    for ext in ("pdf", "png"):
        fig.savefig(FIGURAS / f"encuesta-usuarios.{ext}")
    plt.close(fig)


if __name__ == "__main__":
    main()
