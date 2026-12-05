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
| Persona de apoyo 1 (se registra) | |
| Persona de apoyo 2 (desconocida) | |

## Antes de empezar

- [ ] APK de depuración de la versión final instalado.
- [ ] Modo avión, wifi apagado.
- [ ] Configuración, Restaurar valores.
- [ ] Personas, eliminar a todas.
- [ ] Grabación de pantalla de Android encendida, con audio del dispositivo.
- [ ] Teléfono conectado por USB al computador, con `adb devices` mostrando el teléfono.
- [ ] Autorización firmada de las dos personas de apoyo (Ley 1581), que diga que su embedding se borra al terminar.

Nombres de las capturas: `F<ficha>_p<paso>.png`, por ejemplo `F7_p4.png`.

## Fichas

### F1. Configuración

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. Velocidad de voz en Lenta | El diálogo muestra Lenta | | | |
| 2. Visión con la persona registrada | El nombre se dice más despacio | | | |
| 3. Sensibilidad en Estricta | Muestra Estricta | | | |
| 4. Visión otra vez y sacar `app.db` | Tabla `log` con umbral 0,60 | | | |
| 5. Cerrar y abrir la app | Los ajustes se conservan | | | |
| 6. Restaurar valores | Todo vuelve a lo de fábrica | | | |

F1 necesita una persona ya registrada. Hacer primero F7, o registrar a la persona de apoyo 1 antes de empezar.

### F2. Guía

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. Abrir la Guía | Dice la lección 1 | | | |
| 2. "sí" tras el tono | Lección lograda | | | |
| 3. Lección 2, registrar a la persona de apoyo | Encabezado "Guía · Lección 2 de 4", la guarda | | | |
| 4. Lección 3, apuntar a la misma persona | Dice su nombre | | | |
| 5. Lección 4, deslizar dos dedos | Cambia de pantalla, lección lograda | | | |
| 6. Decir "empezar" | Termina en Visión | | | |

### F3. Reconocimiento de una persona registrada

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. Visión sin nadie | "No veo a nadie" | | | |
| 2. Persona registrada a 1 m, de frente | Muestra y dice su nombre | | | |
| 3. Sacar `app.db` | `log` con su `idPersona` y distancia menor que 0,67 | | | |

### F4. Desconocidos

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. Persona de apoyo 2 a 1 m | "Una persona que no conozco" | | | |
| 2. La registrada a su lado | Nombre y "1 persona que no conozco" en una frase | | | |

### F5. Presencia

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. La registrada 20 s al frente | Su nombre una sola vez | | | |
| 2. Gira la cabeza menos de 1 s y vuelve | No se repite | | | |
| 3. Sale del cuadro | "No veo a nadie" | | | |

### F6. Autorización

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. Abrir Agregar persona | Pide autorización, cámara apagada | | | |
| 2. Decir "no" | "Sin su permiso no puedo guardar su cara", cámara apagada | | | |
| 3. Sacar `app.db` | `personas` sin cambios | | | |

### F7. Registro guiado

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. Decir "sí" | Enciende la cámara | | | |
| 2. Dos personas en el cuadro | "Apunta a una sola persona" | | | |
| 3. Una sola, de frente y quieta | "Ya tengo las fotos" | | | |
| 4. Dictar el nombre y decir "sí" | Repite el nombre y dice "Guardé a…" | | | |
| 5. Registrar otra vez con el mismo nombre | "Ya hay alguien con ese nombre" | | | |
| 6. Visión con la persona al frente | Dice su nombre | | | |

### F8. Consulta

Necesita siete personas registradas. Se pueden completar registrando fotografías mostradas en otro teléfono o en el monitor, con nombres escritos.

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. Abrir Personas | "Hay 7 personas" | | | |
| 2. Decir "lista" | Lee cinco nombres | | | |
| 3. Decir "siguiente" | Lee los dos siguientes | | | |
| 4. Decir un nombre | Abre su detalle | | | |

### F9. Editar

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. En el detalle, decir "editar" | Pide el nombre nuevo | | | |
| 2. Dictar el nombre nuevo y decir "sí" | "¿Cambiar el nombre a…?" y lo guarda | | | |
| 3. Visión con la persona al frente | Dice el nombre nuevo | | | |

### F10. Eliminar

| Paso | Esperado | C / NC | Nota | Captura |
|---|---|---|---|---|
| 1. En el detalle, decir "eliminar" | "¿Eliminar a…?" | | | |
| 2. Decir "sí" | No borra | | | |
| 3. Decir "eliminar" | Borra | | | |
| 4. Sacar `app.db` | La fila ya no está en `personas` | | | |
| 5. Visión con la persona al frente | "Una persona que no conozco" | | | |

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
| Dos dedos a la izquierda | Pantalla principal siguiente | |
| Dos dedos a la derecha | Pantalla principal anterior | |
| Tres dedos a la derecha | Visión | |
| Tres dedos a la izquierda | Guía | |
| Tres dedos hacia arriba | Menú de inicio | |
| Mantener tres dedos | Configuración | |

## Requerimientos no funcionales

| # | Qué hacer | Resultado |
|---|---|---|
| Conectividad | Android Studio, abrir `AndroidManifest.xml`, pestaña Merged Manifest, y buscar `INTERNET`. No debe aparecer | |
| Privacidad | En `app.db`, la tabla `personas` solo tiene nombre, embedding y fecha. En Android Studio, Device Explorer, `/data/data/com.example.app/files`, no hay fotos ni carpeta `diagnostico` | |
| Plataforma | Datos del teléfono, arriba | |
| Almacenamiento | Ajustes, Aplicaciones, DimeQuién, Almacenamiento, con 0 personas. Con 30 personas se anota el día 2 | |
| Memoria | Se mide el día 2, en la prueba cuantitativa | |
| Versiones | Confirmar que `libs.versions.toml` no cambió desde la Tabla 3.1 | |

## Al terminar

- [ ] Eliminar a las personas de apoyo y comprobarlo en `app.db`.
- [ ] Pasar a la carpeta `pruebas/integracion/` las capturas, la grabación de pantalla, los `app.db` y esta hoja llena.
