# Inventario de correcciones libro-V5 (2026-12-06)

Fuente: `libro-V5-Correccion.pdf`, 28 anotaciones del revisor (27 con comentario y un resaltado
sin comentario). Las páginas son las del PDF. La página impresa es unas diez menos (la 93 del PDF es
la 83 del libro). Criterios en `correcciones_recurrentes_revisor.md`.

Al hacer este inventario los `.tex` coincidían con la V5, así que ninguna corrección estaba
aplicada.

## Causas

Se reutilizan los códigos de la V4 y se agregan dos.

| Código | Causa |
|---|---|
| C2 | El Cap. 3 depende de otro capítulo. Falta la cita o se da por sabido algo definido en otra parte |
| C3 | Orden invertido. El texto usa cifras, tablas o reglas que se presentan más adelante |
| C4 | El experimento no se entiende. Falta de dónde salen los números o cómo se hizo |
| C5 | Redacción. Palabra que falta o que no es precisa |
| C6 | Sin evidencia visible. Se afirma algo y no se muestra con una figura, una tabla o una remisión explícita |
| F | Forma. Pseudocódigo, espacios en blanco, tipo de gráfico, orden entre figura y tabla |

## Lo que vuelve de la V4

En la V4 estos comentarios se marcaron como atendidos, pero el revisor los volvió a hacer.

| V4 | V5 | Qué pasó |
|---|---|---|
| #4, Room "ref??" | #1 | La cita no aparece en la mención de la pág. 38 |
| #61, origen del 90,3 % | #9 | Se respondió "mismo criterio de la prueba de detectores", pero esa prueba viene después |
| #15, #16, #17, #22, #24, pseudocódigo | #3 a #6 y #18 | Se entregó pseudocódigo en lenguaje llano, y el 2026-12-01 se simplificó más, "sin funciones". El revisor pide la forma formal |

Lección. Un comentario está atendido cuando un lector sin contexto encuentra la respuesta en la
misma página o antes. No basta con que la respuesta exista en otra parte del libro.

## Decisiones del autor (2026-12-06)

1. **Banco de prueba del Cap. 4.** Se queda con diez personas registradas. No se amplía a 30. El
   experimento se reescribe para que un lector sin contexto entienda sin dudas quiénes son los
   registrados, de dónde salen las 100 consultas y los 350 desconocidos, cómo se presentan al
   aplicativo y de dónde sale cada cifra.
2. **Pseudocódigo formal** con `\Require`/`\Ensure` (Entrada y Salida), variables inicializadas,
   `\For`, `\If`, `\Return` y llamados con nombres descriptivos en español, por ejemplo
   `DetectarRostros(cuadro)`. Primero se aprueba un ejemplo con el Algoritmo 3.4 y después se pasan
   los cinco.
3. **Citar en el texto toda ecuación, figura y tabla**, con frases como "Como se observa en la
   Tabla…" o "según la Ecuación…", variando la forma. Hoy hay cinco ecuaciones del Cap. 3 sin cita.
   Son `eq:solucion-similitud`, `eq:fusion`, `eq:distancia`, `eq:metricas-deteccion` y `eq:f1`. La
   única citada es `eq:similitud`. Las tablas y figuras visibles sí tienen cita.
4. **Orden del Cap. 3.** Lo pide el revisor y está por confirmar con el autor. Ver "Propuesta de
   orden de 3.3.5".

## Propuesta de orden de 3.3.5

El orden actual es 3.3.5.1 Algoritmo, 3.3.5.2 Selección de los modelos y 3.3.5.3 a 3.3.5.6 una
prueba en cada una. Ese orden se fijó en la V4 a partir del comentario #24. Por eso el algoritmo
usa cifras (90,3 %, 99,5 %, 0,67, 20 %) y tablas (3.8) que se presentan después, y de ahí salen
los comentarios #9 a #12, #16 y #19.

