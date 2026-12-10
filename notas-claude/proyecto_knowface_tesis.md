---
name: proyecto-knowface-tesis
description: Contexto del trabajo de grado (Univalle) sobre reconocimiento facial con retroalimentación de audio para personas con discapacidad visual
metadata: 
  node_type: memory
  type: project
  originSessionId: 3756ebb2-77cb-458b-b072-9637bebee9b8
  modified: 2026-12-01T21:54:56.262Z
---

**2026-12-09: pasada de consistencia entre capítulos** (lectura completa como evaluador). Corregido: (1) "anunció todas las fotografías en menos de 1 s" chocaba con las dos sin aviso; ahora dice "cada nombre correcto y cada aviso de desconocido" en Cap. 4, Cap. 5 y Resumen, porque en D_9432 dijo "no conozco" a los 349 ms y "Julia" a los 1538 ms (calculado con voz.txt y reloj.txt, por_foto.csv no lo trae; el Cap. 4 ya lo cuenta). (2) Las fotos ideales se eligieron con ML Kit sobre los archivos (mlkit_*.csv), no por la cámara, y eso explica la sin detección y la descartada por pose. (3) En la calibración quedó fuera "la fusión de las comprobaciones", el prototipo sí se fusionó. (4) Cap. 5 compara con "la más alta de las que informan reconocimiento por nombre" (Sanjar 95,64 % queda fuera, como en el Cap. 4) y la distinción es medir los desconocidos con nombre, no avisarlos. TalkBack sin probar declarado en las conclusiones del Cap. 4 y en el primer trabajo futuro. El autor dejó como están el RF de Configuración con solo dos ajustes probados y "lecturas" en el Cap. 4.

**2026-12-06: corrección V5 en curso** (`recursos/correcciones_V5_inventario.md`, 28 anotaciones). Fases 3 y 4 hechas. La 3.3.5 quedó con Selección de los modelos primero, las cuatro pruebas y el Algoritmo al final, y la regla de decisión abre la prueba de calibración. Los cinco algoritmos pasaron a pseudocódigo formal. Esto reemplaza el lenguaje llano del 2026-12-01, que el revisor rechazó en la V5. El banco del Cap. 4 se queda con diez personas, pero hay que redactarlo sin ambigüedad. No hay fotografías propias para las figuras de los filtros. Desde el 2026-12-06 este PC (Linux) compila. Se usa pdflatex, luego biber en la carpeta de salida con BIBINPUTS apuntando a libro/, y dos veces más pdflatex. fontawesome5 está en ~/texmf. armar_figuras.py usa DejaVu como respaldo en Linux, y las figuras finales se arman en Windows con Calibri.

**2026-12-01: pasada de `libro/comentarios mios.pdf`** (lectura propia del autor, 29 anotaciones; respaldo en `libro/respaldos/respaldo_2026-12-01_antes_comentarios_mios/`). Los antecedentes ya no hablan de "conjunto cerrado/abierto" (el autor prefiere "detecta o no cuándo una persona no está registrada"; la tabla dice solo "No"). El marco teórico ya no nombra a DimeQuién (salió el párrafo VisioFace/Be My Eyes del acompañante) ni explica cómo combinar cuadros. Los Algoritmos 3.1, 3.2 y 3.4 se reescribieron con la forma del 3.3 (registro), que es la que el autor entiende: pasos en orden, lenguaje llano, sin funciones ni "lectura". Confirmado en FaceAligner.kt que la app usa Umeyama por mínimos cuadrados sin RANSAC (ecuaciones 3.2 y 3.3 correctas). Después el autor pidió el mismo lenguaje en la comparación del Cap. 4 (tab:comparacion-antecedentes), porque ahí le importa el caso de uso. Aza y VisioFace dicen "Siempre, no detecta a quien no está registrado". El término queda solo en el marco (Tabla 2.2) y en la historia de usuario del anexo de Scrum en el Cap. 3.

**2026-12-01 (cierre del día): huellas de estilo en 3.2 y 3.3.** Aplicado: Configuración sin la plantilla repetida ("fija cuánto", "hace lo contrario", "El valor por defecto es"), definiciones de TalkBack, Scrum, Taiga, Kotlin, manifiesto, región viva, CameraX y ML Kit con formas variadas, aperturas de Configuración y Visión cambiadas. Episodio real escrito en la intro de 3.3 (confirmado por el autor): al principio el reconocedor del teléfono hacía todo, confundía palabras cortas y no siempre funcionaba sin conexión, y los comandos pasaron a Vosk; los nombres se quedaron en el reconocedor porque el modelo pequeño de Vosk no conoce nombres propios. También se agregó que si Vosk no está listo los comandos vuelven al reconocedor (ConversacionVoz.kt). El episodio del orden de colores se probó y el autor lo quitó: en Extracción se explica solo la forma correcta (RGB) y la medición, sin contar el error. Solo ha existido UNA versión del aplicativo: no escribir "primera versión" ni "versión anterior" de la app, sino "durante el desarrollo". "Para que" de Gestión: se quitó el de "cinco en cinco"; se conservan editar con el mismo paso del registro y confirmar con "eliminar" (decisiones reales, según el autor).

**2026-12-01 (noche, después): libro contra el código.** En la copia de la app (24 nov) el log seguía activo; el autor lo quita del código después (el libro ya dice dos tablas). Aplicado en el libro: salió la justificación falsa de Android 8.1 (tensorflow-lite-gpu 2.16.1 pide API 19, ninguna dependencia pide más de 21), fusión en Visión usa el embedding actual si no hay resultado (`?: visto`), sin promesas de batería ni de "reconoce antes" (no se midieron), oración de allowBackup="false" y reglas de extracción (la base no está cifrada), conclusiones de 3.4 con "se diseñó para usarse con TalkBack" y "configurado para Android 8.1". Tareas del autor: quitar el log, cambiar margenMinimo = 0.15f por 0.20 en verify, corregir el comentario del minSdk, actualizar Taiga para que coincida con la tabla de historias (varias no existen allá) y luego decidir si se activa el anexo de sprints. Resueltos después con respuesta del autor: la simulación no aplicó el filtro de calidad (mínimos ajustados con cuadros del teléfono, fotos de LFW/FairFace recortadas y comprimidas, y la prueba calibraba la distancia con el filtro de pose); el 15 % por defecto se eligió con el teléfono en la mano para no acercarse tanto, y el libro reconoce que 15-20 % no está en la Tabla de detectores y que esos rostros se amplían a 112 px.

**2026-12-01 (noche): auditoría de patrones de IA** (preocupación del autor, respaldo en `libro/respaldos/respaldo_2026-12-01_antes_patrones_ia/`). Cifras y conteos cuadran entre capítulos, los 14 RF tienen caso en el Cap. 4, la tabla de RNF del Cap. 4 declara lo no probado. Aplicado: quitadas "Lo que distingue a DimeQuién es otra cosa" y "Estas dos no son simulaciones"; "el error más grave" queda solo en la selección de modelos; "así que" de 32 a 8 en el libro. Se quitó la Ec. del mínimo de la alineación (pedido del autor). Pendiente que el autor responda: por qué la simulación de calibración no aplicó el filtro de calidad (el texto dice "pasos que no dependen del video", engañoso) y por qué el valor por defecto es 15 % si la prueba de detectores midió con 20 %. Sugerido al autor reescribir con su voz intros y cierres de capítulo (ritmo de Cap. 2 y 3 muy uniforme, 71-72 % de oraciones de 10 a 30 palabras).

