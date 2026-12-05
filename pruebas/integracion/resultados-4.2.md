# Resultados de las pruebas de integración (4.2)

Consolidado para pasar al libro. Fichas y pasos según `trabajo de grado/pruebas/hoja-registro-integracion.md`.
Evidencia en esta carpeta: capturas `F<ficha>_p<paso>.png`, cuadros del video en `figuras/`, copias de la base de datos en `db/db_<fecha>/` (abrir `databases/app.db` con sqlite3; los embeddings van en float32 big-endian) y en `video/`. Las fotografías usadas están en `../fotos-4.2/`.
- La grabación completa (1,1 GB) **no se copió**. Está en `Documents/android/app/pruebas/integracion/video/grabacion_4.2_parte1.mp4`: pantalla y audio de 00:54:04 a 01:23:33 (29 min 29 s). **Hora = 00:54:04 + segundo del video** (±1 s, calibrado con la primera lectura de F7 paso 6).
- `video/F8_lista_01-17-00.m4a`: audio de la lectura de la lista (F8).
- `video/habla.txt`: segmentos de voz del audio con su hora (umbral de −35 dB). Incluye tonos y la voz del autor.
- `video/cuadros/`: tiras de cuadros usadas como evidencia.

## Datos que van en todas las fichas

| Dato | Valor |
|---|---|
| Fecha de las pruebas | 2026-11-24 |
| Teléfono | Samsung SM-A566E (Galaxy A56) |
| Android | 16 (API 36) |
| Procesador | Samsung Exynos s5e8855, arm64-v8a |
| RAM | 7,6 GB (MemTotal 7 598 488 kB) |
| APK | `versionName` 1.0, `versionCode` 1, depuración, compilado el 2026-11-24 00:23, rama `feature/induccion` |
| `CONFIG_VERSION` | 3 |
| Rostros | Fotografías de LFW en el monitor (`pruebas/fotos-4.2/`). A = Abdullah Gul (`A1` registro, `A2` consulta). B = Adam Sandler. C = Abdullah al-Attiyah (`C1` registro, `C2` consulta), para la Guía. F8 = primera fotografía de seis personas más |

## Requerimientos no funcionales

| # | Requerimiento | Cómo se verificó | Resultado | Evidencia |
|---|---|---|---|---|
| V1 | Conectividad | Permisos del APK instalado (`dumpsys package`): cámara, micrófono, vibración, `ACCESS_NETWORK_STATE`. **Sin `INTERNET`**, que el manifiesto quita con `tools:node="remove"`. Pruebas en modo avión | **Cumple** | `dev/pruebas.sh no-funcionales` |
| V2 | Privacidad | Tabla `personas`: `idPersona`, `nombre`, `embedding` (BLOB), `fechaRegistro`. Ninguna imagen (`.jpg`, `.png`, `.webp`) en la carpeta de la app. No existe `files/diagnostico` | **Cumple** (con 0 personas; confirmar el tamaño del embedding tras F7) | `db_20261124_005226` |
| V3 | Accesibilidad | Fichas F12 y F13 | Pendiente | |
| V4 | Plataforma | Datos del teléfono, arriba. `minSdk` 27 (Android 8.1), arm64 | **Cumple** | `dev/pruebas.sh info` |
| V5 | Almacenamiento, 0 personas | APK 81,5 MB (83 508 KB). Datos 58,2 MB (59 629 KB), casi todo el modelo de Vosk (57,6 MB). Base de datos 0,6 MB | Medido | `no-funcionales` |
| V5 | Almacenamiento, 30 personas | Se mide en 4.3 | Pendiente | |
| V6 | Memoria | Pico de RAM medido en 4.3 | Pendiente | |
| V7 | Versiones | `libs.versions.toml`: Kotlin 2.0.21, CameraX 1.3.4, ML Kit 16.1.7, TFLite y GPU 2.16.1, Room 2.6.1, Vosk 0.3.75. Sin OpenCV | **Cumple** con la Tabla 3.1 sin la fila de OpenCV | |

Nota para V1: ML Kit crea una base de telemetría propia (`com.google.android.datatransport.events`) y por ella aparece `ACCESS_NETWORK_STATE`. Sin el permiso `INTERNET` no puede enviar nada.

