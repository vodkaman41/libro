# Protocolo de pruebas de integración y cuantitativas de DimeQuién

Secciones 4.2 y 4.3 del Cap. 4 ("Pruebas, validación y conclusiones", estructura fijada por el revisor). Las pruebas con usuarios (4.4) están en [propuesta-encuesta.md](propuesta-encuesta.md).

Decisiones del autor (2026-11-23):
- Las pruebas cuantitativas se limitan al **algoritmo de reconocimiento en el teléfono**, con un **banco con pantalla**.
- Sin prueba en vivo con voluntarios. Las personas reales están en las pruebas con usuarios, y las condiciones difíciles (lejos, poca luz, contraluz, gafas) se declaran como límite y trabajo futuro.
- El registro y la voz se miden en las pruebas con usuarios (tareas T1 y T5).
- Sin teléfono de gama baja (límite declarado).

Decisión del autor (2026-11-24):
- **4.2 también sin personas.** Los rostros de las fichas son fotografías de LFW en el monitor (A se registra, B es desconocida, seis más para F8), con `pruebas/fotos-4.2/presentar.html` del proyecto Android. Así cada ficha se repite con la misma entrada. 4.4 es la única sección con personas reales, y la Ley 1581 solo aplica ahí.
- 4.2 y 4.3 comparten el montaje del monitor y se hacen en una sola jornada.
- Las fichas que valen son las de `libro/capitulos/04-capitulo4.tex` y la hoja de registro. La tabla de la sección 2 de este protocolo quedó de referencia y todavía menciona personas.
- Límite que se declara: el aplicativo no tiene detección de vida (reconoce fotografías).

---

## 0. Qué responde cada prueba

El objetivo específico 4 pide "validar el desempeño, la precisión del reconocimiento facial y la usabilidad".

| Sección | Pregunta | Prueba |
|---|---|---|
| 4.2 | ¿Los módulos funcionan juntos y cumplen los requerimientos funcionales? | F1 a F13, una ficha por requerimiento, agrupadas por módulo |
| 4.2 | ¿Cumple los requerimientos no funcionales? | V1 a V7 |
| 4.3 | ¿El algoritmo reconoce bien con la cámara real, también con galerías más grandes que las de la calibración? | P1. Precisión |
| 4.3 | ¿Cuánto tarda y cuánto gasta mientras reconoce? | P2. Tiempo y consumo |
| 4.4 | ¿Las personas logran usarlo y cómo lo valoran? | Propuesta de pruebas con usuarios |

**Diferencia con el Cap. 3.** Las pruebas del Cap. 3 compararon modelos con datasets, en el computador, antes de implementar. P1 y P2 prueban el algoritmo ya implementado, con la cámara y el procesador del teléfono. Así se cierran los dos límites que declara el Cap. 3: la calibración se hizo con fotografías procesadas en el computador y con galerías de diez personas.

---

## 1. Preparación común

1. **Versión fija.** Todas las pruebas con el mismo APK. Anotar `versionName`, fecha de compilación y `CONFIG_VERSION` de `ParametrosCalibracion.kt`. Si la app cambia, se repiten las pruebas afectadas.
2. **APK de depuración** (debug), para poder sacar la base de datos con `adb` (sección 6).
3. **Configuración por defecto.** Restaurar valores en Configuración: sensibilidad Normal (umbral 0,67, margen 20 %), Rendimiento Equilibrado, Exigencia Normal, 10 capturas de registro.
4. **Datos del teléfono (V5).** Modelo, versión de Android, RAM, procesador, almacenamiento libre.
5. **Modo avión** con wifi apagado durante todas las pruebas (es también V2).
6. **Hora sincronizada.** Teléfono y computador con la hora automática de la red, para cruzar los tiempos del banco con los de la tabla `log`.

---

## 2. Pruebas de integración (4.2)

Formato tomado de la tesis de Orozco (4.2 "Pruebas de integración"), decisión del autor del 2026-11-23. El modelo convertido y los dos errores de preparación del rostro (orden de colores y RANSAC) **no** van en el libro.

**Qué es una prueba de integración aquí.** Verificar que los módulos del aplicativo funcionan juntos, es decir, que la información fluye bien desde lo que hace el usuario hasta el procesamiento, el almacenamiento y lo que el aplicativo dice o muestra. Las pruebas se diseñan a partir de los requerimientos funcionales del Cap. 3, y se agrupan por los mismos módulos del Cap. 3. Así queda la trazabilidad completa, del requerimiento al módulo que lo implementa y a la ficha que lo prueba.

