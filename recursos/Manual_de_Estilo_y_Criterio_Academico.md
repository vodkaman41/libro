---
title: Manual de Estilo y Criterio Académico
subtítulo: Principios de redacción para trabajos de grado de ingeniería, destilados de un corpus de referencia
---

# Manual de Estilo y Criterio Académico

## Propósito de este documento

Este manual es una base de criterio, **agnóstica de tema**: no está escrito para ningún trabajo de grado en particular, ni asume una disciplina, tecnología o metodología específica. Se construyó leyendo de cerca 9 trabajos de grado de ingeniería (Universidad del Valle), tomando de cada uno lo mejor y señalando explícitamente sus peores defectos, para dejar un conjunto de patrones reutilizables en cualquier tesis estructurada en las secciones típicas de un trabajo de ingeniería aplicada: Introducción/Planteamiento, Antecedentes, Marco Teórico, Diseño, Implementación, Pruebas, Discusión, Conclusiones.

Úsalo como referencia de consulta, no como plantilla de contenido: aquí no hay decisiones de tu proyecto, ni ejemplos de tu tema — solo criterio de redacción y estructura que tú aplicas a tu propio contenido.

---

## 0. Los tres fallos que más se repiten (y que debes vigilar activamente)

Estos tres problemas aparecieron, en alguna forma, en **casi todos** los documentos del corpus. Son la primera línea de defensa:

1. **Quiebre de voz.** El registro impersonal ("se propone", "se logró", "se realizó") se abandona en algún punto —casi siempre en la introducción o en las conclusiones— a favor de primera persona singular o plural ("nuestro trabajo", "conseguí ampliar...", "consideramos que..."). Decide **una sola vez**, al empezar a escribir, qué registro usarás (recomendación: impersonal con "se") y audita el documento completo al final buscando fugas de primera persona.
2. **Reporte sin interpretación.** Tablas de resultados, matrices de confusión o gráficas que se muestran sin que el texto explique *qué significa* el número o *por qué* ocurrió ese comportamiento. Fue el defecto más costoso encontrado en el corpus: documentos enteros perdían fuerza argumentativa por narrar muchas figuras casi idénticas sin variar la interpretación.
3. **Descuidos de pulido final.** Comentarios de revisor sin resolver, placeholders sin completar ("ilustrado en la XXX"), definiciones duplicadas por copiar-pegar sin editar. Ningún jurado penaliza más rápido que esto — son errores "gratis" de evitar con una lectura final dedicada exclusivamente a buscarlos.

---

## 1. Principios transversales (aplican a todo el documento)

- **Voz impersonal consistente.** Usa "se" reflejo/pasivo ("se desarrolla", "se valida", "se obtiene") en todo el cuerpo técnico. Reserva cualquier tono personal, si decides usarlo, exclusivamente para Agradecimientos — nunca para Introducción o Conclusiones.
- **Hoja de ruta al inicio de cada capítulo.** Abre cada capítulo con un párrafo breve que anuncie qué secciones siguen y por qué en ese orden.
- **Citación narrativa, no acumulada.** Preferir "Autor et al. (año) propuso/desarrolló/demostró..." sobre "... como se ha demostrado [7], [12], [19]." La cita acumulada al final de una oración diluye el aporte individual de cada fuente. Con formato IEEE numérico, la mejor convención es la híbrida: nombrar al autor en prosa con el año entre paréntesis, y el número de referencia entre corchetes al final de la oración — más legible que acumular corchetes sueltos sin nombrar a nadie.
- **Toda figura y tabla se referencia en el texto antes de aparecer, y se interpreta después.** Nunca dejar una figura "colgando" sin que el párrafo adyacente explique qué debe notar el lector en ella.
- **Justificar, no solo describir, cada decisión técnica.** Cada vez que se elige entre alternativas reales (una tecnología, un algoritmo, una arquitectura, una plataforma), el patrón ganador es: **tabla comparativa con columnas idénticas entre opciones → párrafo que justifica la elección reconociendo explícitamente qué se sacrifica**. Es el patrón más transferible de todo el corpus analizado, independiente del dominio técnico.

---

## 2. El propósito narrativo de las secciones de una tesis de ingeniería (qué debe sentir el lector al terminar cada una)

Antes de escribir una sección, respóndete: **¿qué debe creer el lector cuando termine de leerla que no creía al empezar?** Los documentos mejor escritos del corpus tienen en común que cada tipo de sección cumple un "trabajo" comunicativo único y no lo abandonan a mitad de camino. Esto es el complemento de la Sección 9 (que explica el CÓMO mecánico de la prosa); aquí se explica el PARA QUÉ de cada tramo del documento.

### Introducción, Planteamiento del problema, Justificación, Objetivos

**El trabajo de la sección:** convencer al lector, en el menor número de páginas posible, de tres cosas en orden — (1) el problema es real y le importa a alguien más allá del autor, (2) nadie lo ha resuelto adecuadamente todavía, (3) el enfoque propuesto merece la inversión de tiempo que representa un trabajo de grado. Al cerrarla, el lector debe poder repetir, en una frase, cuál es el problema y qué se promete resolver — si no puede, la sección no cumplió su función, sin importar cuán bien escritas estén las oraciones individuales.

**Cómo lo logran los mejores:** el "embudo" (de contexto amplio a problema puntual) no es solo un truco estructural, es lo que crea sensación de inevitabilidad — cada párrafo estrecha el anterior, de modo que cuando llega la pregunta de investigación, se siente como la única conclusión posible, no como una elección arbitraria. La pregunta de investigación se declara como objeto citable (entre comillas o en línea aparte), dándole al lector un ancla fija a la que puede volver mentalmente durante el resto del documento.

**El detalle fino que casi nadie nota, pero que comunica muchísimo:** ninguna cifra o dato de contexto se repite dos veces con el mismo peso retórico. Si una cifra ya se usó para instalar la urgencia del problema, en la sección siguiente se retoma por referencia ("esta misma cifra...") en vez de reintroducirse como si fuera nueva — repetir un dato así le dice al lector, sin querer, que la sección no avanza, solo da vueltas. Este fue precisamente el defecto que más bajó la calidad de varios documentos del corpus (la misma evidencia repetida casi textualmente entre introducción, planteamiento y justificación).

