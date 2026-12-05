# Fundamentos para la prueba con usuarios de DimeQuién

Revisión de normas, libros y artículos sobre cómo validar software con usuarios, hecha el 2026-11-04 para diseñar la encuesta y las métricas de [propuesta-encuesta.md](propuesta-encuesta.md). Al final de cada sección está lo que cambia en la prueba.

**Límite de esta revisión.** Las normas ISO y los libros son de pago, así que su contenido se tomó de tablas de contenido, vistas previas y resúmenes secundarios. Lo que se marca como "por verificar" hay que confirmarlo en la fuente original antes de citarlo en el libro.

---

## 1. Quién hace este trabajo

No es un rol de QA. En la industria se distinguen dos papeles.

| Rol | Qué verifica | Evidencia |
|---|---|---|
| QA (aseguramiento de calidad, *tester*) | Que el software se comporta como dice su especificación | El estado del sistema |
| Investigador UX o especialista en usabilidad (*UX researcher*, *usability analyst*) | Cómo lo viven y lo logran las personas | Lo que se observa hacer a las personas |

La accesibilidad queda entre los dos. Comprobar la compatibilidad con el lector de pantalla es una tarea de QA, y ver si una persona ciega logra su objetivo es una tarea del investigador UX. Usar los dos términos como sinónimos genera confusión en la comunidad.

**En la prueba.** La propuesta tiene las dos partes. La verificación técnica (V1-V6) es trabajo de QA. Los escenarios, la encuesta y las preguntas abiertas son investigación UX. En el Cap. 4 conviene llamarlas por su nombre, "verificación de requerimientos" y "prueba de usabilidad con usuarios".