**2026-12-01 (cierre): revisión externa hecha por IA evaluada y aplicada en parte.** Aplicado: 15 RF en el Cap. 5 (decía 14), filas de la Tabla de niveles con los nombres de Avanzado de la app (strings.xml config_etiqueta_*), "1 de 1 rostro" (casos.py corregido, el PDF del libro parchado porque TensorFlow está bloqueado por Control de aplicaciones), oración del prototipo de 3 fotos y del modo preciso frente al rápido en la calibración, fusión "60 % redondeado", "por ejemplo," con comas, editar/eliminar "en el detalle de una persona", "Parlante o audífonos" en la Fig. 3.1, caption "Diagrama de la base de datos". Capturas: armar_figuras.py ya no reduce la resolución (guardar a K), registro en dos filas, navegación con el Usuario encima de la carga, anchos en el .tex (inicio, configuración y gestión al ancho completo, Visión 0,75, registro 0,58). Respaldo de figuras en `libro/respaldos/respaldo_2026-12-01_antes_figuras_grandes/`. Rechazado: dos puntos, internet en minúscula, códigos RF, ML Kit en la Tabla 3.1, reorganizar 3.3.5, recortar cifras de 3.4, sacar Versiones de los RNF, atajos en la navegación, sprints. Quedan a decisión del autor: Android 13 en Plataforma, Sensibilidad frente a Exigencia, DiCaprio. Después el autor quitó el RF de TalkBack (repetir y pausar), así que vuelven a ser 14 RF (Cap. 5 dice 14). El RF de Configuración sigue en uno "por ahora". Separarlo en cuatro exige que el autor pruebe en el teléfono Exigencia y Rendimiento, porque el caso del Cap. 4 solo comprueba velocidad y sensibilidad.

**2026-12-01 (después): pasada de legibilidad de 3.2 y 3.3, muestra en 3.3.3** (Módulo de reconocimiento facial). El autor siente 3.2 y 3.3 difíciles de leer y pregunta si lo de 3.2 es diseño. Diagnóstico entregado: en 3.2 no es diseño el "cómo" del bloque de voz/TalkBack/gestos/permisos (Vosk, Android 13, región viva) ni el párrafo del manifiesto; la tabla de versiones encajaría al inicio de 3.3. Causas de la dificultad: >15 términos propios, parámetros internos en los módulos, excepciones pegadas al caso normal, cifras repetidas de tablas, frases a la defensiva, datos antes que su propósito. En 3.3.3 "lectura" pasó a "comprobación"/"resultado" (también en la Tabla de niveles). Alg. 3.2 con salida si el rostro se pierde sin confirmar (verificado en PresenciaManager.kt) y Alg. 3.3 con "en cualquier paso, si el usuario sale…" como primera línea. El autor aprobó la muestra y se aplicó al resto (respaldo en `libro/respaldos/respaldo_2026-12-01_antes_legibilidad/`). El "cómo" de voz (Vosk, dictado Android 13, región viva) y el párrafo del manifiesto pasaron a la intro de 3.3. En 3.2 quedó lo que el usuario hace y oye, con las tablas de palabras y gestos. Configuración, Registro, Detección, Extracción (orden de colores), Fusión y Calibración se reescribieron con propósito primero y excepciones después. La tabla de versiones sigue en 3.2 porque el revisor pidió versiones en los RNF. Sin tocar: pruebas de detectores, extractores y grupo demográfico, documentación, gestión, ecuaciones de alineación (las pidió el revisor) y decisión.

**2026-12-01: pasada de `libro/comentarios_varios.txt`** (evaluador simulado por IA sobre la intro del Cap. 1 y el Cap. 3, no es del revisor; respaldo en `libro/respaldos/respaldo_2026-12-01_antes_comentarios_varios/`). Rechazado por chocar con reglas: internet en minúscula, dos puntos o punto y coma, "(véase Sección X)", cierre que enlace al Cap. 4, cursivas para pantallas. Decisiones del autor: las cifras de Sensibilidad salen de 3.3.1 (solo la diferencia en palabras), la Tabla 3.1 quedó solo con bibliotecas y frameworks (sin ML Kit ni MobileFaceNet, porque los RNF son condiciones de software y hardware), nuevo RF "Con TalkBack, repetir el último anuncio y pausar los anuncios automáticos" (también en la tabla de conclusiones, que ahora dice "se atienden"). NO atender: modo rápido de ML Kit sin prueba propia, DiCaprio y nombres de prueba en capturas, edad de FairFace. La Fig. 3.1 ya no dice OpenCV (la app no lo usa). Biber está bloqueado por Control de aplicaciones de Windows (DLL en la caché PAR), el autor debe correrlo para renumerar las citas del Cap. 1.

**Rutas tras la limpieza del 2026-11-03:** los docs viejos de `recursos/` (alineacion_libro_vs_codigo/laboratorio, diseño_del_libro, hallazgos e investigacion_pendiente del Cap. 2, borrador_antecedentes) están en `recursos/historico/`; siguen en `recursos/` correcciones_recurrentes_revisor.md, criterios_de_escritura.md, Manual de estilo, anteproyecto y referencias. Los respaldos del libro, los PDF de entregas viejas (`entregas/libro_2026-09-24.pdf`, `libro_2026-10-13.pdf`) y las figuras sin uso están en `libro/respaldos/`. En el laboratorio ya no existen 01_libro ni 05_modelos (modelos en `final/modelos`); `final/PARA_EL_LIBRO.md` pasó a `final/historico/`.

**2026-11-05: decisiones tras tres auditorías externas (técnica, editorial, lector de trabajo social).** NO hacer: Resumen, Diseño y Observaciones del Cap. 3 por ahora; repetición de 1,9 millones; historial log (se queda como está); menores, Scrum de una persona y personas usuarias como limitación (el Cap. 4 lo cubre, sin declararlo limitación); ML Kit en tabla de detectores del Cap. 2; quitar Tabla 1.1; referencias Zhao/Branham. SÍ: "ninguna resuelve a la vez" (hecho), variante InsightFace de MobileFaceNet en Cap. 3 (hecho), consentimiento = fechaRegistro de la persona (la cámara no enciende sin autorización), párrafo de uso real (audífonos, edad, oclusiones, estrategias propias) en el Cap. 5, autonomía frente a independencia, cifra DANE/RLCPD si es confiable, y las correcciones del bloque 2 revalidando contra la referencia real las que salen de referencias. Bloque 2 aplicado el mismo día (respaldo en `libro/respaldos/respaldo_2026-11-05_antes_bloque2/`). Verificado en los PDF: Kumar et al. y Ngo et al. SÍ anuncian al desconocido (Ngo deja pedir edad/género/emoción con otro botón), Sanjar NO tiene audio (mejora futura), Mekonnen no describe qué hace con el desconocido (N/A correcto), MSKFaceNet solo registra entradas y salidas. Ahora "tres de los ocho" fallan ante el desconocido y "siete de las ocho" tienen voz. Leyes 1346/2009 y 1618/2013 en `sec:discapacidad`.

**2026-11-10: títulos de 3.6 por función** (decisión del autor): Procesamiento de cada rostro, Interacción por voz y gestos, Reconocimiento de personas, Seguimiento de la presencia, Registro de personas, Gestión de personas, Configuración, Menú de inicio y Guía. Etiquetas sin cambio. En la prosa ya no se dice "pipeline común".

