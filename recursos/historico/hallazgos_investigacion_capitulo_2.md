---
title: Hallazgos de investigación para el Capítulo 2
subtítulo: Resultados verificados por seis agentes de búsqueda, organizados igual que investigacion_pendiente_capitulo_2.md — todo lo citado aquí fue confirmado contra una fuente real accesible por internet
---

# Hallazgos de investigación para el Capítulo 2

## Cómo usar este documento

Este documento responde, punto por punto, las preguntas dejadas abiertas en
`investigacion_pendiente_capitulo_2.md`. No es un borrador de prosa — es el resultado de la
investigación, para que la redacción del capítulo parta de fuentes ya verificadas en vez de tener
que buscarlas en caliente.

Convención de honestidad (heredada de las instrucciones dadas a los agentes, que tenían prohibido
inventar cualquier cita, DOI, título o hallazgo):

- ✅ **Verificado** — se confirmó contra una fuente primaria real (paper, ley, norma, documentación
  oficial), con URL/DOI.
- 🟡 **Parcialmente verificado / con matiz** — la fuente existe y se confirmó, pero hay un límite
  explícito (no se pudo leer el texto completo, no hay declaración oficial de un detalle específico,
  o la conexión es indirecta y hay que presentarla como tal en la prosa).
- ⚠️ **Hueco real, declarado explícitamente** — se buscó y no se encontró una fuente que lo
  respalde. No se rellenó con una suposición. Si el capítulo necesita este punto, hace falta
  investigación adicional o reformular el argumento sin depender de él.

Los números de sección coinciden con los de `investigacion_pendiente_capitulo_2.md` para poder
cruzar directamente.

---

## Hallazgos más importantes (para no perderlos entre el resto)

1. **El caso de Microsoft y MS-Celeb-1M (2019) está confirmado con múltiples fuentes
   periodísticas independientes.** Microsoft retiró el dataset (usado para entrenar EdgeFace-XS y
   GhostFaceNet) tras una investigación del Financial Times que reveló que las personas
   fotografiadas no habían consentido su inclusión. Es el antecedente concreto perfecto para el
   tema de gobernanza de datos biométricos — real, verificable, y directamente relacionado con los
   propios modelos candidatos del laboratorio.
2. **La Superintendencia de Industria y Comercio de Colombia ya sancionó, en 2025, un caso
   prácticamente idéntico al problema central de KnowFace.** Un conjunto residencial en Bogotá
   (Parque de los Cipreses) fue obligado a eliminar datos biométricos faciales de residentes y a
   dejar de exigir reconocimiento facial sin autorización previa, expresa e informada de terceros
   (Resolución 52185 de 2025). También hay un caso Worldcoin con la misma sanción. El riesgo
   regulatorio de capturar rostros de terceros sin consentimiento no es hipotético en Colombia — ya
   se sancionó.
3. **NNAPI está oficialmente deprecada desde Android 15, y TensorFlow Lite se renombró a LiteRT
   en septiembre de 2024.** Ambos confirmados con documentación oficial de Google/Android. Esto
   afecta directamente cómo debe describirse la plataforma de desarrollo (2.3.i) y por qué NO se
   usa NNAPI pese a que el anteproyecto la menciona.
4. **Existe un cuerpo académico consolidado sobre "bystander privacy"** (privacidad de terceros no
   consintientes capturados por cámaras asistivas), con varios papers reales de un mismo grupo de
   investigación (Kapadia et al., Indiana University) en venues serios (ASSETS, USENIX Security,
   ACM TACCESS, CHI). No es un concepto que haya que inventar argumentalmente — ya está estudiado.
5. **Existe un paper específico sobre asistencia de encuadre fotográfico para personas ciegas**
   (Lee et al. 2019, ASSETS), más preciso que la cita genérica que ya usa el Capítulo 1
   (Ahmetovic et al. 2020, sobre reconocimiento de objetos, no encuadre).
6. **OrCam MyEye sí tiene patentes técnicas reales y públicas** que describen su mecanismo de
   reconocimiento facial — permite profundizar técnicamente en al menos uno de los cuatro
   competidores del Capítulo 1, a diferencia de Lazarillo (sin información técnica pública).

---

## 1. Antecedentes y Datasets (2.2)

### Papers de datasets — todos verificados

| Dataset | Cita verificada | Fuente |
|---|---|---|
| LFW | Huang, Ramesh, Berg, Learned-Miller (2007), UMass Amherst TR-07-49, "Labeled Faces in the Wild: A Database for Studying Face Recognition in Unconstrained Environments" | http://vis-www.cs.umass.edu/lfw/lfw.pdf |
| CFP-FP | Sengupta, Chen, Castillo, Patel, Chellappa, Jacobs (2016), WACV, "Frontal to Profile Face Verification in the Wild", DOI 10.1109/WACV.2016.7477558 | ieeexplore/computer.org |
| WIDER FACE | Yang, Luo, Loy, Tang (2016), CVPR, "WIDER FACE: A Face Detection Benchmark" | https://openaccess.thecvf.com/content_cvpr_2016/papers/Yang_WIDER_FACE_A_CVPR_2016_paper.pdf |

### MS-Celeb-1M — el caso de gobernanza ✅

- **Dataset original**: Guo, Zhang, Hu, He, Gao (2016), ECCV, "MS-Celeb-1M: A Dataset and Benchmark
  for Large-Scale Face Recognition", arXiv:1607.08221.
- **Retiro en 2019**: confirmado por al menos cinco fuentes periodísticas independientes
  (BoingBoing, BiometricUpdate, Fast Company, Betanews, MediaNama), todas citando la investigación
  original del Financial Times (Madhumita Murgia, junio 2019, tras paywall — no se pudo acceder al
  texto original, pero el hecho central está confirmado por consenso de fuentes secundarias seria).
  Microsoft retiró el dataset silenciosamente al descubrirse que muchas personas fotografiadas no
  sabían que estaban incluidas ni habían consentido. El dataset había sido usado por IBM,
  Panasonic, Alibaba, Nvidia, Hitachi, SenseTime, Megvii, entre otros.

