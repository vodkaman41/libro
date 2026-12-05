# Inventario de correcciones libro-V4 (2026-11-19)

Fuente: `libro-V4-Correccion.pdf`, 75 anotaciones del revisor. Criterios acordados en
`correcciones_recurrentes_revisor.md`, sección 8.

## Causas

| Código | Causa |
|---|---|
| C1 | Se recortó de más. Se quitaron explicaciones, tablas y subtítulos que respondían lo que ahora se pregunta |
| C2 | El Cap. 3 depende del Cap. 2. Siglas, modelos y herramientas sin cita ni definición en el Cap. 3 |
| C3 | Orden invertido. Se comparan piezas antes de mostrar el procedimiento |
| C4 | Sin plantilla de experimento. Falta objetivo, repeticiones, barrido u origen de cifras |
| C5 | Prosa comprimida. Frases con varias ideas y jerga del laboratorio sin definir |
| F | Forma. Pseudocódigo, subfiguras a) b), números en figuras, orden figura y texto |

## Fases

1. Inventario (este archivo).
2. Esqueleto de 3.3.5 para aprobar.
3. Redacción de 3.3.5 y Conclusiones.
4. Resto del Cap. 3 (pseudocódigos de módulos, figuras numeradas, requerimientos, historias).
5. Referencias y siglas.
6. Lectura como evaluador externo.
7. Actualizar reglas.

## Avance

- **2026-11-20. Fases 2 y 3 hechas.** Sección 3.3.5 reescrita (3.3.5.1 Algoritmo, 3.3.5.2 Selección de los modelos, 3.3.5.3 a 3.3.5.6 una prueba cada una, con la plantilla) y Conclusiones con cifras. Atendidos los #23 a #67, y dentro de 3.3.5 también #25, #35, #38 y #39. Respaldo en `libro/respaldos/respaldo_2026-11-19_antes_correccion_V4/`.
  - Cambios de soporte. `main.tex` numera un cuarto nivel (secnumdepth 3) y define el entorno Algoritmo (`algorithmicx.sty` y `algpseudocode.sty` copiados en `libro/`, porque tlmgr de TinyTeX no instala). Tabla de detectores con tamaño y tiempo en lugar de parámetros (ML Kit 4,08 MB, modelos de face-detection 16.1.7). Tabla de procedimiento recuperada. Tabla nueva `tab:lab-margen-umbral`. Subfiguras a) b) en las Figs. de detección (letras puestas sobre el PDF, porque el venv del laboratorio no carga TensorFlow por App Control de Windows), pares, grupos y alineación.
  - Pendientes 1 y 2 resueltos (20 % justificado con 128 px frente a 112 px, ML Kit con tamaño). 3, 4 y 5 sin dato, el texto no los afirma.
- **2026-11-20. Fase 4 hecha.** Atendidos #2 a #22. Requerimientos no funcionales con plataforma (Android 8.1, 64 bits), almacenamiento (APK release 99,8 MB, 2 KB por persona) y Tabla de versiones (`tab:versiones`). Columna de criterios de aceptación redactada según lo implementado (actualizar Taiga). Diagrama de navegación numerado, miniaturas y letra más grandes, figura antes del texto. Capturas de Configuración, Guía, Visión, Registro y Gestión con números negros (`marca()` en `armar_figuras.py`) citados en el texto. Figs. de flujo de Visión, presencia y registro reemplazadas por Algoritmos 3.1 a 3.3. "Certeza" pasó a "Sensibilidad" (Normal y Estricta) en todo el Cap. 3, como en la app. Referencias de CameraX, ML Kit, OpenCV, MobileFaceNet, Room, Kotlin y Taiga (entrada nueva `taiga` en la bibliografía).
  - **Pendiente del autor.** Memoria RAM mínima, marcada en el libro como **[PENDIENTE, medir en el teléfono]**. Actualizar en Taiga los criterios de aceptación y las historias nuevas.