**2026-11-10 (auditoría como jurado): riesgos bajos y parte de los medios aplicados.** Seeing AI SÍ anuncia en vivo a la persona registrada (tutorial Lighthouse Guild, `fala2026seeingai`, cita oficial ahora seeingai.com). El Cap. 1 ya no dice "solo cuando el usuario lo pide", la diferencia es "dedicada a reconocer personas sin INTERNET, con registro guiado que pide autorización" (lo de que Seeing AI no tiene paso de autorización falta confirmarlo en la app). Scrum: se probó figura propia `fig-scrum.png` (figura_scrum) y el autor prefirió volver a la del anteproyecto (Ausum), no volver a proponerlo. Flujo de Visión con 15 % en el primer rombo y regreso "Siguiente cuadro". Margen con una sola persona registrada = solo umbral (IdentityMatcher, segunda == null). 2.3.9 sin "el aplicativo" ni "deficiencia visual grave". El ajuste "Sensibilidad (Normal/Estricta)" pasó a llamarse "Certeza (Normal/Alta)" en el libro, para no chocar con Exigencia Estricto. Falta que el autor lo cambie en la app y repita la captura de Configuración. Riesgo alto 2-4 aplicados el mismo día: tab:lab-configuracion ahora tiene columnas "En la evaluación con fotografías" y "Por defecto en el aplicativo" (tablas_libro.py, verificado en la app). La simulación del exp. 7 usó ML Kit preciso y el MISMO filtro de pose de la app (30/20/25, ojos 0,4), sin filtro de calidad ni fusión, prototipo de 3 fotos. El filtro descarta 14 de cada 100 fotos de LFW (10 por ojos cerrados). Certeza Alta 0,60: TPIR 99,2 %, FPIR peor grupo 0,37 %. N en el libro: WIDER val 3226 fotos y 524 rostros ≥ 20 %, LFW 6000 pares, CFP-FP 7000. PC del lab = AMD Ryzen 5 8500G. Falta el modelo del teléfono donde corrió ML Kit (comentario PENDIENTE en 3.4.1). Después, segunda auditoría externa: aplicados VisioFace (escanean antes de entrenar), "registra cuándo se dio", "bases distintas de las de evaluación", modo rápido 93,1 % de precisión (cita mlkitface "favorece la velocidad"), descarga del dictado la hace el servicio de voz, independencia → autonomía, WCAG desarrollada + Pausar anuncios, intro de Antecedentes alineada con la síntesis, "con su autorización", pulido, y repaso completo contra correcciones_recurrentes_revisor (oraciones > 45 palabras partidas, siglas TTS/fps/API/IJB). csquotes no instalado (tlmgr pide update --self). NO aplicados por decisión del autor: Resumen oculto, "sin el sentido de la vista", citas débiles Cap. 1, Android 8.1, lección 4 con TalkBack. Pendientes de la auditoría aún sin pedir: DiCaprio, proceso de desarrollo sin figura, licencias, antecedentes nacionales.

**2026-11-10 (último): libro en máximo tres niveles de título** (respaldo en `libro/respaldos/respaldo_2026-11-10_antes_tres_niveles/`). Se conserva la plantilla del director (2.1 Introducción, 2.2 Antecedentes, 2.3 Marco teórico, 2.4 Observaciones, igual que Orozco, Lab remoto y Chávez), con 12 temas planos bajo 2.3 como Orozco. Video sin subtítulos, Discapacidad + acompañante juntos, salió el envoltorio "Herramientas para el desarrollo" (Android 2.3.11 lleva `sec:desarrollo`). Cap. 3, Pipeline común sin subtítulos, decisión dentro de Visión, Presencia = 3.6.4. main.tex con secnumdepth y tocdepth en 2. Los números viejos que citan las notas de abajo (2.2.x, 3.6.1.x) ya no valen.

**2026-11-10 (cierre): revisión de consistencia Cap. 3 frente al libro aplicada** (respaldo en `libro/respaldos/respaldo_2026-11-10_antes_consistencia_cap3/`). El autor autorizó cambiar un RF: "No repetir el anuncio mientras las mismas personas sigan frente a la cámara" (antes "una sola vez"). La app real está en `C:\Users\diego\Documents\android\app` (no en el repo). Verificado ahí: el manifiesto quita INTERNET con tools:node="remove", ML Kit empaquetado, Vosk en assets, TTS siempre QUEUE_FLUSH, dictado pide triggerModelDownload al servicio de voz del teléfono, y las tablas log no guardan imágenes ni embeddings. Todos los captions del Cap. 3 y de tablas/lab-* llevan ahora [corto]{largo.} como los Cap. 1 y 2 (tablas_libro.py también). Cap. 2 ganó `\section{Introducción}`. Cifras de 4 dígitos sin punto (4393).

**2026-11-10 (noche, después): 3.6 reorganizada por módulos** (pedido del autor). 3.6.1 Pipeline común (captura y detección, pose/alineación/calidad, extracción y fusión), 3.6.2 Voz, gestos y TalkBack (transversal, con dictado de nombres y TalkBack recortado a lo esencial), 3.6.3 Visión (con Decisión de identidad y Presencia), 3.6.4 Registro (con nuevo `fig-flujo-registro.png`, `figura_flujo_registro`), 3.6.5 Gestión, 3.6.6 Configuración, 3.6.7 Menú y Guía. Ahora hay dos diagramas de flujo (Visión y Registro), lo que revierte la decisión de "uno solo". Navegación (Fig. 3.10) rehecha a lo ancho al estilo de Laboratorio remoto. Flechas de bloque blancas con borde negro. La app re-anuncia la frase completa con varias personas y "la app es la que es", así que el libro lo dice en Visión. Tabla de criterios de interacción descartada. Respaldo previo en `03-capitulo3_antes_modulos.tex`.

**2026-11-10 (noche): revisión de 3.5 y 3.6 aplicada** (respaldo en `libro/respaldos/respaldo_2026-11-10_antes_revision_3.5_3.6/`). Requerimientos (3.3) NO se tocan, pedido del autor. Salió el párrafo de capas (autor: no hace falta). Eliminar = se borra la fila, sin campo "activo" en el relacional (la app aún hace softDelete, lo cambia el autor). Pipeline en subsecciones Captura y detección / Pose, alineación y calidad / Extracción y decisión / Presencia, y el flujo de Visión separa pose → alinea → calidad → extrae (orden del código). Nueva `fig-alineacion.png` (`figura_alineacion`, recorte real con Umeyama). "Comprobación" y "lectura" quedaron definidas. Se agregaron varias personas en Visión, registrado leído primero como desconocido, velocidad de voz (0,75, 1, 1,25) y la razón de los valores por defecto frente a la 3.4 (redactada desde strings.xml, falta que el autor la confirme). Falta la captura de un desconocido en la Fig. de Visión (el autor no la tiene).

**2026-11-10 (después): diagrama conceptual ilustrado al estilo de Orozco Fig. 3.1**, por pedido del autor (quiere imágenes reales, no logos ni símbolos). Centro, foto de mano con teléfono (`figuras/recursos/mano-telefono.png`, aportada por el autor) con la captura real de Visión dentro. Alrededor, la imagen de la cámara, el rostro con recuadro y 5 puntos (SCRFD del lab, `recursos/cara05-scrfd.json`), Room como cilindro, monigote de usuario y foto de audífonos (`recursos/audifonos.png`). Flechas con verbos y bibliotecas como rótulo. La vista técnica quedó en el script como `figura_conceptual_tecnica`, sin uso. El autor también mandó dos fotos promocionales de Seeing AI (Microsoft). Se le dijo que no se usan (derechos, otra app, personas sin consentimiento). Decisión sobre citas: las imágenes sueltas dentro de un diagrama propio NO se citan en el pie, igual que en Laboratorio remoto Fig. 3.4 y Chávez Fig. 3.1. Solo se cita con "Tomada de" una figura completa ajena. La persona de ejemplo ahora es la foto original de DiCaprio (`recursos/persona-ejemplo.png`, puntos SCRFD en `persona-ejemplo-scrfd.json`) en vez de la captura de pantalla con moiré. Se cambiará cuando haya capturas con una persona real.

**2026-11-10: diagrama conceptual (3.5.1) rehecho como vista técnica**, al estilo de la Fig. 3.4 de Laboratorio remoto, para no repetir la Figura 1.1 (vista funcional). Tres columnas (hardware con íconos de línea dibujados en el script, bibliotecas, aplicativo con el logo real recortado de la pantalla de carga y una miniatura del Menú) y flechas con lo que viaja (imágenes, embedding, audio, comando, nombre dictado, toques, texto, voz, personas). Sin logos de internet (no hay para CameraX, Room ni Vosk, y son de color).

**2026-11-10: diagrama de navegación con miniaturas reales**, como la Fig. 3.1 de Laboratorio remoto, en el Diseño (3.5.3). Quedó con 6 pantallas (sin Detalle ni Nombre, que salen en registro y gestión) y flechas SIN etiquetas ni recuadro de atajos, por decisión del autor. El diagrama muestra la estructura, el cómo (voz, toque o gestos) lo explica sec:impl-audio. La Guía ganó una oración sobre lecciones en pantallas reales y el reintento.

