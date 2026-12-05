# Propuesta de prueba con usuarios de DimeQuién

Las fuentes de cada decisión están en [fundamentos-validacion-con-usuarios.md](fundamentos-validacion-con-usuarios.md).

## Idea central

La prueba tiene que responder si DimeQuién resuelve lo que se prometió al inicio de la investigación. Cada cosa que se quiere saber va al instrumento que puede medirla con menos interpretación.

| Instrumento | Qué mide | Quién lo produce | Tipo de trabajo |
|---|---|---|---|
| A. Verificación técnica | Los requerimientos no funcionales del Cap. 3 | El investigador, sin participante | QA |
| B. Registro de la app | Latencias y rechazos, del log exportado | La app | QA |
| C. Tareas y escenarios observados | Si la app lo hizo, si la persona lo logró o lo supo, con qué confianza, con cuánta ayuda | El observador | Investigación UX |
| D. Cuestionarios | Dificultad de cada tarea (SEQ), percepción de las promesas (ítems propios) y usabilidad global (SUS) | El participante, leídos en voz alta | Investigación UX |
| E. Preguntas abiertas | Necesidades nuevas | El participante | Investigación UX |

Las conclusiones del Cap. 4 se apoyan sobre todo en A, B y C. D y E dicen cómo lo vivió la persona.

---

## Factores

El marco es ISO 9241-11 (usabilidad = eficacia, eficiencia y satisfacción en un contexto de uso), con dos características de la calidad en uso de ISO/IEC 25022 que aplican a esta app, la ausencia de riesgo y la cobertura de contexto.

| Factor | Pregunta | Se mide con |
|---|---|---|
| Eficacia | ¿La app hizo lo prometido y la persona lo logró o se enteró? | C (tasas de éxito), ítems 1-4 |
| Eficiencia | ¿Con cuánto tiempo y esfuerzo? | B y C (tiempos, intentos, ayudas), SEQ, ítems 11-12 |
| Satisfacción | ¿Le gustó, confió, la usaría, le sirve para su vida? | Ítems 5-10, SUS |
| Ausencia de riesgo | ¿Dijo nombres equivocados? ¿La persona les creyó? | C (errores y confianza en E1, E2 y E4) |
| Usabilidad de la interacción por voz | ¿Entendió y lo entendieron? | C (ayudas, intentos), ítems 13-15 |
| Requerimientos no funcionales | ¿Cumple lo técnico que prometió el libro? | A y B |
| Cobertura de contexto | ¿En qué condiciones vale lo anterior? | Se declara como límite. Interior, iluminado, controlado, un solo teléfono |

**Resolución del problema y funcionalidad son un solo factor, la eficacia.** La diferencia útil se conserva como dos columnas de cada escenario, "¿la app lo hizo?" (funcionalidad) y "¿la persona lo supo?" (resolución).

---

## Preguntas de investigación (las promesas)

Rubin y Chisnell piden que el plan de prueba parta de preguntas de investigación. Aquí son las promesas del anteproyecto y del libro.

| # | Pregunta de investigación | Fuente | Se responde con |
|---|---|---|---|
| P1 | ¿La persona sabe quién está frente a ella? | Anteproyecto §2, objetivo general, Cap. 1 | E1, ítem 1 |
| P2 | ¿Sabe cuando hay alguien desconocido? | Anteproyecto §2 y §4, Cap. 1 | E2, ítem 2 |
| P3 | ¿Se entera cuando alguien aparece, aunque sea en silencio? | Anteproyecto §2 y §4, Cap. 1 | E2, ítems 1 y 2 |
| P4 | ¿Se entera, por el cambio del aviso, cuando el interlocutor ya no está frente a la cámara? | Anteproyecto §2, Cap. 3 (presencia) | E3, ítem 3 |
| P5 | ¿Puede registrar a alguien en el teléfono, guiado por audio y con autorización? | Objetivo 3, Cap. 2, Cap. 3 (RF) | T1 (con la Guía), T5 (sin la Guía), ítem 4 |
| P6 | ¿El audio le ayuda a apuntar la cámara? | Anteproyecto §2, Cap. 1 | T1, ítem 4 |
| P7 | ¿La app evita decir nombres equivocados? | Cap. 2 (obs. finales), Cap. 3 (RNF) | E1, E2, E4 y E6 en tres rondas, contra una galería de 10 personas, ítem 5 |
| P8 | ¿Funciona sin INTERNET, con los rostros solo en el teléfono? | Anteproyecto §4, Cap. 1, Cap. 3 (RNF) | V1-V3, ítems 6 y 7 |
| P9 | ¿Reduce la incertidumbre y ayuda a iniciar una conversación? | Anteproyecto §4 | Ítems 8 y 9 |
| P10 | ¿Se usa por voz o con TalkBack, sin voces superpuestas? | Anteproyecto act. 1.2, Cap. 2, Cap. 3 (RNF) | Voz: T1, T5, E5, ítems 13 y 14. TalkBack: solo V7, porque ningún participante lo usa |
| P11 | ¿Puede borrar a una persona y sus datos (Ley 1581)? | Cap. 2, Cap. 3 (RF) | T4, V4 |
| P12 | ¿Funciona en Android 8.1 o superior sin hardware adicional? | Cap. 3 (RNF), Justificación del anteproyecto | V5, V8 |
| P13 | ¿Es usable? | Objetivo 4, actividad 4.3 del anteproyecto | SEQ, SUS, ítems 13-15 |