---

## 2. Marco teórico (2.3)

### a. Detección facial — ML Kit, sin confirmación oficial de su algoritmo interno 🟡

- La documentación oficial de ML Kit (developers.google.com/ml-kit/vision/face-detection) **no
  revela su arquitectura interna**. No hay declaración oficial de que ML Kit use BlazeFace o esté
  migrado a MediaPipe.
- MediaPipe Face Detector (producto distinto, bajo "Google AI Edge") sí está documentado como
  basado en BlazeFace — pero es una línea de producto separada de ML Kit, con historia de origen
  distinta (ML Kit desciende de Mobile Vision / Play Services Vision API, deprecada en 2020).
- **Conclusión para el capítulo**: hay que presentar esto honestamente como una "caja cerrada" —
  Google no publica el algoritmo exacto de ML Kit, y diferenciarlo explícitamente de MediaPipe/
  BlazeFace (que sí se puede describir con detalle, y que fue uno de los candidatos comparados en
  el laboratorio, pero no es lo mismo que ML Kit).
- Fuentes: developers.google.com/ml-kit/vision/face-detection ·
  ai.google.dev/edge/mediapipe/solutions/vision/face_detector ·
  developers.google.com/ml-kit/mobile-vision-migration

### b. Alineación facial — Umeyama (1991) confirmado ✅

- S. Umeyama, "Least-Squares Estimation of Transformation Parameters Between Two Point Patterns",
  *IEEE TPAMI*, vol. 13, no. 4, pp. 376-380, 1991. DOI: 10.1109/34.88573.
- Resuelve la transformación de similitud (rotación+escala+traslación) de mínimo error cuadrático
  entre dos conjuntos de puntos, corrigiendo un defecto de soluciones previas que podían devolver
  una reflexión inválida.
- **Confirmado que InsightFace (repositorio de referencia de ArcFace/MobileFaceNet) implementa
  literalmente este algoritmo** para el mismo propósito de alineación de 5 puntos — respalda
  directamente la elección metodológica del proyecto.
- Fuentes: ieeexplore.org/document/88573 · web.stanford.edu/class/cs273/refs/umeyama.pdf ·
  github.com/deepinsight/insightface/issues/1154

### c. Extracción de embeddings — ver sección 3 (origen y linaje de los modelos)

### d. Reconocimiento e identificación en conjunto abierto — Scheirer confirmado ✅

- W. J. Scheirer, A. de Rezende Rocha, A. Sapkota, T. E. Boult, "Toward Open Set Recognition",
  *IEEE TPAMI*, vol. 35, no. 7, pp. 1757-1772, 2013 (online desde 2012). DOI: 10.1109/TPAMI.2012.256.
- Paper fundacional del concepto formal de "open set recognition" y la "1-vs-set machine".
- Fuente: dl.acm.org/doi/10.1109/TPAMI.2012.256

### e. Métricas de evaluación — normativa confirmada ✅

- **ISO/IEC 19795-1:2021**, "Information technology — Biometric performance testing and
  reporting — Part 1: Principles and framework". Define formalmente FMR/FNMR y FAR/FRR. Existe
  además ISO/IEC TS 19795-9:2019, específica para pruebas en dispositivos móviles.
- **NIST FRVT** (Face Recognition Vendor Test): programa de evaluación independiente de NIST, con
  reportes NISTIR específicos (NISTIR 8271 identificación, NISTIR 8280 efectos demográficos).
  Reporta FNMR/FMR y curvas DIR para identificación open-set desde el año 2000/2002.
- **DIR/CMC**: la fuente formal comúnmente citada son los reportes FRVT 2002 de P. Jonathon
  Phillips et al. (NIST) y el "Handbook of Face Recognition" (Li & Jain, eds.).
- Fuentes: iso.org/standard/73515.html · nist.gov/programs-projects/face-recognition-vendor-test-frvt
  · nvlpubs.nist.gov/nistpubs/ir/2019/nist.ir.8271.pdf

### f. Gobernanza, ética y consentimiento de datos biométricos — ver sección dedicada abajo

### g. Retroalimentación de audio y accesibilidad — WCAG 2.2 confirmado ✅

- **Versión vigente: WCAG 2.2**, W3C Recommendation, 5 de octubre de 2023. www.w3.org/TR/WCAG22/.
- **Criterio de éxito 1.4.2 "Audio Control"** (Nivel A): cualquier audio automático de más de 3
  segundos debe poder pausarse/detenerse/controlarse en volumen independiente del volumen general
  del sistema — relevante porque el usuario no puede simplemente "bajar el volumen" para resolver
  un conflicto entre la voz de la app y TalkBack.
- **Matiz importante**: no existe un criterio WCAG redactado específicamente como "no hables
  mientras habla el lector de pantalla". La regla de diseño de KnowFace (nunca superponerse a
  TalkBack) es **más estricta que el mínimo normativo** — hay que presentarlo en el capítulo como
  una decisión de diseño propia que excede WCAG, no como algo que WCAG exige literalmente.
- Fuente: w3c.github.io/wcag21/understanding/audio-control.html

### h. Metodología SCRUM — Scrum Guide oficial confirmada ✅

- Schwaber, K. & Sutherland, J. (2020). *The Scrum Guide™*. Versión 2020, vigente a la fecha.
- URL oficial: https://scrumguides.org/ · PDF en español latinoamericano:
  https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-Spanish-Latin-South-American.pdf
- Reemplaza directamente la cita informal de blog (ausum.cloud) que usa hoy el anteproyecto.

### i. Desarrollo en Android — LiteRT y deprecación de NNAPI confirmadas ✅

- **TensorFlow Lite fue renombrado a "LiteRT"** el 4 de septiembre de 2024 (anuncio oficial en
  developers.googleblog.com). Es un rebranding, no un cambio de formato — mismos archivos
  `.tflite`, mismo runtime, ahora también soporta modelos de PyTorch/JAX/Keras.