**El cierre que suele faltar:** la sección de solución propuesta no debe listar lo mismo que dirán los objetivos — debe funcionar como un adelanto: una o dos frases, casi en tiempo futuro, de lo que el lector va a *ver funcionar* al final del documento. Es la promesa que la sección de Conclusiones tiene que saldar explícitamente.

### Antecedentes, Marco Teórico, síntesis/brecha

**El trabajo de la sección (tiene partes con propósitos distintos):**
- *Antecedentes* responde: "¿se conoce el terreno, y hay un espacio real que este trabajo va a llenar?" El lector debe terminar convencido de que se leyó lo suficiente Y de que ningún trabajo existente hace exactamente lo que se propone.
- *Marco Teórico* responde: "¿están las herramientas conceptuales necesarias para entender las decisiones de diseño antes de que se tomen?" No es una enciclopedia — es una caja de herramientas armada a la medida del diseño que sigue.
- *Síntesis final / observaciones* responde: "dado todo lo anterior, ¿qué se va a hacer y por qué?" — convierte la literatura en una decisión.

**Cómo lo logran los mejores:** cada antecedente sigue el mismo ritmo de tres tiempos (qué hicieron, qué lograron, qué les faltó) para que el lector pueda comparar sin esfuerzo — esa uniformidad rítmica es lo que permite que una tabla comparativa se sienta como síntesis natural y no como anexo aparte. En Marco Teórico, cada subtema "aterriza": nunca queda como definición aislada, siempre cierra apuntando hacia el proyecto ("esta propiedad es la que se aprovechará para..."). Ese aterrizaje constante es lo que impide que la sección se sienta como un resumen de curso.

**El detalle fino:** el orden de los antecedentes no es cronológico ni alfabético en los mejores documentos — va de lo más cercano/relevante a lo más lejano, o de lo más simple a lo más sofisticado, para que el lector sienta progresión, no lista. Y el Marco Teórico nunca introduce un concepto que no se use explícitamente después — si se menciona una técnica que finalmente no se usa en el diseño, es señal de que sobra (auditar esto es más fácil al final: releer el capítulo de diseño y tachar del marco teórico todo lo que nunca se citó de vuelta).

### Diseño, Implementación

**El trabajo de la sección:** que el lector termine creyendo que cada decisión de ingeniería fue deliberada, no accidental — que se podría defender, una por una, por qué se eligió X y no Y, incluyendo qué se sacrificó al elegir X. El lector debería poder reconstruir mentalmente la arquitectura del sistema solo con la prosa, sin necesitar ver el código.

**Cómo lo logran los mejores:** la apertura de "propósito + mapa" (ver Sección 9.6) no es un formalismo — le permite al lector, mientras lee el detalle técnico de cada módulo, ubicar mentalmente en qué parte del mapa está y por qué importa. Sin ese mapa, una sección de implementación se siente como una caminata sin final visible; con él, cada parte se siente como una casilla que se va marcando. Cada decisión de diseño sigue la misma anatomía usada en antecedentes (afirmación → desarrollo → cifra o comparación → matiz/trade-off), para que el lector aprenda a "leer" las decisiones con el mismo ritmo en todo el documento — esa coherencia entre secciones refuerza la sensación de un solo autor con un solo criterio.

**El detalle fino:** cuando un documento admite honestamente una falla de ingeniería en medio de la implementación, en vez de restar credibilidad, la aumenta — le confirma al lector que el resto de las afirmaciones también son confiables, no propaganda. Omitir esas fallas para "guardarlas" solo en la sección de trabajos futuros produce el efecto contrario: cuando el lector llega a las conclusiones y descubre una limitación que nunca se mencionó antes, siente que le ocultaron algo durante muchas páginas.

### Pruebas, Resultados, Discusión

**El trabajo de la sección:** convertir números en un veredicto de confianza. El lector no necesita solo saber "cuánto" (una métrica cualquiera) — necesita terminar la sección sabiendo si eso es *suficiente* para el problema planteado al inicio, y por qué.

**Cómo lo logran los mejores:** declarar el resultado esperado antes de medir es la técnica que más peso le da a esta sección, porque convierte cada tabla de resultados en una pregunta con respuesta binaria (¿se cumplió o no?) en vez de un número que el lector tiene que interpretar solo. La Discusión (comparar los resultados propios contra los antecedentes citados) es lo que cierra el arco completo del documento: es el único punto donde el lector ve, lado a lado, lo que otros lograron y lo que este trabajo logró — por eso es también el punto de mayor peso argumentativo de todo el documento y merece tratarse así, no como un anexo opcional.

**El detalle fino:** al interpretar múltiples pruebas o configuraciones seguidas, cambiar el ángulo de análisis en cada una (no repetir la misma plantilla de frase) es la diferencia entre una sección que se lee con atención creciente y una que el lector empieza a hojear en diagonal a partir de la tercera tabla. Y nunca generalizar ("alta usabilidad", "el sistema funciona bien") sin anclar esa generalización a las condiciones exactas en que se probó — el lector técnico (el jurado) desconfía instintivamente de un adjetivo sin número al lado.

### Conclusiones y Trabajos futuros

**El trabajo de la sección:** dejar al lector con una versión comprimida y honesta de qué se aprendió (no solo qué se hizo), y saldar explícitamente la promesa abierta en la Introducción. Es la sección que más se recuerda porque es la última — y la que más rápido delata un documento escrito por partes sin una revisión final unificadora.

**Cómo lo logran los mejores:** las conclusiones temáticas (no una por objetivo, parafraseando el objetivo) funcionan porque cada una revela algo que el lector no sabía todavía, aunque haya leído todo el documento — son una síntesis, no un resumen. Los trabajos futuros que nacen de una limitación ya mencionada en el cuerpo del texto se sienten ganados; los genéricos ("se podría mejorar el modelo") se sienten de relleno.

**El detalle fino — el más importante de todo el documento:** volver a leer la Introducción inmediatamente antes de escribir la primera conclusión, y responder explícitamente, en una oración, si el problema planteado ahí quedó resuelto, parcialmente resuelto, o abrió una pregunta nueva. Esa única oración cierra el arco narrativo de todo el documento — sin ella, el lector termina con la sensación de que la Introducción y las Conclusiones fueron escritas por dos versiones distintas del autor, meses aparte (que es, literalmente, lo que suele pasar si no se corrige a propósito en la revisión final).

