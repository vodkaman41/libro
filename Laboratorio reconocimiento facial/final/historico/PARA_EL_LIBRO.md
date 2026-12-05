# Qué va al libro y qué no

> **Estado vigente (2026-10-27).** El laboratorio evalúa el **flujo básico** (`src/flujo.py`), con
> alineación estándar por mínimos cuadrados. El Capítulo 3 ya tiene todo escrito con
> 7 figuras (`lab-pr-detectores`, `lab-deteccion-casos`, `lab-roc-extractores`, `lab-distancias-pares`,
> `lab-distancias`, `lab-curva-umbral`, `lab-grupos`) y 5 tablas (`lab-detectores`, `lab-extractores`,
> `lab-origen`, `lab-integracion`, `lab-busquedas`). Las secciones de abajo son el plan anterior y
> se conservan como historia; las cifras vigentes están en `resultados/decisiones.md`.

> **Actualización 2026-10-26.** La configuración (umbral, margen, fotos de registro), FairFace y la
> figura por grupo pasaron al **Capítulo 3**, subsección "Configuración de la decisión de identidad"
> (`sec:config-decision`), porque las Observaciones finales del Cap. 2 prometen que el umbral se fija
> en el Cap. 3 y su costo se mide en el Cap. 4. También se agregó al Cap. 3 la tabla de origen de los
> modelos (`tab:lab-origen`). Ya están escritos en `libro/capitulos/03-capitulo3.tex`.
> Al **Capítulo 4** quedan la detección por grupo y las pruebas del aplicativo en el teléfono.

Criterio: cada elemento responde una de tres preguntas o cambia una decisión. Si se puede quitar
sin que el lector pierda algo, se queda en el laboratorio (notebook y `resultados/`).

1. ¿Qué detector usar?
2. ¿Qué extractor de características usar?
3. ¿Qué configuración reconoce a los conocidos sin nombrar a los desconocidos?

Total en el libro: **3 tablas y 4 figuras** (2 de resultados y 2 de casos de ejemplo).

**Las 4 figuras están en `figuras/libro/`** y salen de `experimentos/figuras_libro.py`. Estilo sobrio,
como las tesis del mismo director: un panel por figura, dos colores (gris = actual, azul =
recomendado), sin títulos internos, 80 % del ancho (en LaTeX, `width=0.8\linewidth`). Si se corrige
el orden de colores en la app, cambiar `VARIANTE` en ese script y volver a correrlo.

| Archivo | Sección |
|---|---|
| `libro_deteccion_casos` | Cap. 3, detector |
| `libro_distancias_pares` | Cap. 4, antes de la tabla de configuraciones |
| `libro_distancias` | Cap. 4, junto a la tabla de configuraciones |
| `libro_grupos` | Cap. 4, diversidad |

**Las 4 tablas están en `tablas/libro/`** como `.tex` listos para `\input{}`, generadas por
`experimentos/tablas_libro.py` con los números leídos de `resultados/`. Mismo estilo del Cap. 2
(`\estilotabla`, columnas `L{}` con bordes, `\hline`). Probadas compilando, sin desbordes.

| Archivo | Etiqueta | Sección |
|---|---|---|
| `tabla_detectores.tex` | `tab:lab-detectores` | Cap. 3, detector |
| `tabla_extractores.tex` | `tab:lab-extractores` | Cap. 3, extractor |
| `tabla_resultados_busqueda.tex` | `tab:lab-resultados` | Cap. 4, antes de los números (sin cifras, explica los 4 resultados) |
| `tabla_configuraciones.tex` | `tab:lab-configuraciones` | Cap. 4, configuración | Todo con protocolos y métricas
estándar, las mismas del Capítulo 2, y dichas en porcentajes simples ("de cada 100…").

Sin ROC ni DET: los antecedentes asistivos casi no las usan, piden leer ejes logarítmicos y no
dicen nada que la tabla no diga. El histograma de distancias explica lo mismo de forma visible.
Sin precisión ni mAP en diversidad: son métricas de detección y necesitan cajas anotadas, que
FairFace no tiene.

---

## Capítulo 3, Selección de componentes

### Pregunta 1. Detector → Tabla + figura de casos

Solo un contraste, con la AP que ya define el Cap. 2 (sin Fácil/Media/Difícil, sin curvas de
precisión-recall):

| Detector | Escenas generales (AP, todos los rostros de WIDER) | Rostros cercanos (AP, ≥ 20 % del ancho) | Latencia |
|---|---|---|---|
| SCRFD | 69 % | 92 % | 19 ms |
| BlazeFace corto alcance | 4 % | 88 % | 1,6 ms |
| BlazeFace largo alcance | 10 % | 71 % | 5 ms |
| Haar Cascade | 18 % | 41 % | 34 ms |

("Escenas generales" es el subconjunto Difícil de WIDER, que contiene todos los rostros válidos.)

Figura: `caso_deteccion_escena`. Es la tabla vista: en la escena lejana SCRFD halla 24 de 24 y
BlazeFace 0; con el rostro cercano los dos lo hallan.

Lo que dice, en dos ideas:
- En escenas generales SCRFD es el mejor por mucho.
- Con el rostro cerca y de frente (el caso de la app, que exige 20 % del ancho) un detector ligero
  rinde casi igual. Por eso se puede elegir el detector por lo que entrega y no por su AP.
- Decisión: ML Kit, porque es el único que da puntos, pose, ojos abiertos y seguimiento sin
  INTERNET. Su arquitectura no es pública, así que no entra en la tabla (se dice en una oración).