- **2026-11-20. Fases 5, 6 y 7 hechas.** Definidos y citados en su primera aparición TalkBack, Scrum, TensorFlow Lite, LFW, WCAG, SDK, PyTorch, ONNX, onnx2tf y Keras (cuatro entradas nuevas en la bibliografía). Umbral y margen definidos antes de usarse (diagrama conceptual y Configuración). Recall y precisión del modo rápido dichos en palabras. TAR y FAR quitados del párrafo del orden de colores, que va antes de su definición. Coordenadas de la plantilla en tabla (`tab:plantilla`), sin punto y coma. "Las aplicaciones revisadas" y "la norma" nombradas (VisioFace, Be My Eyes, Ley 1581). La tabla de niveles remite a donde se explican sus filas. Lista de control en cero salvo un "muy" descriptivo. Reglas nuevas en la lista de control de `correcciones_recurrentes_revisor.md`.
- **2026-11-20. #1 atendido.** CFP-FP definido con paréntesis y explicado en el Cap. 2. De paso, IJB-B, IJB-C, RFW, STT y API pasaron de la forma "por …" a la forma con paréntesis.
- **2026-11-20.** El requerimiento de memoria RAM mínima se quitó del libro por decisión del autor (no hay medición). Los no funcionales quedan con plataforma, almacenamiento y versiones.
- **Queda.** Taiga (autor). Los capítulos 1 y 2 no se releyeron completos como evaluador externo.

## Comentarios

Estado: [ ] pendiente, [x] atendido.

### Capítulos 1 y 2

| # | Pág. | Texto marcado | Comentario | Causa | Fase | Respuesta o fuente |
|---|---|---|---|---|---|---|
| 1 | 20 | CFP-FP | definir | C2 | 5 | Sigla entre paréntesis y cita en la primera aparición |

### 3.2 Diseño del aplicativo móvil

| # | Pág. | Texto marcado | Comentario | Causa | Fase | Respuesta o fuente |
|---|---|---|---|---|---|---|
| 2 | 36 | Requerimientos no funcionales | Faltan versiones de librerías, frameworks y redes, memoria y almacenamiento mínimos | C1 | 4 | Versiones del `build.gradle` de la app. RAM y almacenamiento los mide el autor en el teléfono (ver Pendientes) |
| 3 | 36 | CameraX, ML Kit, OpenCV, MobileFaceNet | ref?? | C2 | 5 | Citar en la primera aparición del Cap. 3 |
| 4 | 37 | Room | ref?? | C2 | 5 | Ya existe la entrada de Room en la bibliografía, citarla |
| 5 | 38 | Tabla de historias de usuario | Falta columna de criterios de aceptación | C1 | 4 | `userstories.csv` de Taiga |
| 6 | 38 | Taiga | ref?? | C2 | 5 | Citar |
| 7 | 39 | Diagrama de navegación | Figura 3.3 primero y luego el texto | F | 4 | Mover la figura |
| 8 | 39 | Texto del diagrama | Numerar la Fig. 3.3 y explicar con esos números | F | 4 | Números en negro y blanco |
| 9 | 40 | Fig. 3.3 | Letra muy pequeña | F | 4 | Rehacer la figura |

### 3.3 Implementación, módulos

| # | Pág. | Texto marcado | Comentario | Causa | Fase | Respuesta o fuente |
|---|---|---|---|---|---|---|
| 10 | 41 | Kotlin para Android | ref?? | C2 | 5 | Citar |
| 11 | 41 | Módulo de configuración | Resaltar en la figura lo del texto, con números | F | 4 | Capturas numeradas |
| 12 | 43 | Módulo de documentación | Igual | F | 4 | Capturas numeradas |
| 13 | 43 | (nota) | Los párrafos que están después de la figura van aquí | F | 4 | Mover párrafos |
| 14 | 44 | Módulo de reconocimiento facial | Resaltar en la figura con números | F | 4 | Capturas numeradas |
| 15 | 45 | "Por dentro, Visión sigue el flujo de la" | "El algoritmo de reconocimiento facial sigue el pseudocódigo mostrado en Algoritmo 3.1" | F | 4 | Redactar así |
| 16 | 45 | Figura 3.7 | Cambiar por pseudocódigo | F | 4 | Algoritmo de Visión |
| 17 | 47 | Figura 3.8 | Cambiar a pseudocódigo | F | 4 | Algoritmo de presencia |
| 18 | 47 | "Un rostro empieza sin confirmar. Pasa a presente…" | No entiendo qué dice | C5 | 4 | Definir los estados antes de usarlos, y que el pseudocódigo los muestre |
| 19 | 48 | Módulo de registro y gestión | Resaltar en la figura con números | F | 4 | Capturas numeradas |
| 20 | 48 | "el camino normal" | la secuencia ideal | C5 | 4 | Reemplazar |
| 21 | 48 | "el registro no avanza" | ¿Y en este caso qué pasa? | C5 | 4 | Decir qué hace el aplicativo (mensaje, reintento) |
| 22 | 48 | Figura 3.10 | Cambiar por pseudocódigo | F | 4 | Algoritmo de registro |

### 3.3.5 Proceso de reconocimiento facial