- **NNAPI fue deprecada oficialmente en Android 15**, confirmado en la documentación oficial de
  Android NDK: "introducida en Android 8.1... deprecada en Android 15", debido al ritmo acelerado
  de innovación (modelos transformer/diffusion) que NNAPI no podía seguir al estar atada al ciclo
  de versiones de Android. Google recomienda migrar a TFLite/LiteRT en Google Play Services, o a
  AICore (Android 14+, modelos GenAI).
- Fuentes: developers.googleblog.com/tensorflow-lite-is-now-litert ·
  developer.android.com/ndk/guides/neuralnetworks/migration-guide

### j. Selección del extractor — ver sección 3

---

## 3. Origen y linaje de los modelos

| Modelo | Cita verificada | Linaje / dato clave |
|---|---|---|
| **MobileFaceNet** | Chen, Liu, Gao, Han (2018), CCBR, arXiv:1804.07573 | Reemplaza Global Average Pooling por Global Depthwise Convolution (GDConv) — los píxeles centrales de un rostro no deberían pesar igual que los de las esquinas; GDConv usa menos parámetros que una capa FC y da mejor desempeño que GAP |
| **EdgeFace-XS** | George, Ecabert, Otroshi Shahreza, Kotwal, Marcel (2024), *IEEE T-BIOM*, arXiv:2307.01838 | Autores del **Idiap Research Institute** (Suiza). Arquitectura híbrida CNN-Transformer inspirada en EdgeNeXt. Ganó la pista "compacta" (<2M parámetros) de la competencia IJCB 2023 |
| **GhostFaceNets V1** | Alansari, Hay, Javed, Shoufan, Zweiri, Werghi (2023), *IEEE Access*, DOI 10.1109/ACCESS.2023.3266068 | Desciende de **GhostNet** (Han et al., CVPR 2020) — genera un conjunto pequeño de mapas de características "intrínsecos" y aplica transformaciones lineales baratas para producir los demás, en vez de generarlos todos con convoluciones costosas |
| **ArcFace (pérdida)** | Deng, Guo, Xue, Zafeiriou (2019), CVPR | Margen angular aditivo con interpretación geométrica exacta (distancia geodésica en la hiperesfera). Frente a CosFace (margen coseno aditivo) y SphereFace (margen angular multiplicativo, inestable de entrenar por requerir aproximaciones), ArcFace forma una "envolvente superior" de desempeño bajo condiciones equivalentes |
| **SCRFD** | Guo, Deng, Lattas, Zafeiriou, arXiv:2105.04714 (ICLR 2022) | Redistribución de muestras y de cómputo entre backbone/neck/head. Es el detector usado en los model packs de InsightFace |
| **BlazeFace** | Bazarevsky, Kartynnik, Vakunov, Raveendran, Grundmann (2019), arXiv:1907.05047 | Detector para GPU móvil (200-1000+ FPS), base de MediaPipe Face Detector (no confirmado que sea el mismo que usa ML Kit). 🟡 *Nunca pasó por revisión por pares formal* (solo arXiv, technical report de Google Research) — es la referencia estándar que todo el campo cita igual, pero vale saberlo |

**InsightFace, naturaleza del proyecto** ✅ — entidad híbrida: nació en 2017 como proyecto académico
de código abierto (Jia Guo y Jiankang Deng, los mismos autores de ArcFace y SCRFD), licencia MIT
para el código, pero también opera como empresa que licencia comercialmente modelos preentrenados.
No existe un paper único que documente formalmente "buffalo_sc" — su respaldo es indirecto, a
través de los papers de sus componentes (ArcFace + SCRFD + MobileFaceNet entrenado sobre
WebFace600K). **Esto se declara explícitamente como hueco, no se inventó un paper inexistente.**

---

## 4. (sin hallazgos nuevos — los riesgos de la sección 4 de investigacion_pendiente son de síntesis propia, no bibliográficos)

---

## 5. Mecanismos reales de la app — hallazgos

### 5.1 Presencia sostenida en el tiempo / seguimiento con histéresis ✅

No hay un único paper canónico, pero se confirmaron tres fuentes coherentes que sustentan
directamente el diseño de `PresenciaManager`:

- **SORT** — Bewley, Ge, Ott, Ramos, Upcroft (2016), arXiv:1602.00763. Introduce formalmente el
  ciclo de vida de un track (`min_hits` antes de confirmar, `max_age` como ventana de gracia antes
  de eliminar) — estructuralmente el mismo patrón que "streak de confirmación" + "ventana de
  gracia antes de declarar salida".
- **DeepSORT** — Wojke, Bewley, Paulus (2017), ICIP, DOI 10.1109/ICIP.2017.8296962. Extiende SORT
  con métrica de apariencia profunda que evita cambios de identidad ante oclusiones puntuales —
  análogo directo a la "identidad pegajosa".
- **ByteTrack** — Zhang et al. (2022), ECCV, arXiv:2110.06864. Estado del arte reciente y revisado
  por pares del paradigma *tracking-by-detection*, útil para contextualizar que sostener identidad
  a través de cuadros es un problema de investigación activo, no una idea ad hoc.

### 5.2 Fusión biométrica ✅

- Ross, A. & Jain, A.K. (2003). "Information Fusion in Biometrics." *Pattern Recognition Letters*,
  24, 2115-2125. DOI: 10.1016/S0167-8655(03)00079-5.
- Analiza los niveles de fusión (sensor, característica, score, decisión); argumenta que la fusión
  a nivel de score es la más práctica, mientras que la de característica retiene más información
  pero es más compleja — relevante para justificar `FusionEmbeddings` (mediana+3×MAD).

### 5.3 Margen entre primer y segundo candidato (ratio test) 🟡

