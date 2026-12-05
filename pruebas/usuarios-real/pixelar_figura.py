"""Pixela los rostros de la Figura 4.9 (prueba con usuarios), a pedido del revisor (2026-11-29).

Uso, desde la raíz del trabajo de grado:  py pruebas/usuarios-real/pixelar_figura.py
Lee la imagen sin pixelar de pruebas/usuarios-real/media/ (no va en el libro) y escribe
libro/figuras/capturas/prueba-usuarios.jpg. Las zonas se ubicaron con el detector de rostros de
OpenCV y a ojo para los perfiles, el borde de (b) y la pantalla del teléfono en (c).
"""
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
ORIGEN = RAIZ / "pruebas" / "usuarios-real" / "media" / "prueba-usuarios-sin-pixelar.jpg"
DESTINO = RAIZ / "libro" / "figuras" / "capturas" / "prueba-usuarios.jpg"
BLOQUE = 14  # px por cuadro; con esto no se distinguen rasgos

ZONAS = [  # (x0, y0, x1, y1) en la imagen de 2874 x 540
    (255, 235, 385, 370),     # (a) persona de frente
    (735, 250, 890, 370),     # (a) perfil del participante bajo la venda
    (958, 120, 1032, 270),    # (b) persona en el borde izquierdo
    (1478, 102, 1588, 218),   # (b) persona de frente
    (2246, 108, 2354, 222),   # (c) persona de la izquierda
    (2733, 113, 2840, 228),   # (c) persona de la derecha
    (2226, 338, 2294, 418),   # (c) vista de la cámara en el teléfono
]


def pixelar(im, caja):
    zona = im.crop(caja)
    w, h = zona.size
    chica = zona.resize((max(1, w // BLOQUE), max(1, h // BLOQUE)), Image.BILINEAR)
    im.paste(chica.resize((w, h), Image.NEAREST), caja[:2])


def main():
    im = Image.open(ORIGEN).convert("RGB")
    for caja in ZONAS:
        pixelar(im, caja)
    im.save(DESTINO, quality=92)
    print(DESTINO, im.size)


if __name__ == "__main__":
    main()
