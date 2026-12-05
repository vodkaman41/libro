# Resultados de las pruebas cuantitativas (4.3)

Generado por `dev/banco43/analizar.py` el 2026-11-25 00:40. Las cifras y tablas completas están en `resultados-4.3.xlsx`; las figuras en `figuras/`.

## Condiciones

- Teléfono Samsung SM-A566E (Galaxy A56), Android 16, APK de depuración, configuración por defecto (umbral 0.67, margen 20 %, Rendimiento Equilibrado, Exigencia Normal).
- Banco con pantalla: fotos de LFW (recorte central de 150×150) y FairFace en un monitor, 3 s por foto con 1,5 s de pausa, **fondo gris medio** durante toda la corrida. Teléfono en un soporte improvisado, con el monitor visto algo inclinado.
- Galería: 9 registrados con la cámara desde el monitor + 20 cargados desde su foto con el mismo detector, alineación y modelo (solo en la galería de 30). Las mismas 400 fotos en las dos corridas (45 consultas de registrados, 5 por persona, y 350 desconocidos, 50 por grupo de FairFace), en distinto orden.
- Relojes: desfase teléfono − PC ajustado por recta (8 mediciones; deriva -3.1 ms/min).
- Por lectura = cada fila de la tabla `log`. Por anuncio = lo que dijo la app durante la foto (registro de voz con la hora de inicio de cada aviso).

## Metas

| Meta | Condición | Medido | Cumple |
|---|---|---|---|
| M1 | El nombre empieza a sonar en 2 s o menos desde que aparece el rostro (mediana) | 417 ms (p90 495 ms, n=35) | Sí |
| M2 | El aviso cambia en 2 s o menos desde que el rostro desaparece (mediana) | 459 ms (p90 1119 ms, n=256) | Sí |
| M3 | Una comprobación se procesa en 300 ms o menos (percentil 90) | p90 56 ms (mediana 45 ms) | Sí |
| M4 | Se reconoce al menos al 95 % de los registrados, galería de 10 (por anuncio) | 35/45 = 77.8 % [63.7 %, 87.5 %] | No |
| M5 | Menos del 1 % de los desconocidos recibe un nombre, con 95 % de confianza, galería de 10 | 0/350 = 0.0 % [0.0 %, 1.1 %] (regla del tres: < 0.9 %) | Sí |
| M6 | La batería baja menos de 15 puntos por hora | No medida (decisión del autor) | - |
| M7 | El pico de memoria RAM es menor que 1 GB | 433 MB (PSS; Visión 377 MB, registro 433 MB) | Sí |

## Precisión

| Tasa | Galería de 10 | Galería de 30 |
|---|---|---|
| TPIR (por anuncio) | 35/45 = 77.8 % [63.7 %, 87.5 %] | 38/45 = 84.4 % [71.2 %, 92.3 %] |
| TPIR entre comparados (por anuncio) | 35/39 = 89.7 % [76.4 %, 95.9 %] | 38/41 = 92.7 % [80.6 %, 97.5 %] |
| Nombre primero (de los correctos) (por anuncio) | 35/35 = 100.0 % [90.1 %, 100.0 %] | 38/38 = 100.0 % [90.8 %, 100.0 %] |
| Nombre equivocado (por anuncio) | 0/45 = 0.0 % [0.0 %, 7.9 %] (regla del tres: < 6.7 %) | 0/45 = 0.0 % [0.0 %, 7.9 %] (regla del tres: < 6.7 %) |
| Registrado dicho desconocido (por anuncio) | 4/45 = 8.9 % [3.5 %, 20.7 %] | 2/45 = 4.4 % [1.2 %, 14.8 %] |
| Sin respuesta (registrados) (por anuncio) | 6/45 = 13.3 % [6.3 %, 26.2 %] | 5/45 = 11.1 % [4.8 %, 23.5 %] |
| FPIR (por anuncio) | 0/350 = 0.0 % [0.0 %, 1.1 %] (regla del tres: < 0.9 %) | 0/350 = 0.0 % [0.0 %, 1.1 %] (regla del tres: < 0.9 %) |
| Sin respuesta (desconocidos) (por anuncio) | 123/350 = 35.1 % [30.3 %, 40.3 %] | 123/350 = 35.1 % [30.3 %, 40.3 %] |
| TPIR (por lectura) | 159/169 = 94.1 % [89.5 %, 96.8 %] | 170/180 = 94.4 % [90.1 %, 97.0 %] |
| Nombre equivocado (por lectura) | 0/169 = 0.0 % [0.0 %, 2.2 %] (regla del tres: < 1.8 %) | 0/180 = 0.0 % [0.0 %, 2.1 %] (regla del tres: < 1.7 %) |
| FPIR (por lectura) | 0/1075 = 0.0 % [0.0 %, 0.4 %] (regla del tres: < 0.3 %) | 0/1052 = 0.0 % [0.0 %, 0.4 %] (regla del tres: < 0.3 %) |

Curva DET por lectura, solo con el umbral (con la regla del margen ningún desconocido pasa a ningún umbral). EER galería de 10 = 1.2 % en umbral 0.79; galería de 30 = 2.2 % en umbral 0.77. Lecturas genuinas/impostoras: 169/1072 y 180/1049.