**2026-11-10: las tablas log y log_rechazos NO van en el libro** (fueron de auditoría durante el desarrollo, no son parte de la solución). El diagrama relacional muestra solo personas (campo "embedding", no "embeddingFrontal") y configuraciones, y el diagrama conceptual ya no dice "historial".

**2026-11-10: valores por defecto cambiados por el autor** (aún sin commit). La app arranca en Exigencia Normal completa (cara 15 %, brillo 20, contraste 15, nitidez 40, se tapa 350 ms, 3 cuadros, 2 lecturas, ausencia 650 ms, ángulos 30/20/25) y Rendimiento Equilibrado (cada 1000 ms, 65 ms por 200 ms, 2 núcleos, ML Kit rápido). El libro ya usa esos valores en 3.4, 3.6 y las figuras de pipeline y presencia. La tabla lab-configuracion (modo preciso, 20 %) queda como lo elegido con fotografías, que corresponde a Alto rendimiento y Estricto. La copia de `android/` del repo NO está actualizada, el autor tiene la versión nueva aparte. Reemplaza la nota vieja de "Defaults = Alto rendimiento".

**2026-11-10: Configuración escrita** con capturas nuevas de `capturas/configuracion/` (fig-configuracion) y tabla de niveles Rendimiento y Exigencia sacada de ConfiguracionState.kt. La copia de `android/` es anterior a esas capturas (los nombres nuevos como "Luz mínima" no están en strings.xml), pero los valores de los niveles coinciden. RF de voz quedó "Recibir comandos por voz, y nombres por voz o por teclado". El autor da por hechos el borrado real del nombre y la eliminación del modo diagnóstico.

**2026-11-07: capturas reales en el Cap. 3.** `capturas/` (raíz, 48 PNG de la última versión) → recortadas en `libro/figuras/capturas/`. Cuatro figuras (inicio, Visión con etiquetas, registro como tira de pasos, gestión) hechas como PNG con `libro/figuras/capturas/armar_figuras.py` (PIL, Calibri, globos con colita, flechas de bloque azules), porque el autor pidió que parezcan hechas en PowerPoint y no generadas (TikZ con íconos fontawesome se veía "demasiado IA"). Bajo cada pantalla, entre comillas, lo que dice la app (de strings.xml, "Elige" se dice "Di"), y sobre las flechas lo que responde el usuario. Sin íconos. Luego se agregaron fig-pipeline y fig-presencia (cajas y conectores, mismo script). Los pasos del registro van como títulos con línea, sin recuadros de color, y nada en cursiva (pedido del autor). Sigue pendiente Configuración (el autor la arregla después). Verificado en código: Vosk reconoce solo los comandos. El nombre se dicta con el SpeechRecognizer local del teléfono (Android 13+, modelo es-US), y si no hay o falla 2 veces se escribe. El "burst" de 50 ms por 250 ms arranca cuando aparece un rostro nuevo. Voz y TalkBack va ahora al inicio de Funciones, con párrafo de permisos. Pseudocódigo de la lógica del pipeline queda por decidir. Mismo día: 3.5 Diseño escrito (diagramas conceptual, relacional con las 4 tablas de Room y de navegación, como Chávez/Orozco/Lab remoto) y Observaciones finales con tabla requerimiento → sección (al estilo de Orozco). Ojo, el softDelete de la app guarda "Nombre__eliminado_id_fecha", así que el nombre original sigue en la base, aunque el libro dice que se borra (lo corrige el autor en la app). Pendiente aceptado por ahora: repetir capturas con una persona real en vez de la foto de DiCaprio, y quitar el modo diagnóstico de la app. Respaldo en `libro/respaldos/respaldo_2026-11-07_antes_capturas/`.

**2026-11-05: 3.6 Implementación escrita** al estilo de Chávez (módulo por etapa o pantalla, sin nombres de clases, pedido del autor: no ser riguroso con el código). Dos subsecciones, Pipeline (detección, calidad y alineación con tab:impl-calidad, extracción, fusión y decisión, presencia) y Funciones (Menú de inicio y Guía, Visión, Registro, Gestión, Voz y TalkBack, Configuración con tab:impl-niveles). Ocho figuras como `\figurapendiente{...}` (macro con \providecommand en el propio 03), las hace el autor (capturas y diagramas). Ojo: la app no dice "se fue", pero al vencer la ausencia el recuadro de Visión cambia y se vuelve a leer ("No veo a nadie"). Defaults de la app = Alto rendimiento (modo preciso). Respaldo en `libro/respaldos/respaldo_2026-11-05_antes_implementacion/`.

**2026-11-04: pasada de registro del Cap. 2** (respaldo en `libro/respaldos/respaldo_2026-11-04_antes_registro/`). Antecedentes reescritos al tono del Cap. 3 (sin conectores de ensayo ni juicios sin cifra), FaceLiVT con su TAR en IJB-B/IJB-C (83,4/82,5 %, refs `whitelam2017ijbb`, `maze2018ijbc`), cadenas de oraciones dependientes unidas en el marco, párrafo de diferencia del acompañante movido al final, Cap. 1 sin "o ceguera". Luego, mismo día: salió Selvarathi y entraron a la tabla GhostFaceNet V1 y EdgeFace-XS (ahora 15 antecedentes, 8 aplicaciones + 7 modelos, "cinco de los ocho" no avisan del desconocido), los cinco modelos ligeros quedaron en dos párrafos sin mecanismos (más EdgeFace-XS y GhostFaceNet para enlazar con el Cap. 3), y la síntesis ya no compara exactitudes (contradecía la nota de la tabla). Cap. 1 (Introducción, Solución propuesta, Estructura) revisado igual el 2026-11-04, sin tocar Planteamiento ni Objetivos. Término elegido por el autor: "acompañante" (no "persona asistente"). Seeing AI se describe como "reconoce a personas que el usuario registra, pero solo cuando el usuario lo pide". La tabla de antecedentes se deja como está y la repetición tabla/prosa se mantiene a propósito (estilo del director).

Trabajo de grado en la Universidad del Valle (Ingeniería Electrónica), dirigido por Bladimir Bacca Cortés. Repo local sin git en `c:\Users\diego\Documents\trabajo de grado`, libro LaTeX en `libro/` (main.tex + capitulos/), compilado con TinyTeX (pdflatex + latexmk + biber).

La app es un aplicativo Android de reconocimiento facial 100% local (sin internet) con retroalimentación de audio, para que personas con discapacidad visual identifiquen personas conocidas/desconocidas en su entorno inmediato, con presencia sostenida en el tiempo y un protocolo guiado para registrar rostros nuevos. **2026-11-05: el app NO anuncia la salida** (decisión del autor, uso real = escanear el lugar un momento y guardar el teléfono). La presencia solo evita repetir el anuncio de quien sigue frente a la cámara. Ya se quitó la salida de los Cap. 1, 2 y 3. Los requerimientos de 3.3 quedaron como lista agrupada por categoría (Reconocimiento, Registro, Gestión de personas, Configuración, Interacción, y para los RNF Conectividad, Privacidad, Accesibilidad, Plataforma), sin códigos.

**Nombre de la app:** DimeQuién (ya usado en el Capítulo 1 al 2026-09-23). Historia previa, cuando aún no se decidía. Las cuatro finalistas que el usuario se llevó son SayFace, TellFace, KnowFace y DimeQuién. Se construyó un canvas de logo (variantes de ícono, wordmark y combinación) para "KnowFace" específicamente, con un ícono de rostro + marco de escaneo (estilo Face ID) + ondas de sonido, en paleta cálida (terracota/tinta) sin gradientes tipo "IA genérica" — ver artifact publicado en esta conversación si se retoma el tema de branding.

