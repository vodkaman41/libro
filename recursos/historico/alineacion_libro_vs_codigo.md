---
title: Alineación entre lo construido y el libro
subtítulo: Puente entre el anteproyecto (feb-2026), la tabla de contenido propuesta y el estado real del código al 2026-09-06
---

# Alineación entre lo construido y el libro

## Cómo usar este documento

Esto no es un capítulo del libro ni un borrador de prosa, y no reescribe ni reinterpreta lo que ya
está redactado en el anteproyecto o en el manual de estilo — eso es criterio tuyo, no mío. Mi único
insumo aquí es **el proyecto de código**: qué se construyó, qué clases y decisiones existen hoy,
qué cambió sobre la marcha, y qué se te puede haber olvidado documentar. La tabla de contenido
solo se usa como estructura para organizar esos hechos por capítulo — no para sugerir cómo
redactarlos.

Por cada capítulo con contenido técnico (3 y 4, sobre todo) te doy: qué existe en el código que
sea material crudo para esa sección, con nombres de clase y valores reales. Al final hay una
sección de **discrepancias** — sitios donde tu propia documentación anterior (el README, comentarios
de código) ya no coincide con lo que hay hoy, que es exactamente el tipo de cosas que dijiste haber
olvidado.

---

## 0. Resumen ejecutivo

El objetivo general del anteproyecto — reconocimiento facial on-device, sin internet, con
retroalimentación de audio, diferenciando registrados/no registrados — **está construido y
funciona de punta a punta**. Lo que cambió no es el objetivo sino la profundidad de ingeniería
para sostenerlo: el anteproyecto imaginaba un pipeline lineal simple; lo que existe hoy es un
pipeline con 9 etapas encadenadas, cada una con su propia clase, sus propios tests unitarios y
parámetros calibrables desde la app.

Tres cosas requieren tu atención antes de escribir el Capítulo 3-4:

- **El sistema de retroalimentación de voz descrito en tu propio README ya no existe.** El README
  committeado describe una arquitectura elaborada (`FeedbackManager`, cola de prioridades,
  `ArbitroAudio`, `MotorTonos`, `VibradorAlerta`, escalera de degradación) que fue reemplazada por
  un diseño mucho más simple. Ver [§3.3](#33-módulo-de-retroalimentación-auditiva) — es el hallazgo
  más importante de esta revisión.
- **Hay documentos de diseño referenciados en el código que no están en el repositorio**
  (`ingenieria/02-diseño.md`, `ingenieria/02-diseño-fase-b.md`, `ingenieria/03-plan.md`). Si existen
  en otro lado, recupéralos — contienen exactamente el tipo de justificación de decisiones técnicas
  que el Capítulo 3 necesita. Ver [§5](#5-documentos-perdidos-o-nunca-commiteados).
- **Hay trabajo terminado y sin commitear ahora mismo** (28 archivos) que ya es parte de "lo
  construido": fusión de embeddings también en reconocimiento (no solo en registro), un chequeo de
  margen anti-ambigüedad en la verificación de identidad, instrumentación de latencia en cada etapa
  del pipeline, y una configuración rediseñada con dos presets independientes. Ver
  [§3.2](#32-módulo-de-detección-facial) y [§6](#6-trabajo-reciente-sin-commitear-2026-09-06).

---

## 1. Objetivos del anteproyecto vs. estado real

| Objetivo específico (anteproyecto) | Estado | Evidencia en código |
|---|---|---|
| 1. Definir requerimientos funcionales/no funcionales a partir de literatura | Hecho, pero **sin documento de requerimientos independiente** — están implícitos en el diseño | No hay `requerimientos.md`; se infieren de `ConfiguracionProducto` + `ParametrosCalibracion` |
| 2. Diseñar el aplicativo (backlog, diagrama conceptual, almacenamiento, actualización BD) | Hecho parcialmente documentado | `docs/diagramas/pipeline_reconocimiento.drawio` existe; backlog formal no existe, solo historial de commits (ver [§4](#4-línea-de-tiempo-de-desarrollo-para-reconstruir-el-backlog)) |
| 3. Implementar identificación + registro de nuevos rostros | **Hecho y en producción** | Pipeline completo de Registro y Reconocimiento, Room, 4 pantallas |
| 4. Pruebas funcionales/no funcionales (precisión, usabilidad) | **Parcialmente hecho** | Tests unitarios completos por módulo; `PrecisionTest`/`RendimientoTest` instrumentados existen pero **no ejecutados en dispositivo real con dataset LFW**; pruebas con usuarios reales: no hechas |

La pregunta de ingeniería del anteproyecto ("¿cómo desarrollar un aplicativo móvil que funcione
sin conexión a INTERNET...?") sigue siendo la pregunta correcta — no cambió. Lo que sí cambió es
que la respuesta ganó una segunda dimensión que el anteproyecto no anticipaba explícitamente: la
app no solo identifica, sino que **sostiene una noción de presencia en el tiempo** (`PresenciaManager`)
y **degrada su comportamiento con gracia** cuando la voz, el detector o el matching fallan — esto
vale la pena mencionarlo en la Solución propuesta del Capítulo 1 como refinamiento del alcance
original, no como desviación.

---

## 2. Hechos del código con peso en el Capítulo 1

No te digo cómo escribir la introducción, el planteamiento ni la solución propuesta — eso ya está
en el anteproyecto y es tu criterio. Esto es solo lo que el código dice hoy y que puede no coincidir
con lo que se prometió o se supuso en su momento; decide tú si le cambia algo a esa narrativa.

- **El sistema no anuncia solo "hay/no hay rostro conocido"**: `PresenciaManager` sostiene un
  estado de presencia por persona en el tiempo (streak de confirmación, ventana de gracia antes de
  declarar salida, re-verificación periódica) y `ReconocimientoState` permite varias personas
  reconocidas simultáneas en pantalla, no una sola. Si el planteamiento original hablaba de
  detección puntual, el alcance real construido es más amplio que eso.
- **Hardware de referencia fijado explícitamente en el código**: `RendimientoTest` fija
  Helio G85 / Snapdragon 680 como gama objetivo para los umbrales de latencia
  (`UMBRAL_PIPELINE_TOTAL_MS = 500L`, entre otros). Esos umbrales son de diseño, no medidos — no
  hay corrida registrada de `RendimientoTest` en ese hardware (ver §4.2).
- **La independencia de internet está reflejada en las dependencias, no solo en el discurso**:
  `build.gradle.kts` no declara ningún SDK de red ni de nube — todo el stack (TFLite, MLKit,
  OpenCV, CameraX, Room) corre local. El único permiso runtime que pide la app es cámara y
  micrófono (`MainActivity`), no hay permiso de `INTERNET` en el manifest.
- **Hay al menos una sesión real en dispositivo capturada por el modo diagnóstico**
  (`datos/reconocimiento_1788133267305_23567e64/`, 65 imágenes crudas/alineadas) — evidencia de que
  el pipeline sí se ejecutó fuera del entorno de desarrollo, aunque a esa carpeta le falta el
  archivo de métricas que la acompañaría.
- **El `AndroidManifest.xml` no declara `INTERNET`** — no es solo que no se usen SDKs de nube
  (eso ya se ve en `build.gradle.kts`); el sistema operativo le impediría a la app cualquier
  intento de red aunque quisiera, porque el permiso ni siquiera está pedido. Es evidencia dura del
  "sin conexión a INTERNET" del anteproyecto, no solo una afirmación de diseño.
- **La app exige cámara trasera, no frontal** (`uses-feature android.hardware.camera.front
  required="false"`, con el comentario propio "la trasera es suficiente" en el manifest). Conecta
  directo con el reto de "fotografía a ciegas" que ya describe el planteamiento del problema: el
  usuario apunta el teléfono hacia adelante sin poder verlo en pantalla para encuadrar una selfie.
- **Permiso `VIBRATE` declarado pero muerto en el código.** El manifest lo pide con un comentario
  que dice literalmente que es para el "Nivel 4 de la escalera de degradación" de voz — el mismo
  sistema elaborado (`VibradorAlerta`, etc.) que §3.3 ya establece que no existe en el código
  actual. No hay ni una sola referencia a `Vibrator` en ningún `.kt` del proyecto: es un permiso
  que la app pide al usuario sin usarlo para nada. Antes de escribir sobre la accesibilidad del
  sistema, decide si se limpia el permiso o se implementa de verdad el respaldo háptico — es
  justamente el escenario más crítico para un usuario ciego (voz y TalkBack fallando a la vez).
- **El objetivo específico 3 del anteproyecto** ("registro de nuevos rostros en el banco de
  datos") suena, tal como está redactado, a una actualización simple de una tabla. Lo construido
  es un protocolo de captura completo: 10 capturas por defecto, cada una pasando por gates de
  pose/estabilidad/calidad antes de contar, fusionadas al final descartando outliers por
  mediana+3×MAD (ver §3.2) — no "se guarda una foto". Si la Solución propuesta del Capítulo 1 va a
  adelantar el alcance, vale la pena que refleje ese volumen real de ingeniería.

---

## 2-bis. Hechos del código con peso en el Capítulo 2 (Marco teórico)

Igual que en §2: no te digo cómo redactar el marco teórico, solo qué contraparte concreta tiene
cada sub-tema (2.3 a-h de la tabla de contenido) en el código real, para que cada concepto
"aterrice" en la decisión propia como pide el manual de estilo, y para que no se cite algo que el
código en realidad no usa.

**a. Reconocimiento facial e identificación en conjunto abierto** — no es solo teoría citada, está
implementado literalmente así: `IdentityMatcher.findClosest()` + `verify()` con umbral de distancia
coseno, y (trabajo sin commitear) un chequeo de margen contra el segundo candidato más cercano
(`segundaDistanciaMasCercana()`, `MARGEN_MINIMO_IDENTIFICACION = 0.10`). Es tu propio ejemplo para
cerrar la subsección apuntando al diseño en vez de a una cita genérica.

**b. Métricas y datasets** — `PrecisionTest` ya calcula FAR/FRR/HTER exactamente como se define en
la literatura, sobre pares reales de LFW (semilla fija 42, tope de 3 pares genuinos por persona,
tope de 500 pares impostores). Es la instanciación concreta de TAR/FAR que cita el anteproyecto en
6.1.1. Pero: no se ha corrido con umbral calibrado (sigue en placeholder `0.8410f`) — puedes
explicar la métrica con propiedad aquí, aunque en el Capítulo 4 todavía no haya números reales que
reportar.

**c. Métodos de extracción de embeddings** — MobileFaceNet vía TFLite, salida 512-D, normalizada
L2. Dos detalles finos, verificados en `TensorPreprocessing.kt` y `EmbeddingExtractor.kt`:
- El preprocesamiento usa **orden de canal BGR explícito** (`Color.blue`, `Color.green`,
  `Color.red`, en ese orden), no RGB — coincide con la convención de entrenamiento típica de
  modelos derivados de Caffe/OpenCV. Normalización `(x-127.5)/128`, rango aprox. [-1, 1].
- Hay un intento de **GPU delegate con fallback silencioso a CPU** (`try { GpuDelegate() } catch`).
  **No hay uso de NNAPI** en ningún punto del código, pese a que el anteproyecto (§6.2, cita [28])
  menciona la Neural Networks API como mecanismo de aceleración del "ecosistema". Si el marco
  teórico va a citar NNAPI como parte de la arquitectura usada, o se agrega de verdad, o se corrige
  la afirmación para no prometer algo que el código no hace hoy.
- Hilos de inferencia configurables (`HILOS_INFERENCIA_TFLITE`, hoy 4, antes 2).

**d. Métodos de detección facial** — ML Kit `FaceDetector`, no Haar Cascade ni una CNN propia (a
diferencia de varios antecedentes del propio anteproyecto que sí usan Haar+LBPH). Configurado con
`LANDMARK_MODE_ALL` + `CLASSIFICATION_MODE_ALL` (necesario para las probabilidades de ojo abierto
que usa `PoseFilter`) y `enableTracking()` nativo de MLKit, que la app complementa con lógica
propia (`FaceTracker`, `EstabilidadGate`) en vez de reemplazarlo por completo. Extrae exactamente 5
landmarks (ojo izq., ojo der., base de nariz, boca izq., boca der.) de todos los que ofrece MLKit,
porque son los que necesita la alineación. Incluye corrección manual de rotación de bounding
box/landmarks para 0°/90°/180°/270° (`FaceDetector.corregirLandmark`) — necesaria porque la cámara
entrega los frames en la orientación del sensor, no en la orientación visual de pantalla.

**e. Alineación facial y preprocesamiento** — plantilla ArcFace estándar de 5 puntos en espacio
112×112 con coordenadas fijas en el código (`FaceAligner.TEMPLATE`), y una transformación de
**similitud** (`Calib3d.estimateAffinePartial2D` — rotación + escala + traslación), no una afín
completa ni una homografía. Recorte con 30% de margen alrededor del bounding box antes de alinear
(`MARGEN_RECORTE`); si algún landmark cae fuera de ese recorte, se descarta el frame en vez de
forzar una alineación mala — mismo criterio de "nunca sustituir por un recorte sin alinear" que usa
`PrecisionTest`.

**f. Retroalimentación de audio y accesibilidad** — ya cubierto en profundidad en §3.3; el punto a
recordar aquí es que la regla real de convivencia con TalkBack es binaria (habla la app **o** habla
TalkBack, nunca los dos a la vez), no una "escalera de degradación" combinando varios canales como
sugiere documentación anterior.

**g. Metodología SCRUM** — el que más conviene revisar antes de escribir. **No hay ningún artefacto
Scrum real en el repositorio**: no hay product backlog, sprint backlog, ni sprints con fechas
delimitadas. Lo único trazable es el historial de commits (agrupado en §4-bis). Si el capítulo va a
presentar Scrum como el marco de trabajo efectivamente seguido, hay que decidir: ¿se reconstruye
retroactivamente un backlog a partir de los commits (honesto y factible), o se reconoce
explícitamente que el proceso real fue más informal que un Scrum canónico? El manual de estilo
premia esa honestidad tanto en metodología como en código.

**h. Desarrollo en Android** — cifras reales para citar, tomadas de `build.gradle.kts`:
`compileSdk`/`targetSdk` 35, `minSdk 27` — justificado con un comentario explícito en el propio
archivo porque es el mínimo que soporta el GPU delegate de TFLite, no una elección arbitraria;
filtro de ABI a solo `arm64-v8a` (bajó el APK de ~226MB a ~80MB al excluir binarios nativos de
OpenCV/TFLite para arquitecturas que no existen en teléfonos reales modernos); AGP 8.7.0 / Kotlin
2.0.21; ViewBinding, Navigation Component, Room+KTX, CameraX. `BuildConfig.DEBUG` se usa como gate
explícito del modo diagnóstico para que nunca quede alcanzable en un build de release — una
decisión de arquitectura Android específica, no solo de dominio.

---

## 3. Capítulo 3 — Diseño e implementación

Este es el capítulo donde el código aporta más material nuevo respecto al anteproyecto. Se
organiza igual que la tabla de contenido propuesta.

### 3.1. Diagrama conceptual y estructura de datos

- **Diagrama conceptual**: ya existe un borrador en `docs/diagramas/pipeline_reconocimiento.drawio`
  (con su `.svg` y `.png` exportados, 2026-08-31) — cubre detección, inferencia, TTS y el "motor de
  presencia" con histéresis. Revísalo contra el pipeline real antes de usarlo como Fig. 3.x: la
  fusión de embeddings en reconocimiento y el chequeo de margen (ver §3.2) son de después de esa
  fecha y probablemente no están dibujados todavía.
- **Estructura de datos (Room)** — cuatro tablas, cada una con una decisión de diseño explícita:

  | Tabla | Clave del diseño |
  |---|---|
  | `personas` | Índice único de `nombre` **case-insensitive** (`COLLATE NOCASE`); borrado lógico vía `activo=false` en vez de `DELETE` — permite conservar historial de `log` sin romper integridad referencial |
  | `log` | Una fila por decisión de identidad (Known/Unknown). FK a `personas` con `ON DELETE SET NULL` — si se borra a alguien, el histórico de reconocimientos no se pierde, solo pierde el nombre asociado. Guarda `yaw/pitch/roll`, `distancia`, `umbralUsado`, `latenciaMs` y `configVersion` por fila — pensado explícitamente para poder recalcular FAR/FRR después con distintos umbrales sin repetir la captura |
  | `log_rechazos` | Una fila por frame descartado *antes* de llegar al modelo (pose/calidad/conteo) — separa "el modelo se equivocó" de "nunca llegó al modelo", justo el tipo de distinción causal que el manual de estilo pide en la sección de Pruebas |
  | `configuraciones` | Clave-valor, sembrada con defaults en el primer arranque; claves nuevas se autocompletan en instalaciones existentes |

  Esta tabla ya es, casi literalmente, la "ficha de parámetros" que el manual de estilo recomienda
  para Implementación — solo hace falta prosa alrededor.

- **Diagrama de navegación**: 4 pantallas (Reconocimiento, Registro, Gestión, Configuración) más
  dos pantallas de detalle (`PersonaDetalleFragment`, `EditarNombreFragment`), navegadas por
  `BottomNavigationView` + gestos de swipe. Vale la pena documentar la lógica de gestos como parte
  del diseño de navegación, no como detalle menor: swipe de **un dedo** solo se habilita si TalkBack
  (`isTouchExplorationEnabled`) está apagado, para no competir con la exploración táctil; swipe de
  **dos dedos** queda siempre activo. Es una decisión de accesibilidad con impacto directo en
  navegación, documentada en `MainActivity.procesarSwipesNavegacion()`.

### 3.2. Módulo de detección facial (el núcleo técnico del libro)

El pipeline real tiene más etapas que un "detectar → comparar → decidir" genérico. Tabla lista
para convertir en prosa (patrón: afirmación → desarrollo → justificación con trade-off, Sección 4
del manual de estilo):

| # | Etapa | Clase | Qué decide y por qué |
|---|---|---|---|
| 1 | Detección | `FaceDetector` (MLKit) | Descarta detecciones sin los 5 landmarks completos — único filtro anti-falso-positivo en esta etapa |
| 2 | Tracking físico | `FaceTracker` (dentro de `FrameSource`) | Clasifica cada rostro por `trackingId` de MLKit en `New` (tras N frames de confirmación), `Revisit` o `Lost` |
| 3 | Control de conteo | inline en `RegistroViewModel` | Solo en Registro: exige exactamente 1 rostro en pantalla |
| 4 | Filtro de pose | `PoseFilter` | `|yaw|<30°, |pitch|<20°, |roll|<25°`, ambos ojos con probabilidad ≥0.4 — todo configurable vía `ParametrosCalibracion` |
| 5 | Estabilidad temporal | `EstabilidadGate` (solo Registro) | Exige ≥5 frames con desplazamiento de landmarks <12px antes de aceptar una captura — evita capturar mientras el tracker todavía "atrapa" el rostro |
| 6 | Calidad de imagen | `CalidadImagen` | Rechaza por brillo, varianza de luma o nitidez (varianza del Laplaciano) bajo mínimo |
| 7 | Alineación | `FaceAligner` (OpenCV) | Transformación afín a 5 landmarks canónicos ArcFace, recorte 112×112 |
| 8 | Embedding | `EmbeddingExtractor` (TFLite MobileFaceNet) | `(x-127.5)/128` → inferencia → normalización L2 → vector 512-D |
| 9 | Fusión multi-muestra | `FusionEmbeddings` | Mediana + 3×MAD de la distancia al centroide para descartar outliers; exige que sobrevivan ≥60% de las muestras o descarta la fusión completa |
| 10 | Match + verificación | `IdentityMatcher` + `verify()` | Distancia coseno al más cercano; `Known` si `distancia ≤ umbral` **y** el segundo candidato más cercano se separa por ≥10% relativo (ver hallazgo abajo) |
| 11 | Presencia | `PresenciaManager` | Streak de confirmación por `personaId`, "identidad pegajosa" (una vez confirmado un `trackingId` como una persona, lecturas discordantes se ignoran y se loguean como advertencia), ventana de gracia antes de declarar salida |

**Hallazgo con valor narrativo directo para el libro** (encaja con la Sección 9.1 del manual de
estilo — "honestidad técnica como fortaleza"): el propio test unitario `IdentityMatcherTest`
documentaba explícitamente, como comentario, que el sistema *no* tenía protección contra un empate
casi perfecto entre dos identidades distintas, y que corregirlo quedaba fuera de esa fase. El
trabajo sin commitear de 2026-09-06 corrige exactamente eso: `IdentityMatcher.segundaDistanciaMasCercana()`
+ el parámetro `MARGEN_MINIMO_IDENTIFICACION = 0.10f` en `verify()`. Es un ejemplo perfecto de "se
declaró la limitación cuando ocurrió, y se resolvió después" — cítalo así en vez de omitirlo.

**Fusión de embeddings ya no es exclusiva de Registro.** El anteproyecto y el diseño original
fusionaban varias capturas solo al registrar a alguien. El trabajo reciente agrega un buffer
circular de embeddings (`TAMANO_BUFFER_EMBEDDINGS_RECONOCIMIENTO = 4`) también durante
reconocimiento, fusionando las últimas 4 lecturas del mismo `trackingId` antes de hacer el match —
un refinamiento de precisión que vale su propio párrafo en Implementación, con la justificación de
que una sola lectura instantánea es más ruidosa que un promedio robusto de las últimas.

**Instrumentación de latencia por etapa** — cada etapa ahora mide su propio tiempo
(`tiempoDeteccionMlkitMs`, `tiempoDecodeBitmapMs`, `tiempoLumaMs`, `tiempoLaplacianoMs`,
`tiempoAlineacionMs`, `tiempoPreprocesoMs`, `tiempoInferenciaMs`, `duracionMs` del match) y lo
vuelca al modo diagnóstico. Esto es, literalmente, la instrumentación que el Capítulo 4 necesita
para el desglose de latencia por etapa — ya no hay que construirla, solo ejecutar el modo
diagnóstico y leer los datos.

### 3.3. Módulo de retroalimentación auditiva

**Esta es la sección con más brecha entre documentación previa y realidad — léela con cuidado.**

El README committeado (y probablemente tu propia memoria del proyecto) describe un sistema
elaborado: `FeedbackManager` centralizado con cola de prioridades, `ArbitroAudio` para no hablar
mientras el micrófono escucha, `MotorTonos` para tonos de progreso, `VibradorAlerta` como
respaldo, `MonitorAccesibilidad`, y guiones por pantalla (`GuionVision`, `GuionRegistro`,
`GuionNombre`). **Ninguna de esas clases existe en el código actual.** Lo que sí existe, y es lo
que debe describirse en el libro:

| Clase real | Rol |
|---|---|
| `TextoLocucion` (`domain/feedback`) | Tipo sellado (`Recurso`/`Literal`/`Compuesto`) — representa *qué decir* sin saber cómo se dice ni de dónde sale el string |
| `TextoEstado` (`domain/feedback`) | Funciones puras: `RegistroState` → `TextoLocucion`, o mapa de presencia → `TextoLocucion` (arma "Se reconoce a María y Juan" + "hay 2 personas no registradas") |
| `ResolvedorTexto` (`infrastructure/voz`) | Convierte `TextoLocucion` en `String` real usando `context.getString()` |
| `AnunciadorTexto` (`infrastructure/voz`) | Deduplica: solo llama al motor de voz si el texto cambió respecto al último anuncio (`anunciarSiCambia`) |
| `AndroidMotorVoz` (`infrastructure/voz`) | Envoltorio sobre `android.speech.tts.TextToSpeech`, con cascada de idioma (es-CO → es-ES → es → sistema) y **regla central de convivencia con TalkBack**: si `AccessibilityManager.isTouchExplorationEnabled` es verdadero, la app **no habla por su cuenta** — cede el control total a TalkBack |
| `TransicionRegistroGate` (`domain`) | Histéresis de 550ms antes de comprometerse a anunciar un nuevo estado de Registro — evita "parpadeo" de anuncios cuando el estado cambia y vuelve rápido |
| `AndroidReconocedorVoz` | Dictado de nombre por voz, con respaldo de escritura manual si falla |

La historia real, y la que vale la pena contar en el libro, es de **simplificación deliberada**:
el commit `626cf8c` ("Reducir el feedback auditivo a solo el anuncio de panel al cambiar de
pestaña") abandonó explícitamente un diseño más complejo a favor de uno más simple y confiable; el
commit `33f0824` ("Añadir feedback de voz con TalkBack y limpiar código muerto") agregó la
convivencia con TalkBack y — aparentemente — terminó de retirar las clases que el README todavía
describe. Esto **no es una falla que ocultar**: es exactamente el tipo de decisión de ingeniería
con trade-off reconocido (sacrificar granularidad de prioridades por reducir superficie de bugs de
concurrencia de audio) que el manual de estilo pide como patrón de Implementación. Antes de
escribir esta sección, decide con qué commit te quedas como "estado final" y actualiza el README
para que deje de describir el sistema viejo.

### 3.4. Módulo de gestión de personas

- `GestionFragment` + `GestionViewModel` + `PersonaAdapter` — lista de personas activas.
- `PersonaDetalleFragment` + `PersonaDetalleViewModel` — ver/editar/eliminar una persona, con
  `ConfirmacionSalida` si hay cambios sin guardar (interfaz compartida con Registro).
- `EditarNombreFragment` (unificado con el flujo de captura de nombre de Registro desde el commit
  `1d2c444`) — reutiliza el mismo componente de dictado de voz + respaldo de escritura para
  renombrar y para registrar, evitando dos implementaciones del mismo flujo.
- Persistencia vía `GestionRepository` / `RoomIdentityStore` sobre `PersonaDao`.

### 3.5. Módulo de configuración

Reescrito por completo respecto a la versión inicial (commit `51b6eb2`, "Simplificar Configuración
con selectores por diálogo") y **de nuevo** en el trabajo sin commitear de hoy. La versión que
debe documentarse en el libro es la actual, no la de diálogo único:

- Se eliminó `dialog_config_rigurosidad_personalizada.xml` y el modelo de un solo enum `Preset`.
- Se reemplazó por **dos ejes de preset independientes**, cada uno con su propia justificación
  conceptual:
  - **`PresetRendimiento`** (Ahorro / Equilibrado / Alto) — agrupa parámetros cuyo eje es
    consumo/velocidad de hardware: intervalo de reverificación, duración de ráfaga, hilos TFLite,
    modo de detección MLKit (`FAST` vs `ACCURATE`).
  - **`Rigurosidad`** reutilizada como "Adaptación a la persona y el entorno" (Leve / Moderada /
    Estricta) — agrupa parámetros cuyo eje es tolerancia ante condiciones difíciles: fracción
    mínima de rostro, brillo/varianza/nitidez mínimos, grace period de tracking, frames para
    confirmar detección, streak de presencia, ventana de salida.
- Cada eje se puede "detectar" automáticamente comparando los valores actuales contra las
  tablas de preset (`detectarPresetRendimiento`, `detectarPresetAdaptacion`) — si el usuario ajustó
  algo manualmente en el modo avanzado, el selector de preset deja de marcar ninguna opción, en vez
  de mentir mostrando un preset que ya no corresponde.

Esta separación de dos ejes (rendimiento vs. adaptación) es una decisión de diseño con nombre
propio que vale la pena justificar explícitamente en el libro: son ajustables por razones
completamente distintas (uno por el hardware del usuario, otro por sus condiciones de uso/entorno),
y mezclarlos en un solo preset — como hacía la versión anterior — obligaba a subir la rigurosidad
para "ganar" batería, dos decisiones que no tienen por qué ir juntas.

---

## 4. Capítulo 4 — Pruebas

### 4.1. Pruebas de integración

Ya existen y corren sobre dispositivo/emulador: `TFLiteModelTest`, `PipelineIntegrationTest`,
`RealCameraPipelineTest`. Son el material crudo para la "ficha estandarizada por prueba" que pide
el manual de estilo (objetivo, precondiciones, procedimiento, resultado esperado/obtenido).

### 4.2. Pruebas cuantitativas — el hueco más grande antes de escribir este capítulo

- **`PrecisionTest`** calcula FAR/FRR/HTER sobre pares genuinos/impostores del dataset LFW,
  con muestreo aleatorio de semilla fija (42) para reproducibilidad, tope de 3 pares genuinos por
  persona (evita que alguien con 77 fotos domine la distribución) y tope de 500 pares impostores.
  **Problema real, ya señalado en tu propio README**: el dataset (`data/lfw/images/`) no está en
  el repositorio y `UMBRAL_T` sigue en un valor de placeholder (`0.8410f`) pendiente de calibrar
  ejecutando `testDistribucionDistancias()` en el dispositivo real. Sin esto, el Capítulo 4 no
  tiene con qué reportar FAR/FRR reales — es la tarea bloqueante #1 antes de escribir Resultados.
  El propio test ya calcula y loguea dos sugerencias de umbral (percentil 0.1% y percentil 1% de
  impostores) con nota de cuál tiene más sustento estadístico — hazlo correr y usa esos números.
- **`RendimientoTest`** mide latencia p95 por etapa (detección, inferencia, preprocesamiento,
  pipeline completo) contra umbrales fijados para Helio G85/Snapdragon 680 (100/300/20/500 ms
  respectivamente), más un test de estabilidad térmica (30 iteraciones consecutivas, comparando
  media inicial vs. final). **También pendiente de ejecutar en el hardware objetivo real** — hoy
  son solo umbrales de diseño, no resultados medidos.
- El trabajo sin commitear agrega instrumentación de latencia por sub-etapa dentro del pipeline en
  vivo (no solo en el test aislado) — esto permite, además del benchmark sintético de
  `RendimientoTest`, reportar latencia real de uso en el modo diagnóstico con datos de captura real
  (ver `datos/reconocimiento_*` — ya hay al menos una sesión de diagnóstico exportada de un run
  real en dispositivo, buena señal de que el modo diagnóstico sí se usó, aunque a esa carpeta le
  falta el archivo de métricas, solo tiene las imágenes).

### 4.3. Pruebas con usuarios

No hay evidencia en el código de que se hayan ejecutado. Es contenido 100% pendiente de generar
antes de poder escribir esta sección — decide ahora cuántos participantes, qué tareas, y qué
métrica de usabilidad piensas usar (el manual de estilo insiste en declarar el tamaño de muestra
como limitación si es pequeño).

---

## 5. Documentos perdidos o nunca commiteados

El código actual referencia, en comentarios, una carpeta `ingenieria/` con al menos:
`ingenieria/02-diseño.md`, `ingenieria/02-diseño-fase-b.md` y `ingenieria/03-plan.md` — citados
desde `TFLiteModelTest`, `PipelineIntegrationTest`, `PrecisionTest`, `RendimientoTest` y
`CaptureAccumulatorTest` para justificar decisiones puntuales (por qué esa semilla de muestreo, por
qué ese tope de pares, por qué esa fórmula de p95, por qué ese gate de espaciado). **Esa carpeta no
existe hoy en el proyecto ni aparece en el historial de git** — nunca se commiteó. Si esos archivos
existen en otra máquina, otra carpeta local, o una sesión de Claude Code anterior que no llegó a
guardarlos en el repo, vale la pena recuperarlos: son exactamente la justificación técnica escrita
que el Capítulo 3/4 necesita citar, y ahora mismo esa justificación solo sobrevive fragmentada en
comentarios de código.

---

## 6. Trabajo reciente sin commitear (2026-09-06)

Al momento de esta revisión hay 28 archivos modificados sin commitear que ya representan trabajo
terminado (no a medias — tiene tests nuevos pasando). En resumen, ya incorporado en las secciones
de arriba:

- Margen anti-ambigüedad en `verify()` (§3.2).
- Buffer + fusión de embeddings también en reconocimiento, no solo en registro (§3.2).
- Instrumentación de latencia por sub-etapa en el pipeline en vivo (§3.2, §4.2).
- Manejo explícito de excepciones en extracción de embedding y matching (antes no había try/catch
  ahí — un fallo del extractor tumbaba el frame sin registrar nada útil).
- Configuración con dos presets independientes (§3.5).
- README completo eliminado (239 líneas) sin reemplazo todavía escrito.

Antes de seguir construyendo sobre esto, conviene decidir: ¿se commitea como está, se documenta
primero, o se reescribe el README ya mismo para que dejes de perder este contexto la próxima vez?
Es justo el tipo de pérdida de memoria que motivó pedirme este documento.

---

## 7. Tabla de parámetros ajustables (material listo para Implementación)

Valores actuales en el código (working tree, 2026-09-06). Úsala como base de la "tabla de
parámetros ajustados" que pide el manual de estilo — falta la columna de justificación de cada
valor, que solo tú puedes escribir con criterio (o recuperar de `ingenieria/02-diseño.md` si
apareciera).

**Calibración de identificación (`ParametrosCalibracion`)**

| Parámetro | Valor actual | Rol |
|---|---|---|
| `UMBRAL_IDENTIFICACION` | 0.84 | Distancia coseno máxima para aceptar un match — **sin calibrar en hardware real** |
| `MARGEN_MINIMO_IDENTIFICACION` | 0.10 | Separación relativa mínima entre 1er y 2º candidato para aceptar (nuevo) |
| `YAW_MAXIMO` / `PITCH_MAXIMO` / `ROLL_MAXIMO` | 30° / 20° / 25° | Límites de pose aceptable |

**Producto (`ConfiguracionProducto`) — no exhaustiva, valores por defecto tras el último reajuste**

| Parámetro | Valor | Eje |
|---|---|---|
| `CAPTURAS_REQUERIDAS_PARA_REGISTRO` | 10 | Registro |
| `GRACE_PERIOD_MS` | 300 | Tracking |
| `HILOS_INFERENCIA_TFLITE` | 4 | Rendimiento |
| `INTERVALO_REVERIFICACION_MS` | 700 | Rendimiento |
| `FRACCION_MINIMA_ROSTRO` | 0.20 | Adaptación |
| `MODO_RENDIMIENTO_DETECCION` | ACCURATE | Rendimiento |
| `FRAMES_MINIMOS_CONFIRMAR_DETECCION` | 4 | Adaptación |
| `BRILLO_MINIMO_PROMEDIO` | 30 | Adaptación |
| `VARIANZA_MINIMA_LUMA` | 20 | Adaptación |
| `NITIDEZ_MINIMA` | 50 | Adaptación |
| `DURACION_BURST_MS` / `INTERVALO_REVERIFICACION_BURST_MS` | 250 / 50 | Rendimiento |
| `STREAK_CONFIRMACION_PRESENCIA` | 3 | Adaptación |
| `VENTANA_SALIDA_PRESENCIA_MS` | 500 | Adaptación |
| `ESPACIADO_MINIMO_CAPTURA_MS` | 200 | Registro |
| `FRAMES_MINIMOS_ESTABILIDAD` | 5 | Registro |
| `DESPLAZAMIENTO_MAXIMO_ESTABILIDAD_PX` | 12 | Registro |
| `TAMANO_BUFFER_EMBEDDINGS_RECONOCIMIENTO` | 4 | Reconocimiento (nuevo) |
| `UMBRAL_OJO_ABIERTO` | 0.4 | Adaptación — nota: ML Kit solo es confiable hasta ~18° de giro, pero se aplica hasta 30° de yaw — limitación conocida, sin resolver |

---

## 4-bis. Línea de tiempo de desarrollo (para reconstruir el backlog del Capítulo 3.2.a)

No hay un backlog formal en el repositorio, pero el historial de commits sí traza una progresión
por hitos que se puede agrupar (recomendación del manual de estilo: agrupar por hito, no volcar
sprint por sprint):

| Fecha | Hito | Commit |
|---|---|---|
| 2026-06-29 | Primer commit — base del proyecto | `d329194` |
| 2026-08-16 | Reestructuración grande: Gestión, Configuración, TTS/TalkBack; limpieza de código muerto; migración de gestos a `GestureDetector.onFling` | `f193d39`, `49ba604`, `c28a735` |
| 2026-08-19/20 | Rediseño de UI: tarjeta de presencia reemplaza overlay de cámara; unificación de flujos de nombre por voz entre Registro y edición | `7aee819`, `ecb4ead`, `1d2c444` |
| 2026-08-22 | **Fase A/B**: modo diagnóstico, fusión de embeddings (registro), detección de blur; primer rediseño de Configuración con diálogos | `51b6eb2`, `cd0da91` |
| 2026-08-23 | Corrección de rotación de bounding box; `EstabilidadGate` en Registro | `ef3ca29` |
| 2026-08-26 a 08-30 | Simplificación y estabilización del sistema de voz; convivencia con TalkBack | `626cf8c`, `33f0824` |
| 2026-09-06 (sin commitear) | Margen anti-ambigüedad, fusión de embeddings en reconocimiento, instrumentación de latencia, configuración de dos presets | — |

Nótese el salto de 7 semanas entre el primer commit y el siguiente (2026-06-29 → 2026-08-16): si
hubo trabajo de diseño/investigación en ese período que no dejó rastro en git (probablemente donde
vivían los documentos de `ingenieria/`), vale la pena reconstruirlo de memoria ahora, mientras
todavía puedas.

---

## 8. Antes de empezar a escribir — checklist

- [ ] Decidir si el trabajo sin commitear (§6) se integra tal cual o se ajusta antes de describirlo como "estado final" en el libro.
- [ ] Buscar los archivos `ingenieria/02-diseño.md`, `ingenieria/02-diseño-fase-b.md`, `ingenieria/03-plan.md` en cualquier respaldo, otra máquina, o memoria — o aceptar que hay que reconstruir esa justificación desde cero.
- [ ] Ejecutar `PrecisionTest.testDistribucionDistancias()` con el dataset LFW en un dispositivo real y fijar `UMBRAL_T`/`UMBRAL_IDENTIFICACION` con datos, no con el placeholder actual — bloqueante para el Capítulo 4.
- [ ] Ejecutar `RendimientoTest` en el hardware objetivo real (o el más cercano disponible) y registrar los números — hoy los umbrales son de diseño, no medidos.
- [ ] Planear y ejecutar al menos una ronda de pruebas con usuarios reales (discapacidad visual) — no hay ninguna evidencia de que esto se haya hecho todavía.
- [ ] Reescribir el README (borrado en el working tree) para que describa el sistema de voz real, no el que ya no existe — evita que este mismo problema se repita.
- [ ] Decidir qué commit/estado del sistema de voz es "el definitivo" para describir en el libro.