---

## 3. Antecedentes y Marco Teórico: el patrón a sostener

Esta suele ser la sección donde primero se demuestra criterio académico, y donde más fácil es degradar la calidad al ampliarla con más referencias. El patrón ganador, sostenido:

1. Narrativa: "Autor(es) (año) desarrollaron/propusieron/integraron [método] para [objetivo]".
2. Resumen técnico compacto del método (1-2 frases).
3. **Cierre evaluativo obligatorio**: una frase que señale la limitación o el trade-off del trabajo citado, conectándolo con el propio proyecto ("aunque X, la dependencia de Y limita..."). No lo abandones al añadir más referencias — es fácil que el ritmo se relaje justo cuando el corpus de antecedentes crece.
4. Tabla comparativa con **columnas idénticas para todos los antecedentes**. Amplíala si se añaden antecedentes nuevos, sin cambiar columnas a mitad de camino.
5. Párrafo de síntesis final que **nombra explícitamente la brecha** que el proyecto llena.

**Antipatrón a evitar activamente:** narrar antecedentes con extensión muy desigual sin criterio (unos con un párrafo, otros con cuatro) — dale a cada antecedente relevante un espacio proporcional a su cercanía con el proyecto, no a cuánto texto tiene el paper original.

**Técnica adicional de alto valor, poco común en el corpus:** verificar la vigencia real de herramientas, APIs, librerías o datasets citados, y decirlo explícitamente si algo ya no está vigente o mantenido. Es una señal de rigor que casi ningún documento del corpus mostró, y es fácil de aplicar en cualquier proyecto de software cuyas dependencias cambian rápido.

**Marco Teórico:**

- **Progresión de lo general a lo específico**, con cada concepto acompañado de su figura de apoyo citada, sin fragmentarlo en sub-subsecciones tipo glosario.
- **Antipatrón mayor a evitar:** convertir el marco teórico en un diccionario de definiciones aisladas de 1-3 líneas sin prosa conectora entre conceptos. Cada subsección debe **cerrar conectando con la siguiente**, o con la decisión de diseño que habilita.
- **Cada elección tecnológica se justifica, no solo se describe.** No basta con explicar qué es una tecnología o técnica — cierra la subsección explicando por qué esa opción (y no otra) es adecuada para el caso propio, idealmente con una comparación breve frente a al menos una alternativa real.
- **Ecuaciones**: numéralas de forma consistente y define cada símbolo inmediatamente después de introducirla. No repitas después la misma definición en Metodología — es una redundancia detectada en más de un documento del corpus.
- **Cierra con una síntesis/observaciones finales** que retome el marco teórico y los antecedentes juntos y anuncie qué decisiones metodológicas se derivan de ellos — es la transición explícita hacia el diseño, y uno de los patrones más consistentemente valorados en el corpus.

---

## 4. Diseño e Implementación

Separar Diseño de Implementación en secciones distintas —en vez de fusionarlos en un solo bloque— fue consistentemente mejor valorado en el corpus: la fusión les restaba claridad a varios de los documentos analizados.

**Diseño:**

- **Patrón repetible por módulo:** figura del módulo (diagrama de entradas/salidas o de flujo) → descripción del algoritmo/lógica → justificación de la decisión de diseño con su trade-off reconocido → (si aplica) pseudocódigo numerado, reservado para lógica condicional no obvia, nunca para lógica trivial.
- **Historias de usuario, backlog o requerimientos:** preséntalos de forma resumida y agrupada por hito, no como volcado completo de un tablero de gestión. Un documento del corpus incluyó el detalle de decenas de sprints en tablas de más de 100 líneas — aporta poco valor argumentativo al lector; una línea de tiempo o agrupación por hito comunica lo mismo en una fracción del espacio.

**Implementación:**

- **Riesgo principal a evitar: que la sección se convierta en manual técnico.** Los documentos del corpus se degradan más aquí que en cualquier otra sección — enumeran nombres exactos de archivos, estructuras de directorios o fragmentos de código extensos sin comentario interpretativo que los conecte con una decisión de ingeniería. Cada fragmento de código o diagrama que se incluya debe ir acompañado de una frase que explique la decisión que resuelve, no solo qué hace.
- **Documenta explícitamente los parámetros ajustables** del sistema (umbrales, resoluciones, frecuencias, tamaños) y por qué se fijaron en esos valores — el patrón de "tabla de parámetros ajustados" funcionó bien en varios documentos técnicos del corpus.
- **Honestidad técnica como fortaleza, no como debilidad.** Uno de los mejores momentos encontrados en todo el corpus fue una subsección que admitía abiertamente fallas de ingeniería concretas durante la implementación. Declara las limitaciones donde ocurren, no las reserves únicamente para la sección de trabajos futuros.

---

## 5. Pruebas y Resultados

Es la sección donde más se juega la credibilidad técnica del trabajo, y donde el corpus mostró la mayor brecha de calidad entre documentos.

- **Define el criterio de éxito antes de medir.** El patrón más fuerte encontrado: fijar de antemano el "resultado esperado" para cada prueba, y luego contrastarlo explícitamente contra el resultado medido ("el valor medido es X; el esperado era Y; por tanto..."). Esto evita el antipatrón de "tabla de números sin discusión".
- **Ficha estandarizada por prueba de integración**: objetivo, precondiciones/hardware requerido, procedimiento, resultado esperado, resultado obtenido. Da trazabilidad perfecta entre cada requerimiento y su validación.
- **Interpreta causas, no solo cifras.** Cuando se reporte una tasa de error o un comportamiento inesperado, identifica la causa técnica concreta y verificable, no una explicación vaga ("el modelo no generalizó bien"). El mejor ejemplo del corpus atribuía cada error a una causa concreta y comprobable.
- **Usa promedios ponderados si las clases o categorías evaluadas están desbalanceadas** — reportar solo el promedio simple puede ser engañoso.
- **Cuidado con generalizar desde muestras pequeñas.** Si las pruebas con usuarios reales incluyen pocos participantes, dilo explícitamente como limitación al interpretar los resultados — no extrapoles conclusiones fuertes sin matizar el tamaño muestral. Este antipatrón apareció en más de un documento del corpus.
- **No caigas en narración mecánica repetitiva.** Si se evalúan múltiples configuraciones o modelos, no describas cada uno con la misma plantilla de frases sin variar la interpretación — un documento del corpus perdió fuerza narrando así más de diez gráficas casi idénticas. Agrupa hallazgos comparables y dedica prosa diferenciada a lo que cambia entre configuraciones.
- **Incluye una sección de Discusión que compare cuantitativamente los resultados propios contra la tabla de antecedentes del Marco Teórico.** Esta fue, en todo el corpus, la práctica que más distinguió a los documentos sobresalientes de los mediocres: contrastar la métrica obtenida contra cifras específicas de los antecedentes citados, tanto para validar coincidencias como para explicar divergencias.

