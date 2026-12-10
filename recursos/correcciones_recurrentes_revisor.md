# Correcciones recurrentes del revisor

Reglas sacadas de las correcciones de los directores para no repetir los mismos errores. Aplican a todo el libro, no solo al capítulo donde se detectaron. Revisar esta lista antes de escribir o entregar cualquier capítulo.

Complementa el [Manual de Estilo y Criterio Académico](Manual_de_Estilo_y_Criterio_Academico.md). Si las dos fuentes chocan, manda esta, porque viene del revisor real.

## 1. Lenguaje sobre discapacidad

| No escribir | Escribir |
|---|---|
| persona ciega, personas ciegas, usuario ciego | persona con discapacidad visual, usuario con discapacidad visual |
| personas ciegas o con baja visión | personas con discapacidad visual |
| usan el teléfono sin verlo | usan el teléfono empleando herramientas de asistencia como TalkBack |

- Se conservan los nombres propios (Instituto Nacional para Ciegos), los términos técnicos ("fotografía a ciegas") y las categorías clínicas de la OMS ("Ceguera" en la tabla de deficiencia visual).
- Búsqueda de control antes de entregar: `grep -n -i "cieg" libro/capitulos/*.tex`. Cada resultado debe ser una de las excepciones anteriores.

## 2. Palabras de relleno que se deben quitar

El revisor marcó "quitar" en adverbios y muletillas que no aportan información. No usarlos en la prosa.

| Palabra | Ejemplo corregido |
|---|---|
| apenas | "cae a apenas 66,67 %" → "cae a 66,67 %" |
| solo (como énfasis) | "llega solo al 99,08 %" → "llega al 99,08 %" y "la similitud solo rota, escala y traslada" → "la similitud rota, escala y traslada" |
| ahí (deíctico vago) | "Wang et al. usan ahí los términos" → "Wang et al. usan los términos" |
| sin embargo (encadenado) | "En ningún punto del artículo, sin embargo, los autores" → "En ningún punto del artículo los autores" |
| nada (como cierre coloquial) | "sin reentrenar nada" → "sin reentrenar el sistema" |

"Solo" se puede usar cuando es una restricción real ("se conserva solo el extractor"), no como intensificador.

## 3. Registro y precisión de las palabras

- **Evitar giros coloquiales.** "le cuesta bajar del 97,8 % al 92,5 %" → "baja del 97,8 % al 92,5 %".
- **No abrir oraciones con interrogativos sueltos.** "Cómo se logra esa separación depende de…" → "La forma en que se logra esa separación depende de…".
- **Usar el adjetivo exacto.** "dos tareas propias" → "dos tareas adicionales".
- **No dejar sujetos implícitos.** "Se trata de un aplicativo…" → "Esta solución asiste…". "Las siguientes tratan…" → "Las siguientes secciones tratan…".
- **Nombrar el producto con su contexto.** "se traduce en DimeQuién" → "se traduce en el desarrollo de la aplicación móvil DimeQuién".
- **Revisar tildes del futuro.** El revisor corrigió "usara" por "usará". Si la frase es condicional, reescribirla para que el futuro quede natural ("exigirá el sistema cuando se use").

## 4. Afirmaciones sin sustento

- **No dar juicios que el texto no demuestra.** "un modelo de 249 MB, demasiado para un teléfono" fue marcado como ambiguo ("¿dónde usted determina esto?"). Se quitó el juicio y se dejó solo el dato. Si una valoración importa, debe ir con cifra o cita que la sostenga.
- **Toda sigla o base de datos se define y se cita la primera vez que aparece**, aunque se describa más adelante. El significado va **entre paréntesis** justo después de la sigla, "LFW (Labeled Faces in the Wild), un dataset público de fotografías de rostros", con su `\cite`. La forma "LFW, por Labeled Faces in the Wild" fue marcada otra vez en libro-V3 (2026-11-12).

## 5. Claridad de las oraciones

- **Oraciones largas se parten con punto seguido.** El revisor marcó una oración de cinco líneas (Aza et al.). Una oración no debe pasar de unas tres líneas impresas ni encadenar más de dos cláusulas con "que".
- **Las ideas que el revisor no entiende se reescriben explicando el mecanismo**, no se maquillan. "Si el sistema exige demasiado parecido, rechaza a conocidos reales" se reescribió diciendo qué es el umbral y qué pasa si es estricto o permisivo.
- **Evitar referencias ambiguas a "estuvieron", "ellos", "eso".** "Cuando estuvieron, basta un clasificador" generó la pregunta "¿las personas hacen parte del entrenamiento?". Repetir el sujeto completo ("Si las personas formaron parte de los datos de entrenamiento…").
- **No dejar oraciones huérfanas.** Una oración suelta entre una lista y una figura ("Dos de los antecedentes revisados todavía usan LBPH…") se debe unir al párrafo o elemento con el que se relaciona.