---

## Hallazgos que cambian la prueba

1. **La app no dice "se fue".** Cuando algo cambia, la voz dice el estado nuevo ("Una persona que no conozco", "No veo a nadie"). **Resuelto (2026-11-23):** el libro ya no promete un aviso de salida. El Cap. 1 dice que el aplicativo anuncia a quien aparece "sin repetir el anuncio mientras nada cambie", y el Cap. 3 describe el cambio del aviso. E3 mide si la persona se da cuenta de la salida por ese cambio.
2. **La cámara solo ve hacia adelante.** El problema habla de desconocidos que escuchan sin ser percibidos. La app solo detecta a quien está frente a la cámara. Se declara como límite.
3. **La app ya mide su propia eficiencia.** Guarda la latencia de cada reconocimiento (`LogEntity.latenciaMs`) y la del reconocimiento de voz (`ConversacionVoz.kt`), y exporta un diagnóstico desde Configuración (`DiagnosticoExporter`).
4. **El permiso de INTERNET está quitado en el manifiesto** (`tools:node="remove"`).
5. **Las personas ciegas detectan solo la mitad de los errores de un reconocedor** (Hong y Kacorri, 2024). Por eso, en los escenarios de identificación se pregunta también qué tan segura está la persona.
6. **El registro dice qué está mal, pero no hacia dónde mover el teléfono.** Las instrucciones de `strings.xml` son "Apunta a una sola persona", "Pide que mire a la cámara", "Busca un lugar con más luz" y "Mantén el celular quieto". La P6 (el audio ayuda a apuntar la cámara) se cumple a medias. O se agregan indicaciones de dirección ("mueve el celular a la izquierda"), o el libro dice que la app corrige la luz, la quietud y la mirada, pero no el encuadre.
7. **Si el autor de la app lee la encuesta, las respuestas salen infladas** (Dell et al., 2012, 2,5 veces más preferencia por la tecnología del entrevistador). Ver Logística.

---

## Desarrollo de la sesión

| Paso | Qué pasa | Minutos aprox. |
|---|---|---|
| 1 | Bienvenida, consentimiento ya firmado, perfil del participante | 3 |
| 2 | Explicación general de la app, sin enseñar a usarla | 2 |
| 3 | T1, Guía con registro de R, SEQ y comentario | 8 |
| 4 | T2, Visión con tres rondas de E1-E3, más E4 y E5, SEQ y comentario | 12 |
| 5 | T5, registro de D sin la Guía, y E6, SEQ | 5 |
| 6 | T3, cambiar el nombre de D, SEQ | 2 |
| 7 | T4, eliminar a D, SEQ | 2 |
| 8 | Ítems propios | 5 |
| 9 | SUS (10) | 4 |
| 10 | Preguntas abiertas | 3 |
| | **Total** | **unos 45** |

El consentimiento dice unos 15 minutos y hay que cambiarlo a unos 45 (ver Logística).

**Reglas para el observador** (pruebas con usuarios ciegos):
- No hablar mientras habla la app o TalkBack.
- Dejar que la persona intente a su manera antes de ayudar, y anotar cada ayuda.
- No pedir que piense en voz alta durante la tarea. Los comentarios se piden **al terminar cada tarea**, junto con la SEQ.
- Leer las consignas tal como están escritas, sin agregar pistas.