---

## 6. Conclusiones y Trabajos futuros

- **Sintetiza aprendizajes, no repitas objetivos.** El antipatrón más común: parafrasear cada objetivo específico como si fuera una conclusión. El patrón ganador: cada conclusión debe decir *qué se aprendió* (qué trade-off resultó más crítico de lo esperado, qué decisión de diseño tuvo más impacto) y opcionalmente **cómo** se cumplió cada objetivo, no solo que se cumplió.
- **Reconoce limitaciones explícitamente.** Los documentos que envejecen mejor ante un jurado son los que admiten límites concretos del propio sistema en vez de presentarlo como una solución cerrada y perfecta.
- **Trabajos futuros anclados, no genéricos.** Cada línea de trabajo futuro debe derivarse de una limitación o hallazgo ya mencionado en el cuerpo del texto, nunca ser una aspiración genérica ("se podría mejorar el modelo").
- **Vigila el quiebre de voz aquí especialmente.** Las conclusiones son, estadísticamente, el punto del documento donde más frecuentemente aparece una fuga a primera persona después de un documento entero en impersonal. Revisa esta sección por separado buscando ese quiebre.

---

## 7. Checklist de revisión final (antes de dar por cerrada una sección)

- [ ] ¿Hay algún "se"/"nosotros"/"yo" mezclado de forma inconsistente?
- [ ] ¿Toda tabla o figura está referenciada explícitamente en el texto antes de aparecer, y comentada después?
- [ ] ¿Cada decisión técnica importante tiene una frase de justificación con el trade-off reconocido, no solo la descripción de qué se hizo?
- [ ] ¿Los antecedentes/resultados citados cierran con una crítica o comparación, o solo describen?
- [ ] ¿Quedan comentarios de revisor, placeholders ("XXX", "pendiente"), o texto duplicado por copiar-pegar sin editar?
- [ ] ¿Las conclusiones de esta sección sintetizan un aprendizaje o solo repiten lo ya dicho?
- [ ] Si hay una generalización a partir de datos, ¿se menciona el tamaño de la muestra o las condiciones de validez?

---

## 8. Cómo contar la historia: narrativa a nivel de frase, párrafo y capítulo

Esta sección es distinta a las anteriores: no habla de qué debe contener cada sección, sino de **cómo debe moverse la prosa** dentro de ella — cómo se comporta una oración dentro de un párrafo, un párrafo dentro de una sección, y una sección dentro de un capítulo. Se construyó con una lectura fina (oración por oración, no estructural) de los pasajes mejor escritos del corpus. Todas las plantillas de esta sección son ilustrativas y genéricas — usan corchetes en vez de contenido inventado, precisamente para no confundirse nunca con material real de ningún trabajo de grado, propio o ajeno.

### 8.1. La unidad mínima: tres anatomías de párrafo, según qué se esté escribiendo

No existe un solo "párrafo perfecto académico" — existen plantillas distintas según la función del párrafo. Antes de escribir, identifica cuál de estas tres se está construyendo:

**(A) Párrafo expositivo/narrativo — para Antecedentes y Marco Teórico.**

Estructura de 4-5 oraciones: (1) afirmación temática o entrada directa al dato, nombrando el concepto o al autor como sujeto gramatical; (2) desarrollo técnico de qué hace y cómo; (3) cifra o resultado concreto; (4) **cierre con matiz o limitación**, casi siempre con conector concesivo ("sin embargo", "aunque... no..."). Esa última oración es la que engancha con el párrafo siguiente o con la brecha que el proyecto resuelve.

*Esqueleto:*
> [Autor(es)] ([año]) propusieron/desarrollaron [método/sistema] para [objetivo] [n]. [Desarrollo técnico: qué hace, cómo lo hace]. [Cifra o resultado concreto reportado]. Sin embargo, [limitación o trade-off], lo cual [conecta con la brecha o con el párrafo siguiente].

**(B) Párrafo de interpretación de resultados — para Pruebas/Resultados.**

Estructura de 4-6 oraciones: (1) *anclaje* — qué muestra la figura/tabla en general; (2) *dato puntual* — el valor o punto de inflexión observado; (3) *traducción a lenguaje llano* ("es decir", "esto significa que..."); (4) *mecanismo/causa* — por qué ocurre ese comportamiento, razonamiento interno, sin cita externa; (5) *consecuencia práctica* — qué implica para el uso real del sistema; (6, opcional) *síntesis cuantificada* al comparar dos configuraciones.

*Esqueleto:*
> La Fig./Tabla [n] muestra [qué variables/comportamiento general]. A partir de [condición específica], [dato puntual observado], es decir, [traducción a lenguaje llano]. Esto ocurre porque [mecanismo/causa técnica]. En consecuencia, [implicación práctica para el uso del sistema].

**Truco para no sonar repetitivo si se interpretan muchas figuras seguidas** (varios modelos, varias configuraciones): explica el mecanismo general **una sola vez**, y en las figuras siguientes reporta solo el valor puntual sin reexplicar el porqué; varía el verbo de apertura ("se observa", "se deduce", "se interpreta"); y al comparar dos configuraciones, hazlo explícitamente en la misma oración en vez de describir cada una por separado.

**(C) Párrafo de discusión comparativa con literatura — para el capítulo de Discusión.**

