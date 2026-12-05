# Pruebas cuantitativas (4.3): datos y resultados

Banco con pantalla del 24 y 25 de noviembre de 2026, con el teléfono Samsung SM-A566E y el APK de
depuración. Los resultados para el libro están en `resultados/`. Todo lo demás son los datos crudos
de los que salen.

## Dónde está cada cosa

| Carpeta o archivo | Contenido |
|---|---|
| `resultados/resultados-4.3.md` | Consolidado: metas M1–M7, precisión con intervalos, tiempos, sin respuesta, por persona, memoria y almacenamiento. |
| `resultados/resultados-4.3.xlsx` | Las mismas cifras, más el detalle de cada fotografía, la curva DET, el reloj y la serie de RAM. |
| `resultados/figuras/` | `det.png` (curva DET), `distancias.png` (histograma de distancias) y `ram.png` (memoria en el tiempo). |
| `corridas/galeria10_gris/` | Corrida válida con la galería de 10, fondo gris. |
| `corridas/galeria30_gris/` | Corrida válida con la galería de 30, fondo gris. |
| `corridas/galeria30_negro/` | Primera corrida de 30, con negro entre fotos. Se descartó y es la evidencia de por qué se cambió a gris. |
| `corridas/ensayo/`, `corridas/ensayo2/` | Ensayos de 8 fotos para ajustar el montaje. `ensayo/` tiene la única grabación de pantalla de una corrida. |
| `registro/` | Registro de las personas con la cámara: video, base de datos y diagnóstico de cada registro. |
| `ram/` | Serie de memoria (PSS cada ~2,5 s) y la base de datos al terminar. |
| `almacenamiento.txt` | Tamaño del APK y de los datos de la app. |
| `reloj.txt` | Desfase entre el reloj del teléfono y el del computador, medido antes y después de cada corrida. |
| `ajustes_telefono.txt` | Ajuste de pantalla encendida durante las pruebas y su restauración. |
| `fotos/`, `seleccion.csv`, `secuencias.js` | Fotografías elegidas con semilla fija (20261124): registro, consultas y desconocidos, y el orden de cada corrida. |
| `presentar.html`, `registrar.html` | Páginas que mostraron las fotos en el monitor. |
| `scripts/` | `seleccionar.py`, `analizar.py`, `pruebas.sh` y `DistractoresTest.kt`, que cargó en la app a los 20 registrados sin cámara. Son copias: en el proyecto Android viven en `dev/banco43/`, `dev/` y `app/src/androidTest/`. |
| `scripts/figura_libro.py` | Figura 4.3 del libro (`libro/figuras/banco-distancias.pdf`). Se corre desde la raíz de "trabajo de grado" con `py pruebas/cuantitativas/scripts/figura_libro.py`. |

## Cada corrida tiene

- `presentacion_*.csv`: cada fotografía con su hora de aparición y desaparición, según el reloj del computador.
- `voz.txt`: hora (reloj del teléfono) en que empezó cada aviso y qué dijo.
- `db_*/databases/app.db`: base de la app al terminar. La tabla `log` tiene una fila por comprobación y `log_rechazos` cada rostro descartado. Se abre con sqlite3; los embeddings son float32 big-endian.
- `diagnostico_*/`: cada etapa de cada comprobación, con los tiempos, el candidato más cercano, el segundo y el recorte alineado.

## Cómo se repite el análisis

Desde la raíz del proyecto Android:

```
py dev/banco43/analizar.py
```

El script lee `pruebas/cuantitativas/` del proyecto Android y escribe en `resultados/`.