## Fichas

Formato: paso · C/NC · lo que dijo o hizo la app · captura.

### 4.2.1 Configuración
**F1. Ajustes del aplicativo — Cumple.**

| Paso | Esperado | C/NC | Obtenido | Evidencia |
|---|---|---|---|---|
| 1. Velocidad de voz en Lenta | El diálogo muestra Lenta | C | Configuración muestra "Velocidad de voz: Lenta". En la base, `voz.velocidad` = 0.75 | `F1_p4.png`, `db_20261124_010252` |
| 2. Visión con A2 | El nombre se dice más despacio | C | "Obdula" sonó más despacio (de oído) | Grabación |
| 3. Sensibilidad en Estricta | Muestra Estricta | C | Muestra "Sensibilidad: Estricta". En la base, `identificacion.umbral` = 0.6 | `F1_p4.png`, `db_20261124_010252` |
| 4. Visión con A2 y sacar la base | `log` con umbral 0,60 | C | Desde las 01:02:37, 16 lecturas con `umbralUsado` 0,60 (antes, 28 con 0,67). A sigue reconocida, con distancias de 0,40 a 0,51 | `F1_p4.png`, `db_20261124_010252` |
| 5. Cerrar y abrir la app | Los ajustes se conservan | C | El proceso de la app se reinició a las 01:03:48 (`ps`), y a las 01:04 Configuración sigue en Estricta y Lenta | `F1_p5.png` |
| 6. Restaurar valores | Todo vuelve a lo de fábrica | C | Sensibilidad Normal, Rendimiento Equilibrado, Exigencia Normal, Velocidad Normal. En la base: umbral 0.67, velocidad 1.0, modo de rendimiento 1 | `F1_p6.png`, `db_20261124_010456` |

Observación: con umbral 0,60 hubo una lectura "desconocido" sin distancia entre las de A, probablemente un cuadro de transición.

### 4.2.2 Documentación
**F2. Guía — Cumple, con una salvedad en el paso 4 (se usó la misma fotografía del registro).**

| Paso | Esperado | C/NC | Obtenido | Evidencia |
|---|---|---|---|---|
| 1. Abrir la Guía desde el Menú de inicio | Dice la lección 1 | C | 01:12:14 Menú de inicio → 01:12:16 "Guía · Lección 1 de 4, Hablar con la app": "Cuando suene un tono, te escucho y el botón de abajo dice 'Escuchando'. Habla solo después del tono. Pruébalo: di 'sí'." | `video/cuadros/F2_cambios.png` |
| 2. "sí" tras el tono | Lección lograda | C | A las 01:12:36 pasa a la lección 2 | `F2_cambios.png` |
| 3. Lección 2, registrar a C | "Guía · Lección 2 de 4" y la guarda | C | Agregar persona con el encabezado "Guía · Lección 2 de 4". Registro de C1 y "Guardé a Carlos." (01:13:45). En la base, `idPersona` 2 "Carlos", 2048 bytes, 01:13:42 | `F2_cambios.png`, `db_20261124_011428` |
| 4. Lección 3, apuntar a C | Dice su nombre | C* | Visión "Guía · Lección 3 de 4": con la fotografía en el monitor la lección queda "Muy bien." (≈01:13:49). *Se mostró **C1** (la misma fotografía del registro, fondo blanco), no C2. Lo confirman las lecturas siguientes (01:14:08), con distancia de 0,028 a 0,033. Dentro de la Guía, Visión no escribe en `log` (`registrarEnBitacora = !desdeGuia`) | `video/cuadros/F2_leccion3_4.png` |
| 5. Lección 4, dos dedos | Cambia de pantalla, lección lograda | C | "Guía · Lección 4 de 4, Moverse entre pantallas: … desliza con dos dedos hacia la derecha." Se ven los toques de dos dedos (01:13:50–01:13:57) y pasa a "¡Listo!" (01:13:58) | `F2_leccion3_4.png` |
| 6. Decir "empezar" | Termina en Visión | C | Desde "¡Listo!" pasa a Visión, sin la Guía, a las 01:14:01 | `video/cuadros/F2_leccion4.png`, `F2_p6.png` |