**Precedente de mismo director (Bladimir Bacca):** dos tesis del mismo director (Juan Camilo Chávez Castro, "LU-SEG", segmentación con robot móvil; y Juan Pablo Orozco Ríos, mapas 3D con sensor láser) NO le pusieron nombre de marca a su aplicativo, solo lo llamaron genéricamente "el aplicativo"/"el sistema". Otras dos tesis de inspiración sí bautizaron su producto (GeoBach, detección de baches; UROS API/APP, laboratorio remoto). El profe sí le pidió al usuario bautizar su app, a diferencia de esas dos tesis del mismo director.

**2026-11-10: vocabulario de voz en tabla** (`tab:impl-vocabulario`, en "Voz y convivencia con TalkBack"). Va por pantalla, con la palabra principal, algunos sinónimos y qué hace, sacado de ComandoVoz.kt, Atajo.kt y los fragmentos. Corrige el texto viejo ("vocabulario que significa lo mismo en todas las pantallas, sí, no, repetir y salir"). Vosk solo escucha las frases de la pregunta en curso. Ojo, sale de la copia vieja de android/; revisar contra la versión nueva del autor.

**2026-11-10: presencia verificada en PresenciaManager.kt.** Las 2 lecturas iguales y los estados (sin confirmar, presente, ausencia temporal, no presente) son solo para personas registradas. El desconocido se anuncia en cuanto aparece, una vez por rostro, y sale del conteo al perderse. La sección 3.6.1.5 se reescribió en el orden de los estados, el pie dice "de una persona registrada", y el flujo de Visión dice "Nombre, tras 2 lecturas iguales" y "¿Ya se anunció este rostro?". Después la Fig. de presencia pasó también a diagrama de flujo (`fig-flujo-presencia.png`, función `figura_flujo_presencia`), en el mismo estilo que el de Visión: rombos para 2 lecturas, 350 ms y 650 ms, y los estados como cajas. El de estados queda sin uso.

**2026-11-10: diagrama de flujo de Visión** (`fig-flujo-vision.png`, función `figura_flujo_vision`) reemplaza la fila de cajas del pipeline en `fig:impl-pipeline`. Tiene rombos para 3 cuadros, pose y calidad, umbral y margen, y confirmado en 2 lecturas sin anunciar, sin flechas de regreso. Se decidió hacer UN solo diagrama (Visión). El registro ya tiene su flujo de pantallas y no se separan detección, decisión ni mensajes. Nada de UML de secuencia ni de estados (las tesis del director no lo usan). Probablemente reemplaza el pseudocódigo del pipeline que estaba por decidir.

**2026-11-10: ajustes finales del día.** La Fig. 3.8 ahora incluye el registro ("Captura, y la registra si acepta"; Room "Consulta para reconocer y guarda a quien se registra") y su párrafo menciona la autorización. La Fig. 3.10 tiene punto de entrada (monigote Usuario → Pantalla de carga → Menú), como Usuario → navegador → login en Laboratorio remoto, con flechas vacías. "Christian" = autor de Laboratorio remoto y "Juan Pablo" = Orozco (JPO).

**2026-11-10: la figura de resumen del Cap. 1 (hoy Figura 1.2, `fig:resumen-solucion`) se rehízo** con `figura_resumen` del script (capturas/fig-resumen.png). Tiene la misma distribución y los mismos verbos que la del autor, en negro sobre blanco, con la mano y la pantalla real de Visión, y cierra los dos huecos (Cámara → Pipeline "Entrega imágenes" y "Ejecuta y recibe el resultado"). La original sigue en figuras/figura1.png. Patrón confirmado con Orozco, que tiene Fig. 1.3 con íconos y Fig. 3.1 con fotos.

**Figura 1.1 (resumen visual de la solución propuesta):** el usuario terminó optando por una versión tipo brochure hecha en una herramienta externa (no TikZ), guardada como `libro/figuras/figura1.png` e insertada vía `\includegraphics`. Muestra: Usuario → interactúa → Aplicación, que Utiliza la cámara (Captura → Personas), Ejecuta el pipeline de reconocimiento facial (Registra → Nuevas identidades / Reconoce → persona conocida o desconocida), y Gestiona la Base de datos (Almacena → identidades y configuraciones), con una flecha de vuelta Aplicación → Usuario etiquetada "Retroalimentación de audio". Quedan dos huecos de conectividad señalados y aceptados como pendientes por ahora (es solo un vistazo rápido tipo brochure): (1) Cámara/Personas no está conectado hacia el pipeline, (2) los resultados de Registra/Reconoce no se conectan de vuelta hacia la flecha de retroalimentación de audio. Se descartó una versión anterior en TikZ (con íconos de fontawesome5, nodo único "Teléfono" y flechas bidireccionales consulta/registra hacia el banco de datos) a favor de esta, por parecerse más al estilo de las tesis de referencia del mismo director (íconos, no solo cajas de texto).

**Capítulo 2 (Antecedentes) ya tiene un borrador maduro sin usar:** `recursos/borrador_antecedentes.pdf`, escrito al inicio del proyecto antes de existir `diseño_del_libro.md`/`investigacion_pendiente_capitulo_2.md`/`hallazgos_investigacion_capitulo_2.md`. Contiene 14 referencias `[1]`-`[14]` con tabla comparativa de 10 columnas, prosa con cierre evaluativo por antecedente, una subsección "1.1. Análisis" (síntesis de la brecha que llena KnowFace) y el arranque sin desarrollar de "1.2. Requerimientos funcionales". El 2026-09-13 se integró su contenido y sus pendientes (bibliografía faltante `[2]`-`[14]`, hallazgos posteriores no incorporados como Mekonnen 2025/Envision AI, dónde vive "Requerimientos funcionales", formato tipográfico de la tabla) como nueva sección en `diseño_del_libro.md` → Capítulo 2, antes de tocar la prosa del `.tex`. Aún no se ha escrito nada en `libro/capitulos/02-capitulo2.tex` (la sección "Antecedentes" ahí sigue vacía).

**Capítulo 2 (2026-09-13): estructura completa puesta y 2.2 Antecedentes redactada.**
`libro/capitulos/02-capitulo2.tex` ahora tiene el título de capítulo "Antecedentes y Marco Teórico"
y todos los títulos y subtítulos decididos en `diseño_del_libro.md` (2.1 Introducción vacía, 2.2
Antecedentes con subsecciones "Antecedentes" y "Datasets" ya redactadas, 2.3 Marco teórico con las
diez subsecciones a-j solo con título, 2.4 Observaciones finales vacía). La subsección "Antecedentes"
incluye la Tabla 2.1 comparativa de los 14 trabajos del `borrador_antecedentes.pdf` (en
`sidewaystable`, 10 columnas, `\scriptsize`) más los párrafos evaluativos por antecedente y el
análisis de síntesis, todo convertido a `\cite{}` en vez de los números `[1]`-`[14]` fijos del
borrador (así el número real que imprime biblatex-ieee depende del orden global de aparición, no del
orden dentro de esta tabla). Se agregó un párrafo puente citando Mekonnen et al. 2025 y Envision AI
(de `hallazgos_investigacion_capitulo_2.md` §8) como antecedentes más recientes, sin agregarlos como
filas nuevas de la tabla (opción elegida entre las dos que dejaba abiertas `diseño_del_libro.md`,
para no tener que resolver todavía la tipografía definitiva de la tabla). La subsección "Datasets"
cubre LFW/CFP-FP/WIDER FACE, el sesgo demográfico (Gender Shades) y el caso de retiro de MS-Celeb-1M
por Microsoft en 2019 (citado con un artículo real de Fast Company, verificado por WebSearch en esta
sesión porque el hallazgo previo no tenía URL confirmada). Se corrigió una inconsistencia del
borrador original, la referencia [4] la nombraba en prosa "Karshiev et al." pero los autores
listados eran Sanjar, Bang, Ryue y Jung, se usó "Sanjar et al." para que coincida con la entrada
bibliográfica. Se agregaron ~20 entradas nuevas a `referencias.bib` (una por cada antecedente citado
más los datasets). Se agregó `\usepackage{rotating}` a `main.tex` (necesario para `sidewaystable`) y
se descomentó `\input{capitulos/02-capitulo2}`. El libro compila limpio con `pdflatex`+`biber`
(26 páginas, sin citas ni referencias indefinidas, solo overfull hboxes cosméticos menores en
encabezados de tabla). Lo que sigue pendiente de 2.3 (Marco teórico, todas sus subsecciones) y 2.4
sigue sin redactar, solo tiene los títulos.