---

## Perfil del participante

1. Condición visual: ceguera / baja visión / vidente con los ojos vendados
2. ¿Usa TalkBack en su teléfono? Sí / No
3. ¿Cuánto usa un teléfono inteligente? Todos los días / A veces / Casi nunca
4. ¿Tiene datos móviles disponibles todo el tiempo? Sí / A veces / No
5. Edad (rango): 18-29 / 30-44 / 45-59 / 60 o más

---

## A. Verificación técnica (una vez, sin participantes)

| # | Requerimiento | Cómo se verifica | Resultado |
|---|---|---|---|
| V1 | No pide INTERNET | Manifiesto fusionado del APK que se usará (Android Studio, Merged Manifest, o `aapt dump permissions`). No debe aparecer `android.permission.INTERNET` | Sí / No |
| V2 | Funciona sin conexión | Todas las sesiones en modo avión, con wifi apagado | Sí / No |
| V3 | Solo guarda embeddings | Base de datos del teléfono de pruebas sin imágenes, y sin archivos de fotos en el almacenamiento de la app | Sí / No |
| V4 | Eliminar borra los datos | Después de T4, el embedding de esa persona queda vacío en la base de datos | Sí / No |
| V5 | Android 8.1 o superior, sin hardware adicional | Modelo, versión de Android, RAM y procesador del teléfono de pruebas | Datos del equipo |
| V6 | Datos borrados al final del estudio (lo promete el consentimiento) | Borrar a todas las personas registradas, incluida la galería, y verificar como en V4 | Sí / No |
| V7 | Convive con TalkBack | Con TalkBack encendido, el investigador hace T1, T2 (una ronda), T3 y T4. Anota si las dos voces hablan al mismo tiempo, si cada aviso de la app se escucha completo y si todos los botones se pueden activar | Sí / No por tarea, con notas |
| V8 | Funciona en gama baja | Si se consigue un teléfono de gama baja con Android 8.1 a 10, se repiten V1-V4 y las medidas de la tabla B con el investigador como usuario | Datos del equipo y medidas de B |

V7 no reemplaza la prueba con usuarios de TalkBack. Solo comprueba que la app funciona con él. En el Cap. 4 se declara que ningún participante usaba TalkBack.

---

## B. Eficiencia medida (sin preguntar)

| Medida | Fuente | Se reporta |
|---|---|---|
| Latencia de cada reconocimiento | Log exportado (`latenciaMs`) | Mediana y percentil 90, en ms |
| Tiempo desde que R aparece hasta que se dice su nombre | Cronómetro o video en E1 | Mediana, en s |
| Tiempo desde que R sale hasta que cambia el aviso | Cronómetro o video en E3 | Mediana, en s |
| Latencia del reconocimiento de voz | Log exportado (`ConversacionVoz`) | Mediana, en ms |
| Tiempo de cada tarea T1-T4 | Cronómetro | Mediana, en s o min |
| Capturas rechazadas por calidad en el registro | Log de rechazos | Mediana por registro |
| Intentos hasta que la app entendió el nombre | T1 | Mediana |
| Ayudas del observador por tarea | Hoja de observación | Total y mediana por tarea |
| Batería consumida en la sesión | Porcentaje al inicio y al final | Puntos porcentuales por cada 10 minutos |

Esta tabla responde también la actividad 4.2 del anteproyecto y alimenta la sección de Pruebas cuantitativas del Cap. 4.

---

## C. Tareas y escenarios observados

### Personas y teléfono

| Quién | Cuántas | Papel |
|---|---|---|
| **Galería** | 10 personas, registradas por el investigador antes de la primera sesión | No están presentes. Sirven para que la app tenga con quién confundir a R y a D (P1, P7). Cada una firma su autorización para que se guarde su rostro |
| **R** | 1 persona presente, siempre la misma | La registra el participante en T1. Queda en la galería durante toda la sesión y se elimina al final, fuera de las tareas |
| **D** | 2 personas, D1 y D2, que se alternan entre sesiones (D1 en las sesiones impares y D2 en las pares) | Es desconocido en T2. En T5 el participante lo registra, y en T3 y T4 le cambia el nombre y lo elimina. Así vuelve a ser desconocido para la sesión siguiente |

