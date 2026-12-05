---
name: laboratorio-final
description: "Laboratorio de reconocimiento facial consolidado en \"Laboratorio reconocimiento facial/final\" (2026-10-25), experimentos, hallazgos y decisiones abiertas"
metadata:
  node_type: memory
  type: project
  originSessionId: b29d5e56-72d8-4943-b0eb-56deb09816de
  modified: 2026-11-17T04:04:13.391Z
---

**2026-11-06, FINE-TUNING OBLIGATORIO:** al autor le exigieron ajustar finamente el modelo ganador
(MobileFaceNet w600k_mbf de InsightFace, solo ONNX, sin pesos PyTorch). Dataset disponible:
BUPT-CBFace-12 (Zhang y Deng, CVPRW 2020), 41.667 ids × 12 fotos, en
`Laboratorio reconocimiento facial/BUPT-CBFace-12/` con landmark.tsv (caja + 5 puntos), balanceado
por clase, NO por raza y sin etiquetas de grupo. El PC no sirve para entrenar (AMD Radeon 740M
integrada, 7,6 GB RAM, sin CUDA), hay que usar Kaggle o Colab. Plan propuesto el 2026-11-06,
pendiente de que el autor confirme objetivo y plataforma.
2026-11-12: el autor confirmó que el DIRECTOR pidió el fine-tuning para "mejorar el rendimiento con
rostros diversos" (objetivo = bajar la brecha por grupos, medida con FairFace como en exp. 5b/7).
Problema señalado: CBFace-12 no tiene etiquetas de raza; se sugirió pedir BUPT-Balancedface al mismo
grupo o rebalancear CBFace con un clasificador de grupo. Balancedface se pide por correo a Mei Wang
(wangmei1@bnu.edu.cn) desde correo institucional con texto fijo (whdeng.cn/RFW/Trainingdataste.html);
licencia prohíbe redistribuir. CBFace = Class-Balanced (CVPRW 2020), 12 = fotos por persona, sin
etiquetas demográficas. 2026-11-16: acceso concedido; descargado en `Laboratorio reconocimiento
facial/finetuning/` (Equalizedface/Equalizedface/train.rec+idx+property, train_balancedface.lst con
grupo 0 cauc/1 indio/2 asiático/3 africano). VALIDADO con experimentos/09_finetuning/
validar_balancedface.py: 1.251.416 fotos, 27.999 personas (~7000 por grupo), etiquetas coinciden,
112×112 ya alineadas igual que nuestra plantilla (re-alinear no cambia nada), RGB correcto. Se usa el
.rec tal cual. CBFace-12 queda sin uso.
2026-11-16: carpeta portable `final/ajuste_fino/` (README, 01_convertir, 02_entrenar, 03_exportar,
src/, datos/balancedface + validacion.npz LFW/CFP-FP, ~7,2 GB). El autor ENTRENA EN OTRO EQUIPO y no
quiere cargar este PC (no correr entrenamientos ni pruebas largas aquí). Conversión ONNX→PyTorch
verificada (similitud 1,0; 3,39 M parámetros; BN fusionadas). El bucle de entrenamiento NO se probó
completo aquí (prueba detenida a pedido). Selección de época fijada antes: no bajar LFW >0,3 pt ni
CFP-FP TAR@0,1% >1 pt; max TAR del peor grupo con umbral que deja todos los grupos con FAR ≤0,1%.
2026-11-16 RESULTADO (experimentos/09_finetuning/comparar.py → resultados/09_comparacion.json;
modelo en final/modelos/mobilefacenet_ajustado.onnx, época 4, 6 épocas de 26 min en el otro equipo):
mejora en las personas apartadas de Balancedface (peor grupo 86,8→88,8 %, razón FAR 4,3→1,7) pero NO
se transfiere a FairFace: razón 5,1→5,3, sudeste asiático peor (0,204→0,268 %), latino 0,070→0,078,
negro 0,125→0,128, indio mejora 0,171→0,090. LFW igual. CFP-FP exactitud baja 0,24 pt (IC de la
diferencia no incluye 0), TAR@0,1% IC incluye 0. Calibración tipo app: original 0,67/20 % TPIR 99,67
peor grupo 0,62 %; ajustado 0,62/20 % TPIR 99,58 peor grupo 0,47 %. Ninguna época cumplió la regla
fijada. Recomendación dada: mantener el original en la app y reportar el ajuste como resultado.