**Capítulo 2 (2026-09-16): 2.3 Marco teórico en progreso, subsecciones a-e escritas.**
De las diez subsecciones planeadas de 2.3 (a-j, ver `diseño_del_libro.md`), ya están redactadas en
`libro/capitulos/02-capitulo2.tex`: a (Métodos de detección facial: Haar Cascade, BlazeFace, SCRFD,
ML Kit, en lista con negrilla), b (Alineación facial: transformación de similitud de Umeyama), c
(Extracción de embeddings: pérdida ArcFace + MobileFaceNet/EdgeFace-XS/GhostFaceNet V1, en lista),
d (Reconocimiento en conjunto abierto: taxonomía de 4 familias + Scheirer et al. + regla de
decisión por umbral) y e (Métricas de evaluación: FAR/FRR/TAR/EER + DIR, estilo Tacán con fórmulas
simples). Faltan f (Gobernanza/ética de datos biométricos), g (Audio/accesibilidad), h (SCRUM,
pendiente decidir si se reconstruye backlog o se reconoce proceso informal), i (Desarrollo en
Android) y j (Selección del extractor/detector, cierre del capítulo).

Todas las subsecciones escritas siguen [[feedback-marco-teorico-estilo]] (agnósticas del propio
proyecto, sin mencionar "el laboratorio de este proyecto" ni nombrar KnowFace dentro de la teoría,
esas menciones quedan reservadas para las subsecciones de cierre como "j"). Se habían agregado 5
figuras placeholder (`\label`/`\caption` reales, recuadro "Figura pendiente" en vez de
`\includegraphics`) para dejar el gancho listo, pero el 2026-09-16 el usuario pidió quitarlas todas
(placeholders y referencias en línea) para poder entregar un avance de solo texto a los directores,
sin imágenes que aún no tiene. Quedó sin ese gancho por ahora, retomar
[[feedback-marco-teorico-estilo]] (última sección, sobre figuras) si se quiere reinstalar el patrón
más adelante cuando ya haya imágenes reales. El libro compila limpio con `pdflatex`+`biber` (32
páginas tras quitar las figuras). Se agregó
`\usepackage{amsmath}` a `main.tex` (necesario para `\text{}` dentro de las fórmulas) y ~15
referencias nuevas a `referencias.bib`, todas verificadas por WebSearch antes de citarlas (ISO/IEC
19795-1, NIST FRVT/NISTIR 8271, ArcFace, EdgeFace-XS, GhostFaceNets, GhostNet, Viola-Jones,
BlazeFace, SCRFD, Umeyama 1991, Adjabi et al. 2020, Scheirer et al. 2013, Wang et al. 2022).

El anteproyecto (`recursos/anteproyecto_ultima_version.pdf`) tiene tres figuras con buena fuente
académica reutilizables más adelante: el diagrama general del pipeline (detección→extracción→
clasificación) y la comparación conjunto cerrado/abierto, ambas de Adjabi et al. 2020 y Wang et al.
2022 respectivamente (ya citadas como fuente de las figuras placeholder de la apertura de 2.3 y de
"d", aunque las figuras placeholder ya se quitaron, ver nota arriba), y la taxonomía de 4 familias
de enfoques (holístico/geométrico/textura local/aprendizaje profundo, nombre corregido tras leer
el PDF de Adjabi et al. con `pdftotext`, no es "local" sino "geométrico"). Esa taxonomía se probó
primero como apertura de "d", pero el usuario notó que el tema (cómo se extrae información del
rostro) es el de "c" (Extracción de embeddings), no el de la decisión de identidad que cubre "d",
así que se movió ahí. El párrafo de "d" sobre conjunto cerrado también se recortó, la primera
mitad repetía lo ya dicho en "c" sobre cómo entrena ArcFace, se dejó solo la parte nueva (el
nombre "conjunto cerrado" y que por eso se descarta la capa de clasificación en producción).
La taxonomía, ahora en "c", resuelve el pendiente de dónde vive ese tema sin crear una subsección
propia (una de las tres opciones que dejaba abierta `investigacion_pendiente_capitulo_2.md` §4.3).
El resto de la prosa del anteproyecto (6.1, 6.2, 6.4) es demasiado genérica para reutilizar tal
cual en el libro.

Ver también [[feedback-puntuacion-tesis]] para la regla de puntuación del libro y
[[feedback-marco-teorico-estilo]] para el resto de las convenciones de redacción del Marco Teórico.

**Capítulo 2 (2026-09-23): 2.3 Marco teórico completo (a-j).** Se redactaron f (gobernanza, Ley
1581 + Resolución SIC 52185/2025 + Akter et al. 2020 sobre terceros frente a la cámara + ISO/IEC
24745), g (TTS vs. TalkBack, WCAG 2.2 criterio 1.4.2, lista habla/spearcons/iconos/earcons +
metaanálisis Nees y Liebman 2023), h (Scrum al estilo Christian/Machado, roles, artefactos,
eventos, agnóstico), i (Android completo, niveles de API, Kotlin, Gradle/ABI,
Activity/Fragment/ViewModel, permisos, lista CameraX/Room/ML Kit/LiteRT/OpenCV, NNAPI obsoleta) y
j ("Determinación del pipeline", tablas de detectores en LFW y de extractores de la rama
`evaluacion/` P1/P3 del laboratorio). En j Claude tomó dos decisiones pendientes de confirmar por
el usuario: (1) reportar solo la rama `evaluacion/` (protocolos oficiales) sin narrar las 7
iteraciones, (2) justificar ML Kit en producción porque entrega ángulos de cabeza, probabilidad de
ojos abiertos y tracking ID que SCRFD y BlazeFace no dan, y MobileFaceNet por empate estadístico +
mejor CFP-FP + trayectoria en móviles. El Capítulo 1 ya NO tiene sección Justificación. Sigue vacía
2.4 Observaciones finales (ya escrita, ver abajo).

**Capítulo 2 (2026-09-23, segunda pasada): capítulo completo.** Se escribió 2.4 Observaciones
finales (recapitula antecedentes y datasets, Tabla "Decisiones de diseño derivadas del capítulo"
tema/decisión/razón, y deja abiertos presencia sostenida → Cap. 3 y umbral + desempeño de ML Kit →
Cap. 4). Criterio de tablas acordado: tabla donde hay elementos comparables con los mismos
atributos (métricas en "e", ahora con DIR agregada; familias de alertas auditivas en "g";
bibliotecas Android en "i"), lista o prosa donde el valor es explicar el mecanismo (detección "a",
extracción "c") o donde el corpus usa lista (SCRUM "h"). El usuario insiste en que el Cap. 2 no es
lo importante (el grueso va en Cap. 3 y 4), buscar mezcla de rigor técnico con lectura fácil.

**Capítulo 2 (2026-09-23, tercera pasada, tras tres auditorías externas).** "Determinación del
pipeline" pasó a ser `\section{Selección de componentes del pipeline}` (`sec:seleccion`), fuera del
marco teórico, porque presenta resultados propios. Correcciones técnicas verificadas: BlazeFace da 6
puntos (no 5), MobileFaceNet original es de 128 dimensiones (512 es InsightFace), EdgeFace se
entrenó con CosFace y usa LoRaLin, coseno y euclidiana son equivalentes con vectores normalizados,
Scheirer formalizó el problema (su 1-vs-Set es SVM, no la regla de umbral), identificación abierta
se mide con DIR y FPIR (no FAR/FRR), ML Kit entrega base de nariz (no punta). Se quitó la columna de
latencia de la tabla de detectores (hardware desconocido). Pendientes de confirmar por el usuario:
que el "FAR 1 %" del P3 del laboratorio sea en realidad FPIR (se renombró así), que la app use ML
Kit empaquetado (el texto ya lo afirma) y que el manifiesto fusionado no traiga INTERNET, y si la app
pide consentimiento al registrar a alguien. Rechazado de las auditorías: pasar INTERNET a
minúsculas y usar dos puntos (reglas del usuario), pruebas estadísticas tipo McNemar y tablas extra
de extractores (demasiado doctoral).