| # | Pág. | Texto marcado | Comentario | Causa | Fase | Respuesta o fuente |
|---|---|---|---|---|---|---|
| 23 | 51 | Título de la sección | Organizar por secciones, selección de modelos, prueba de modelos y una por cada prueba | C3 | 2 | Esqueleto nuevo |
| 24 | 51 | Párrafo inicial (cuatro pasos) | Adicionar pseudocódigo con el algoritmo y explicar más en detalle | C1, C3 | 2, 3 | Algoritmo general al inicio |
| 25 | 51 | SCRFD, BlazeFace, Haar Cascade | ref?? | C2 | 5 | Las citas existen en la Tabla 3.5, ponerlas en el texto |
| 26 | 51 | "20 % del ancho" | ¿De dónde se sacó esto? | C4 | 3 | Era el mínimo de la app (`FRACCION_MINIMA_ROSTRO` = 0,20, exp. 1b). Ver Pendientes |
| 27 | 51 | "BlazeFace, a la derecha" | Citar con a), b) | F | 3 | Subfiguras |
| 28 | 51 | "a la izquierda" | Lo mismo | F | 3 | Subfiguras |
| 29 | 51 | Tabla 3.5 | ¿Qué tiene? ¿Cómo se obtuvo? | C1, C4 | 3 | Plantilla de experimento. 3226 fotos de WIDER FACE val, 524 rostros ≥ 20 %, IoU ≥ 0,5, umbral 0,5 |
| 30 | 51 | "BlazeFace muestra lo que se sacrifica…" | Mejore la redacción, no se entiende | C5 | 3 | Decir el dato y su consecuencia sin metáfora |
| 31 | 52 | Fig. 3.12 | a), b) en cada figura y citarla así | F | 3 | Subfiguras |
| 32 | 52 | "ML Kit es además el único que entrega todas las salidas…" | No se entiende | C5 | 3 | Explicar qué salida usa cada paso posterior |
| 33 | 52 | "por eso es el detector del aplicativo" | Análisis detallado de todos los parámetros, está muy básico | C1, C4 | 3 | `decisiones.md` paso 1 y 2. Añadir tamaño y latencia (exp. 6) |
| 34 | 52 | "No publicados" (Tabla 3.6) | Hay que consultar esto | C4 | 3 | Ver Pendientes |
| 35 | 53 | EdgeFace-XS, GhostFaceNet, MobileFaceNet | ref?? | C2 | 5 | Citar |
| 36 | 53 | "bases" | datasets? | C5 | 3 | Usar "datasets" |
| 37 | 53 | "detectados con SCRFD" | ¿No era ML Kit? No entiendo | C3, C5 | 3 | Explicar. ML Kit solo corre en Android. SCRFD da los cinco puntos de la plantilla de entrenamiento (nariz en la punta), así la única variable es el extractor (README del lab) |
| 38 | 53 | TAR | ref?? definir | C2 | 3, 5 | Definir y citar |
| 39 | 53 | FAR | Lo mismo | C2 | 3, 5 | Definir y citar |
| 40 | 53 | "Los…" | "Como se observa en la Tabla 3.7, los…" | C5 | 3 | Redactar así |
| 41 | 53 | "(Tabla 3.7)" | Quitar | C5 | 3 | Quitar |
| 42 | 53 | "teléfono" | teléfono inteligente | C5 | 3 | Reemplazar |
| 43 | 53 | "no" | lo cual no | C5 | 3 | Reemplazar |
| 44 | 53 | "su conversión no se logró completar" | ¿Por qué? ¿Cuál fue la razón? | C4 | 3 | onnx2tf falló (mayo de 2026). Ver Pendientes |
| 45 | 54 | "más parejo, … menos" | ¿Menos que qué? | C5 | 3 | Completar la comparación |
| 46 | 55 | Párrafo de la regla de decisión | Moverlo antes de la Fig. 3.14 | C3 | 2 | Va en el algoritmo |
| 47 | 55 | "En la Figura 3.15" | Mencione primero el objetivo de la figura | C5 | 3 | Abrir con el propósito |
| 48 | 55 | Pares a 0,63 y 0,79 | ¿Cuántas veces se hizo? Describir el experimento | C4 | 3 | Son cuatro pares ilustrativos de LFW, no un experimento. Decirlo y remitir al experimento de calibración |
| 49 | 55 | "La regla, fijada antes de ver los resultados…" | No se entiende | C5 | 3 | Definir registrado, desconocido, FPIR y TPIR antes de la regla |
| 50 | 55 | "Si dos opciones reconocen lo mismo…" | No se entiende | C5 | 3 | Ídem, con un ejemplo |
| 51 | 56 | "margen de 20 %" | ¿Hacia arriba y abajo? ¿Por pasos? ¿Qué resolución? | C4 | 3 | Umbral de 0,40 a 1,00 con paso 0,01 (61 valores). Margen 0, 5, 10, 15, 20 y 25 %. 366 combinaciones (`07_calibracion/correr.py`) |
| 52 | 56 | "la combinación que más registrados reconoció…" | No se entiende | C5 | 3 | Explicar la división en mitades (semilla 0) antes del resultado |
| 53 | 57 | Párrafo 99,7 % y 0,62 % y umbral 0,60 | Redactar mejor | C5 | 3 | Separar en oraciones, una cifra por idea |
| 54 | 57 | "margen" | ???? qué es esto | C2 | 2, 3 | Definir en el algoritmo, con fórmula |
| 55 | 57 | "El margen casi no cambia…" | No se entiende | C5 | 3 | Tabla o frase por margen (`por_margen` en `07_calibracion.json`) |
| 56 | 57 | Comprobación por grupo de FairFace | No se entiende | C5 | 3 | Subsección propia con la plantilla |
| 57 | 57 | Figura 3.17 | Usar a) o b) | F | 3 | Subfiguras |
| 58 | 58 | "pasos que la simulación no tenía…" | No se entiende | C5 | 3 | Queda resuelto al describir el algoritmo primero |
| 59 | 58 | "El procesamiento sigue tres pasos…" | Esto debe ir en el algoritmo al inicio de la sección | C3 | 2 | Mover al algoritmo |
| 60 | 58 | CameraX 640×480… Fig. 3.18 | Lo mismo con la Fig. 3.18 | C3 | 2 | Mover al algoritmo |
| 61 | 58 | Recall 90,3 % y precisión 93,1 % del modo rápido | ¿De dónde se obtuvieron? | C4 | 3 | `01b_rostros_grandes.json` ("ML Kit fast"), mismo protocolo que la Tabla 3.5 |
| 62 | 58 | (nota) | De aquí hacia abajo es procedimental, otra sección antes de los modelos, parte del algoritmo | C3 | 2 | Esqueleto nuevo |
| 63 | 59 | "Las detecciones que no traen los cinco puntos" | ¿Cuáles? | C5 | 3 | Nombrar los cinco puntos y cuándo faltan |
| 64 | 59 | Alineación por mínimos cuadrados | Detallar el formalismo | C1 | 3 | Ecuación de similitud de Umeyama, plantilla y matriz |
| 65 | 59 | Canales rojo, verde y azul | No se entiende | C5 | 3 | Explicar por qué importa el orden (hallazgo BGR del exp. 3) |
| 66 | 59 | Fusión de embeddings | ¿Cómo se relaciona con lo anterior? Desconectado | C3, C5 | 2, 3 | Paso del algoritmo con su propósito |