**2026-11-04, libro alineado con la app:** la app ya tiene Umeyama, RGB, borrado del embedding y
0,67/0,20, así que se quitaron todos los BLOQUEADO del Cap. 3 y el Cap. 4 dice que los dos errores
se corrigieron. La app captura 10 fotos de registro; el autor decidió NO fijar el número en el
libro (salió la fila "Fotografías de registro" de tablas_libro.py y el párrafo 1/3/5 del Cap. 3).
Vosk citado (`vosk`) en Cap. 2 (interacción sin pantalla) y Cap. 3 (bibliotecas). decisiones.md
regenerado (ya dice 0,67/20 %). Perfiles Ahorro/Equilibrado ponen ML Kit en modo rápido, pendiente
de contarlo en Configuración.

**ACTUALIZACIÓN 2026-10-29 (manda sobre lo de abajo):** el autor corrió ML Kit en el teléfono (prueba
instrumentada) sobre WIDER val, LFW y FairFace val; CSV en final/resultados/mlkit_*.csv. Exp. 1c
(01_deteccion/mlkit.py): ML Kit preciso P 95,9 / R 93,3 / F1 94,6 con rostros ≥20 % (segundo tras SCRFD;
rápido 93,1/90,3/91,7), ya en tab:lab-detectores. flujo.py ahora usa detectores.MLKit (lee los CSV,
nariz = NOSE_BASE); exps 4, 5, 7 re-corridos con ML Kit (solo LFW, CFP-FP no se corrió en el teléfono);
resultados de Face Landmarker respaldados en resultados/*.landmarker.*. Márgenes probados 0-25 %.
NUEVA CONFIG: umbral 0,67, margen 20 %, TPIR 99,67 %, peor grupo 0,62 % (sudeste asiático), latino
0,49 %, detección por grupo 95,5-98,1 %, fotos 1/3/5 = 98,5/99,7/99,9. Exp. 8 (08_nariz): base vs punta
de nariz no cambia nada (LFW TAR 97,7 vs 97,8; CFP 73,9 vs 74,0) → no corregir la app. Face Landmarker
salió del libro por decisión del autor. App ya corregida (Umeyama, RGB, borrado del embedding,
CONFIG_VERSION 2); el 2026-11-03 la app ya tiene 0,67 / 0,20 y CONFIG_VERSION 3.
LIMPIEZA 2026-11-03: 02_laboratorio/, archivo/ y 03_app_android/ se comprimieron en
C:\Users\diego\Documents\respaldo_laboratorio_viejo_2026-11-03.zip y se borraron; WIDER_train/test
borrados; caché de Face Landmarker y nombres antiguos borrada. Detalle en el INVENTARIO.md del lab.
Pendientes de decidir (D y E): duplicados recursos/ vs 01_libro y 06_referencias, docs viejos.

El 2026-10-25 se rehízo el laboratorio desde cero en `Laboratorio reconocimiento facial/final/`
(scripts + .venv Python 3.11 + Dockerfile, notebook `resultados.ipynb` solo de lectura). Las 9
corridas viejas de `02_laboratorio/` quedan como historia, no se citan. `android/` (copia de la app)
es SOLO LECTURA, nunca modificar. El usuario no quiere usar `PrecisionTest.kt` (no es parte del
ciclo de investigación) ni migrar la app a MediaPipe.

Experimentos: 1 detección (LFW + WIDER AP oficial, validado contra paper SCRFD), 1b WIDER rostros
≥20 % del ancho, 2 extractores (LFW/CFP-FP protocolo oficial), 3 tflite fp16 vs ONNX y RGB/BGR,
4 pipeline app (Face Landmarker como sustituto de ML Kit; variantes A tal cual, B RGB, D RGB+nariz
punta, C referencia SCRFD), 5 diversidad (FairFace val + LFW con lfw_attributes de Kumar), 6
eficiencia, 7 calibración (regla: max TPIR con FPIR ≤1 % en LFW y en cada grupo; mitades
separadas). Sin RFW (FairFace tiene latinos, RFW no). Sin Otsu (se descartó, umbral por FPIR).

Resultados definitivos (corrida limpia 2026-10-25/26, `final/resultados/decisiones.md`): LFW
99,5 % (el 95 % viejo era protocolo); MobileFaceNet elegido por regla (CFP-FP TAR@0,1 % 67,1 %,
EdgeFace 60,0 % fuera del IC aunque es 3× más rápido); float16 fiel; la app pasa BGR y el modelo
espera RGB (InsightFace swapRB=True), ~5 pts TAR en CFP-FP; nariz base vs punta no importa; con
rostros ≥20 % del ancho BlazeFace short-range 88 % vs SCRFD 92 % (detector ligero basta); umbral
0,84 da FPIR peor grupo ~14 %, 0,70 ~2,7 %; calibración recomienda 0,65 + margen 15 % (app tal
cual) o 0,66 + 10 % (con RGB), FPIR peor grupo <0,75 % con TPIR ~98-99 %; 3-5 fotos de registro
mejor que 1; falsas aceptaciones 2,6–5,5× mayores en grupo negro que blanco. Decisiones del
usuario pendientes: corregir BGR en la app y adoptar el umbral recomendado.

2026-10-26: Cap. 3 "Selección de componentes" (`sec:seleccion`) escrita en 03-capitulo3.tex con
subsubsecciones Detector facial, Extractor de embeddings y Modelo en el teléfono; usa
`\input{tablas/lab-*.tex}` y `figuras/lab-*.pdf`, que copian al libro `final/experimentos/
tablas_libro.py` y `figuras_libro.py` (no editarlas a mano). Respaldo previo en
`libro/respaldo_2026-10-26_antes_seleccion/`. Luego se movieron al Cap. 3 también el origen de los
modelos (`tab:lab-origen`) y la configuración del umbral con FairFace (`sec:config-decision`),
porque el Cap. 2 promete que el umbral se fija en el Cap. 3; el Cap. 4 es solo pruebas de la app
(integración, usuarios, métricas en el teléfono). Después el usuario pidió menos texto: prosa
reducida a la mitad, con ROC de extractores (CFP-FP), curva de errores según umbral y una tabla tipo
matriz de confusión (`tab:lab-busquedas`) que reemplazó a las tablas de resultados posibles y de
configuraciones. Cap. 3 lab = 6 figuras y 4 tablas.

2026-10-27, REENFOQUE: el lab busca el mejor FLUJO BÁSICO (src/flujo.py: Face Landmarker nariz
punta, alineación estándar por mínimos cuadrados, MobileFaceNet TFLite fp16 RGB), no reproducir la
app. Hallazgo: la app alinea con RANSAC (cv2/Calib3d.estimateAffinePartial2D por defecto), que en
perfiles baja CFP-FP de 97,7 % a 89,9 % (el error que más pesa; BGR baja a 97,2 %). Con alineación
estándar los 3 extractores empatan (CFP-FP ~97,5 %, LFW de EdgeFace y GhostFaceNet = paper 99,73 %).
Regla del extractor con requisito nuevo "ejecutable en el teléfono": EdgeFace-XS no se pudo
convertir a TFLite (mayo) → MobileFaceNet (decisión del usuario). Config elegida: umbral 0,66,
margen 15 %, TPIR 99,0 %, FPIR peor grupo 0,63 % (original 0,84: 14,3 %). Detección ahora con
precisión/recall/F1 en rostros cercanos (filtrando también predicciones por tamaño, como
setMinFaceSize) + curva PR: SCRFD F1 96,5 %, BlazeFace corto alcance 68 % (muchas falsas). Cap. 3
actualizado: 7 figuras y 5 tablas (lab-detectores, extractores, origen, integracion, busquedas).
Pendiente del usuario: corregir en la app alineación (todos los puntos), canales RGB y umbral 0,66.

2026-10-27 (tarde): Cap. 3 reescrito AGNÓSTICO de la app como `\subsection{Selección y
configuración del pipeline}` (label sec:seleccion), recorrido por etapas: procedimiento (diagrama),
Detección, Alineación (mínimos cuadrados vs RANSAC como decisión de diseño), Extracción (+origen),
Decisión de identidad (sec:config-decision; tabla por margen: el margen casi no importa), Configuración
resultante (tab:lab-configuracion). Sin comparaciones con el umbral original de la app. Gráficas con
matplotlib por defecto, sin anotaciones internas (preferencia del usuario: lo muy trabajado "se siente
IA"). Colores BGR y fidelidad del float16 movidos a Cap. 4 "Pruebas de integración" (tab:lab-integracion).
Respaldo previo en libro/respaldo_2026-10-27_antes_agnostico/.

2026-10-27 (revisión del usuario): en Cap. 3 el procedimiento pasó de figura a TABLA
(tab:lab-procedimiento); tabla de modelos al inicio con parámetros, tamaño y datos de entrenamiento
(tab:lab-modelos, absorbe origen); detectores solo precisión/recall/F1 en rostros cercanos, sin AP,
sin latencia y sin fila de ML Kit; extractores con TAR e intervalo (sin columna "se ejecuta en el
teléfono", va al texto); alineación mínimos cuadrados vs RANSAC SALIÓ del Cap. 3 (solo Cap. 4
integración); "curva ROC" se llama "TAR frente a FAR"; subsubsección "Revisión por grupos" con
tabla (detección + FPIR por grupo) en vez de figura de barras. No agregar nubes t-SNE de embeddings
(se propuso, no aporta). Cap. 3 lab = 6 figuras, 8 tablas.
Exp. 5b (experimentos/05_diversidad/extractores.py): FAR por grupo de FairFace para los 3 extractores
con umbral común (FAR global 0,1 %). Mismo patrón en los tres (blanco menor, sudeste asiático mayor);
razón máx./mín. MobileFaceNet 5,1, EdgeFace 6,1, GhostFaceNet 8,7 → MobileFaceNet el más parejo
(tab:lab-grupos-extractores en "Revisión por grupos").

2026-10-27 (estructura): el lab pasó a \section{Selección y configuración del pipeline}
(sec:seleccion) propia, entre Requerimientos y Diseño del aplicativo. Subsecciones Criterios de
selección, Detector facial, Extractor de embeddings, Umbral de decisión (sec:config-decision),
Desempeño por grupos de personas, Configuración resultante. Cada una: qué se comparó y cómo, tablas
y figuras, y una oración final con lo elegido. El usuario RECHAZÓ el \paragraph{Decisión.} (poco
sutil) y pidió texto corto y directo, sin parafrasear (sección reescrita a ~la mitad). tab:lab-procedimiento tiene columna "Criterio de
elección" y tab:lab-configuracion fila Detector (ML Kit). Respaldo en
libro/respaldo_2026-10-27_antes_estructura/. Luego, a pedido del usuario, las tablas por grupo
pasaron a FIGURAS de barras (fig:lab-grupos-extractores, fig:lab-grupos con 2 paneles detección y
FPIR); tablas_libro.py ya no las copia al libro.

2026-10-27 (noche): tras comparar con Tacan, Vehículos, Chávez y Machado, la sección pasó a llamarse
\section{Diseño del pipeline de reconocimiento} (labels sec:seleccion y sec:pipeline-diseno) y abre
con un diagrama de bloques TikZ del pipeline de la app (fig:pipeline-dimequien; etapas elegidas en
gris). "Pipeline de reconocimiento" salió de Diseño del aplicativo (queda Arquitectura, Datos,
Navegación). Se agregó tab:lab-detectores-salidas (qué entrega cada detector, justifica ML Kit) y la
fecha "mayo de 2026" a la no conversión de EdgeFace. Pendiente: citar códigos RNF en Criterios de
selección cuando se escriban los requerimientos (idea tomada de Machado).

2026-10-27 (pulido): en el diagrama solo Detección, Extracción y Decisión van en gris (donde se
compararon alternativas). Se mantiene la columna "Criterio de elección" de tab:lab-procedimiento (la
tabla carga los criterios, la prosa solo dice de dónde salen). Se quitaron las frases "Los resultados
están en la Tabla y Figura..." (al usuario le sonaban mecánicas); las figuras se citan dentro de la
oración del resultado.

2026-10-28 (revisión externa aplicada): se quitaron del libro la curva PR, el histograma de
distancias y tab:lab-margenes (redundantes); el desempate del margen (10 y 15 % empatan en TPIR,
15 % peor grupo 0,63 vs 0,69) va en el texto. Margen = (d2-d1)/d2 ≥ 15 %, definido en el Cap. 3
como "margen frente al segundo candidato"; se usa "prototipo". El ejemplo 0,69/0,78 ya no dice "no
hay umbral perfecto" (eso lo muestra la curva). Criterios de la tabla reescritos según lo que de
verdad decidió; "Grupos" pasó a "Verificación por grupos de personas". Precisión 54,8 % de BlazeFace
dicha explícitamente; ML Kit no se mide en PC, va al Cap. 4. Luego el autor devolvió el histograma de
distancias (fig:lab-distancias) al Cap. 3. La curva PR y la tabla de márgenes quedan en
figuras/revision-*.pdf y tablas/revision-margenes.tex, ocultas con \iffalse al final de main.tex
(NO borrarlas, pidió el autor).

2026-10-28 (auditorías por subsección, mismo método: ideas que comunica, dónde falla, reorden en
bloques). Umbral: los dos errores y cuál pesa más van primero; el histograma se cita tras el
resultado; FNIR definida; fotos de registro aparte (1: 97,1 %, 3: 99,0 %, 5: 99,2 %). Detector: abre
con las dos condiciones (ligero + cuatro salidas), ML Kit no medible en PC, 20 % = tamaño mínimo
del pipeline (decisión de diseño), umbral 0,5. La comparación de extractores por grupo pasó a la
subsección del extractor; 3.4.5 quedó como verificación en la mitad de prueba. Tabla de
configuración en orden del pipeline y cada "Por qué" remite a su tabla o figura. FairFace "Black"
se rotula "Afrodescendiente". MS-Celeb-1M solo en tab:lab-modelos.
Luego: 3.4 ya no tiene subsección de criterios (la apertura lista cuatro necesidades, sin anunciar
decisiones); tab:lab-modelos se llama "Modelos candidatos". 3.6 Implementación quedó en estructura
(títulos y comentarios, sin prosa): dos grupos, Pipeline de reconocimiento (Captura y detección,
Control de calidad y alineación, Extracción, Fusión y decisión, Presencia) y Funciones del aplicativo
(Registro, Voz y TalkBack, Gestión, Configuración), con los mismos nombres que deben tener los
bloques del diagrama de arquitectura. Módulos marcados BLOQUEADO hasta que el autor arregle la app.
fig:pipeline-dimequien ahora es una sola fila (Detección, Control de calidad, Alineación,
Extracción, Decisión + Personas registradas) con leyenda del gris dentro de la figura; el pipeline
completo (con fusión, presencia, voz) quedó en figuras/arquitectura-pipeline.tex para 3.5.1. El
LaTeX del autor no tiene placeins ni standalone; para fijar un flotante se usa [H] (paquete float).
2026-10-28, ESTRUCTURA FINAL de 3.4 (pedido del autor: solo elegir las piezas base del pipeline del
marco teórico, con decisiones de ingeniería): apertura (figura de 4 piezas con "qué se elige", sin
gris; 4 necesidades; Tabla 3.1 con filas Detector, Alineación, Extractor, Decisión) → 3.4.1
Detector → 3.4.2 Alineación (nueva, sin experimento: misma transformación que el entrenamiento de
los extractores) → 3.4.3 Extractor (incluye comparación por grupo) → 3.4.4 Decisión de identidad
(umbral, margen, fotos de registro y, al final sin título, la verificación por grupos) → cierre sin
título con tab:lab-configuracion. Se eliminó tab:lab-modelos (parámetros como columna en detectores
y extractores). El límite de giro de 30° salió de 3.4 y va a 3.6 control de calidad.

2026-10-28, Cap. 2 alineado con el Cap. 3 (respaldo en libro/respaldo_2026-10-28_antes_cap2/):
"exactitud" para el acierto y "precisión" solo para detección; F1 en lugar de AP; tab:bases-datos con
WIDER FACE y FairFace (RFW queda solo como cita del sesgo); figura fig:bases-ejemplos
(lab-bases-ejemplos.pdf, figuras_libro.bases_ejemplos); se quitaron los PFE (el autor pensaba
implementarlos, quedó para después) y las remisiones a otros capítulos; se agregaron Face Landmarker,
varianza del laplaciano (pertuz2013focus) y descarte de atípicos con mediana y MAD (leys2013outliers).
La figura de evolución del RF (Adjabi) se conserva por decisión del autor.

**Why:** el usuario necesita resultados limpios y trazables para Cap. 3 (selección de componentes,
hoy comentada en 03-capitulo3.tex) y Cap. 4 (pruebas cuantitativas). Ver [[proyecto-knowface-tesis]].
**How to apply:** citar solo números de `final/resultados/` y `decisiones.md`; origen de modelos en
`final/modelos/ORIGEN.md`.
