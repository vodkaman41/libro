# Trabajo de grado DimeQuién (KnowFace)

Libro de tesis en LaTeX sobre DimeQuién, aplicación Android de reconocimiento facial sin conexión para personas con discapacidad visual. El autor escribe el libro con ayuda de Claude y lo corrigen los directores (el "revisor").

## Estructura

- `libro/`: `main.tex`, `capitulos/*.tex` (Cap. 1 a 5), `anexos/`, `figuras/`, `tablas/`, `referencias.bib`.
- `recursos/`: anteproyecto firmado, PDFs de corrección del revisor, `criterios_de_escritura.md` y `correcciones_recurrentes_revisor.md`.
- `Laboratorio reconocimiento facial/final/`: laboratorio de selección de detector y extractor (experimentos, `src/`, resultados, tablas, figuras, modelos). Los datasets, `.venv` y `.cache` no están en el repo, así que en otro PC no se pueden volver a correr los experimentos sin copiarlos aparte.
- `pruebas/`: protocolos, scripts y resultados de las pruebas del Cap. 4. Las fotos y videos de participantes no están en el repo.
- La app Android no está en este repo. En el PC original vive en `C:\Users\diego\Documents\android\app` (fuentes en `app/src/main/java/com/example/app/`, Room en `data/db/`). Es solo lectura para Claude.

## Antes de redactar

Leer `recursos/criterios_de_escritura.md` y `recursos/correcciones_recurrentes_revisor.md`. Pasar su lista de control antes de cada entrega. Cuando llegue una revisión nueva, añadir una fila al historial y las reglas nuevas en esos archivos.

## Reglas de escritura del libro

**Puntuación.** En la prosa no van dos puntos, punto y coma ni guiones (— o –). Se reescribe con punto, coma o cambiando la oración. Los `:` de `\label{fig:...}` no cuentan.

**INTERNET** siempre en mayúsculas en todo el libro, incluidas tablas. No corregirlo a minúsculas aunque la RAE o una auditoría lo sugieran.

**Vocabulario del revisor.** "persona con discapacidad visual" (no "persona ciega"), "dataset" (no "base de datos" para LFW, FairFace…), "proceso de reconocimiento facial" o "algoritmo" (no "pipeline"), "aplicaciones de asistencia" (no "asistenciales" ni "asistivas"). Siglas de métricas en inglés con su forma en español entre paréntesis, definidas y citadas en la primera aparición. En las pruebas, lo hecho y los resultados en pasado; el veredicto y la descripción del aplicativo en presente. El Resumen es la excepción y va todo en presente, incluidos el objetivo ("es") y los resultados. Nada de muletillas (apenas, solo enfático, ahí, nada) ni juicios sin sustento.

**Cifras.**
- Coma decimal. Las versiones conservan el punto (Android 8.1, WCAG 2.2).
- Tasas medidas en %, nunca "X de cada 100" (excepto en las definiciones de la tabla de métricas del Cap. 2 y en la explicación de FAR 0,1 %).
- Resultados propios con un decimal (93,3 %), dos solo si es menor que 1 % (0,44 %). Cifras de otros autores como las publicaron.
- Espacio fino antes de unidades y porcentaje: `\,\%`, `\,M`, `\,MB`, `\,ms`.
- Conteos en letras hasta diez y en cifras desde 11. Si en una frase un número va en cifras, los demás también.
- Miles según la RAE: 3226 sin espacio, 32\,000 con espacio fino.
- Las tablas del laboratorio salen de `Laboratorio reconocimiento facial/final/experimentos/tablas_libro.py`, así que el formato se cambia ahí.

**Oraciones.** El registro es el de Machado: oraciones declarativas, una idea por oración y conectores explícitos ("por eso", "sin embargo", "además"). Eso no significa encadenar puntos seguidos. Se pone punto cuando cambia la idea y coma o "y" cuando continúa. Solo se cortan las oraciones de más de unas tres líneas.

**Evitar que suene a IA.** Nada de frases gancho de apertura, anuncios con número ("tiene tres rasgos"), metacomentarios ("Esta sección describe"), cierres con moraleja ni el molde repetido de párrafo + anuncio + lista. Tampoco autorreferencias justificativas ("En este trabajo se usa X porque…"). Sí valen la comparación con lo existente ("Este trabajo se diferencia…"), la definición de un término propio y la delimitación del alcance. Toda comparación con apps similares cierra diciendo en qué se diferencia DimeQuién.