Salvedad del paso 4: con la misma fotografía del registro el reconocimiento es trivial (distancia ≈0,03). La comparación con otra fotografía de la misma persona sí se hizo en F3 y F7 (A2, distancias de 0,40 a 0,60).

### 4.2.3 Reconocimiento facial
**F3. Reconocimiento de una persona registrada — Cumple.**

| Paso | Esperado | C/NC | Obtenido | Evidencia |
|---|---|---|---|---|
| 1. Visión con el monitor en negro | "No veo a nadie" | C | Muestra "No veo a nadie" | `F3_p1.png` |
| 2. A2 | Muestra y dice su nombre | C | Muestra y dice "Obdula" | Grabación |
| 3. Sacar la base | `log` con su `idPersona` y distancia < 0,67 | C | Rostro 0, 01:05:38–01:05:48: 12 lecturas "conocido", `idPersona` 1, distancia de 0,415 a 0,598, umbral 0,67 | `db_20261124_010656` |

**F4. Anuncio de desconocidos — Cumple (segundo intento).**

| Paso | Esperado | C/NC | Obtenido | Evidencia |
|---|---|---|---|---|
| 1. B (después de negro) | "Una persona que no conozco" | C | Dice "Una persona que no conozco". Rostro 6, 01:08:13–01:08:16: 6 lecturas "desconocido", distancia de 1,001 a 1,118 | Grabación, `db_20261124_010838` |
| 2. A2 y B lado a lado (después de negro) | El nombre y "Una persona que no conozco" en un solo anuncio | C | Dice "Obdula. Una persona que no conozco". Rostro 7 (B): 6 lecturas "desconocido", distancia de 1,006 a 1,033. Rostro 8 (A): 5 lecturas "conocido", distancia de 0,420 a 0,666 | Grabación, `db_20261124_010838` |

**Primer intento (no válido por el procedimiento):** se pasó de A2 a B sin negro en medio. ML Kit mantuvo el mismo identificador de rostro (0), que ya estaba confirmado como Obdula, y el aplicativo conserva el nombre confirmado mientras el rostro siga a la vista (`PresenciaManager.observarDesconocido` ignora las lecturas "desconocido" de un rostro ya confirmado). Las lecturas de B salieron "desconocido" (distancia 0,976 a 0,986), pero el anuncio siguió siendo el de A. Es un efecto del monitor: una persona real no reemplaza a otra en el mismo lugar de un cuadro al siguiente. Regla del procedimiento: **mostrar negro (tecla `0`) hasta oír "No veo a nadie" entre fotografías distintas**, como en el banco de 4.3.

Observación: en el par, una lectura de A llegó a 0,666, muy cerca del umbral (0,67). En el par la fotografía de A se ve más pequeña.
**F5. Presencia — Pasos 1 y 3 cumplen. Paso 2 no cumple con el procedimiento usado (tapar el lente).**

| Paso | Esperado | C/NC | Obtenido | Evidencia |
|---|---|---|---|---|
| 1. A2 durante 20 s | Su nombre una sola vez | C | Rostro 14 continuo durante 15 s (01:09:23–01:09:37), 17 lecturas "Obdula", distancia de 0,438 a 0,551. El audio tiene un solo segmento de voz (01:09:22, 0,5 s) y luego silencio hasta el tapado | `db_20261124_011012`, `video/habla.txt` |
| 2. Tapar el lente menos de 1 s | No se repite | NC | Tapado 1 (01:09:37), unos 2,2 s: a los 1,7 s pasa a "No veo a nadie" y al destapar vuelve a decir "Obdula", lo esperado para una ausencia larga. Tapado 2 (01:09:43), unos **0,75 s**: al destapar, la cámara sale sobreexpuesta unos 0,5 s mientras reajusta la exposición; luego la cara reaparece, el recuadro pasa un instante a "No veo a nadie" y vuelve a "Obdula". ML Kit le dio un identificador nuevo (15→16). La ausencia efectiva (tapado + reajuste + confirmar 3 cuadros y 2 lecturas) supera los 650 ms de tolerancia | `video/cuadros/F5_tapado1_4fps.png`, `F5_tapado2_4fps.png`, `F5_tapados.png` |
| 3. Monitor en negro | "No veo a nadie" | C | Muestra "No veo a nadie" | `F5_p3.png` |