## 6. Estructura del documento

- **El Capítulo 1 termina en una sección "Estructura del documento"** con una lista de viñetas, un elemento por capítulo que empieza con "Capítulo #." en negrilla (decisión del autor sobre el "con numeraciones" del revisor). No mezclar el mapa del libro dentro de "Solución propuesta", porque se confunde con la solución.
- **Los títulos dicen qué contiene la sección.** "Desarrollo del aplicativo" se cambió a "Herramientas para el desarrollo del aplicativo", porque la sección presenta herramientas y no el desarrollo en sí. Al cambiar un título, actualizar también los párrafos que lo mencionan.
- **Las metodologías y procesos llevan figura.** El revisor pidió una imagen para Scrum. Toda metodología, ciclo o flujo que se describa debe acompañarse de un diagrama. Se reutiliza primero la figura del anteproyecto o de un trabajo de inspiración, citando su fuente original con "Tomada de", y solo se dibuja una propia si no existe ninguna. Para Scrum se usó la Fig. 6.6 del anteproyecto (`figuras/scrum-proceso.jpg`, fuente `ausum2026scrum`). El 2026-11-10 se probó una propia (`capturas/fig-scrum.png`) y el autor prefirió conservar la del anteproyecto.
- **La estructura del Capítulo 3 la fijó el revisor y no se cambia** (libro-V3, 2026-11-12, "esto ya lo habíamos hablado"). Título "Diseño e Implementación de DimeQuién". 3.2 Diseño del aplicativo móvil (requerimientos funcionales y no funcionales, diagrama conceptual, historias de usuario, diagrama de navegación). 3.3 Implementación del aplicativo móvil (módulo de configuración, de documentación, de reconocimiento facial, de registro y gestión de personas, y proceso de reconocimiento facial). 3.4 Conclusiones. El autor ubicó Scrum al inicio de Historias de usuario y la elección del detector, el extractor y el umbral dentro de Proceso de reconocimiento facial. Desde libro-V5 (2026-12-06), Proceso de reconocimiento facial se divide en 3.3.5.1 Selección de los modelos, una subsección por prueba (detectores, extractores, calibración, grupos demográficos) y al final Algoritmo de reconocimiento facial, para que el algoritmo use valores ya justificados. Es el único lugar con cuarto nivel de título.
- **No abrir una sección con una frase que anuncia lo que viene.** "Al leer juntas las secciones del marco teórico aparecen consecuencias concretas para el diseño." se marcó "quitar".
- **Ninguna sección se entrega vacía.** El revisor marcó "Falta" en Observaciones finales. Si una sección todavía no está escrita, quitarla del avance o advertirlo al entregarlo.
- **Logos institucionales en cada página.** El revisor pidió los logos de la Universidad del Valle, GUIA y PSI en todas las páginas, como en el anteproyecto. Están en el encabezado definido en `main.tex` (estilos `plain` y `empty` de fancyhdr), así que cualquier página nueva los hereda. Una página nueva no debe usar un estilo distinto que los quite. Las páginas apaisadas (`landscape`) no heredan bien el encabezado, porque saldría en la posición de la hoja vertical. En ellas se usa `\thispagestyle{apaisada}`, `\logosapaisada` al inicio y `\numeroapaisada` al final, dentro de un `\newgeometry` con `left=1.2cm, right=1.2cm`, como en la tabla de antecedentes del Capítulo 2.

## 7. Comparación con lo existente

- **Cada vez que se mencionan aplicaciones o trabajos similares, cerrar con en qué se diferencia este trabajo.** El revisor lo pidió explícitamente tras el párrafo de VisioFace, Envision y Be My Eyes. Aplica también a la introducción, a los antecedentes y a la discusión del Capítulo 4.

## 8. Criterios fijados tras libro-V4 (2026-11-19)

El revisor dijo que el Cap. 3 "parece que se cansó", que muchas frases no se entienden aun conociendo el proyecto, y que el evaluador externo no sabe nada del trabajo. Decisiones del autor para atenderlo en conjunto, apegándose a lo que pide el revisor.

