"""Figuras de las pruebas de integración (Cap. 4, 4.2), con las capturas de pruebas/integracion/.

Uso, desde la raíz del trabajo de grado:  py libro/figuras/capturas/armar_figuras_cap4.py
Mismo estilo que las figuras del Cap. 3 (armar_figuras.py): pantallas con título (a), (b)... arriba
y, en un globo, lo que dijo el aplicativo.

2026-11-30 (autor, opción B de evidencias): para que las capturas se lean, cada pantalla se recorta
a la zona con información (sin la barra de navegación ni los botones de abajo) y las figuras van en
filas de hasta tres pantallas. Lo que dijo el aplicativo queda en el globo. Todas las pantallas
miden lo mismo en el libro: el tamaño de inserción en LaTeX sale de ANCHO_CM (ver ancho_latex).
"""
from PIL import Image
import armar_figuras as af

af.ORIGEN = af.RAIZ / 'pruebas' / 'integracion'
# La grabadora de pantalla dejó su cronómetro sobre el logo de la universidad en varias capturas.
# El encabezado es igual en todas las pantallas, así que se copia de una captura limpia.
_LIMPIA = Image.open(af.ORIGEN / 'figuras' / 'F2_p5_leccion4.png').convert('RGB')
_ZONA = (480, 120, 1080, 300)  # también tapa la barra flotante de la grabadora

# Zonas de recorte en la captura de 1080 x 2340, todas de la misma altura para alinear las filas.
ALTO_RECORTE = 1560
ARRIBA = (0, 120, 1080, 120 + ALTO_RECORTE)   # título de la pantalla y su contenido
VISION = (0, 400, 1080, 400 + ALTO_RECORTE)   # cámara y recuadro con lo que se anunció

ANCHO = 250        # ancho de cada pantalla en el lienzo (px a escala 1)
ANCHO_CM = 3.8     # ancho de cada pantalla impresa en el libro


# Capturas sin cronómetro encima, donde el parche se notaría (fondo oscurecido por un diálogo).
SIN_PARCHE = {'figuras/F10_p1_eliminar'}


def pantalla(nombre, caja):
    im = Image.open(af.ORIGEN / f'{nombre}.png').convert('RGB')
    if nombre not in SIN_PARCHE:
        im.paste(_LIMPIA.crop(_ZONA), _ZONA[:2])
    im = im.crop(caja)
    return im.resize((ANCHO * af.K, round(ANCHO * af.K * im.height / im.width)), Image.LANCZOS)


def fila(paneles, separacion=50, respuestas=None, ancho_lienzo=None):
    """paneles = [(captura, caja, título, frase)]. Devuelve la imagen de una fila a escala K."""
    alto_p = round(ANCHO * ALTO_RECORTE / 1080)
    n = len(paneles)
    ancho_total = ancho_lienzo or n * ANCHO + (n - 1) * separacion + 20
    im, d = af.lienzo(ancho_total, alto_p + 300)
    y0 = 50 * af.K
    x_ini = (ancho_total - (n * ANCHO + (n - 1) * separacion)) // 2
    xs = []
    fondo = y0 + alto_p * af.K
    for i, (nombre, caja, titulo, frase) in enumerate(paneles):
        x = (x_ini + i * (ANCHO + separacion)) * af.K
        xs.append(x)
        im.paste(pantalla(nombre, caja), (x, y0))
        af.texto_centrado(d, x + ANCHO * af.K / 2, y0 - 36 * af.K, titulo, af.fuente(23),
                          ANCHO * af.K * 1.3)
        if frase:
            fondo = max(fondo, af.globo(d, x, y0 + (alto_p + 8) * af.K, ANCHO, frase))
    for i, r in enumerate(respuestas or []):
        if r is not False:
            x0, x1 = xs[i] + (ANCHO + 12) * af.K, xs[i + 1] - 12 * af.K
            y = y0 + alto_p * af.K * 0.42
            af.flecha(d, x0, x1, y)
            if r:  # el texto va encima de la flecha, subiendo una línea por cada renglón
                f = af.fuente(21)
                lineas = af.partir(d, f'“{r}”', f, x1 - x0 + 40 * af.K)
                alto = len(lineas) * f.size * 1.15
                af.texto_centrado(d, (x0 + x1) / 2, y - 20 * af.K - alto - 6 * af.K, f'“{r}”', f,
                                  x1 - x0 + 40 * af.K)
    # la fila termina bajo el globo más alto, sin el blanco sobrante
    return im.crop((0, 0, im.width, int(fondo + 30 * af.K)))


