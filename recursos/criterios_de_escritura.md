# Criterios de escritura del libro

Preguntas para decidir qué se queda, qué sobra y dónde va cada cosa. Salen de las revisiones del Cap. 2 y del Cap. 3 (octubre de 2026). Complementan [correcciones_recurrentes_revisor.md](correcciones_recurrentes_revisor.md), que manda si las dos chocan.

## Los criterios

| Criterio | Pregunta que me hago | Ejemplo aplicado |
|---|---|---|
| Un título promete una respuesta | ¿Qué pregunta responde esta sección? Si no la sé decir, sobra el título. | La alineación dejó de ser subsección de 3.4 (no se eligió nada) y pasó a párrafo del extractor. Se quitó "Criterios y modelos comparados". |
| No repetir | ¿Esto ya lo dice una tabla, una figura u otra sección? | Se quitaron la figura de las cuatro piezas de 3.4 (repetía la del marco), la lista "Las elecciones parten de lo que DimeQuién necesita" (repetía los requerimientos) y la tabla de modelos candidatos. |
| Dato antes que juicio | ¿Puedo sostener esto con una cifra o una cita? Si no, quito el adjetivo. | "Casi la mitad de sus detecciones son falsas" en vez de "es un mal detector". |
| No prometer lo que no medí | ¿Lo demostré en lo que estoy describiendo? | El requerimiento "1 de cada 100 desconocidos" se volvió cualitativo, porque la cifra se midió en el laboratorio y no en la app. |
| No hablar del propio trabajo para justificarse | ¿La frase habla del tema o de mí? | Se quitó "En este trabajo se usa Scrum porque…" del marco. |
| Cada cosa en su capítulo | Cap. 2, qué es y cómo funciona. Cap. 3, qué elegí y con qué evidencia. Cap. 4, si funciona en la app. | El error de alineación con RANSAC de la app va a las pruebas de integración del Cap. 4, no a 3.4. |
| La información va donde se usa | ¿En qué punto la necesita el lector? | La alineación se explica justo antes de decir que los extractores recibieron rostros alineados. |
| La primera oración dice la idea | Si leo solo las primeras oraciones, ¿entiendo la sección? | "Los tres son equivalentes." abre el resultado de los extractores. |
| Punto cuando cambia la idea, coma o "y" cuando continúa | ¿Esta oración se entiende sola, o depende de la anterior para saber de qué habla? | "Son cinco puntos del rostro…" dependía de la oración anterior. Las dos condiciones del detector se unieron en una oración, y cada dato quedó en su propia oración con la misma forma, qué es y para qué sirve. |
| Sin oraciones huérfanas ni repetidas | ¿Esta oración sola forma un párrafo? ¿Ya se dijo antes? | "El umbral y el margen se eligieron simulando…" se unió al párrafo siguiente. "La regla ya exigía…" se quitó porque repetía la regla. |
| Simple primero | ¿Hace falta tabla, código o columna para presentarlo ahora? | Los requerimientos se presentan como lista simple. Las versiones con código, origen e historia quedaron en respaldo para más adelante. |

## Prueba rápida antes de dejar un párrafo

Leerlo en voz alta y preguntar qué perdería el lector si no estuviera. Si la respuesta es "nada" o "me haría ver más completo", se va. Si se pierde algo pero el título no se justifica, se queda el contenido y se va el título.

## Cómo escriben los trabajos de referencia

Chávez, Laboratorio remoto, Juan Pablo Orozco y Wilson Machado (todos dirigidos por Bacca).

- Prosa seca y funcional: "Se entrenó durante 50 épocas…", "A continuación se presentan los resultados…", "Se observa que…". Cifra y lectura, sin narrar el propio trabajo.
- Resultados con el patrón tabla o figura, dos o tres oraciones de qué se ve y la elección.
- Los requerimientos no funcionales son condiciones de software y hardware, nunca cifras de desempeño.
- La elección de modelos va en el Cap. 3 (Chávez, "Selección del modelo"). La validación del aplicativo va en el Cap. 4, con pruebas de integración por módulo.
- Fechas exactas y detalle de sprints, solo en anexos.