- **Criterio rector.** Un evaluador que no conoce el proyecto debe entender cada párrafo sin haber leído el Cap. 2. Reemplaza el criterio anterior de "texto corto y directo". "Nada doctoral" sigue valiendo para no agregar métricas, pero no para recortar explicaciones.
- **Cap. 3 se lee solo.** Toda herramienta, modelo, dataset y sigla se cita y se define en su primera aparición en el Cap. 3, aunque ya esté en el Cap. 2 (CameraX, ML Kit, OpenCV, Room, Kotlin, Taiga, SCRFD, BlazeFace, Haar Cascade, MobileFaceNet, EdgeFace-XS, GhostFaceNet, TAR, FAR, margen, prototipo).
- **Proceso de reconocimiento facial organizado como pide el revisor**, dentro del Cap. 3. Desde V5 va primero la selección de modelos con una subsección por prueba, y al final el algoritmo (pseudocódigo y cada paso), porque ningún número debe aparecer antes de la prueba que lo produce.
- **Orden fijo de cada prueba, en prosa continua.** Objetivo, datos (cuántas imágenes o personas), procedimiento (repeticiones, barrido y su paso, división en mitades), métricas definidas, resultado con cifras, análisis y decisión. Todo número dice de dónde sale. Sin etiquetas en negrilla ("Objetivo.", "Datos."…), porque se ven de formulario (autor, 2026-11-23). Cuando un procedimiento tiene muchos números que comparar (por ejemplo, la simulación con LFW y FairFace), va en una tabla y la prosa la comenta.
- **Pseudocódigo en lugar de diagramas de flujo** (paquete de algoritmos de LaTeX, "Algoritmo 3.x"), citado en el texto. Desde V5 el revisor pide pseudocódigo formal (algpseudocode): Entrada y Salida, variables inicializadas, para/mientras/si/devolver y llamados con nombre descriptivo como DetectarRostros(cuadro). Un paso por renglón, sin volverlo prosa, sin \Call anidados y sin constantes que dependan de la configuración (van como entrada). Reemplaza el estilo en palabras del 2026-11-20.
- **Figuras con partes señaladas, sin colores.** Subfiguras con a), b) citadas así en el texto (nunca "a la derecha"). Capturas y diagramas con números en negro y blanco, y el texto se refiere a esos números. La figura va antes del texto que la explica.
- **Sin dos puntos se mantiene.** Las enumeraciones largas encadenadas con comas se parten en oraciones, no se cambian por dos puntos.

## 9. Vocabulario único en todo el libro (2026-11-26)

Sacado de las correcciones del revisor en V2, V3 y V4. Se aplicó en los cinco capítulos (respaldo en `libro/respaldos/respaldo_2026-11-26_antes_vocabulario/`).

| Usar | No usar | De dónde sale |
|---|---|---|
| dataset (LFW, WIDER FACE, CFP-FP, FairFace) | base de datos, base | V4 pág. 53, "bases" → "datasets?". Su tabla de contenido dice "Datasets". "Base de datos" queda solo para Room, la galería de un sistema y el término legal de la Ley 1581 |
| proceso de reconocimiento facial, algoritmo | pipeline | V3 pág. 35 cambió "componentes del pipeline" por "la arquitectura del aplicativo", y él mismo nombró la sección "Proceso de reconocimiento facial" y escribió "El algoritmo de reconocimiento facial sigue el pseudocódigo" |
| aplicaciones (o sistemas) de asistencia | asistenciales, asistivas | V2 pág. 30, el revisor escribió "herramientas de asistencia". "Reconocimiento asistivo" pasa a "aplicación de asistencia con reconocimiento facial" |
| teléfono inteligente | teléfono, a secas, en la primera mención de un párrafo técnico | V4 pág. 53 |
| aplicativo (DimeQuién), aplicación (genérica o de otros) | | Títulos del revisor "Diseño del aplicativo móvil" |

Las siglas de métricas llevan siempre la forma inglesa y la española entre paréntesis, "TPIR (True Positive Identification Rate, tasa de identificación verdadera positiva)", en todos los capítulos.

**Tiempo verbal de las pruebas.** Lo que se hizo y lo que resultó va en pasado ("Los seis pasos se cumplieron", "El aplicativo guardó"). Lo que describe al aplicativo, lo que muestra una tabla o figura y el veredicto ("El módulo cumple su requerimiento") van en presente. La columna de resultado de las fichas queda como "Cumple".

## Lista de control antes de entregar un capítulo