**Ficha de cada prueba**, como en Orozco:

| Campo | Contenido |
|---|---|
| Requerimientos | Los requerimientos funcionales que cubre, como están escritos en el Cap. 3 |
| Tipo de prueba | Integración |
| Hardware | Teléfono de pruebas (modelo y versión de Android) |
| Software | DimeQuién, versión y fecha de compilación |
| Objetivo de la prueba | Qué se comprueba, nombrando los módulos que se integran |
| Procedimiento | Pasos numerados |
| Resultado esperado | Uno por paso, tomado de los criterios de aceptación de la historia |
| Resultado obtenido | Lo que hizo el aplicativo, con capturas y lo que dijo en voz alta. Cumple o no cumple |

Cada módulo cierra con un párrafo que dice si se cumplen sus requerimientos. Si una ficha no cumple, se corrige la app y se repiten las fichas del módulo.

**Quién y cómo.** El autor, con una persona de apoyo frente a la cámara. Capturas de pantalla en cada paso clave, y una grabación de pantalla con audio (la grabadora de pantalla de Android) para anotar lo que dijo el aplicativo.

### 4.2.1 Módulo de configuración

| Ficha | Requerimientos | Objetivo de la prueba | Procedimiento | Resultado esperado |
|---|---|---|---|---|
| F1 | Permitir ajustar la velocidad de la voz, la sensibilidad, la exigencia y el rendimiento | Comprobar que cada ajuste se guarda en la base de datos y lo usan la voz y el algoritmo de reconocimiento | 1. Cambiar Velocidad de voz a Lenta. 2. Ir a Visión con una persona registrada. 3. Cambiar Sensibilidad a Estricta. 4. Reconocer a la persona y sacar `app.db`. 5. Cerrar y abrir el aplicativo. 6. Restaurar valores | 1. El diálogo muestra el valor elegido. 2. El nombre se dice más despacio. 3. Sensibilidad muestra Estricta. 4. La tabla `log` registra un umbral de 0,60. 5. Los ajustes se conservan. 6. Todo vuelve a los valores por defecto |

### 4.2.2 Módulo de documentación

| Ficha | Requerimientos | Objetivo de la prueba | Procedimiento | Resultado esperado |
|---|---|---|---|---|
| F2 | Ofrecer una guía que enseñe a usar el aplicativo | Comprobar que la Guía usa las pantallas reales de Agregar persona y Visión, y que lo registrado en la lección 2 se reconoce en la lección 3 | 1. Abrir la Guía desde el Menú de inicio. 2. Lección 1, decir "sí" tras el tono. 3. Lección 2, registrar a la persona de apoyo. 4. Lección 3, apuntar a la misma persona. 5. Lección 4, deslizar dos dedos. 6. Decir "empezar" | 1. Dice la lección 1. 2. Da la lección por lograda. 3. El encabezado dice "Guía · Lección 2 de 4" y guarda a la persona. 4. Dice su nombre. 5. Cambia de pantalla y avanza. 6. Termina en Visión |

### 4.2.3 Módulo de reconocimiento facial

| Ficha | Requerimientos | Objetivo de la prueba | Procedimiento | Resultado esperado |
|---|---|---|---|---|
| F3 | Detectar los rostros que aparecen frente a la cámara. Reconocer a las personas registradas y anunciar su nombre | Comprobar la cadena completa, de la cámara al detector, el extractor, la decisión con las personas guardadas en la base de datos y la voz | 1. Abrir Visión sin nadie al frente. 2. La persona registrada se pone a 1 m, de frente. 3. Sacar `app.db` | 1. Dice "No veo a nadie". 2. Muestra y dice su nombre. 3. La tabla `log` tiene lecturas con su `idPersona` y una distancia menor que el umbral |
| F4 | Anunciar como desconocidas a las personas que no están registradas | Comprobar que un rostro sin persona cercana en la base de datos se anuncia como desconocido | 1. Una persona no registrada se pone a 1 m. 2. La registrada se pone a su lado | 1. Dice "Una persona que no conozco". 2. Dice el nombre seguido de "Una persona que no conozco", en un solo anuncio |
| F5 | No repetir el anuncio mientras las mismas personas sigan frente a la cámara | Comprobar que el seguimiento de ML Kit y la presencia evitan anuncios repetidos | 1. La persona registrada se queda 20 s frente a la cámara. 2. Gira la cabeza menos de 1 s y vuelve. 3. Sale del cuadro | 1. Su nombre se dice una sola vez. 2. No se dice de nuevo. 3. Dice "No veo a nadie" |

