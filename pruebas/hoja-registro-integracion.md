# Hoja de registro de las pruebas de integración (4.2)

Para llevar durante las pruebas. Marcar **C** (cumple) o **NC** (no cumple) en cada paso, anotar lo que pasó si no cumple y el nombre de la captura. El detalle de cada ficha está en [protocolo-pruebas-integracion-cuantitativas.md](protocolo-pruebas-integracion-cuantitativas.md), sección 2.

## Datos que van en todas las fichas

| Dato | Valor |
|---|---|
| Fecha de las pruebas | |
| Teléfono, marca y modelo | |
| Versión de Android | |
| RAM y procesador | |
| `versionName` del APK | |
| Fecha de compilación del APK | |
| `CONFIG_VERSION` (`ParametrosCalibracion.kt`) | |
| A (se registra) | Abdullah Gul, LFW: `A1.jpg` para registrar, `A2.jpg` para reconocer |
| B (desconocida) | Adam Sandler, LFW: `B.jpg` |
| F8 (seis más) | `F8_1.jpg` a `F8_6.jpg` (primera foto de seis personas de LFW) |

**Sin personas.** Los rostros son fotografías en el monitor. Abrir `pruebas/fotos-4.2/presentar.html` en el navegador a pantalla completa (F11). Teclas: `0` negro, `1` A1, `2` A2, `3` B, `4` A2 y B lado a lado, `5` primera de F8 y `→` la siguiente. **Entre fotografías distintas, siempre negro (`0`) hasta oír "No veo a nadie".** Si se cambia de una foto a otra directamente, ML Kit sigue la cara nueva como si fuera la anterior y el aplicativo conserva el nombre ya confirmado. Teléfono en un soporte, a la distancia en que el rostro ocupa entre un cuarto y dos quintos del ancho de Visión (la misma del banco de 4.3).

## Antes de empezar

- [ ] APK de depuración de la versión final instalado.
- [ ] Modo avión, wifi apagado.
- [ ] Configuración, Restaurar valores.
- [ ] Personas, eliminar a todas.
- [ ] Grabación de pantalla de Android encendida, con audio del dispositivo.
- [ ] Teléfono conectado por USB al computador, con `adb devices` mostrando el teléfono.
- [ ] Monitor con `presentar.html` a pantalla completa y el teléfono en el soporte.
- [ ] Diagnóstico apagado (`dev/pruebas.sh diag off`).

Nombres de las capturas: `F<ficha>_p<paso>.png`, por ejemplo `F7_p4.png`.

**Comandos del computador** (desde la carpeta del proyecto Android, en Git Bash). Todo queda en `pruebas/` del proyecto:

| Para | Comando |
|---|---|
| Llenar "Datos que van en todas las fichas" | `dev/pruebas.sh info` |
| Una captura | `dev/pruebas.sh captura F7_p4` |
| "Sacar `app.db`" | `dev/pruebas.sh db` (copia la base y su `-wal` a `pruebas/db_<fecha>/`) |
| Requerimientos no funcionales | `dev/pruebas.sh no-funcionales` |

El diagnóstico debe estar **apagado** el día 1 (`dev/pruebas.sh diag off`). Si está encendido, Agregar persona guarda recortes del rostro y la verificación de privacidad no cumple.

## Fichas

### F1. Configuración

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. Velocidad de voz en Lenta | El diálogo muestra Lenta | | | |
| 2. Visión con A2 (tecla `2`) | El nombre se dice más despacio | | | |
| 3. Sensibilidad en Estricta | Muestra Estricta | | | |
| 4. Visión otra vez con A2 y `dev/pruebas.sh db` | Tabla `log` con umbral 0,60 | | | |
| 5. Cerrar y abrir la app | Los ajustes se conservan | | | |
| 6. Restaurar valores | Todo vuelve a lo de fábrica | | | |

F1 necesita a A ya registrada. Hacer primero F6 y F7.

### F2. Guía

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. Abrir la Guía | Dice la lección 1 | | | |
| 2. "sí" tras el tono | Lección lograda | | | |
| 3. Lección 2, registrar A1 (tecla `1`) | Encabezado "Guía · Lección 2 de 4", la guarda | | | |
| 4. Lección 3, apuntar a A2 (tecla `2`) | Dice su nombre | | | |
| 5. Lección 4, deslizar dos dedos hacia la derecha | Cambia de pantalla, lección lograda | | | |
| 6. Decir "empezar" | Termina en Visión | | | |

### F3. Reconocimiento de una persona registrada

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. Visión con el monitor en negro (tecla `0`) | "No veo a nadie" | | | |
| 2. A2 (tecla `2`) | Muestra y dice su nombre | | | |
| 3. `dev/pruebas.sh db` | `log` con su `idPersona` y distancia menor que 0,67 | | | |

### F4. Desconocidos

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. B (tecla `3`) | "Una persona que no conozco" | | | |
| 2. A2 y B lado a lado (tecla `4`) | El nombre seguido de "Una persona que no conozco", en un solo anuncio | | | |