Estructura de 4 oraciones: (1) afirmación general sin cifra, que ancla el tema; (2) hallazgo de la literatura **primero**, con cifra y cita; (3) resultado propio, con cifra en la **misma unidad**, para que el contraste sea directo; (4) veredicto — pronombre demostrativo + verbo de comparación + implicación.

*Esqueleto:*
> [Afirmación general sobre el aspecto evaluado, sin cifra]. [Autor] reporta [cifra/hallazgo] en [condición] [n]. En este trabajo se obtuvo [cifra propia] bajo [condición equivalente]. Estos resultados [son consistentes con / coinciden con / se alinean con] la tendencia reportada en la literatura, confirmando que [implicación técnica].

Verbos de comparación útiles (evita verbos de divergencia fuerte como "contradice" — el registro académico prefiere matizar): *son consistentes con, coincide con, de manera similar, se alinea con, respaldan, confirmando, lo que lo distingue de, por su parte*. Si el hallazgo propio es una limitación, no la enfrentes cifra contra cifra: cita literatura que **valide que el problema es conocido** y conéctala con la propuesta de trabajo futuro.

Cierra la sección de Discusión completa con una oración de síntesis que "levante la vista" de las comparaciones puntuales antes de pasar a Conclusiones — es un paso que incluso el mejor ejemplo del corpus, pese a dominar esta técnica párrafo por párrafo, no daba al final de la sección completa (terminaba en el último dato comparado, sin síntesis global). Un recurso complementario útil para ese cierre: concesión + síntesis en construcción paralela ("Si bien..., en síntesis, mientras A ocurre, B...").

### 8.2. Cómo pasar de un párrafo al siguiente sin que se sienta una lista

El mecanismo más usado —y el más importante de aprender— **no es un conector de manual, es repetición**: la oración de apertura de un párrafo retoma una palabra o idea clave del párrafo anterior como su propio sujeto gramatical. Nunca hay un salto temático limpio entre dos párrafos consecutivos.

Además de ese eco, usa estos conectores según la función exacta que se necesita (todos van al **inicio** de la oración, nunca intercalados a media frase):

| Función | Conectores | Cuándo usarlo |
|---|---|---|
| Sumar un caso paralelo | Además, También, Por otro lado | Introducir un antecedente o dato más en la misma dirección |
| Girar hacia una limitación | Sin embargo, No obstante, A pesar de | Justo después de exponer algo positivo, para introducir su límite |
| Cerrar una acumulación y sintetizar | Lo anterior..., En este orden de ideas..., Con base en lo anterior... | Al final de un bloque de 2-4 párrafos que acumularon evidencia, antes de la síntesis o conclusión |
| Avanzar de un tema cerrado a uno nuevo | "Con base en X, ahora se considera Y" / "Terminados los detalles de X, se muestran los requerimientos de Y" | Entre subsecciones — nunca cambiar de encabezado sin esta frase-puente |

### 8.3. La frase-puente entre subsecciones (y por qué no debe saltarse)

Cada subsección importante debería **cerrar anunciando el destino de la siguiente**, no con su último dato técnico. Esto debe ocurrir, como mínimo, en las transiciones introducción→planteamiento, antecedentes→marco teórico, marco teórico→síntesis, y diseño→implementación.

**Método práctico:** no escribir la última oración de una subsección hasta saber cuál será la primera oración de la siguiente. Escribirlas juntas, haciéndolas dialogar ("una vez establecido X, es necesario abordar Y" / "Con base en X, ahora se considera Y").

### 8.4. Ritmo de la oración

- Alternar una oración larga (con subordinadas, para explicar una arquitectura o una cadena causal) con una oración corta de una sola cláusula inmediatamente después. La oración corta va **al final** del párrafo, como veredicto — no desperdiciarla al inicio a modo de titular.
- Usar **dos puntos** para introducir listas de componentes o definiciones término-por-término, nunca para introducir una explicación en prosa continua.
- Usar **punto y coma** para unir dos cláusulas paralelas sin repetir el sujeto — es el recurso ideal para el patrón "valor medido; valor esperado".
- **Regla práctica:** después de cualquier oración de más de 30-35 palabras con varias comas, forzar conscientemente la siguiente oración a tener menos de 15 palabras y a resumir la implicación.

### 8.5. Mostrar el razonamiento, no solo el resultado

El error más costoso detectado en todo el corpus fue reportar dos cifras relacionadas sin explicar la relación entre ellas. La corrección es siempre la misma: **si dos números se comparan, la oración siguiente debe explicar el mecanismo detrás de la diferencia**, no solo repetir cuál es mayor.

Dos técnicas concretas, tomadas de los mejores pasajes encontrados:

- **Posponer el veredicto hasta agotar las premisas.** En vez de anunciar la conclusión y luego justificarla, enumerar cada premisa en su propia oración corta ("También se observa que...", "Y que...") y cerrar recién al final con "Por lo tanto, [conclusión]". Genera tensión narrativa y hace que la conclusión se sienta ganada, no impuesta.
- **Comparar valor esperado vs. valor medido explícitamente, siempre con veredicto.** Nunca dejar una cifra medida sin decir si cumplió o no la expectativa: *"El valor medido fue de X; el esperado era de Y; por lo tanto, [veredicto]."*

### 8.6. Cómo abrir y cerrar un capítulo completo (arco narrativo)

Los capítulos mejor logrados del corpus siguen la misma fórmula:

1. **Apertura:** una oración que declara el propósito del capítulo completo, seguida de un **párrafo-mapa** que anuncia, en el mismo orden en que aparecerán, cada bloque/sección que viene — con conectores secuenciales ("Para empezar...", "Después...", "Finalmente...") o simplemente nombrando cada apartado. Esto crea una expectativa explícita: el lector sabe qué se le va a resolver en este capítulo.
2. **Cierre:** responde punto por punto a esa promesa inicial. Si la apertura prometió que el capítulo resolvería una disyuntiva técnica, el cierre debe decirlo explícitamente — no dejarlo implícito en una tabla.

**Método práctico de revisión:** al terminar de escribir un capítulo, volver a leer su primer párrafo y verificar, oración por oración, que el último párrafo salda cada promesa. Si un capítulo de pruebas promete varios tipos de prueba, ciérralo con un veredicto único que las sintetice — no dejar que esa síntesis caiga por defecto en el capítulo de conclusiones.

