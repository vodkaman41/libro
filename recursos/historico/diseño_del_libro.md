---
title: Diseño del Libro
subtítulo: Bitácora de decisiones estructurales y de contenido, capítulo por capítulo
---

# Diseño del Libro

## Cómo usar este documento

Esto no es un borrador de prosa ni una segunda tabla de contenido — es la **bitácora de decisiones**
que se van tomando al planear cada capítulo antes de escribirlo: qué entra, qué no entra, qué se
fusiona con qué, y por qué. `Tabla de contenido.md` dice *qué secciones existen*; este documento
dice *por qué quedaron así* y qué falta resolver antes de poder escribirlas con criterio.

Se actualiza a medida que se van planeando los capítulos siguientes — hoy solo el Capítulo 1 está
decidido a fondo. Para los capítulos 2-4 se listan los pendientes ya detectados en
`alineacion_libro_vs_codigo.md` y `alineacion_libro_vs_laboratorio.md` (no se duplica el detalle
completo aquí, solo el resumen de la decisión pendiente — el detalle vive en esos archivos).

Convención: ✅ decidido · 🟡 pendiente de decidir · 📌 pendiente de ejecutar (no es una decisión de
redacción, es una tarea previa: correr un test, buscar una fuente, recuperar un archivo).

---

## Capítulo 1 — Motivación, planteamiento, justificación, objetivos y solución propuesta

### Estructura decidida ✅

```
CAPÍTULO 1
INTRODUCCIÓN               (2026-09-09: se revierte a "Capítulo N" + título en líneas separadas,
                             a diferencia de la decisión anterior "sin la palabra Capítulo")
   [texto de motivación, sin encabezado propio]
1.1. Planteamiento del problema
1.2. Justificación
1.3. Objetivos
     a. Objetivo general
     b. Objetivos específicos
1.4. Solución propuesta
```

Cambio respecto a la propuesta original: se agregó **Justificación** como sección propia (antes no
tenía lugar en la tabla). Motivo: el propio corpus de 9 libros de grado analizado en el Manual de
Estilo (Anexo A.1) muestra que darle sección propia es una opción tan válida como diluirla — el
error real es no decidirlo a propósito. Aquí se decide: sección propia, porque el anteproyecto ya
tiene el contenido de la Justificación bien armado en tres ángulos (social, tecnológico/académico,
económico) y fusionarlo arriesgaba a que se perdiera esa claridad.

**Actualización 2026-09-07 — se quita "1.1. Motivación" como sección propia.** El contenido de
motivación (gancho verificable, ejemplos aterrizados, ubicación institucional) se mantiene íntegro,
pero pasa a ser prosa directa bajo el título del capítulo, sin encabezado numerado — igual que hace
`Documento_Corregido_Tesis_JPO` (la tesis de mapeo 3D del corpus), que tampoco separa la motivación
del resto de la introducción. A diferencia de JPO, **Justificación se conserva como sección propia**
(esa parte de la decisión original no cambió). Efecto en la numeración: Planteamiento del problema
pasa de 1.2 a 1.1, Justificación de 1.3 a 1.2, Objetivos de 1.4 a 1.3, Solución propuesta de 1.5 a
1.4. `Tabla de contenido.md` ya se actualizó con esta numeración.

### Decisiones de contenido

