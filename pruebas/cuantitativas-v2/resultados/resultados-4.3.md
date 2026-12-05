# Resultados de 4.3, versión 2

Generado por `scripts/analizar.py` el 2026-11-25 22:59. Detalle por foto en `por_foto.csv`.

Fotos presentadas: 450 (100 registrados, 350 desconocidos). Reloj: 2 mediciones, desfase ajustado por recta.

## Por anuncio

- TPIR (nombre correcto): 99/100 = 99.00 % [94.55, 99.82]
- Nombre equivocado: 0/100 = 0.00 % [0.00, 3.70] (regla del tres < 3.00 %)
- Registrado dicho desconocido: 0/100 = 0.00 % [0.00, 3.70] (regla del tres < 3.00 %)
- Registrado sin respuesta: 1/100 = 1.00 % [0.18, 5.45]
- FPIR (desconocido con nombre): 1/350 = 0.29 % [0.05, 1.60]
- Desconocido dicho desconocido: 348/350 = 99.43 % [97.94, 99.84]
- Desconocido sin respuesta: 1/350 = 0.29 % [0.05, 1.60]

## Por lectura

- TPIR: 371/371 = 100.00 % [98.98, 100.00]
- Nombre equivocado: 0/371 = 0.00 % [0.00, 1.02] (regla del tres < 0.81 %)
- FPIR: 2/1336 = 0.15 % [0.04, 0.54]

## Fallos de registrados

- 76 P06_04.jpg Mauricio: sin respuesta, 0 lecturas, dist mín , dicho «», pose_invalida

## Desconocidos sin respuesta o con nombre

- 328 D_8767.jpg Middle Eastern: sin respuesta, 0 lecturas, sin detección, dicho «»
- 344 D_9432.jpg White: con nombre, 4 lecturas, , dicho «Una persona que no conozco | Julia»

## Por grupo de FairFace

- White: con nombre 1, sin respuesta 0 de 50
- Black: con nombre 0, sin respuesta 0 de 50
- Latino_Hispanic: con nombre 0, sin respuesta 0 de 50
- East Asian: con nombre 0, sin respuesta 0 de 50
- Southeast Asian: con nombre 0, sin respuesta 0 de 50
- Indian: con nombre 0, sin respuesta 0 de 50
- Middle Eastern: con nombre 0, sin respuesta 1 de 50

## Por persona (correctos de 10)

- Julia: 10
- Sergio: 10
- Gonzalo: 10
- Bruno: 10
- Pablo: 10
- Mauricio: 9
- Patricia: 10
- Pedro: 10
- Daniel: 10
- Beatriz: 10

## Tiempos (mediana / p90 / n)

- Hasta que empieza el nombre (M3): 393 / 474 ms / 99
- Hasta que empieza 'no conozco': 308 / 387 ms / 348
- Etapa deteccion: 18.0 / 32.0 ms / 1738
- Etapa calidad: 0.0 / 0.0 ms / 1706
- Etapa preproceso: 5.0 / 8.0 ms / 1706
- Etapa inferencia: 35.0 / 43.0 ms / 1706
- Etapa decision: 0.0 / 0.0 ms / 1706
- Etapa comprobacion: 44.0 / 55.0 ms / 1707

## Distancias (diagnóstico, etapa MATCH)

- Registrados, candidato correcto: 371 lecturas, mediana 0.426, máx 0.652, sobre el umbral 0
- Registrados, candidato de otra persona: 0
- Desconocidos: 1335 lecturas, mediana 0.866, mín 0.655, bajo el umbral 2

## RAM

- Pendiente (paso 5 del protocolo).