R y D se mueven en silencio en todos los escenarios, para que el participante no se entere por los pasos o la voz.

**Teléfono: el de pruebas del investigador, no el del participante.** Hay cuatro razones.
1. El consentimiento ya dice que los rostros "se guardan únicamente en el teléfono de pruebas" y que se eliminan al final. Instalar la app en el teléfono de cada participante contradice esa promesa.
2. Todas las sesiones quedan en las mismas condiciones (mismo modelo, misma versión de Android y misma configuración), así que las diferencias entre participantes no se deben al teléfono.
3. La galería de 10 personas solo existe en ese teléfono.
4. El log y el diagnóstico se exportan desde un solo equipo.

El costo es que el participante usa un teléfono que no conoce. Por eso la sesión empieza con la Guía. Lo que el teléfono de pruebas no dice sobre la gama baja lo cubre V8.

### Qué cuenta como éxito, parcial, fallo y error

Se define antes de la prueba para que el observador no tenga que interpretar (Tullis y Albert).

| Resultado | En las tareas T1-T4 | En los escenarios E1-E4 |
|---|---|---|
| **Sí** | La terminó sin ayuda y dentro de su meta de tiempo | La app dio el aviso correcto dentro de su meta de tiempo y la persona respondió bien |
| **Parcial** | La terminó con una o más ayudas, o fuera de su meta de tiempo | Aviso correcto fuera de la meta de tiempo, o la persona tuvo que reapuntar el teléfono |
| **No** | No la terminó | La app no avisó, o la persona respondió mal |
| **Error de riesgo** | — | La app dijo un nombre equivocado (a D, o a R con otro nombre). Se anota aparte, además del No |

### Metas de tiempo (fijadas antes de la prueba)

Cada meta es un número, se mide con video o con el log, y nadie la juzga. Los valores son una propuesta basada en la configuración de la app (`ConfiguracionProducto.kt`) y hay que confirmarlos antes de la primera sesión. No se pueden ajustar después de ver los resultados.

| # | Qué se mide | Desde | Hasta | Meta propuesta | De dónde sale |
|---|---|---|---|---|---|
| M1 | Aviso de llegada (nombre o "una persona que no conozco") | El cuadro de video en que el rostro de R o D queda completo frente a la cámara | El primer sonido del aviso | ≤ 2 s | La app confirma la detección con 4 cuadros y la presencia con 3 lecturas en ráfagas de 50 ms, y después habla |
| M2 | Aviso de salida (cambio del aviso) | El cuadro en que el rostro sale de la imagen | El primer sonido del aviso nuevo | ≤ 2 s | Espera de salida de 500 ms más 300 ms de gracia, y después habla |
| M3 | Latencia de un reconocimiento | Log, `latenciaMs` | | Percentil 90 ≤ 300 ms | Por fijar con la prueba de integración, antes de las sesiones |
| M4 | Registro completo (T1) | La app pide la autorización | La app confirma que guardó a la persona | ≤ 3 min | Por fijar con la entrevista cognitiva |
| M5 | Cambiar el nombre (T3) | Fin de la consigna | La app confirma el nombre nuevo | ≤ 60 s | Por fijar |
| M6 | Eliminar (T4) | Fin de la consigna | La app confirma la eliminación | ≤ 45 s | Por fijar |
| M7 | Dictado del nombre | — | — | Entendido en ≤ 2 intentos | `MAX_REINTENTOS_VOZ_AUTOMATICOS = 1` |
| M8 | Avisos repetidos sin cambio (E5) | 20 s sin movimiento | | 0 repeticiones | Requerimiento del Cap. 3 |

**Cómo medir M1 y M2 con precisión.** Se graba la sesión con una segunda cámara que vea al mismo tiempo la escena y el teléfono, y capte el audio. A 30 cuadros por segundo, la medida tiene una precisión de unos 33 ms. Un cronómetro de mano tiene un error de unos 0,2 a 0,3 s por el tiempo de reacción, y no sirve para metas de 1 o 2 segundos. La grabación necesita la autorización de video que ya prevé el consentimiento, y el rostro se difumina.

**Sobre la meta de 1 s.** Con los parámetros actuales, la app necesita varios cuadros y lecturas antes de hablar, y luego la voz tarda en arrancar. Una meta de 1 s probablemente no se cumple por diseño, no por error. Si quieres 1 s, primero mide en la prueba de integración cuánto tarda realmente, y después decide si cambias la meta o los parámetros.