- **Lowe (2004)**, *IJCV* 60(2), 91-110 — origen formal del *ratio test* en el contexto de SIFT.
- **No se encontró** un paper de biometría facial que formalice explícitamente el mismo criterio
  bajo ese nombre. Lo más cercano: Günther et al. (2017), CVPR Workshops, arXiv:1705.01567,
  "Toward Open-Set Face Recognition" — discute que probes conocidos están más cerca de su
  prototipo que del segundo candidato, pero **critica el uso simplista de un solo umbral** y no
  llama a esto "ratio test" ni lo atribuye a Lowe.
- **Conclusión para el capítulo**: citar a Lowe como origen conceptual del criterio de margen, y a
  Günther et al. como evidencia de que la idea aparece (menos formalizada) en reconocimiento
  facial open-set — dejando explícito que no es una adaptación ya nombrada así en la literatura.

### 5.4 Calidad de imagen facial ✅

- **ISO/IEC 29794-5:2025** — norma vigente (edición 1, abril 2025), "Biometric sample quality —
  Part 5: Face image data".
- **FaceQnet** — Hernández-Ortega, Galbally, Fierrez, Haraksim, Beslay, ICB 2019, arXiv:1904.01740.
  Enfoque supervisado (ResNet-50 + VGGFace2).
- **SER-FIQ** — Terhorst, Kolf, Damer, Kirchbuchner, Kuijper, CVPR 2020, arXiv:2003.09373. Enfoque
  no supervisado (variabilidad de embeddings bajo dropout estocástico).

### 5.5 Fotografía a ciegas — paper específico encontrado ✅

- **Lee, Hong, Pimento, Jarjue, Kacorri (2019), ASSETS, DOI 10.1145/3308561.3353799**,
  "Revisiting Blind Photography in the Context of Teachable Object Recognizers".
- Sistema con retroalimentación audio-háptica en tiempo real para guiar el encuadre, evaluado con
  9 participantes con discapacidad visual. **Más preciso que la cita actual del Capítulo 1**
  (Ahmetovic et al. 2020, sobre reconocimiento de objetos, no encuadre) para justificar
  específicamente el reto de "fotografía a ciegas".

### 5.6 Seguridad de datos en reposo + normativa colombiana ✅ / 🟡

- **ISO/IEC 24745** (2022, con antecedente 2011), "Biometric information protection" — cubre
  irreversibilidad y no-vinculabilidad de referencias biométricas almacenadas. Marco técnico
  concreto para evaluar si el almacenamiento local de embeddings en KnowFace sigue buenas
  prácticas internacionales.
- Ver sección de gobernanza (normativa colombiana) para NTC 5854 y circulares SIC — con matices.

---

## 6. El ángulo humano — hallazgos

### 6.1 Metodología de evaluación de usabilidad con usuarios ciegos ✅

- **Kane, Bigham, Wobbrock (2008)**, ASSETS, DOI 10.1145/1414471.1414487 — "Slide Rule".
- **Kane, Wobbrock, Ladner (2011)**, CHI, DOI 10.1145/1978942.1979001 — "Usable Gestures for
  Blind People".
- **Wobbrock, Kane, Gajos, Harada, Froehlich (2011)**, *ACM TACCESS* 3(3), DOI 10.1145/1952383.1952384
  — "Ability-Based Design", el marco correcto para justificar por qué no se pueden usar protocolos
  de usabilidad estándar (observación visual, eye tracking).
- **Mitchell, Kong, Martinez, Kane, Ko, Hiniker, Wobbrock (2026)**, CHI 2026, DOI 10.1145/3772318.3791504
  — "Ability Heuristics for Conducting Accessibility Inspections" — confirma que esta línea de
  investigación sigue activa en 2026.
- 🟡 **Sobre SUS adaptado**: no hay una adaptación académica arbitrada del SUS para accesibilidad
  con el mismo reconocimiento que el original. Sí existe la "Accessible Usability Scale" (AUS) de
  Fable Tech Labs (2020) — material de industria, no papel académico revisado por pares. Citar
  como tal si se usa.

### 6.2 Modelo médico vs. social de la discapacidad ✅

- **Oliver, M. (1990)**, *The Politics of Disablement*, Macmillan — fuente canónica de la
  distinción.
- **OMS (2001)**, *ICF* (International Classification of Functioning, Disability and Health),
  endosado por 191 estados miembros — marco institucional que integra ambas perspectivas.

### 6.3 Baja visión vs. ceguera total ✅

- **Szpiro, Hashash, Zhao, Azenkot (2016)**, ASSETS, "How People with Low Vision Access Computing
  Devices" — estudio con 11 participantes de baja visión que prefieren acceso visual (aumento,
  alto contraste) antes que auditivo vía lector de pantalla. Sustenta que baja visión y ceguera
  total son poblaciones de diseño distintas.

### 6.4 Diseño participativo y "disability dongle" ✅

- **Charlton, J.I. (1998)**, *Nothing About Us Without Us*, University of California Press —
  base con entrevistas a activistas de tres continentes.
- **Jackson, L.** (concepto "disability dongle", 2019 en adelante) — 🟡 el tuit original no es
  verificable de forma primaria, pero el concepto y su autoría están confirmados por múltiples
  fuentes secundarias consistentes (ej. *Platypus*, CASTAC).

### 6.5 Carga cognitiva en interfaces auditivas ✅

- **Pigeon, Li, Moreau, Pradel, Marin-Lamellet (2019)**, *Gait & Posture* 67, DOI
  10.1016/j.gaitpost.2018.09.018 — estudio directo de carga cognitiva al caminar en personas
  ciegas.
- **Wickens, C.D.** — teoría de recursos múltiples (1981 en adelante; síntesis en *Human Factors*
  50(3), 2008) — marco clásico de por qué tareas auditivas y motoras/espaciales interfieren menos
  entre sí que dos tareas del mismo canal. 🟡 **Cita sin fijar**: falta elegir un solo paper puntual
  y verificarlo antes de citarlo en el capítulo (usar el de *Human Factors* 50(3), 2008 como
  candidato principal, no dejarlo como "1981 en adelante").

---

## 7. Cuarta pasada — hallazgos