### 4.2.4 Módulo de registro y gestión de personas

| Ficha | Requerimientos | Objetivo de la prueba | Procedimiento | Resultado esperado |
|---|---|---|---|---|
| F6 | Solicitar la autorización de la persona antes de registrarla | Comprobar que sin autorización no se enciende la cámara ni se guarda nada | 1. Abrir Agregar persona. 2. Decir "no". 3. Sacar `app.db` | 1. Pide la autorización con la cámara apagada. 2. Dice "Sin su permiso no puedo guardar su cara" y la cámara sigue apagada. 3. La tabla `personas` no cambia |
| F7 | Registrar a una persona nueva con instrucciones por voz. Recibir nombres por voz o por teclado | Comprobar el flujo completo, de la autorización a la captura guiada, la fusión, el guardado en la base de datos y el reconocimiento en Visión | 1. Decir "sí" a la autorización. 2. Poner dos personas en cuadro. 3. Dejar una sola, de frente y quieta. 4. Dictar el nombre y decir "sí". 5. Repetir con un nombre que ya existe. 6. Ir a Visión con la persona al frente | 1. Enciende la cámara. 2. Dice "Apunta a una sola persona". 3. Dice "Ya tengo las fotos". 4. Repite el nombre y dice "Guardé a…". 5. Dice "Ya hay alguien con ese nombre". 6. Dice su nombre |
| F8 | Permitir consultar las personas registradas | Comprobar que la lista se lee desde la base de datos | 1. Con 7 personas registradas, abrir Personas. 2. Decir "lista". 3. Decir "siguiente". 4. Decir un nombre | 1. Dice "Hay 7 personas". 2. Lee 5 nombres. 3. Lee los 2 siguientes. 4. Abre su detalle |
| F9 | Permitir editar el nombre de una persona registrada | Comprobar que el nombre nuevo se guarda y Visión lo usa | 1. En el detalle, decir "editar". 2. Dictar el nombre nuevo y decir "sí". 3. Ir a Visión con la persona al frente | 1. Pide el nombre. 2. Pregunta "¿Cambiar el nombre a…?" y lo guarda. 3. Dice el nombre nuevo |
| F10 | Permitir eliminar a una persona registrada | Comprobar que eliminar borra a la persona de la base de datos y Visión deja de reconocerla | 1. En el detalle, decir "eliminar". 2. Decir "sí". 3. Decir "eliminar" otra vez. 4. Sacar `app.db`. 5. Ir a Visión con la persona al frente | 1. Pregunta "¿Eliminar a…?". 2. No borra. 3. Borra. 4. La fila ya no está en `personas`. 5. Dice "Una persona que no conozco" |

### 4.2.5 Interacción por voz y gestos

| Ficha | Requerimientos | Objetivo de la prueba | Procedimiento | Resultado esperado |
|---|---|---|---|---|
| F11 | Recibir comandos por voz | Comprobar que el reconocedor de comandos y la navegación funcionan juntos en cada pantalla | 1. En cada pantalla, tocar Hablar y decir cada palabra de la tabla de palabras que sirve ahí. 2. Decir "visión", "guía", "menú" y "configuración" desde otra pantalla | 1. Suena el tono, el botón dice "Escuchando" y hace lo que indica la tabla. 2. Lleva a la pantalla nombrada |
| F12 | Comunicar sus avisos e instrucciones por voz | Comprobar que la voz propia y TalkBack no se superponen | 1. Sin TalkBack, repetir F3 y F6. 2. Con TalkBack, repetir F3 y F6. 3. Negar el permiso de micrófono | 1. El aplicativo habla con su voz. 2. Habla solo TalkBack y lee el recuadro de Visión cuando cambia. 3. Lo dice en voz alta y las opciones se tocan |
| F13 | Permitir navegar entre pantallas con gestos táctiles propios del aplicativo | Comprobar que cada gesto lleva a su pantalla | 1. Sin TalkBack, hacer cada gesto de la tabla de gestos | 1. Cada gesto lleva a la pantalla indicada |

### 4.2.6 Requerimientos no funcionales

Una sola tabla con requerimiento, cómo se verificó y resultado.