Causa del NC: tapar el lente provoca un reajuste de exposición que una persona que gira la cabeza (la ficha original) no provoca. Para el libro hay dos opciones: (a) declarar el NC con esta explicación, o (b) rehacer el paso tapando la **fotografía en el monitor** (sin tocar el lente).
| 3. Monitor en negro | "No veo a nadie" | C | Muestra "No veo a nadie" | `F5_p3.png` |

### 4.2.4 Registro y gestión de personas
**F6. Autorización — Cumple.**

| Paso | Esperado | C/NC | Obtenido | Evidencia |
|---|---|---|---|---|
| 1. Abrir Agregar persona | Pide autorización, cámara apagada | C | Muestra y dice "Primero pregúntale si acepta que guarde su cara. Si acepta, elige sí.", con el botón "Sí, acepta" y sin vista de cámara | `F6_p2.png` (la pantalla no cambia entre el paso 1 y el 2) |
| 2. Decir "no" | "Sin su permiso no puedo guardar su cara", cámara apagada | C | Dice en voz alta "Sin su permiso no puedo guardar su cara. Si acepta, elige sí." y vuelve a escuchar. La cámara sigue apagada | `F6_p2.png`, grabación de pantalla |
| 3. Sacar la base | `personas` sin cambios | C | `personas` con 0 filas, igual que antes | `db_20261124_005515` |

Nota: la frase de la negativa solo se dice; en pantalla queda la pregunta de autorización (`RegistroViewModel.pedirAutorizacion`).
**F7. Registro guiado — Cumple.**

| Paso | Esperado | C/NC | Obtenido | Evidencia |
|---|---|---|---|---|
| 1. Decir "sí" | Enciende la cámara | C | Muestra la vista de la cámara y "Apunta la cámara hacia alguien" (monitor en negro) | `F7_p1.png` |
| 2. A2 y B lado a lado | "Apunta a una sola persona" | C | Muestra y dice "Apunta a una sola persona" con los dos rostros en cuadro | `F7_p2.png` |
| 3. Solo A1 | "Ya tengo las fotos" | C | Con A1 sola muestra "Un momento" mientras reúne las capturas, y a las 00:58:18 "Ya tengo las fotos". Luego pasa a "Di el nombre". El dictado necesitó varios intentos ("Micrófono apagado · Toca Hablar para decirlo otra vez") | `video/cuadros/F7_p3_detalle.png`, `F7_p3.png` |
| 4. Dictar el nombre y decir "sí" | Repite el nombre y dice "Guardé a…" | C | Se dictó "Abdullah" y el reconocedor entendió "Obdula". Preguntó "¿Guardar a Obdula? Elige: sí, repetir o salir." Con "sí" guardó a Obdula | `F7_p4.png`, `F7_p4b.png`, `db_20261124_005957` |
| 5. Mismo nombre otra vez | "Ya hay alguien con ese nombre" | C | Nuevo registro con A1 y el nombre "Obdula" escrito con el teclado. Muestra "Ya hay alguien con ese nombre. Elige: repetir o salir." y queda escuchando ("Escuchando…"). No se guardó una segunda fila | `F7_p5.png`, `db_20261124_010055` |
| 6. Visión con A2 | Dice su nombre | C | Con la otra fotografía de la misma persona, muestra y dice "Obdula". La tabla `log` tiene 14 lecturas "conocido" con `idPersona` 1, distancia de 0,407 a 0,422 (umbral 0,67) y latencia de 37 a 51 ms | `F7_p6.png`, `db_20261124_010135` |

Base tras el paso 4: `personas` = `1 | Obdula | embedding de 2048 bytes (512 float) | 2026-11-24 00:59:48`. Confirma V2: solo nombre, embedding y fecha.

Observaciones:
- El dictado entendió mal un nombre extranjero ("Abdullah" → "Obdula"). La confirmación antes de guardar permite notarlo; se guardó así porque el nombre no afecta la prueba.
- En el paso 3, el aviso "No entendí. Intenta de nuevo." queda encima del botón "Escribir el nombre" (`F7_p3.png`).
**F8. Consulta de personas — Cumple.**