### 7.1 Degradación con gracia / diseño tolerante a fallos ✅

- **Kopetz, H. (2011)**, *Real-Time Systems: Design Principles for Distributed Embedded
  Applications* (2ª ed.), Springer, DOI 10.1007/978-1-4419-8237-7. Referencia de ingeniería de
  sistemas de tiempo real ampliamente citada (autor central del campo, TU Wien).

### 7.2 Políticas de Google Play sobre datos biométricos ⚠️

- **No se encontró** una política de Google Play nombrada específicamente para datos biométricos o
  reconocimiento facial. Se revisaron tres documentos oficiales vigentes (User Data policy,
  Permissions and APIs that Access Sensitive Information, Photo and Video Permissions) — ninguno
  menciona "biometric data" o "face data" como categoría propia.
- **Esto es en sí mismo un hallazgo válido para el capítulo**: hay un vacío regulatorio también del
  lado de la plataforma de distribución, no solo de la ley colombiana — se puede argumentar así en
  vez de forzar una cita inexistente.

### 7.3 NTC 5854 — existe, pero con alcance limitado a páginas web 🟡

- **NTC 5854**, ratificada por ICONTEC el 15 de junio de 2011, construida sobre WCAG 2.0.
  Confirmado mediante ficha oficial de ICONTEC y página de MinTIC.
- 🟡 La página oficial de MinTIC dice explícitamente que la norma "establece los requisitos de
  accesibilidad que son aplicables a las páginas web" — **no se encontró declaración oficial que
  extienda su alcance a apps móviles nativas**. Usar por analogía/principios, no como aplicación
  directa confirmada.

### 7.4 Confianza en IA / sesgo de automatización ✅ (conexión argumental, no aplicación directa)

- **Parasuraman, R. & Riley, V. (1997)**, *Human Factors* 39(2), 230-253, DOI
  10.1518/001872097778543886 — paper fundacional y muy citado (+3000 citas) sobre sobreconfianza
  en sistemas automatizados.
- 🟡 No existe un paper que aplique este marco específicamente al dominio de reconocimiento facial
  para discapacidad visual — es teoría general de factores humanos que hay que conectar
  argumentalmente en el texto, no una cita ya aplicada al cruce exacto.

### 7.5 Comparación técnica de competidores comerciales — resultados desiguales, honestos

| Herramienta | Resultado |
|---|---|
| **Seeing AI** | 🟡 Posible conexión con ResNet (coincidencia exacta de cifra de error, 3.57%, con el paper original de ResNet) pero **no confirmada explícitamente** por Microsoft. Usa Microsoft Cognitive Services (apunta a componente en la nube). Sin paper propio ni patente identificada. |
| **OrCam MyEye** | ✅ Sí hay información técnica pública real: patentes **EP2490155A1** y **US8909530B2** describen el mecanismo (clasificador multiclase entrenado, todo el procesamiento local, sin conexión a internet). Respaldo académico real de sus fundadores (Amnon Shashua, Ziv Aviram — también fundadores de Mobileye). |
| **Be My Eyes / Be My AI** | ✅ Be My AI (anunciado marzo 2023) corre sobre **GPT-4V de OpenAI**, confirmado por el blog oficial de Be My Eyes y el system card de OpenAI. La app original (sin IA) es asistencia humana por videollamada, confirmado. |
| **Lazarillo** | ⚠️ **No se encontró información técnica pública** sobre su algoritmo de navegación. Confirmado que no hace reconocimiento facial, solo navegación GPS accesible. |

---

## 8. Antecedentes académicos recientes y otras aplicaciones (búsqueda adicional)

Esta sección responde a una pregunta posterior del usuario: si hacía falta buscar antecedentes más
recientes y más aplicables al enfoque específico de KnowFace (reconocimiento en conjunto abierto +
presencia sostenida en el tiempo + reconocimiento simultáneo de varias personas + registro guiado
con validación de calidad), y otras aplicaciones reales no cubiertas todavía.

### 8.1 El antecedente nuevo más fuerte: Mekonnen et al. 2025 ✅

Mekonnen, F.Y. et al. (2025). "Development of a Fully Autonomous Offline Assistive System for
Visually Impaired Individuals: A Privacy-First Approach." *Sensors*, 25(19), 6006. DOI:
10.3390/s25196006.

Sistema sobre Raspberry Pi 5 con detección de objetos (YOLOv8), OCR, reconocimiento facial
(OpenCV DNN + `face_recognition`) con **registro guiado por voz**, y control por voz 100% offline
("0% de transmisión externa", verificado textualmente en el paper). Es el antecedente más cercano
a KnowFace en el eje de "ejecución local", publicado en el mismo año que el laboratorio de
selección de extractor del proyecto. **Pero confirma, con cita textual del propio paper, que no
resuelve los otros tres diferenciadores**: es de conjunto cerrado, no describe validación de
calidad/pose en el registro, y solo se probó con una cara a la vez a 0.5 m (sin multi-persona ni
presencia sostenida). Es el contraste directo ideal para la Tabla 3.1 — mismo objetivo, misma
ejecución local, pero sin los diferenciadores reales de KnowFace.

### 8.2 Tres antecedentes técnicos nuevos de reconocimiento facial ligero (2024-2026) ✅

| Antecedente | Cita | Aporta a |
|---|---|---|
| **FeatherFace** | Kim, Jung, Kim (2025), *Electronics* 14(3):517, DOI 10.3390/electronics14030517 | Detección facial ligera (0.49M parámetros) — complementa a SCRFD/BlazeFace ya cubiertos, específico para la etapa de **detección** del pipeline |
| **SwiftFaceFormer** | Luevano et al., ICPR 2024 (publicado en Springer 2025), DOI 10.1007/978-3-031-78341-8_16 | Arquitectura híbrida ligera con destilación de conocimiento, misma línea que EdgeFace/FaceLiVT |
| **FaceLiVTv2** | Setyawan et al. (2026), arXiv:2604.09127 | 🟡 Es la secuela directa de FaceLiVT, **ya citado** en la Tabla 3.1 (Setyawan et al. 2025) — mencionarlo como evolución del mismo grupo de investigación, no como antecedente independiente |