- ✅ **No es copia del anteproyecto.** Se reutiliza el fondo ya aprobado (pregunta de ingeniería,
  objetivos, argumentos de la justificación), pero con tres actualizaciones obligatorias antes de
  poder darlo por escrito:
  1. **Solución propuesta debe reflejar el alcance real construido**, no solo el prometido en el
     anteproyecto — `alineacion_libro_vs_codigo.md` (§1, §2) documenta que lo construido es más
     amplio: presencia sostenida en el tiempo (`PresenciaManager`), varias personas reconocidas
     simultáneamente, degradación con gracia cuando falla un componente. Se presenta como
     **refinamiento de alcance, no como desviación**.
     - **Actualización 2026-09-07:** de los tres, la degradación con gracia se sacó de la prosa
       del Capítulo 1 (quedaba forzada junto a la parte de presencia/varias personas). Se deja
       para el Capítulo 3 (Implementación), donde de todos modos necesita más detalle técnico del
       que cabe en una frase de Solución propuesta.
  2. **No nombrar el extractor final (MobileFaceNet) en el Capítulo 1.** El laboratorio de
     selección (`alineacion_libro_vs_laboratorio.md`) tuvo 7 corridas contradictorias sin
     reconciliar sobre cuál extractor ganó. Hasta que esa reconciliación se resuelva (ver
     Capítulo 2 más abajo), la Solución propuesta se mantiene en términos generales ("modelo
     ligero de aprendizaje profundo ejecutado localmente").
  3. **No prometer retroalimentación háptica.** El permiso `VIBRATE` está declarado en el
     manifest pero muerto en el código (`alineacion_libro_vs_codigo.md` §2) — si la Solución
     propuesta menciona accesibilidad multicanal, no puede incluir vibración como canal real
     salvo que se implemente antes de cerrar el libro.
- 🟡 **Justificación: agregar un cuarto ángulo, privacidad y gobernanza de datos biométricos.**
  El sistema captura y almacena embeddings biométricos de terceros (personas registradas por el
  usuario ciego) sin mecanismo de consentimiento de esa persona. En Colombia el dato biométrico es
  "dato sensible" bajo la Ley 1581 de 2012. Se decide **no crear una subsección nueva** — va como
  párrafo dentro de 1.2 (Justificación), y además refuerza (no compite con) el argumento
  tecnológico ya existente:
  el procesamiento 100% local no es solo eficiencia, es también la respuesta de diseño al problema
  de privacidad (ningún rostro capturado sale del dispositivo).
  - 📌 Pendiente: redactar el consentimiento informado para las pruebas con usuarios del
    Capítulo 4 (población con discapacidad visual) y ubicarlo en **Anexos** — ya existe esa
    sección en la tabla de contenido.
- ✅ **Aterrizar los ejemplos con su limitación específica — resuelto con una tabla, no en prosa.**
  Motivación solo nombra Seeing AI, Be My Eyes y Lazarillo, con cita, sin detallar su limitación.
  El aterrizaje completo (Seeing AI, Be My Eyes, OrCam MyEye, Lazarillo, cada uno con su limitación
  frente a este trabajo) vive en la Tabla 1.1 de Planteamiento del problema. Motivo del cambio:
  tenerlo en prosa en Motivación Y en la tabla duplicaba el mismo argumento con el mismo peso
  retórico — antipatrón que el propio Manual de Estilo señala. La tabla, además, es exactamente el
  patrón que el Manual llama "el más transferible del corpus" (tabla comparativa → párrafo que
  interpreta).
- 🟡 **Ubicación institucional/línea de investigación explícita en el cuerpo del texto.** Hoy
  "GUIA", "PSI" y "Percepción artificial, visión por computador" solo aparecen en la portada y la
  Ficha Resumen del anteproyecto, nunca en el cuerpo de Motivación/Justificación. Decidir en cuál
  de las dos secciones entra esa frase.
- 🟡 **No repetir la cifra del DANE (1.9 millones) con el mismo peso retórico** en Motivación y en
  Planteamiento — el anteproyecto ya lo hace así (pág. 1 y pág. 6 casi textual). Decidir en qué
  sección "vive" la cifra y en la otra retomarla por referencia ("esta misma cifra...").
  - 📌 Pendiente: la fuente citada [2] es una nota de prensa de MinTIC (CiberPaz), no un informe
    estadístico del DANE. Buscar la fuente primaria del DANE y, si existe, un dato más local
    (Valle del Cauca/Cali) para un anclaje más verificable y específico.
- ✅ **Voz impersonal ("se") sostenida** — ya es la que usa el anteproyecto, se mantiene sin
  discusión adicional; auditar al final buscando fugas a primera persona (más probable en
  Motivación, según el Manual de Estilo).
- ✅ **Cierre de 1.4 con mapa del documento.** El último párrafo de Solución propuesta debe
  anunciar, capítulo por capítulo, qué resuelve cada uno — no se crea una subsección aparte
  ("Estructura del documento"), se resuelve como párrafo final de 1.4.
- ✅ **Apertura del capítulo con hoja de ruta corta.** Principio transversal del Manual de Estilo
  (§1): el capítulo abre con una frase breve que anuncia sus propias secciones internas
  (Planteamiento → Justificación → Objetivos → Solución propuesta), antes del primer párrafo de
  contenido. Distinto del mapa del documento completo (que sigue yendo al final de 1.4, no aquí).
- ✅ **No profundizar en literatura social/asistentes existentes dentro del Capítulo 1.** Su
  trabajo narrativo es enganchar y plantear el problema, no ser revisión de literatura — eso ya
  tiene casa en el Capítulo 2 (Antecedentes). Si se quiere más contexto social o un panorama más
  amplio de asistentes, va como párrafo introductorio de 2.2, no aquí.

---

## Capítulo 2 — Marco teórico y antecedentes

### Insumo ya existente: `recursos/borrador_antecedentes.pdf`

Documento redactado al inicio del proyecto, antes de que existiera este proceso de planeación
(`investigacion_pendiente_capitulo_2.md` y `hallazgos_investigacion_capitulo_2.md` son
posteriores). No es prosa descartable, es un borrador ya bastante maduro de **2.2 Antecedentes**
que hay que reconciliar con lo que se investigó después, no reescribir desde cero.

**Qué contiene:**
- Un párrafo introductorio que ya anuncia el criterio de la revisión (aporte a la interacción
  social autónoma) y qué compara la Tabla 1.1 (hardware, procesamiento, tamaño del modelo,
  latencia, precisión, dependencia de internet, retroalimentación de audio, registro de nuevas
  identidades, enfoque, tipo de aplicación).
- Una tabla comparativa de 14 referencias `[1]`-`[14]`, con 10 columnas.
- Prosa que sigue exactamente el patrón que `investigacion_pendiente_capitulo_2.md` (§0, §1.a)
  pedía auditar: cada antecedente cierra con una frase evaluativa que lo conecta con la limitación
  que este proyecto resuelve (p. ej. Karshiev et al. dependen de la nube, Ngo/Le/Lin no tienen
  lógica de conjunto abierto). **Esto ya resuelve, en la práctica, el pendiente ⚠️ marcado en esa
  sección** — no hace falta auditar de nuevo el patrón narrativo, ya está aplicado.
- Una subsección **"1.1. Análisis"** (sin numeración de libro todavía) que sintetiza los 14
  trabajos en conjunto: evolución algorítmica (LBPH → CNN), exigencia de baja latencia, tendencia a
  modelos ligeros (<6M parámetros) y TFLite, la brecha de 15 puntos entre modelos ligeros (99,39-
  99,8 % LFW) y aplicaciones asistenciales (85-95,64 %), y las tres carencias funcionales que
  ningún trabajo resuelve a la vez (conjunto abierto, rigidez del banco de datos, portabilidad).
  Cierra con la frase de síntesis que define el hueco que KnowFace llena.
- El arranque de una subsección **"1.2. Requerimientos funcionales"**, con una sola frase
  ("cada requerimiento responde a características, carencias y mejoras detectadas en los
  antecedentes... se organizan en seis grupos funcionales"), sin desarrollar todavía.
- Lista de referencias completa (págs. 8-9 del PDF) con datos suficientes para dar de alta cada
  cita en `referencias.bib`.

**Cómo se relaciona con lo ya decidido y con lo investigado después:**

- ✅ **Cubre casi por completo "2.2.a Antecedentes (bloque único)"** de la tabla de contenido ya
  reescrita más abajo. El trabajo pendiente ya no es investigar ni redactar de cero, es adaptar
  numeración (pasa de "1."/"1.1" a "2.2"/lo que corresponda) y revisar contra el resto de este
  documento.
- 📌 **Bibliografía pendiente:** `[1]` (Sarwar et al.) ya existe en `referencias.bib` como
  `sarwar2021developing`, marcado ahí mismo como reservado para el Capítulo 2. Faltan de alta
  `[2]`-`[14]` (Aza et al., Ngo/Le/Lin, Karshiev et al., Kumar et al., Bharathi et al., Selvarathi
  et al., Uppin y Gorge, Chen et al. MobileFaceNets, Boutros et al. MixFaceNets, Hassanpour y
  Kowsari, Zhang et al. MSKFaceNet, Setyawan et al. FaceLiVT, Ma et al. LightFaceNet) — los datos
  completos (DOI, venue, año) ya están en la lista de referencias del propio PDF, no hace falta
  buscarlos de nuevo.
- 🟡 **El borrador no incorpora los hallazgos posteriores más recientes** de
  `hallazgos_investigacion_capitulo_2.md` §8: Mekonnen et al. 2025 (el antecedente nuevo más fuerte,
  100 % offline pero conjunto cerrado), FeatherFace, SwiftFaceFormer, y Envision AI como aplicación
  comercial comparable. Decidir si se agregan como filas 15+ de la Tabla 1.1 (probablemente sí, en
  especial Mekonnen 2025 y Envision AI, por ser los más directamente comparables) o si el borrador
  se deja como "estado al momento de escribirlo" y esos se citan aparte en el propio Análisis.
- 🟡 **"1.2. Requerimientos funcionales" no tiene lugar en la tabla de contenido actual de
  Capítulo 2** (que hoy llega hasta 2.3.j y cierra en Observaciones finales — ver más abajo). Es
  contenido nuevo, no contemplado al reescribir la tabla de contenido. Pendiente decidir dónde vive
  esa sección antes de desarrollarla: ¿subsección propia al cierre de 2.2 (justo antes de Marco
  teórico, como puente hacia las decisiones de diseño)? ¿se funde con los Objetivos específicos del
  Capítulo 1, ya que ahí se menciona "definir los requerimientos funcionales... a partir de la
  síntesis de referencias bibliográficas"? Esta segunda opción tiene precedente directo, el
  Objetivo específico 1 del Capítulo 1 ya promete exactamente este contenido.
- 📌 **Revisar la tabla contra la regla de puntuación del libro** ([[feedback-puntuacion-tesis]])
  antes de trasladarla al `.tex` — una lectura rápida no encontró dos puntos, punto y coma ni
  guiones largos dentro de la prosa de los antecedentes ni del Análisis, pero falta la revisión
  formal fila por fila que sí se le hizo al Capítulo 1.
- 📌 **La tabla tiene 10 columnas y 14 filas** (más las que se agreguen de §8 de hallazgos) — antes
  de trasladarla, decidir su formato tipográfico en LaTeX (`sidewaystable`/apaisada, tamaño de
  fuente reducido, o partirla en dos tablas temáticas) para que quepa en una página del libro sin
  perder legibilidad. Es una decisión de diseño de documento, no de contenido.

### Estructura actual (sin cambios por ahora)

```
2.1. Introducción
2.2. Antecedentes
2.3. Marco teórico (a-h)
2.4. Observaciones finales
```

### Estudio comparado: cómo resuelven este capítulo las 9 tesis del corpus

Se revisaron las 9 tesis en `inspiracion-markdown/` (no solo las 4 dirigidas por Bladimir Bacca).
Cinco de las nueve comparten director con este trabajo: exoesqueleto (Rojas, maestría), LU-SEG
(Chávez), mapas 3D (Orozco/JPO), laboratorio remoto EV3 (Mercado/Christian) y clasificación de
vehículos terrestres (Gómez/Hernández, 2013, la más antigua del grupo). Las otras cuatro
(laboratorio SISO de Wilson, baches, cáncer de mama, zonas construidas) tienen otros directores y
sirven de contraste.

| Tesis | Título del capítulo | Antecedentes separado | Split nacional/internacional | Cómo se organiza el Marco Teórico | Observaciones finales |
|---|---|---|---|---|---|
| Exoesqueleto (Rojas, maestría, Bacca) | "Marco de Referencia" | "Estado del Arte": comparación de 4 sistemas competidores + análisis comparativo, no papers académicos | No aplica (compara productos, no literatura) | Por temas de plataforma (fisiología, HL7, arquitecturas SW, Java, PostgreSQL, TCP/IP, LabVIEW, NetBeans, **SCRUM**, visualización) | Sí |
| LU-SEG (Chávez, Bacca) | "Antecedentes y Marco Teórico" | Sí, con Datasets como subsección propia (2.2.3, no en Marco Teórico) | Sí | Por temas técnicos (ROS, robot, **SCRUM**, segmentación) cerrando con "2.3.5 Descripción de los modelos elegidos" (comparación YOLOv11/Mask R-CNN/ESANet/MobileNetV3) | Sí (2.3.6) |
| Mapas 3D (Orozco/JPO, Bacca) | "Marco Teórico y Antecedentes" | Sí | Sí | Secuencia literal del pipeline (escaneo → registro → PFH → FPFH → SAC-IA → ICP → MLS → segmentación → ROS → PCL → RUP) | Sí (2.3.12) |
| Lab. remoto EV3 (Mercado/Christian, Bacca) | "Antecedentes y Marco Teórico" | Sí (habla de "antecedentes locales") | Sí | Por temas (Lego Mindstorm, ROS, educación remota, laboratorio remoto, **SCRUM**, Docker) | Sí (2.4) |
| Vehículos terrestres (Gómez/Hernández, Bacca, 2013) | "Marco teórico" | "Estado del arte y antecedentes" unido, sin split | No | Por sub-áreas técnicas (visión, velocidad, rango, patrones) | No, cierra con "Sensores y dispositivos" / "Librerías y software" |
| Lab. SISO (Wilson, dir. Franco/Delgado) | "Marco conceptual" | Sí, breve, sin split | No | Por temas (arquitectura lab. remotos, montajes, metodología SW: tradicionales/**ágiles**) | No |
| Baches (Caicedo, dir. Hernández) | "Marco Teórico" (plano, sin numeral de capítulo) | No existe como sección propia | No | Progresión conceptual→referencial→teórico (RNA, CNN, ResNet-50, U-Net...) | No — Metodología es capítulo aparte, no vive dentro de Marco Teórico |
| Cáncer de mama (Tacán, dir. Loaiza/Nope) | "Antecedentes y Marco Teórico" (título idéntico al de KnowFace) | Sí, llamada "Revisión Bibliográfica", cierra con su propia subsección "2.1.3 Discusión" antes de pasar a Marco Teórico | Sí | Por subtemas aterrizados (cáncer de mama, imágenes histopatológicas, espacios de color, histograma, filtros, morfología) | Implícita en la Discusión de 2.1, no hay una segunda al final del capítulo |
| Zonas construidas (Valencia/Valles, dir. Hernández) | "Marco Teórico" (plano, mismo patrón que Baches, mismo director) | No existe como sección propia | No | conceptual→referencial→teórico + "Herramientas y Materiales" aparte | No |

**Lectura de conjunto:** el título "Antecedentes y Marco Teórico" (o su inversa) y el split
nacional/internacional aparecen exactamente en los cuatro documentos que hacen revisión de
*literatura académica* (Chávez, JPO, Christian, Cáncer de mama) — nunca en los que comparan
*productos o sistemas competidores* (Exoesqueleto) ni en los que usan la progresión
conceptual/referencial/teórico sin Antecedentes propio (Wilson, Baches, Zonas construidas). KnowFace
cae claramente en el primer grupo: es revisión de literatura de reconocimiento facial, no
comparación de productos. Eso hace del split nacional/internacional una convención fuerte y
pertinente para este trabajo, no solo "una opción entre varias" — ya se refleja como pendiente más
abajo. La metodología ágil (SCRUM o similar) aparece siempre *dentro* de Marco Teórico como un tema
más, nunca como capítulo propio, en los cuatro documentos que sí la usan (Exoesqueleto, Chávez,
Christian, Wilson) — esto confirma con más fuerza la ubicación ya elegida para 2.3.g.

### Revisión punto a punto de la tabla de contenido actual de KnowFace (con decisiones ya tomadas)

- ✅ **Título "Antecedentes y Marco Teórico".** Coincide exactamente con Chávez, Christian y Cáncer
  de mama (JPO lo invierte, mismo contenido). Es el título dominante del grupo de tesis que hacen
  revisión de literatura, que es el caso de KnowFace. Se mantiene.
- ✅ **2.1 Introducción como subsección propia.** Presente en Chávez, JPO, Christian, Vehículos
  terrestres. Se mantiene.
- ✅ **Decidido: 2.2 Antecedentes se queda como bloque único, sin split nacional/internacional.**
  El corpus apuntaba hacia el split (lo hacen las 4 tesis de revisión de literatura), pero el
  usuario decidió no adoptarlo — la literatura de reconocimiento facial relevante para KnowFace no
  se divide naturalmente en nacional/internacional. Cierra el pendiente anterior.
- ✅ **Decidido: Datasets se traslada de Marco Teórico a Antecedentes**, siguiendo el precedente de
  Chávez (2.2.3 Datasets vive en Antecedentes, no en Marco Teórico). Las métricas de evaluación se
  quedan en Marco Teórico como herramienta conceptual. El ítem "b. Métricas y datasets" del plan
  original se separa en dos: "Datasets" (Antecedentes) y "Métricas de evaluación" (Marco Teórico).
- ✅ **Decidido: nuevo tema de gobernanza, ética y diversidad de los datos, repartido en dos
  lugares** (no hay precedente en ninguna de las 9 tesis, es un aporte propio de KnowFace):
  - En **Antecedentes**, junto a Datasets: sesgo y diversidad cultural/demográfica de los datasets
    académicos de reconocimiento facial (LFW, CFP-FP, WIDER FACE), ya documentado en la literatura
    del área — es antecedente, no invención propia.
  - En **Marco Teórico**, como tema propio: gobernanza y consentimiento sobre los datos biométricos
    que la propia app recolecta (rostros registrados por el usuario ciego), conectando directo con
    el ángulo de privacidad ya escrito en la Justificación del Capítulo 1 (Ley 1581 de 2012, dato
    biométrico como dato sensible — ver [[proyecto-knowface-tesis]]). Esta conexión entre capítulos
    hay que dejarla explícita en la prosa cuando se escriba (frase-puente hacia atrás, no solo hacia
    adelante).
- ✅ **Decidido: reordenar los subtemas de Marco Teórico según la secuencia real del pipeline**,
  siguiendo el precedente de JPO (que ordena su Marco Teórico en la secuencia literal de su
  pipeline de diseño: escaneo → registro → descriptores →...). Orden nuevo de los temas técnicos
  centrales: detección facial → alineación y preprocesamiento → extracción de embeddings →
  reconocimiento e identificación en conjunto abierto → métricas de evaluación. Los temas de
  soporte (gobernanza de datos, audio/accesibilidad, SCRUM, Android) y el cierre de "Selección del
  extractor" van después, ver la tabla de contenido reescrita más abajo.
- ✅ **Selección del extractor.** Chávez resuelve el mismo problema con una subsección de cierre
  dentro de Marco Teórico, "2.3.5 Descripción de los modelos elegidos" (comparación YOLOv11 / Mask
  R-CNN / ESANet / MobileNetV3), justo antes de Observaciones finales. Se adopta ese mismo lugar
  para KnowFace: última subsección de 2.3, comparando MobileFaceNet vs. EdgeFace-XS con las
  métricas ya definidas antes en el capítulo.
- 🟡 **"Retroalimentación de audio y accesibilidad" no tiene precedente en ninguna de las 9 tesis**
  (es el tema más propio de KnowFace). Sin precedente que lo restrinja, pero el Manual de Estilo
  exige que todo tema de Marco Teórico "aterrice" explícitamente en una decisión de diseño —
  vigilar que esta subsección no quede como revisión genérica de accesibilidad sin conectar con el
  pipeline propio. Sigue abierto solo en el sentido de redacción, no de ubicación.
- ✅ **"Desarrollo en Android"** tiene precedente indirecto fuerte: Exoesqueleto dedica
  subsecciones propias a su plataforma de desarrollo (Java SE, PostgreSQL, TCP/IP, NetBeans IDE) y
  Baches/Zonas construidas tienen una sección de "Herramientas y Materiales". Se mantiene.
- ✅ **"Metodología SCRUM"** dentro de Marco Teórico, no como capítulo propio. Coincide con los
  cuatro documentos del corpus que usan metodología ágil (Exoesqueleto, Chávez, Christian, Wilson).
  Se mantiene la ubicación; el pendiente real es de contenido, no de estructura (ver más abajo).
- ✅ **2.4 Observaciones finales al cierre del capítulo.** Presente en Chávez, JPO, Christian,
  Exoesqueleto (los 4 con Antecedentes separado y dirigidos por Bacca, salvo Vehículos terrestres
  que es de 2013 y no la tiene). Se mantiene.

### Tabla de contenido reescrita del Capítulo 2 (reemplaza a la de la sección "Estructura actual")

```
2.1. Introducción
2.2. Antecedentes
     a. Antecedentes (bloque único)
     b. Datasets (incluye sesgo/diversidad cultural de los datasets académicos)
2.3. Marco teórico
     a. Métodos de detección facial
     b. Alineación facial y preprocesamiento
     c. Métodos de extracción de embeddings
     d. Reconocimiento facial e identificación en conjunto abierto
     e. Métricas de evaluación
     f. Gobernanza, ética y consentimiento de datos biométricos
     g. Retroalimentación de audio y accesibilidad
     h. Metodología SCRUM
     i. Desarrollo en Android
     j. Selección del extractor
2.4. Observaciones finales
```

📌 Pendiente de ejecución: actualizar `Tabla de contenido.md` con esta misma estructura una vez
confirmada (ya se hizo — ver ese archivo).

### Impacto cruzado de `alineacion_libro_vs_codigo.md` y `alineacion_libro_vs_laboratorio.md`

Ambos documentos se pidieron como contexto para alinear el libro con el código y el laboratorio de
selección de extractor. Con la reestructuración de hoy, su lettering interno (organizado con las
letras viejas a-h) quedó desactualizado — el contenido sigue siendo válido, solo hay que remapearlo:

| Letra vieja (documentos de alineación) | Tema | Letra nueva (Tabla de contenido) |
|---|---|---|
| a | Reconocimiento e identificación | 2.3.d |
| b | Métricas y datasets | se separa: Datasets → 2.2.b · Métricas → 2.3.e |
| c | Extracción de embeddings | 2.3.c (coincide) |
| d | Detección facial | 2.3.a |
| e | Alineación | 2.3.b |
| f | Audio/accesibilidad | 2.3.g |
| g | SCRUM | 2.3.h |
| h | Android | 2.3.i |

Dos hallazgos que solo aparecen al leer ambos documentos juntos (ninguno los señala por separado):

- ✅ **Desempate real para "j. Selección del extractor".** `alineacion_libro_vs_codigo.md` (§2-bis.c)
  confirma que la app ya construida usa **MobileFaceNet vía TFLite** (512-D, sin rastro de
  EdgeFace-XS ni GhostFaceNet en el código). El laboratorio (`alineacion_libro_vs_laboratorio.md`)
  nunca reconcilió sus 7 corridas contradictorias por sí solo — pero lo que terminó integrado en
  producción sí es una decisión final y verificable. El libro puede narrar la evolución
  metodológica con honestidad (tal como pide el §18 de ese documento) y cerrar 2.3.j con el hecho
  de ingeniería real como criterio de cierre, en vez de con "la corrida más reciente" o "la más
  rigurosa" de las nueve.
- 🟡 **Discrepancia sin resolver: detector de laboratorio vs. detector en producción.** El
  laboratorio comparó SCRFD vs. BlazeFace vs. Haar Cascade y concluyó que SCRFD alimentó todas las
  iteraciones de extracción (§5 de ese documento). La app ya construida usa **ML Kit
  `FaceDetector`** (§2-bis.d de `alineacion_libro_vs_codigo.md`), que no es ninguno de los tres
  candidatos evaluados en el laboratorio. Si 2.3.a narra la comparación SCRFD/BlazeFace/Haar como
  si justificara directamente al detector de la app, el lector notará la incoherencia. Falta una
  frase explícita reconciliando por qué ML Kit se usa en producción y no el ganador del
  laboratorio (¿integración más simple con el resto del stack de Google/CameraX? ¿decisión anterior
  al propio laboratorio de selección?) — decidir esa explicación antes de escribir 2.3.a.
- 🟡 **"f. Gobernanza, ética y consentimiento de datos biométricos" no tiene contraparte en código
  ni en laboratorio.** Ni la app ni el laboratorio implementan o discuten consentimiento o
  gobernanza de los datos biométricos — es material que hay que traer de literatura externa, no de
  autocitas del propio proyecto. Vale la pena decirlo así explícitamente en la subsección en vez de
  forzar una cita interna que no existe.
- 📌 Al escribir 2.3.c (extracción de embeddings), aclarar la mención de NNAPI del anteproyecto
  (cita [28]) — el código no usa NNAPI, solo intenta GPU delegate con fallback a CPU
  (`alineacion_libro_vs_codigo.md` §2-bis.c). O se implementa de verdad, o se corrige la afirmación
  del marco teórico para no prometer algo que el código no hace.

### Pendientes detectados (detalle completo en `alineacion_libro_vs_laboratorio.md`)

- 🟡 **Reconciliar las 7 corridas experimentales contradictorias** sobre qué extractor ganó
  (MobileFaceNet vs. EdgeFace-XS) antes de escribir 2.3.c y 2.4 — es el bloqueante más grande de
  todo el libro en este momento (ver §2, §4, §13 de ese documento).
- 🟡 Decidir cómo se explica que `informe_avance/` (ya entregado a los directores) quedó congelado
  antes de las correcciones metodológicas posteriores (§8).
- 📌 Recuperar o regenerar las cifras finales de P3b si se usa `evaluacion/` como rama canónica
  (§9) — hoy solo hay gráficas, no datos citables.
- 📌 Agregar a la bibliografía las referencias que faltan: EdgeFace, GhostFaceNets, ArcFace,
  SCRFD, BlazeFace, y los papers originales de LFW/CFP-FP/WIDER FACE (§14-§15).
- 🟡 Explicar en Discusión (Cap. 4, pero se prepara la cifra aquí) por qué las cifras propias en
  LFW (~95.2-95.3%) son más bajas que las citadas en la propia Tabla 3.1 de antecedentes del
  anteproyecto (~99.3-99.7%) (§7).
- 🟡 **Metodología SCRUM (2.3.g):** no hay artefactos Scrum reales en el repositorio de la app.
  Decidir si se reconstruye retroactivamente un backlog desde los commits o se reconoce
  explícitamente que el proceso fue más informal que un Scrum canónico (`alineacion_libro_vs_codigo.md` §2-bis-g).

---

## Capítulo 3 — Diseño e implementación

### Estructura actual (sin cambios por ahora)

```
3.1. Introducción
3.2. Diseño del aplicativo
3.3. Implementación del aplicativo
3.4. Conclusiones
```

### Pendientes detectados (detalle completo en `alineacion_libro_vs_codigo.md` §3)

- ✅ Material crudo ya existe y es abundante: diagrama conceptual, 4 tablas Room con decisión de
  diseño explícita, pipeline de 11 etapas con clase por etapa, tabla de parámetros ajustables.
- 🟡 Decidir si el trabajo sin commitear (margen anti-ambigüedad, fusión de embeddings en
  reconocimiento, presets rediseñados) se integra tal cual o se ajusta antes de describirlo como
  "estado final" (§6).
- 🟡 **Módulo de retroalimentación auditiva (3.3):** el README committeado describe un sistema que
  ya no existe (`FeedbackManager`, `ArbitroAudio`, `VibradorAlerta`, etc.). Decidir qué commit es
  "el definitivo" para describir en el libro, y contar la simplificación como decisión de
  ingeniería con trade-off reconocido (no ocultarla) — es material de honestidad técnica de alto
  valor narrativo (§3.3).
- 📌 Buscar los archivos `ingenieria/02-diseño.md`, `ingenieria/02-diseño-fase-b.md`,
  `ingenieria/03-plan.md` referenciados en comentarios de código pero nunca commiteados (§5) —
  contienen justificación técnica que hoy solo sobrevive fragmentada en comentarios.
- 📌 Reescribir el README (borrado en el working tree) antes de que se pierda más contexto (§6).

---

## Capítulo 4 — Pruebas

### Estructura actual (sin cambios por ahora)

```
4.1. Introducción
4.2. Pruebas de integración
4.3. Pruebas cuantitativas
4.4. Pruebas con usuarios
4.5. Conclusiones
```

### Pendientes detectados (detalle completo en `alineacion_libro_vs_codigo.md` §4)

- 📌 **Bloqueante:** ejecutar `PrecisionTest.testDistribucionDistancias()` con el dataset LFW en
  dispositivo real y fijar `UMBRAL_T`/`UMBRAL_IDENTIFICACION` con datos — hoy sigue en placeholder
  (`0.8410f`).
- 📌 Ejecutar `RendimientoTest` en hardware objetivo real (Helio G85/Snapdragon 680 o el más
  cercano disponible) — hoy los umbrales de latencia son de diseño, no medidos.
- 📌 Planear y ejecutar al menos una ronda de pruebas con usuarios reales con discapacidad
  visual — no hay evidencia de que se haya hecho todavía.
- 🟡 **Depende de Capítulo 1 §1.2 (Justificación):** el consentimiento informado para pruebas con usuarios debe
  quedar listo antes de esta etapa, no redactarse después.
- 🟡 Depende de Capítulo 2: la Discusión de este capítulo necesita que la contradicción de cifras
  LFW propias vs. citadas en antecedentes ya esté explicada, no descubierta aquí por primera vez.

---

## Capítulo 5 — Conclusiones

Sin decisiones tomadas todavía. Cuando se planee: revisar el Manual de Estilo §6 (conclusiones
temáticas, no un parafraseo de cada objetivo; trabajos futuros anclados a limitaciones ya
mencionadas, no genéricos) y usar como insumo directo las "Limitaciones ya identificadas" de
`alineacion_libro_vs_laboratorio.md` §11 (umbral fijo, embeddings sin incertidumbre, robustez a
degradación no caracterizada, costo asimétrico FAR/FRR) — ya están ancladas a hallazgos concretos,
listas para convertirse en trabajos futuros sin reescritura de fondo.

---

## Referencias y Anexos

- 📌 Anexos debe incluir el consentimiento informado de las pruebas con usuarios (ver Cap. 1 §1.2).
- 📌 Bibliografía pendiente de ampliar con las referencias listadas en Capítulo 2 más arriba.