**Marco teórico (Cap. 2).**
- Explicar qué es y cómo funciona cada algoritmo, método o tecnología, no solo nombrarlo. Las ecuaciones son bienvenidas si explican el mecanismo (pérdida ArcFace, Umeyama, regla de umbral).
- Es agnóstico. No narra el proyecto ("este trabajo evaluó"). Los datos propios van solo en las subsecciones de selección (p. ej. "Selección del extractor").
- La excepción son las subsecciones de consentimiento y acompañante, que se aterrizan al escenario de este trabajo con ejemplos de apps ya citadas.
- No es el grueso del libro ni debe parecer tesis doctoral. Es preferible una oración a un párrafo y un párrafo a una subsección. Las tablas y figuras se proponen cuando reemplazan prosa, no cuando la duplican.
- Con tres o más elementos comparables se usa `itemize` con `\textbf{Nombre.}` (termina en punto). Lo corto va en prosa.

**Remisiones entre capítulos.** Del Cap. 3 en adelante cada capítulo se lee solo, sin "como se vio en el Capítulo 2" ni `\ref` a capítulos previos salvo que sean imprescindibles. Sí se pueden usar los términos ya definidos (prototipo, umbral, margen, FPIR) sin volver a explicarlos.

**Resultados del laboratorio al libro.** Solo pasa lo que responde a una de tres preguntas (mejor detector, mejor extractor, mejor configuración para reconocer conocidos sin nombrar desconocidos) o lo que cambia una decisión. Nada de DET, desviaciones entre grupos ni figuras que repitan una tabla. Pero lo que sí entra se explica completo: cada experimento (cuántas veces, cómo, de dónde salen los números), los resultados cuantitativos y una referencia para cada herramienta o modelo. El revisor dijo en V4 que el Cap. 3 había quedado escueto. La selección acordada está en `Laboratorio reconocimiento facial/final/historico/PARA_EL_LIBRO.md`.

**Figuras propias.** Deben parecer hechas a mano en PowerPoint. Se arman como PNG con `libro/figuras/capturas/armar_figuras.py` (PIL) y se insertan con `\includegraphics`. Calibri, negro sobre blanco, globos, flechas de bloque y cajas con borde. Sin color, cursiva, íconos ni look TikZ. Los números sobre las capturas van en óvalo blanco con borde negro (función `marca()`). Las capturas de pantalla conservan sus colores.

**Títulos de figuras y tablas.** El `\caption` es una sola frase corta. La explicación va en el párrafo que la cita.

**Pseudocódigo (Cap. 3, algpseudocode).** El revisor (V5) pide pseudocódigo formal: `\Require`/`\Ensure`, variables inicializadas, `\For`/`\While`/`\If`/`\Return` y llamados con nombres descriptivos como `DetectarRostros(cuadro)`. Un paso por renglón, sin volverlo prosa.

**Objetivos del Cap. 1.** El objetivo general, su frase introductoria y los cuatro específicos son copia literal del anteproyecto firmado (`recursos/anteproyecto_ultima_version.pdf`, sección 5). No se editan aunque choquen con estas reglas.

## Forma de trabajo

- **App Android.** El autor la programa. Claude da instrucciones (pasos, archivos, configuración, formato de salida esperado), no escribe el código. El lado del laboratorio (convertir CSV, tablas) sí lo hace Claude.
- **Log de lecturas.** El Cap. 4 dice que las pruebas usaron una "compilación de prueba" que guardaba lecturas, y que el aplicativo entregado no las guarda. El Cap. 3 mantiene dos tablas (personas y configuraciones). El log ya se quitó de la app, así que no se marca como pendiente.
- **Taiga.** Las épicas, las historias #7-#29 y los sprints están volcados en `libro/anexos/anexos.tex`. Los anexos están desactivados con `\iffalse` en `main.tex` hasta el final. No inventar reuniones de seguimiento.

## Contexto largo (leer cuando haga falta)

- `notas-claude/proyecto_knowface_tesis.md`: historia y estado del libro capítulo por capítulo.
- `notas-claude/laboratorio_final.md`: experimentos 1-7, hallazgos (BGR, umbral) y cómo se generan tablas y figuras.
- `notas-claude/pruebas_cap4.md`: estructura del Cap. 4 que fijó el revisor, protocolos y decisiones (4.3 solo con el algoritmo y banco de fotos en pantalla, sin prueba en vivo, sin gama baja).

Cuando una regla cambie, actualizar este archivo para que ambos PC la tengan.