| Nuevo | Contenido | Comentarios que resuelve |
|---|---|---|
| 3.3.5 (introducción) | Qué hace el proceso y los pasos en palabras, sin cifras: detectar, filtrar por pose, alinear, filtrar por calidad, extraer, fusionar y decidir. Qué se elige (detector, extractor, umbral, margen) | Contexto para leer las pruebas |
| 3.3.5.1 Selección de los modelos | Datasets, Tabla de procedimiento y dónde se corrió cada prueba. La alineación la fija el extractor, con la plantilla de ArcFace y su cita | #20, #14 |
| 3.3.5.2 Prueba de detectores | Incluye el modo rápido frente al preciso de ML Kit, con sus cifras | #9, #11 |
| 3.3.5.3 Prueba de extractores | Incluye el efecto de la pose (99,5 % al 97,7 %) y, si cabe, el orden de colores | #12 |
| 3.3.5.4 Prueba de calibración | Abre con la regla de decisión (Ecuación de distancia y Algoritmo de decisión) porque es lo que calibra, y cierra con el 0,67 y el 20 % | #19 |
| 3.3.5.5 Prueba por grupo demográfico | Sin cambios de orden | |
| 3.3.5.6 Algoritmo de reconocimiento facial | Algoritmo formal y un párrafo por paso. Cada paso remite hacia atrás a la prueba que eligió la pieza. Los filtros llevan su evidencia gráfica | #7, #13, #15 |

Puntos a cuidar en el cambio.

- La prueba de extractores hoy cita la Ecuación de similitud (alineación), que quedaría después. Se
  resuelve diciendo en la prueba que los rostros se alinearon con la plantilla de cinco puntos de
  ArcFace, con su cita, y dejando las ecuaciones en 3.3.5.6.
- La prueba por grupo demográfico usa "el algoritmo completo". Hay que decir en una frase qué pasos
  incluye.
- Donde el texto remite a la Tabla de niveles (Tabla 3.5, en el Módulo de configuración) para un
  solo valor, se dice el valor ("el nivel Estricto exige el 20 %"). La tabla queda como resumen.
  Resuelve #10 y #16.

## Esqueleto de 3.3.5 (fase 2, 2026-12-06, por aprobar)

Cada bloque dice qué contiene, de dónde viene (líneas del `03-capitulo3.tex` actual) y qué cambia.
Los números de algoritmo cambian. El de decisión pasa a ser el 3.4 y el general el 3.5.

**3.3.5 Proceso de reconocimiento facial (introducción).** Se mantienen los dos párrafos actuales
(l. 806-820). Al segundo se le agrega una oración con los siete pasos en palabras y sin cifras
(detección, filtro de pose, alineación, filtro de calidad, extracción, fusión y decisión), para
que el lector sepa para qué sirve cada pieza que se elige.