### 8.7. Checklist rápido de narrativa (úsalo al revisar, no al escribir en caliente)

- [ ] ¿La oración de apertura de este párrafo retoma una palabra o idea del párrafo anterior?
- [ ] ¿Este párrafo cierra con matiz, limitación o consecuencia, o se queda en el último dato técnico?
- [ ] ¿Hay una oración corta de remate después de cada oración larga con subordinadas?
- [ ] Si se comparan dos cifras, ¿la siguiente oración explica el mecanismo de la diferencia?
- [ ] ¿La última oración de esta subsección anuncia el destino de la siguiente?
- [ ] ¿El capítulo abre con propósito + mapa, y cierra saldando esa promesa punto por punto?
- [ ] En Discusión, ¿el referente citado va antes que el dato propio, en la misma unidad de medida, con veredicto explícito al final?

---

## 9. La voz propia: cálida sin ser pretenciosa, rigurosa sin ser fría

Todo lo anterior en este manual asegura rigor argumentativo. Esta sección se ocupa de algo distinto y más difícil de medir: que el texto se sienta escrito por una persona con criterio propio, no ensamblado por una plantilla — sin caer en ornamentación que no aporta a la comprensión lectora, y sin sonar a manual técnico frío tampoco. Es el punto medio entre dos fallas opuestas, ambas presentes en el corpus: la prosa que suena a folleto de producto o a diccionario (fría, mecánica) y la prosa que se apoya en adornos prestados —epígrafes de autores célebres, metáforas grandilocuentes, vocabulario rebuscado— que no sostienen el argumento y se sienten impostados.

### 9.1. La prueba para distinguir voz de ornamento

Antes de dejar una frase, una cita, una comparación o un giro de estilo, aplícale esta prueba: **si la quito, ¿el lector pierde algo que le ayude a entender o a confiar en el argumento?**

- Si la respuesta es no, es ornamento — bórrala, por bien escrita que esté. Los epígrafes literarios de apertura de capítulo encontrados en varios documentos del corpus (Sección Anexo A.2) fallan esta prueba: quitarlos no le resta nada al argumento, solo estaban ahí para sonar solemnes.
- Si la respuesta es sí —aunque sea una frase modesta, no necesariamente "bonita"— es voz, no ornamento. Un ejemplo real y valioso del corpus: la subsección que admite abiertamente una falla de ingeniería concreta (un sensor que ralentiza el sistema) no es un adorno estilístico, es información que el lector necesita para confiar en el resto del documento — y de paso, es lo que más se siente como "una persona real escribió esto", sin que el autor haya intentado sonar literario en ningún momento.

Esta prueba, aplicada con disciplina, resuelve la tensión que describes: no se trata de añadir estilo, se trata de no quitarle a la prosa lo poco de personal y concreto que ya tiene, y de sí quitarle todo lo decorativo que no gana nada.

### 9.2. Técnicas que dan calidez sin sacrificar rigor

- **Concreción por encima de la vaguedad protectora.** "Se evidenciaron ciertas limitaciones en condiciones adversas" es lenguaje burocrático que no dice nada y sí suena impersonal en el sentido malo (evasivo). "El sistema falla cuando [condición específica], porque [causa concreta]" dice lo mismo con la mitad de las palabras y se siente escrito por alguien que entiende lo que pasó. La concreción es, paradójicamente, la forma más económica de sonar humano — no hace falta adornar nada, basta con ser específico en vez de vago.
- **La palabra más simple que sea precisa, no la más sofisticada.** Preferir "ayuda" a "coadyuva", "para" a "en aras de", "muestra" a "evidencia" cuando ambas cumplen la misma función. El vocabulario rebuscado elegido por cómo suena en vez de por lo que significa es la fuente más común de sonar pretencioso — y casi nunca añade precisión real.
- **Cortar el relleno académico de arranque de frase.** Expresiones como "es menester señalar que", "no está de más mencionar que", "cabe resaltar la importancia de" no aportan información, solo ocupan espacio con la intención de sonar formal. Si una oración empieza así, generalmente se puede borrar el arranque completo y la oración queda igual de clara y más directa.
- **Dirigirse al lector con moderación, sin romper el registro académico.** Una construcción como "conviene detenerse en..." o "vale la pena notar que..." guía al lector de forma casi conversacional sin abandonar la voz impersonal ni caer en la primera persona. Es un recurso encontrado en el mejor pasaje de prosa de todo el corpus (ver Sección 8), y funciona precisamente porque se usa con moderación — dos o tres veces en un capítulo, no en cada párrafo.
- **Variar el ritmo de la oración (ver 8.4) no es solo un recurso retórico, es lo que evita que el texto suene a máquina.** Un documento entero de oraciones de 25-30 palabras, todas con la misma estructura sujeto-verbo-complemento, es lo que produce esa sensación de lectura plana y agotadora — no porque el contenido sea malo, sino porque el pulso nunca cambia. Alternar con oraciones cortas es, literalmente, darle al texto un pulso humano.
- **Dejar visible el criterio de quien decide, no solo el resultado de la decisión.** "Se optó por X" es plano; "se optó por X porque ofrecía el mejor equilibrio entre A y B, aunque eso implicó sacrificar C" muestra a alguien pensando, no solo ejecutando un procedimiento. Esto ya está cubierto como principio de rigor en este manual (justificar con trade-off), pero vale decirlo explícitamente: es también, al mismo tiempo, la técnica que más voz personal aporta sin necesitar ni una palabra decorativa.

### 9.3. La decisión de persona gramatical, tomada a propósito

El manual recomienda voz impersonal ("se") como opción segura por defecto, y esto sigue siendo válido. Pero vale aclarar algo que el corpus no distingue bien: el problema nunca fue usar primera persona plural ("se plantea" vs. "planteamos") — el problema, comprobado una y otra vez, fue **mezclar** ambas dentro del mismo documento sin decidirlo. Un documento escrito enteramente en "nosotros", sostenido con disciplina de la primera página a la última, es una voz tan legítima y tan rigurosa como el "se" impersonal — y suele sentirse más cálida, porque reconoce que hay alguien detrás del trabajo sin caer en el extremo confesional ("me permitió", "logré", que sí rompe el registro académico). Ninguno de los nueve documentos del corpus ejecuta esta opción con disciplina completa; si se elige, hay que sostenerla sin excepción, incluida la introducción y las conclusiones — los dos puntos donde el corpus demostró que más se rompe.