Fuentes: [helpmetest.com](https://helpmetest.com/blog/user-research-vs-qa/), [yardstick.team](https://yardstick.team/compare-roles/what-is-the-difference-between-a-ux-researcher-and-a-usability-analyst), [WebAIM](https://webaim.org/discussion/mail_message?id=32298).

---

## 2. Normas

### ISO 9241-11:2018, definición de usabilidad

La usabilidad es el grado en que unos usuarios específicos logran objetivos específicos con **eficacia, eficiencia y satisfacción** en un **contexto de uso** específico.

- **Eficacia.** Qué tan completa y correctamente se logran los objetivos. Se mide sobre todo con la tasa de tareas completadas.
- **Eficiencia.** Los recursos gastados frente al resultado. La norma los divide en tiempo, esfuerzo humano, recursos financieros y materiales. Lo más común es medir el tiempo por tarea y el número de errores.
- **Satisfacción.** Respuestas físicas, cognitivas y emocionales. Se suele medir con cuestionarios como el SUS.
- La norma **no prescribe qué medidas usar**. Dice que dependen del contexto, y trae un anexo informativo (Anexo B) con ejemplos.

**En la prueba.** Confirma los tres factores de la propuesta y que la satisfacción sí se mide. Como la norma no fija las medidas, el Cap. 4 tiene que justificar las que se eligen. La tabla de promesas cumple ese papel.

Fuentes: [vista previa ISO 9241-11:2018](https://cdn.standards.iteh.ai/samples/63500/33c267a5a7564f298f02bbd65721a181/ISO-9241-11-2018.pdf), [UX toolkit](https://ux-toolkit.netlify.app/en/foundations/what-is-usability), [arXiv 1502.03612](https://arxiv.org/pdf/1502.03612).

### ISO/IEC 25010 y 25022, calidad en uso

ISO/IEC 25022:2016 define cómo medir la **calidad en uso** del modelo de ISO/IEC 25010. Reemplazó a ISO/IEC 9126-4. Mide cinco características.

| Característica | Medida de ejemplo | Equivalente en DimeQuién |
|---|---|---|
| Eficacia | Tareas completadas = A/B (completadas sobre intentadas) | Columna "¿la persona lo logró?" |
| Eficiencia | Tiempo productivo, tiempo por tarea | Tabla de eficiencia medida |
| Satisfacción | Cuestionarios | Encuesta |
| **Ausencia de riesgo** | Consecuencias dañinas para el usuario | **Nombres equivocados (P7)** |
| Cobertura de contexto | Uso en todos los contextos especificados | Límite declarado, la prueba se hace en interiores con buena luz |

**En la prueba.** Aporta dos cosas. El nombre equivocado deja de ser una nota aparte y pasa a ser la medida de **ausencia de riesgo**. Además, la **cobertura de contexto** obliga a declarar que la prueba se hizo en un solo contexto (interior, iluminado, controlado), como ya dice el consentimiento.

Fuentes: [arc42 ISO/IEC 25022](https://quality.arc42.org/standards/iso-25022), [vista previa ANSI](https://webstore.ansi.org/preview-pages/ISO/preview_ISO+IEC+25022-2016.pdf). Por verificar: una ponencia dice que el modelo de calidad en uso se revisó en 2023.

### ISO 25062:2025, formato del informe

Es el *Common Industry Format* (CIF) para informar evaluaciones de usabilidad. La edición de 2025 reemplazó a la de 2006. No dice cómo hacer la prueba, dice **qué debe contener el informe**. La edición de 2006 pedía:

1. descripción del producto,
2. objetivos de la prueba,
3. participantes,
4. tareas,
5. diseño experimental,
6. método,
7. medidas de usabilidad y forma de recolectarlas,
8. resultados numéricos.

**En la prueba.** Sirve como esqueleto de la sección "Pruebas con usuarios" del Cap. 4, porque el revisor puede reconocer una estructura normalizada. Por verificar: los elementos exactos de la edición de 2025.

Fuentes: [ISO 25062:2025](https://www.iso.org/standard/84255.html), [ANSI ISO/IEC 25062:2006](https://webstore.ansi.org/standards/iso/isoiec250622006).

---

## 3. Libros de método

| Libro | Qué aporta |
|---|---|
| Rubin y Chisnell, *Handbook of Usability Testing*, 2.ª ed., Wiley, 2008 | El plan de prueba (cap. 5) parte de **preguntas de investigación**, y los escenarios de tarea se construyen a partir de ellas (p. 182 en adelante) |
| Tullis y Albert, *Measuring the User Experience*, 2.ª ed., Morgan Kaufmann | Cap. 4 de métricas de desempeño. Éxito de la tarea **binario o por niveles**, tiempo por tarea, errores (qué cuenta como error), eficiencia como combinación de éxito y tiempo, y facilidad de aprendizaje |
| Sauro y Lewis, *Quantifying the User Experience* | Estadística para muestras pequeñas. Intervalos de confianza para tasas de éxito, puntuaciones y tiempos |
| Lazar, Feng y Hochheiser, *Research Methods in Human-Computer Interaction*, 2.ª ed., 2017 | Capítulos de pruebas de usabilidad y de **trabajo con participantes con discapacidad** |

**En la prueba.**
- Las promesas P1-P13 funcionan como las preguntas de investigación de Rubin y Chisnell. Conviene llamarlas así en el Cap. 4.
- La escala Sí / Parcial / No de los escenarios es el éxito por niveles de Tullis y Albert. Hay que definir de antemano qué es "Parcial" en cada escenario, porque si no se vuelve interpretable.
- Hay que definir qué cuenta como **error** antes de la prueba. Por ejemplo, un nombre equivocado, un desconocido sin aviso o un aviso repetido.

Fuentes: [Wiley, Rubin y Chisnell](https://wiley-vch.de/de/fachgebiete/computer-und-informatik/handbook-of-usability-testing-978-0-470-18548-3), [tabla de contenido](https://ebook.library.uitm.edu.my/Record/829/TOC), [Elsevier, Tullis y Albert](https://shop.elsevier.com/books/measuring-the-user-experience/albert/978-0-12-373558-4), [resumen del cap. 4](https://goconqr.com/mindmap/16496307/measuring-the-user-experience-tullis-and-albert-2013), [Lazar et al.](https://www.elsevier.com/books/catalog/isbn/9780128053904).

---

## 4. Cuestionarios estandarizados

### SUS (System Usability Scale)

- Diez ítems de 1 a 5, con un puntaje de 0 a 100. Es el cuestionario de usabilidad más usado.
- **Promedio de referencia, 68** (percentil 50, según Sauro, con más de 5000 respuestas). Permite decir si la app está por encima o por debajo del promedio, algo que una encuesta propia no puede decir.
- **Versión en español validada.** Sevilla-González et al. (2020, *JMIR Human Factors*), con traducción directa e inversa, índice de validez de contenido de 0,92 y α de Cronbach de 0,812 con 88 usuarios.
- **Con usuarios ciegos.** Borsci et al. (2015) compararon a 10 usuarios ciegos con 10 videntes y el SUS fue confiable en ambos grupos (α > 0,8). Otros estudios lo usaron con personas con discapacidad visual (PLoS ONE 2017, SUS de 76,3 y 90,9).
- **Ítems negativos.** El SUS original alterna ítems positivos y negativos. Sauro y Lewis (2011) mostraron que una versión toda en positivo da los mismos puntajes y evita errores de los participantes y de quien codifica. Lewis et al. (2021) lo confirmaron. Por verificar: si existe una versión positiva validada en español.

**En la prueba.** Agregar el SUS al final responde el objetivo 4 con un instrumento validado y comparable. La recomendación es usar la versión en español validada sin cambiarla, porque cambiarla anula la validación. Hay que leerla despacio, porque alterna ítems negativos.

Fuentes: [Sevilla-González et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7773510/), [Sauro y Lewis 2011](https://measuringu.com/article/when-designing-usability-questionnaires-does-it-hurt-to-be-positive/), [Lewis et al. 2021](https://www.pubmed.ncbi.nlm.nih.gov/31913715/), [MeasuringU, interpretar el SUS](https://measuringu.com/interpret-sus-score/), [Borsci et al., ICCHP 2016](https://eprints.whiterose.ac.uk/118511/1/ICCHP_2016_paper_Pre_Pub_.pdf), [PLoS ONE 2017](https://doaj.org/article/b2d604701bff4d3886d3af09336dcd9f).

### SEQ (Single Ease Question)

- Una sola pregunta **justo después de cada tarea**, "En general, ¿qué tan difícil o fácil le resultó esta tarea?", de 1 (muy difícil) a 7 (muy fácil).
- Funciona tan bien o mejor que medidas más largas y se correlaciona con la tasa de éxito y el tiempo.
- La práctica recomendada es preguntar "¿por qué?" a quien responde 5 o menos.

**En la prueba.** Se agrega una SEQ después de cada tarea (registro, Visión, cambiar nombre, eliminar). Mide la dificultad en el momento, sin depender de la memoria del final de la sesión.

Fuentes: [MeasuringU, 10 cosas sobre la SEQ](https://measuringu.com/seq10/), [Bentley UX Center](https://www.bentley.edu/centers/user-experience-center/measuring-difficulty-doesnt-need-be-difficult).

---

## 5. Cómo redactar las preguntas

### Escalas de acuerdo frente a escalas específicas

Saris, Revilla, Krosnick y Shaeffer (2010) compararon preguntas de "de acuerdo / en desacuerdo" con preguntas cuya escala nombra lo que se mide (por ejemplo, "¿con qué frecuencia...? nunca... siempre"). Las de acuerdo dieron **datos de menor calidad**, por el **sesgo de aquiescencia**, la tendencia a decir que sí. Las preguntas con negación ("no") tuvieron menor confiabilidad. Un estudio de 2015 matiza el hallazgo, porque encontró ambos formatos igual de válidos en una encuesta política.

**En la prueba.** Se mantiene la escala de acuerdo clásica, por tres razones.
1. Es la que pide el director.
2. Es la misma del SUS, que no se puede cambiar.
3. Se lee en voz alta a personas que no ven las opciones, y una sola escala repetida es más fácil de retener que una escala distinta por ítem.

El riesgo de aquiescencia se controla contrastando cada ítem con un dato observado. Si una persona está de acuerdo con que "la aplicación dijo su nombre cada vez" y la observación muestra que falló, la brecha queda a la vista. En el Cap. 4 conviene mencionarlo como límite del instrumento.

Fuentes: [Saris et al. 2010](https://web.stanford.edu/dept/communication/faculty/krosnick/docs/2005/2005_saris.pdf), [repositorio UPF](https://repositori.upf.edu/handle/10230/43541), [contrapunto 2015](https://dare.uva.nl/id/12b46e58-f825-4869-be5f-4659739db769).

### Entrevista cognitiva para probar las preguntas

Willis (*Cognitive Interviewing*, SAGE, 2005) describe la técnica estándar para probar un cuestionario antes de aplicarlo. Se le pide a la persona que piense en voz alta mientras responde, y el entrevistador hace **sondeos verbales** ("¿qué entendió con esta palabra?", "¿cómo llegó a esa respuesta?").

**En la prueba.** Es el nombre técnico de la prueba piloto de comprensión. En el Cap. 4 se puede decir "se hizo una entrevista cognitiva con dos personas (Willis, 2005)".

Fuentes: [Willis, SAGE](https://woodslane.com.au/products/9780761928041), [BLS](https://www.bls.gov/osmr/research-papers/1999/pdf/st990240.pdf), [Conrad, *Methods, Data, Analyses*](https://majournals.bib.uni-mannheim.de/mda/article/download/2025.02/384/747).

### Cómo plantear las tareas

Nielsen Norman Group recomienda que los escenarios de tarea sean **realistas**, que pidan una **acción** y que **no revelen cómo se usa la interfaz**. Usar en la consigna las mismas palabras de la interfaz sesga a la persona, porque solo tiene que buscar esa palabra.

**En la prueba.** Las consignas de las tareas no deben decir "abra Personas y use Eliminar". Deben plantear la situación, por ejemplo "Usted ya no quiere que la aplicación reconozca a esta persona".

Fuente: [NN/g, task scenarios](https://www.nngroup.com/articles/task-scenarios-usability-testing/).

---

## 6. Participantes con discapacidad visual

- **Pensar en voz alta no funciona bien mientras se usa el lector de pantalla.** La persona tiene que escuchar el lector y hablar al mismo tiempo, y no quiere pausarlo. Se recomienda el **protocolo retrospectivo**, preguntar justo después de cada tarea, o el PCTA (*Partial Concurrent Thinking Aloud*, Federici, Borsci et al.).
- **No hablar encima del lector de pantalla** ni de la voz de la app, y **dejar que la persona intente a su manera antes de ayudar**.
- **Las personas ciegas no pueden verificar si el reconocimiento se equivocó.** Hong y Kacorri (ASSETS 2024), con 12 participantes ciegos o con baja visión, encontraron que identificaron solo **la mitad** de los errores de un reconocedor de objetos, y que repetir la tarea no mejoró esa cifra.
- Los estudios de apps para personas ciegas suelen medir la tasa de éxito, el tiempo, la satisfacción y **cuánta ayuda necesitó la persona**.

**En la prueba.**
- Los comentarios se piden **después de cada tarea**, junto con la SEQ, y no durante.
- El conteo de ayudas del investigador tiene respaldo en la literatura.
- El hallazgo de Hong y Kacorri justifica la columna "¿la persona lo supo?" y la P7. Además sugiere una medida nueva: en E1, E2 y E4, preguntar **"¿Qué tan seguro está?"**. Así se ve si la persona confía en un aviso equivocado.

Fuentes: [think-aloud con usuarios ciegos](https://a11y-paradise.onrender.com/reviews/69dfa34858f9e9e9edeb5237), [Federici et al. 2010](https://link.springer.com/article/10.1007/s10339-010-0365-9), [Devoteam](https://creativetech-fr.devoteam.com/2016/06/13/four-tips-to-conduct-usability-testing-with-blind-and-visually-impaired-users/?lang=en), [Hong y Kacorri 2024](https://arxiv.org/abs/2408.03303), [prueba cooperativa con usuarios ciegos](https://arxiv.org/pdf/2205.04917).

---

## 7. Sesgo del entrevistador

Dell, Vaidyanathan, Medhi, Cutrell y Thies (CHI 2012) hicieron 450 entrevistas. Los participantes fueron **2,5 veces más propensos a preferir la tecnología que creían que había desarrollado el entrevistador**, aun cuando era idéntica a la otra o claramente peor. Con un traductor de por medio, el sesgo subió a 5 veces. Los autores piden más atención a este sesgo cuando se trabaja con poblaciones vulnerables.

**En la prueba.** Es el riesgo más serio para la validez. Si quien lee la encuesta es el autor de la app, las respuestas van a salir infladas. Hay tres medidas posibles:
1. que lea la encuesta otra persona (por ejemplo, la profesora Florián o un compañero),
2. no presentar la app como "mi aplicación",
3. decir explícitamente que las críticas son lo que más sirve.

En el Cap. 4 se declara cuál de las tres se usó.

Fuentes: [Microsoft Research](https://www.microsoft.com/en-us/research/?p=162695), [PDF](https://huang.isis.vanderbilt.edu/cs8395-f22/readings/dell-bias.pdf).

---

## 8. Tamaño de muestra y estadística

- **Cuántas personas.** Faulkner (2003) probó con 60 usuarios. Con 5, el porcentaje de problemas encontrados varió de casi 100 % a solo 55 %. Con unos 15, encontró de 90 a 97 %. **Veinte participantes es una muestra adecuada** para encontrar problemas.
- **Cómo reportar porcentajes con 20 personas.** Sauro y Lewis (2005) recomiendan el intervalo de **Wald ajustado**, que suma 2 éxitos y 2 fracasos antes de calcular, porque es el que mejor cubre con muestras de menos de unas 150 personas. El Wald simple debe evitarse con menos de 100. Por ejemplo, 7 de 10 da un intervalo de 39 a 90 %.

**En la prueba.**
- Cada tasa de éxito se reporta con su intervalo, por ejemplo "18 de 20 (90 %, IC 95 % 68-98 %)".
- El criterio de cumplimiento puede apoyarse en el intervalo y no solo en el porcentaje. Por ejemplo, el límite inferior por encima de 70 %. Hay que fijarlo antes de la prueba.

Fuentes: [Faulkner 2003, PubMed](https://pubmed.ncbi.nlm.nih.gov/14587545/), [Human Factors International](https://www.humanfactors.com/newsletters/enough_is_enough.html), [Sauro y Lewis 2005](https://lgreski.github.io/datasciencedepot/references/EstimatingCompletionRatesSauro-Lewis.pdf), [calculadora MeasuringU](https://measuringu.com/wald/), [Lewis y Sauro 2006, JUS](https://uxpajournal.org/wp-content/uploads/sites/7/pdf/JUS_Lewis_May2006.pdf).

---

## 9. Antecedentes de evaluación con usuarios en reconocimiento facial asistivo

No se encontró un estudio que mida el éxito de la tarea con una app de reconocimiento facial y usuarios ciegos de la forma que se propone aquí. Lo más cercano:
- una herramienta de reconocimiento facial en teléfono para personas ciegas, con 96 % de aciertos y tolerancia de hasta 40 grados de giro ([IEEE](https://ieeexplore.ieee.org/document/5626038/)),
- un estudio con 5 usuarios ciegos que reconocía salas y contaba personas, con un 62 % de acierto al contar ([ResearchGate](https://www.researchgate.net/publication/361294246_Smartphone-Based_Cognitive_Assistance_of_Blind_People_in_Room_Recognition_and_Awareness)),
- un estudio que señala que varios sistemas de reconocimiento facial para personas ciegas **nunca se evaluaron con usuarios** ([arXiv 2003.12122](https://arxiv.org/pdf/2003.12122)).

**En la prueba.** Este último punto puede ir en el Cap. 4 como justificación de la prueba con usuarios. Es un vacío que el trabajo llena.

---

## 10. Cómo evaluaron los antecedentes del Cap. 2 y las tesis de inspiración

Revisión hecha sobre los PDF de `recursos/referencias/` y el artículo abierto de Mekonnen et al. en PMC.

### Las ocho aplicaciones asistenciales del Cap. 2

| Trabajo | Cómo evaluó | ¿Usuarios con discapacidad visual? |
|---|---|---|
| Aza et al. 2019 | Exactitud con ocho personas predefinidas, según la altura del usuario | No se reporta un estudio con usuarios |
| VisioFace (Uppin y Gorge 2023) | Exactitud con dos rostros de celebridades y seis muestras de prueba | No |
| Sarwar et al. 2021 | Exactitud en 15 reconocimientos de 3 personas, comparada con Fisherface | No |
| Ngo et al. 2025 | Precisión, recall y F1 del sistema. Los participantes fueron miembros del propio equipo, por eso se eximió la revisión ética | No |
| Sanjar et al. 2024 | Exactitud con fotos de 10 miembros del laboratorio (20 por persona). Ellos mismos critican a otro trabajo por no haberse "probado a fondo con usuarios reales" | No |
| Kumar et al. 2023 | "85 % configurado manualmente" y "los comandos de voz funcionan bien", sin protocolo | No |
| Bharathi et al. 2025 | Capturas de pantalla del funcionamiento, sin cifra de exactitud | No |
| Mekonnen et al. 2025 | Métricas del sistema (tasa de reconocimiento, tiempos, memoria, CPU). Reconocen "pruebas limitadas con usuarios reales" y dejan los estudios con usuarios como trabajo futuro | No |

**Ninguno de los ocho evalúa con personas con discapacidad visual.** Todos reportan solo métricas del sistema (exactitud, F1, tiempos) y ninguno usa un cuestionario.

### El único caso con usuarios reales, fuera del Cap. 2

**DEEP-SEE FACE** (Mocanu et al., IEEE Access, 2018), que está en `recursos/referencias/` pero no en la tabla del Cap. 2, hizo una "evaluación subjetiva" con **5 personas con discapacidad visual de 25 a 65 años**, en interiores y exteriores, sin que supieran qué conocidos estaban presentes. Tenía tres objetivos:
1. si los usuarios podían iniciar el sistema solos,
2. si se enteraban de la presencia de una persona nueva por las señales acústicas,
3. si el sistema servía como complemento del bastón.

No usó cuestionario ni cifras. Las conclusiones salen de conversaciones con los participantes. Por ejemplo, que les pareció fácil de aprender tras un entrenamiento corto, que hubo desconfianza al inicio en las personas mayores y que no lo usarían como única ayuda.

### Las tesis de inspiración del mismo director

- **Laboratorio remoto (UROS).** Es la única con prueba de usuarios.
  - Una encuesta Likert de 19 ítems en Google Forms, con 6 estudiantes.
  - Los ítems son frases de logro ("logré registrarme", "el sistema me notificó que la reserva se hizo").
  - Los resultados se presentan con una figura por grupo de funciones y el porcentaje por opción. De ahí concluye que "los requerimientos funcionales fueron alcanzados".
  - En 16 de 19 ítems el 100 % respondió "totalmente de acuerdo".
- **Las demás** (Chávez, Orozco, baches, zonas construidas, cáncer de mama, vehículos, Lokomat, Machado) validan con pruebas técnicas o de integración, sin encuesta a usuarios.

### Qué implica para DimeQuién

1. **El formato que espera el director es el de UROS.** Ítems Likert de acuerdo, uno por función, con un gráfico de porcentaje por opción. Los ítems D1 de la propuesta son compatibles con ese formato.
2. **UROS muestra las debilidades que la propuesta evita.**
   - El 100 % "totalmente de acuerdo" en casi todo es un efecto techo, que no deja ver diferencias.
   - Los participantes eran estudiantes de la misma escuela, con el sesgo de cortesía de Dell et al.
   - Solo hubo 6 personas.
   - No hubo observación que contrastara las respuestas.
3. **Probar con usuarios con discapacidad visual es un aporte frente a todos los antecedentes.** Ninguno de los ocho lo hizo, y DEEP-SEE FACE lo hizo con 5 personas y sin datos cuantitativos. Se puede decir en el Cap. 4, y conviene considerar una columna "Evaluación con usuarios" en la Tabla 2.1 del Cap. 2.

---

## 11. Resumen de cambios en la propuesta

| Fuente | Cambio |
|---|---|
| ISO 9241-11 | Confirma eficacia, eficiencia y satisfacción como factores |
| ISO/IEC 25022 | Nombre equivocado = ausencia de riesgo. Declarar la cobertura de contexto como límite |
| ISO 25062 | Estructura de la sección de pruebas con usuarios del Cap. 4 |
| Rubin y Chisnell | Las promesas se llaman preguntas de investigación |
| Tullis y Albert | Definir "Parcial" y "error" por escenario antes de la prueba |
| SUS | Agregar el SUS en español validado al final |
| SEQ | Agregar una SEQ después de cada tarea |
| Saris y Krosnick | Se mantiene la escala de acuerdo, y cada ítem se contrasta con un dato observado para controlar la aquiescencia |
| Willis | La prueba piloto es una entrevista cognitiva |
| NN/g | Consignas de tarea sin las palabras de la interfaz |
| Pruebas con usuarios ciegos | Comentarios retrospectivos después de cada tarea, sin hablar encima de la voz |
| Hong y Kacorri | Preguntar "¿qué tan seguro está?" en los escenarios de identificación |
| Dell et al. | Que el autor no lea la encuesta |
| Faulkner, Sauro y Lewis | 20 participantes, porcentajes con intervalo de Wald ajustado |