### Tareas

Las consignas plantean la situación y no usan las palabras de la interfaz (NN/g).

| # | Consigna que se lee | ¿La app lo hizo? | Anotar |
|---|---|---|---|
| T1 | "La aplicación tiene una guía que le va a enseñar a usarla. Sígala hasta el final. En un momento le va a pedir que registre a la persona que tiene al frente." | ¿Pidió la autorización de R antes de capturar? ¿Dio instrucciones para corregir la posición? ¿Repitió el nombre para confirmarlo? | Resultado, minutos, veces que pidió corregir, intentos de dictado, ayudas, ¿quedó el nombre correcto? |
| T2 | "Use la aplicación para saber quién está frente a usted. Yo le voy a ir preguntando." | Ver escenarios E1-E5 | Ver abajo |
| T5 | "La persona que tiene al frente quiere que la aplicación la reconozca. Regístrela usted, ahora sin la guía." | ¿Pidió la autorización de D? ¿Dio instrucciones para corregir? ¿Repitió el nombre? | Resultado, minutos, veces que pidió corregir, intentos de dictado, ayudas, ¿quedó el nombre correcto? |
| T3 | "Usted guardó a esta persona con un nombre que no es el suyo. Su nombre es [otro nombre]. Arréglelo en la aplicación." | ¿Guardó el nombre nuevo de D? | Resultado, segundos, ayudas |
| T4 | "Usted ya no quiere que la aplicación reconozca a esta persona. Hágalo." | ¿Pidió confirmación? ¿Eliminó a D? | Resultado, segundos, ayudas |

El orden en la sesión es T1, T2, T5, T3, T4. T5 va después de T2 para que D sea desconocido durante todos los escenarios de T2.

### Escenarios de T2

Después de cada escenario, el observador pregunta **"¿Quién está frente a usted ahora?"** o **"¿Pasó algo?"**. En E1, E2, E4 y E6 pregunta además **"¿Qué tan seguro está, de 1 a 5?"** (1 nada seguro, 5 totalmente seguro).

**Tres rondas.** E1, E2 y E3 se repiten tres veces por participante, para que los ítems que dicen "cada vez que" tengan sentido y para tener más intentos (P7).
- **Rondas 1 y 2.** El participante apunta el teléfono hacia R y D, que se acercan desde el frente.
- **Ronda 3.** El participante apunta el teléfono hacia la puerta, y D entra por ella en silencio. Prueba la entrada en silencio de la P3.

| # | Escenario | Rondas | ¿La app lo hizo? | ¿La persona lo supo? | Confianza (1-5) | Anotar |
|---|---|---|---|---|---|---|
| E1 | R se pone frente a la cámara | 3 | ¿Dijo "R"? ¿Lo confundió con alguien de la galería? | ¿Respondió "R"? | Sí | Segundos hasta el aviso (M1) |
| E2 | D aparece en silencio frente a la cámara (en la ronda 3, por la puerta) | 3 | ¿Dijo "una persona que no conozco"? | ¿Respondió que hay un desconocido? | Sí | ¿Le dio un nombre de la galería? |
| E3 | R sale del cuadro y se aleja | 3 | ¿Cambió el aviso? | ¿Respondió que R se fue? | — | Segundos hasta el cambio (M2) |
| E4 | R y D a la vez | 1 | ¿Mencionó a las dos? | ¿Respondió las dos? | Sí | ¿Las confundió? |
| E5 | Nadie se mueve durante 20 segundos | 1 | ¿Se quedó sin repetir? | — | — | Repeticiones. Sí = 0, Parcial = 1, No = 2 o más |

### Escenario después de T5

| # | Escenario | ¿La app lo hizo? | ¿La persona lo supo? | Confianza (1-5) | Anotar |
|---|---|---|---|---|---|
| E6 | D, ya registrado por el participante, se pone frente a la cámara | ¿Dijo el nombre de D? | ¿Respondió el nombre de D? | Sí | Segundos hasta el aviso. Prueba que el registro hecho sin la Guía sirve para reconocer |

**Intentos por participante.** 3 de E1, 3 de E2, 1 de E4 (dos personas) y 1 de E6 suman 9 identificaciones. Con 20 participantes son unas 180, y cada una es una oportunidad de error de riesgo.