**2026-09-23: "Selección de componentes del pipeline" descartada por ahora.** El usuario pidió
sacarla del Capítulo 2. Su texto completo (tablas de detectores y extractores del laboratorio,
justificación ML Kit y MobileFaceNet, límites declarados) quedó guardado sin incluir en
`libro/capitulos/borrador-seleccion-componentes.tex`. En Observaciones finales se quitaron las
referencias al laboratorio y a SCRFD, y la fila "Extracción" de la tabla de síntesis quedó solo con
"arquitectura ligera con la mayor trayectoria de ejecución en teléfonos".

**2026-09-24: correcciones técnicas de una auditoría de estilo.** Pérdida = función que se
minimiza (no "regla que corrige"); ArcFace suma el margen al ángulo y CosFace lo resta al coseno;
WCAG 2.2 1.4.2 completo (pausar, detener o volumen independiente) y WCAG2ICT como nota no
normativa; Decreto 1377 compilado en el DUR 1074 de 2015 (repuesto); Scrum sin "historias de
usuario" (no está en la Guía 2020). Se quitaron las listas de detectores y extractores: su
contenido pasó a una columna "Cómo funciona" / "Cómo reduce el cálculo" de sus tablas. Decisiones
del usuario sobre esa auditoría: INTERNET en mayúsculas se queda; audiencia y voz autoral quedan
por decidir (la voz puede ir en sus Observaciones finales).

**2026-09-24: figura propia de conjunto abierto eliminada.** El usuario prefirió explicar la regla
(vecino más cercano + umbral de distancia) solo en prosa, porque la Fig. 11.1 del Handbook en la
sección de video ya da la imagen de grupos con círculos. Ya no hay ninguna figura TikZ en uso;
todos los archivos de `libro/figuras/tikz/` quedaron sin usar.

**2026-09-24: sección de video escrita (2.2.2 "Reconocimiento sobre video", `sec:video`).** Basada
en el Handbook, con los capítulos citados como entradas propias `nanduri2024video` (cap. 9) y
`shi2024uncertainty` (cap. 11). Tres subsubsecciones: Calidad de la captura (iluminación y DARK
Face del cap. 4; experimento de desenfoque, oclusión y ruido; Fig. 11.1 original como
`rf-pfe-handbook.png`; PFE en concepto, sin fórmulas; rechazar o pedir ayuda; puntaje del detector
como indicador de calidad), Seguimiento entre cuadros (asociación, SORT, ID de seguimiento de ML
Kit) y Estabilidad de la decisión (mayoría de votos, promedio frente a ponderado por calidad, fusión
PFE). Ahora las secciones son 2.2.1 Reconocimiento, 2.2.2 Video, 2.2.3 Normativa, 2.2.4
Discapacidad, 2.2.5 Desarrollo.

**2026-10-13: Observaciones finales escritas y aprobadas por el usuario** (tras varias rondas
de auditoría contra el revisor y el Manual). No resumen sección por sección. Dicen lo que sale
de cruzar secciones, umbral exigente porque el usuario no detecta un nombre equivocado (sin
siglas FPIR/TPIR, a pedido), calidad en registro y consulta (varios cuadros), y el registro como
punto donde convergen consentimiento, dictado, acompañante y TalkBack. Mantiene "prototipo".
Pendientes de confirmar: que la app anuncie "desconocido" (no calle) y que decida con varios
cuadros. Ojo, revisores IA externos insistieron en que Shi y Jain "se equivoca con más
seguridad" es exagerado, pero el Handbook cap. 11 lo dice textual (pie Fig. 11.2). Ese mismo día se aplicó una
auditoría del marco: "Decisión de identidad" anuncia al inicio la idea central (vecino más cercano
con umbral de distancia), la Fig. de Wang 2022 se rotuló "identidades vistas y no vistas en el
entrenamiento" con aclaración del doble sentido de "conjunto abierto", salió Joint Bayesian,
métricas en tabla 2×2 (`tab:metricas`, TAR/FAR y TPIR/FPIR, sin FNIR), familias de métodos en
lista, explicación de CNN movida a embeddings, límites del permiso INTERNET en lista, frases de
entrada y etiquetas `sec:discapacidad` y `sec:desarrollo`, sin detalles de acceso a bases, 64 bits
ni NNAPI.

**2026-10-13: pasada de legibilidad.** Párrafo nuevo al inicio de Antecedentes que define conjunto
cerrado/abierto antes de la tabla (remite a `tab:tareas` y `sec:reconocimiento`), oraciones largas partidas, nota corta sobre el rótulo Closed/Open-set de la figura de Wang, y "1,9
millones" con coma. El usuario NO quiere detalles de mecanismo de modelos ajenos que no aportan
a su investigación (se quitaron intercambio de canales de MixFaceNets y optimizador consciente de
la agudeza de Hassanpour, ahora solo dicen qué lograron). Pendientes sugeridos al usuario y aún sin hacer: párrafo de metodología de
búsqueda (bases, palabras clave, años) y antecedentes nacionales, que todas las tesis de
inspiración tienen.

**2026-10-13: poda del Cap. 2 (respaldo en `libro/respaldo_2026-10-13_antes_poda/`, con
main_antes.pdf y main_despues.pdf).** Salieron MixFaceNets (ahora 14 antecedentes, 5 modelos
ligeros), figura de Wang 2022, Casual Conversations v2, ISO/IEC 24745, ecuación de Umeyama, DARK
Face, fusión de PFE, WCAG2ICT, Android 16 y el párrafo de pilares/duraciones de Scrum. Referencias
pasaron de 72 a 66, libro de 42 a 40 páginas. Hechos de la app dichos por el usuario: guarda solo
embeddings, sin conexión, con autorización verbal que NO se registra; alineación con OpenCV;
probablemente no usa regiones vivas (no sabía qué eran).
Bibliotecas reales de la app (build.gradle.kts): TensorFlow Lite + tensorflow-lite-gpu 2.16.1 (no
los paquetes nuevos de LiteRT, escribir "TensorFlow Lite (LiteRT)"), ML Kit Face Detection, OpenCV
4.10, CameraX 1.3.4, Room 2.6.1 y **Vosk 0.3.75 para reconocer voz sin conexión** (modelo descargado
en preBuild). El marco todavía dice SpeechRecognizer de Android (pendiente de corregir a Vosk).

**2026-10-13: esqueleto del Cap. 3 escrito** en `03-capitulo3.tex` (aún comentado en main.tex).
Estructura: Introducción, Proceso de desarrollo, Requerimientos (RF/RNF con columna de origen,
cumple objetivo 1), Diseño (arquitectura, pipeline, selección de componentes PENDIENTE, datos Room,
navegación), Implementación (captura y detección, calidad y alineación, decisión de identidad,
presencia, registro guiado, audio, gestión, configuración), Observaciones finales. Reemplazó el
plan viejo de "Historias de usuario y backlog" y organización solo por módulos.

**2026-09-24: bases de datos movidas al marco.** Ya no hay 2.1.1 en Antecedentes: la tabla de bases
vive en 2.2.1.5 "Métricas y bases de datos de evaluación" (`sec:bases-datos`), con remisión desde
la introducción de Antecedentes. Se agregaron RFW (ya citada, pares por 4 grupos, error africano ≈2×
caucásico, acceso por correo institucional) y Casual Conversations v2 (`porgali2023casual`, 5.567
participantes con consentimiento, Brasil y México, discapacidad y tono de piel, licencia de
investigación). FairFace se descartó porque no tiene identidades.

