"""Arma las figuras de pantallas del Capítulo 3 a partir de las capturas de capturas/ (raíz).

Uso, desde la raíz del trabajo de grado:  py libro/figuras/capturas/armar_figuras.py
Si se repiten las capturas, basta con guardarlas con el mismo nombre y volver a correrlo.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[3]
ORIGEN = RAIZ / 'capturas'
DESTINO = Path(__file__).resolve().parent

K = 2  # se dibuja al doble y se reduce al final, para suavizar bordes
# Solo negro sobre blanco (pedido del autor). Los nombres se conservan por su uso en el script.
AZUL = (0, 0, 0)
GRIS = (0, 0, 0)
BORDE = (0, 0, 0)
FUENTES = 'C:/Windows/Fonts/'


def fuente(tam, estilo=''):
    return ImageFont.truetype(FUENTES + {'': 'calibri.ttf', 'b': 'calibrib.ttf',
                                         'i': 'calibrii.ttf'}[estilo], tam * K)


def pantalla(nombre, ancho):
    im = Image.open(ORIGEN / f'{nombre}.png').convert('RGB').crop((0, 120, 1080, 2295))
    return im.resize((ancho * K, round(ancho * K * im.height / im.width)), Image.LANCZOS)


def partir(d, texto, f, ancho):
    lineas, linea = [], ''
    # Se parte solo en espacios normales, así un espacio duro (\xa0) mantiene juntas cifra y unidad.
    for palabra in texto.split(' '):
        prueba = (linea + ' ' + palabra).strip()
        if d.textlength(prueba, font=f) <= ancho:
            linea = prueba
        else:
            lineas.append(linea)
            linea = palabra
    return lineas + [linea]


def texto_centrado(d, cx, y, texto, f, ancho, color=(30, 30, 30), interlinea=1.15):
    lineas = partir(d, texto, f, ancho)
    alto = f.size * interlinea
    for i, l in enumerate(lineas):
        d.text((cx - d.textlength(l, font=f) / 2, y + i * alto), l, font=f, fill=color)
    return len(lineas) * alto


def globo(d, x, y, ancho, texto):
    """Globo de diálogo bajo una pantalla, con la colita hacia arriba."""
    f = fuente(21)
    pad, cola = 14 * K, 16 * K
    lineas = partir(d, f'“{texto}”', f, ancho * K - 2 * pad)
    alto = len(lineas) * f.size * 1.15 + 2 * pad
    top = y + cola
    d.rounded_rectangle((x, top, x + ancho * K, top + alto), radius=14 * K, fill='white',
                        outline=AZUL, width=2 * K)
    cx = x + ancho * K / 2
    d.polygon([(cx - cola, top + K), (cx, y), (cx + cola, top + K)], fill='white')
    d.line([(cx - cola, top), (cx, y), (cx + cola, top)], fill=AZUL, width=2 * K)
    texto_centrado(d, cx, top + pad, f'“{texto}”', f, ancho * K - 2 * pad)
    return top + alto


def flecha(d, x0, x1, y, etiqueta=None):
    """Flecha de bloque rellena, como la forma de PowerPoint."""
    grueso, punta = 14 * K, 22 * K
    d.polygon([(x0, y - grueso / 2), (x1 - punta, y - grueso / 2), (x1 - punta, y - grueso),
               (x1, y), (x1 - punta, y + grueso), (x1 - punta, y + grueso / 2),
               (x0, y + grueso / 2)], fill=AZUL)
    if etiqueta:
        f = fuente(21)
        texto_centrado(d, (x0 + x1) / 2, y - grueso - f.size * 1.4, f'“{etiqueta}”', f,
                       x1 - x0 + 40 * K, color=(30, 30, 30))


def lienzo(ancho, alto):
    im = Image.new('RGB', (ancho * K, alto * K), 'white')
    return im, ImageDraw.Draw(im)


def guardar(im, nombre):
    im = im.resize((im.width // K, im.height // K), Image.LANCZOS)
    # recorta el blanco sobrante
    gris = im.convert('L').point(lambda v: 255 if v < 250 else 0)
    caja = gris.getbbox()
    recorte = im.crop(caja)
    final = Image.new('RGB', (recorte.width + 12, recorte.height + 12), 'white')
    final.paste(recorte, (6, 6))
    final.save(DESTINO / nombre)
    print(nombre, im.size)


def fila(nombres, titulos, frases, ancho, separacion, respuestas=None, extra_derecha=0,
         titulo_negrita=False):
    """Pantallas en fila con título arriba, globo abajo y flechas entre ellas."""
    alto_p = round(ancho * 2175 / 1080)
    n = len(nombres)
    im, d = lienzo(n * ancho + (n - 1) * separacion + extra_derecha + 20, alto_p + 320)
    y0 = 50 * K
    xs = []
    for i, nombre in enumerate(nombres):
        x = (10 + i * (ancho + separacion)) * K
        xs.append(x)
        im.paste(pantalla(nombre, ancho), (x, y0))  # sin borde, a pedido del autor
        if titulos and titulos[i]:
            f = fuente(23, 'b' if titulo_negrita else '')
            texto_centrado(d, x + ancho * K / 2, y0 - 36 * K, titulos[i], f, ancho * K * 1.3)
        if frases:
            globo(d, x, y0 + (alto_p + 8) * K, ancho, frases[i])
    if respuestas:
        for i, r in enumerate(respuestas):
            if r is not False:
                flecha(d, xs[i] + (ancho + 12) * K, xs[i + 1] - 12 * K, y0 + alto_p * K * 0.42, r)
    return im, d, xs, y0, alto_p


def figura_inicio():
    im, *_ = fila(['02-menu-de-inicio', '37-guia-leccion-1-hablar', '46-guia-leccion-4-moverse'],
                  ['(a) Menú de inicio', '(b) Guía, lección 1', '(c) Guía, lección 4'],
                  ['Menú de inicio. Di visión, guía o configuración.',
                   'Hablar con la app. Cuando suene un tono, te escucho. Pruébalo, di sí.',
                   'Moverse entre pantallas. La app tiene tres pantallas. Pruébalo, desliza con '
                   'dos dedos hacia la izquierda.'],
                  ancho=300, separacion=60)
    guardar(im, 'fig-inicio.png')


def figura_configuracion():
    # Capturas del 2026-11-10, en capturas/configuracion/. Sin globos, la pantalla no habla.
    im, *_ = fila(['configuracion/01_ajustes_principales', 'configuracion/02_dialogo_exigencia',
                   'configuracion/03_avanzado_rendimiento'],
                  ['(a) Ajustes principales', '(b) Niveles de Exigencia', '(c) Ajustes avanzados'],
                  None, ancho=300, separacion=60)
    guardar(im, 'fig-configuracion.png')


def figura_vision():
    ancho = 300
    im, d, xs, y0, alto_p = fila(['04-vision', '05-vision-reconoce'],
                                 ['(a) Nadie al frente', '(b) Persona registrada'],
                                 ['No veo a nadie', 'Leonardo'],
                                 ancho=ancho, separacion=60, extra_derecha=260)
    f = fuente(22)
    x = xs[1]
    for fy, texto in [(0.44, 'Imagen de la cámara'), (0.785, 'Recuadro con lo que el aplicativo ve'),
                      (0.925, 'Barra de las tres pantallas')]:
        px, py = x + ancho * K * 0.9, y0 + alto_p * K * fy
        lx = x + (ancho + 40) * K
        d.line([(px, py), (lx, py)], fill=AZUL, width=2 * K)
        d.ellipse((px - 6 * K, py - 6 * K, px + 6 * K, py + 6 * K), fill=AZUL)
        lineas = partir(d, texto, f, 200 * K)
        for i, l in enumerate(lineas):
            d.text((lx + 10 * K, py - len(lineas) * f.size * 0.6 + i * f.size * 1.15), l,
                   font=f, fill=(30, 30, 30))
    guardar(im, 'fig-vision.png')


def figura_registro():
    ancho, sep = 260, 90
    im, d, xs, y0, alto_p = fila(
        ['08-agregar-persona-autorizacion', '11-agregar-persona-ya-tengo-las-fotos',
         '12-editar-nombre-crear-confirmar', '13-editar-nombre-crear-guardado'],
        None,
        ['Primero pregúntale si acepta que guarde su cara. Si acepta, di sí.',
         'Ya tengo las fotos', '¿Guardar a Dicaprio? Di sí, repetir o salir.',
         'Guardé a Dicaprio.'],
        ancho=ancho, separacion=sep, respuestas=['sí', None, 'sí'])
    # Pasos del registro como títulos, el tercero centrado sobre sus dos pantallas.
    f = fuente(23, 'b')
    for a, b, texto in [(0, 0, '1. Autorización'), (1, 1, '2. Captura'), (2, 3, '3. Nombre')]:
        x0, x1 = xs[a], xs[b] + ancho * K
        texto_centrado(d, (x0 + x1) / 2, y0 - 36 * K, texto, f, x1 - x0)
    guardar(im, 'fig-registro.png')


def figura_gestion():
    im, *_ = fila(['14-personas-lista', '16-persona-detalle', '17-persona-eliminar-confirmacion'],
                  ['(a) Lista', '(b) Detalle', '(c) Confirmación'],
                  ['Hay 5 personas. Di un nombre o lista.',
                   'Diana. Di editar, salir o eliminar.',
                   '¿Eliminar a Diana? Ya no voy a reconocer a Diana.'],
                  ancho=290, separacion=110, respuestas=['Diana', 'eliminar'])
    guardar(im, 'fig-gestion.png')


def caja(d, x, y, ancho, alto, titulo, detalle=''):
    """Rectángulo con título en negrilla y una línea de detalle, como una forma de PowerPoint."""
    x, y, ancho, alto = x * K, y * K, ancho * K, alto * K
    d.rounded_rectangle((x, y, x + ancho, y + alto), radius=10 * K, fill='white', outline=AZUL,
                        width=2 * K)
    ft, fd = fuente(22, 'b'), fuente(19)
    lt = partir(d, titulo, ft, ancho - 20 * K)
    ld = partir(d, detalle, fd, ancho - 20 * K) if detalle else []
    alto_txt = len(lt) * ft.size * 1.15 + len(ld) * fd.size * 1.15 + (6 * K if ld else 0)
    yy = y + (alto - alto_txt) / 2
    yy += texto_centrado(d, x + ancho / 2, yy, titulo, ft, ancho - 20 * K, color=AZUL)
    if ld:
        texto_centrado(d, x + ancho / 2, yy + 6 * K, detalle, fd, ancho - 20 * K, color=GRIS)


def punta(d, a, b):
    """Punta de flecha en b, apuntando desde a."""
    (x0, y0), (x1, y1) = a, b
    largo = max(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5, 1)
    ux, uy = (x1 - x0) / largo, (y1 - y0) / largo
    t = 14 * K
    d.polygon([(x1, y1), (x1 - ux * t - uy * t * 0.55, y1 - uy * t + ux * t * 0.55),
               (x1 - ux * t + uy * t * 0.55, y1 - uy * t - ux * t * 0.55)], fill=GRIS)


def conector(d, puntos, etiqueta=None, pos_etiqueta=None, ancho_etiqueta=220, doble=False):
    """Línea con punta de flecha en el último punto, como un conector de PowerPoint."""
    p = [(x * K, y * K) for x, y in puntos]
    d.line(p, fill=GRIS, width=3 * K, joint='curve')
    punta(d, p[-2], p[-1])
    if doble:
        punta(d, p[1], p[0])
    if etiqueta:
        f = fuente(19)
        texto_centrado(d, pos_etiqueta[0] * K, pos_etiqueta[1] * K, etiqueta, f,
                       ancho_etiqueta * K, color=(30, 30, 30))


def figura_pipeline():
    im, d = lienzo(1060, 540)
    w, h, sep = 215, 125, 60
    fila1 = [('Cámara', 'CameraX, 640 × 480'), ('Detección', 'ML Kit, rostro en 3 cuadros seguidos'),
             ('Calidad y alineación', 'Pose, brillo y nitidez. Recorte de 112 × 112'),
             ('Extracción', 'MobileFaceNet, embedding de 512')]
    fila2 = [('Fusión', 'Últimos 4 embeddings del mismo rostro'),
             ('Decisión de identidad', 'Umbral de 0,67 y margen de 20 %'),
             ('Presencia', 'Mismo nombre en 2 lecturas'), ('Anuncio por voz', 'Nombre o desconocido')]
    y1, y2 = 20, 215
    xs = [20 + i * (w + sep) for i in range(4)]
    for x, (t, det) in zip(xs, fila1):
        caja(d, x, y1, w, h, t, det)
    for x, (t, det) in zip(reversed(xs), fila2):  # la segunda fila va de derecha a izquierda
        caja(d, x, y2, w, h, t, det)
    for i in range(3):
        conector(d, [(xs[i] + w, y1 + h / 2), (xs[i + 1], y1 + h / 2)])
        conector(d, [(xs[3 - i], y2 + h / 2), (xs[2 - i] + w, y2 + h / 2)])
    conector(d, [(xs[3] + w / 2, y1 + h), (xs[3] + w / 2, y2)])
    # Base de datos de personas registradas bajo la decisión.
    caja(d, xs[2], 410, w, 100, 'Personas registradas', 'Nombre y prototipo')
    conector(d, [(xs[2] + w / 2, 410), (xs[2] + w / 2, y2 + h)])
    guardar(im, 'fig-pipeline.png')


def figura_presencia():
    im, d = lienzo(1300, 440)
    w, h, sep = 170, 80, 190
    y = 160
    xs = [20 + i * (w + sep) for i in range(4)]
    nombres = [('Sin confirmar', ''), ('Presente', ''), ('Ausencia temporal', ''), ('No presente', '')]
    for x, (t, det) in zip(xs, nombres):
        caja(d, x, y, w, h, t, det)
    m = y + h / 2
    for i, texto in enumerate(['Mismo nombre en 2 lecturas. Se anuncia', 'Deja de verse por 350\xa0ms',
                               'No reaparece en 650\xa0ms']):
        conector(d, [(xs[i] + w, m), (xs[i + 1], m)], texto, ((xs[i] + w + xs[i + 1]) / 2, m + 12),
                 sep - 20)
    # Regresos, por arriba y por abajo.
    conector(d, [(xs[2] + w / 2, y), (xs[2] + w / 2, y - 60), (xs[1] + w / 2, y - 60),
                 (xs[1] + w / 2, y)], 'Reaparece antes de 650\xa0ms. No se anuncia de nuevo',
             ((xs[1] + xs[2] + w) / 2, y - 100), 520)
    conector(d, [(xs[3] + w / 2, y + h), (xs[3] + w / 2, y + h + 110), (xs[0] + w / 2, y + h + 110),
                 (xs[0] + w / 2, y + h)], 'Vuelve a aparecer. Se anunciará otra vez',
             ((xs[0] + xs[3] + w) / 2, y + h + 120), 420)
    guardar(im, 'fig-presencia.png')


def recuadro_punteado(d, x0, y0, x1, y1, titulo, abajo=False):
    """Agrupador punteado con su título arriba a la izquierda."""
    x0, y0, x1, y1 = x0 * K, y0 * K, x1 * K, y1 * K
    paso, largo = 16 * K, 9 * K
    for xa in range(int(x0), int(x1), paso):
        for yy in (y0, y1):
            d.line([(xa, yy), (min(xa + largo, x1), yy)], fill=GRIS, width=2 * K)
    for ya in range(int(y0), int(y1), paso):
        for xx in (x0, x1):
            d.line([(xx, ya), (xx, min(ya + largo, y1))], fill=GRIS, width=2 * K)
    f = fuente(20)
    d.text((x0 + 12 * K, (y1 - 30 * K) if abajo else (y0 + 8 * K)), titulo, font=f, fill=GRIS)


def tabla_bd(d, x, y, ancho, nombre, campos):
    """Tabla de la base de datos, nombre arriba y un campo por renglón. Devuelve el alto."""
    fr, fb = fuente(19), fuente(21, 'b')
    alto_fila = 27
    alto = 40 + alto_fila * len(campos) + 10
    X, Y, W = x * K, y * K, ancho * K
    d.rounded_rectangle((X, Y, X + W, Y + alto * K), radius=8 * K, fill='white', outline=AZUL,
                        width=2 * K)
    texto_centrado(d, X + W / 2, Y + 8 * K, nombre, fb, W, color=AZUL)
    d.line([(X, Y + 38 * K), (X + W, Y + 38 * K)], fill=AZUL, width=2 * K)
    for i, (campo, nota) in enumerate(campos):
        yy = Y + (46 + i * alto_fila) * K
        d.text((X + 12 * K, yy), campo, font=fr, fill=(30, 30, 30))
        if nota:
            d.text((X + W - 12 * K - d.textlength(nota, font=fr), yy), nota, font=fr, fill=GRIS)
    return alto


# Íconos de línea en negro, dibujados aquí para no depender de imágenes de terceros.
def _w():
    return 3 * K


def icono_persona(d, cx, cy, s):
    cx, cy, s = cx * K, cy * K, s * K
    r = 0.2 * s
    d.ellipse((cx - r, cy - 0.45 * s - r, cx + r, cy - 0.45 * s + r), outline=AZUL, width=_w())
    d.arc((cx - 0.42 * s, cy - 0.12 * s, cx + 0.42 * s, cy + 0.72 * s), 180, 360, fill=AZUL, width=_w())
    d.line([(cx - 0.42 * s, cy + 0.3 * s), (cx + 0.42 * s, cy + 0.3 * s)], fill=AZUL, width=_w())


def icono_camara(d, cx, cy, s):
    cx, cy, s = cx * K, cy * K, s * K
    d.rounded_rectangle((cx - 0.48 * s, cy - 0.3 * s, cx + 0.48 * s, cy + 0.32 * s), radius=0.08 * s,
                        outline=AZUL, width=_w())
    d.rectangle((cx - 0.2 * s, cy - 0.42 * s, cx + 0.08 * s, cy - 0.3 * s), outline=AZUL, width=_w())
    r = 0.18 * s
    d.ellipse((cx - r, cy - r + 0.01 * s, cx + r, cy + r + 0.01 * s), outline=AZUL, width=_w())


def icono_microfono(d, cx, cy, s):
    cx, cy, s = cx * K, cy * K, s * K
    d.rounded_rectangle((cx - 0.14 * s, cy - 0.48 * s, cx + 0.14 * s, cy + 0.08 * s), radius=0.14 * s,
                        outline=AZUL, width=_w())
    d.arc((cx - 0.28 * s, cy - 0.3 * s, cx + 0.28 * s, cy + 0.26 * s), 0, 180, fill=AZUL, width=_w())
    d.line([(cx, cy + 0.26 * s), (cx, cy + 0.42 * s)], fill=AZUL, width=_w())
    d.line([(cx - 0.18 * s, cy + 0.42 * s), (cx + 0.18 * s, cy + 0.42 * s)], fill=AZUL, width=_w())


def icono_tactil(d, cx, cy, s):
    cx, cy, s = cx * K, cy * K, s * K
    d.rounded_rectangle((cx - 0.26 * s, cy - 0.48 * s, cx + 0.26 * s, cy + 0.48 * s), radius=0.07 * s,
                        outline=AZUL, width=_w())
    r = 0.07 * s
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=AZUL)
    for rr in (0.14 * s, 0.21 * s):
        d.arc((cx - rr, cy - rr, cx + rr, cy + rr), 200, 340, fill=AZUL, width=2 * K)


def icono_parlante(d, cx, cy, s):
    cx, cy, s = cx * K, cy * K, s * K
    x0 = cx - 0.4 * s
    d.polygon([(x0, cy - 0.12 * s), (x0 + 0.16 * s, cy - 0.12 * s), (x0 + 0.38 * s, cy - 0.32 * s),
               (x0 + 0.38 * s, cy + 0.32 * s), (x0 + 0.16 * s, cy + 0.12 * s), (x0, cy + 0.12 * s)],
              outline=AZUL, width=_w())
    for rr in (0.2 * s, 0.34 * s):
        c = x0 + 0.42 * s
        d.arc((c - rr, cy - rr, c + rr, cy + rr), 300, 60, fill=AZUL, width=_w())


def logo_app(alto):
    """Ícono de DimeQuién recortado de la pantalla de carga, en negro."""
    im = Image.open(ORIGEN / '01-pantalla-de-carga.png').convert('L').crop((390, 640, 690, 950))
    im = im.point(lambda v: 0 if v < 170 else 255).convert('RGB')
    ancho = round(alto * im.width / im.height)
    return im.resize((ancho * K, alto * K), Image.LANCZOS)


RECURSOS = DESTINO.parent / 'recursos'


def blanquear(img, umbral=232):
    """Lleva a blanco puro el fondo casi blanco de una foto de producto, para que no se vea el
    rectángulo de la foto sobre la hoja."""
    import numpy as np
    a = np.array(img.convert('RGB'))
    claro = (a > umbral).all(axis=2)
    a[claro] = 255
    return Image.fromarray(a)


def telefono_con_pantalla(captura, alto):
    """Foto de la mano con el teléfono (recursos/mano-telefono.png) con una captura real dentro."""
    base = blanquear(Image.open(RECURSOS / 'mano-telefono.png'))
    x0, y0, x1, y1 = 437, 368, 813, 1192  # pantalla interior, medida sobre la foto
    pant = Image.open(ORIGEN / f'{captura}.png').convert('RGB').resize((x1 - x0, y1 - y0), Image.LANCZOS)
    mascara = Image.new('L', pant.size, 0)
    ImageDraw.Draw(mascara).rounded_rectangle((0, 0, *pant.size), radius=42, fill=255)
    muesca = base.crop((515, 360, 735, 400))
    base.paste(pant, (x0, y0), mascara)
    base.paste(muesca, (515, 360))
    base = base.crop((200, 320, 960, 1400))
    ancho = round(alto * base.width / base.height)
    return base.resize((ancho * K, alto * K), Image.LANCZOS)


def rostro_detectado(lado):
    """Rostro de la captura de Visión con su recuadro y sus cinco puntos (SCRFD del laboratorio,
    guardados en recursos/cara05-scrfd.json)."""
    import json
    det = json.load(open(RECURSOS / 'persona-ejemplo-scrfd.json'))
    im = Image.open(RECURSOS / 'persona-ejemplo.png').convert('RGB')
    x1, y1, x2, y2 = det['caja']
    m = 0.18 * (x2 - x1)
    cx0, cy0 = max(int(x1 - m), 0), max(int(y1 - m), 0)
    recorte = im.crop((cx0, cy0, min(int(x2 + m), im.width), min(int(y2 + m), im.height)))
    d = ImageDraw.Draw(recorte)
    d.rectangle((x1 - cx0, y1 - cy0, x2 - cx0, y2 - cy0), outline=(255, 255, 255), width=4)
    for px, py in det['puntos']:
        r = 6
        d.ellipse((px - cx0 - r, py - cy0 - r, px - cx0 + r, py - cy0 + r), fill=(255, 255, 255))
    lado_px = lado * K
    escala = lado_px / max(recorte.size)
    return recorte.resize((round(recorte.width * escala), round(recorte.height * escala)), Image.LANCZOS)


def imagen_camara(lado):
    """Lo que ve la cámara, recortado de la vista previa de la captura de Visión."""
    im = Image.open(RECURSOS / 'persona-ejemplo.png').convert('RGB')
    escala = lado * K / max(im.size)
    return im.resize((round(im.width * escala), round(im.height * escala)), Image.LANCZOS)


def actor(d, cx, cy, s):
    """Monigote como el actor de la Fig. 3.1 de Orozco."""
    cx, cy, s = cx * K, cy * K, s * K
    r = 0.13 * s
    d.ellipse((cx - r, cy - 0.5 * s, cx + r, cy - 0.5 * s + 2 * r), outline=AZUL, width=_w())
    cuello, cadera = cy - 0.5 * s + 2 * r, cy + 0.12 * s
    d.line([(cx, cuello), (cx, cadera)], fill=AZUL, width=_w())
    d.line([(cx - 0.25 * s, cuello + 0.15 * s), (cx + 0.25 * s, cuello + 0.15 * s)], fill=AZUL, width=_w())
    d.line([(cx, cadera), (cx - 0.2 * s, cy + 0.5 * s)], fill=AZUL, width=_w())
    d.line([(cx, cadera), (cx + 0.2 * s, cy + 0.5 * s)], fill=AZUL, width=_w())


def base_datos(d, cx, cy, s):
    """Cilindro de base de datos, en línea negra."""
    cx, cy, s = cx * K, cy * K, s * K
    w, h, e = 0.42 * s, 0.5 * s, 0.13 * s
    d.ellipse((cx - w, cy - h - e, cx + w, cy - h + e), outline=AZUL, width=_w())
    for yy in (cy - h / 3, cy + h / 3):
        d.arc((cx - w, yy - e, cx + w, yy + e), 0, 180, fill=AZUL, width=_w())
    d.arc((cx - w, cy + h - e, cx + w, cy + h + e), 0, 180, fill=AZUL, width=_w())
    d.line([(cx - w, cy - h), (cx - w, cy + h)], fill=AZUL, width=_w())
    d.line([(cx + w, cy - h), (cx + w, cy + h)], fill=AZUL, width=_w())


def figura_conceptual():
    """Diagrama conceptual ilustrado, al estilo de la Fig. 3.1 de Orozco (imágenes reales y
    flechas con verbos). Reemplaza la vista técnica por pedido del autor (2026-11-10)."""
    im, d = lienzo(1500, 950)
    negro = (0, 0, 0)
    fb, fl = fuente(22, 'b'), fuente(19)

    def pegar(img, cx, cy):
        im.paste(img, (int(cx * K - img.width / 2), int(cy * K - img.height / 2)))
        return img.width / K, img.height / K

    def nombre(cx, y, titulo, detalle=''):
        texto_centrado(d, cx * K, y * K, titulo, fb, 300 * K, color=negro)
        if detalle:
            texto_centrado(d, cx * K, (y + 28) * K, detalle, fl, 300 * K, color=negro)

    # Teléfono en el centro, con la pantalla de Visión.
    tw, th = pegar(telefono_con_pantalla('05-vision-reconoce', 520), 750, 420)
    nombre(750, 690, 'Aplicativo DimeQuién', 'Teléfono Android, sin INTERNET')
    # Lo que ve la cámara, arriba a la izquierda.
    pegar(imagen_camara(250), 230, 170)
    nombre(230, 268, 'Persona frente a la cámara', 'CameraX')
    # Rostro detectado, arriba a la derecha.
    pegar(rostro_detectado(230), 1270, 170)
    nombre(1270, 300, 'Rostro detectado', 'ML Kit, OpenCV y MobileFaceNet')
    # Base de datos, a la derecha.
    base_datos(d, 1270, 510, 110)
    nombre(1270, 590, 'Personas registradas', 'Room')
    # Usuario y audífonos, abajo a la izquierda.
    actor(d, 170, 520, 150)
    nombre(170, 610, 'Usuario o acompañante')
    aud = blanquear(Image.open(RECURSOS / 'audifonos.png')).resize((190 * K, 190 * K), Image.LANCZOS)
    pegar(aud, 420, 760)
    nombre(420, 860, 'Audífonos', 'Síntesis de voz de Android')

    # Flechas con verbos.
    conector(d, [(600, 250), (380, 190)], 'Captura, y la registra si acepta', (470, 150), 220)
    conector(d, [(910, 250), (1130, 190)], 'Detecta y reconoce', (1010, 175), 200)
    conector(d, [(910, 470), (1180, 510)], 'Consulta para reconocer y guarda a quien se registra',
             (1040, 420), 230, doble=True)
    conector(d, [(250, 520), (560, 470)], 'Habla o toca', (400, 455), 160)
    conector(d, [(585, 600), (505, 690)], 'Anuncia “Leonardo”', (440, 610), 150)
    conector(d, [(330, 760), (230, 640)], 'Oye', (255, 715), 80)
    guardar(im, 'fig-conceptual.png')


def rombo(d, cx, cy, w, h, texto):
    """Rombo de decisión, como la forma de PowerPoint."""
    X, Y, W, H = cx * K, cy * K, w * K / 2, h * K / 2
    d.polygon([(X, Y - H), (X + W, Y), (X, Y + H), (X - W, Y)], fill='white', outline=AZUL,
              width=2 * K)
    f = fuente(20)
    lineas = partir(d, texto, f, W * 1.15)
    alto = len(lineas) * f.size * 1.15
    texto_centrado(d, X, Y - alto / 2, texto, f, W * 1.15, color=(0, 0, 0))


def figura_flujo_vision():
    """Diagrama de flujo del reconocimiento en Visión, con sus decisiones. Reemplaza la fila de
    cajas del pipeline (2026-11-10). Sin flechas de regreso, para no cargar la figura."""
    im, d = lienzo(1020, 1110)
    fr = fuente(20)
    C = 400

    def caja_t(x, y, w, h, texto):
        d.rounded_rectangle((x * K, y * K, (x + w) * K, (y + h) * K), radius=10 * K, fill='white',
                            outline=AZUL, width=2 * K)
        lineas = partir(d, texto, fr, (w - 20) * K)
        alto = len(lineas) * fr.size * 1.15
        texto_centrado(d, (x + w / 2) * K, (y + h / 2) * K - alto / 2, texto, fr, (w - 20) * K,
                       color=(0, 0, 0))

    def si_no(x, y, texto):
        d.text((x * K, y * K), texto, font=fr, fill=(0, 0, 0))

    xr, wr = 720, 280  # columna derecha, donde terminan los "no"
    caja_t(C - 130, 10, 260, 60, 'Cuadro de la cámara')
    conector(d, [(C, 70), (C, 120)])
    rombo(d, C, 180, 340, 120, '¿Rostro en 3 cuadros seguidos?')
    conector(d, [(C + 170, 180), (xr, 180)])
    si_no(C + 185, 150, 'No')
    caja_t(xr, 150, wr, 60, 'Espera el siguiente cuadro')
    conector(d, [(C, 240), (C, 280)])
    si_no(C + 12, 245, 'Sí')
    rombo(d, C, 335, 300, 110, '¿Pasa pose y calidad?')
    conector(d, [(C + 150, 335), (xr, 335)])
    si_no(C + 165, 305, 'No')
    caja_t(xr, 300, wr, 70, 'No se anuncia, espera otra captura')
    conector(d, [(C, 390), (C, 425)])
    si_no(C + 12, 393, 'Sí')
    caja_t(C - 160, 425, 320, 64, 'Alinea el rostro y extrae su embedding')
    conector(d, [(C, 489), (C, 520)])
    caja_t(C - 160, 520, 320, 64, 'Fusiona los últimos 4 embeddings del rostro')
    conector(d, [(C, 584), (C, 625)])
    rombo(d, C, 690, 340, 130, '¿Distancia ≤ 0,67 y margen ≥ 20 %?')
    # Las dos salidas de la decisión se juntan antes de la presencia.
    conector(d, [(C - 170, 690), (95, 690), (95, 735)])
    si_no(C - 220, 660, 'Sí')
    # Solo el nombre espera 2 lecturas iguales. El desconocido se anuncia en cuanto aparece
    # (PresenciaManager.observarDesconocido).
    caja_t(15, 735, 160, 64, 'Nombre, tras 2 lecturas iguales')
    conector(d, [(C + 170, 690), (705, 690), (705, 735)])
    si_no(C + 185, 660, 'No')
    caja_t(625, 735, 160, 64, 'Desconocido')
    d.line([(95 * K, 799 * K), (95 * K, 835 * K), (705 * K, 835 * K), (705 * K, 799 * K)],
           fill=AZUL, width=3 * K, joint='curve')
    conector(d, [(C, 835), (C, 870)])
    rombo(d, C, 940, 340, 130, '¿Ya se anunció este rostro?')
    conector(d, [(C + 170, 940), (xr, 940)])
    si_no(C + 185, 910, 'Sí')
    caja_t(xr, 910, wr, 60, 'No repite el anuncio')
    conector(d, [(C, 1005), (C, 1040)])
    si_no(C + 12, 1008, 'No')
    caja_t(C - 130, 1040, 260, 60, 'Anuncia por voz')
    guardar(im, 'fig-flujo-vision.png')


def figura_flujo_presencia():
    """Presencia de una persona registrada como diagrama de flujo, en el mismo estilo que el de
    Visión (2026-11-10). Reemplaza el diagrama de estados (figura_presencia)."""
    im, d = lienzo(1020, 900)
    fr = fuente(20)
    C, xr, wr = 400, 720, 280

    def caja_t(x, y, w, h, texto):
        d.rounded_rectangle((x * K, y * K, (x + w) * K, (y + h) * K), radius=10 * K, fill='white',
                            outline=AZUL, width=2 * K)
        lineas = partir(d, texto, fr, (w - 20) * K)
        alto = len(lineas) * fr.size * 1.15
        texto_centrado(d, (x + w / 2) * K, (y + h / 2) * K - alto / 2, texto, fr, (w - 20) * K,
                       color=(0, 0, 0))

    def si_no(x, y, texto):
        d.text((x * K, y * K), texto, font=fr, fill=(0, 0, 0))

    caja_t(C - 150, 10, 300, 60, 'Rostro de una persona registrada')
    conector(d, [(C, 70), (C, 110)])
    rombo(d, C, 175, 360, 130, '¿Mismo nombre en 2 lecturas seguidas?')
    conector(d, [(C + 180, 175), (xr, 175)])
    si_no(C + 195, 145, 'No')
    caja_t(xr, 145, wr, 60, 'Sigue sin confirmar')
    conector(d, [(C, 240), (C, 280)])
    si_no(C + 12, 245, 'Sí')
    caja_t(C - 150, 280, 300, 64, 'Presente, se anuncia una vez')
    conector(d, [(C, 344), (C, 385)])
    rombo(d, C, 450, 360, 130, '¿Deja de verse durante 350\xa0ms?')
    conector(d, [(C + 180, 450), (xr, 450)])
    si_no(C + 195, 420, 'No')
    caja_t(xr, 415, wr, 70, 'Sigue presente, sin repetir el anuncio')
    conector(d, [(C, 515), (C, 555)])
    si_no(C + 12, 520, 'Sí')
    caja_t(C - 150, 555, 300, 60, 'Ausencia temporal')
    conector(d, [(C, 615), (C, 655)])
    rombo(d, C, 720, 360, 130, '¿Reaparece en los 650\xa0ms siguientes?')
    conector(d, [(C + 180, 720), (xr, 720)])
    si_no(C + 195, 690, 'Sí')
    caja_t(xr, 685, wr, 70, 'Vuelve a presente, sin nuevo anuncio')
    conector(d, [(C, 785), (C, 820)])
    si_no(C + 12, 790, 'No')
    caja_t(C - 170, 820, 340, 70, 'No presente, si vuelve se anunciará de nuevo')
    guardar(im, 'fig-flujo-presencia.png')


def figura_resumen():
    """Figura 1.2 del Cap. 1 (resumen visual de la solución). Misma distribución y verbos que la
    versión que hizo el autor (figuras/figura1.png), con los dos huecos cerrados (la cámara entrega
    imágenes al pipeline y el resultado vuelve al aplicativo) y la pantalla real de DimeQuién."""
    im, d = lienzo(1300, 800)
    negro = (0, 0, 0)
    fr = fuente(21)

    def rotulo(x, y, texto, ancho=200):
        texto_centrado(d, x * K, y * K, texto, fr, ancho * K, color=negro)

    def caja_simple(x, y, w, h, texto):
        d.rounded_rectangle((x * K, y * K, (x + w) * K, (y + h) * K), radius=8 * K, fill='white',
                            outline=AZUL, width=2 * K)
        lineas = partir(d, texto, fr, (w - 20) * K)
        alto = len(lineas) * fr.size * 1.15
        texto_centrado(d, (x + w / 2) * K, (y + h / 2) * K - alto / 2, texto, fr, (w - 20) * K,
                       color=negro)

    # Fila 1, usuario y aplicativo.
    icono_persona(d, 250, 175, 110)
    rotulo(250, 240, 'Usuario')
    tel = telefono_con_pantalla('05-vision-reconoce', 250)
    im.paste(tel, (int(960 * K - tel.width / 2), 40 * K))
    rotulo(960, 295, 'Aplicativo DimeQuién', 260)
    conector(d, [(320, 165), (885, 165)], 'Interactúa', (600, 132), 200)
    conector(d, [(885, 70), (250, 70), (250, 108)], 'Retroalimentación de audio', (565, 37), 300)

    # Reparto desde el aplicativo hacia sus tres partes.
    yb = 360
    d.line([(960 * K, 330 * K), (960 * K, yb * K)], fill=AZUL, width=3 * K)
    d.line([(220 * K, yb * K), (1080 * K, yb * K)], fill=AZUL, width=3 * K)
    d.line([(960 * K, yb * K), (1080 * K, yb * K)], fill=AZUL, width=3 * K)
    conector(d, [(220, yb), (220, 440)], 'Utiliza', (275, 385), 90)
    conector(d, [(650, yb), (650, 440)], 'Ejecuta y recibe el resultado', (790, 385), 260, doble=True)
    conector(d, [(1080, yb), (1080, 425)], 'Gestiona', (1140, 385), 100)

    # Fila 2.
    caja_simple(120, 440, 200, 80, 'Cámara del teléfono')  # x desde 120 deja margen a la izquierda
    caja_simple(520, 440, 260, 80, 'Pipeline de reconocimiento facial')
    base_datos(d, 1080, 480, 90)
    rotulo(1080, 535, 'Base de datos local', 220)
    conector(d, [(320, 480), (520, 480)], 'Entrega imágenes', (420, 447), 180)
    conector(d, [(780, 480), (1030, 480)], 'Consulta y guarda', (905, 447), 200, doble=True)

    # Fila 3.
    conector(d, [(220, 520), (220, 600)], 'Captura', (270, 545), 90)
    for dx in (-60, 0, 60):
        icono_persona(d, 220 + dx, 660, 70)
    rotulo(220, 712, 'Personas frente a la cámara', 300)
    d.line([(650 * K, 520 * K), (650 * K, 560 * K)], fill=AZUL, width=3 * K)
    d.line([(530 * K, 560 * K), (770 * K, 560 * K)], fill=AZUL, width=3 * K)
    conector(d, [(530, 560), (530, 620)], 'Registra', (470, 570), 100)
    conector(d, [(770, 560), (770, 620)], 'Reconoce', (835, 570), 100)
    caja_simple(430, 620, 200, 80, 'Nuevas identidades')
    caja_simple(660, 620, 220, 80, 'Persona conocida o desconocida')
    conector(d, [(1080, 570), (1080, 620)], 'Almacena', (1015, 580), 110)
    caja_simple(980, 620, 200, 80, 'Identidades y configuraciones')
    guardar(im, 'fig-resumen.png')


def figura_conceptual_tecnica():
    """Vista técnica, como la Fig. 3.4 de Laboratorio remoto. Ya no se usa en el libro. Hardware, bibliotecas y aplicativo,
    con lo que viaja en cada flecha. La Fig. 1.1 del Cap. 1 es la vista funcional."""
    im, d = lienzo(1440, 810)
    negro = (0, 0, 0)
    fl, fb = fuente(19), fuente(21, 'b')

    def rotulo(x, y, texto, ancho=130):
        texto_centrado(d, x * K, y * K, texto, fl, ancho * K, color=negro)

    # Usuario, fuera del teléfono.
    icono_persona(d, 85, 430, 90)
    rotulo(85, 480, 'Usuario o acompañante', 140)
    recuadro_punteado(d, 205, 30, 1430, 800, 'Teléfono Android, sin conexión a INTERNET', abajo=True)
    # Encabezados de las tres columnas.
    texto_centrado(d, 320 * K, 52 * K, 'Componentes del teléfono', fb, 170 * K, color=negro)
    # Silueta del teléfono alrededor de los cuatro componentes, para que se lean como partes del
    # mismo aparato y no como equipos separados.
    d.rounded_rectangle((245 * K, 112 * K, 395 * K, 690 * K), radius=28 * K, outline=AZUL,
                        width=3 * K)
    d.line([(300 * K, 126 * K), (340 * K, 126 * K)], fill=AZUL, width=3 * K)
    d.line([(295 * K, 676 * K), (345 * K, 676 * K)], fill=AZUL, width=3 * K)
    texto_centrado(d, 735 * K, 70 * K, 'Bibliotecas', fb, 300 * K, color=negro)
    logo = logo_app(46)
    im.paste(logo, (1110 * K, 58 * K))
    d.text((1170 * K, 70 * K), 'Aplicativo DimeQuién', font=fb, fill=negro)

    # Columna de hardware.
    filas = {'camara': 175, 'micro': 335, 'tactil': 465, 'parlante': 600}
    icono_camara(d, 320, filas['camara'], 70)
    rotulo(320, filas['camara'] + 38, 'Cámara')
    icono_microfono(d, 320, filas['micro'], 70)
    rotulo(320, filas['micro'] + 38, 'Micrófono')
    icono_tactil(d, 320, filas['tactil'], 70)
    rotulo(320, filas['tactil'] + 40, 'Pantalla táctil', 160)
    icono_parlante(d, 320, filas['parlante'], 70)
    rotulo(320, filas['parlante'] + 38, 'Parlante')

    # Columna de bibliotecas.
    xb, wb = 570, 330
    caja(d, xb, 115, wb, 120, 'Reconocimiento facial',
         'CameraX, ML Kit, OpenCV y TensorFlow Lite con MobileFaceNet')
    caja(d, xb, 265, wb, 62, 'Vosk', 'Comandos de voz')
    caja(d, xb, 345, wb, 62, 'Reconocedor de Android', 'Dictado de nombres')
    caja(d, xb, 565, wb, 70, 'Síntesis de voz de Android')
    caja(d, xb, 680, wb, 80, 'Room', 'Base de datos local')

    # Columna del aplicativo.
    xa, wa = 1060, 340
    caja(d, xa, 115, wa, 120, 'Reconocimiento y presencia',
         'Decide de quién es cada rostro y lo anuncia una sola vez')
    d.rounded_rectangle((xa * K, 290 * K, (xa + wa) * K, 645 * K), radius=10 * K, fill='white',
                        outline=AZUL, width=2 * K)
    texto_centrado(d, (xa + wa / 2) * K, 300 * K, 'Pantallas', fb, wa * K, color=negro)
    im.paste(pantalla('02-menu-de-inicio', 140), (int((xa + wa / 2 - 70) * K), 335 * K))

    # Flujos, cada flecha con lo que lleva.
    conector(d, [(130, 335), (280, 335)], 'Habla', (165, 305), 70)
    conector(d, [(130, 465), (285, 465)], 'Toca', (165, 435), 70)
    conector(d, [(275, filas['parlante']), (85, filas['parlante']), (85, 520)], 'Oye', (150, 570), 70)
    conector(d, [(365, filas['camara']), (xb, filas['camara'])], 'Imágenes', (467, 145), 130)
    conector(d, [(xb + wb, filas['camara']), (xa, filas['camara'])], 'Embedding', (980, 145), 140)
    conector(d, [(xa + wa / 2, 235), (xa + wa / 2, 290)], 'Nombre o desconocido',
             (xa + wa / 2 + 105, 245), 170)
    conector(d, [(355, filas['micro']), (470, filas['micro']), (470, 296), (xb, 296)])
    conector(d, [(470, filas['micro']), (470, 376), (xb, 376)])
    rotulo(437, filas['micro'] - 30, 'Audio', 60)
    conector(d, [(xb + wb, 296), (xa, 296)], 'Comando', (980, 266), 140)
    conector(d, [(xb + wb, 376), (xa, 376)], 'Nombre dictado', (980, 346), 140)
    conector(d, [(355, filas['tactil']), (xa, filas['tactil'])], 'Toques', (735, 435), 130)
    conector(d, [(xa, filas['parlante']), (xb + wb, filas['parlante'])], 'Texto', (980, 570), 140)
    conector(d, [(xb, filas['parlante']), (365, filas['parlante'])], 'Voz', (467, 570), 130)
    conector(d, [(xb + wb, 720), (xa + wa / 2, 720), (xa + wa / 2, 645)],
             'Personas, prototipos y ajustes', (1040, 728), 260, doble=True)
    guardar(im, 'fig-conceptual.png')


def figura_relacional():
    # Solo las tablas de la solución. log y log_rechazos fueron de auditoría durante el desarrollo
    # y no van en el libro (decisión del autor, 2026-11-10).
    im, d = lienzo(640, 220)
    a = 270
    tabla_bd(d, 10, 10, a, 'personas', [
        ('idPersona', 'PK'), ('nombre', 'único'), ('embedding', 'prototipo'),
        ('fechaRegistro', ''), ('activo', '')])
    tabla_bd(d, 340, 10, a, 'configuraciones', [('clave', 'PK'), ('valor', '')])
    guardar(im, 'fig-relacional.png')


def figura_navegacion():
    """Navegación con miniaturas de las pantallas reales, como Laboratorio remoto (Fig. 3.1)."""
    tw = 190
    th = round(tw * 2175 / 1080)
    # Detalle y Nombre ya no van aquí, se ven en las figuras de registro y de gestión.
    # Punto de entrada arriba (usuario y pantalla de carga), como Usuario → navegador → inicio de
    # sesión en la Fig. 3.1 de Laboratorio remoto.
    fn = fuente(20, 'b')
    xs = {'izq': 100, 'centro': 540, 'der': 980}
    y0 = 10
    y1 = y0 + th + 110
    y2 = y1 + th + 150
    im, d = lienzo(1300, y2 + th + 60)

    def miniatura(nombre, x, y, titulo):
        im.paste(pantalla(nombre, tw), (x * K, y * K))
        texto_centrado(d, (x + tw / 2) * K, (y + th + 6) * K, titulo, fn, (tw + 60) * K)

    m0 = y0 + th / 2
    actor(d, 300, m0, 150)
    texto_centrado(d, 300 * K, (m0 + 85) * K, 'Usuario', fn, 200 * K, color=(0, 0, 0))
    miniatura('01-pantalla-de-carga', xs['centro'], y0, 'Pantalla de carga')
    conector(d, [(360, m0), (xs['centro'], m0)])
    conector(d, [(xs['centro'] + tw / 2, y0 + th + 34), (xs['centro'] + tw / 2, y1)])
    miniatura('37-guia-leccion-1-hablar', xs['izq'], y1, 'Guía')
    miniatura('02-menu-de-inicio', xs['centro'], y1, 'Menú de inicio')
    miniatura('configuracion/01_ajustes_principales', xs['der'], y1, 'Configuración')
    recuadro_punteado(d, 40, y2 - 45, 1260, y2 + th + 45, '')
    ft = fuente(20)
    titulo = 'Pantallas principales'
    d.text((1248 * K - d.textlength(titulo, font=ft), (y2 - 37) * K), titulo, font=ft, fill=GRIS)
    miniatura('04-vision', xs['izq'], y2, 'Visión')
    miniatura('08-agregar-persona-autorizacion', xs['centro'], y2, 'Agregar persona')
    miniatura('14-personas-lista', xs['der'], y2, 'Personas')

    # Flechas sin etiquetas (decisión del autor, 2026-11-10). El diagrama muestra la estructura,
    # cómo se pasa de una pantalla a otra (voz, toque o gestos) lo explica el texto.
    m1, m2 = y1 + th / 2, y2 + th / 2
    abajo1 = y1 + th + 34
    conector(d, [(xs['centro'], m1), (xs['izq'] + tw, m1)])
    conector(d, [(xs['centro'] + tw, m1), (xs['der'], m1)])
    conector(d, [(xs['centro'] + tw / 2, abajo1), (xs['centro'] + tw / 2, abajo1 + 35),
                 (xs['izq'] + 150, abajo1 + 35), (xs['izq'] + 150, y2)])
    conector(d, [(xs['izq'] + 40, abajo1), (xs['izq'] + 40, y2)])
    conector(d, [(xs['izq'] + tw, m2), (xs['centro'], m2)], doble=True)
    conector(d, [(xs['centro'] + tw, m2), (xs['der'], m2)], doble=True)
    guardar(im, 'fig-navegacion.png')


if __name__ == '__main__':
    figura_flujo_vision()
    figura_flujo_presencia()
    figura_resumen()
    figura_conceptual()
    figura_relacional()
    figura_navegacion()
    figura_pipeline()
    figura_presencia()
    figura_configuracion()
    figura_inicio()
    figura_vision()
    figura_registro()
    figura_gestion()
