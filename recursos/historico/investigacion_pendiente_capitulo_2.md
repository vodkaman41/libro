---
title: Investigación pendiente para el Capítulo 2
subtítulo: Preguntas y fuentes por resolver antes de redactar, organizadas por sección de la tabla de contenido — no es un borrador de prosa, es un mapa de lo que falta
---

# Investigación pendiente para el Capítulo 2

## Cómo usar este documento

Esto es un listado de preguntas abiertas y fuentes por conseguir, no un plan de redacción ni un
resumen de lo que ya se sabe. Se construyó comparando tres cosas: lo que pide `Tabla de
contenido.md` (ya reescrita, ver `diseño_del_libro.md`), lo que el anteproyecto ya investigó
(Antecedentes §3, Marco Teórico §6, 32 referencias), y lo que el código/laboratorio ya
implementaron (`alineacion_libro_vs_codigo.md`, `alineacion_libro_vs_laboratorio.md`). Donde algo
ya está resuelto en alguno de esos documentos, no aparece aquí — este archivo es solo el hueco.

Convención: 🟡 pregunta abierta que requiere criterio o lectura, no solo una búsqueda mecánica ·
📌 tarea de verificación puntual (confirmar un dato, un venue, una fecha) · ⚠️ riesgo de que el
libro quede corto en rigor si no se resuelve · ✅ **resuelto** (ver `hallazgos_investigacion_capitulo_2.md`, con la sección correspondiente entre paréntesis).

**Actualización:** la gran mayoría del checklist de la sección 8 ya se investigó y se resolvió —
ver el detalle marcado ✅ en esa sección. Los pendientes reales que quedan abiertos (no
bibliográficos, sino de criterio/decisión, o donde la búsqueda no encontró nada) están señalados
explícitamente ahí mismo.

---

## 0. Preocupación transversal: el anteproyecto es mucho más liviano que lo que un libro exige

El anteproyecto es un documento de ~18 páginas pensado para aprobar una propuesta, no para
sostener el escrutinio de un jurado de grado. Antes de asumir que su Antecedentes/Marco Teórico
ya "cubre" el Capítulo 2, vale la pena mirar con ojo crítico dónde se queda corto:

- ⚠️ **La Tabla 3.1 de antecedentes es más descriptiva que crítica.** Cada fila tiene datos
  (hardware, precisión, latencia), y la prosa que la acompaña narra qué hizo cada autor, pero hay
  que releerla con la pregunta exacta del Manual de Estilo §3 en mente: ¿cada antecedente cierra
  con una frase que señale su limitación conectada con este proyecto ("aunque X, la dependencia de
  Y limita...")? Una relectura rápida sugiere que la mayoría de los párrafos sí tienen un matiz de
  cierre (p. ej. Bharathi et al. "la dependencia de conexión constante limita la autonomía"), pero
  vale la pena auditar los 14 uno por uno antes de asumir que ya cumplen el patrón completo que un
  libro necesita.
- ⚠️ **6.2 "Ecosistema en teléfonos inteligentes" es un solo párrafo con citas genéricas** (AI
  Benchmark [25], páginas de documentación de Android/TFLite/NNAPI/OpenCV). Es razonable para un
  anteproyecto que aún no ha construido nada; para el libro, que ya tiene una app completa con
  decisiones reales de plataforma (minSdk 27 justificado por GPU delegate, filtro de ABI, etc.),
  este tema necesita mucha más profundidad técnica y probablemente deje de ser un solo párrafo.
- ⚠️ **Ninguna cifra empírica propia aparece todavía en el anteproyecto** — todo lo que cita son
  cifras de otros trabajos (Tabla 3.1) o definiciones generales (TAR/FAR). Las cifras propias
  (FAR/FRR/EER/DIR reales sobre LFW/CFP-FP) solo existen en el laboratorio de mayo-junio, dos meses
  después de firmado el anteproyecto — el libro sí puede (y debe) traerlas, cosa que el
  anteproyecto no tenía forma de anticipar.
- 🟡 **¿Los antecedentes de la Tabla 3.1 alcanzan, o hace falta ampliar el campo de búsqueda?**
  Los 14 antecedentes están acotados a "reconocimiento facial + discapacidad visual". Un jurado
  técnico podría preguntar por qué no se compara también contra el estado del arte de
  reconocimiento facial ligero/edge en general (sin el filtro de accesibilidad) — varios de los
  candidatos del laboratorio (EdgeFace-XS, GhostFaceNet) vienen precisamente de esa literatura más
  amplia, no de la tabla de antecedentes actual. Decidir si conviene traer 2-3 antecedentes
  puramente técnicos (no de asistencia visual) para tender ese puente.

---

## 1. Antecedentes (2.2)

### 1.a Antecedentes (bloque único)

- 🟡 Auditar las 14 referencias de la Tabla 3.1 una por una contra el checklist del Manual de
  Estilo §3 (narrativa de tres tiempos: qué hicieron, qué lograron, qué les faltó + cierre
  evaluativo). Ver preocupación transversal arriba.
- 🟡 Decidir si se agregan antecedentes de reconocimiento facial ligero/edge *sin* el filtro de
  discapacidad visual, para tender puente hacia los candidatos del laboratorio (EdgeFace-XS,
  GhostFaceNet) que no tienen ancestro en la Tabla 3.1 actual.
- 📌 Verificar si hay antecedentes 2025-2026 más recientes que los ya citados (la tabla llega hasta
  2025 — confirmar que no se quedó corta con publicaciones de este año).
- 🟡 Ningún antecedente actual usa ML Kit o una API de detección facial de un fabricante de
  sistema operativo (Google/Apple) — investigar si existen apps de asistencia visual publicadas
  que sí lo hagan, como contraste directo con la decisión de producción de KnowFace.

### 1.b Datasets (nuevo, dentro de Antecedentes)

- 📌 Confirmar venue/año exactos antes de citar: LFW (Huang et al. 2007, UMass Amherst TR-07-49),
  CFP-FP (Sengupta et al. 2016, WACV), WIDER FACE (Yang et al. 2016, CVPR) — ya identificados por
  `alineacion_libro_vs_laboratorio.md` §15, pendientes de verificación real.
- 🟡 Sesgo y diversidad demográfica de estos datasets, específicamente LFW (ampliamente
  documentado en la literatura como sesgado hacia rostros de piel clara y figuras públicas
  occidentales). Punto de partida: Buolamwini & Gebru, "Gender Shades" (2018); reportes de efectos
  demográficos de NIST FRVT. Sin esto, "2.2.b Datasets" no tiene con qué sostener el ángulo de
  diversidad cultural que se decidió incluir.
- 🟡 **MS-Celeb-1M / MS1MV2** (dataset de entrenamiento de EdgeFace-XS y GhostFaceNet según el
  laboratorio) fue retirado por Microsoft en 2019 por señalamientos de privacidad/consentimiento
  sobre las personas cuyas fotos contenía, sin que ellas lo supieran. Vale la pena investigar este
  caso a fondo — es un antecedente real y concreto de exactamente el problema de gobernanza de
  datos biométricos que se decidió agregar en 2.3.f, y conecta directamente Antecedentes con Marco
  Teórico sin tener que inventar el argumento en abstracto.
- 🟡 ¿Qué otros datasets de referencia existen (CASIA-WebFace, WebFace600K -usado por
  MobileFaceNet-, VGGFace2) y por qué no se usaron en el laboratorio propio? Aunque no se vayan a
  usar, un párrafo de antecedentes que reconozca su existencia y explique por qué no se eligieron
  fortalece el criterio frente a un jurado.

---

## 2. Marco teórico (2.3)

### a. Métodos de detección facial

- 🟡⚠️ **Qué modelo usa ML Kit Face Detection por dentro.** Google no publica un paper académico
  formal de "ML Kit" — hay que rastrear su documentación técnica/blog (posible pista: ML Kit ha
  migrado su base tecnológica hacia MediaPipe en los últimos años, verificar si el detector facial
  específico ya corre sobre esa base o sigue siendo el modelo original de ML Kit). Sin esto, 2.3.a
  no puede describir con propiedad el detector que realmente corre en producción.
- 🟡 Por qué se usa ML Kit en producción y no SCRFD (el que "ganó" en el laboratorio) — reconciliar
  con una explicación explícita (¿decisión anterior al laboratorio? ¿integración más simple con
  CameraX? ¿el laboratorio se hizo sabiendo que no se portaría SCRFD a la app final?).
- 📌 Confirmar venue/año de SCRFD (Guo et al.) y BlazeFace (Bazarevsky et al.) — ya identificados,
  pendientes de verificación.

### b. Alineación facial y preprocesamiento

- 🟡 Origen de la plantilla estándar de 5 puntos usada por ArcFace/InsightFace — rastrear si viene
  del propio paper de ArcFace o es una convención del repositorio de InsightFace sin paper propio.
- 🟡 Referencia formal para la transformación de similitud como método de alineación (candidato:
  Umeyama 1991, "Least-squares estimation of transformation parameters between two point
  patterns") frente a alternativas (afín completa, homografía, TPS) — hoy no hay ninguna cita que
  respalde por qué similitud y no otra transformación.

### c. Métodos de extracción de embeddings

- Ver sección dedicada 3 (origen y linaje de los modelos) más abajo — es donde vive la
  investigación de fondo de este ítem.
- 🟡 ¿Qué extractores ligeros recientes (2025-2026) no fueron considerados ni en el anteproyecto ni
  en el laboratorio, y que un jurado podría preguntar por qué no se probaron? Vale una búsqueda de
  survey reciente de reconocimiento facial ligero para poder responder esa pregunta con criterio,
  aunque la respuesta final sea "no se probó por restricción de tiempo".

### d. Reconocimiento facial e identificación en conjunto abierto

- 🟡 Ya cubierto razonablemente por [23] (Adjabi et al. 2020) y [24] (Wang et al. 2022, ambos
  surveys). Decidir si conviene anclar además en el paper fundacional del concepto de "open set
  recognition" (candidato: Scheirer et al. 2013, "Toward Open Set Recognition") en vez de citarlo
  solo a través de surveys que lo resumen.

### e. Métricas de evaluación

- 🟡 [23] solo define TAR/FAR de forma somera. Revisar si hace falta una fuente adicional con
  fórmulas exactas y contexto normativo para FAR/FRR/EER/DIR/CMC — candidato: reportes NIST FRVT, o
  el estándar ISO/IEC 19795 de rendimiento biométrico — para anclar esta subsección con más rigor
  que un survey general.

### f. Gobernanza, ética y consentimiento de datos biométricos

- 📌 Texto primario de la Ley 1581 de 2012 (Colombia) y su tratamiento del dato biométrico como
  "dato sensible" — hoy solo se ha asumido de memoria para el Capítulo 1, nunca verificado contra
  la fuente primaria.
- 🟡 Literatura sobre *bystander privacy* — el problema específico de que la persona reconocida por
  el sistema no es quien lo usa ni consiente (a diferencia de biometría típica donde el sujeto y el
  usuario son la misma persona). Es el ángulo más original de todo el capítulo y el que menos
  precedente tiene en las 9 tesis de referencia.
- 🟡 Contraste internacional: qué dice el marco europeo (GDPR, AI Act) sobre reconocimiento facial
  y consentimiento de terceros, como referencia comparada frente a la normativa colombiana.
- 🟡 El caso MS-Celeb-1M (ver 1.b arriba) como antecedente concreto y ya documentado del mismo
  problema — conectar en vez de duplicar la investigación.

### g. Retroalimentación de audio y accesibilidad

- 🟡 El anteproyecto cita TTS de forma general ([15], [30], [31]) pero no trae guías normativas de
  accesibilidad (WCAG 2.x, o las guías de accesibilidad de Android/TalkBack). Decidir si conviene
  anclar esta subsección en un marco normativo formal en vez de solo en papers de sistemas
  similares.
- 🟡 Literatura de diseño de interfaces puramente auditivas ("sonification"/auditory display) más
  allá de TTS narrado — podría enriquecer la subsección si se quiere ir más allá de "convertir
  texto en voz" como único mecanismo.

### h. Metodología SCRUM

- 📌 Reemplazar la cita [32] del anteproyecto (un blog, ausum.cloud) por la Scrum Guide oficial
  (Schwaber & Sutherland) — mejora de calidad de fuente, fácil de resolver.

### i. Desarrollo en Android

- 🟡⚠️ **Vigencia real de las herramientas citadas** (principio que el propio Manual de Estilo
  destaca como poco común pero valioso). Verificar puntualmente: ¿TensorFlow Lite sigue
  llamándose así o fue renombrado (hay indicios de que Google unificó TFLite bajo el nombre
  "LiteRT")? ¿Cuál es el estado/futuro real de NNAPI en versiones recientes de Android? Si alguna
  herramienta citada en 6.2 del anteproyecto ya cambió de nombre o está en proceso de
  deprecación, el libro debería decirlo explícitamente en vez de citarla como si siguiera vigente
  sin matices.

### j. Selección del extractor

- Ver sección dedicada 3 (origen y linaje de los modelos) — la investigación de fondo para esta
  subsección es la misma que para 2.3.c.

---

## 3. Origen y linaje de los modelos (investigación dedicada, no solo verificación de citas)

Esto va más allá de confirmar venue/año — es entender de dónde viene cada modelo, para poder
escribir sobre ellos con criterio real y no solo repetir el nombre de un paper. Para cada uno:

**MobileFaceNet**
- 🟡 ¿Quién lo creó (institución) y en qué contexto? (Chen et al. 2018, contexto industrial/móvil)
- 🟡 Pesos `buffalo_sc` usados en el proyecto: ¿qué es InsightFace exactamente — proyecto
  académico, comunidad open source, o respaldado por una empresa? ¿Qué papers respaldan
  formalmente ese repositorio de pesos preentrenados?
- 🟡 Dataset de entrenamiento: WebFace600K — origen, tamaño, cómo se recolectó, si tiene los mismos
  cuestionamientos de consentimiento que MS-Celeb-1M o no.

**EdgeFace-XS**
- 📌 Confirmar venue/año exacto (candidato: George et al., Idiap Research Institute).
- 🟡 ¿De qué arquitectura "padre" desciende? ¿Qué lo distingue de MobileFaceNet en su propuesta de
  diseño (no solo en las cifras del laboratorio)?
- 🟡 Dataset de entrenamiento MS1MV2 (derivado de MS-Celeb-1M) — ver el caso de retiro por
  Microsoft en la sección de Datasets arriba; esto aplica igual a GhostFaceNet.

**GhostFaceNet V1**
- 📌 Confirmar venue/año exacto (candidato: Alansari et al. 2023).
- 🟡 Linaje: desciende de GhostNet (Han et al., arquitectura de "operaciones baratas" para
  eficiencia) — vale la pena entender esa arquitectura padre para explicar bien por qué
  GhostFaceNet es liviano, no solo citar la cifra final de tamaño en MB.

**Pérdida ArcFace**
- 📌 Confirmar cita (Deng et al. 2019) — entrena a los tres extractores candidatos, es transversal.
- 🟡 ¿Por qué ArcFace y no otras funciones de pérdida de margen angular (CosFace, SphereFace)? Un
  párrafo comparativo breve daría más criterio que solo nombrar ArcFace como si fuera la única
  opción posible.

**SCRFD y BlazeFace (detectores evaluados en el laboratorio, no el de producción)**
- 📌 Confirmar citas (Guo et al.; Bazarevsky et al.).
- 🟡 SCRFD viene del mismo ecosistema InsightFace que MobileFaceNet — vale la pena decir esto
  explícitamente, ya que conecta dos partes del pipeline bajo un mismo origen técnico.

**ML Kit Face Detector (el que realmente corre en producción)**
- 🟡⚠️ Ya señalado arriba (2.3.a) — es el hueco de investigación más importante de toda esta
  sección, porque es el único modelo del pipeline real sin una fuente técnica identificada todavía.

---

## 4. Tres riesgos que la investigación bibliográfica, por sí sola, no resuelve

Responder todas las preguntas de las secciones 1-3 da la capa de citación y linaje. No garantiza,
por sí sola, un buen capítulo — faltan tres cosas de naturaleza distinta, que conviene tener
presentes para no confundir "ya investigué todo" con "ya puedo escribir todo".

### 4.1 La reconciliación del laboratorio no es una tarea bibliográfica — es un prerrequisito aparte

Ninguna cantidad de papers externos resuelve que las 7 corridas del laboratorio de selección de
extractor se contradicen entre sí (ver `diseño_del_libro.md`, pendiente ya marcado, y
`alineacion_libro_vs_laboratorio.md` completo). Ese trabajo es interno (decidir cuál corrida cuenta
como la decisión real, o apoyarse en que la app ya construida usa MobileFaceNet como desempate) y
es un bloqueante para 2.3.j independiente de cuánto se investigue aquí. No se duplica el detalle en
este archivo — solo se deja la advertencia para no perderlo de vista al planear cuándo empezar a
escribir.

### 4.2 Profundidad técnica-matemática por subsección, no solo linaje/citación

Las secciones 1-3 de este documento resuelven principalmente el "quién" y el "de dónde" de cada
modelo o técnica. Los ejemplos más rigurosos del corpus (JPO, Chávez) no son fuertes solo por citar
bien — lo son porque cada subsección explica el mecanismo con fórmulas y diagramas propios (JPO
numera y explica PFH/FPFH/SAC-IA con sus ecuaciones; Chávez trae las arquitecturas de red
dibujadas). Saber que Chen et al. (2018) crearon MobileFaceNet no produce, por sí solo, un párrafo
técnico riguroso sobre cómo funciona la distancia coseno, la pérdida ArcFace o el espacio de
embeddings — eso exige leer los papers a fondo y destilar el mecanismo, no solo resolver la cita.
Antes de dar por cerrada la investigación de una subsección de Marco Teórico, falta verificar que
se tiene material suficiente para explicar el mecanismo, no solo para nombrarlo:

- 🟡 **c. Extracción de embeddings**: la pérdida ArcFace (margen angular, su ecuación), qué es un
  embedding y por qué 512 dimensiones, por qué distancia coseno y no euclidiana.
- 🟡 **b. Alineación**: la transformación de similitud como ecuación (rotación + escala +
  traslación), por qué 5 puntos de referencia y no más o menos.
- 🟡 **a. Detección**: una vez identificado qué hay detrás de ML Kit (§2.3.a arriba), explicar el
  mecanismo real, no solo el nombre del modelo.
- 🟡 **d. Reconocimiento en conjunto abierto**: la regla de decisión por umbral de distancia
  formalizada, con diagrama del proceso completo (ya existe un diagrama de referencia en el propio
  anteproyecto, Fig. 6.1/6.2 — evaluar si alcanza o si hace falta uno propio con el pipeline real).
- 🟡 **e. Métricas**: fórmulas exactas de FAR/FRR/EER/DIR/CMC, no solo el nombre y la sigla.
- 🟡 **Figuras propias o adaptadas** para cada una de las anteriores, siguiendo el patrón del
  corpus (figura del método referenciada en el texto → prosa que la interpreta), no solo texto.

### 4.3 Decisión estructural pendiente: dónde vive (o si se omite) "categorías de los enfoques de reconocimiento facial"

El anteproyecto dedica 6.1.2 a una taxonomía general (enfoque holístico, local, textura local,
aprendizaje profundo) como paso previo antes de entrar en detalle — es exactamente el tipo de
progresión "de lo general a lo específico" que el Manual de Estilo valora. La tabla de contenido
nueva del Capítulo 2 (2.3.a-j, reordenada por pipeline) no tiene un lugar explícito para esta
taxonomía general. Si se absorbe tácitamente dentro de "d. Reconocimiento facial e identificación
en conjunto abierto" sin decidirlo a propósito, se corre el riesgo de perder esa progresión
general→específico sin darse cuenta — justo el tipo de omisión silenciosa que el propio manual
señala como fácil de cometer. Opciones a decidir (no resuelto en este documento, queda para
`diseño_del_libro.md` una vez se tome la decisión):

- Absorberla como párrafo introductorio dentro de "d", a modo de contexto general antes de entrar
  al enfoque de conjunto abierto específicamente.
- Declarar explícitamente que se omite porque KnowFace solo usa enfoques de aprendizaje profundo
  (no holístico/local/textura), y decir esa omisión a propósito en vez de dejarla caer en silencio.
- Crear una subsección propia previa a "a" — la opción más disruptiva, reabre la tabla de contenido
  otra vez, evaluar solo si las otras dos no convencen.

---

## 5. Segunda pasada: mecanismos reales de la app sin marco teórico que los respalde

Las secciones 1-4 salieron de comparar los documentos que ya teníamos entre sí. Esta sección sale
de pensar desde cero en lo que la app realmente hace, sin partir de un documento existente — es
exactamente el tipo de "unknown unknown" que la sección 4.1 advertía que podía quedar fuera si solo
se investiga lo que ya sabíamos que faltaba.

### 5.1 Presencia sostenida en el tiempo — sin subsección propia en la tabla de contenido ⚠️🟡

`PresenciaManager` (streak de confirmación, ventana de gracia antes de declarar salida, "identidad
pegajosa" que ignora lecturas discordantes una vez confirmado un `trackingId`) es uno de los
aportes técnicos más distintivos de la app, y ninguno de los ítems 2.3.a-j lo cubre. El ítem "d.
Reconocimiento facial e identificación en conjunto abierto" resuelve la decisión de identidad en un
instante, no el problema de sostenerla a través del tiempo y de múltiples cuadros — eso es un
subcampo separado.

- 🟡 Literatura de seguimiento de identidad con suavizado temporal e histéresis (*tracking-by-
  detection*, re-identificación de personas — ReID) que respalde conceptualmente el patrón
  "streak + ventana de gracia + identidad pegajosa".
- 🟡 Decisión pendiente (relacionada con 4.3): ¿nueva subsección propia en 2.3, o se absorbe dentro
  de "d" ampliándolo? No se resuelve aquí — es una decisión de tabla de contenido para
  `diseño_del_libro.md` una vez haya material de respaldo.

### 5.2 Fusión de embeddings multi-muestra

`FusionEmbeddings` (mediana + 3×MAD para descartar outliers, usado en registro y en
reconocimiento) implementa, en esencia, fusión biométrica a nivel de característica/template.

- 🟡 Literatura formal de fusión biométrica (fusión a nivel de score vs. a nivel de
  característica/template) — candidato de partida: Ross & Jain, trabajos de síntesis sobre
  *multibiometric fusion*. Hoy no hay ninguna cita que respalde este mecanismo como decisión
  informada por la literatura, en vez de una regla ad hoc.

### 5.3 Margen de ambigüedad entre el primer y segundo candidato

`segundaDistanciaMasCercana()` + `MARGEN_MINIMO_IDENTIFICACION` rechaza un match si el segundo
candidato más cercano no se separa lo suficiente del primero — en visión por computador esto es
esencialmente un *ratio test* entre el mejor y el segundo mejor candidato.

- 🟡 Candidato de anclaje conceptual: el *ratio test* de Lowe (2004, contexto de matching de
  características tipo SIFT, no biometría facial directamente) — verificar primero si existe una
  versión específica de este mismo criterio ya formalizada en literatura de reconocimiento facial
  antes de anclarlo en un dominio distinto al propio.

### 5.4 Calidad de imagen como gate antes de aceptar una captura

`CalidadImagen` (varianza del Laplaciano para nitidez, brillo/varianza de luma), `PoseFilter`,
`EstabilidadGate` — ninguno de los documentos actuales los conecta con literatura formal.

- 🟡 Existe un subcampo formal de evaluación de calidad de imagen facial (*face image quality
  assessment*) con estándares y trabajos propios — candidatos: ISO/IEC 29794-5 (estándar de
  calidad de muestra biométrica facial), FaceQnet, SER-FIQ. Sin esto, los gates de calidad se
  presentarían como ingeniería sin respaldo teórico, cuando en realidad responden a un problema ya
  estudiado.

### 5.5 "Fotografía a ciegas" — literatura específica, no solo accesibilidad genérica

El Planteamiento del problema (Capítulo 1) nombra esto como el reto más crítico del proyecto, pero
la literatura planeada hasta ahora para 2.3.g es genérica de TTS/accesibilidad.

- 🟡 Buscar investigación específica sobre asistencia de encuadre fotográfico para personas ciegas
  (guía de cámara sin referencia visual) — más allá de lo que ya cubre el anteproyecto sobre TTS y
  accesibilidad general. Si existe, ancla mejor el reto central del libro que la literatura
  genérica actual.

### 5.6 Seguridad de los datos ya almacenados localmente (más allá de "no sale a la nube")

El argumento de privacidad planeado para 2.3.f es "el procesamiento 100% local es la respuesta de
diseño al problema de privacidad" — pero eso no dice nada sobre si los embeddings/registros ya
guardados en el dispositivo (`personas`, `log`) están protegidos ante un teléfono robado o
perdido, un ángulo de privacidad distinto y complementario al de "no sale a la nube".

- 🟡 Investigar si el argumento de privacidad debe extenderse a protección de datos en reposo
  (cifrado local), no solo a ausencia de transmisión.
- 📌 Verificar si existe normativa colombiana más específica que la Ley 1581 general sobre manejo
  de datos biométricos (candidato: circulares de la Superintendencia de Industria y Comercio) que
  aplique directamente a este punto.

---

## 6. Tercera pasada: el ángulo humano (visión, accesibilidad, discapacidad, usabilidad)

Las secciones 4 y 5 salieron de mirar el código y el laboratorio. Esta sale de mirar solo el
corpus de inspiración y el Capítulo 1, con la pregunta explícita de qué falta del lado humano del
proyecto — no del técnico. A diferencia de las secciones anteriores, **ninguno de los cinco puntos
siguientes tiene precedente en las 9 tesis de inspiración**, porque ninguna trabaja con usuarios
con discapacidad: este ángulo hay que traerlo entero de literatura externa de HCI y estudios de
discapacidad, sin poder apoyarse en cómo lo resolvió alguna tesis del mismo director o del corpus.

### 6.1 Falta marco teórico para evaluar usabilidad con usuarios con discapacidad visual ⚠️🟡

El objetivo específico 4 del anteproyecto implica pruebas de usabilidad con personas ciegas o de
baja visión (Capítulo 4), pero ningún ítem de 2.3.a-j introduce la metodología para *medir* eso —
"g" cubre el mecanismo de retroalimentación de audio, no cómo se evalúa si funciona bien para el
usuario real. El Manual de Estilo insiste en que Marco Teórico debe ser la caja de herramientas a
la medida del diseño que sigue — si el Capítulo 4 va a necesitar un método de evaluación, debería
presentarse aquí, no improvisarse al llegar a las pruebas.

- 🟡 Investigar métodos de evaluación de usabilidad adaptados a participantes ciegos/baja visión
  (las pruebas de usabilidad estándar suelen apoyarse en observación visual, eye-tracking, etc.,
  que no aplican directamente) — candidatos de búsqueda: trabajos de Shaun Kane / Jacob Wobbrock
  sobre evaluación de tecnología accesible, o el System Usability Scale (SUS) y sus adaptaciones.
- 🟡 Decisión pendiente (relacionada con 4.3 y 5.1): ¿esto va como ampliación del ítem "g", como
  subsección propia, o se deja íntegramente para la introducción metodológica del Capítulo 4? No
  se resuelve aquí, solo se deja la pregunta.

### 6.2 Modelo médico vs. modelo social de la discapacidad

El anteproyecto trata la discapacidad visual de forma implícitamente médica (una limitación que la
tecnología compensa), sin mencionar el marco alternativo de los estudios de discapacidad — el
modelo social, donde la barrera la crea el entorno/diseño, no la persona.

- 🟡 Investigar si vale la pena un párrafo breve que reconozca esta distinción conceptual, para que
  el libro no dé por sentado un único marco sin haberlo decidido a propósito.

### 6.3 Baja visión vs. ceguera total como necesidades de diseño distintas

El anteproyecto menciona ambos grupos ("usuarios con baja visión y usuarios ciegos") sin literatura
que respalde que sus necesidades de interacción son diferentes — baja visión podría beneficiarse de
elementos visuales de alto contraste, no solo de audio, y hoy es una afirmación sin anclaje.

- 🟡 Buscar literatura que distinga los requerimientos de diseño de interacción entre baja visión y
  ceguera total, para sostener con criterio la decisión de diseño (audio como canal único vs.
  también canales visuales complementarios).

### 6.4 Diseño participativo con personas con discapacidad ("nada sobre nosotros sin nosotros")

Existe una corriente crítica real en estudios de discapacidad sobre tecnología diseñada *para*
personas discapacitadas sin su participación en el proceso de diseño (crítica conocida a veces como
del "disability dongle"). Si el proceso de KnowFace no involucró usuarios ciegos en el diseño, solo
en las pruebas finales, el marco teórico podría reconocer esta tensión en vez de ignorarla.

- 🟡 Investigar esta corriente crítica y decidir si se incorpora como ampliación del ítem de
  gobernanza/ética ya planeado (2.3.f) — hacia el proceso de diseño, no solo hacia los datos.

### 6.5 Carga cognitiva en interfaces auditivas

Ya se había apuntado la idea de *sonification* (nice-to-have, sección 4/5) desde el ángulo de
diseño de sonido. Falta el ángulo de psicología cognitiva/HCI: cuánta información auditiva puede
procesar una persona mientras camina y atiende al entorno — esto respaldaría con literatura real,
en vez de solo como decisión de ingeniería, la regla de que la app nunca habla al mismo tiempo que
TalkBack.

- 🟡 Buscar literatura de carga cognitiva en interfaces auditivas / atención dividida en contextos
  de movilidad, para anclar esa decisión de diseño en investigación, no solo en criterio propio.

---

## 7. Cuarta pasada: lo que aún faltaba mirando solo inspiración y Capítulo 1

Nueva revisión desde el mismo ángulo de la sección 6 (corpus de inspiración + Capítulo 1, sin mirar
los documentos técnicos internos), esta vez desde ángulos que esa sección no había tocado todavía.

### 7.1 "Degradación con gracia" no tiene fundamento teórico todavía ⚠️🟡

El Capítulo 1 ya menciona la degradación con gracia (voz, detector o matching fallando) como
refinamiento de alcance, y `diseño_del_libro.md` decidió dejar el detalle técnico para el Capítulo
3. Pero el concepto en sí —tolerancia a fallos, degradación con gracia en sistemas de tiempo real—
es un tema formal de ingeniería de software/sistemas confiables que hoy no tiene ningún hogar en
2.3.a-j.

- 🟡 Investigar literatura de diseño tolerante a fallos / degradación con gracia en sistemas de
  tiempo real o embebidos, para anclar conceptualmente lo que el Capítulo 3 va a describir con
  detalle técnico.
- 🟡 Decidir si necesita subsección propia o si se ancla como párrafo dentro de un ítem existente.

### 7.2 Políticas de Google Play Store sobre apps de reconocimiento facial

Ninguna de las 9 tesis se distribuye en una tienda de apps con políticas propias sobre datos
biométricos — sin precedente en el corpus, pero investigable y concreto.

- 📌 Verificar las políticas de Google Play sobre apps que procesan datos de reconocimiento facial
  (declaración de "Sensitive App Permissions", políticas de datos de usuario) y si aplican a
  KnowFace — conecta con gobernanza (2.3.f) y con Desarrollo en Android (2.3.i).

### 7.3 Norma Técnica Colombiana de accesibilidad (NTC 5854), más allá de la Ley 1680

El Capítulo 1 cita la Ley 1680 de 2013 y CONVERTIC (marco legal), pero no un estándar técnico.

- 📌 Verificar si existe y aplica una norma técnica colombiana de accesibilidad de software/
  interfaces (candidato: NTC 5854, análoga a WCAG) para anclar 2.3.g en normativa técnica nacional,
  no solo en WCAG internacional o en la ley general ya citada.

### 7.4 Confianza del usuario en sistemas de IA asistiva

Distinto de la usabilidad ya identificada en 6.1 — esto es la literatura de confianza humano-IA
(*trust in automation*, sesgo de automatización), relevante porque un falso positivo tiene
consecuencias sociales reales para un usuario que no puede verificar visualmente.

- 🟡 Buscar literatura de confianza/calibración de confianza en sistemas de IA asistiva, para
  anclar con investigación (no solo con criterio de ingeniería) la decisión ya identificada como
  fortaleza del costo asimétrico FAR≤FRR.

### 7.5 Comparación técnica más profunda de los competidores comerciales

Exoesqueleto compara 4 sistemas comerciales reales con análisis técnico detallado dentro del propio
Capítulo 2, no solo en la introducción. El Capítulo 1 de KnowFace ya compara Seeing AI/Be My
Eyes/OrCam/Lazarillo, pero a alto nivel (limitaciones, no arquitectura).

- 🟡 Decidir si el Capítulo 2 profundiza técnicamente en estos competidores (si hay información
  pública suficiente) o si se declara explícitamente que no se puede por ser tecnología propietaria
  no divulgada — cualquiera de las dos es válida, pero hay que decidirlo a propósito.

---

## 8. Checklist priorizado (actualizado — la mayoría ya se investigó, ver `hallazgos_investigacion_capitulo_2.md`)

**Bloqueante — sin esto, subsecciones enteras no se pueden escribir con honestidad técnica:**

- [x] ✅ Qué algoritmo usa ML Kit Face Detection por dentro (2.3.a) — parcialmente resuelto,
      Google no publica su arquitectura interna; diferenciarlo de MediaPipe/BlazeFace (hallazgos §2.a)
- [x] ✅ Verificar papers de EdgeFace-XS, GhostFaceNets, ArcFace, SCRFD, BlazeFace, LFW, CFP-FP,
      WIDER FACE (2.2.b, 2.3.c, 2.3.j) — todos verificados (hallazgos §1, §3)
- [x] ✅ Literatura de sesgo/diversidad demográfica de LFW (2.2.b) — resuelto (Gender Shades,
      hallazgos §9.1), con un hallazgo más importante de lo esperado: **ningún dataset diverso
      revisado (RFW, BUPT, FairFace, IJB-C, BFW, DiF) resuelve también el consentimiento de los
      sujetos** — todos comparten el mismo problema estructural que MS-Celeb-1M (hallazgos §9.2)
- [x] ✅ Texto primario de la Ley 1581 de 2012 + literatura de *bystander privacy* (2.3.f) —
      resuelto, incluyendo el Artículo 5 exacto y un corpus real de papers sobre bystander privacy
      (hallazgos, sección "gobernanza")
- [x] ✅ El caso de retiro de MS-Celeb-1M por Microsoft (2.2.b y 2.3.f a la vez) — confirmado con
      5 fuentes periodísticas independientes (hallazgos §1, hallazgo destacado #1)

**Importante — mejora el rigor, no bloquea un primer borrador:**

- [x] ✅ Scrum Guide oficial en vez de la cita de blog actual (2.3.h) — resuelto, versión 2020
      vigente, URL oficial scrumguides.org (hallazgos §2.h)
- [x] ✅ Referencia formal de la transformación de similitud (Umeyama 1991) para alineación
      (2.3.b) — resuelto, y confirmado que InsightFace la implementa literalmente (hallazgos §2.b)
- [x] ✅ Vigencia real de TFLite/NNAPI — posible renombre a LiteRT, estado de NNAPI (2.3.i) —
      resuelto: TFLite se renombró a LiteRT (sept. 2024) y NNAPI está deprecada desde Android 15
      (hallazgos §2.i, hallazgo destacado #3)
- [x] ✅ Fórmulas normativas de FAR/FRR/EER/DIR (NIST FRVT o ISO/IEC 19795) (2.3.e) — resuelto
      (hallazgos §2.e)

**Nice-to-have:**

- [x] ✅ Paper fundacional de open-set recognition (Scheirer et al. 2013) (2.3.d) — resuelto
      (hallazgos §2.d)
- [x] ✅ Guías normativas de accesibilidad (WCAG, TalkBack) (2.3.g) — resuelto, WCAG 2.2 vigente,
      con el matiz de que la regla "nunca hablar junto con TalkBack" excede el mínimo normativo
      (hallazgos §2.g)
- [x] ✅ Literatura de *sonification*/interfaces auditivas puras (2.3.g) — resuelto, con hallazgo
      importante: la evidencia disponible **valida la decisión ya tomada** de usar solo habla en
      vez de tonos (no al revés), y hay una conexión fuerte y aprovechable con "fotografía a
      ciegas" (EchoSee, EasySnap) — hallazgos §10
- [x] ✅ Linaje GhostNet → GhostFaceNet, comparación ArcFace vs. CosFace/SphereFace (sección 3) —
      resuelto (hallazgos §3)

**Previo a sintetizar — no es investigación externa, es trabajo propio (sección 4):**

- [ ] Resolver la reconciliación de las 7 corridas del laboratorio (`diseño_del_libro.md`) —
      sigue pendiente, es trabajo interno, no bibliográfico
- [ ] Para cada subsección de Marco Teórico, confirmar que hay material para explicar el
      *mecanismo* (fórmula/diagrama), no solo la cita del autor — con los hallazgos ya resueltos,
      esta tarea ahora es factible; falta hacerla al redactar
- [ ] Decidir dónde vive, o si se omite a propósito, "categorías de los enfoques de reconocimiento
      facial" (6.1.2 del anteproyecto) en la tabla de contenido nueva — sigue siendo decisión de
      criterio, no de investigación

**Mecanismos reales de la app sin respaldo teórico (sección 5):**

- [x] ✅ Literatura de seguimiento de identidad con histéresis/re-identificación, para
      `PresenciaManager` (5.1) — resuelto (SORT, DeepSORT, ByteTrack — hallazgos §5.1); sigue
      pendiente la decisión de dónde vive en la tabla de contenido
- [x] ✅ Literatura de fusión biométrica (score-level vs. feature-level), para `FusionEmbeddings`
      (5.2) — resuelto (Ross & Jain 2003, hallazgos §5.2)
- [x] ✅ Verificar si existe un *ratio test* equivalente ya formalizado en reconocimiento facial
      (5.3) — resuelto con matiz: no existe con ese nombre en biometría facial, se ancla en
      Lowe (2004) + Günther et al. (2017) (hallazgos §5.3)
- [x] ✅ Literatura de evaluación de calidad de imagen facial (ISO/IEC 29794-5, FaceQnet, SER-FIQ)
      (5.4) — resuelto, más el survey de Schlett et al. 2022 (hallazgos §5.4 y §8.5)
- [x] ✅ Investigación específica de asistencia de encuadre fotográfico para personas ciegas (5.5)
      — resuelto, mejor que la cita actual del Capítulo 1 (Lee et al. 2019, hallazgos §5.5,
      hallazgo destacado #5)
- [x] ✅ Seguridad de datos en reposo y normativa colombiana específica sobre datos biométricos
      (5.6) — resuelto (ISO/IEC 24745, más NTC 5854 y circulares SIC con matices — hallazgos §5.6
      y sección de gobernanza)

**El ángulo humano (sección 6):**

- [x] ✅ Métodos de evaluación de usabilidad adaptados a participantes ciegos/baja visión (6.1) —
      resuelto (Kane, Wobbrock — hallazgos §6.1); sigue pendiente decidir dónde vive en la tabla
      de contenido
- [x] ✅ Modelo médico vs. modelo social de la discapacidad (6.2) — resuelto (Oliver 1990, ICF de
      la OMS — hallazgos §6.2)
- [x] ✅ Literatura que distinga necesidades de diseño entre baja visión y ceguera total (6.3) —
      resuelto (Szpiro et al. 2016 — hallazgos §6.3)
- [x] ✅ Corriente crítica de diseño participativo ("nada sobre nosotros sin nosotros") (6.4) —
      resuelto (Charlton 1998, crítica del "disability dongle" — hallazgos §6.4)
- [x] ✅ Carga cognitiva en interfaces auditivas / atención dividida en movilidad (6.5) — resuelto
      (Pigeon et al. 2019, teoría de recursos múltiples de Wickens — hallazgos §6.5)

**Cuarta pasada (sección 7):**

- [x] ✅ Literatura de diseño tolerante a fallos / degradación con gracia (7.1) — resuelto
      (Kopetz 2011 — hallazgos §7.1)
- [x] ✅ Políticas de Google Play sobre datos biométricos (7.2) — investigado, **no existe una
      política específica** (hallazgo válido en sí mismo — hallazgos §7.2)
- [x] ✅ Verificar si aplica la NTC 5854 (7.3) — resuelto con matiz: existe, pero su alcance
      confirmado es solo páginas web, no apps móviles (hallazgos §7.3)
- [x] ✅ Literatura de confianza/calibración de confianza en IA asistiva (7.4) — resuelto
      (Parasuraman & Riley 1997), con la salvedad de que es conexión argumental, no una cita ya
      aplicada al cruce exacto (hallazgos §7.4)
- [x] ✅ Profundizar técnicamente en los competidores comerciales (7.5) — resuelto: sí es posible
      para OrCam (patentes reales) y Be My AI (GPT-4V documentado); no para Seeing AI (conexión
      con ResNet no confirmada) ni Lazarillo (sin info técnica pública) (hallazgos §7.5)

**Búsqueda adicional (no parte del checklist original, ver hallazgos §8):**

- [x] ✅ Antecedentes académicos 2025-2026 más aplicables al enfoque específico de KnowFace —
      resuelto: Mekonnen et al. 2025 es el antecedente más fuerte (100% offline, pero conjunto
      cerrado); confirmadas dos brechas por ausencia (open-set + discapacidad visual, y presencia
      sostenida + discapacidad visual no existen combinadas en la literatura revisada)
- [x] ✅ Otras aplicaciones comerciales de reconocimiento facial para discapacidad visual — de 8
      revisadas, solo Envision AI confirma reconocimiento facial real (conjunto cerrado)
- [x] ✅ Datasets con buena diversidad demográfica/cultural, como contraste a LFW — resuelto, con
      un giro importante: no existe ese contraste simple, ver hallazgos §9