Siete personas en la base: Obdula, Carlos, Felipe, Diana, Johan, Karol y Juan Pablo (las cinco últimas registradas entre 01:16:01 y 01:16:59 con `F8_1` a `F8_5`), cada una con un embedding de 2048 bytes (`db_20261124_011740`).

| Paso | Esperado | C/NC | Obtenido | Evidencia |
|---|---|---|---|---|
| 1. Abrir Personas | "Hay 7 personas" | C | Personas a las 01:17:02 ("7 personas registradas") y dice "Hay 7 personas" (voz de 01:17:02, 3,7 s). Escuchado por el autor | `figuras/F8_p1_personas.png`, `video/F8_lista_01-17-00.m4a` |
| 2. Decir "lista" | Lee cinco nombres | C | Lee cinco nombres (voz de 01:17:09, 3,6 s + 1,5 s). Escuchado por el autor | `F8_lista_01-17-00.m4a` |
| 3. Decir "siguiente" | Lee los dos siguientes | C | Lee los dos restantes (voz de 01:17:19, 4,2 s). Escuchado por el autor | `F8_lista_01-17-00.m4a` |
| 4. Decir un nombre | Abre su detalle | C | Al decir "Carlos" abre su detalle: "Carlos. Elige una opción.", con Editar nombre y Eliminar persona, y queda escuchando | `F8_p4.png` |
**F9. Edición del nombre — Pasos 1 y 2 cumplen. Paso 3 no comprobado (el autor decidió no repetirlo).**

| Paso | Esperado | C/NC | Obtenido | Evidencia |
|---|---|---|---|---|
| 1. "editar" | Pide el nombre nuevo | C | En el detalle de Carlos ("Elige una opción.") pasa a "Micrófono apagado · Di el nombre" | `video/cuadros/F8_F10_cambios.png` |
| 2. Dictar "Camilo" y "sí" | "¿Cambiar el nombre a Camilo?" y lo guarda | C | "¿Cambiar el nombre a Camilo? Elige: sí, repetir o salir." → "Cambié el nombre a Camilo." Después, Personas lista "Camilo" entre las 7 personas | `F8_F10_cambios.png` |
| 3. Visión con C2 | Dice "Camilo" | No comprobado | El monitor mostraba F8_1, la fotografía de las cinco personas de F8, no C2. Visión mostró "No veo a nadie" → "Una persona que no conozco" → "Felipe" | `F8_F10_cambios.png`, `db_20261124_011908` |

**F10. Eliminación — Pasos 1, 3 (por toque) y 4 cumplen. Pasos 2 y 5 no ejecutados (el autor decidió no repetirlos).**

| Paso | Esperado | C/NC | Obtenido | Evidencia |
|---|---|---|---|---|
| 1. "eliminar" | "¿Eliminar a…?" | C | Con el micrófono en "Escuchando…" en el detalle de Camilo, se abre el diálogo "¿Eliminar a Camilo? Ya no voy a reconocer a Camilo." (No / Eliminar) a las 01:18:51 | `figuras/F10_p1_eliminar.png`, `video/cuadros/F10_detalle.png` |
| 2. "sí" | No borra | No ejecutado | El diálogo estuvo abierto unos 1,25 s y se cerró con un toque. No hubo un "sí" que probar | `F10_detalle.png` |
| 3. "eliminar" | Borra | C (por toque) | Se borró **tocando el botón Eliminar** (se ve el toque), no por voz. Vuelve a Personas: "6 personas registradas", sin Camilo, y el aviso "Eliminé a Camilo." | `figuras/F10_p3_elimine.png`, `F10_detalle.png` |
| 4. Sacar la base | La fila ya no está en `personas` | C | `idPersona` 2 ya no está, y Personas muestra "6 personas registradas". Las 3 lecturas de `log` que apuntaban a esa persona (01:14:08) quedaron con `idPersona` NULL: el historial no conserva a quién se reconoció | `F10_p5.png`, `db_20261124_011908` |
| 5. Visión con C2 | "Una persona que no conozco" | No comprobado | En `log` no hay lecturas de C2. A las 01:18:30–32 el monitor mostraba la fotografía con la que se registraron las cinco personas de F8 (ver la observación): 2 lecturas "desconocido" (distancia de 0,065 a 0,116) y luego 2 "Felipe" (de 0,021 a 0,033) | `db_20261124_011908` |