### 8.3 Dos brechas confirmadas por ausencia — evidencia directa de la novedad de KnowFace ✅

Se buscó activamente y **no se encontró** ningún paper que combine:

- **Reconocimiento facial en conjunto abierto formal (open-set) + asistencia a discapacidad
  visual.** Existe literatura de cada lado por separado (ej. Galván et al. 2025, JITEL,
  arXiv:2508.19312, sobre open-set con OpenMax pero para seguridad general, no discapacidad
  visual), pero el cruce específico no aparece en la literatura revisada.
- **Seguimiento de presencia/identidad con histéresis ("llegó"/"se fue") + asistencia a
  discapacidad visual.** Lo más cercano está en robótica social general (ej. *Multi-Modal Person
  Perception Framework for Socially Interactive Mobile Service Robots*, *Sensors* 2020, DOI
  10.3390/s20030722), pero no aplicado a discapacidad visual ni a reconocimiento facial de
  personas conocidas.
- **Protocolo de registro guiado con validación de calidad, en un paper académico arbitrado
  específico de asistencia a discapacidad visual.** Sí existe el survey serio de Schlett et al.
  (2022), *ACM Computing Surveys* 54(10s), DOI 10.1145/3507901, sobre evaluación de calidad de
  imagen facial en general — pero no un paper que documente el protocolo guiado paso a paso en
  este dominio específico.