### Pregunta 2. Extractor → Tabla (sin figura)

| Extractor | LFW | CFP-FP | CFP-FP TAR a FAR 0,1 % | Tamaño | Latencia |
|---|---|---|---|---|---|
| MobileFaceNet | 99,53 % | 89,89 % | 67,1 % | 13,0 MB | 15 ms |
| EdgeFace-XS | 99,47 % | 89,34 % | 60,0 % | 7,0 MB | 5 ms |
| GhostFaceNet V1 | 99,40 % | 87,01 % | 59,6 % | 8,1 MB | 31 ms |

La columna "TAR a FAR 0,1 %" se lee como en el Cap. 2: de cada 100 comparaciones de la misma
persona, cuántas acepta cuando solo se tolera confundir 1 de cada 1 000 personas distintas.

Lo que dice:
- En fotos de frente los tres empatan. Con el rostro de lado MobileFaceNet acierta más cuando se
  exige equivocarse poco.
- Decisión: MobileFaceNet. EdgeFace es más liviano pero queda fuera del margen de error, y la
  latencia de los tres es aceptable para un teléfono.

### En una o dos oraciones, sin tabla ni figura

- El modelo convertido para el teléfono (float16) da los mismos resultados que el original.
- Orden de colores: si se corrige en la app antes de las pruebas, se menciona como hallazgo del
  laboratorio que llevó a la corrección; si no se corrige, se dice qué cuesta.

---

## Capítulo 4, Pruebas cuantitativas

### Pregunta 3. Configuración → 1 figura + 1 tabla

Cómo se evalúa (un párrafo en el libro): se registran 10 personas con 3 fotos cada una, se le
muestran a la app fotos nuevas de esas personas y fotos de 50 personas nunca registradas, y se
repite 200 veces. Cada búsqueda termina en uno de cuatro resultados, que pueden ir como tabla
corta (se parece a la matriz de confusión de los antecedentes):

| | Nombre correcto | "Desconocido" | Otro nombre |
|---|---|---|---|
| Persona registrada | acierto (TPIR) | molesto, se repite | grave |
| Persona desconocida | — | acierto | lo más grave (FPIR) |

Dos figuras, en este orden:
1. `caso_distancias_pares`: cuatro pares de fotos con su distancia. Enseña qué es la distancia y
   muestra el problema de fondo: una misma persona en condiciones difíciles y dos personas
   distintas parecidas dan la misma distancia (0,76), así que ningún umbral acierta en ambos casos
   y hay que elegir qué error se prefiere.
2. `libro_distancias`: lo mismo con todos los pares de LFW (misma persona contra personas
   distintas), con el umbral actual y el recomendado marcados. Sin ella la tabla no se entiende.

Tabla (mitad de prueba, no usada para elegir):

| Configuración | Reconoce a un conocido | Le pone nombre a un desconocido (peor grupo) |
|---|---|---|
| Recomendada (0,65; margen 15 %) | 98,2 % | 0,7 % |
| Actual Equilibrada (0,84) | 99,2 % | 14,4 % |
| Actual Estricta (0,70) | 98,7 % | 2,7 % |

Regla, dicha en una oración: el umbral más permisivo que mantenga en menos de 1 de cada 100 los
desconocidos nombrados, en todos los grupos.

En una oración, sin tabla: registrar con 3 a 5 fotos reconoce mejor que con 1 (98 % frente a 95 %).

### Diversidad → 1 figura

Figura: `libro_grupos`. Por grupo, cuántos desconocidos reciben un nombre con la configuración
actual y con la recomendada (la misma simulación de la tabla, así figura y tabla cuentan una sola
historia). La detección por grupo va en una oración: de cada 100 fotos de cada grupo encuentra el
rostro en 88 a 93. Un párrafo:
- Detectar y reconocer a quien sí está registrado funciona parecido en todos los grupos.
- La diferencia está en confundir desconocidos, y es más alta en algunos grupos, como reporta el
  NIST. Con la configuración recomendada baja a menos de 1 de cada 100 en todos.

---

## Conclusiones o Discusión (viñetas cortas, sin tablas)

- Por qué las cifras propias en CFP-FP quedan por debajo de las de los autores (puntos de un
  detector ligero, sin volteo de imagen).
- Límites: fotos y no video; Face Landmarker como sustituto de ML Kit; FairFace sin identidades.

---

## Lo que NO va al libro (queda en el laboratorio)

| Elemento | Por qué no |
|---|---|
| Curvas ROC y DET | Piden leer ejes logarítmicos y repiten lo que dicen la tabla y el histograma |
| Desviación estándar entre grupos, razón peor/mejor | Rigor de nivel doctoral. La figura por grupo ya dice lo mismo |
| Variantes A/B/D/C del pipeline | Detalle de diagnóstico. Solo sobrevive la conclusión del orden de colores |
| `fig_umbral_identificacion`, `fig_calibracion` | Repiten la tabla de configuración |
| `fig_orden_canales` | Se dice con dos cifras |
| Límite de giro, fidelidad coseno, EER, AUC | No cambian ninguna decisión |
| Fácil/Media/Difícil de WIDER, LFW como tasa de detección | El contraste escena general / rostro cercano dice lo necesario |
| `caso_alineacion`, `caso_errores_umbral`, `caso_filtro_pose` | Solo si la sección de implementación los pide para explicar algo concreto |