**Observación de F8 (afecta a F9 y F10):** las cinco personas registradas para F8 (Felipe, Diana, Johan, Karol y Juan Pablo) son **la misma fotografía**. Entre ellas, sus embeddings están a una distancia de 0,02 a 0,12, y de A y C, a más de 0,9. La tecla `→` del presentador no avanzó, probablemente porque la página no tenía el foco. La consulta de F8 sigue siendo válida (siete nombres en la lista), pero quedan dos hallazgos:
- **El aplicativo permite registrar el mismo rostro con nombres distintos.** El requerimiento solo prohíbe repetir nombres.
- **Con varios registros del mismo rostro, la regla del margen no siempre decide igual.** Unas lecturas salen "desconocido" (ambiguas) y otras dan un nombre ("Felipe", a 0,021). Es un caso que con personas reales solo ocurre si alguien registra dos veces a la misma persona.

### 4.2.5 Interacción por voz y gestos
**F11.** Pendiente.
**F12.** Pendiente.
**F13.** Pendiente.

## Índice de figuras para el libro

Todas son de 1080×2340. Las de `figuras/` son cuadros de la grabación; las de esta carpeta son capturas con `adb`.

| Ficha | Paso | Archivo | Qué muestra | Hora |
|---|---|---|---|---|
| F1 | 1, 3, 4 | `F1_p4.png` | Configuración con Sensibilidad Estricta y Velocidad de voz Lenta | 01:04 |
| F1 | 5 | `F1_p5.png` | Los mismos ajustes después de reiniciar la app | 01:04 |
| F1 | 6 | `F1_p6.png` | Valores restaurados (Normal, Equilibrado, Normal, Normal) | 01:04:56 |
| F2 | 1 | `figuras/F2_p1_leccion1.png` | Guía · Lección 1 de 4, "Hablar con la app" | 01:12:17 |
| F2 | 3 | `figuras/F2_p3_leccion2.png` | Agregar persona con el encabezado "Guía · Lección 2 de 4" | 01:12:40 |
| F2 | 3 | `figuras/F2_p3_guarde_a_carlos.png` | "Guardé a Carlos." | 01:13:44 |
| F2 | 4 | `figuras/F2_p4_leccion3_muy_bien.png` | Guía · Lección 3 de 4, Visión, "Muy bien." | 01:13:49 |
| F2 | 5 | `figuras/F2_p5_leccion4.png` | Guía · Lección 4 de 4, "Moverse entre pantallas" | 01:13:52 |
| F2 | 5–6 | `figuras/F2_p5_listo.png` | "¡Listo!", con el botón Empezar | 01:14:00 |
| F2 | 6 | `F2_p6.png` | Visión después de la Guía | 01:14 |
| F3 | 1 | `F3_p1.png` | Visión, "No veo a nadie" | 01:06 |
| F3 | 2 | `figuras/F3_p2_obdula.png` | Visión con A2, "Obdula" | 01:05:40 |
| F4 | 1 | `figuras/F4_p1_desconocida.png` | B sola, "Una persona que no conozco" | 01:08:15 |
| F4 | 2 | `figuras/F4_p2_par.png` | A2 y B, "Obdula. Una persona que no conozco" | 01:08:24 |
| F5 | 2 | `video/cuadros/F5_tapado2_4fps.png` | Secuencia del tapado de 0,75 s (4 cuadros/s) | 01:09:42 |
| F5 | 3 | `F5_p3.png` | Monitor en negro, "No veo a nadie" | 01:10 |
| F6 | 1–2 | `F6_p2.png` | Autorización con la cámara apagada | 00:55 |
| F7 | 1 | `F7_p1.png` | Cámara encendida, "Apunta la cámara hacia alguien" | 00:56 |
| F7 | 2 | `F7_p2.png` | A2 y B, "Apunta a una sola persona" | 00:57 |
| F7 | 3 | `figuras/F7_p3_ya_tengo_las_fotos.png` | A1, "Ya tengo las fotos" | 00:58:18 |
| F7 | 4 | `F7_p4.png` | "¿Guardar a Obdula? Elige: sí, repetir o salir." | 00:59 |
| F7 | 4 | `figuras/F7_p4_guarde_a_obdula.png` | "Guardé a Obdula." | 00:59:48 |
| F7 | 5 | `F7_p5.png` | "Ya hay alguien con ese nombre" | 01:00 |
| F7 | 6 | `F7_p6.png` | Visión con A2, "Obdula" | 01:01 |
| F8 | 1 | `figuras/F8_p1_personas.png` | Personas, "7 personas registradas" | 01:17:03 |
| F8 | 4 | `F8_p4.png` | Detalle de Carlos abierto por voz | 01:17 |
| F9 | 1 | `figuras/F9_p1_di_el_nombre.png` | Detalle de Carlos, "Di el nombre" | 01:18:09 |
| F9 | 2 | `figuras/F9_p2_confirmar.png` | "¿Cambiar el nombre a Camilo?" | 01:18:16 |
| F9 | 2 | `figuras/F9_p2_cambie.png` | Personas con Camilo y el aviso "Cambié el nombre a Camilo." | 01:18:21 |
| F10 | 1 | `figuras/F10_p1_eliminar.png` | "¿Eliminar a Camilo? Ya no voy a reconocer a Camilo." | 01:18:52 |
| F10 | 3–4 | `figuras/F10_p3_elimine.png` | "6 personas registradas" y el aviso "Eliminé a Camilo." | 01:18:54 |