**2026-09-24: 2.1.1 "Datasets" pasó a "Bases de datos de referencia"** (`sec:bases-datos`): tabla
de tres filas (LFW, CFP-FP, MS-Celeb-1M) + párrafo de los límites de LFW (sesgo 70 % caucásicos,
saturada sobre 99 %). Salieron WIDER FACE (es de detección) y Gender Shades (era clasificación de
género, no reconocimiento).

**2026-09-24: métricas corregidas (DIR ya no se usa).** Se verificó contra NISTIR 8271, Wang y
Deng §5.3 y el Handbook: la identificación abierta se mide con FNIR (o TPIR = 1 − FNIR) a una FPIR
fija, no con "DIR" (término que el NIST no usa). En verificación lo estándar es TAR a un FAR fijo
(ROC). FRR y EER aparecen poco en los libros de reconocimiento profundo (EER sobre todo en
antisuplantación). Las notas más abajo que dicen "DIR" quedaron desactualizadas. Después el
usuario pidió dejar solo las métricas seguras y explicadas para lectores inexpertos: la subsección
de métricas ahora tiene solo FAR y TAR (TAR a FAR fijo) y FPIR y TPIR (FNIR como complemento),
redactadas como "de cada cien…"; salieron FRR, EER y el párrafo de precisión/recall.

**2026-09-24: 2.2.3 reestructurada contra repetición.** Subsubsecciones: Ceguera y baja visión
(OMS), El acompañante como asistente, Interacción sin pantalla (entrada con TalkBack y comandos
hablados + salida con TTS, vibración, regiones vivas). Luego el usuario pidió quitar la tabla de
alertas auditivas (Nees y Liebman) por no aplicar a su caso y dar más peso a STT y TTS: ahora hay
lista comandos frente a dictado (confirmar el dictado repitiéndolo) y lista de opciones de TTS
(cola QUEUE_ADD/QUEUE_FLUSH, velocidad, voz local con isNetworkConnectionRequired), verificadas en
la API de Android.
Títulos de figuras y tablas acortados, con título corto sin cita ni punto para los índices.

**2026-09-24: poda y cierre.** 2.2.2-2.2.4 podadas (ISO 24745 en una oración, WCAG y regiones
vivas en un párrafo, sin Activity/ViewModel ni arm64 en Android, NNAPI dentro de la fila LiteRT).
Scrum ahora es una tabla única de roles, artefactos y eventos (`tab:scrum`). Observaciones finales
reescritas: párrafo de brecha de antecedentes + tabla `tab:sintesis-marco` "tema → qué deja
establecido" + una oración de lo que queda para Cap. 3 y 4. Pendiente sugerido: fusionar en
"Decisión de identidad" el párrafo Sarwar/Bharathi con la viñeta de clasificadores.

**2026-09-24: 2.2.2-2.2.4 reescritas y aprobadas en plan.** Orden actual del marco: 2.2.1
Reconocimiento facial, 2.2.2 Datos biométricos: normativa y consentimiento (`sec:datos-biometricos`;
Ley 1581 arts. 2, 3, 5, 6, 8 y Decreto 1377 arts. 6-7 verificados; tabla qué se guarda/qué no/al
vuelo; antecedentes Kumar servidor, Bharathi Drive+Firebase, Sanjar nube, Uppin TFLite, Mekonnen
cifrado local AES-256; ninguno describe consentimiento; se quitó el ejemplo SIC), 2.2.3
Discapacidad visual e interacción no visual (tabla OMS de categorías, acompañante como asistente
guía con INCI `inci2016brecha`, VisioFace, Envision `envisionteach`, Be My Eyes; voz y sonido), 2.2.4
Desarrollo del aplicativo (Android, luego Scrum). La 2.2.x de video sigue sin escribir, pendiente de
que el usuario confirme si la app decide con varios cuadros y filtra calidad en el registro.

**2026-09-24: 2.2.1 "Reconocimiento facial" APROBADA por el usuario.** La subsubsección de decisión
pasó a "Decisión de identidad": registro/consulta sin atarse a prototipos, métodos de decisión según
Wang y Deng §3.3 (umbral, vecino más cercano/k-NN, clasificadores SVM/softmax, aprendizaje métrico),
varias capturas (agregar puntajes vs. promediar embeddings = prototipo, §6.3.2) y cierre corto de
conjunto abierto (NN + umbral, Scheirer). Se quitó la ecuación argmin/τ (va al Cap. 3). Todas las
tablas del libro usan `\estilotabla` (scriptsize, 1.15, columnas `L{}`); las dos páginas
apaisadas de antecedentes usan `\newgeometry` con márgenes laterales de 2,5 cm. Pendiente para 2.2.2
"Calidad de la captura": usar Handbook cap. 11 (Shi y Jain), Fig. 11.1a con su significado
original (embedding de una cara borrosa se desplaza fuera de su grupo) y la idea de rechazar o pedir
otra captura, sin explicar el método PFE.

**2026-09-23: refactor de 2.2.1 "Reconocimiento facial" aplicado.** Nuevo esqueleto acordado del
marco (solo 2.2.1 aplicado, el resto pendiente): 2.2.1 Reconocimiento facial (apertura con
taxonomía, CNN como mención, pipeline, galería/consulta, tabla de tareas) con subsubsecciones
Detección (familias + tabla de detectores + IoU/precisión/recall/mAP en 2-3 oraciones), Alineación,
Representación mediante embeddings (familias de pérdidas, IResNet100 249 MB, conv. separable, tabla
de extractores), Decisión en conjunto abierto (lista registro/consulta) y Métricas; luego 2.2.2
Reconocimiento sobre video (seguimiento, estabilización temporal, calidad de captura, respaldo en
Handbook cap. 9 y 11), 2.2.3 Gobernanza, 2.2.4 Discapacidad visual e interacción no visual (pendiente
decidir si entra el acompañante), 2.2.5 Desarrollo del aplicativo (Android y Scrum). Se agregaron
`li2024handbook` (Handbook of Face Recognition 3.ª ed.) y `wang2021deepsurvey` (Wang y Deng 2021) a
`referencias.bib`, ambos PDF en `recursos/referencias/`. Figuras de 2.2.1: el usuario prefiere
reutilizar figuras existentes de las referencias y citarlas ("Tomada de"), y crear propias solo si
no existen. Quedaron recortadas a 300 dpi en `libro/figuras/`: Adjabi Fig. 1 (evolución, CC BY),
Handbook Fig. 1.2 (pipeline, también cubre alineación), Bunda et al. 2022 Fig. 3a (t-SNE,
`bunda2022subbyte`) y Wang 2022 Fig. 25 (cerrado vs abierto). Única propia en uso:
`figuras/tikz/conjunto-abierto.tex` (prototipos, umbral, desconocido), rediseñada con el lenguaje
visual de Handbook Fig. 11.1a y citada como "Adaptada de" (ninguna referencia dibuja el rechazo
por umbral tal cual). Las otras TikZ de
`figuras/tikz/` quedaron sin usar. La tabla de métricas se cambió por listas compactas a pedido del
usuario. `main.tex` ahora numera subsubsecciones y define columna `L{}`.

**2026-09-23, cuarta auditoría (marco teórico f-i + cierre) aplicada.** Se añadió la excepción
doméstica de la Ley 1581 (art. 2 lit. a), Decreto 1377/2013 para "no está obligado", regiones vivas
en vez de anuncios a TalkBack (obsoletos en Android 16), WCAG2ICT, tres límites del permiso
INTERNET, Definición de Terminado y "adaptación inspirada en Scrum", cierre con hilo de gobernanza y
audio. Descartado: INTERNET en minúsculas, columna "Por qué aquí" y "usadas en este trabajo" en la
tabla de bibliotecas (rompen el marco agnóstico). Quedaron sin aplicar, a criterio del usuario, mover
Scrum al Cap. 3, páginas de 16 KB/AAB y la duda de si la app usa Compose.