- [ ] `grep -i "cieg"` solo devuelve excepciones permitidas (sección 1).
- [ ] Buscar "apenas", " solo ", " ahí", "nada." y revisar cada caso (sección 2).
- [ ] Cada sigla y base de datos está definida y citada en su primera aparición.
- [ ] Ninguna oración pasa de unas tres líneas impresas.
- [ ] No hay juicios ("demasiado", "muy", "mucho") sin cifra o cita que los respalde.
- [ ] Cada metodología o proceso tiene su figura.
- [ ] Cada mención de trabajos o apps similares cierra con la diferencia frente a DimeQuién.
- [ ] No hay secciones vacías en el avance.
- [ ] Se respetan las reglas propias del libro, sin dos puntos, punto y coma ni guiones en la prosa, e INTERNET siempre en mayúsculas.
- [ ] Cada término se define antes de usarse por primera vez en el capítulo, aunque esté en otro capítulo (embedding, umbral, margen, prototipo, recall, TAR, FAR). Una tabla que nombra conceptos explicados más adelante remite a la sección donde se explican (sección 8).
- [ ] Cada cifra dice de dónde sale (qué prueba, qué dataset, cuántas repeticiones). Cada prueba sigue la plantilla objetivo, datos, procedimiento, métricas, resultados y decisión (sección 8).
- [ ] Los procesos van en pseudocódigo (Algoritmo), no en diagrama de flujo, y el texto lo cita (sección 8).
- [ ] Las figuras con varias partes usan a), b), y las capturas tienen números negros que el texto cita entre paréntesis. Una figura se presenta con su propósito antes de describirla (sección 8).
- [ ] Al comparar alternativas, se analiza cada columna de la tabla, no solo el ganador.
- [ ] Los nombres de ajustes y pantallas coinciden con lo que muestran las capturas de la app.
- [ ] Los módulos (3.3.1 a 3.3.4) describen lo que el usuario ve y oye, en palabras. No citan algoritmos, ecuaciones ni secciones de Proceso de reconocimiento facial, y tampoco llevan frases puente del tipo "esto se explica más adelante". Si hace falta un dato, se dice el dato (autor, 2026-11-23).
- [ ] Sin párrafos que anuncien las subsecciones siguientes y sin remisiones "(Sección X.Y)" en la prosa cuando la frase ya nombra lo que remite ("en la prueba de extractores"). Tampoco remisiones a otro capítulo, se dice el dato o la norma. Se mantienen las referencias a figuras, tablas, algoritmos y ecuaciones, y la tabla de requerimientos y secciones de las Conclusiones (autor, 2026-11-20).
- [ ] Toda ecuación, figura y tabla se cita en el texto antes de aparecer o junto a ella ("Como se observa en la Tabla…", "según la Ecuación…"), variando la forma (autor, V5).
- [ ] Ninguna cifra se usa antes de la prueba que la produce. Un dato de una línea se dice donde se usa, sin remitir a una tabla de otra sección (revisor, V5).
- [ ] Un comentario del revisor está atendido cuando un lector sin contexto encuentra la respuesta en la misma página o antes (V5).

## Historial de revisiones

| Fecha | Documento revisado | Comentarios |
|---|---|---|
| 2026-12-06 | `libro-V5-Correccion.pdf` | 28 anotaciones, en la sección 3.3.5 del Cap. 3, el Cap. 4 y las Conclusiones. Tres temas de la V4 volvieron (Room sin cita, origen del 90,3 %, pseudocódigo). Diagnóstico, decisiones del autor y plan en `recursos/correcciones_V5_inventario.md`. |
| 2026-11-19 | `libro-V4-Correccion.pdf` | 75 anotaciones, casi todas en el Cap. 3 (págs. 36 a 60). Diagnóstico por causas y plan en `recursos/correcciones_V4_inventario.md`. Criterios en la sección 8. |
| 2026-10-13 | `capitulo_uno_9_sep-V2-Correccion.pdf` (Cap. 1 y 2) | 33 anotaciones. Todas aplicadas salvo Observaciones finales (las escribe el autor). Logos y figura de Scrum del anteproyecto aplicados en una segunda pasada el mismo día. Tercera pasada, también ese día. Se aplicaron estas reglas a los casos que el revisor no marcó (apenas, solo enfático, sin embargo encadenado, "en realidad", "en el fondo", "considerablemente", "de ahí"), la Estructura del documento quedó numerada y Envision se sacó del libro (no se pudo verificar en qué se diferencia de DimeQuién), así que la comparación queda con VisioFace y Be My Eyes. |