### Por persona (galería de 10 / galería de 30)

S correcto, d dijo desconocido, - sin respuesta, X nombre equivocado; fotos 2 a 6 en orden.

| Persona | Galería de 10 | Galería de 30 |
|---|---|---|
| Alberto | S-SSS | S-SSS |
| Alfredo | S---S | SS--S |
| Esteban | SdSSS | SSSSS |
| Fernando | SSSSd | SSSSS |
| Gonzalo | SSSSS | SSSSS |
| Hugo | -dSSS | SdSSS |
| Javier | -SSSS | -SSSS |
| Jorge | SdSSS | Sd-SS |
| Victoria | SSSSS | SSSSS |

### Sin respuesta, por motivo

| Corrida | Tipo | Motivo | Fotos |
|---|---|---|---|
| galeria10 | desconocido | pose_invalida | 94 |
| galeria10 | desconocido | sin detección | 29 |
| galeria10 | registrado | pose_invalida | 6 |
| galeria30 | desconocido | pose_invalida | 100 |
| galeria30 | desconocido | sin detección | 23 |
| galeria30 | registrado | pose_invalida | 4 |

### FPIR y sin respuesta por grupo de FairFace (galería de 10)

| Grupo | Con nombre | Sin respuesta |
|---|---|---|
| White | 0/50 = 0.0 % [0.0 %, 7.1 %] (regla del tres: < 6.0 %) | 13/50 = 26.0 % [15.9 %, 39.6 %] |
| Black | 0/50 = 0.0 % [0.0 %, 7.1 %] (regla del tres: < 6.0 %) | 18/50 = 36.0 % [24.1 %, 49.9 %] |
| Latino_Hispanic | 0/50 = 0.0 % [0.0 %, 7.1 %] (regla del tres: < 6.0 %) | 15/50 = 30.0 % [19.1 %, 43.8 %] |
| East Asian | 0/50 = 0.0 % [0.0 %, 7.1 %] (regla del tres: < 6.0 %) | 25/50 = 50.0 % [36.6 %, 63.4 %] |
| Southeast Asian | 0/50 = 0.0 % [0.0 %, 7.1 %] (regla del tres: < 6.0 %) | 12/50 = 24.0 % [14.3 %, 37.4 %] |
| Indian | 0/50 = 0.0 % [0.0 %, 7.1 %] (regla del tres: < 6.0 %) | 19/50 = 38.0 % [25.9 %, 51.8 %] |
| Middle Eastern | 0/50 = 0.0 % [0.0 %, 7.1 %] (regla del tres: < 6.0 %) | 21/50 = 42.0 % [29.4 %, 55.8 %] |

## Tiempos

| Medida | Galería de 10 (mediana / p90) | Galería de 30 |
|---|---|---|
| M1: hasta que empieza a sonar el nombre | 417 / 495 ms (n=35) | 411 / 533 ms |
| Hasta que empieza 'no conozco' | 326 / 513 ms (n=227) | 326 / 496 ms |
| M2: cambio del aviso al apagarse la foto | 459 / 1119 ms (n=256) | 462 / 1110 ms |
| Etapa: deteccion | 19 / 32 ms (n=2010) | 19 / 32 ms |
| Etapa: calidad | 0 / 0 ms (n=1255) | 0 / 0 ms |
| Etapa: preproceso | 5 / 7 ms (n=1255) | 5 / 7 ms |
| Etapa: inferencia | 35 / 43 ms (n=1255) | 36 / 44 ms |
| Etapa: decision | 0 / 0 ms (n=1255) | 0 / 0 ms |
| Etapa: comprobacion_diag | 45 / 56 ms (n=1255) | 46 / 56 ms |
| Etapa: comprobacion_log | 45 / 56 ms (n=1244) | 46 / 56 ms |

## Corrida descartada: fondo negro

La primera galería de 30 se presentó con 1,5 s de negro entre fotos. La cámara subía la exposición en el negro y las primeras lecturas de cada foto salían sobreexpuestas, de modo que la app decía primero "Una persona que no conozco" y después el nombre. Por eso se cambió a fondo gris y se repitieron las corridas. Datos de la corrida con negro: TPIR por anuncio 34/45 = 75.6 % [61.3 %, 85.8 %]; nombre primero en 19/34 = 55.9 % [39.5 %, 71.1 %] de los correctos; M1 810 / 1871 ms.

## Almacenamiento y memoria

```
2026-11-25T00:29:19-05:00 APK de depuración instalado (du -k del directorio del paquete, incluye oat): 83563 KB
Datos de la app: 61053 KB = base de datos 2008 KB + modelo Vosk 59005 KB + otros
Base con: 29 personas, 3931 filas de log, 3243 rechazos
Archivo APK compilado: 85464810 bytes
Referencia 4.2 con 0 personas: APK 81,5 MB, datos 58,2 MB (otra compilación)
Cada persona ocupa ~2 KB en la base (embedding de 2048 B + nombre + fecha).
```

RAM (PSS de `dumpsys meminfo` cada ~2,5 s, APK de depuración, con cable): pico 433 MB; en Visión durante una corrida 377 MB, en Agregar persona durante un registro 433 MB; mediana 351 MB. Figura `figuras/ram.png`.