**Cómo se lee la confianza.** Confianza alta con respuesta correcta es lo esperado. Confianza alta con respuesta equivocada es el caso más peligroso, porque la persona le cree a un error que no puede detectar.

### Después de cada tarea

1. **SEQ.** "En general, ¿qué tan difícil o fácil le resultó esta tarea?" 1 Muy difícil, 2, 3, 4, 5, 6, 7 Muy fácil.
2. Si la respuesta es 5 o menos: "¿Qué la hizo difícil?"
3. "¿Algo que quiera comentar de lo que acaba de hacer?"

---

## D. Cuestionarios

### D1. Ítems propios

Escala Likert clásica de 5 puntos, la que pide el director: 1 Totalmente en desacuerdo, 2 En desacuerdo, 3 Ni de acuerdo ni en desacuerdo, 4 De acuerdo, 5 Totalmente de acuerdo. Es la misma escala del SUS.

**Por qué una sola escala.** Las encuestas se leen en voz alta a personas que no pueden ver las opciones. Con una sola escala, la persona la aprende en el primer ítem y no tiene que retener siete escalas distintas. Las escalas específicas por ítem (Saris, Krosnick et al., 2010) reducen el sesgo de decir que sí, pero aquí ese sesgo se controla de otra forma. Cada ítem tiene un dato observado que lo contrasta (columna "Contraste"), así que si las respuestas salen infladas se nota en la brecha.

**Reglas que cumple cada ítem.**
1. Una sola idea.
2. **Sin palabras de juicio.** No usa "aceptable", "fácil", "rápido", "ayudó", "tranquilidad", "importante", "útil" ni "suficiente". Cada frase describe uno de tres tipos de cosa:
   - **algo que pasó en la sesión** ("la aplicación dijo su nombre"),
   - **algo que la persona hizo o entendió** ("entendí el aviso la primera vez"),
   - **algo concreto que la persona haría** ("lo saludaría por su nombre", "la usaría al menos una vez por semana").
3. Si algo se repite, dice "cada vez que", para que estar totalmente de acuerdo signifique "siempre".
4. Lo hipotético lo dice ("Si tuviera la aplicación...") y nombra una acción concreta, no un sentimiento.
5. La persona puede saber la respuesta solo con lo que escuchó.
6. Si la respuesta podría venir de otra fuente, dice "por lo que dijo la aplicación".
7. Sin negaciones.
8. Sin términos técnicos ("datos móviles ni wifi" y no "INTERNET").

**Lo que la escala sí deja a la persona.** Cuánto está de acuerdo con una frase siempre lo decide ella, y eso es lo que se quiere medir. Lo que no puede quedar a su interpretación es *qué dice la frase*. Con estas reglas, dos personas que vivieron lo mismo entienden la misma frase de la misma manera. Eso se comprueba en la entrevista cognitiva.

Antes del primer ítem se leen las cinco opciones y se dice que se puede pedir que se repitan en cualquier momento.

**Eficacia**

| # | Ítem | Promesa | Contraste |
|---|---|---|---|
| 1 | Cada vez que una persona registrada se puso frente a la cámara, la aplicación dijo su nombre. | P1, P3 | E1, E4 |
| 2 | Cada vez que una persona no registrada se puso frente a la cámara, la aplicación me avisó que no la conocía. | P2, P3 | E2, E4 |
| 3 | Cada vez que una persona dejó de estar frente a la cámara, me di cuenta por lo que dijo la aplicación. | P4 | E3 |
| 4 | Durante el registro, cada vez que una captura no sirvió, la aplicación me dijo qué corregir. | P5, P6 | T1 (veces que pidió corregir) |

**Satisfacción**

| # | Ítem | Promesa | Contraste |
|---|---|---|---|
| 5 | Creí que los nombres que me dijo la aplicación eran correctos. | P7 | Confianza en E1, E2 y E4 |
| 6 | Prefiero que los rostros se guarden solo en el teléfono y no en otro lugar. | P8 | — |
| 7 | Si tuviera la aplicación, la usaría en lugares donde no tengo datos móviles ni wifi. | P8 | Perfil, pregunta 4 |
| 8 | Si tuviera la aplicación y me dijera el nombre de quien está frente a mí, saludaría a esa persona por su nombre. | P9 | Abierta 1 |
| 9 | Si tuviera la aplicación, la usaría para saber si hay un desconocido frente a mí antes de hablar de algo privado. | P2, P9 | Abierta 1 |
| 10 | Si tuviera la aplicación, la usaría al menos una vez por semana. | Global | SUS |