def apilar(filas):
    ancho = max(f.width for f in filas)
    im = Image.new('RGB', (ancho, sum(f.height for f in filas)), 'white')
    y = 0
    for f in filas:
        im.paste(f, ((ancho - f.width) // 2, y))
        y += f.height
    return im


def guardar(im, nombre):
    af.guardar(im, nombre)
    ancho_px = Image.open(af.DESTINO / nombre).width
    print(f'  ancho para LaTeX: {ancho_px / ANCHO * ANCHO_CM:.1f}cm')


def figura_prueba_configuracion():
    # Solo el requerimiento (autor, 2026-11-29): salieron el reinicio y la restauración.
    guardar(fila([('F1_p5', ARRIBA, '(a) Lenta y Estricta', None),
                   ('F1_p4', VISION, '(b) Visión con Estricta', 'Obdula')]),
            'fig-prueba-configuracion.png')


def figura_prueba_guia():
    guardar(apilar([
        fila([('figuras/F2_p1_leccion1', ARRIBA, '(a) Lección 1',
               'Cuando suene un tono, te escucho. Pruébalo, di sí.'),
              ('figuras/F2_p3_guarde_a_carlos', ARRIBA, '(b) Lección 2', 'Guardé a Carlos.'),
              ('figuras/F2_p4_leccion3_muy_bien', ARRIBA, '(c) Lección 3', 'Muy bien.')]),
        fila([('figuras/F2_p5_leccion4', ARRIBA, '(d) Lección 4',
               'Desliza con dos dedos hacia la derecha.'),
              ('figuras/F2_p5_listo', ARRIBA, '(e) Final', '¡Listo!')]),
    ]), 'fig-prueba-guia.png')


def figura_prueba_reconocimiento():
    guardar(apilar([
        fila([('F3_p1', VISION, '(a) Monitor en negro', 'No veo a nadie'),
              ('figuras/F3_p2_obdula', VISION, '(b) A', 'Obdula')]),
        fila([('figuras/F4_p1_desconocida', VISION, '(c) B', 'Una persona que no conozco'),
              ('figuras/F4_p2_par', VISION, '(d) A y B', 'Obdula. Una persona que no conozco')]),
    ]), 'fig-prueba-reconocimiento.png')


def figura_prueba_registro():
    # Un panel por paso de los tres casos de la ficha (autor, 2026-11-29, evidencia en 4.2).
    guardar(apilar([
        fila([('F6_p2', ARRIBA, '(a) Autorización',
               'Primero pregúntale si acepta que guarde su cara. Si acepta, elige sí.'),
              ('F7_p2', ARRIBA, '(b) A y B', 'Apunta a una sola persona'),
              ('figuras/F7_p3_ya_tengo_las_fotos', ARRIBA, '(c) Solo A', 'Ya tengo las fotos')]),
        fila([('figuras/F7_p4_guarde_a_obdula', ARRIBA, '(d) Guardada', 'Guardé a Obdula.'),
              ('F7_p6', VISION, '(e) Visión', 'Obdula'),
              ('F7_p5', ARRIBA, '(f) Mismo nombre',
               'Ya hay alguien con ese nombre. Elige repetir o salir.')]),
    ]), 'fig-prueba-registro.png')


def figura_prueba_gestion():
    # Las flechas llevan lo que se dijo para pasar de una pantalla a la otra. La eliminación se
    # confirmó tocando Eliminar, por eso esa flecha no lleva texto.
    sep = 120
    ancho_lienzo = 3 * ANCHO + 2 * sep + 20
    guardar(apilar([
        fila([('figuras/F8_p1_personas', ARRIBA, '(a) Personas', 'Hay 7 personas'),
              ('F8_p4', ARRIBA, '(b) Detalle', 'Carlos. Elige una opción.'),
              ('figuras/F9_p2_cambie', ARRIBA, '(c) Nombre cambiado', 'Cambié el nombre a Camilo.')],
             separacion=sep, respuestas=['Carlos', 'editar, Camilo, sí'], ancho_lienzo=ancho_lienzo),
        fila([('figuras/F10_p1_eliminar', ARRIBA, '(d) Eliminar',
               '¿Eliminar a Camilo? Ya no voy a reconocer a Camilo.'),
              ('figuras/F10_p3_elimine', ARRIBA, '(e) Eliminada', 'Eliminé a Camilo.')],
             separacion=sep, respuestas=[None], ancho_lienzo=ancho_lienzo),
    ]), 'fig-prueba-gestion.png')


if __name__ == '__main__':
    figura_prueba_configuracion()
    figura_prueba_guia()
    figura_prueba_reconocimiento()
    figura_prueba_registro()
    figura_prueba_gestion()