### 9.4. Checklist de voz (aplícalo después del checklist de rigor, no en vez de él)

- [ ] ¿Esta frase, cita o comparación pasa la prueba de la Sección 9.1, o es ornamento que se puede cortar?
- [ ] ¿Hay alguna palabra elegida por cómo suena en vez de por lo que significa?
- [ ] ¿Hay relleno académico al inicio de alguna oración que se pueda cortar sin perder nada?
- [ ] ¿El párrafo deja ver el criterio de quien decide, o solo el resultado de la decisión?
- [ ] ¿Todas las oraciones del párrafo tienen aproximadamente la misma longitud? (si sí, es una alerta de ritmo plano)
- [ ] ¿La persona gramatical elegida ("se" o "nosotros") se sostiene igual en la introducción y en las conclusiones?

---

## Anexo A. Estudio comparado: el "Capítulo 1" en los 9 libros de inspiración

Esta sección es distinta a las anteriores: no da principios generales, sino que **compara directamente** cómo los 9 documentos del corpus resuelven su capítulo inicial (Introducción/Planteamiento/Justificación/Objetivos/Solución propuesta, o su equivalente). Es un estudio de caso, no una regla — sirve para ver el rango real de lo que existe, lo que funciona en cada uno y lo que no, antes de decidir qué adoptar.

### A.1. Qué contiene el "capítulo 1" en cada uno, y cómo está armado

No hay una única convención — incluso dentro del mismo grupo de investigación varía:

| Documento | Qué contiene | Cómo está armado |
|---|---|---|
| Detección de baches (percepción remota) | Introducción, Problemática, Objetivos (general/específicos), Justificación | Secciones al mismo nivel jerárquico, sin envoltorio de "Capítulo 1" — convención de ingeniería civil, más cercana a formato de artículo que de libro |
| Sistema de información para exoesqueleto (maestría) | 1.1 Planteamiento, 1.2 Objetivos, 1.3 Estructura de la solución, 1.4 Estructura del documento | Subsecciones numeradas; sin Justificación separada — el "por qué importa" se diluye dentro del Planteamiento |
| Detección de cáncer de mama (propuesta) | 1 Introducción → 1.1 Justificación, 1.2 Objetivos, 1.3 Descripción del trabajo, 1.4 Organización de los capítulos | La Justificación abre el capítulo, antes que cualquier planteamiento explícito del problema — orden invertido respecto a la mayoría |
| Laboratorio de control remoto SISO | Capítulo 1 "Introducción", sin subsecciones numeradas | Un solo bloque de prosa continua (con epígrafe literario de apertura) que narra contexto, problema, antecedentes y estructura del libro sin cortes de encabezado — el más "narrativo" y el menos "formulario" de los nueve |
| Clasificación multimodal de vehículos | 1.1 Descripción del problema, 1.2 Objetivos, 1.3 Metodología | La Metodología se adelanta al capítulo 1 (no se deja para un capítulo propio); no hay Justificación ni Solución propuesta como secciones separadas |
| Mapeo 3D con sensor láser | 1.1 Planteamiento, 1.2 Objetivos, 1.3 Solución propuesta, 1.4 Estructura del documento | Misma plantilla que el exoesqueleto y LU-SEG (probable convención de escuela/director compartida); epígrafes literarios de apertura |
| Identificación semiautomática de coberturas | Introducción, Problemática, Justificación como secciones separadas | Misma familia que baches, pero con redundancia real: las mismas cifras oficiales se repiten casi textualmente en las tres secciones |
| Segmentación de objetos con robot móvil (LU-SEG) | 1.1 Planteamiento, 1.2 Objetivos, 1.3 Solución propuesta, 1.4 Estructura del documento | Misma plantilla que mapeo 3D; con figuras de contexto general y un quiebre de voz hacia primera persona en la motivación |
| Laboratorio remoto para tele-operación | 1.1 Planteamiento, 1.2 Justificación, 1.3 Objetivos, 1.4 Solución propuesta, 1.5 Estructura del documento | Única plantilla de su familia que sí conserva Justificación como sección propia y explícita |

**Lectura de conjunto:** ni siquiera los cuatro documentos que comparten plantilla casi idéntica (exoesqueleto, mapeo 3D, LU-SEG, laboratorio remoto) coinciden en si la Justificación merece sección propia — dos la incluyen, dos la diluyen. Eso no es un error en sí mismo, es una decisión de diseño del documento; el error real, visto una y otra vez en el corpus, es no decidirlo a propósito y dejar que el contenido de la Justificación "se escape" duplicado hacia la Introducción o el Planteamiento.

### A.2. Por qué funciona o falla cada uno (síntesis crítica)

- **Lo que más se repite como acierto:** anclar el problema con evidencia externa verificable y específica antes de generalizar — cifras oficiales, marco normativo, un recurso institucional concreto (un laboratorio, un dataset, un programa) — en vez de una afirmación de importancia sin respaldo. El documento del laboratorio remoto de tele-operación es el más disciplinado en esto: ancla el problema a un hecho institucional puntual y verificable, no a una tendencia de mercado global — es más persuasivo precisamente por ser más específico y modesto en su alcance.
- **Lo que más se repite como falla evitable:** redundancia entre secciones contiguas (Introducción/Problemática/Justificación repitiendo las mismas cifras casi textualmente) y quiebre de voz (de impersonal a primera persona) justo en la sección de motivación — ambos aparecen en más de un documento y son, de los defectos observados en todo el corpus, los más fáciles de eliminar en una revisión final.
- **Recurso decorativo que no aporta rigor:** los epígrafes literarios de apertura de capítulo (citas de Séneca, Einstein, Tesla, Aristóteles) aparecen en varios documentos de una misma línea de dirección — es un gesto de estilo personal válido, pero ninguno de los documentos que los usa gana claridad argumentativa por ellos; son ornamento, no evidencia.
- **La variante más atípica y más interesante:** el documento del laboratorio de control SISO no divide su capítulo 1 en subsecciones — todo es prosa continua bajo un solo título "Introducción". Funciona porque el autor domina la transición de párrafo a párrafo (ver Sección 8 de este manual); en manos de un escritor menos disciplinado, esa misma decisión produciría un capítulo desordenado. Es una opción de alto riesgo/alto beneficio, no un default recomendable.
- **La variante que mejor resuelve tensión entre rigor y fluidez:** las plantillas con subsecciones numeradas explícitas (Planteamiento/Objetivos/Solución propuesta) dan más andamiaje al lector sin sacrificar demasiado la fluidez narrativa, siempre que las transiciones entre subsecciones sigan el patrón de frase-puente descrito en la Sección 8.3 — de lo contrario, subsecciones numeradas sin buena transición se leen tan cortadas como una lista.