**3.3.5.1 Selección de los modelos** (l. 1056-1085, sin cambio de fondo).
- Qué se eligió y por qué la alineación no se eligió aparte. Se agrega de forma explícita que la
  plantilla es la de cinco puntos que usan los extractores de la familia ArcFace en recortes de 112
  por 112 píxeles, con la cita `deng2019arcface` (#14).
- Los cuatro datasets, la Tabla de procedimiento y dónde se ejecutó cada prueba.

**3.3.5.2 Prueba de detectores** (l. 1087-1179).
- Igual que hoy, más la cita de las Ecuaciones de precisión, recall y F1 ("según las Ecuaciones…").
- **Nuevo.** Una fila "ML Kit, modo rápido" en `tab:lab-detectores`, generada en `tablas_libro.py`
  desde `01b_rostros_grandes.json` ("ML Kit fast": precisión 93,1 %, recall 90,3 %, F1 91,7 %, 508
  detecciones). Un párrafo la comenta: el modo rápido encuentra algo menos que el preciso, que es
  el que se comparó con los otros detectores. Resuelve #9 y #11, porque la cifra queda en su tabla
  y junto a ella.

**3.3.5.3 Prueba de extractores** (l. 1181-1259).
- La alineación deja de citar la ecuación de similitud, que ahora va después, y dice "alineado a la
  plantilla de cinco puntos de ArcFace".
- **Nuevo.** Una oración sobre la pose. Con MobileFaceNet, la exactitud baja del 99,5 % en LFW
  (rostros casi de frente) al 97,7 % en CFP-FP (uno de perfil), según la Tabla de extractores, y
  por eso el aplicativo descarta los rostros girados. Resuelve #12.
- **Se mueve aquí** el párrafo del orden de los colores (l. 989-995, hoy en Extracción), junto a
  "se comprobó que el modelo convertido da la misma exactitud", porque es un resultado de la prueba.

**3.3.5.4 Prueba de calibración del umbral y el margen** (l. 1263-1399).
- **Abre con la regla de decisión**, que se mueve desde el párrafo Decisión (l. 1022-1054): la
  Ecuación de distancia coseno, citada; el Algoritmo de decisión en forma formal, ahora el 3.4; y el
  ejemplo de Ana y Luis.
- Sigue igual: TPIR y FPIR, regla de elección, pares de ejemplo, simulación, barrido y resultado
  0,67 y 20 %. Resuelve #19.
- Donde dice "filtro de pose del nivel Normal" (l. 1315) se agrega qué es, en una frase.

**3.3.5.5 Prueba por grupo demográfico** (l. 1401-1452). Se explica en una frase qué incluye "el
algoritmo completo": detección con ML Kit, filtro de pose, alineación, extracción y decisión con
0,67 y 20 %.

**3.3.5.6 Algoritmo de reconocimiento facial** (l. 822-1054). Ahora va al final (#7).
- Introducción, Algoritmo general en forma formal (ahora el 3.5) y Figura de alineación.
- **Detección.** CameraX y salidas de ML Kit. Los modos remiten hacia atrás: "como se observa en
  la Tabla de detectores, el modo rápido encuentra el 90,3 %". El nivel Estricto y el Alto
  rendimiento se dicen con su valor, sin remitir a la Tabla 3.5 (#10). El 15 % frente al 20 %
  queda igual, ahora con la tabla ya vista. "Tarda menos tiempo" (#8). Los tres cuadros seguidos.
- **Filtro de pose.** Ángulos y ojos, y la remisión a la prueba de extractores. Va con una figura
  nueva de rostros aceptados y descartados (#13, ver Evidencia gráfica).
- **Alineación.** Tabla de la plantilla, las ecuaciones de similitud y de Umeyama, las dos citadas,
  y lo de la nariz.
- **Filtro de calidad.** Las tres medidas y una figura nueva (#15, ver Evidencia gráfica).
- **Extracción.** TensorFlow Lite, GPU y CPU. Los núcleos se dicen con su valor, 1, 2 o 4 según el
  nivel de Rendimiento, sin remitir a la Tabla 3.5 (#16).
- **Fusión.** La Ecuación de descarte, citada, y "cuadro con errores" (#17).
- **Decisión.** Un párrafo corto que aplica el Algoritmo 3.4 con umbral 0,67 y margen 20 %,
  elegidos en la prueba de calibración.

## Evidencia gráfica de los filtros (#13 y #15)

El autor no tiene fotografías propias para esto (2026-12-06).

- **Filtro de pose.** Ya existe `Laboratorio reconocimiento facial/final/figuras/caso_filtro_pose.png`
  (`experimentos/casos.py`, función `filtro_pose`). Muestra cuatro fotografías de LFW aceptadas y
  cuatro descartadas (por inclinación, giro y ojos cerrados), con sus ángulos. Tiene dos detalles.
  Los ángulos los estimó MediaPipe Face Landmarker (`mediapipefacelandmarker`, ya en la
  bibliografía), no ML Kit, y eso hay que decirlo en el texto. Además dice "rot." donde el libro
  dice "ladeado". Como LFW no está en este PC, se rearma con PIL a partir de los recortes del PNG,
  con las etiquetas corregidas.
- **Filtro de calidad.** No hay figura. La propuesta es tomar el recorte alineado de
  `figuras/recursos/persona-ejemplo.png`, el mismo de la Figura de alineación, y degradarlo
  artificialmente (más oscuro, con menos contraste y borroso). Cada versión se muestra con su
  brillo, su variación de intensidad y su nitidez, y si pasa o no los mínimos de 20, 15 y 40. El
  texto dice que la degradación es artificial. Hay que confirmar en `CalidadImagen.kt` (otro PC)
  qué núcleo del laplaciano usa la app, para que los números coincidan.

## Avance

- **2026-12-06. Fase 3 hecha.** Respaldo en `libro/respaldos/respaldo_2026-12-06_antes_correccion_V5/`.
  La 3.3.5 quedó con Selección de los modelos, las cuatro pruebas y el Algoritmo al final. Se
  atendieron los #7 a #12, #14, #16, #17, #19 y #20, y se citan las seis ecuaciones del Cap. 3.
  - `tablas/lab-detectores.tex` tiene una fila nueva con el modo rápido de ML Kit, agregada a mano
    como el resto de esa tabla (`tablas_libro.py` no la genera).
  - El párrafo del orden de los colores pasó de Extracción a la prueba de extractores. La regla de
    decisión (Ecuación de distancia, Algoritmo de decisión y ejemplo de Ana y Luis) abre la prueba de
    calibración. Los algoritmos pasan a ser el 3.4 (decisión) y el 3.5 (general).
  - No se agregó una oración con los pasos en la introducción de 3.3.5, porque su primer párrafo ya
    los nombra.
  - Los Algoritmos siguen en lenguaje llano hasta la fase 4. Quedan marcados con `% PENDIENTE fase 5`
    los lugares de las figuras de los filtros.
  - No se pudo compilar en este PC, porque le faltan babel-spanish, fontawesome5 y biber. Las
    referencias se revisaron con un script y no hay rotas en el Cap. 3. Hay que compilar en el otro
    PC. Ya había referencias rotas antes de este cambio: `tab:ficha-*` en el Cap. 4 y
    `fig:burndown` en los anexos.

- **2026-12-06. Fase 4 hecha.** Los cinco algoritmos están en forma formal, con Entrada y Salida,
  variables inicializadas, `\For`, `\If`, `\ElsIf`, `\Repeat` y `\Return`, y llamados con nombres
  descriptivos sin tildes (`CuadroMasReciente`, `DetectarRostros`, `DecidirIdentidad`). Atendidos
  los #3 a #6 y #18. Visión entrega cada comprobación al Algoritmo de presencia con
  `EntregarComprobacion`. En presencia, un desconocido reinicia la cuenta de comprobaciones iguales,
  como en `PresenciaManager.kt`.
  - **Por comprobar al compilar en el otro PC.** Que ningún `\Comment` se salga del margen y que
    `\ElsIf` se lea bien ("si no si … entonces").

- **2026-12-06. Fase 5, filtro de pose hecho (#13).** La figura `fig:filtro-pose` se arma con
  `figura_filtro_pose` en `armar_figuras.py`, con seis fotos de LFW en
  `figuras/recursos/filtro-pose/` (sacadas de `caso_filtro_pose.pdf`) y sus ángulos de MediaPipe.
  Muestra a), b) y c) aceptados, y d) por inclinación, e) por giro y f) por ojos cerrados. Se
  omitieron dos fotos que confundían: una con el rostro deformado y otra con tres rostros. El texto
  dice que los ángulos son de MediaPipe y no de ML Kit. **Hay que volver a correr el script en
  Windows**, porque aquí se armó con DejaVu en lugar de Calibri (`fuente()` usa DejaVu como
  respaldo cuando no encuentra Calibri).
- **Filtro de calidad (#15), detenido.** Antes de armar la figura hay que confirmar en
  `CalidadImagen.kt` tres cosas. Con el recorte de `persona-ejemplo.png` se obtuvo brillo 153,
  varianza 2795 (desviación 52,9) y varianza del laplaciano 1477.
  1. Si "Contraste mínimo 15" se compara con la varianza o con la desviación estándar. Con la
     varianza, solo una imagen casi plana baja de 15, porque un recorte normal da unos 2800. El
     libro dice "varianza".
  2. Si la intensidad es el promedio de R, G y B, como dice el libro, o la luma (`tiempoLumaMs` en
     el log de tiempos sugiere luma).
  3. Qué núcleo usa el laplaciano (4 vecinos u 8) y si se calcula sobre el recorte alineado de 112
     o sobre el recuadro del cuadro original.
  Si el libro no coincide con el código, hay que corregir también el párrafo del filtro de calidad.

- **2026-12-06. Fase 6 hecha (Cap. 4, #21 a #27).** Respaldo del Cap. 4 y de la figura de tiempos en
  `respaldo_2026-12-06_antes_correccion_V5/`.
  - **Diseño del banco reescrito.** Explica de qué dataset sale cada grupo. Una lista separa
    registrados, consultas y desconocidos: diez personas de LFW con al menos 11 fotografías ideales,
    una para el registro y diez de consulta, y 350 de FairFace. Dice por qué la pausa gris dura
    1,5 s, qué se registró y cómo se sincronizaron los relojes. También fija la regla para contar
    acierto, error o sin aviso, y desde cuándo se mide el tiempo. La TPIR y la FPIR dicen cuánto vale
    cada fotografía, y los dos "sin aviso" dicen su causa (filtro de pose y sin detección, según
    `resultados-4.3.md`). La FPIR frente al 1 % ya no remite a la calibración del Cap. 3.
  - **Figura de tiempos (#25).** Pasó a histograma en dos paneles, a) registrados y b)
    desconocidos, con intervalos de 25 ms, la mediana y el límite de 1 s
    (`pruebas/cuantitativas-v2/scripts/figura_tiempos.py`).
  - **Encuesta (#26, #27).** La tabla de preguntas y respuestas pasó a la subsección Encuesta,
    antes de la figura de resultados. El texto dice por qué no aparecen las columnas 1 y 2.
  - De las 5749 personas de LFW, 46 tienen al menos 11 fotografías ideales (`mlkit_lfw.csv`). No se
    puso la cifra en el libro, porque `seleccionar.py` además excluye a las personas usadas en otras
    pruebas y no se conoce cuántas quedaron.

- **2026-12-06. Fase 7 hecha (#28).** La tabla de cumplimiento de objetivos del Cap. 5 tiene una
  columna Evidencia, con remisiones explícitas.
  - Objetivo 1: Tabla de antecedentes, sección de Requerimientos y Tabla de versiones.
  - Objetivo 2: Figura conceptual, Figura de la base de datos, Tabla de historias y Figura de
    navegación.
  - Objetivo 3: sección de Implementación, Algoritmos 3.1 a 3.5, Tabla de requerimientos y
    secciones, y Selección de los modelos.
  - Objetivo 4: Pruebas de integración y Tablas de precisión, tiempos, encuesta y verificación de
    los no funcionales.
  - Los textos de los objetivos 2 y 3 dicen de forma explícita cómo se distingue a registrados de
    desconocidos y cómo se registran rostros nuevos, que es lo que piden los objetivos.
  - Se comprobaron las cifras de la tabla contra el Cap. 3: 14 funcionales, siete no funcionales y
    17 historias.
  - En las conclusiones del Cap. 4, "el 1 % con que se calibró" pasó a "el 1 % que se aceptó como
    máximo al elegir el umbral y el margen", igual que en #24.

- **2026-12-06. Este PC ya compila.** Se instalaron `texlive-lang-spanish`, `texlive-bibtex-extra`
  y `biber` con apt, y `fontawesome5` desde CTAN en `~/texmf`. Para compilar se corre
  `pdflatex`, luego `biber` en la carpeta de salida con `BIBINPUTS=libro/`, y dos veces más
  `pdflatex`. El PDF de prueba se generó en el scratchpad, sin tocar `main.pdf`.
  - Al compilar salió que un `\Call` dentro de otro `\Call` rompe `algpseudocode`. Se corrigió en
    el Algoritmo 3.3 con las variables `instruccion` y `fecha`. En el 3.2, la rama de ausencia
    temporal pasó a un `si` anidado, porque un renglón se partía.
  - **#1 hecho.** El revisor marcó "La base de datos se construyó con Room", y ahí se agregó
    `\cite{androidroom}`.
  - **#2 hecho.** El espacio en blanco aparecía porque la figura de navegación era `[H]` y no cabía
    después de la tabla de historias. Por decisión del autor ahora flota (`[!tbp]`). La pág. 41 se
    llena con el texto de 3.2.4 y la figura queda sola en la pág. 42.

- **2026-12-06. Búsqueda de evidencia para el filtro de calidad (#15), sin resultado.** El autor
  no puede tomar fotos ni medir por ahora, y no quiere una figura con degradación artificial.
  - Ninguna de las 41 fotos que traen las figuras del laboratorio y del libro bajaría de los mínimos.
    La más oscura tiene un brillo de 52, frente al mínimo de 20.
  - En el banco del Cap. 4 ninguna fotografía quedó sin aviso por calidad. Los motivos fueron solo
    `pose_invalida` y sin detección.
  - No hay captura de la app con un mensaje de calidad.
  - **Discrepancia encontrada.** Las capturas `capturas/30` a `33` (Configuración avanzada) dicen
    "Brillo mínimo para reconocer 8 %", "Variación mínima de imagen 15" y "Nitidez mínima de imagen
    50", con la Exigencia en Personalizado. El libro dice "Luz mínima, Contraste mínimo y Nitidez
    mínima" con 20, 15 y 40. Puede que las capturas sean anteriores al cambio de valores del
    2026-11-10. Hay que confirmarlo en la app, porque la regla pide que los nombres coincidan con las
    capturas. Además, "Variación" sugiere que el 15 se compara con la varianza.

- **2026-12-06. #15 cerrado con texto (decisión del autor).** El párrafo del filtro de calidad dice
  que los mínimos se ajustaron probando el aplicativo en el teléfono, que no se midió con un dataset
  cuántos rostros descartan y que su efecto queda por medir con personas, lo que ya recogen los
  trabajos futuros del Cap. 5. No lleva figura. Si el revisor insiste, la opción es un esquema del
  filtro (recorte, tres medidas, mínimos y resultado) sin fotos.

## Fases

1. Inventario (este archivo).
2. Esqueleto del nuevo orden de 3.3.5 para aprobar.
3. Reordenar y reescribir 3.3.5, citando todas las ecuaciones.
4. Ejemplo de pseudocódigo formal (Algoritmo 3.4) para aprobar y luego los cinco.
5. Evidencia gráfica de los filtros de pose y de calidad, sin fotografías nuevas (ver "Evidencia
   gráfica de los filtros").
6. Cap. 4. Reescribir el diseño del banco de prueba, cambiar la figura de tiempos por un histograma
   y poner la tabla de preguntas de la encuesta antes de la figura de resultados.
7. Cap. 5. Remitir cada objetivo específico a su evidencia.
8. Forma (#1, #2, #8, #17) y lectura como evaluador sin contexto.
9. Actualizar las reglas y el historial.

## Comentarios

Estado: [ ] pendiente, [x] atendido.

### Cap. 3, diseño e implementación de módulos

| # | Pág. | Texto marcado | Comentario | Causa | Fase | Estado |
|---|---|---|---|---|---|---|
| 1 | 38 | Room | Ref?? (repite V4 #4) | C2 | 8 | [x] |
| 2 | 41 | (espacio) | Ojo con este espacio en blanco | F | 8 | [x] |
| 3 | 49 | Algoritmo 3.1, Reconocimiento en Visión | Un pseudocódigo tiene variables iniciales, variables de respuesta, ciclos con palabras reservadas, llamados a métodos con nombres relacionados con su función | F | 4 | [x] |
| 4 | 50 | Algoritmo 3.2, Presencia de un rostro | Lo mismo | F | 4 | [x] |
| 5 | 52 | Algoritmo 3.3, Registro de una persona | Lo mismo | F | 4 | [x] |

### Cap. 3, proceso de reconocimiento facial (3.3.5)

| # | Pág. | Texto marcado | Comentario | Causa | Fase | Estado |
|---|---|---|---|---|---|---|
| 6 | 54 | Algoritmo 3.4, Reconocimiento facial de un cuadro | Lo mismo | F | 4 | [x] |
| 7 | 54 | Algoritmo de reconocimiento facial | Debería ser la última sección, 3.3.5.6 | C3 | 3 | [x] |
| 8 | 55 | "menos" | "menos tiempo" | C5 | 8 | [x] |
| 9 | 55 | Modo rápido 90,3 % y 93,1 %, preciso 93,3 % y 95,9 % | De dónde sacó estos datos, no es claro (repite V4 #61) | C3, C4 | 3 | [x] |
| 10 | 55 | "modo preciso (Tabla 3.5)" | No sé si la numeración es correcta | C3 | 3 | [x] |
| 11 | 55 | "Tabla 3.8" | ¿Dónde está? Debería estar cerca de donde se cita | C3 | 3 | [x] |
| 12 | 55 | Filtro de pose, 99,5 % a 97,7 % | ¿Dónde están estos datos? ¿De dónde los saca? | C3, C4 | 3 | [x] |
| 13 | 55 | Filtro de pose | ¿Evidencia gráfica? | C6 | 5 | [x] |
| 14 | 56 | Plantilla de 112 por 112 | ¿Ya está definido en el algoritmo ArcFace? Si es así, dígalo explícitamente y ponga la referencia | C2 | 3 | [x] |
| 15 | 56 | Filtro de calidad | ¿Qué evidencia gráfica hay de esto? | C6 | 5 | [x] Respondido en el texto, sin figura |
| 16 | 57 | "si no, en el procesador … (Tabla 3.5)" | ????? | C3 | 3 | [x] |
| 17 | 57 | "cuadro malo" | "con errores" | C5 | 8 | [x] |
| 18 | 58 | Algoritmo 3.5, Decisión de identidad | Lo mismo | F | 4 | [x] |
| 19 | 58 | Umbral 0,67 y margen 20 %, "elegidos en la prueba de calibración" | ¿De dónde se sacaron estos valores? | C3, C4 | 3 | [x] |
| 20 | 58 | Selección de los modelos | Debería ir antes, como 3.3.5.1 | C3 | 3 | [x] |

### Cap. 4

| # | Pág. | Texto marcado | Comentario | Causa | Fase | Estado |
|---|---|---|---|---|---|---|
| 21 | 83 | "Diez personas de LFW se registraron…" | ¿De esas diez no hay más imágenes relacionadas? No es claro. Sugiere ampliar a 30 | C4 | 6 | [x] |
| 22 | 84 | "100 consultas" | De dónde salen 100 consultas con diez personas, no es claro | C4 | 6 | [x] |
| 23 | 84 | "99 de las 100… 350 desconocidos" | ¿De dónde salen? ¿Cómo se le presentan al aplicativo? La descripción del experimento no es clara | C4 | 6 | [x] |
| 24 | 85 | "el 1 % con que se… 350 desconocidos" | Resaltado sin comentario, mismo tema que #23 | C4 | 6 | [x] |
| 25 | 87 | Figura, tiempo hasta el aviso de cada fotografía | Cambiar a un gráfico de dispersión o un histograma | F | 6 | [x] |
| 26 | 88 | Encuesta | ¿Dónde están las preguntas? Incluya una tabla con ellas | C6 | 6 | [x] |
| 27 | 90 | Tabla 4.10, preguntas de la encuesta | Mostrarla antes de la figura anterior | C3 | 6 | [x] |

### Cap. 5

| # | Pág. | Texto marcado | Comentario | Causa | Fase | Estado |
|---|---|---|---|---|---|---|
| 28 | 93 (libro 83) | Conclusiones | No se ven evidencias de los objetivos específicos 1 y 2, se intuye el 3. Hay que remitir de forma explícita a la evidencia de cumplimiento de todos los objetivos específicos | C6 | 7 | [x] |

## Retrospectiva

1. **Atendido no es lo mismo que resuelto.** Tres temas de la V4 volvieron. Antes de cerrar un
   comentario hay que leer el párrafo como alguien que no conoce el proyecto.
2. **Una decisión de estructura generó la mayoría de las preguntas de origen de cifras.** Al poner
   el algoritmo antes de las pruebas, el texto usó resultados que todavía no se habían presentado.
3. **La preferencia del autor contra el revisor.** El 2026-12-01 los algoritmos se simplificaron
   en la dirección contraria a lo que pidió el revisor. Si una preferencia choca con una corrección
   explícita, gana la corrección o se le consulta al revisor.
4. **El revisor lee como jurado.** Busca evidencia (figuras de los filtros, tabla de preguntas,
   remisión de cada objetivo a su evidencia), no afirmaciones.
5. **Remitir lejos cuesta.** Un dato de una línea se dice donde se usa, en vez de remitir a una
   tabla de otra sección.

### Revisión posterior (2026-12-06)
- Ecuaciones distancia, similitud y fusión cerraban en coma seguida de mayúscula. Ahora cierran en punto.
- Cap. 3: "porque ningún registrado" pasó a "y ningún registrado" (no era causa).
- Cap. 4: "con un margen corto" pasó a "con poca holgura" (chocaba con el margen del 20 %).
- recall con su forma en español "(exhaustividad)" en Cap. 3. En el Cap. 2 el autor prefirió dejarlo como estaba.
- Cap. 2 sin cambios. El autor restauró "las dos tareas que importan en este trabajo".
- Algoritmo de reconocimiento: los cuadros seguidos son la entrada $c$ (depende de Exigencia, tres en Normal), no un 3 fijo.
- Títulos de capítulo sin cambio. El del Cap. 3 lo fijó el revisor.
- Referencias: `tab:ficha-*` no estaban rotas (la etiqueta la crea el entorno fichaprueba). `fig:burndown` sí. Se devolvió `taiga-burndown.png` de respaldos/figuras_sin_uso a figuras/ y se insertó en el anexo de Taiga. Compila sin referencias indefinidas con los anexos activados.