### 3.4 Conclusiones

| # | Pág. | Texto marcado | Comentario | Causa | Fase | Respuesta o fuente |
|---|---|---|---|---|---|---|
| 67 | 60 | Requerimientos no funcionales y simulación con 10 personas | Insuficiente, detallar los resultados cuantitativos de la selección del modelo | C1 | 3 | Cifras de detector, extractor, umbral y grupos |

Las anotaciones del PDF que no aparecen aquí son el mismo comentario repetido (por ejemplo, varios "ref??" sobre un mismo modelo) o marcas sin texto.

## Pendientes que necesitan al autor

1. **Origen del 20 %.** Era el mínimo de la app cuando se diseñó el exp. 1b. Hoy la app usa 15 % (`ConfiguracionProducto.kt`). Justificación posible, a 640 píxeles de ancho el 20 % son 128 píxeles, por encima de los 112 de entrada del extractor, así que el rostro no se amplía. ¿Se usa ese argumento?
2. **Parámetros de ML Kit.** Google no publica la arquitectura ni el número de parámetros. Opciones, escribir "Google no los publica" con cita a la documentación, o informar el tamaño del modelo dentro de la librería.
3. **Fallo de EdgeFace-XS.** El laboratorio solo registra "onnx2tf falló (mayo de 2026)". ¿Recuerdas el error (operación no soportada, forma dinámica)?
4. **Teléfono donde corrió ML Kit.** Modelo y versión de Android (marcado PENDIENTE en el `.tex`).
5. **RAM y almacenamiento mínimos.** Medir en el teléfono con el Profiler de Android Studio (memoria en Visión con el modelo cargado) y el tamaño instalado en Ajustes, Aplicaciones.