### F5. Presencia

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. A2 durante 20 s (tecla `2`) | Su nombre una sola vez | | | |
| 2. Taparla con la mano menos de 1 s y destaparla | No se repite | | | |
| 3. Monitor en negro (tecla `0`) | "No veo a nadie" | | | |

### F6. Autorización

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. Abrir Agregar persona | Pide autorización, cámara apagada | | | |
| 2. Decir "no" | "Sin su permiso no puedo guardar su cara", cámara apagada | | | |
| 3. `dev/pruebas.sh db` | `personas` sin cambios | | | |

### F7. Registro guiado

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. Decir "sí" | Enciende la cámara | | | |
| 2. A2 y B lado a lado (tecla `4`) | "Apunta a una sola persona" | | | |
| 3. Solo A1 (tecla `1`) | "Ya tengo las fotos" | | | |
| 4. Dictar el nombre y decir "sí" | Repite el nombre y dice "Guardé a…" | | | |
| 5. Registrar otra vez con el mismo nombre | "Ya hay alguien con ese nombre" | | | |
| 6. Visión con A2 (tecla `2`) | Dice su nombre | | | |

### F8. Consulta

Necesita siete personas registradas: A y seis más. Registrar `F8_1` a `F8_6` (tecla `5` y luego `→`) con nombres escritos, por ejemplo Uno a Seis.

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. Abrir Personas | "Hay 7 personas" | | | |
| 2. Decir "lista" | Lee cinco nombres | | | |
| 3. Decir "siguiente" | Lee los dos siguientes | | | |
| 4. Decir un nombre | Abre su detalle | | | |

### F9. Editar

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. En el detalle de A, decir "editar" | Pide el nombre nuevo | | | |
| 2. Dictar el nombre nuevo y decir "sí" | "¿Cambiar el nombre a…?" y lo guarda | | | |
| 3. Visión con A2 (tecla `2`) | Dice el nombre nuevo | | | |

### F10. Eliminar

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. En el detalle de A, decir "eliminar" | "¿Eliminar a…?" | | | |
| 2. Decir "sí" | No borra | | | |
| 3. Decir "eliminar" | Borra | | | |
| 4. `dev/pruebas.sh db` | La fila ya no está en `personas` | | | |
| 5. Visión con A2 (tecla `2`) | "Una persona que no conozco" | | | |

### F11. Comandos de voz

Una fila por palabra. Marcar en qué pantalla se dijo.

| Palabra | Pantalla | Hizo lo esperado (C / NC) | Nota |
|---|---|---|---|
| sí | | | |
| no | | | |
| repetir | | | |
| escribir | | | |
| salir | | | |
| un nombre | | | |
| lista | | | |
| siguiente | | | |
| editar | | | |
| eliminar | | | |
| visión | | | |
| guía | | | |
| menú | | | |
| configuración | | | |

### F12. Avisos por voz

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. Sin TalkBack, repetir F3 y F6 | Habla con su propia voz | | | |
| 2. Con TalkBack, repetir F3 y F6 | Habla solo TalkBack, lee el recuadro de Visión al cambiar | | | |
| 3. Negar el permiso de micrófono | Lo dice en voz alta, las opciones se tocan | | | |

### F13. Gestos (sin TalkBack)

| Gesto | Debe llevar a | C / NC |
|---|---|---|
| Dos dedos a la derecha | Pantalla principal siguiente (Visión → Agregar persona → Personas → Visión) | |
| Dos dedos a la izquierda | Pantalla principal anterior | |
| Tres dedos a la derecha | Visión | |
| Tres dedos a la izquierda | Guía | |
| Tres dedos hacia arriba | Menú de inicio | |
| Mantener tres dedos | Configuración | |

## Requerimientos no funcionales

| # | Qué hacer | Resultado |
|---|---|---|
| Conectividad | `dev/pruebas.sh no-funcionales`: la lista de permisos del APK instalado no tiene `INTERNET` (el manifiesto lo quita con `tools:node="remove"`) | |
| Privacidad | `dev/pruebas.sh no-funcionales`: columnas de `personas` y "files/diagnostico no existe". Confirmar en el Database Inspector que `personas` solo tiene nombre, embedding y fecha | |
| Plataforma | Datos del teléfono, arriba | |
| Almacenamiento | Ajustes, Aplicaciones, DimeQuién, Almacenamiento, con 0 personas (también lo da `no-funcionales`). Con 30 personas se anota el día 2 | |
| Memoria | Se mide el día 2, en la prueba cuantitativa | |
| Versiones | Confirmar que `libs.versions.toml` coincide con la Tabla 3.1 (OpenCV ya se quitó de la tabla: la app alinea con las funciones gráficas de Android) | |

## Al terminar

- [ ] Eliminar a las personas registradas (o dejarlas si sigue el banco de 4.3, que empieza sin personas: entonces eliminarlas antes de la corrida).
- [ ] Pasar a la carpeta `pruebas/integracion/` las capturas, la grabación de pantalla, los `app.db` y esta hoja llena.