| # | Requerimiento | Cómo se verifica |
|---|---|---|
| V1 | Conectividad, sin INTERNET | Android Studio, Merged Manifest del APK, o `aapt dump permissions app-debug.apk`. No debe aparecer `android.permission.INTERNET`. Todas las fichas en modo avión |
| V2 | Privacidad, únicamente embeddings | Sacar `app.db` (sección 6) y revisar que la tabla `personas` tenga nombre, embedding y fecha, sin imágenes, y que la carpeta de la app no tenga fotos |
| V3 | Accesibilidad | Fichas F12 y F13 |
| V4 | Plataforma | Modelo, versión de Android, RAM y procesador del teléfono |
| V5 | Almacenamiento | Tamaño instalado en Ajustes, Aplicaciones, DimeQuién, con 0 y con 30 personas registradas |
| V6 | Memoria | Pico de RAM medido en P2 |
| V7 | Versiones | Versiones del `build.gradle.kts` y `libs.versions.toml` del APK probado |
| — | Gama baja | **No se hace** (no hay teléfono). Se declara como límite |

---

## 3. Pruebas cuantitativas del algoritmo (4.3)

Las dos pruebas usan el mismo montaje.

### Montaje del banco con pantalla

- Monitor o portátil con brillo fijo al 100 %, en un cuarto con luz encendida pero sin reflejos sobre la pantalla.
- Teléfono en un trípode o soporte, de frente al monitor, a la distancia en que el rostro ocupe entre el 25 % y el 40 % del ancho de la imagen de Visión. Marcar la posición para no moverla.
- Un script en el computador presenta las fotografías a pantalla completa, guarda la hora exacta de cada una y graba el audio del teléfono con el micrófono del computador, para medir cuándo habla la app.

**Por qué una pantalla negra entre fotografías.** ML Kit sigue un rostro de un cuadro al siguiente por su identificador, y la presencia conserva el nombre ya confirmado. Si dos fotografías aparecen seguidas en el mismo lugar, el aplicativo las podría tratar como un solo rostro. Con 1,5 s de negro entre fotografías, el rostro desaparece más que la espera de 350 ms y la ausencia temporal de 650 ms del nivel Normal, así que cada fotografía empieza como un rostro nuevo.

### P1. Precisión

**Fotografías.** Elegidas al azar con semilla fija, para que se puedan repetir.
- **Registrados.** 30 personas de LFW con al menos 6 fotografías. Cada una se registra en Agregar persona mostrando su primera fotografía en la pantalla, que equivale a un registro real, una sola sesión frente a la cámara. Nombres P01 a P30, escritos con el teclado.
- **Consultas de registrados.** Las fotografías 2 a 6 de cada registrado, 5 por persona.
- **Desconocidos.** 350 fotografías de FairFace de adultos, 50 por cada uno de los siete grupos.

**Dos corridas.**

| Corrida | Galería | Consultas de registrados | Desconocidos | Fotografías | Duración aprox. |
|---|---|---|---|---|---|
| P1-10 | P01 a P10 | 50 | 350 | 400 | 30 min |
| P1-30 | P01 a P30 | 150 | 350 | 500 | 38 min |

Cada fotografía se muestra 3 s, con 1,5 s de negro antes. El orden se mezcla al azar dentro de cada corrida.

**Datos.** Tabla `log` de `app.db` (sección 6). Cada fila trae la hora, el identificador del rostro, si fue conocido o desconocido, la persona y la distancia. El script cruza cada fila con la fotografía que estaba en pantalla a esa hora.

**Métricas.**

| Métrica | Qué es |
|---|---|
| TPIR | Consultas de registrados que reciben su nombre correcto |
| Nombre equivocado | Consultas de registrados que reciben el nombre de otro registrado |
| Sin respuesta | Fotografías que no dan ninguna lectura en sus 3 s, porque no se detectaron o se descartaron por pose o calidad |
| FPIR | Desconocidos que reciben el nombre de algún registrado, en total y por grupo de FairFace |

Se calculan **por lectura**, con cada fila del `log`, y **por anuncio**, aplicando la regla de presencia de la app (dos lecturas seguidas con el mismo nombre), que es lo que oiría el usuario. Cada tasa va con su intervalo de confianza del 95 % (Wilson). Si ningún desconocido recibe un nombre en 350, el límite superior es 3/350 = 0,86 % (regla del tres), así que se puede afirmar con 95 % de confianza que la FPIR es menor que 1 %.