### A.3. El objetivo de tres lectores distintos al leer este capítulo

El mismo capítulo debe satisfacer a tres lectores con expectativas distintas — y ninguno de los 9 documentos lo hace perfecto para los tres a la vez:

- **El lector general** (alguien ajeno al tema) solo necesita entender, en lenguaje llano, qué problema existe y por qué le debería importar. Lo logran mejor los documentos que anclan con una cifra o un hecho concreto y verificable en las primeras líneas (baches, laboratorio remoto de tele-operación) — fallan los que abren con generalidades abstractas sobre el estado de la tecnología antes de decir qué problema resuelven.
- **El evaluador/jurado** busca algo distinto: quiere ver, lo más rápido posible, la pregunta de investigación exacta, los objetivos y cómo se relacionan entre sí — es una lectura de auditoría, no de placer. Lo logran mejor los documentos que declaran la pregunta de investigación como objeto citable, aislado visualmente del resto del párrafo (JPO, LU-SEG) — el documento del laboratorio SISO, pese a su calidad de prosa, es el que más le exige a este lector, porque la pregunta de investigación queda disuelta dentro de un párrafo continuo y hay que buscarla.
- **El investigador/par académico** quiere ubicar el trabajo dentro de un campo: qué línea de investigación, qué grupo, qué antecedente inmediato lo motiva. Lo logran mejor los documentos que sitúan el proyecto dentro de un programa o grupo de investigación real desde la introducción (el exoesqueleto, dentro de un proyecto financiado más amplio; la clasificación de vehículos, ligada a un grupo de investigación con nombre propio) — da legitimidad institucional inmediata, algo que los documentos más autocontenidos no ofrecen.

**La implicación práctica:** un buen capítulo 1 no elige entre estos tres lectores, los atiende en orden — primero el gancho verificable para el lector general, luego la pregunta de investigación aislada visualmente para el evaluador, y en algún punto (Justificación o Planteamiento) la ubicación institucional/de campo para el investigador. Ningún documento del corpus logra los tres igual de bien; la mayoría sacrifica al evaluador (pregunta de investigación diluida en prosa) o al investigador (no menciona línea ni grupo de investigación).

### A.4. Si este capítulo tuviera que ganar un premio a la tesis mejor escrita

Tomando solo lo mejor de los nueve y corrigiendo explícitamente lo peor, así se vería el capítulo 1 ideal — no como plantilla de contenido, sino como **historia que debe quedar contada**, en este orden:

1. **Una frase de anclaje verificable** (un hecho, una cifra, una norma, un recurso institucional concreto) — nunca una afirmación de importancia sin respaldo, y nunca repetida más adelante con el mismo peso retórico.
2. **Estrechamiento progresivo** (embudo) desde ese anclaje hasta el problema específico, sin generalidades de relleno ni figuras decorativas que no aporten información del proyecto concreto.
3. **La pregunta de investigación, aislada visualmente** (entre comillas o en línea aparte) — el capítulo premiado nunca la deja disuelta en un párrafo continuo, sin importar cuán elegante sea la prosa alrededor.
4. **Una Justificación que no repita las cifras ya usadas**, sino que las retome por referencia y añada una dimensión nueva (técnica, económica, social o normativa) que el Planteamiento no cubrió — la decisión de darle sección propia o no es válida en ambos sentidos, siempre que se tome a propósito.
5. **Objetivos como cadena verificable**, escalonados de lo más básico a lo más ambicioso, cada uno redactado de forma que se pueda rastrear literalmente a una actividad y a un hallazgo más adelante en el documento.
6. **Ubicación institucional/de campo explícita** (línea de investigación, grupo, proyecto marco) en algún punto del capítulo — es lo que más frecuentemente falta incluso en los mejores documentos del corpus, y lo que más rápido convence a un lector investigador de que el trabajo no está aislado.
7. **Una Solución propuesta que funcione como adelanto**, no como repetición de los objetivos — una o dos frases, casi en tiempo futuro, de lo que el lector va a *ver funcionar* al final del libro.
8. **Cierre con mapa del documento** — qué capítulo resuelve qué, en el mismo orden en que aparecerán, para que el lector sepa desde la página uno qué promesa se le está haciendo.
9. **Voz impersonal sostenida de principio a fin**, sin la fuga hacia primera persona que apareció, en algún grado, en más de la mitad de los documentos del corpus, casi siempre justo en el párrafo de motivación.

El capítulo que gana un premio no es el que tiene la prosa más elaborada — es el que un jurado puede auditar en cinco minutos (problema, pregunta, objetivos, alcance) y que, al mismo tiempo, un lector ajeno al tema puede leer de corrido sin sentir que le faltan piezas. Ningún documento del corpus logra ambas cosas perfectamente al mismo tiempo; el ejercicio de escribir el propio es, precisamente, no tener que elegir entre una y otra.

---

## 10. Nota final

Ninguno de los documentos del corpus es perfecto — el análisis fue deliberadamente crítico para quedarse solo con lo que funciona. El patrón que más veces apareció como "el mejor rasgo" a lo largo del corpus fue siempre el mismo: antecedente con cierre crítico → tabla comparativa homogénea → síntesis de brecha → justificación de cada decisión con su trade-off admitido, sostenido con el mismo rigor en las secciones más largas y técnicas (diseño, implementación, pruebas), que es exactamente donde la mayoría de los documentos de referencia se debilitan. Ese sostenimiento —no la invención de un estilo nuevo— es el criterio que distingue a un trabajo de grado bien escrito de uno correcto pero desigual.