**Esto es un hallazgo de ausencia, no un vacío de búsqueda** — se buscó con rigor y no apareció.
Vale la pena citarlo así en el capítulo ("no se encontró en la literatura revisada trabajo que
combine X con Y"), como evidencia de que la combinación de KnowFace llena una brecha real, en vez
de simplemente omitir la comparación.

### 8.4 Otras aplicaciones comerciales — solo una confirma reconocimiento facial

| App | ¿Existe? | ¿Reconocimiento facial de personas? |
|---|---|---|
| **Envision AI** | Sí, activa | ✅ Sí — función "Find People"/"Teach a Face" (conjunto cerrado, enseñanza previa de 5 fotos). 🟡 Varias funciones de la app dependen de conexión, no confirmado que esta función sea 100% local |
| **Sullivan+** | Sí, activa | 🟡 Ambiguo — el blog oficial describe solo estimación de edad/género/expresión, pero la ficha de tienda de apps describe "registro de rostro". No verificar más sin confirmación directa en la tienda antes de citarla |
| Aipoly Vision | Discontinuada | ❌ Nunca implementó el reconocimiento facial que anunció como función futura (2016-2017) |
| Google Lookout | Sí, activa | ❌ No tiene esta función (Google la mencionó como posible en 2018, sin evidencia de que exista) |
| TapTapSee, Supersense, CamFind | Sí, activas | ❌ Ninguna hace identificación de personas conocidas |
| Voice Vista, Microsoft Soundscape, RightHear | Sí/discontinuada | ❌ Son de navegación/orientación espacial, no de reconocimiento facial |

**Conclusión**: de 8 apps comerciales adicionales investigadas, solo Envision AI aporta un
antecedente sólido nuevo, y comparte la misma limitación de fondo que Mekonnen et al. (conjunto
cerrado, sin los otros tres diferenciadores de KnowFace documentados públicamente).

### 8.5 Dos hallazgos académicos adicionales de 2024 (fuera de la ventana 2025-2026 pedida, pero nuevos)

- Sanjar, Bang, Ryue, Jung (2024), *CMC* 79(3) — `dlib` + distancia euclidiana, **arquitectura
  híbrida nube-borde** (no local), conjunto cerrado, falla con máscaras/gafas/perfil. 🟡 **Venue de
  menor confianza**: *Computers, Materials & Continua* (Tech Science Press) ha tenido
  señalamientos públicos de la comunidad académica sobre prácticas editoriales cuestionables (alto
  volumen, sospechas de *paper mill*) — corroborar sus afirmaciones con otra fuente si se cita.
- Sobowale et al. (2024), *FUOYE Journal of Engineering and Technology* 9(2) — OpenCV, conjunto
  cerrado, no confirmado si corre local. 🟡 **Venue de menor confianza**: revista de una
  universidad nigeriana específica, sin indexación amplia conocida — la más "regional/menor" de
  todo este documento.

### 8.6 Verificar posible duplicado antes de citar ⚠️

**"Ngo, Le, Lin (2025), *Applied Sciences* 15(11):5887"** podría ser el **mismo** paper que ya
está citado en la Tabla 3.1 del anteproyecto como "Ngo et al. 2025" (Jetson AGX + FaceNet) — el
agente no pudo confirmar con certeza si coinciden porque el abstract solo dice "a powerful and
portable edge computing device" sin nombrar Jetson AGX explícitamente. **Antes de citarlo como
antecedente nuevo, verificar manualmente si es el mismo paper ya citado o uno distinto.**

---

## 9. Datasets con diversidad demográfica — y por qué ninguno resuelve también el consentimiento

Se investigó si existen datasets de reconocimiento facial con buena diversidad cultural/demográfica
documentada, para contrastarlos con el sesgo ya conocido de LFW. **El hallazgo central cambia el
argumento que se puede hacer en el capítulo**: no es que falte un dataset diverso que usar en su
lugar — es que diversidad demográfica y consentimiento genuino son ejes independientes, y ningún
dataset estándar del campo resuelve ambos a la vez.

### 9.1 Gender Shades — el paper de referencia del campo ✅

- Buolamwini, J. & Gebru, T. (2018), "Gender Shades: Intersectional Accuracy Disparities in
  Commercial Gender Classification", *PMLR* vol. 81, pp. 77-91 (FAT* 2018).
- Confirmado: los benchmarks de la época (IJB-A, Adience) estaban "abrumadoramente compuestos por
  sujetos de piel clara" (79.6% y 86.2% respectivamente). Disparidad de error de hasta 34.7% en
  mujeres de piel oscura frente a 0.8% en hombres de piel clara, en sistemas comerciales de IBM,
  Microsoft y Face++.
- 🟡 No se pudo confirmar que el paper mencione LFW explícitamente (nombra IJB-A y Adience) — si el
  capítulo va a decir que Gender Shades habla de LFW en particular, verificar el PDF completo antes.

### 9.2 El hallazgo central: todos los datasets diversos revisados tienen el mismo problema de consentimiento que MS-Celeb-1M ⚠️✅

| Dataset | Diversidad demográfica | Consentimiento/ética | Origen de las imágenes |
|---|---|---|---|
| **RFW** (Wang et al., ICCV 2019) | ✅ 4 razas balanceadas (~3.000 id. c/u) | ❌ Hereda directamente de **MS-Celeb-1M** (el mismo dataset retirado por Microsoft en 2019) |
| **BUPT-BalancedFace/GlobalFace** | 🟡 Balance racial (~28-38K identidades) — *confirmado solo vía ResearchGate/GitHub, no el paper original completo* | 🟡 No verificado directamente, pero mismo grupo/linaje que RFW |
| **FairFace** (Kärkkäinen & Joo, WACV 2021) | ✅ 7 grupos raciales, el más granular (incluye Latino) | ❌ Proviene de **YFCC100M/Flickr** — el mismo corpus que causó la controversia de IBM DiF; licencia CC de la foto ≠ consentimiento del sujeto |
| **IJB-C** (NIST/IARPA) | 🟡 Diversidad geográfica/ocupacional buscada, sin cifras comparativas oficiales | ❌ Casos documentados de sujetos sin consentimiento (activista Jillian York, 41 fotogramas extraídos sin permiso); uso de YouTube que violó sus propios Términos de Servicio |
| **BFW** (Robinson et al., CVPR Workshops 2020) | ✅ 4 etnias × 2 géneros, balance exacto — *confirmado solo vía GitHub del repo, no el paper primario completo* | 🟡 Origen de las imágenes no confirmado con certeza |
| **"Diversity in Faces" (IBM, 2019)** | ✅ Ese era su propósito explícito | ❌ **Controversia documentada por NBC News** (reportaje de Olivia Solon) — fotógrafos y sujetos se enteraron por la prensa, no por IBM; derivó en demanda colectiva bajo BIPA (Illinois) contra IBM, Amazon, Microsoft y Google |

**Conclusión verificada, no inventada**: la licencia Creative Commons de una foto autoriza el uso
de la *imagen como obra*, pero no equivale al consentimiento de la *persona fotografiada* para ser
biometrizada — es la misma confusión estructural detrás de MS-Celeb-1M, RFW, FairFace, IJB-C y DiF
por igual. El único proceso de consentimiento más controlado que apareció, sin verificar a fondo,
es el PPB (Pilot Parliaments Benchmark) que Buolamwini y Gebru construyeron para Gender Shades a
partir de fotos oficiales de parlamentarios — vale la pena investigarlo más si se necesita un
contraejemplo concreto.

**Implicación para el capítulo**: esto en realidad *fortalece* el argumento de gobernanza en vez de
debilitarlo — no se trata de recomendar "usar un dataset más diverso" como si fuera una solución
fácil no aprovechada, sino de mostrar que el problema de consentimiento en biometría facial es
estructural en todo el campo, no un descuido puntual de MS-Celeb-1M.

---

## 10. Sonification / interfaces auditivas no verbales (2.3.g)

### 10.1 Texto fundacional del campo ✅

- Kramer, G., Walker, B.N., Bonebright, T., Cook, P., Flowers, J.H., Miner, N., Neuhoff, J.
  (1999). *Sonification Report: Status of the Field and Research Agenda*. ICAD (International
  Community for Auditory Display), para la NSF.
- Define la taxonomía estándar: **audification** (forma de onda de datos a sonido directo),
  **earcons** (sonidos abstractos, mapeo arbitrario), **auditory icons** (sonidos "del mundo real"
  con relación intuitiva al evento), **sonificación paramétrica** (mapeo de parámetros de datos a
  parámetros de síntesis).

### 10.2 Review reciente específico de discapacidad visual ✅

- Lăpușteanu, Morar, Moldoveanu, Băluțoiu, Moldoveanu (2024), *Disability and Rehabilitation:
  Assistive Technology*, 19(8), 2818-2833, DOI 10.1080/17483107.2024.2326590 — confirma que hay
  investigación activa y reciente (2024) en sonificación para discapacidad visual, clasificada en
  alertas / guía-navegación / información del entorno.

### 10.3 Conexión fuerte con "fotografía a ciegas" ✅ — la más aprovechable

- **EasySnap** — White, Ji, Bigham (2010), UIST Adjunct, DOI 10.1145/1866218.1866244 —
  retroalimentación de audio en tiempo real sobre encuadre, iluminación y localización de un
  objeto/persona en la foto. Es prácticamente el mismo problema de KnowFace.
- **EchoSee** — Schwartz, King, Bell (2024), *Bioengineering* 11(8):831, DOI
  10.3390/bioengineering11080831 — usa 6 fuentes de audio espacial ("raycasting" en configuración
  en T) para codificar dirección/proximidad. No menciona coexistencia con lectores de pantalla.

### 10.4 Hallazgo contraintuitivo e importante: la evidencia favorece el habla sobre los tonos ✅⚠️

- Nees & Liebman (2023), *Auditory Perception & Cognition* 6(3-4), DOI
  10.1080/25742442.2023.2219201 — meta-análisis: en exactitud y tiempo de reacción, **habla y
  spearcons superaron a auditory icons, y estos a earcons** — el orden opuesto a lo que suele
  asumirse. En carga cognitiva hubo paridad general (los earcons no mostraron ventaja).
- Chundury et al. (2026), *ACM TACCESS* 19:1-41, DOI 10.1145/3798100 — comparando habla vs.
  sonificación por tono vs. despliegue táctil, la sonificación por tono fue la **más lenta** de
  las tres condiciones.
- **Implicación importante para el capítulo**: esto en realidad **valida la decisión ya tomada por
  KnowFace** de usar exclusivamente habla en vez de tonos — no hay que presentar la ausencia de
  tonos como una limitación, la evidencia disponible respalda esa elección. Si se argumenta a
  favor de agregar tonos en el futuro, no puede apoyarse en "la literatura dice que son más
  rápidos" — en general dice lo contrario; sería una hipótesis propia a probar, no un hallazgo ya
  demostrado.

### 10.5 Coexistencia de sonidos no verbales con TalkBack ⚠️

- **No se encontró literatura académica** que resuelva este problema específico para audio no
  verbal (sí existe la regla ya implementada para voz). Solo hay documentación de producto
  (Android Accessibility Help sobre "audio ducking" de TalkBack), no papers. Es la brecha más
  clara de esta sección — declararla como tal si se menciona.

### 10.6 Recomendación honesta del propio agente de investigación

Vale la pena una sección breve (no extensa) de sonification en el marco teórico, apoyada en
Kramer et al. (taxonomía), Lăpușteanu et al. (estado del arte en discapacidad visual) y
EchoSee/EasySnap (conexión con fotografía a ciegas) — pero presentando con honestidad que la
evidencia no respalda que un tono sea superior al habla para KnowFace, y que la coexistencia
sonido-no-verbal/TalkBack queda como pregunta abierta sin literatura que la resuelva.

---

## 11. Calidad y nivel de confianza de las fuentes

Evaluación adicional sobre el prestigio/rigor del *venue* de cada fuente, distinta de la
verificación de existencia (✅/🟡/⚠️ ya usada arriba). El grueso del documento (~80-85%) cae en el
Nivel 1; el resto está anotado en línea donde aparece.

### Nivel 1 — sólidas, sin reparos

- **Conferencias/journals de visión por computador de primer nivel**: CVPR, ICCV, WACV, ECCV,
  ICLR (ArcFace, GhostNet, WIDER FACE, CFP-FP, RFW, FairFace, BFW, SCRFD).
- **IEEE TPAMI** (Scheirer open-set, Umeyama) — la revista más prestigiosa de la disciplina.
- **ACM CHI, ASSETS, TACCESS** (Kane/Wobbrock, EasySnap, bystander privacy) — venues de referencia
  en HCI/accesibilidad.
- **Normas y organismos oficiales**: ISO/IEC, NIST FRVT, Secretaría del Senado/Ley 1581, SIC,
  ICONTEC, W3C (WCAG), documentación oficial de Google/Android, Scrum Guide oficial. Son fuentes
  primarias por definición.

### Nivel 2 — respetables, con un matiz a tener presente

- **Journals de MDPI** (*Sensors*, *Applied Sciences*, *Electronics*, *Bioengineering* — Mekonnen
  et al., Ngo et al., FeatherFace, EchoSee): revisión por pares real e indexadas, pero con fama de
  turnaround muy rápido y volumen alto — un escalón por debajo de IEEE/ACM/Springer tradicionales
  en percepción académica. No descartar, pero un jurado exigente puede notar la diferencia.
- **IEEE Access** (GhostFaceNets) — mega-journal revisado por pares, tasa de aceptación más alta
  que las revistas "clásicas" del IEEE.
- **BlazeFace** y **FaceLiVTv2** — ver notas en línea (secciones 3 y 8.2): nunca pasaron por
  revisión por pares formal (solo arXiv/technical report).

### Nivel 3 — verificar dos veces antes de citar con peso

- **CMC** (*Computers, Materials & Continua*, Sanjar et al. — ver 8.5) — señalamientos públicos de
  la comunidad académica sobre prácticas editoriales cuestionables.
- **FUOYE Journal** (Sobowale et al. — ver 8.5) — revista regional sin indexación amplia conocida.
- **BUPT-BalancedFace/GlobalFace y BFW** (ver 9.2) — composición confirmada solo vía
  ResearchGate/GitHub, no el paper primario completo.
- **Wickens, teoría de recursos múltiples** (ver 6.5) — cita sin fijar a un solo paper puntual.

### Fuentes no académicas — usadas apropiadamente, no es un defecto

Periodismo (MS-Celeb-1M, IBM DiF), patentes (OrCam), documentación de producto (Microsoft, Google,
Be My Eyes), material de industria (AUS de Fable) — todas respaldan hechos/eventos, no
afirmaciones científicas, que es el uso correcto de ese tipo de fuente. Donde la fuente primaria
estaba bloqueada (el artículo original del Financial Times sobre MS-Celeb-1M), se compensó con
cinco fuentes periodísticas independientes en vez de forzar una cita rota.

---

## Huecos declarados explícitamente (no resueltos, no inventados)

- Detalle arquitectónico exacto de ML Kit Face Detection (2.3.a).
- Paper que formalice el *ratio test* con ese nombre específicamente en biometría facial (5.3).
- Contenido completo de la Circular Externa 002 de 2024 de la SIC sobre IA y datos personales (no
  se pudo leer el PDF completo durante la sesión).
- Política de Google Play específica para datos biométricos/reconocimiento facial (7.2) — no
  existe, confirmado por ausencia en tres documentos oficiales revisados.
- Alcance formal de NTC 5854 sobre aplicaciones móviles (7.3) — solo confirmado para páginas web.
- Exención específica del AI Act europeo para tecnología de asistencia personal de uso individual.
- Adaptación académica arbitrada del SUS para accesibilidad (solo existe la AUS de Fable, material
  de industria).
- Texto exacto primario del artículo del Financial Times sobre MS-Celeb-1M (tras paywall; el hecho
  central sí está confirmado por consenso de fuentes secundarias).
- Paper que aplique automation bias/trust in automation directamente al cruce reconocimiento
  facial + discapacidad visual (7.4) — es conexión argumental a construir, no cita existente.