### P2. Tiempo y consumo

**Tiempos del algoritmo**, de la corrida P1-10:
- **Por comprobación.** `latenciaMs` de cada fila del `log`, mediana y percentil 90.
- **Por etapa.** Al inicio de la corrida, activar el diagnóstico de Visión cinco veces (60 s cada una) y sacarlo con `dev/pruebas.sh diag sacar` (la app no tiene botón para exportarlo). El diagnóstico se enciende solo en el APK de depuración, con `dev/pruebas.sh diag on`, y se apaga con `diag off`. Mediana y percentil 90 de la detección de ML Kit (`tiempoDeteccionMlkitMs`), el preprocesamiento y la inferencia de MobileFaceNet (`tiempoPreprocesoMs`, `tiempoInferenciaMs`) y la decisión (`duracionMs` de MATCH).
- **Hasta el aviso (M1).** Desde que aparece la fotografía de un registrado hasta que empieza a sonar su nombre, con la hora de la fotografía y el audio grabado.
- **Cambio del aviso (M2).** Desde que la fotografía se apaga hasta que empieza a sonar el aviso nuevo.

**Consumo**, en Rendimiento Equilibrado:
- **Batería.** Teléfono al 100 %, brillo de pantalla fijo, modo avión. Visión abierta 60 min durante las corridas de P1. Puntos porcentuales por hora.
- **Memoria RAM.** Profiler de Android Studio con la app de depuración. Pico de memoria en Visión durante una corrida y en Agregar persona durante un registro. Sustenta el requerimiento de 4 GB.
- **Almacenamiento.** V6.

---

## 4. Metas fijadas antes de medir

No se ajustan después de ver los resultados.

| # | Meta | Prueba |
|---|---|---|
| M1 | Aviso del nombre en 2 s o menos desde que aparece el rostro (mediana) | P2 |
| M2 | Cambio del aviso en 2 s o menos desde que el rostro desaparece (mediana) | P2 |
| M3 | Procesamiento de una comprobación en 300 ms o menos (percentil 90) | P2 |
| M4 | TPIR de al menos 95 % por anuncio, galería de 10 | P1 |
| M5 | FPIR menor que 1 % con 95 % de confianza, galería de 10 | P1 |
| M6 | Batería, menos de 15 puntos porcentuales por hora | P2 |
| M7 | Pico de RAM menor que 1 GB | P2 |
| M8 | Todas las fichas F1 a F13 y las verificaciones V1 a V7 cumplen | 4.2 |

M4 y M5 se fijan para la galería de 10, comparable con la calibración del Cap. 3. La galería de 30 se reporta para mostrar el efecto de registrar más personas, sin meta.

---

## 5. Orden de trabajo

| Día | Qué | Quién |
|---|---|---|
| 1 (mañana) | Montaje del banco, preparación, fichas F1 a F13 y verificaciones V1 a V7 | Autor |
| 1 (tarde) | Eliminar a las personas de 4.2, registro de P01 a P30, corridas P1-10 y P1-30, con P2 durante las corridas | Autor |

Lo que prepara Claude:
1. Script de presentación: elige las fotografías con semilla fija, las muestra con el negro intermedio, guarda la hora de cada una y graba el audio.
2. Script de análisis: lee `app.db`, el diagnóstico y el audio, calcula las tasas con intervalos y los tiempos, y genera las tablas y figuras del libro.
3. Plantilla de la ficha en LaTeX, para pasar cada ficha al libro con sus capturas.
4. El texto de 4.2 y 4.3 con los resultados.

---

## 6. Cómo sacar la base de datos del teléfono

Con el APK de depuración y el teléfono conectado por USB:

```
adb exec-out run-as com.example.app cat databases/app.db > app.db
adb exec-out run-as com.example.app cat databases/app.db-wal > app.db-wal
```

Copiar también el archivo `-wal` (o cerrar la app antes), porque Room guarda allí los cambios recientes. Otra opción es Android Studio, App Inspection, Database Inspector, exportar la tabla `log`.

---

## 7. Límites que se declaran en el libro

- Un solo teléfono, sin gama baja.
- En el banco los rostros son fotografías en un monitor, con luz plana y a una distancia fija. No se prueban rostros reales en movimiento, distancias mayores, poca luz, contraluz ni gafas. Las personas reales se prueban en 4.4, en interiores con buena luz.
- Las condiciones difíciles quedan como trabajo futuro (Cap. 5).
