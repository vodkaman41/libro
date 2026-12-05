# Pruebas cuantitativas (4.3), versión 2

Reemplaza a la corrida del 24 de noviembre (`pruebas/cuantitativas/`), que queda como ensayo y no va
al libro. Decidido con el autor el 2026-11-25.

## Qué cambia frente a la versión 1

| | Versión 1 | Versión 2 |
|---|---|---|
| Pregunta | Precisión, tiempo y consumo, con galerías de 9 y 29 | ¿Cómo se compara DimeQuién con las aplicaciones asistivas de los antecedentes? |
| Fotografías | Cualquiera de LFW y FairFace | Solo en condiciones ideales: un rostro, casi de frente y ojos abiertos según ML Kit |
| Registrados | 9 (uno no quedó registrado) | 10, cada uno con su fotografía más de frente |
| Consultas | 45 | 100 (10 por persona) |
| Desconocidos | 350 | 350 (50 por grupo de FairFace) |
| Galerías | 9 y 29 | Solo 10 |
| Pausa | Negra, luego gris | Gris desde el principio, también al registrar |
| Tiempo por foto | 3 s + 1,5 s de pausa | 2 s + 1,5 s de pausa (el nombre suena a los ~0,4 s; la pausa debe superar 350 + 650 ms) |
| Corridas | Una por galería | Una sola, de unos 26 min (autor, 2026-11-25: que la prueba no sea tan larga) |
| Metas | Sin fuente | Cada una con su fuente (tabla abajo) |

**Condición ideal**, fijada antes de medir: giro < 15°, inclinación < 10°, ladeado < 15° y los dos ojos
con probabilidad de abiertos ≥ 0,8, con las detecciones de ML Kit que se corrieron en el teléfono para
el laboratorio (`mlkit_lfw.csv`, `mlkit_fairface.csv`). Es más estrecha que el nivel Normal (30, 20 y
25 grados y 0,4) para que la foto siga pasando el filtro después del monitor y la cámara. Se excluyó a
mano `Andre_Agassi_0020.jpg` (una pelota le tapa la cara).

## Metas

| Meta | Condición | Fuente |
|---|---|---|
| M1 | FPIR < 1 % con 95 % de confianza (0 de 350 basta, regla del tres) | Regla con que el Cap. 3 eligió umbral y margen |
| M2 | TPIR por anuncio ≥ 94,65 % | Exactitud más alta de las apps asistivas en teléfono de los antecedentes (Aza et al.) |
| M3 | Mediana hasta que empieza el nombre < 1 s | Límite de 1 s de Nielsen (1993) |

Tiempos por etapa y memoria se informan sin meta (comparación con los 18 ms de MobileFaceNets y con el
requerimiento de 4 GB).

## Selección

`py pruebas/cuantitativas-v2/scripts/seleccionar.py` (desde la raíz de "trabajo de grado"), semilla
20261126. Ya está hecha: `fotos/`, `seleccion.csv`, `secuencias.js`, `presentar.html` y `registrar.html`.

| Código | Nombre | Persona de LFW |
|---|---|---|
| P01 | Julia | Lindsay Davenport |
| P02 | Sergio | Lance Armstrong |
| P03 | Gonzalo | Andre Agassi |
| P04 | Bruno | Saddam Hussein |
| P05 | Pablo | Arnold Schwarzenegger |
| P06 | Mauricio | Jean Chretien |
| P07 | Patricia | Jennifer Capriati |
| P08 | Pedro | Hans Blix |
| P09 | Daniel | Ricardo Lagos |
| P10 | Beatriz | Britney Spears |

## Pasos (los hace el autor)

Mismo montaje del 24 de noviembre: teléfono en el soporte, monitor, cable USB, APK de depuración.
En Git Bash, desde la raíz del proyecto Android, con la salida apuntando a esta carpeta:

```
export OUT="C:/Users/diego/Documents/trabajo de grado/pruebas/cuantitativas-v2"
```

1. **Dejar la app limpia.** `dev/pruebas.sh de-cero` (respalda la base y borra personas, log y
   configuración, así que todo queda por defecto). Abrir la app y dar los permisos.
   `dev/pruebas.sh diag on`.
2. **Registrar a los diez.** Abrir `registrar.html` en el monitor (F11). Para cada uno, en Agregar
   persona: "sí" a la autorización, apuntar al monitor hasta "Ya tengo las fotos" y escribir el
   nombre con el teclado. Con → se pasa al siguiente. Revisar que la lista diga "Hay 10 personas".
   `dev/pruebas.sh db`.
3. **Ensayo.** `presentar.html`, tecla **1** (8 fotos). Ver en el teléfono que el rostro se vea de
   un tamaño parecido al de la versión 1 y que diga nombres y "Una persona que no conozco".
4. **Corrida.**
   - `dev/pruebas.sh reloj`
   - En otra terminal: `dev/pruebas.sh voz "$OUT/corridas/corrida1"` (se deja corriendo).
   - Visión abierta, `presentar.html`, tecla **2**. Unos 26 min sin tocar nada.
   - Al terminar: guardar el CSV descargado en `corridas/corrida1/`, cortar `voz` con Ctrl+C,
     `dev/pruebas.sh db`, `dev/pruebas.sh diag sacar`, `dev/pruebas.sh reloj`. Mover las carpetas
     `db_*` y `diagnostico_*` a `corridas/corrida1/`.
5. **Memoria.** *No se repitió (autor, 2026-11-25): se usa la de `pruebas/cuantitativas/ram/`, medida con el
   mismo APK (compilado el 24 nov 22:27, sin recompilar).* Para repetirla: `dev/pruebas.sh ram 300` y, mientras corre, 2 min en Visión con el ensayo (tecla 1)
   y luego Agregar persona hasta "Ya tengo las fotos" (cancelar sin guardar).
6. `dev/pruebas.sh diag off`.

Tiempo total: unos 45 min.

## Análisis (lo hace Claude)

Adaptar `pruebas/cuantitativas/scripts/analizar.py` y `figura_libro.py` a esta carpeta (una corrida, `corrida1`, sin galería de 29), llenar las tablas "Por medir" de la 4.3 y escribir los
párrafos de resultado.