Detalles de presentación: en las vistas de cámara se ven la barra del navegador y la barra de tareas de Windows (el presentador no estaba en pantalla completa). Algunos cuadros muestran los puntos de "mostrar toques" de Android. La barra flotante de la grabadora tapa el logo en `F6_p2.png` y `F7_p1.png`.

## Correcciones al libro encontradas (el código manda)

| Dónde | Decía | Debe decir | Estado |
|---|---|---|---|
| Cap. 3, tabla de gestos (`tab:impl-gestos`) | Dos dedos a la izquierda: pantalla siguiente | Dos dedos a la **derecha**: pantalla siguiente (`MainActivity.evaluarSwipeDistancia`, y así lo enseña la Guía) | Editado por Claude el 2026-11-24, falta que el autor decida |
| Cap. 3, Tabla 3.1 y textos del diagrama conceptual y la alineación | OpenCV 4.10.0 alinea el rostro | La alineación usa `android.graphics.Matrix` y `Canvas` (`FaceAligner.kt`), sin OpenCV | Igual. **La Figura 3.1 (imagen) puede decir OpenCV y no se tocó** |
| Cap. 3, requerimiento de almacenamiento | "El paquete de instalación ocupa 99,8 MB" | El APK probado ocupa 81,5 MB | Sin editar |
| Cap. 4, F4 paso 2 | "1 persona que no conozco" | El nombre seguido de "Una persona que no conozco" (`TextoEstado.kt`) | Editado por Claude, falta que el autor decida |
| Cap. 4, F2 paso 5 | Dos dedos hacia la izquierda | Hacia la derecha | Igual |
| Cap. 4, 4.2 | Fichas con personas de apoyo | Fichas con fotografías A y B, con una frase en la introducción | Igual |
| Cap. 4, F2 pasos 3 y 4 | Registrar a A en la lección 2 y reconocerla en la lección 3 | Usar otra persona (C), porque A ya está registrada desde F7. Con la misma cara bajo dos nombres, la regla del margen la daría por desconocida | Sin editar |
| Cap. 4, F5 paso 2 / 4.2 | — | Entre fotografías distintas, negro hasta "No veo a nadie" (ver F4, primer intento) | Sin editar |
| Conclusiones | — | Límite: el aplicativo no tiene detección de vida (reconoce fotografías) | Sin editar |

Respaldo del libro antes de las ediciones de Claude: `libro/respaldos/respaldo_2026-11-24_antes_pruebas_integracion/`.
