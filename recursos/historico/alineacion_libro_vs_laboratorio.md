---
title: Alineación entre el libro y el laboratorio de selección de detector/extractor
subtítulo: Puente entre el anteproyecto, la tabla de contenido, el manual de estilo y el estado real de `deteccion/` (proyecto de exploración previo a la app, mayo-junio 2026)
---

# Alineación entre el libro y el laboratorio de selección de detector/extractor

## Cómo usar este documento

Este es un documento **distinto** de `alineacion_libro_vs_codigo.md` (que ya existe en esta misma
carpeta): aquel cubre la app Android ya construida; este cubre `deteccion/`, el proyecto que
existe en esta máquina — el laboratorio de exploración donde se compararon detectores y
extractores faciales **antes** de implementar la app, para elegir con criterio empírico qué modelo
llevar al dispositivo. Es el insumo real de la actividad 2.3 del anteproyecto ("Selección del
algoritmo de identificación facial más adecuado según criterios de eficiencia y precisión") y de
buena parte del Marco Teórico (2.3.b-d) y de las Pruebas cuantitativas (4.2).

No te digo cómo redactar — igual que el otro documento, esto es solo lo que el código y los
artefactos de `deteccion/` dicen hoy, para que decidas tú qué contar y cómo. La diferencia con el
otro documento es que aquí el hallazgo principal no es "se perdió una decisión de diseño", sino
**se perdió la reconciliación entre varias corridas experimentales que se contradicen entre sí** —
y eso es exactamente el tipo de cosa que se olvida en tres meses de silencio.

---

## 0. Resumen ejecutivo

Este repositorio responde, con evidencia empírica real (no solo revisión de literatura), la
actividad 2.3 del anteproyecto. Eso es una fortaleza: pocos anteproyectos de pregrado llegan a
correr tres extractores sobre LFW y CFP-FP con protocolos oficiales antes de elegir uno. Pero el
proceso real tuvo **al menos 9 iteraciones entre el 12 de mayo y el 2 de junio de 2026**, y el
extractor "ganador" cambió varias veces sin que ninguna iteración posterior reconciliara la
anterior:

- `doc.md` (12-may) elige **EdgeFace-XS** evaluando solo LFW.
- `informe_avance/` (13-may, **ya entregado a los directores**) elige **MobileFaceNet** al
  incorporar CFP-FP.
- `reporte_avance_seleccion.md` y `execute_v2/reporte_seleccion_extractor_v2(.md/_rev1.md)` (19-may)
  confirman **MobileFaceNet**, pero con un protocolo de galería (`B_media`) que el propio documento
  ya señala como optimista por *data leakage* — y aun así lo usa para decidir.
- `evaluacion/` (19-may, mismo día, unas horas después) es el refactor que corrige ese leakage con
  un split de identidades congelado y verificado por hash — pero su pieza reemplazo de `B_media`
  (peldaño P3b) **nunca escribió sus números finales a disco**, solo dejó las gráficas.
- `execute_v2/informe_calibracion_umbral.md` (26-may) vuelve a elegir **EdgeFace-XS**, con una
  metodología de calibración distinta a todas las anteriores.
- `execute_v3/` (1-2 junio, un pipeline deliberadamente aislado del resto del proyecto) vuelve a
  **MobileFaceNet**, con un umbral en otra escala numérica, y termina con una pregunta metodológica
  propia — sobre el desbalance de pares en CFP-FP — **sin responder**.
- Nada en el repositorio toca esta decisión desde el 2 de junio. Hoy es 6 de septiembre: **tres
  meses de silencio** sobre cuál de estas siete respuestas es la vigente.

**La pregunta que hay que resolver antes de escribir el Capítulo 2 (marco teórico) y el Capítulo 4
(pruebas) del libro no es "qué extractor se usó" — es "cuál de las siete corridas es la que el
libro va a contar como la decisión real", y cómo se explica que el informe ya entregado a los
directores (`informe_avance/`) quedó congelado en la segunda iteración, sin ninguna de las
correcciones posteriores.**

Ver checklist completo en §13.

---

## 1. Qué parte del libro nutre este repositorio (mapa)

| Sección del libro (tabla de contenido) | Qué le aporta este repo | Estado |
|---|---|---|
| 2.3.b Métricas y datasets | FAR/FRR/EER/TAR/DIR/CMC calculados sobre LFW, CFP-FP y WIDER FACE reales, no solo citados de la literatura | Material listo, con matices (§7) |
| 2.3.c Métodos de extracción de embeddings | Comparación empírica MobileFaceNet vs EdgeFace-XS vs GhostFaceNet V1: arquitectura, preprocesamiento, tamaño, latencia | Material listo, pero el "ganador" varía según la corrida (§4) |
| 2.3.d Métodos de detección facial | Comparación empírica SCRFD vs BlazeFace vs Haar Cascade en LFW y WIDER FACE | Material listo y **no disputado** por iteraciones posteriores (§5) |
| 2.4 Observaciones finales | Síntesis de qué decisión metodológica se deriva — hoy no se puede escribir sin antes resolver §13 | Bloqueado hasta reconciliar |
| 3.2.a "Selección del algoritmo..." (actividad 2.3 del anteproyecto) | Es, literalmente, todo este repositorio | **No tiene subsección propia en la tabla de contenido actual** — ver §12 |
| 4.2 Pruebas cuantitativas | El groundwork metodológico (protocolos oficiales, split congelado con verificación por hash, gate estadístico) ya existe y es reutilizable como plantilla de rigor | Material listo, con huecos puntuales (§9) |
| 4.5 / 5.2 Conclusiones y trabajos futuros | Las "Limitaciones identificadas" de `doc.md` (umbral fijo, embeddings no probabilísticos, robustez a degradación no caracterizada, costo asimétrico FAR<FRR) son trabajos futuros ya anclados, no genéricos | Material listo (§11) |

---

## 2. Cronología completa de iteraciones

Reconstruida por fecha de modificación real de archivo (`mtime`), no por la fecha que cada
documento declara internamente (a veces no coinciden):

| # | Fecha (mtime) | Artefacto | Extractor ganador | Dataset/protocolo decisorio | Umbral operativo |
|---|---|---|---|---|---|
| 1 | 04-05 → 13-05 | `execute/` (código base, sin reporte propio) | — | LFW únicamente | — |
| 2 | 12-05 16:59 | `doc.md` (raíz) | **EdgeFace-XS** | LFW, verificación 1:N por umbral, bootstrap 500 iter | θ=0.55 |
| 3 | 13-05 19:57 | `informe_avance/informe_legible.md` — **ya entregado a directores** | **MobileFaceNet** | LFW (sanity check) + CFP-FP (decisorio) | LFW: 0.59/0.68/0.64 (EFX/MFN/GFN) · CFP: 0.45/0.35/0.28 (MFN/EFX/GFN) |
| 4 | 19-05 10:05 | `reporte_avance_seleccion.md` (raíz) | **MobileFaceNet** | `B_media` (protocolo con leakage conocido) | θ=0.5044, EER=20.60%, DIR@1%=**43.9%** |
| 5 | 19-05 10:35 | `execute_v2/reporte_seleccion_extractor_v2.md` | **MobileFaceNet** | `B_media` (mismo protocolo) | θ=0.5000, EER=20.80%, DIR@1%=**58.6%** |
| 6 | 19-05 10:52 | `execute_v2/reporte_seleccion_extractor_v2_rev1.md` | **MobileFaceNet** | idéntico a (5) | θ=0.5000, DIR@1%=58.6% |
| 7 | 19-05 11:24–14:02 | `evaluacion/` — refactor escalonado P1/P2/P3 | *(no declara un único ganador)* | LFW+CFP-FP oficiales (P1), split congelado N=20 (P2/P3) | por modelo, ver §3 |
| 8 | 26-05 12:24 | `execute_v2/informe_calibracion_umbral.md` | **EdgeFace-XS** | LFW galería + intrusos LFW∪CFP-FP | T=**0.3650**, DIR=94.4%, FAR=0.09% |
| 9 | 01-06 → 02-06 17:40 | `execute_v3/` — pipeline aislado a propósito del resto del repo | **MobileFaceNet** | CFP-FP balanceado 1271/1271, criterio EER | T=**0.8551**, TAR=90.56% |

**Por qué cambió cada vez (con evidencia textual, no interpretación):**

- **LFW → CFP-FP como dataset decisorio** (2→3): los tres extractores convergen a EER≈4.7-5.0% en
  LFW — está saturado y no discrimina entre modelos. `doc.md` es el único documento que nunca usa
  CFP-FP; la iteración siguiente, un día después, ya lo corrige.
- **Descubrimiento del leakage en `B_media`**: el propio `reporte_seleccion_extractor_v2.md` ya lo
  admite en su momento — *"Protocolo B: incluye imágenes del split probe en el registro — cifras
  optimistas"* y *"no se usa como criterio de avance"*. Esto motivó el refactor `evaluacion/` (7),
  que separa `gallery/`, `probe/` e `intruders/` por identidad para eliminar el solapamiento.
- **Calibración de umbral con metodología distinta** (5/6→8): `informe_calibracion_umbral.md`
  abandona `B_media` y el criterio de percentil-FAR, y usa un criterio nuevo (argmax DIR−λ·FAR).
  No menciona en ningún punto `evaluacion/`, que ya existía una semana antes con la corrección del
  leakage — parece no haberla usado.
- **`execute_v3` se construyó deliberadamente aislado**: su propio archivo de proceso
  (`execute_v3/docs/Untitled.md`) instruye explícitamente *"no utilices código de otras partes del
  proyecto, ni resultados"* y *"lo importante es mantenernos independientes de execute_v2 y
  execute"*. Por diseño, no hereda el split congelado, los protocolos oficiales ni el fix del
  leakage.

---

## 3. Dos ramas sin reconciliar: rigurosa-pero-vieja vs. nueva-pero-sin-salvaguardas

**Rama A — `evaluacion/` (19-may, la más rigurosa metodológicamente):**

- P1 (verificación 1:1, protocolos oficiales `pairs.txt` de LFW + `Protocol` de CFP-FP): Acc
  CFP-FP — MobileFaceNet 97.34%±0.65%, EdgeFace-XS 97.14%±0.65%, GhostFaceNet 97.20%±0.60%. EER
  CFP-FP: 2.71% / 2.94% / 2.77% respectivamente. EER LFW: 0.47% / 0.37% / 0.33%.
- P2 (closed-set, N=20 identidades, split congelado, SEED=42): Rank-1 — MobileFaceNet 94.58%,
  EdgeFace-XS 94.81%, GhostFaceNet 94.58%.
- P3 (open-set, mismo split, FAR objetivo 1%/5%): DIR@FAR=1% — MobileFaceNet 94.34%, EdgeFace-XS
  94.34%, GhostFaceNet 94.58%. Umbrales operativos: **MFN=0.2653** (IC95% [0.2438, 0.2837]),
  **EFX=0.3541** (IC95% [0.3331, 0.3752]), **GFN=0.2685** (IC95% [0.2542, 0.2869]).
- No declara un ganador único; la métrica propia "costo del open-set" (Rank-1 P2 − DIR@1% P3)
  favorece a **GhostFaceNet V1** (0.0pp de costo) sobre MobileFaceNet (0.2pp) y EdgeFace-XS (0.5pp).
- El split está verificado por código, no solo por convención: `reporte.py::_assert_comparabilidad()`
  calcula un hash SHA-256 del split y lanza `AssertionError` si P2 y P3 no coinciden — es una
  salvaguarda real, reutilizable como ejemplo de rigor en el Capítulo 4.
- **Pero P3b — el reemplazo sin leakage de `B_media` — no tiene ninguna cifra final escrita**: solo
  existen 4 figuras PNG (`fig_p3b_dir_far_7f_v3.png`, `fig_p3b_protocolo_impacto_v3.png`,
  `fig_p3b_separabilidad_v3.png`, `fig_decision_eer_v3.png`). La función que las generó
  (`peldano3b_pose.py::run()`) solo retorna un diccionario en memoria — nunca escribe a disco — y
  el script/notebook que sí las guardó como imagen no está en el repositorio.
- Un segundo split, `split_congelado_cfp.json` (mismos metadatos SEED=42/N=20, creado 2h10min
  después del original), existe en disco y está referenciado en `config.yaml` como "split v3
  (P2/P3a/P3b)" — pero **ningún script de `evaluacion/*.py` lo lee**. Es un artefacto huérfano.

**Rama B — `execute_v3/` (1-2 junio, la más reciente por fecha, pero sin las salvaguardas de A):**

- Decisión final en `execute_v3/output/seleccion_resultado.json`: **MobileFaceNet**, criterio EER
  (FAR=FRR), **T=0.8551**, sobre CFP-FP balanceado 1:1 (1271 genuinos / 1271 impostores),
  TAR=90.56%, FAR=9.52%.
- No usa split congelado ni los protocolos oficiales de LFW/CFP-FP que sí usa la Rama A.
- Termina con una pregunta metodológica propia, sin resolver: el criterio C (Otsu/VPP) colapsa en
  CFP-FP por el desbalance real de pares (1271 genuinos vs. 38 781 impostores), y el propio autor
  pregunta explícitamente en `execute_v3/docs/Untitled.md` *"¿sí tiene sentido balancear los
  impostores?"* — sin que exista ningún archivo posterior que responda.
- Un artefacto intermedio (`calibracion_resultados.json`) apunta a un ganador distinto
  (EdgeFace-XS, T=1.19, FAR=97.88%) que es en realidad un punto degenerado del barrido, no una
  decisión — riesgo real de citar el archivo equivocado si se vuelve a esta carpeta sin cuidado.

**No hay una síntesis entre A y B.** La rama con más garantías de validez es cronológicamente más
vieja que la rama más reciente, que fue construida a propósito sin heredar esas garantías.

---

## 4. Contradicciones concretas (para no repetirlas sin querer en el libro)

1. **Extractor ganador, un día de diferencia:** `doc.md` (12-may) → EdgeFace-XS, θ=0.55.
   `informe_avance/informe_legible.md` (13-may) → MobileFaceNet, justificado por CFP-FP.
2. **Extractor ganador, mismo `execute_v2/`, una semana de diferencia:**
   `reporte_seleccion_extractor_v2.md` (19-may) → MobileFaceNet, θ=0.50.
   `informe_calibracion_umbral.md` (26-may) → EdgeFace-XS, T=0.365.
3. **Mismo protocolo `B_media`, mismo día, DIR@FAR=1% distinto en 14.7 puntos:**
   `reporte_avance_seleccion.md` (10:05) → 43.9%. `execute_v2/reporte_seleccion_extractor_v2.md`
   (10:35, 30 min después) → 58.6%. Ninguno de los dos documentos explica la diferencia.
4. **Cuatro escalas de umbral distintas, cada una presentada como "el" umbral final:** θ=0.55
   (`doc.md`, LFW puro) · θ=0.50 (`execute_v2`, `B_media`) · T=0.365 (`informe_calibracion_umbral`,
   LFW+intrusos combinados) · T=0.855 (`execute_v3`, CFP-FP balanceado) · θ≈0.27-0.35 por modelo
   (`evaluacion/`, split N=20 congelado). No son comparables entre sí porque cada iteración cambia
   el dataset y el criterio de calibración — pero ningún documento lo aclara al citar "el umbral".
5. **Dataset primario de decisión:** solo LFW (`doc.md`) vs. CFP-FP como benchmark primario (todo
   lo demás) vs. LFW como galería con intrusos mixtos (`informe_calibracion_umbral.md`).
6. **Protocolo de prototipo/registro:** `B_media` con leakage explícito (`execute_v2`) vs.
   `B_1F2P`/`B_7F2P` sin leakage pero sin números publicados (`evaluacion/`) vs. ningún prototipo
   multivista, solo pares balanceados (`execute_v3`).

---

## 5. Detección facial — material para 2.3.d (estable, no disputado por las iteraciones posteriores)

A diferencia de la extracción de embeddings, la etapa de **detección** no tuvo iteraciones
contradictorias — se decidió una vez en `doc.md`/`execute` y nadie la revisitó después (las
iteraciones 4-9 ya parten de rostros recortados por SCRFD como dato de entrada). Material listo:

**Comparativa LFW (210 rostros frontales, condiciones controladas):**

| Modelo | Precisión | Recall | F1 | mAP@0.5 | Latencia (ms) |
|---|---|---|---|---|---|
| SCRFD_0.5 (`buffalo_sc`, InsightFace) | 0.976 | 0.976 | 0.976 | 0.973 | 22.3 |
| BlazeFace (MediaPipe, TFLite) | 0.991 | 0.995 | 0.993 | 0.995 | 21.6 |
| Haar Cascade (OpenCV) | 0.922 | 0.957 | 0.939 | 0.935 | 23.0 |

**Comparativa WIDER FACE (validation, por dificultad):** SCRFD domina en Hard (mAP@0.5=0.759 vs.
0.347 de Haar); BlazeFace no se evaluó ahí por estar optimizado para rango corto/selfie, no para
escenas con múltiples rostros pequeños — matiz importante si el libro compara "el mejor detector"
sin aclarar que la comparación depende del escenario de uso.

**Nota para 2.3.d:** SCRFD es el detector que efectivamente alimentó todas las iteraciones
posteriores de extracción — vale la pena que el libro justifique su elección explícitamente aquí
(precisión + mAP en WIDER FACE Hard, relevante para "fotografía a ciegas" con encuadres
imperfectos), no solo reportar la tabla.

---

## 6. Extracción de embeddings — material para 2.3.c

Constante en todas las iteraciones (esto no cambió, solo cambió cuál "ganó"):

| Modelo | Fuente/pesos | Formato | Entrada | Preprocesamiento | Dim. | Tamaño ONNX |
|---|---|---|---|---|---|---|
| MobileFaceNet | InsightFace `buffalo_sc`, WebFace600K | ONNX Runtime | 112×112 BGR NCHW | `(x−127.5)/128 → [−1,1]` | 512 | 12.99 MB |
| EdgeFace-XS | `otroshi/edgeface`, MS1MV2 | ONNX Runtime | 112×112 RGB NCHW | `(x/255−0.5)/0.5 → [−1,1]` | 512 | 6.98 MB |
| GhostFaceNet V1 | `HamadYA/GhostFaceNets` v1.2, ArcFace | ONNX Runtime | 112×112 RGB NHWC | `(x−127.5)/128 → [−1,1]` | 512 | 8.06 MB |

Nótese que MobileFaceNet espera **BGR**, mientras EdgeFace-XS y GhostFaceNet esperan **RGB** — un
detalle de implementación fácil de pasar por alto al portar el pipeline y que vale la pena
documentar explícitamente en Implementación, sea cual sea el extractor final elegido.

**Estrategia de decisión, constante en todas las iteraciones:** KNN cerrado se usa solo como
baseline de accuracy (no puede rechazar intrusos); "verificación 1:N por umbral" (prototipo +
distancia coseno) es la estrategia adoptada en todas partes por ser la única compatible con
open-set — esto sí es una decisión estable y no contradicha, buen material para 2.3.a.

---

## 7. Métricas y datasets — material para 2.3.b

- **LFW**: usado en todas las iteraciones como referencia estándar, pero saturado (EER≈4.7-5.0%
  para los tres extractores) — no discrimina entre modelos. Vale la pena decir esto explícitamente
  en el libro como hallazgo metodológico propio, no solo como limitación.
- **CFP-FP** (pares frontal-perfil): benchmark decisorio en 6 de las 9 iteraciones, porque modela
  mejor el escenario real de "fotografía a ciegas" con pose variable.
- **WIDER FACE**: solo para el detector, no para el extractor — con subsets Easy/Medium/Hard.
- **Discrepancia que el Capítulo 4 (Discusión) va a tener que resolver:** la propia Tabla 3.1 de
  antecedentes del anteproyecto cita MobileFaceNet en literatura con 99.55% en LFW (ref. [18]), y
  otras arquitecturas con 99.3-99.7%. Los resultados propios en este repo, para el mismo LFW,
  rondan 95.2-95.3% de TAR@FAR=1% (o EER≈4.7%, que no es la misma cifra pero es la métrica
  comparable de precisión). La cifra propia es notablemente más baja que la citada en antecedentes
  — el manual de estilo exige explicar esto explícitamente en Discusión (¿diferencia de protocolo
  de evaluación? ¿de preprocesamiento? ¿el pretrained no calza exactamente con el benchmark
  citado?), no dejarlo como una comparación tácita que el jurado tendrá que notar por su cuenta.

---

## 8. Lo que `informe_avance/` (documento formal ya entregado) prometió a los directores

`informe_avance/` es, por su naturaleza (`.docx`+`.pdf` generados, figuras numeradas 01-15), un
entregable formal — probablemente ya visto por Eval Bladimir Bacca Cortes y Beatriz Eugenia Florián
Gaviria. Su contenido quedó **congelado en la iteración #3 de la cronología (13-may)**: extractor
MobileFaceNet, justificado por TAR@FAR≤1% en CFP-FP (MobileFaceNet 37.7% vs. EdgeFace-XS 26.7% vs.
GhostFaceNet 15.8%), umbrales θ por dataset, latencia MobileFaceNet ~5.4 ms PC / ~21 ms Android
estimada.

**Ningún archivo de esa carpeta tiene fecha posterior al 13 de mayo.** Es decir, el documento que
los directores ya vieron no incorpora: el descubrimiento del leakage de `B_media`, el refactor
`evaluacion/` con protocolos oficiales, la recalibración de umbral del 26-may, ni el pipeline
independiente de junio. Si el libro va a reportar una cifra distinta a la que ya fue entregada,
hace falta decidir cómo se explica esa evolución — es precisamente el tipo de honestidad técnica
que el manual de estilo (Sección 4, "honestidad técnica como fortaleza") premia, siempre que se
declare a propósito y no se descubra por accidente comparando fechas de archivo.

---

## 9. Huecos abiertos en `evaluacion/` (la rama más rigurosa, pero incompleta)

- P3b (el reemplazo sin leakage de `B_media`) no tiene tabla ni JSON con números finales — solo 4
  figuras PNG, y el script que las generó no está en el repositorio. Sin esto, no hay forma de citar
  una cifra "definitiva" de DIR@FAR bajo el protocolo corregido.
- `split_congelado_cfp.json` es un artefacto huérfano: existe, tiene los metadatos correctos, está
  mencionado en `config.yaml`, pero ningún script lo lee. O se conecta al pipeline, o se documenta
  como abandonado — dejarlo así sin explicación es la clase de cabo suelto que un jurado técnico
  puede preguntar directamente.
- P1 y P2/P3 (con el split congelado real) sí están completos y verificados — no hay placeholders
  ahí. El gate estadístico (`gate_gap_pp=5.0` en `config.yaml`) se cumplió para los tres extractores
  sin exclusiones.

---

## 10. Pregunta metodológica sin resolver en `execute_v3`

El propio autor deja escrita, en `execute_v3/docs/Untitled.md`, una duda que ningún archivo
posterior contesta: si tiene sentido balancear artificialmente los pares impostores de CFP-FP
(1271 genuinos vs. 38 781 impostores reales) antes de calibrar el umbral por el criterio de Otsu,
dado que ese desbalance hace colapsar el criterio C. Es una pregunta técnica legítima y relevante
para 2.3.b (cómo se calibran umbrales bajo desbalance de clases) — vale la pena responderla antes
de citar cualquier número de `execute_v3` en el libro, no después.

---

## 11. Limitaciones ya identificadas — material listo para trabajos futuros (5.2)

De `doc.md`, ya ancladas a un hallazgo concreto (no genéricas):

- **Umbral fijo global**, sin adaptación por identidad — la literatura propone umbrales adaptativos
  basados en densidad intra-clase.
- **Embeddings determinísticos**, sin estimación de incertidumbre (frente a técnicas como PFE).
- **Robustez a degradación no caracterizada** — ninguno de los dos datasets usados tiene
  variaciones controladas de oclusión, desenfoque o iluminación adversa.
- **Estimación de latencia Android por factor ×4 sobre CPU**, nunca medida en dispositivo real
  dentro de este repositorio (la app ya construida sí podría cerrar este punto).
- **Costo asimétrico deliberado** (FAR≤1% priorizado sobre FRR) — justificado explícitamente porque
  un falso positivo (intruso aceptado) es más costoso que un falso negativo en una app de
  asistencia a personas con discapacidad visual. Este es, de hecho, un buen ejemplo de "criterio de
  quien decide" (Sección 9.2 del manual de estilo) listo para usar tal cual.

---

## 12. Hueco en la tabla de contenido propuesta

La actividad 2.3 del anteproyecto ("Selección del algoritmo de identificación facial más adecuado
según criterios de eficiencia y precisión") es, en la práctica, todo el contenido de este
documento — pero `Tabla de contenido.md` no le da una subsección propia. El Capítulo 3.2 actual
(a. Historias de usuario, b. Diagrama conceptual, c. Estructura de datos, d. Diagrama de
navegación) no tiene un lugar explícito para "por qué se eligió este extractor y no otro", pese a
ser una decisión de diseño con tanto peso empírico como cualquiera de las otras. Vale la pena
decidir si esto se documenta como una subsección nueva (p. ej. "3.2.e Selección del extractor de
características") o si se absorbe dentro de 2.4 (Observaciones finales del marco teórico) como el
patrón "sintetiza la literatura + la propia experimentación → decisión". Cualquiera de las dos es
válida; lo que hay que evitar es que quede diluido sin que el lector note que hubo un proceso
experimental propio detrás de la elección del modelo.

---

## 14. Origen de los modelos (para la bibliografía del libro)

Verificado contra la bibliografía real del anteproyecto (32 referencias, `[1]`-`[32]`, revisadas
completas en el PDF):

| Modelo/pieza | Paper original (de mi conocimiento general, no del repo — verificar venue/año exactos antes de citar) | ¿Ya citado en el anteproyecto? |
|---|---|---|
| MobileFaceNet | Chen et al. (2018), "MobileFaceNets: Efficient CNNs for Accurate Real-Time Face Verification on Mobile Devices" | **Sí** — ya es la referencia `[18]` |
| EdgeFace-XS | George et al., "EdgeFace: Efficient Face Recognition Model for Edge Devices" | **No** — falta agregarla si el extractor final es EdgeFace-XS |
| GhostFaceNet V1 | Alansari et al. (2023), "GhostFaceNets: Lightweight Face Recognition Model From Cheap Operations" | **No** — falta agregarla si el extractor final es GhostFaceNet |
| Pérdida ArcFace (entrena los tres extractores) | Deng et al. (2019), "ArcFace: Additive Angular Margin Loss for Deep Face Recognition" | **No** — solo aparece nombrada en comentarios de código (`evaluacion/embeddings.py`), nunca citada como referencia formal |
| SCRFD (detector usado para generar todos los recortes) | Guo et al., "Sample and Computation Redistribution for Efficient Face Detection" | **No** |
| BlazeFace (detector comparado en `doc.md`) | Bazarevsky et al., "BlazeFace: Sub-millisecond Neural Face Detection on Mobile GPUs" | **No** |
| Haar Cascade | Viola & Jones (2001) | **No** citado como paper propio, aunque el método ya aparece nombrado en varios antecedentes (`[9]`, `[12]`, `[15]`) |

Pesos preentrenados (distinto del paper de arquitectura, y tampoco citado hoy): MobileFaceNet usa
los pesos `buffalo_sc` de InsightFace entrenados sobre **WebFace600K**; EdgeFace-XS y GhostFaceNet
usan pesos entrenados sobre **MS1MV2** (derivado de MS-Celeb-1M) — ninguno de estos datasets de
entrenamiento tiene cita propia en la bibliografía actual.

**Nota importante:** las citas de arriba son las que reconozco como estándar en la literatura de
reconocimiento facial ligero, no algo que haya leído en un archivo de este repo — antes de
escribirlas en la bibliografía final, confirma venue y año exactos (por ejemplo, buscándolas en
Google Scholar o Semantic Scholar), igual que harías con cualquier otra referencia nueva.

---

## 15. Origen de los datasets (para bibliografía y metodología)

| Dataset | Fuente de descarga usada en el repo | Paper académico original (verificar antes de citar) | ¿Citado en el anteproyecto? |
|---|---|---|---|
| LFW | Kaggle `jessicali9530/lfw-dataset` (`doc.md`) | Huang, Ramesh, Berg y Learned-Miller (2007), "Labeled Faces in the Wild" (UMass Amherst, Technical Report 07-49) | Solo indirectamente, vía `[23]` (un survey que lo menciona) — no el paper del dataset |
| CFP-FP | `datasets/cfp-dataset/` (local); su propio `Readme.txt` (leído directo) **no trae ninguna cita académica**, solo describe la estructura de carpetas y el protocolo (500 identidades, 10 frontales + 4 perfiles c/u, 10-fold FF/FP) | Sengupta et al. (2016), "Frontal to Profile Face Verification in the Wild" (WACV) | **No** — lógico, el anteproyecto se firmó el 17-mar-2026 y CFP-FP entró al proyecto en mayo |
| WIDER FACE | Kaggle `iamprateek/wider-face-a-face-detection-dataset` (`doc.md`) | Yang, Luo, Loy y Tang (2016), "WIDER FACE: A Face Detection Benchmark" (CVPR) | **No** |

Los tres datasets tienen su fuente de descarga documentada dentro del repo (`doc.md`), pero ninguno
tiene su paper académico original en la bibliografía del anteproyecto — hace falta agregarlos antes
de que el Capítulo 2 los use como benchmark propio, porque hoy el libro citaría un dataset sin citar
de dónde viene.

---

## 16. Glosario de métricas ya calculadas (material para 2.3.a/b, no solo teoría citada)

Todas estas métricas tienen implementación propia en `evaluacion/metricas.py`, no son solo citadas
de la literatura — vale la pena decir esto explícitamente en el libro:

| Métrica | Qué mide | Dónde se usa en el repo |
|---|---|---|
| FAR (False Acceptance Rate) | Fracción de impostores aceptados por error | P1, P3, todas las iteraciones de calibración |
| FRR (False Rejection Rate) | Fracción de genuinos rechazados por error | P1, P3 |
| EER (Equal Error Rate) | Punto donde FAR=FRR — resume verificación 1:1 en un solo número | P1 (protocolos oficiales LFW/CFP-FP) |
| TAR (True Acceptance Rate = 1−FRR) | Complemento de FRR | P1, todas las tablas de verificación |
| AUC (Area under ROC) | Calidad global del score de verificación, independiente de un umbral | P1 |
| DIR@FAR (Detection and Identification Rate a un FAR objetivo) | Métrica propia de **open-set**: identificación correcta entre los que sí se decide aceptar | P3, P3b — es la métrica decisoria final en casi todas las iteraciones |
| Rank-1 / CMC (Cumulative Match Characteristic) | Accuracy de identificación en **closed-set** | P2 |
| "Costo del open-set" (Rank-1 P2 − DIR@1% P3) | Métrica propia del repo (no de la literatura) — cuánto cuesta pasar de closed-set a open-set | `evaluacion/resultados/interpretacion.md` |

---

## 17. Inventario de gráficos ya generados (para no rehacerlos al escribir)

Hay **~86 figuras PNG** repartidas en 4 carpetas, de iteraciones distintas — antes de reusar
cualquiera en el libro, primero resuelve §13 (qué iteración es la canónica), porque mezclar figuras
de iteraciones distintas sin etiquetarlas confundiría al lector sobre cuál es "el" resultado.

- **`informe_avance/figuras/`** (15 figuras, numeradas `01_configuracion.png` → `15_latencia_grafico.png`) — las únicas que ya pasaron por un documento formal entregado a los directores (iteración #3, MobileFaceNet vía CFP-FP). Cubren: configuración experimental, tabla y curvas LFW, distribuciones y umbral LFW, matrices de confusión LFW, tabla/distribuciones/curvas/umbral/bootstrap/matrices CFP, TAR frontal vs. perfil, resumen comparativo, latencia (tabla y gráfico). Es el conjunto más "presentable" tal cual, pero **no incluye ninguna corrección posterior** (leakage, split congelado, etc.).
- **`execute_v2/artifacts/figuras/`** (13 figuras `F1`-`F9`) y **`execute_v2/artifacts/calibracion/figs/`** (22 figuras: histogramas, ROC, DET y ajuste paramétrico por modelo×dataset) — corresponden a las iteraciones `B_media` (leakage conocido) y a la recalibración del 26-may. Reusables solo si el libro decide narrar esa rama explícitamente como parte de la evolución metodológica, no como resultado final.
- **`execute_v3/output/`** — `ranking_candidatos.png`, `confusion_ganador.png`, y 24 matrices de confusión en `matrices_confusion/` (una por combinación modelo × dataset × criterio A-D). Es el conjunto con más variantes exploradas, pero pertenece a la rama sin split congelado y con la pregunta de balanceo sin resolver (§10).
- **`evaluacion/resultados/`** (8 figuras: `fig_p1_roc(_v3)`, `fig_p2_cmc(_v3)`, `fig_p3_dir_far`, `fig_p3b_dir_far_7f_v3`, `fig_p3b_protocolo_impacto_v3`, `fig_p3b_separabilidad_v3`, `fig_decision_eer_v3`) — la rama con más garantías metodológicas (§3), pero las tres figuras `p3b_*` son, según §9, **las únicas que existen de ese resultado** (no hay tabla ni JSON de respaldo) — si se usan, hazlo sabiendo que no hay forma de verificar los números exactos detrás del gráfico.

---

## 18. Checklist antes de escribir

- [ ] **Decidir cuál de las 7 corridas contradictorias (§2, §4) es la que el libro va a reportar
      como "la" decisión final** — no se puede citar más de una sin explicar la evolución.
- [ ] Decidir cómo se explica, en el libro, que `informe_avance/` (ya entregado a los directores)
      quedó congelado antes de las correcciones metodológicas posteriores (§8) — silencio, nota al
      pie, o sección de "evolución metodológica" explícita.
- [ ] Recuperar o regenerar las cifras finales de P3b (§9) si se va a usar la rama `evaluacion/`
      como resultado canónico — hoy solo hay gráficas, no datos citables.
- [ ] Responder (o al menos declarar como limitación) la pregunta abierta de `execute_v3` sobre el
      desbalance de pares en CFP-FP (§10) antes de citar cualquier número de esa carpeta.
- [ ] Decidir el destino de `split_congelado_cfp.json` (§9): conectarlo al pipeline o documentarlo
      como abandonado.
- [ ] Explicar en Discusión (Cap. 4) por qué las cifras propias en LFW (~95.2-95.3%) son más bajas
      que las citadas en la propia Tabla 3.1 de antecedentes (~99.3-99.7%) — §7.
- [ ] Decidir dónde vive "selección del algoritmo" en la tabla de contenido (§12) — hoy no tiene
      subsección propia pese a ser la actividad 2.3 completa del anteproyecto.
- [ ] Si se decide narrar la saga de iteraciones como aprendizaje metodológico (detectar leakage,
      corregirlo, congelar un split verificado por hash) en vez de ocultarla, es exactamente el tipo
      de honestidad técnica que el manual de estilo premia — pero solo si se cuenta con una
      cronología clara y una conclusión, no como una lista de intentos sin cierre.
- [ ] Agregar a la bibliografía las referencias que hoy faltan (§14-§15): EdgeFace, GhostFaceNets,
      ArcFace, SCRFD, BlazeFace, y los papers originales de LFW, CFP-FP y WIDER FACE — verificando
      antes venue/año exactos.
- [ ] Elegir, de las ~86 figuras ya generadas (§17), solo las de la iteración que se declare
      canónica — o etiquetar explícitamente de qué iteración viene cada una si se decide narrar la
      evolución completa.