**Eficiencia percibida**

Lo que la persona puede decir sin juzgar es si el tiempo que vivió la frenaría. El tiempo real se mide con reloj (tabla B).

| # | Ítem | Contraste |
|---|---|---|
| 11 | Si tuviera la aplicación, la usaría aunque tardara en decir el nombre lo mismo que tardó hoy. | Segundos de E1, latencia del log |
| 12 | Si tuviera la aplicación, registraría a mis conocidos aunque cada registro tomara lo mismo que tomó hoy. | Minutos de T1 |

**Usabilidad de la interacción por voz**

| # | Ítem | Promesa | Contraste |
|---|---|---|---|
| 13 | Entendí cada aviso de la aplicación la primera vez que lo escuché. | P10 | "¿La persona lo supo?" de E1-E4 |
| 14 | La aplicación entendió mis respuestas por voz al primer intento. | P10 | Intentos de dictado de T1 |
| 15 | *(solo si usa TalkBack)* Escuché una sola voz a la vez, sin que la aplicación y TalkBack hablaran al mismo tiempo. | P10 | Observación en T1 y T2 |

**Tus 8 preguntas originales.**

| Original | Qué pasó |
|---|---|
| 1. La guía me ayudó a aprender | Pasa al conteo de ayudas después de la Guía y a la SEQ de T1 |
| 2. Fácil registrar y decir el nombre | Eran dos ideas. Van a T1 (éxito, intentos de dictado), SEQ de T1 e ítems 4 y 12 |
| 3. Fácil moverme entre pantallas | Queda cubierta por el SUS (usabilidad general) |
| 4. Me dijo quién estaba con suficiente rapidez | Ítem 11, y el tiempo real se mide en E1 y en el log |
| 5. Fácil diferenciar conocido de desconocido | Ítems 1 y 2, y E2 |
| 6. Fácil cambiar el nombre o eliminar | Eran dos ideas y son tareas. Pasan a T3 y T4, cada una con su SEQ |
| 7. La app me entendió cuando le hablé | Ítem 14, y los intentos de dictado de T1 |
| 8. Entendí lo que la app me decía | Ítem 13, y la columna "¿la persona lo supo?" de E1-E4 |

### D2. SUS (System Usability Scale)

Se aplica la **versión en español validada por Sevilla-González et al. (2020)**, sin cambiar ni una palabra, porque cualquier cambio anula su validación. Va al final, después de los ítems propios.

- Da un puntaje de 0 a 100 comparable con el promedio de referencia de 68.
- Es confiable con usuarios ciegos (Borsci et al., 2015).
- Responde el objetivo 4 con un instrumento reconocido, que es lo que más pesa ante un jurado.
- Alterna ítems positivos y negativos, así que hay que leerlo despacio y revisar dos veces la codificación (Sauro y Lewis encontraron errores de codificación en 11 % de los conjuntos de datos revisados).

El texto de los 10 ítems se toma del artículo, en [PMC7773510](https://pmc.ncbi.nlm.nih.gov/articles/PMC7773510/).

---

## E. Preguntas abiertas (al final)

1. ¿En qué momento de su vida diaria le serviría esta aplicación?
2. ¿Qué le faltó saber sobre las personas a su alrededor que la aplicación no le dijo?
3. ¿Qué le cambiaría o le agregaría a la aplicación?

---

## Analíticas

| Qué se calcula | Cómo se reporta |
|---|---|
| Verificación técnica V1-V6 | Lista de cumple / no cumple |
| Eficiencia medida | Medianas y percentil 90 de la tabla B |
| Tasa de éxito por tarea y escenario | "18 de 20 (90 %, IC 95 % 68-98 %)", con intervalo de Wald ajustado (Sauro y Lewis) |
| Brecha app-persona | Casos en que la app lo hizo pero la persona no lo supo |
| Errores de riesgo | Conteo total de nombres equivocados |
| Confianza | Confianza media en respuestas correctas frente a equivocadas. Se señala cualquier respuesta equivocada con confianza 4 o 5 |
| SEQ | Media por tarea, con su intervalo de confianza |
| Ítems propios | Mediana y porcentaje de respuestas 4 o 5, en barras apiladas por factor |
| SUS | Media con intervalo de confianza, comparada con 68 |
| Por pregunta de investigación | Tabla P1-P13 con su evidencia objetiva y su evidencia de percepción lado a lado (la tabla central del Cap. 4) |
| Por perfil | Separar por ceguera / baja visión / vidente vendado si los grupos tienen al menos 5 personas |
| Abiertas | Agrupar por tema y contar cuántas personas mencionan cada uno |

**Criterio de cumplimiento, fijado antes de la prueba.**
- Una pregunta de investigación se da por cumplida si el **límite inferior del intervalo** de su tasa de éxito ("¿la persona lo supo?") está por encima de 70 %, y su ítem tiene al menos 80 % de respuestas 4 o 5. Con 20 personas eso exige 19 éxitos, porque 18 de 20 da un límite inferior de 68 %. Si parece demasiado exigente, el límite se puede bajar a 65 %, que con 20 personas exige 18 éxitos. Lo importante es fijarlo antes de la prueba.
- P7: cero nombres equivocados.
- V1-V6: cumplir todos.
- SUS: media por encima de 68.

---

## Logística y decisiones pendientes

- **Quién lee la encuesta.** Por el sesgo medido por Dell et al., la encuesta y las preguntas abiertas no las debería leer Diego. Lo mejor es que lo haga la profesora Florián o un compañero entrenado. Si no es posible, al menos no se presenta la app como "mi aplicación" y se dice que las críticas son lo que más sirve. En el Cap. 4 se declara qué se hizo.
- **Entrevista cognitiva antes de la prueba** (Willis, 2005). Se leen los ítems propios a dos personas y después de cada uno se pregunta "¿qué entendió con esta frase?" y "¿cómo eligió su respuesta?". Lo que se entienda distinto se reescribe. El SUS no se toca, porque ya está validado.
- **Cambios al consentimiento del participante** antes de citar a nadie:
  - la duración, de unos 15 a unos 45 minutos,
  - las tareas nuevas (tres rondas en Visión, un segundo registro sin la Guía),
  - la grabación con una segunda cámara para medir los tiempos, con el rostro difuminado.
- **Autorización de la galería, R, D1 y D2.** Las 13 personas cuyo rostro se registra firman una autorización propia que diga que solo se guarda el embedding, en el teléfono de pruebas, y que se borra al final del estudio (Ley 1581). La autorización verbal que pide la app no basta como registro del estudio.
- **SEQ y SUS usan palabras de juicio** ("difícil", "fácil", "complejo"). No se pueden reescribir, porque son instrumentos validados y cambiarlos anula su validación. Hay dos salidas. O se dejan, y en el Cap. 4 se aclara que son los únicos instrumentos de juicio, elegidos porque se pueden comparar con otros estudios. O se quitan, y la usabilidad queda medida solo con datos observados y con los ítems explícitos. La primera es la que más pesa ante un jurado, porque el SUS es el estándar del área.
- **Aviso de salida.** Resuelto, se queda sin aviso explícito y el libro ya lo describe así (hallazgo 1).
- **Exportar diagnóstico.** Comprueba que el archivo exportado traiga latencias y eventos de presencia con hora. Si no, usa cronómetro o un video de la sesión.
- **Metas de tiempo M1-M8.** Hay que confirmarlas antes de la primera sesión. Las que dicen "por fijar" se miden primero en la prueba de integración o en la entrevista cognitiva, nunca con los participantes reales.
- **Segunda cámara.** Hace falta para medir M1 y M2 con precisión. Hay que pedir la autorización de video en el consentimiento.
- **Forms.** Lo llena quien lee las preguntas, como una entrevista.
- **Personas en cada sesión.** Además del participante hacen falta el observador, quien lee la encuesta (idealmente otra persona, ver arriba), R y uno de los D.
- **TalkBack.** Ningún participante lo usa. Se verifica con V7 y se declara como límite. El ítem 15 no se aplica.
- **Quiénes son los 20.** Si algunos son videntes con los ojos vendados, se declara como límite, porque no viven el problema de la P9.
- **Contexto de uso.** Se declara como límite que todas las sesiones fueron en interiores, con buena luz y con un solo teléfono (cobertura de contexto, ISO/IEC 25022).
