| DESARROLLO | DE UN         | APLICATIVO    | PORTABLE      | PARA LA |
| ---------- | ------------- | ------------- | ------------- | ------- |
| CREACIÓN   | DE MAPAS      | 3D USANDO     | UN SENSOR     | LÁSER   |
|            | JUAN PABLO    | OROZCO        | RÍOS          |         |
|            | UNIVERSIDAD   | DEL           | VALLE         |         |
|            | FACULTAD      | DE INGENIERÍA |               |         |
| ESCUELA    | DE INGENIERÍA | ELÉCTRICA     | Y ELÉCTRÓNICA |         |
|            | SANTIAGO      | DE            | CALI          |         |
2025

| DESARROLLO | DE UN APLICATIVO |           | PORTABLE  | PARA  | LA CREACIÓN | DE  |
| ---------- | ---------------- | --------- | --------- | ----- | ----------- | --- |
|            | MAPAS            | 3D USANDO | UN SENSOR | LÁSER |             |     |
|            | JUAN             | PABLO     | OROZCO    | RÍOS  |             |     |
Trabajo de grado para optar por el título de Ingeniero Electrónico
Director
|         | Bladimir      | Bacca    | Cortes        | Ph.D.         |     |     |
| ------- | ------------- | -------- | ------------- | ------------- | --- | --- |
|         | UNIVERSIDAD   |          | DEL           | VALLE         |     |     |
|         | FACULTAD      |          | DE INGENIERÍA |               |     |     |
| ESCUELA | DE INGENIERÍA |          | ELÉCTRICA     | Y ELÉCTRÓNICA |     |     |
|         |               | SANTIAGO | DE CALI       |               |     |     |
2025

|     |     |     |     |       | Nota de Aceptación |                |
| --- | --- | --- | --- | ----- | ------------------ | -------------- |
|     |     |     |     | Firma | del director       | del trabajo de |
grado
|          |             |           |         | Firma | del evaluador |     |
| -------- | ----------- | --------- | ------- | ----- | ------------- | --- |
| Santiado | de Cali, 25 | de agosto | de 2025 |       |               |     |

|             |       | Dedicado a     | mis padres. |
| ----------- | ----- | -------------- | ----------- |
| A mi padre, | quien | me inspiró     | a aprender. |
| A mi madre, | quien | me enseñó cómo | hacerlo.    |
1

AGRADECIMIENTOS
En primero, agradezco a mis padres Leslie y Carlos por el apoyo incondicional a mis
| objetivos. | Por su escucha | y su entusiasmo. |     |
| ---------- | -------------- | ---------------- | --- |
A mi director de proyecto, el Dr. Bladimir Bacca Cortés, por su orientación, pacien-
cia y por compartir sus conocimientos durante todo el proceso de desarrollo de esta
investigación.
A la Universidad del Valle por brindarme una formación excelente y ofrecer un es-
pacio donde rodearme de personas, compañeros y docentes que contribuyeron con mi
| formación | profesional | y mi desarrollo | como ser humano. |
| --------- | ----------- | --------------- | ---------------- |
A mi familia, mis hermanos, Juan Sebastián, por su compañía en los momentos difíciles.
A mis amigos, por las horas estudiadas, las historias que escribimos y la complicidad
| que ahora | compartirnos. | A Daniel,    | por su lealtad. |
| --------- | ------------- | ------------ | --------------- |
| A Gina,   | que no cesó   | de brindarme | aliento.        |
A mis docentes, que comparten entre ellos la labor de otorgar esperanza, a los alumnos
y a los profesionales.
A todos los que contribuyeron de una u otra manera a este proyecto, les extiendo mis
| más sinceros | agradecimientos. |     |     |
| ------------ | ---------------- | --- | --- |
2

CONTENIDO
pág.
AGRADECIMIENTOS 2
1. INTRODUCCIÓN 8
1.1. Planteamiento del Problema . . . . . . . . . . . . . . . . . . . . . . . . 9
1.2. Objetivos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10
1.2.1. Objetivo general . . . . . . . . . . . . . . . . . . . . . . . . . . 10
1.2.2. Objetivos específicos . . . . . . . . . . . . . . . . . . . . . . . . 10
1.3. Solución propuesta . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11
1.4. Estructura del documento . . . . . . . . . . . . . . . . . . . . . . . . . 11
2. MARCO TEÓRICO Y ANTECEDENTES 13
2.1. Introducción . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
2.2. Antecedentes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15
2.2.1. Antecedentes nacionales . . . . . . . . . . . . . . . . . . . . . . 16
2.2.2. Antecedentes internacionales . . . . . . . . . . . . . . . . . . . . 17
2.3. Marco teórico . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
2.3.1. Escaneo láser 3D . . . . . . . . . . . . . . . . . . . . . . . . . . 22
2.3.2. Registro de nubes de datos . . . . . . . . . . . . . . . . . . . . . 22
2.3.3. PFH . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 24
2.3.4. FPFH . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
2.3.5. SAC-IA . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
2.3.6. ICP . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29
2.3.7. Método MLS . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30
3

2.3.8. Segmentación . . . . . . . . . . . . . . . . . . . . . . . . . . . . 31
2.3.9. ROS . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 33
2.3.10. PCL . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34
2.3.11. RUP . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34
2.3.12. Observaciones finales . . . . . . . . . . . . . . . . . . . . . . . . 35
3. DESARROLLO DEL APLICATIVO 3D MAPPER 37
3.1. Diseño del aplicativo . . . . . . . . . . . . . . . . . . . . . . . . . . . . 37
3.1.1. Requerimientos funcionales . . . . . . . . . . . . . . . . . . . . . 37
3.1.2. Requerimientos no funcionales . . . . . . . . . . . . . . . . . . . 39
3.1.3. Diagrama conceptual . . . . . . . . . . . . . . . . . . . . . . . . 40
3.1.4. Diagrama relacional de la bases de datos . . . . . . . . . . . . . 41
3.1.5. Hardware a utilizar . . . . . . . . . . . . . . . . . . . . . . . . . 41
3.1.6. Modelamiento en ROS . . . . . . . . . . . . . . . . . . . . . . . 43
3.1.7. Uso de contenedores . . . . . . . . . . . . . . . . . . . . . . . . 44
3.2. Implementación del aplicativo . . . . . . . . . . . . . . . . . . . . . . . 46
3.2.1. Módulo de información general de la sesión . . . . . . . . . . . . 46
3.2.2. Módulo de adquisición de datos . . . . . . . . . . . . . . . . . . 48
3.2.3. Módulo de procesamiento de datos . . . . . . . . . . . . . . . . 52
3.2.4. Módulo de presentación de datos . . . . . . . . . . . . . . . . . 58
3.3. Conclusiones . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 60
4. PRUEBAS 62
4.1. Introducción . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 62
4.2. Pruebas de integración . . . . . . . . . . . . . . . . . . . . . . . . . . . 62
4.2.1. Ingreso de datos de la sesión. . . . . . . . . . . . . . . . . . . . 63
4

4.2.2. Adquisición de datos. . . . . . . . . . . . . . . . . . . . . . . . . 67
4.2.3. Procesamiento de datos. . . . . . . . . . . . . . . . . . . . . . . 70
4.2.4. Presentación de datos . . . . . . . . . . . . . . . . . . . . . . . . 74
4.3. Pruebas de Campo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 76
4.3.1. Prueba en interiores . . . . . . . . . . . . . . . . . . . . . . . . 76
4.3.2. Prueba en exteriores . . . . . . . . . . . . . . . . . . . . . . . . 82
4.4. Conclusiones . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 88
| 5. CONCLUSIONES | Y TRABAJO | FUTURO | 89  |
| --------------- | --------- | ------ | --- |
5.1. Conclusiones . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 89
5.2. Trabajo futuro . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 90
| BIBLIOGRAFÍA |     |     | 92  |
| ------------ | --- | --- | --- |
| 6. ANEXOS    |     |     | 96  |
5

LISTA DE FIGURAS
1.1. Nube de puntos tomada para la reconstrucción de una casa. Tomado de [1] 8
1.2. Renderizado 3D ofrecido como servicio . Tomado de [2] . . . . . . . . . 9
1.3. Resumen visual de la solución propuesta. . . . . . . . . . . . . . . . . . 12
2.1. Tipos de sensores láser . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
2.2. Etapas de registro de nubes de puntos. Tomado de [3] . . . . . . . . . . 24
2.3. Ejemplo de normales de superficie . . . . . . . . . . . . . . . . . . . . . 25
2.4. Relación entre puntos pertenecientes a la k-vecinidad (Puntos azules). . 25
2.5. Caracterización de la distancia de dos normales de superficie . . . . . . 26
2.6. PFH alrededor de dos puntos diferentes . . . . . . . . . . . . . . . . . . 27
2.7. diagrama de influencia de un punto p . . . . . . . . . . . . . . . . . . . 28
2.8. diagrama de influencia de un punto p. Tomada de tomada de [4]. . . . . 29
2.9. Ejemplo de una aproximación suave obtenida por el método de MLS . . 31
2.10.Técnicas de segmentación sobre nubes de puntos . . . . . . . . . . . . . 33
2.11.Grafo de librerías de PCl. Tomado de [5] . . . . . . . . . . . . . . . . . 34
2.12.Estructura RUP . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35
3.1. Diagrama conceptual del aplicativo . . . . . . . . . . . . . . . . . . . . 40
3.2. Modelo relacional de la base de datos. . . . . . . . . . . . . . . . . . . . 42
3.3. Plataforma Spin Hokuyo. . . . . . . . . . . . . . . . . . . . . . . . . . . 43
3.4. Nodos y Tópicos del paquete Spin Hokuyo . . . . . . . . . . . . . . . . 44
3.5. DIagrama de interconexión del contenedor de Docker . . . . . . . . . . 45
3.6. Módulo de información general (Captura generada por el sistema desa-
rrollado en este trabajo.) . . . . . . . . . . . . . . . . . . . . . . . . . . 46
3.7. Interfaz gráfica de usuario - Módulo de adquisición de datos (Captura
generada por el sistema desarrollado en este trabajo.) . . . . . . . . . . 48
6

3.8. Escaneo individual en el formato PDC. (Imagen elaborada con datos
generados en este trabajo.) . . . . . . . . . . . . . . . . . . . . . . . . . 52
3.9. Inicio del proceso de registro (Captura generada por el sistema desarro-
llado en este trabajo.) . . . . . . . . . . . . . . . . . . . . . . . . . . . 53
3.10.Inicio del proceso de registro (Captura generada por el sistema desarro-
llado en este trabajo.) . . . . . . . . . . . . . . . . . . . . . . . . . . . 55
3.11.Dos nubes continuas después del registro (Captura generada por el sis-
tema desarrollado en este trabajo.) . . . . . . . . . . . . . . . . . . . . 57
3.12.Visualización de la nube concatenada (Captura generada por el sistema
desarrollado en este trabajo.) . . . . . . . . . . . . . . . . . . . . . . . 58
3.13.Superficie Generada Exportada (Imagen elaborada con datos generados
en este trabajo.) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 59
3.14.Informe de la sesión (Imagen elaborada con datos generados en este tra-
bajo.) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 60
4.1. Dos nube de puntos alineadas del inicio del escaneo al interior. . . . . . 77
4.2. Dos nube de puntos alineadas en un tramo intermedio del escaneo al
interior. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 77
4.3. Puntaje de escaneos del registro al interior. . . . . . . . . . . . . . . . . 78
4.4. Nube de puntos obtenida en prueba de interiores. . . . . . . . . . . . . 78
4.5. Mapa 3D obtenido en prueba de interiores. . . . . . . . . . . . . . . . . 79
4.6. Dos nube de puntos alineadas del inicio del escaneo al exterior del edificio. 83
4.7. Dos nube de puntos alineadas en un tramo intermedio del escaneo al
exterior del edificio. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 83
4.8. Puntaje de escaneos del registro al exterior. . . . . . . . . . . . . . . . 84
4.9. Nube de puntos obtenida en prueba de exteriores. . . . . . . . . . . . . 84
4.10.Mapa 3D obtenido en prueba de exteriores del exterior del edifcio E53
de la escuela de Ingeniería eléctrica y electrónica de la univerisidad del
Valle. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 85
7

1. INTRODUCCIÓN
“La imaginación es más importante que el conocimiento.”
Albert Einstein
En la actualidad se ha proliferado ampliamente el uso de sensores Láser para variedad
de aplicaciones, bien sea en la industria o en la investigación. La técnica de mapeo 3D es
especialmente utilizada en el ámbito de la robótica para lograr la navegación autónoma
y el reconocimiento del entorno por parte de los robots [6]. Además, se han encontrado
aplicaciones en la evaluación de obras civiles y la recreación de entornos urbanos, entre
otros campos [7]. Por ejemplo, la figura 1.1 muestra el uso la reconstrucción de una
vivienda a partir de nubes de puntos tomadas desde diferentes perspectivas.
Figura 1.1. Nube de puntos tomada para la reconstrucción de una casa. Tomado de [1]
En este último ámbito, esta técnica se ve implementada en sistemas cuyo procesamiento
no necesariamente es a tiempo real. Es decir, aplicaciones que requieren datos precisos
del mapa de un espacio para poder analizarlos y contrastarlos con datos similares. Esto
permite, por ejemplo, cuantificar el avance de una obra civil o la evaluación de calidad
de una construcción [8]. La figura 1.2 un ejemplo de un servicio de rederizado 3D de
una obra en progeso, ofrecido por la empresa EIWAA. Para este tipo de aplicaciones se
han creado marcos de trabajo para integrar la tecnología de sensores láser, como por
ejemplo el BIM (Building Information Modeling). [9] Surge entonces la necesidad de
desarrollar herramientas accesibles para explotar el potencias de estos sensores.
Se realizará la implementación en software de un aplicativo soportado por el paquete
Spin Hokuyo [10], bajo el ambiente ROS.
En este contexto, este proyecto de grado propone desarrollar un aplicativo portable
para la creación de mapas tridimensionales en exteriores utilizando datos recolectados
8

Figura 1.2. Renderizado 3D ofrecido como servicio . Tomado de [2]
de un sensor láser 3D en exteriores. El objetivo principal es desarrollar un software que
permita configurar los parámetros de adquisición de datos, realizar la captura automá-
tica de nubes de puntos y generar un reporte de resultados. Para lograr esto, se definen
aspectos clave para el diseño de una interfaz gráfica, la implementación de algoritmos
de reconstrucción 3D, la visualización del mapa y la integración de pruebas de campo.
Enlassiguientesseccionesdeestedocumentoserealizaunaaproximaciónalproblemay
la justificación bajo la cuál se desarrolla este proyecto. Además, se definen los objetivos
del proyecto, la metodología para desarrollar el software y el presupuesto requerido para
ello.
1.1. Planteamiento del Problema
El mapeo 3D se ha convertido en un recurso valioso en diversas áreas. La principal rama
de desarrollo de esta herramienta proviene de la robótica, donde uno de los objetivos de
la implementación es lograr la navegación autónoma y el reconocimiento del ambiente
por parte del robot. Así, esta técnica se usa con frecuencia para comandar vehículos
de guiado automático, o AGV (Autonomous Guided Vehicle), por sus siglas en inglés
[11], [12], [13]. Las técnicas de mapeo tridimensional también han tenido aplicaciones
transversales a otros campos, por ejemplo, buscando una solución innovadora para la
evaluación de obras civiles [9] o en la recreación de varios entornos urbanos [14], por
mencionar algunos de ellos.
Paralogrartalesaplicaciones,sehandesarrolladosolucionesquecombinanelmapeo3D
con otras herramientas. Las más populares son las soluciones tipo SLAM (Simultaneous
9

Localization and Mapping), es decir, localización y mapeo simultáneos. Esta es una
técnicaqueseutilizaparaestimarelmovimientodeunsensoryreconstruirlaestructura
deunambientedesconocido[15].Otratécnicautilizadaenelcampodelareconstrucción
tridimensional es la denominada Structure-from-Motion, o SfM. Esta se nutre de un
principio similar al que usan los ojos para percibir la profundidad. De igual forma,
SmF utiliza como principio el solapamiento de imágenes bidimensionales tomadas desde
distintos ángulos para construir mediante un algoritmo el modelo 3D requerido [16].
Uno de los recursos que más precisión posee es la generación de nubes de puntos. Esta
suele poseer precisión de ordenes milimétricos después de realizar un procesamiento de
datos adecuado [17]. Todas estas soluciones se han orientado sobre todo en vehículos
de conducción autónoma que requieren realizar en mapeo en tiempo real. Sin embargo,
han tenido menos énfasis en aplicaciones de construcción y mantenimiento.
Sin embargo, a pesar de que las técnicas de mapeo 3D han tenido un desarrollo más
escaso en aplicaciones de construcción y mantenimiento, existen diversos avances en la
materia que podrían ser de gran utilidad para estos sectores. Por ejemplo, se ha logrado
una mayor precisión en la medición y modelado de estructuras complejas, lo que per-
mitiría una mejor planificación y supervisión en proyectos de construcción. Asimismo,
se han desarrollado aplicaciones de software especializados que facilitan la gestión y
análisis de datos obtenidos mediante técnicas de mapeo 3D, lo que podría mejorar la
eficiencia y reducir los costos de proyectos. En este sentido, es importante destacar que
la implementación de técnicas de mapeo 3D podría ser un gran avance que permita
optimizar los procesos y mejorar la calidad de los resultados finales. Estas soluciones
no necesitan de ser implementadas en tiempo real, por lo que puede tomarse tiempo
para realizar un procesado dedicado de los datos.
Teniendo en cuenta lo anterior, este proyecto plantea el desarrollo de un aplicativo que
usa un sensor láser 3D para capturar automáticamente nubes de puntos en exteriores,
y así reconstruir el ambiente de trabajo. Se propone desarrollar una interfaz gráfica de
usuariooGUI(Graphical User Interface)quepermitaintroducirdatosdeconfiguración,
realizar adquisición de datos y generar un reporte sobre el recorrido. Así, se puede
plantearentonceslapregunta:¿Cómodesarrollarunaplicativoportableparalacreación
de mapas 3D en exteriores usando un sensor láser?
1.2. Objetivos
1.2.1. Objetivo general
Desarrollar un aplicativo portable para la creación de mapas 3D en exteriores
usando un sensor láser.
1.2.2. Objetivos específicos
De esta forma, los objetivos específicos del proyecto son:
10

1. Documentar la bibliografía referente a técnicas de mapeo 3D y procesamiento de
datosdesensorestipoLiDARconelfindeproponerlosrequerimientosfuncionales
y no funcionales del aplicativo portable.
2. Diseñar un aplicativo portable para la construcción de mapas 3D en exteriores
considerando los requerimientos propuestos.
3. Implementar un aplicativo portable para la construcción de mapas 3D en exterio-
res considerando los requerimientos propuestos.
4. Validar el aplicativo portable para la construcción de mapas 3D en exteriores
mediante pruebas de integración cuantitativas y de campo.
1.3. Solución propuesta
La solución propuesta consiste en un aplicativo que permite al usuario capturar, pro-
cesar y almacenar datos tridimensionales de cualquier entorno de manera intuitiva. El
sistema integra distintas funcionalidades: adquisición de datos mediante un sensor Li-
DAR, combinación y filtrado de múltiples nubes de puntos capturadas, y reconstrucción
delentornoenunmapa3Dutilizableenotrasplataformasdeprocesamiento.Asimismo,
ofrece al usuario control sobre los parámetros de adquisición, combinación de nubes y
generación de superficies, ajustándolos según las necesidades específicas de cada sesión
de escaneo.
Cada sesión permite registrar tanto los datos técnicos como administrativos (respon-
sable, lugar, condiciones, etc.), garantizando su trazabilidad y consulta posterior. La
combinación de nubes se realiza de manera offline, a decisión del usuario, y es posible
visualizar cada nube individualmente para evaluar la efectividad del registro. Final-
mente, el sistema genera un reporte completo que resume parámetros, resultados de
procesamiento y generación de superficies, además de exportar el mapa para su utili-
zación en otras aplicaciones de análisis 3D. La figura 1.3 muestra un mapa conceptual
que resume la solución propuesta.
1.4. Estructura del documento
Este documento está compuesto por 5 capítulos. Tras la introducción presentada, el
capítulo 2 expone las referencias bibliográficas y los antecedentes del estado del arte
relacionados con el tema de estudio. Se presenta una clasificación de las técnicas, resul-
tados y herramientas en la literatura consultada, las cuales están asociadas a palabras
clave como mapeo tridimensional, SLAM, escaneo tridimensional y reconstrucción de
entornos con nubes de puntos. Además, se explica la importancia de cada antecedente
en el desarrollo del documento, junto con un breve resumen de la información de interés
para el proyecto. Posteriormente, se desarrolla el marco teórico en el que se abordan
11

|     |     | Figura 1.3. | Resumen | visual | de la solución propuesta. |
| --- | --- | ----------- | ------- | ------ | ------------------------- |
los conceptos claves que sustentan esta investigación, así como una explicación funda-
mental de las técnicas y algoritmos en los que se basa la implementación del aplicativo
| descrito | en este | documento. |     |     |     |
| -------- | ------- | ---------- | --- | --- | --- |
En el capítulo 3 se propone el diseño y la implementación de la aplicación. La etapa
de diseño se presenta bajo el esquema de desarrollo de software RUP, Rational Unified
Process -Proceso Unificado Racional-. De este modo, se ilustra la información del diseño
documentada bajo este marco de trabajo. En cuanto a la implementación, se abordan
la construcción, los algoritmos, y la integración con ROS para lograr los requerimientos
funcionales concertados en la etapa de diseño. En esta fase se muestra también el uso de
la aplicación en una prueba de extremo a extremo desarrollada a través del subcapítulo.
En el capítulo 4 se muestra el resultado de las pruebas de aplicativo. Inicialmente se
muestra la prueba de integración del mismo, estableciendo el cumplimiento de los re-
querimientos. Finalmente se muestra el resultado en dos pruebas de campo: una llevada
| a cabo | en un | entorno exterior | y otra | en un entorno | interior. |
| ------ | ----- | ---------------- | ------ | ------------- | --------- |
En el quinto y último capítulo, se muestra el trabajo futuro a desarrollar sobre el
| aplicativo | y las | conclusiones | de la | investigación | y el desarrollo. |
| ---------- | ----- | ------------ | ----- | ------------- | ---------------- |
12

| 2. MARCO | TEÓRICO | Y ANTECEDENTES |                   |            |          |
| -------- | ------- | -------------- | ----------------- | ---------- | -------- |
|          |         | “La ciencia    | no es sino una    | perversión | de sí    |
|          |         | misma          | a menos que tenga | como       | objetivo |
|          |         | último mejorar | la humanidad.”    |            |          |
|          |         |                |                   | Nikola     | Tesla    |
2.1. Introducción
En este capítulo se busca definir cuales son las técnicas, algoritmos, procedimientos y
herramientas utilizadas a la hora de adquirir y procesar datos tridimensionales prove-
nientes de sensores LiDAR. Se busca realizar un análisis de las soluciones planteadas en
la literatura considerada en los últimos 10 años para el problema del mapeo tridimen-
sional. Se contemplan herramientas de software, algoritmos de registro, procesamiento
a tiempo real y la utilización de datasets que permitan poner a prueba los modelos
examinados.
A partir de la literatura presentada se busca seleccionar un algoritmo de registro ade-
cuado, así como técnicas y herramientas de software que permitan cumplir los objetivos
enunciados.
Inicialmente se indagará sobre antecedentes locales referentes a los temas de mapeo
3D, reconstrucción 3D, y registro de nubes de puntos. Posteriormente, se realizarán
consultas sobre antecedentes internacionales bajo los mismos parámetros.
A partir de los resultados del análisis de antecedentes se definen en el marco teórico
los conceptos y herramientas que están alienados con los objetivos de este proyecto.
También se seleccionan herramientas de software y librerías especializadas que faciliten
la implementación del sistema propuesto, evaluando su compatibilidad con sensores
LiDAR y su potencial para integrarse en flujos de trabajo en tiempo real u offline.
13

2.2. Antecedentes
|     |     |     |     | Tabla 2.1. | Antecedentes |     | bibliográficos. |     |     |     |
| --- | --- | --- | --- | ---------- | ------------ | --- | --------------- | --- | --- | --- |
Procesamiento
| Tipo | Ref. Algoritmos |     | Sensor |     | Aplicación |     |     | Software |     | Dataset |
| ---- | --------------- | --- | ------ | --- | ---------- | --- | --- | -------- | --- | ------- |
(Off/On)
|     | A-LOAM.    |        | IS-   |     |       |       |         |     |     |       |
| --- | ---------- | ------ | ----- | --- | ----- | ----- | ------- | --- | --- | ----- |
|     |            |        |       |     | Mapeo | 2D de | áreas   |     |     |       |
|     | [6] CLOAM, | FLOAM, | LiDAR |     |       |       | Offline | ROS |     | KITTY |
amplias
| Local | LeGo-LOAM |     |        |             |            |     |           |             |     |     |
| ----- | --------- | --- | ------ | ----------- | ---------- | --- | --------- | ----------- | --- | --- |
|       |           |     |        |             | Navegación |     | au-       |             |     |     |
|       |           |     | Cámara | estereoscó- |            |     |           |             |     |     |
|       | [18] SLAM |     |        |             | tónoma     | de  | un Online | ROS, MATLAB |     | N/A |
pica
robot
ModeloKinemático
|     |                         |        | Hokuyo    | URG-  | Solución | de    | mapeo   |              |        |     |
| --- | ----------------------- | ------ | --------- | ----- | -------- | ----- | ------- | ------------ | ------ | --- |
|     | [19] propioycalibración |        |           |       |          |       | Offline | ROS, MATLAB, | Python | N/A |
|     |                         |        | 04LX-UG01 |       | bajo     | coste |         |              |        |     |
|     | del                     | sensor |           |       |          |       |         |              |        |     |
|     |                         |        | SICK      | Lidar |          |       |         |              |        |     |
|     |                         |        |           |       | Mapeo    | 3D    | de am-  |              |        |     |
|     | [13] SLAM,              | SLERP  | 1 LMS511  | SICK  |          |       | Online  | ROS          |        | N/A |
biente interiores
|     |           |        | Lidar     | LMS151 |            |             |        |     |     |     |
| --- | --------- | ------ | --------- | ------ | ---------- | ----------- | ------ | --- | --- | --- |
|     | SLAM      | basado | en Hokuyo | UTM-   | Navegación |             | y ma-  |     |     |     |
|     | [20]      |        |           |        |            |             | Online | ROS |     | N/A |
|     | grafos    |        | 30LX-EA   |        | peo        | 3D autónomo |        |     |     |     |
|     |           |        |           |        | Navegación |             | en co- |     |     |     |
|     | [21] LeGo | LOAM   | LiDAR     | 3D     | rredores   | subterrá-   | Online | ROS |     | N/A |
neos
MiMap, Lio-
|     |                       |     |       |     | Mapeo | de espacios |        |     |     |          |
| --- | --------------------- | --- | ----- | --- | ----- | ----------- | ------ | --- | --- | -------- |
|     | [22] LOAMsimplificado |     | LiDAR | 3D  |       |             | Online | ROS |     | mapping, |
interiores
IN2LAAMA
Internacional
|     |             |         | LiDAR             | 2D, Cáma- | Mapeo      | de espacios |         |              |     |       |
| --- | ----------- | ------- | ----------------- | --------- | ---------- | ----------- | ------- | ------------ | --- | ----- |
|     | [23] ICP,   | PCA-ICP |                   |           |            |             | Offline | MATLAB       |     | N/A   |
|     |             |         | ra estereoscópica |           | exteriores |             |         |              |     |       |
|     |             |         |                   |           | Generación |             | de ma-  |              |     |       |
|     | [24] HMSeg, | Canny   | LiDAR             |           |            |             | Offline | No reportado |     | KITTY |
pas 3D estáticos
|     |     |     |     |     | Mapeo | 3D para | un  |     |     |     |
| --- | --- | --- | --- | --- | ----- | ------- | --- | --- | --- | --- |
Transformaciónpo-
|     | [25] |              | Hokuyo | UTM-30lx | robot | (Sin localiza- | Online | ROS |     | N/A |
| --- | ---- | ------------ | ------ | -------- | ----- | -------------- | ------ | --- | --- | --- |
|     | lar  | a cartesiana |        |          |       |                |        |     |     |     |
ción simultánea)

Tabla 2.2
Procesamiento
| Tipo Ref. | Algoritmos | Sensor | Aplicación |     |     | Software | Dataset |
| --------- | ---------- | ------ | ---------- | --- | --- | -------- | ------- |
(Off/On)
|      |                 | Hokuyo | UTM- Uso | estático del |         |           |     |
| ---- | --------------- | ------ | -------- | ------------ | ------- | --------- | --- |
| [26] | No especificado |        |          |              | Offline | C, MATLAB | N/A |
30LX sensor
Transformación
|      |       | Hokuyo | UTM- Mapeo | de estrucu- |         |               |       |
| ---- | ----- | ------ | ---------- | ----------- | ------- | ------------- | ----- |
| [27] | Afín, | Mínimo |            |             | Offline | UrgBerniPlus, | R N/A |
|      |       | 30LX   | tras       | a escala    |         |               |       |
cuadrado
|      |     |        | Caracterzación |       | de      |          |              |
| ---- | --- | ------ | -------------- | ----- | ------- | -------- | ------------ |
| [28] | N/A | Hokuyo | UST-20LX       |       | Offline | UrgBerni | software N/A |
|      |     |        | sensor         | LiDAR |         |          |              |
Internacional
|     | HectorSLAM, |     | Reconstrucción | 3D  |     |     |     |
| --- | ----------- | --- | -------------- | --- | --- | --- | --- |
Rplidar, Sweep
| [29] | Madgwick | algo- | usando | LiDAR 2D | Offline | ROS | N/A |
| ---- | -------- | ----- | ------ | -------- | ------- | --- | --- |
Scanse
|     | rithm |     | de    | bajo costo  |     |     |     |
| --- | ----- | --- | ----- | ----------- | --- | --- | --- |
|     |       |     | Mapeo | 3D con dro- |     |     |     |
[30] N/A ALS, TLS nes en sectores in- Offline Ofrecido por la empresa N/A
dustriales

2.2.1. Antecedentes nacionales
Es importante indagar inicialmente sobre los antecedentes locales. En Colombia el uso
de sensores LiDAR 3D es utilizado principalmente para aplicaciones de tipo SLAM en
vehículos de navegación autónoma. Si bien estos vehículos pueden generar mapas del
entornoescaneado,norequierendeunarecreacióncompletatridimensionaldelambiente
en el que se encuentran, por lo que la consulta bibliográfica que integrara este tipo de
sensores con la generación de mapas 3D fue de escasos éxitos.
No obstante, estos proyectos aportan herramientas de utilidad para nuestros propósitos.
Un ejemplo de ello se ve en [6]. Murcia y Rubio realizan una comparación de distintos
algoritmos de localización y mapeo simultáneos (SLAM por sus siglas en inglés) que
utilicen únicamente datos sensores LiDAR. Para realizar la evaluación se hizo uso de
la base de datos KITTI. Esta es una base de datos ampliamente adoptada por la
comunidad científica que posee información para la evaluación de algoritmos de visión
computarizada.
La selección de los algoritmos a valorar se hizo bajo criterios de compatibilidad con los
software ROS, Ubuntu y KITTY; y la existencia de documentación sobre el algoritmo.
Se compararon los algoritmos del estado del arte: A-LOAM, ISCLOAM, FLOAM y
LeGO-LOAM. Este trabajo muestra algunas de las herramientas que pueden ser uti-
lizadas para la evaluación de resultados de un algoritmo de visión y cuales son las
desventajas y fortalezas de algunos de estos. Si bien, nuestro proyecto no se centra en la
generación de mapas bidimensionales, sí requiere de la una estimación de la posición y
trayectoria del sensor LiDAR, para las cuales, estas técnicas pueden resultar de apoyo.
Otro de los trabajos antecedentes relacionado al mapeo tridimensional en Colombia es
la tesis de grado presentada por Quintero en [18]. Se plantea el objetivo de diseñar un
algoritmo SLAM para el reconocimiento del entorno de un robot móvil utilizando una
cámara estereoscópica.
En este documento se describe el procesado de las imágenes obtenidas a través del
sensor. Iniciando con la extracción de puntos característicos de las imágenes estereos-
cópicas para posteriormente calcular la profundidad de los puntos. El mapa 3D se crea
utilizando los puntos previamente calculados. El entorno de procesamiento de los datos
se hace en MATLAB, mientras que la comunicación con el robot se hace a través de
MELODIC ROS.
Como contra parte a Murcia y Rubio en [6], Quintero en este proyecto sí exporta
el mapeo 3D del entorno, sin embargo, no utiliza sensores de tipo LiDAR. Ambas
técnicas se han implementado con el fin dar capacidades de navegación a un robot
autónomo partiendo de algoritmos de SLAM. A continuación se describen proyectos de
investigación internacionales que se han orientado la generación de mapas 3D a partir
de datos de LiDAR a soluciones de otro ámbitos.
Otra de las aportaciones a nivel nacional se encuentra en [19]. Aquí, Murcial et all rela-
tan el proceso de construcción de una plataforma para el mapeo 3D de un sensor láser
16

rotativo Hokuyo URG-04LX-UG01 . Inicialmente, se ejecuta un proceso de calibración
usando un objeto conocido para obtener los parámetros temporales y geométricos del
sensor. La calidad de la plataforma fue validada a a través de una comparación con un
Kinect V2. Esta se midió en función del área de estimación de la resolución calculada
como el número de voxels en un metro cuadrado.
La plataforma rotativa fue controlado a través de ROS kinetic y los datos fueron obte-
nidos de igual forma a través de ROS. Los datos fueron procesados usando un algoritmo
desarrollado en Python, apoyándose en el ejecutable “txt2las” de la suite de herramien-
tas Rapidlasso, para el procesamiento de datos provenientes de sensores LiDAR.
2.2.2. Antecedentes internacionales
Losantecedentesaquímostradosfueronseleccionadosdetalformaquetuvieranafinidad
con los objetivos y expectativas del proyecto.
Otro acercamiento a la aplicabilidad de los sensores LiDAR en la materia de mapeo 3D,
puede hacerse a través del proyecto [13]. Aquí, Chen y Cho constatan la metodología y
resultados bajo los cuales se escanea un ambiente interior utilizando 2 sensores LiDAR
bidimensionales(SICKLidarLMS511,SICKLidarLMS151)colocadosortogonalmente.
Estainvestigaciónpresentarelevanciasignificativaparalosfinesdeestetrabajodebidoa
las herramientas detalladas en su documentación. En primer lugar, se utiliza el software
ROSparaelcontrolylacomunicacióndelossensores.Además,sehaceusodelalibrería
PCL (Point Cloud Library) para la visualización de las nubes de puntos. Este proyecto
emplea algoritmos que resultan útiles en la etapa del procesamiento de datos, como los
de tipo SLAM para el cálculo de la trayectoria del robot y el SLERP(spherical linear
interpolation) para la estimación de la rotación. Esta investigación también desarrolló
una herramienta para la visualización en tiempo real de las nubes de puntos.
La técnica propuesta por Chen y Cho permite generar nubes de puntos detalladas con
las ventajas de altas tasas de actualización, alta resolución y la visualización efectiva en
tiempo real. Sin embargo, presenta una alta dependencia de la estimación de la posición
horizontal y puede tener costos de implementación elevados. Entre las aplicaciones posi-
bles a esta tecnología se incluyen análisis geométrico, mantenimiento de infraestructura
y modelamiento de energía.
En [20], Schadler y otros proponen métodos para el mapeo 3D de ambientes a tiempo
real utilizando un sensor láser rotativo. Si bien, esta referencia es la menos reciente aquí
en listada, utiliza un sensor de funcionalidades similares al nuestro. El trabajo imple-
menta una solución tipo SLAM en la navegación autónoma de un robot en ambientes
interiores y exteriores.
Los datos de las nube de puntos se procesan con algoritmos de SLAM basado en gra-
fos y la representación del espacio se realiza mediante mapas de superficie (surfel) de
17

multiresolución. Los resultados muestran un error medio máximo de 3 y 7 centímetros
en los experimentos en interiores y exteriores respectivamente. Siendo este un resultado
satisfactorio.
También hay casos donde se busca integrar la tecnología de los sensores LiDAR en
mapeo 3D sobre aplicaciones de construcción e infraestructura. Esto se ve en [21].
Por un lado, en [21], Yang y otros diseñan un sistema de mapeo y localización de
infraestructura subterránea usando un robot basado en LiDAR 3D. Si bien este robot
combina datos multisensoriales para su propóstio de localización, realiza el mapeo del
espacio a través de los sensores LiDAR. El propósito del proyecto es la inspección de
corredores de tuberías subterráneos.
ElalgoritmodeSLAMparaelmapeoyposicionamientofueLeGoLOAM.Lasfunciones
de la capa de control del robot, tales como construcción del mapa, posicionamiento
y navegación son hechas bajo ROS. Debido a que esta implementación se realiza en
ambientes de difícil acceso, los datos de los distintos módulos de hardware se comunican
conuncomputadorHOST.Este,asuvez,secomunicaconunaterminalremotaatravés
de WIFI.
Ahora bien, una de las investigaciones del estado del arte en materia del mapeo 3D
con sensores LiDAR está en [22]. Aquí, se propone un marco de trabajo para realizar
cooperativamente las tareas de etiquetado semántico, mapeo y modelamiento 3D.
Las tareas se realizan iterativamente en tiempo real y afectan sobre el desarrollo de
otra tarea para refinar sus salidas. Aquí, se plantea entonces una ventaja del mapeo y
modelamiento a tiempo real, siempre que se tengan herramientas para el procesamiento
de los datos obtenidos. En este caso el etiquetado semántico se realiza a través de una
red neuronal entrenada.
El algoritmo para la etapa de mapeo parte de LOAM y realiza simplificaciones sobre
su implementación. La implementación se evaluó sobre varios Datasets. Si bien, se
plantea un método que mejora significativamente las características de la obtención
y procesamiento de datos, este tiene un alto costo de implementación en hardware y
software.
Una aproximación más cercana lo que se pretende en presente trabajo se presenta
en [23]. Aquí, se propone un método para fusionar nubes de puntos provenientes de
escenas exteriores de diferentes sensores para aumentar la calidad de los datos. Estos
datos provienen tanto de sensores LiDAR como de SfM.
Inicialmente es necesario alinear las nubes de puntos obtenidas del escaneo láser y de las
cámaras de visión estéreo. Para ello, se utilizan el método PCA (principal component
analysis) en conjunto con el algoritmo ICP para lograr registro automático de las nubes
de puntos. Una vez eliminado la diferencia referencial de los datos se procede a realizar
la extracción de puntos característicos. Para ello se usa el descriptor FPFH (Fast Fea-
ture Point Histogram). Finalmente se reconstruye la escena usando el algoritmo ICP
optimizado.
18

Para probar el método se hizo procesaron los datos en el software MATLAB en, evi-
denciando una mayor precisión en el registro de nubes de puntos comparado al uso de
sensores individuales.
En [24], Arora et al diseñan e implementan un trabajo de generación de mapas 3D
de datos obtenidos de LiDAR partiendo de la segmentación del suelo. Este trabajo
se centra en generar mapas estáticos eliminando los puntos que puedan pertenecer a
objetos dinámicos. Inicialmente se separan los puntos pertenecientes al suelo con el
algoritmo de segmentación HMSeg (Height-Map segmentation algorith), diseñado por
Aroraetal.Estealgoritmoasumeunaformadelsuelonoplana,sorteandoasíproblemas
causados por diferencias de elevación. Una vez separado el suelo los límites del mismo
se definen usando el algoritmo de detección de bordes Canny. Una ves segmentados los
datos estos se procesan en un entorno de mapeo 3D llamado OctoMap. Los resultados
se validan utilizando datos del dataset KITTY.
En [25], Villajos realiza un trabajo que contiene varios puntos en común con el aquí
presentado. Este proyecto tiene como objetivo proporcionar mapas tridimensionales
a un robot usando un sensor láser. El sensor que se utiliza es Hokuyo UTM-30lx.
La implementación realizada consiste en rotar el sensor láser bidimensional usando un
motor para obtener nubes de puntos de todo el espacio. En este proyecto se documentan
desde las especificaciones de Hardware del sensor hasta la implementación de software
y las librerías utilizadas para el mapeo.
Inicialmente, se describe la separación modular del proceso de mapeo en 3 nodos que
se comunican con un cliente. Los nodos cumplen las funciones de control del motor,
configuración el sensor y generación de nubes de puntos, respectivamente. El software
paralograrestaimplementaciónestáprogramadoenC++yestábasadoenlautilización
de ROS.
Villajos describe los algoritmosimplementados para control del motorrotativo mientras
se realiza el escaneo tridimensional. Las nubes de puntos se generan transformado los
datos entregados por el sensor a coordenadas cartesianas mediante transformaciones
polares. Vale la pena resaltar que este proyecto está enfocado en la obtención de nubes
las de puntos, sin embargo, la visualización de las mismas se presenta únicamente pa-
ra ilustrar los resultados. La nubes de puntos se muestran utilizando herramientas la
librería PLC de ROS.
El Proyecto de Cano [26] tiene como objetivo sincronizar un sensor láser Hokuyo UTM-
30lx con una plataforma rotativa controlada por un motor de paso, con el fin de desa-
rrollar un sistema capaz de mapear entornos en 3 dimensiones.
En este proyecto se realiza un acercamiento básico hacia la funcionalidad de un sis-
tema de mapeo tridimensional en un aplicativo de software. El documento detalla el
algoritmo para sincronizar y controlar los distintos elementos, así como una descrip-
ción la funcionalidad de cada uno. El software de comunicación con la plataforma y la
obtención de datos fue desarrollado en C, y los datos fueron procesados en MATLAB.
19

Este proyecto brinda una visión general de cómo se desarrolla un software de confi-
guración del sensor y procesamiento de datos. Además, se trabaja con un sensor Spin
Hokuyo, aportando bases sobre la forma de plantear los alcances o requerimientos del
sistema propuesto.
En [27] se lleva a cabo el mapeo de una estructura civil a escala usando un sensor
Hokuyo UTM 30LX. En este documento se describe el método para procesar los datos
obtenidos por el sensor. Además, se destaca la aplicación de un filtro de ruido para
mejorar la calidad de los datos y eliminar distorsiones geométricas.
El procesamiento de los datos se realizó en el entorno computacional R. Entre las
conclusiones del proyecto, se menciona la capacidad del sensor para recolectar datos de
superficie con un nivel de detalle aceptable sí como la posibilidad de combinar múltiples
nubes de puntos para mapear objetos complejos y detallados.
En [28] se realiza una caracterización detallada del sensor Hokuyo UST-20LX. Cooper
et all tienen 2 objetivos que resultan de especial relevancia para el desarrollo del pro-
yecto. El primero de ellos es describir una serie de pruebas que pueden realizarse para
caracterizar un sensor LiDAR desde la perspectiva del usuario. El segundo objetivo es
la caracterización del sensor en sí mismo.
Este artículo ofrece herramientas para caracterizar las capacidad de un sensor LiDAR,
concretamenteunodelaserieHokuyo.Estaspuedenresultarútilessobreelplanteamien-
to de los requerimientos funcionales del aplicativo, puesto que se exploran las fuentes
de error más comunes en la funcionalidad de estos sensores y cuales son los alcances de
esta tecnología. Además, se pueden considerar las recomendaciones de los autores para
obtener los mejores resultados en términos de calidad.
En el proyecto de Kang et all en [29], se desarrolla un framework para la construcción de
mapas 3D a través de 2 métodos: Mapeos en posiciones estáticas y mapeo en posiciones
incrementales. La idea del artículo es explorar la posibilidad de utilizar sensores de
bajo costo para la creación compleja en 3D. Una vez tomados los datos usando ambos
métodos, se procesan y se combinan en octomapas.
Este artículo resulta de interés ya que muestra los resultados y la fiabilidad de la
representación de datos en octomapas. También presenta la posibilidad de combinar
varias nubes de puntos obtenidas estáticamente para tener una mejor calidad de datos.
Mientras que, a su vez, muestra el flujo modular el trabajo en nodos del entorno de
ROS.
Una referencia comercial donde se utiliza la generación de mapas 3D a partir de sen-
sores láser se muestra en [30]. Drónica es una empresa española que presta servicios de
medición, digitalización e inspección a empresas e instituciones en los sectores de inge-
nieríacivil,industria,patrimonio,construcción,agriculturayaudiovisual.Estaempresa
utiliza tecnologías como el escaneo láser o la fotogrametría para ofrecer datos precisos
y fiables.
20

Estas referencias ofrecen componentes importantes para la segmentación eficiente del
flujo modular en la operación de la aplicación. Se destacan aspectos clave relacionados
con la adquisición de nubes de puntos, su registro y su representación en mapas tridi-
mensionales. Asimismo, se abordan y comparan distintos enfoques, incluyendo el uso
de algoritmos de registro y la evaluación de algoritmos previos.
Los antecedentes nacionales e internacionales revisados permiten concluir que, aunque
en Colombia existen esfuerzos puntuales en la aplicación de sensores LiDAR y tecnolo-
gías relacionadas al mapeo 3D, aún se evidencia un vacío significativo en la consolida-
ción de proyectos que articulen de manera directa estas tecnologías con la generación
completa de modelos tridimensionales del entorno. Los trabajos realizados se han en-
focado, en gran medida, en técnicas de localización y mapeo simultáneo (SLAM) para
navegación autónoma, empleando tanto sensores LiDAR como cámaras estereoscópicas.
Si bien no todos se centran en la construcción de nubes de puntos 3D a gran escala,
los aportes metodológicos en la estimación de posición, trayectoria y registro espacial
resultan fundamentales como base para nuevas investigaciones.
En contraste, a nivel internacional, la literatura muestra un avance más robusto. Exis-
ten desarrollos que abarcan desde la sincronización de múltiples sensores y el uso de
algoritmosderegistrocomoICPyPCA,hastalaintegracióndemetodologíasavanzadas
como el etiquetado semántico mediante redes neuronales y la representación eficiente
en octomapas. Además, se identifican aplicaciones en diversos ámbitos —desde la ins-
pección de infraestructuras subterráneas y la navegación autónoma de robots, hasta la
digitalización de espacios interiores y exteriores para propósitos industriales y patri-
moniales—, lo que evidencia la versatilidad y potencial de la tecnología LiDAR para
resolver problemas de gran escala.
En síntesis, el estado del arte muestra que el mapeo tridimensional con sensores LiDAR
se encuentra en un proceso de consolidación: mientras en Colombia aún se desarro-
llan aproximaciones exploratorias con alcance limitado, a nivel internacional ya se han
configurado marcos de trabajo robustos y aplicados a distintos sectores.
2.3. Marco teórico
En esta sección se describen los conceptos fundamentales que deben ser interiorizados
y sirven como base para el cumplimiento de los objetivos. Inicialmente se describe el
escaneo láser o LiDAR. Posteriormente se describe el tratamiento de los datos gene-
rados por el escaneo, es decir, las nubes de puntos. Finalmente se mencionan algunas
herramientas de especial utilidad para el desarrollo de los objetivos específicos, como la
librería PCL o el metodología RUP.
21

2.3.1. Escaneo láser 3D
Para describir el funcionamiento y las características principales del escaneo láser tri-
dimensional, se usará como base el trabajo de Wang et al en [8]. Aquí, se realiza una
revisión del estado del arte en técnicas para procesar nubes de puntos en aplicaciones
de construcción.
El escaneo láser 3D también es conocido como detección y medición de distancias por
luz (Light Detection and Ranging - LiDAR). El escaneo láser consiste en medir la dis-
tancia a un objetivo enviando un pulsos de luz y detectando las señales reflejadas por
el mismo. Acorde a Wang et al, existen 2 técnicas principales bajo las cuales se realiza
este proceso: tiempo de vuelo y desface. En la técnica de tiempo de vuelo se realiza
la medición sobre el tiempo de retardo t que tarda el pulso en retornar desde que fue
enviado. Debido a que la velocidad del láser es conocida, es posible deducir la distan-
cia al objeto. La ventaja que posee la técnica de tiempo de vuelo por sobre la técnica
de desface es un mayor rango de sensado. Por otro lado, la técnica de desface realiza
la medición emitiendo un pulso de amplitud modulada y midiendo el desface entre la
señal emitida y la reflejada. La información de la longitud de onda y el desface permite
inferir la distancia a la cuál está el objetivo. Sus ventajas son mayor precisión y mayor
velocidad de medición.
Ahora bien, en el trabajo de [8], también se clasifican los escáneres láser en 3 catego-
rías acorde a su campo de aplicación: Escáneres láser terrestres(TLS), Escáneres láser
aéreos (ALS) y Escáneres láser móviles (MLS). Estos se muestran respectivamente en
la figuras 2.1a, 2.1b y 2.1c.
Los TLS son los de mejor precisión de medición, por lo que son utilizados usualmente en
aplicaciones relacionadas a documentación, agrimensura, documentación y monitoreo
en avances de construcción. Por otro lado, los ALS son de alta movilidad y usualmente
se usan para capturar datos de nubes de puntos de ciudades con no muy alta precisión
[8]. El escaneo láser móvil es el de principal interés para esta conceptualización.
Según [8], Los datos de las nubes de puntos tridimensionales pueden ser obtenidos a tra-
vés de fuentes y técnicas diversas, dependiendo de la aplicación. Algunos de los métodos
dedicados a hacia el mapeo de un espacio de trabajo, son: escaneo láser, fotogrametría,
videogrametría, a través cámaras RGB-D o cámaras estéreo.
2.3.2. Registro de nubes de datos
Una vez obtenidas varias nubes de puntos con el escaneo, es necesario buscar una nube
de puntos unificada bajo el mismo sistema de referencia. Este proceso se conoce como
registro de datos. Acorde a Wang et all en [8], esta etapa está dividida en dos categorías:
Registro grueso y registro fino.
22

(a) Escáner láser terrestre - TLS (b) Escáner láser móvil - MLS
|     |     | (c) Escáner | láser aéreo       | - ALS |
| --- | --- | ----------- | ----------------- | ----- |
|     |     | Figura 2.1. | Tipos de sensores | láser |
El registro grueso ofrece una solución para alinear nubes de puntos usando una me-
todología si bien menos precisa, robusta. Esta etapa es necesaria para posteriormente
realizar un registro fino de los datos. Un método ampliamente utilizado para el registro
grueso es la extracción de puntos claves. Aquí, los puntos claves son detectados basados
| en un descriptor | [31]. |     |     |     |
| ---------------- | ----- | --- | --- | --- |
En el ámbito de las nubes de puntos, un descriptor es un elemento que ofrece in-
formación sobre los patrones geométricos de un conjunto de puntos. Los descriptores
son una herramienta de gran alcance en la optimización de registro, reconstrucción y
| reconocimiento | de las | nubes de puntos. |     |     |
| -------------- | ------ | ---------------- | --- | --- |
Cada nube de puntos genera un descriptor. Los descriptores son utilizados para la ex-
tracción de puntos característicos. De esta forma, 2 nubes de puntos son unidas encon-
trando la matriz de transformación de alineamento basándose en los puntos originales
característicos [8]. Un algoritmo comúnmente utilizado para el registro de puntos carac-
terísticos es 4-PCS. Este algoritmo computa un registro de puntos a un set de 4 puntos
coplanares, los cuales pueden ser extraídos a partir de puntos característicos, como se
| muestra en [32]. |     |     |     |     |
| ---------------- | --- | --- | --- | --- |
Como se había mencionado, una forma común de realizar el registro de puntos es com-
binar el ajuste grueso y el ajuste fino en toda la etapa de registro, como se ve en [32] y
23

[3]. La figura 2.2 muestra el proceso de registro de datos de una nube de puntos usando
descriptores.
Figura 2.2. Etapas de registro de nubes de puntos. Tomado de [3]
El algoritmo más utilizado para el registro fino de los datos es ICP: Iterative closest
point. Según escribe [33], este algoritmo calcula iterativamente las correspondencias de
ˆ ˆ ˆ ˆ
puntos de 2 sets de puntos contenidos en M (|M| = N ) y D (|D| = N ). al buscar
m d
minimizar la siguiente función de costos, mostrada en la ecuación 2.1:
(cid:88) Nm (cid:88) N d
E(R,t) = ω ||m −(Rd +t)||2 (2.1)
i,j i j
i=1 j=1
ˆ
ω tiene un valor de 1 si el i-ésimo punto de M describe el mismo punto en el espacio
i,j
ˆ
que D. Este algoritmo necesita seleccionar primero en cada iteración la correspondencia
entre puntos más cercanos para después calcular la transformación de la matriz de
rotación R y el vector de traslación t que minimicen las función de E(R,t).
En [33] se proponen varias formas de computar la transformación según los requeri-
mientos de cada aplicación. Así mismo, existen variantes del algoritmo ICP. Para un
buen resultado de ejecución, es importante que el valor inicial del algoritmo sea bueno
y las transformaciones no sean muy grandes, esto se consigue en la etapa de registro
grueso.
2.3.3. PFH
Ahora bien, es necesario describir el proceso que se realizará para lograr la combinación
de las diferentes nubes de puntos. Para ello, uno de los algoritmos más populares es el
algoritmo SAC-IA, descrito en [4]. Para ello, inicialmente se deben de considerar cuales
son los bases sobre las cuales este algortirmo ejecuta el regsitro.
El problema del registro de nubes de puntos rígidas, es decir, que no se deforman
entre distintos escaneos, consiste encontrar la transformación de rotación y traslación
que mejor se ajuste la nube transoformada la nube de destino. Para lograr esto, es
24

necesario tener un método computacional para estimar las características geométricas
de cada nube de puntos, para así, comprar estas características clave y encontrar la
trasnformación.
En este orden de ideas, el método Point Feature Histogram (Histograma de caracte-
rísticas de puntos) propone la extracción de las características usando la información
local de las superficies donde se encuentra cada punto. Por esta razón, se consideran
las normales de superficie de cada punto. El proceso se desarrolla como sigue:
Siendo P el conjunto de puntos de una nube de puntos.
1. Para un dado radio r, se seleccionan los puntos encerrados por la esfera de radio r
donde el centro es el punto P . Siendo P un punto de P. Este conjuntos se llaman
i i
k-vecinidad. Se consideran todos los de puntos posibles dentro de la k-vecinidad y
se calculan las normales de superficie de cada uno. La normal de superficie es un
vector normal a plano tangente que pasa por el punto donde es calculado, como
se muestra en 2.3:
Figura 2.3. Ejemplo de normales de superficie
2. Para capturar el relación entre las variaciones de la superficie, se toman en cuenta
todas las interacciones entre las direcciones de las normales estimadas. Para ello,
se consideran las diferencias entre pares de puntos, relacionando todos los puntos
de la k-vecindad con los demás contenidos en la misma, como se muestra en 2.4
Figura 2.4. Relación entre puntos pertenecientes a la k-vecinidad (Puntos azules).
25

Para computar la diferencia entre dos puntos p y p y sus normales n y n , se
|     |     |     | i   | j i j |
| --- | --- | --- | --- | ----- |
define un nuevo marco de coordenadas definidos por los parámetros mostrados en
| la ecuación | 2.2: |       |     |     |
| ----------- | ---- | ----- | --- | --- |
|             |      | u = n |     |     |
s
(p −p )
t s
|     |     | v = u× |     | (2.2) |
| --- | --- | ------ | --- | ----- |
||p −p ||
t s 2
|     |     | w = u×v |     |     |
| --- | --- | ------- | --- | --- |
usando el frame uvw, la diferencia entre los vectores vectores normales se expresa
| como se | muestra en | la ecuación 2.3: |     |     |
| ------- | ---------- | ---------------- | --- | --- |
|         |            | α = v ·n         |     |     |
t
(p −p )
t s
φ = u· (2.3)
||p −p ||
t s 2
|              |                | θ = arctan(w·n | u·n          | )    |
| ------------ | -------------- | -------------- | ------------ | ---- |
|              |                |                | t,           | t    |
| Las normales | caracterizadas | se muestran    | en la figura | 2.5. |
Figura 2.5. Caracterización de la distancia de dos normales de superficie
3. Finalmente, el trío de características se combinan en un histograma. Esto se hace
calculando rangos posibles para cada valor. Como estos son valores entre ángulos
de normales, por lo que es posible normalizar los rangos. Considerando que cada
rango se divide en b partes iguales, existirían entonces 3b posibles donde una trío
puede clasificarse. De esta forma, se crea un histograma de los valores obtenidos,
| Un ejemplo | se muestra | en 2.6. |     |     |
| ---------- | ---------- | ------- | --- | --- |
La extracción de estas características es una pieza clave para hallar la correspondencia
entre nubes de puntos. Sin embargo, el proceso de extracción de características a través
de FPH puede llevar un costo computacional muy alto, y, algunos puntos no aportan
nueva información por sobre otros, principalmente si ambos puntos son cercanos entre
sí y pertenecen a la misma superficie. Para reducir costos computacionales, se propo-
ne, entre otras técnicas, la persistencia de algunos puntos claves utilizando técnicas
estadísticas.
26

Figura 2.6. PFH alrededor de dos puntos diferentes
2.3.4. FPFH
FPFH - Fast Feature Point Histogram es una técnica optimizada el PFH. Que permite
que la complejidad computacional del algoritmo pase de O(n·k2) a O(n·k). Para lograr
esto, se define un proceso en que las relaciones entre puntos de un radio específico sean
solo entre el punto seleccionado p y sus k-vecinos p -Ya no entre los mismos k-vecinos-.
k
A este proceso se le llama SPFH. Posteriormente se calcula el SPFH de los k-vecninos
del punto p. Estos k-vecinos tiene un peso inversamente proporcional ala distancia
entre el punto objetivo p y el punto vecino p . Es decir, entre más alejado esté el k-
k
vecino, menos peso tiene sobre la estimación del FPFH. Los SPFH de los k-vecinos son
finalmente ponderados. Este proceso se resume en la ecuación 2.4.
k
1 (cid:88) 1
FPFH(p) = SPF(p)+ ·SPF(p ) (2.4)
k
k ω
k
i=1
El diagrama de un influencia de un punto p se muestra en la figura 2.7. Como se
k
puede apreciar, no se ahora ya no se consideran todas las conexiones entre los puntos
dentro del radio r, además, se consideran puntos que pueden estar potencialmente fuera
del radio. Si bien, este algoritmo presenta un menor costo computacional, sostiene
algunas diferencias respecto al algoritmo FPFH, sin embargo, se ha demostrado que se
sostiene una descriptor de características suficientes para lograr el registro de las nubes
de puntos.
2.3.5. SAC-IA
SAC-IA proviene de las siglas sample consensus initial alignment. Es decir, alineación
inicial por consenso de muestras. Este método utiliza la técnica descrita en la sección
anterior. De este modo, SAC-IA compara los descriptores de la nube de puntos fuente
27

|     |     | Figura | 2.7. | diagrama | de influencia | de un | punto p |     |
| --- | --- | ------ | ---- | -------- | ------------- | ----- | ------- | --- |
y objetivo para realizar la alineación. Este proceso suele denominarse alineación grue-
sa debido que realiza una aproximación inicial de dos nubes de puntos que pueden
| encontrarse | considerablemente |     |     | desalineadas. |     |     |     |     |
| ----------- | ----------------- | --- | --- | ------------- | --- | --- | --- | --- |
Ahora se explica el proceso de alineación según lo descrito en [4]. Considerando a la
nube fuente, la nube a ser transformada, P, y la nube objetivo, Q
1. Se selecciona una muestra S de puntos aleatorios dispersos de la nube P. Para
asegurarse que los puntos no generen una muestra errónea, estos deben estar
separados por una distancia mínima definida por el usuario. Esta es la distancia
| mínima | de  | correspondencia. |     |     |     |     |     |     |
| ------ | --- | ---------------- | --- | --- | --- | --- | --- | --- |
2. SecomparaelhistogramadecadapuntodeS contodosloshistogramasdelanube
Q. Para cada punto de S se genera una lista de de puntos de Q con histogramas
parecidos.Entonces,seseleccionaaleatoriamenteunpuntodeestalista,generando
parescorrespondientesdeS yQ.ComoS esunamuestradeP,entoncessonpares
| de  | P y Q, | es decir | (p ,q | ).  |     |     |     |     |
| --- | ------ | -------- | ----- | --- | --- | --- | --- | --- |
i i
3. Para el conjunto de pares se genera la transformación rígida que mejor sitúa los
| puntos | de  | q en los | puntos | p.  |     |     |     |     |
| ------ | --- | -------- | ------ | --- | --- | --- | --- | --- |
4. Se calcula el error entre la transformación y los pares de puntos correspondientes.
Para lograr esto, se utiliza la péridda de Huber. Como se muestra en la ecuación
2.5.
|     |     |     |        | (cid:26) |               |           | (cid:27) |       |
| --- | --- | --- | ------ | -------- | ------------- | --------- | -------- | ----- |
|     |     |     |        |          | 1e2,          | ||e ||    | ≤ t      |       |
|     |     |     |        |          |               | i         | e        |       |
|     |     |     | L (ei) | =        | 2 i           |           |          | (2.5) |
|     |     |     | h      |          | 1t (2||e ||−t | ), ||e || | > t      |       |
|     |     |     |        |          | e i           | e i       | e        |       |
2
siendoe elvectordeerrorentreelpuntofuentetransformadoysucorrespondencia
i
| objetivo | y   | t un | umbral | de tolreancia. |     |     |     |     |
| -------- | --- | ---- | ------ | -------------- | --- | --- | --- | --- |
e
Esta función permite que se combinen la sensibilidad del error cuadrático ante
los errores pequeños y la sensibilidad del error lineal ante errores grandes, que
| pueden | ser | producidos |     | por malas | alineaciones. |     |     |     |
| ------ | --- | ---------- | --- | --------- | ------------- | --- | --- | --- |
28

5. El error se indexa a la trasformación. Este proceso se repite hasta cumplir los
| criterios | de parada, como | la máxima | cantidad | de iteraciones. |     |
| --------- | --------------- | --------- | -------- | --------------- | --- |
6. Se selecciona la transformación con el menor error y se realiza un juste fino a la
misma optimizando el algoritmo de Levenberg-Marquardt sobre el error.
La figura 2.8 tomada de [4] muestran dos nubes de puntos antes y después de ser
| alineadas usando | SAC-IA. |     |     |     |     |
| ---------------- | ------- | --- | --- | --- | --- |
Figura 2.8. diagrama de influencia de un punto p. Tomada de tomada de [4].
2.3.6. ICP
El artículo original que trata Iterative Closest Point está consolidado en [34]. Aquí
se consolida un método de propósito general para registrar formas tridimensionales,
incluídas formas y superficies. ICP consiste en general de 4 pasos.
Considerando a la nube fuente, la nube a ser transformada, P, y la nube objetivo, Q:
| Cada punto | de P se asocia | con su | punto más | cercano en Q. |     |
| ---------- | -------------- | ------ | --------- | ------------- | --- |
se estiman la rotación y traslación de los puntos de la nube P que minimicen la
distancia entre los puntos asociados usando la técnia de minimización del erro
| cuadrático | medio (RMS). | Esta se | define en | la ecuación 2.6. |     |
| ---------- | ------------ | ------- | --------- | ---------------- | --- |
N
1 (cid:88)
|     |     | e = | ||q −Rp | −t−||2 | (2.6) |
| --- | --- | --- | ------- | ------ | ----- |
|     |     |     | i       | i      |       |
N
i=1
t−
Donde R es la rotación, la traslación, N la cantidad de puntos, y p y q puntos
i i
| pertenencientes | a las nubes        | P y Q | respectivamente. |     |     |
| --------------- | ------------------ | ----- | ---------------- | --- | --- |
| se efectua      | la transformación. |       |                  |     |     |
| Se itera        | el proceso.        |       |                  |     |     |
29

Se han propuesto múltiples variantes de ICP, entre ellas, en [35], Zhang propone un
algoritmo basado en árboles k-dimensionales que mejoran la eficiencia del algoritmo,
| acelerando | el proceso | de búsqueda | de los puntos | más cercanos. |     |     |
| ---------- | ---------- | ----------- | ------------- | ------------- | --- | --- |
Debido a la naturaleza del ICP, se suele utilizar este algoritmo como un método de
registro fino, mejorando los resultados de un previo registro grueso.
| 2.3.7. | Método | MLS |     |     |     |     |
| ------ | ------ | --- | --- | --- | --- | --- |
El método MLS, Moving Least Squares -método de mínimos cuadrados móviles- [36]
es una técnica de regresión lineal ponderada empleada para aproximar una función
polinomial continua a partir de un conjunto discreto de puntos. Para cada punto del
dominio, se ajusta un polinomio local utilizando pesos que dependen de la distancia a
dicho punto (comúnmente distribuciones Gaussianas), minimizando el error cuadrático
entre la función y los puntos vecinos. Esto permite obtener posiciones suavizadas y
reducir el ruido inherente a las mediciones, como se muestra en la figura 2.9.
MLS es ampliamente utilizado en la reconstrucción de superficies y en el registro de nu-
bes de puntos, dado que genera representaciones suaves y robustas incluso en presencia
de datos ruidosos o distribuidos de manera irregular. En bibliotecas de procesamiento
geométrico como Point Cloud Library (PCL), escrita en C++, el MLS constituye una
herramienta para la reconstrucción de mallas y la posprocesamiento de datos antes de
aplicar algoritmos de alineación. Esto debido a que el algoritmo puede suavizar sobre
datos ruidosos o resultados de alineación imprecisos, por ejemplo, en bordes desalinea-
dos o superficies irregulares. La ecuación 2.7 describe el problema de minimización del
error ponderado:
|     |     | (cid:40) |     |     | (cid:41) |     |
| --- | --- | -------- | --- | --- | -------- | --- |
N
(cid:88)
|     |     | m´ın | [f(x )−p(x | )]2w(x,x | )   | (2.7) |
| --- | --- | ---- | ---------- | -------- | --- | ----- |
|     |     |      | i          | i        | i   |       |
a
i=1
Para encontrar los coeficientes a del polinomio p(x ) se debe resolver el sistema de
i
ecuaciones de manera matricial de la ecuación 2.8 que se expresa en 2.9 con E(a) como
la suma de los errores y a el vector de coeficientes de la matriz P(x ) que representa a
i
| los polinomios | generados. |      |                    |            |            |       |
| -------------- | ---------- | ---- | ------------------ | ---------- | ---------- | ----- |
|                |            |      |                   |            |           |       |
|                |            |      |  (cid:88) (cid:2) |            | (cid:3)2  |       |
|                |            | m´ın | f(x )−P(x          | )(cid:62)a | ·W         | (2.8) |
i i
a
|     |     |     |    |     |    |     |
| --- | --- | --- | --- | --- | --- | --- |
i∈I(x)
|     |     | E(a) = (f−P(x | )(cid:62)a)(cid:62) | ·W ·(f−P(x | )(cid:62)a) | (2.9) |
| --- | --- | ------------- | ------------------- | ---------- | ----------- | ----- |
|     |     |               | i                   |            | i           |       |
30

Figura 2.9. Ejemplo de una aproximación suave obtenida por el método de MLS
A continuación se busca el error mínimo derivando parcialmente con respecto a a y
despejándola.Posteriormenteseevalúaelpuntoquesequiereacomodarconelpolinomio
| obtenido, | como se muestra | en la ecuación | 2.10. |     |     |
| --------- | --------------- | -------------- | ----- | --- | --- |
∂E
)(cid:62)a)
|        |              | = −2P(x  | )W(f−P(x              | = 0 |        |
| ------ | ------------ | -------- | --------------------- | --- | ------ |
|        |              | ∂a       | i                     | i   | (2.10) |
|        |              | a = (P(x | )WP(x )(cid:62))−1P(x | )Wf |        |
|        |              |          | i i                   | i   |        |
| 2.3.8. | Segmentación |          |                       |     |        |
Para reconstruir bien sea un objeto o una escena tridimensional a partir de los datos de
una nube de puntos es necesario agrupar puntos cercanos con características similares
en regiones homogéneas. Si 2 puntos pertenecen a la misma superficie se les asigna la
misma etiqueta. Así, es posible realizar la segmentación de los datos de una escena. Los
métodos de segmentación y reconstrucción de datos del estado del arte fueron revisados
por Wang en [8] et al y Nguyen y Le en [37]. Estas revisiones bibliográficas permiten
realizar una aproximación conceptual y metodológica hacia la reconstrucción de una
| escena | exterior tridimensional | a partir | de datos | de LiDAR. |     |
| ------ | ----------------------- | -------- | -------- | --------- | --- |
Ambas revisiones bibliográficas coinciden en clasificar los métodos de segmentación
en 5 clases: Basados en atributos, basados en borde, basados en región, basados en
modeloybasadosengrafos.Wangetalmencionanadicionalmenteunacategoríahíbrida
31

que permite combinar 2 o más técnicas de segmentación. A continuación se procede a
describir brevemente cada técnica y algunas de sus ventajas y desventajas.
Métodos basado en Atributos. Este conjunto de técnicas permite segmentar
datos usando algoritmos de agrupamiento basados en ciertas características de los
datos.Primerodebendecomputarselosatributosdelosdatosparaposteriormente
agruparlos. Los atributos usualmente utilizados son características radiométricas
y geométricas. Los resultados de estas técnicas presentan flexibilidad y precisión.
Sinembargo,estosmétodostienenunaaltadependenciaalacomputacióncorrecta
de las características y pueden tener un alto tiempo de procesamiento en nubes
con atributos multidimensionales.
Métodos basados en límites. Esta técnica se basa en detectar los límites de los
objetos en las nubes de puntos para obtener regiones segmentadas. El principio
básico consiste en localizar aquellos puntos que tengan un cambio rápido en su
intensidad para localizar los límites de los objetos; posteriormente se agrupan los
puntos dentro de los mismos. En esta técnica se usan a los recursos de normales,
gradientes, curvaturas principales y derivadas de orden superior [8].
Los métodos de segmentación basados en límites permiten un proceso rápido de
segmentación, sin embargo, su precisión es muy susceptible al ruido o a nubes de
puntos no uniformes.
Métodos basados en Región. Los métodos basados en región usualmente son
iterativos. Parten escogiendo puntos semilla e iterando sobre puntos vecino para
agrupar aquellos con características similares y diferenciar los que no en otras
regiones, así, cada región crece en cada ciclo. Este tipo de métodos son superiores
más preciosos que los borde en presencia de ruido, sin embargo, tiene problemas
determinando los límites de las regiones.
Métodos basado en modelos.Enestatécnicasecomparanlosdatosconformas
geométricasprimitivas(conos,cilindros,esferas)paraagruparlospuntos.Aquellos
puntos con una descripción matemática igual quedan agrupados en el mismo
segmento.Los2métodosdesegmentaciónmásutilizadosenestaáreasonRandom
Sample Consensus(RANSAC) y la transformada de Hough.
Métodos basados en grafos. La segmentación basada en grafos trata una nube
de puntos como un grafo. En este modelo, cada vértice del grafo corresponde
a un punto y las aristas del grafo conectan puntos vecinos. Esta metodología
es ampliamente adoptada en robótica debido a su eficiencia. Estos métodos son
capaces de segmentar escenas con densidad de puntos no uniformes o ruidosos,
sin embargo, difícilmente pueden implementarse en tiempo real.
En contraste, los métodos de segmentación semántica incorporan contexto y relaciones
espaciales además de atributos geométricos. Un ejemplo representativo es el propuesto
por Hu et al. [38], donde la nube de puntos se divide en parches adaptativos que se
32

organizan en clústeres y, mediante aprendizaje supervisado y multiescala, asigna eti-
quetas semánticas a cada punto, logrando segmentaciones coherentes incluso en escenas
| complejas, | como se | ve en la figura | 2.10)           |             |           |
| ---------- | ------- | --------------- | --------------- | ----------- | --------- |
|            | Figura  | 2.10. Técnicas  | de segmentación | sobre nubes | de puntos |
| 2.3.9.     | ROS     |                 |                 |             |           |
Para lograr la implementación del mapa y el procesamiento de datos, es posible utilizar
algunas herramientas para el control, adquisición, procesamiento y visualización de
datos. A continuación se muestran los elementos de software que podrían traer mayor
| utilidad | al cumplimiento | de los | objetivos. |     |     |
| -------- | --------------- | ------ | ---------- | --- | --- |
ROS proviene de las siglas de Robot Operating System [39]. Este es un conjunto de
librerías de software y herramientas para construir aplicaciones en robótica. Esta pla-
taforma de desarrollo es de código abierto y ofrece un entorno estándar de desarrollo
soportado en varios sistemas operativos como Windows, MacOs y Linux.
Algunas herramientas en ROS que vale la pena destacar para nuestro propósito son
el paquete spin_hokuyo y el aplicativo rivz. El paquete spin_hokuyo permite la
generación de un mapa tridimensional a partir de un sensor Hokuyo 2D, del cual se
dispone para la implementación. La visualización del mapa se realiza a través de rviz,
un entorno de visualización 3D creado por Dave Hershberger y otros.
En ROS la comunicación entre los diferentes nodos del sistema se basa principalmente
en tres mecanismos:
Tópicos (topics): Son canales de comunicación publicador–suscriptor. Un nodo puede
publicar datos en un tópico, mientras que otros nodos pueden suscribirse para recibirlos
en tiempo real. Esto es ideal para flujos continuos de información, como la transmisión
| de datos | de sensores. |     |     |     |     |
| -------- | ------------ | --- | --- | --- | --- |
Servicios (services): Funcionan bajo un esquema de petición–respuesta. Un nodo
puede solicitar a otro que ejecute una operación concreta y esperar una respuesta. Se
utilizan cuando se necesita una interacción puntual, como pedirle a un robot que tome
| una lectura | o guardar | un registro | en base | de datos. |     |
| ----------- | --------- | ----------- | ------- | --------- | --- |
33

Acciones (actions): Extienden el concepto de los servicios, pero están pensadas para
tareas que toman tiempo en completarse (por ejemplo, mover un brazo robótico a
una posición). Permiten enviar una meta, recibir retroalimentación sobre el progreso y
| obtener | el resultado | final cuando | la acción concluye. |     |     |
| ------- | ------------ | ------------ | ------------------- | --- | --- |
| 2.3.10. | PCL          |              |                     |     |     |
PCL proviene de las siglas Point Cloud Library, es decir, librería de nubes de puntos.
Es una librería moderna de C++ para el procesamiento de nubes de puntos [4]. Aquí, se
comprenden numerosos algoritmos del estado del arte, las cuales, a su vez, son librerías
más pequeñas que pueden ser compiladas individualmente. En [5] se menciona que una
forma de concebir la librería es como un grafo, como se muestra en 2.11.
|     | Figura | 2.11. Grafo | de librerías | de PCl. Tomado | de [5] |
| --- | ------ | ----------- | ------------ | -------------- | ------ |
Esta librería también está disponible en la plataforma ROS y puede proveer una herra-
mienta útil para el desarrollo de este proyecto, debido a su basto conjunto de funciona-
lidades. Es posible notar que usando PCL se pueden implementar métodos de registro
| de datos, | segmentación | y visualización. |     |     |     |
| --------- | ------------ | ---------------- | --- | --- | --- |
| 2.3.11.   | RUP          |                  |     |     |     |
Las siglas RUP provienen de Rational Unified Process [40], esta es una metodo logía
de desarrollo de software iterativa. Algunas de las características esenciales de la meto-
dología RUP son que está dirigida a casos de uso real, está centrada en la arquitectura
y es incremental.
En la metodología ya se establecen las plantillas base y ejemplos para las fases de
desarrollo del software. RUP comprende además los componentes de desarrollo del
proyecto, tal como la documentación, modelos o manuales. Las fases de desarrollo se
muestran en la figura 2.12. El eje horizontal representa el tiempo de desarrollo, el eje
vertical representa el aspecto estático del proceso: cómo se describe en términos de
| actividades, | artefactos, | trabajadores | y flujos | de trabajo. |     |
| ------------ | ----------- | ------------ | -------- | ----------- | --- |
34

Figura 2.12. Estructura RUP
2.3.12. Observaciones finales
EnColombiayenLatinoaméricael mapeotridimensionaldeespaciosmediantesensores
LiDAR no ha sido un campo altamente estudiado en los últimos años. Comparado con
la cantidad de material bibliográfico de zonas de como China y Estados Unidos, el
desarrollo de herramientas adaptables a múltiples entornos en Colombia puede resultar
inovador en ámbitos variados..
Se revisaron antecedentes que emplean diversas herramientas de hardware como sen-
sores LiDAR, IMU y Cámaras de visión, así como métodos de reconstrucción tanto
offline como online (SLAM, LOAM). Así mismo, se tomaron en cuenta las limitaciones
asociadas a costo computacional de varias técnicas. Considerando el uso de uno único
sensor LiDAR, se llegó a la conclusión de que es mejor aplicar técnicas de mapeo offline
que utilicen únicamente información geométrica de las nubes de puntos para lograr el
registro. Entre estas, la técnica de registro SAC-IA, explicada en la sección anterior
resulta ideal para el tipo de implementación que se quiere conseguir.
El análisis de los antecedentes revisados evidencia que, en el ámbito nacional, los desa-
rrollos relacionados con el mapeo tridimensional mediante sensores LiDAR se han en-
focado principalmente en la implementación de algoritmos de localización y mapeo
simultáneo (SLAM) orientados a la navegación autónoma, más que en la generación de
modelos tridimensionales completos del entorno. Predomina el uso de sensores LiDAR
2D acoplados a plataformas móviles o rotativas, lo cual constituye una solución viable
en términos de costo, pero que exige procesos adicionales de calibración y registro para
obtener resultados tridimensionales confiables. Asimismo, el software de código abier-
to, particularmente ROS y PCL, se consolida como la base tecnológica más utilizada,
favoreciendo la modularidad y la integración de componentes.
En el contexto internacional, los trabajos muestran un mayor nivel de madurez tecno-
35

lógica, caracterizado por la integración de múltiples sensores (LiDAR, cámaras este-
reoscópicas, IMU), la utilización de algoritmos robustos de registro como ICP, PCA o
SAC-IA, y la incorporación de técnicas avanzadas de segmentación semántica mediante
aprendizaje automático. Destaca, además, una tendencia hacia soluciones capaces de
operar en tiempo real, lo que demanda una optimización tanto del hardware como del
software empleado.
La comparación entre ambos contextos revela vacíos importantes en la literatura lo-
cal, tales como la ausencia de sistemas integrales que combinen adquisición, registro y
reconstrucción 3D de forma eficiente, así como la limitada adopción de metodologías
orientadas a la caracterización precisa de sensores y al procesamiento online. En con-
secuencia, se concluye que el desarrollo de este proyecto representa una oportunidad
para avanzar hacia un marco de trabajo más sólido y completo, integrando técnicas de
registro y optimización probadas a nivel internacional y adaptándolas a las necesidades
y recursos disponibles en el contexto nacional.
36

|     | 3.  | DESARROLLO |     |     | DEL | APLICATIVO | 3D  |
| --- | --- | ---------- | --- | --- | --- | ---------- | --- |
MAPPER
Contenido
| 3.1   | Diseño         | del aplicativo   |             |             |              | 37  |     |
| ----- | -------------- | ---------------- | ----------- | ----------- | ------------ | --- | --- |
| 3.1.1 | Diagrama       | conceptual       |             |             |              | 37  |     |
| 3.1.2 | Requerimientos |                  | funcionales |             |              | 39  |     |
| 3.1.3 | Requerimientos |                  | no          | funcionales |              | 40  |     |
| 3.1.4 | Diagrama       | Relacional       |             | de la base  | de datos     | 41  |     |
| 3.1.5 | Hardware       | a                | utilizar    |             |              | 41  |     |
| 3.1.7 | Esbozo         | de la            | GUI         |             |              | 44  |     |
| 3.2   | Diseño         | del aplicativo   |             |             |              | 46  |     |
| 3.2.1 | Módulo         | de Información   |             | General     | de la Sesión | 46  |     |
| 3.2.2 | Módulo         | de adquisición   |             | de datos    |              | 48  |     |
| 3.2.3 | Módulo         | de procesamiento |             | de datos    |              | 52  |     |
| 3.2.4 | Módulo         | de presentación  |             | de datos    |              | 58  |     |
| 3.3   | Conclusiones   |                  |             |             |              | 60  |     |
En este capítulo se relata el proceso de diseño e implementación de los módulos que
componen el aplicativo de mapeo tridimensional. La metodología de diseño está en-
marcada bajo el proceso unificado racional, explicado en la sección 2.3.11. En la etapa
de diseño se instauran los requerimientos funcionales que modelan la aplicación y se
| exponen | los | modelos | conceptuales | del | software. |     |     |
| ------- | --- | ------- | ------------ | --- | --------- | --- | --- |
Posteriormente se narra la etapa de implementación de los módulos de información
general, adquisición, procesamiento y presentación de datos. Aquí, se explica el proceso
para la ejecución de los algoritmos y el manejo de herramientas de software planteados
en el marco teórico. A través de este capítulo se explica la implementación de aplicativo
mientras se muestra un caso de uso real de la misma, planteando una guía breve de
funcionamineto.
| 3.1. | Diseño | del | aplicativo |     |     |     |     |
| ---- | ------ | --- | ---------- | --- | --- | --- | --- |
Basándose en la referencias anteriores para fijar los alcances de la plataforma, es po-
sible formular el diseño del aplicativo. A continuación se muestran los requerimientos
funcionales, diagrama conceptual, casos de uso real y el esbozo de la interfaz gráfica de
| usuario | del aplicativo. |     |     |             |     |     |     |
| ------- | --------------- | --- | --- | ----------- | --- | --- | --- |
| 3.1.1.  | Requerimientos  |     |     | funcionales |     |     |     |
Los requerimientos funcionales definen las acciones que el aplicativo debe realizar para
cumplir sus objetivos, como el ingreso de datos, la configuración de parámetros, la
adquisición y registro de nubes de puntos, así como su almacenamiento y visualización.
37

Tabla 3.1. Requerimientos funcionales de la aplicación.
Universidad del Valle Rev.:
–3D map generator– 002
Título:
ESPECIFICACIÓN DE REQUERIMIENTOS Documento: Página:
FUNCIONALES ERF-001 1 de 1
REVISIÓN HISTÓRICA
Rev. Descripción del cambio Autor Fecha
001 Construcción del documento Juan Pablo Orozco 20 -Nov-2023
002 Correcciones Eval B. Bacca
003 Revisión
Ref Descripción Categoría
Elaplicativopermitiráelingresodedatosdelentornoescaneadoydel
usuario. Estos son: Nombre de usuario, Número de Teléfono, Email,
1.0 Datos
País, Ciudad, Dirección, Condiciones climáticas, Lugar, Tipo de lu-
gar.
Elaplicativopermitiráingresarlaconfiguracióndelosparámetrosde
2.0 Configuración
operación. del sensor antes del escaneo.
El aplicativo indicará la conexión exitosa del dispositivo host con el
3.0 Configuración
sensor Hokuyo UTM 30LX.
El aplicativo permititrá indicar el inicio y la parada del escaneo con-
4.0 tinuo del entorno efectuado por el sensor LiDAR. Al iniciar se co- Adquisición
menzará a mostrar cada escaneo actual.
El aplicativo almacenará el resultado de cada escaneo individual en
5.0 Adquisición
una base de datos relacional.
El aplicativo permitirá especificar los parámetros del algoritmo para
el registro de las nubes de puntos. Estos son: Distancia mínima de
6.0 Registro
muestreo, distancia máxima de correspondencia y cantidad de itera-
ciones.
El aplicativo combinará las nubes de puntos almacenadas en la Base
7.0 deDatosdecadaescaneoindividualatravésdelalgoritmoderegistro Registro
SAC-IA.
El aplicativo almacenará toda la información en una base de datos
8.0 Almacenamiento
relacional.
El aplicativo permitirá visualizar las nubes de puntos registradas a
9.0 través de un mapa 3D interactivo generado con base en un método Visualización
de reconstrucción de superficie.
38

| 3.1.2. | Requerimientos |     |     | no funcionales |     |     |     |     |     |     |     |
| ------ | -------------- | --- | --- | -------------- | --- | --- | --- | --- | --- | --- | --- |
Los requerimientos no funcionales establecen las condiciones técnicas de software y
hardware necesarias para que el aplicativo funcione de forma adecuada, garantizando
su correcta instalación, operación y compatibilidad con los equipos y entornos definidos.
|     |     | Tabla | 3.2. Requerimientos |             |     | no         | funcionales |     | de  | la aplicación. |       |
| --- | --- | ----- | ------------------- | ----------- | --- | ---------- | ----------- | --- | --- | -------------- | ----- |
|     |     |       |                     | Universidad |     | del        | Valle       |     |     |                | Rev.: |
|     |     |       |                     | –3D         | map | generator– |             |     |     |                | 002   |
Título:
| ESPECIFICACIÓN |             |     | DE          | REQUERIMIENTOS |     |     |           |     | Documento: |     | Página: |
| -------------- | ----------- | --- | ----------- | -------------- | --- | --- | --------- | --- | ---------- | --- | ------- |
|                |             | NO  | FUNCIONALES |                |     |     |           |     | ERF-001    |     | 1 de 1  |
|                |             |     |             | REVISIÓN       |     |     | HISTÓRICA |     |            |     |         |
| Rev.           | Descripción |     | del cambio  |                |     |     |           |     | Autor      |     | Fecha   |
001 Construcción del documento Juan Pablo Orozco 20 -Nov-2023
| 002 | Correcciones |     |     |     |     |     |     |     | Eval B. | Bacca |     |
| --- | ------------ | --- | --- | --- | --- | --- | --- | --- | ------- | ----- | --- |
003 Revisión
| Ref |               |           |         |               | Descripción |       |          |     |            |         | Categoría |
| --- | ------------- | --------- | ------- | ------------- | ----------- | ----- | -------- | --- | ---------- | ------- | --------- |
|     | El aplicativo |           | debe    | estar alojado |             | en un | portátil | con | la versión | de sis- |           |
| 1.0 |               |           |         |               |             |       |          |     |            |         | Software  |
|     | tema          | operativo | Ubunutu |               | 20.04.      |       |          |     |            |         |           |
Elcomputadorportátildebetenerinstaladaslasaplicacionesdecon-
| 2.0 |           |        |     |        |          |          |     |     |     |     | Software |
| --- | --------- | ------ | --- | ------ | -------- | -------- | --- | --- | --- | --- | -------- |
|     | tenedores | Docker |     | Engine | y Docker | Compose. |     |     |     |     |          |
ElcomputadorportátildebetenerelSoftwareROSNoeticinstalado.
| 3.0 |     |            |          |     |            |           |     |            |     |           | Software |
| --- | --- | ---------- | -------- | --- | ---------- | --------- | --- | ---------- | --- | --------- | -------- |
|     | El  | computador | portátil |     | debe tener | instalada |     | la versión |     | mínima de |          |
4.0 Python 3.8. Se utilizarán las librerías PyQT5, Numpy, PCL, Sqlal- Software
chemy
|     | El      | computador | portátil  |           | debe tener | instalado |              | el software  |              | de gestión |          |
| --- | ------- | ---------- | --------- | --------- | ---------- | --------- | ------------ | ------------ | ------------ | ---------- | -------- |
| 5.0 |         |            |           |           |            |           |              |              |              |            | Software |
|     | bases   | de datos   | MySQL.    |           |            |           |              |              |              |            |          |
|     | Se      | utilizará  | un sensor | laser     | Hokuyo     |           | UTM-30-LX.   |              | Sin embargo, | es         |          |
| 6.0 |         |            |           |           |            |           |              |              |              |            | Hardware |
|     | posible | usar       | otro      | sensor 2D | Hokuyo     | que       | se comunique |              | vía          | serial.    |          |
|     | Se      | utilizará  | un motor  | Dynamixel |            | MX-28.    |              | Sin emabrgo, |              | es posible |          |
7.0 usar otro sensor Dynamixel que pueda ser manejado por los driver Hardware
|     | cargados     | en    | la el | paquete | de ROS          | Dynamixel |     | Motors.  |            |     |          |
| --- | ------------ | ----- | ----- | ------- | --------------- | --------- | --- | -------- | ---------- | --- | -------- |
|     | Se utilizará |       | como  | fuentes | de alimentación |           | dos | baterías | portátiles | con |          |
| 8.0 |              |       |       |         |                 |           |     |          |            |     | Hardware |
|     | salidas      | de 5V | y 12V |         |                 |           |     |          |            |     |          |
39

3.1.3. Diagrama conceptual
EnlaFigura3.1sepresentaeldiagramaconceptualdelsistemapropuesto.Esteesquema
permite identificar de manera clara los elementos, tanto físicos como abstractos, que
intervienen en el proceso de generación y administración de mapas tridimensionales
a partir de nubes de puntos. La representación gráfica facilita comprender cómo se
articulan los distintos componentes —desde el entorno real y el sensor de captura, hasta
el aplicativo y la base de datos— dentro del flujo general de operación del sistema.
Elaplicativoeselcomponenteprincipalquemedialainteracciónentreelactoryelresto
de los elementos del sistema. A través de él, el actor puede operar el proceso de captura
con el Spin Hokuyo, controlar el escaneo del entorno y gestionar la generación de nubes
de puntos. Estas nubes son posteriormente almacenadas, registradas y combinadas en
el propio aplicativo, lo que permite obtener una nube de puntos integrada.
Adicionalmente, el aplicativo se encarga de generar el mapa 3D, producto final del
sistema, y de interactuar con la base de datos para realizar operaciones de lectura y
escritura, garantizando la persistencia de los datos.
Figura 3.1. Diagrama conceptual del aplicativo
40

| 3.1.4. | Diagrama |     | relacional | de  | la bases | de datos |     |
| ------ | -------- | --- | ---------- | --- | -------- | -------- | --- |
Aquí se describen cuales son las tablas del modelo relacional para la persistencia com-
pleta de los datos. La idea es guardar tanto los datos relacionados de la sesión como
los datos propios de los escaneos. Esto con la finalidad de facilitar una migración de
datos y tener una fuente de información centralizada y modular. Las tablas del modelo
| se muestran | en  | la figura |     | 3.2. |     |     |     |
| ----------- | --- | --------- | --- | ---- | --- | --- | --- |
La tabla SESIONES contiene toda la información relacionada a la persistencia de los
datos de cada sesión. A esta tabla pertenecen todos los parámetros de las fases de
adquisición y procesamiento de datos. De esta forma, el usuario puede relacionar la
operación con los datos de contexto ofrecidos. Estos datos pueden ser configurados y
recuperados.
Las tablas CIUDADES y DEPARTAMENTOS se relacionan a la Tabla Sesión para
| tener información |     | geográfica |     | de la | misma. |     |     |
| ----------------- | --- | ---------- | --- | ----- | ------ | --- | --- |
Las tabla DATOS_ESCANEADOS contienen los archivos binarios de cada nube de
| puntos | generada | durante |     | la fase del | escaneo. |     |     |
| ------ | -------- | ------- | --- | ----------- | -------- | --- | --- |
Las tabla DATOS_REGISTRADOS contienen el archivo binario de la nube de puntos
| registrada | obtenida |     | de cada    | escaneo | individual. |     |     |
| ---------- | -------- | --- | ---------- | ------- | ----------- | --- | --- |
| 3.1.5.     | Hardware |     | a utilizar |         |             |     |     |
En esta subsección se describe el Hardware a utilizar para el proceso del escaneo de
nubes de puntos. Se hace uso de una plataforma diseñada para combinar el escaneo
bidimensional del sensor y la rotación del motor. Generando así un escaneo tridimen-
sional delimitado por rango de operación del sensor. Como se expone en [41], existe un
| paquete | de ROS | desarrollado |     | para | aprovechar | esta integración. |     |
| ------- | ------ | ------------ | --- | ---- | ---------- | ----------------- | --- |
La plataforma está montada sobre un soporte de acrílico que sostiene el controlador y
el controlador del motor, las baterías y el reductor del voltaje. Para rotar el sensor se
hace uso de una estructura impresa en 3D diseñada a la medida que se acopla con la
| unión | del motor | Dynamixel, |     | como | se muestra | en la figura | 3.3. |
| ----- | --------- | ---------- | --- | ---- | ---------- | ------------ | ---- |
Se describen en detalle cada una de las piezas de Hardware a Utilizar:
1. Sensor Laser Hokuyo UTM 30 - LX: Este es un sensor láser que genera un
escaneo bidimensional con un ángulo de escaneo de 270◦, una resolución angular
de 0.25◦ y una velocidad de escaneo de 25 ms. Tiene un rango máximo de 30
metros. El sensor Se comunica con el dispositivo Host usando una interfaz serial
USB 2.0. y es controlado utilizando el paquete Hokuyo Node. El sensor se puede
| alimentar |     | con | 12 Volts. |     |     |     |     |
| --------- | --- | --- | --------- | --- | --- | --- | --- |
41

Figura 3.2. Modelo relacional de la base de datos.
2. Motor MX - 28: Es un motor que permite realizar un control preciso de la
posición rotacional. El control del motor se realiza comunicándose a través de
TTL y se utiliza el paquete de ROS Dynamixel Motors para su operación. Se
alimenta con 12 Volts.
3. Módulo U2D2: Este permite la comunicación entre el computador portátil y el
42

|        |        | Figura         | 3.3. Plataforma | Spin Hokuyo. |
| ------ | ------ | -------------- | --------------- | ------------ |
| motor, | usando | sus interfaces | seriales        | y TTL.       |
4. Módulo Elevador de Voltaje: Se utiliza un elevador de Voltaje DC - DC
XL6009E1 para alimentar el motor MX28 desde la batería portatil con una salida
| de  | 5V. |     |     |     |
| --- | --- | --- | --- | --- |
5. SMPS2Dynamixel: Se utiliza para transmitir la potencia al motor, rececibe
un voltaje entrada de 12 V. Además, recibe y reenvía las señales TTL desde el
| Módulo | U2D2. |     |     |     |
| ------ | ----- | --- | --- | --- |
En conjunto, estos componentes permiten la adquisición de nubes de puntos tridimen-
sionales mediante la rotación controlada del sensor Hokuyo UTM 30-LX, logrando un
| escaneo | del entorno. |        |     |     |
| ------- | ------------ | ------ | --- | --- |
| 3.1.6.  | Modelamiento | en ROS |     |     |
La correcta integración entre los elementos mecánicos, garantiza el funcionamiento es-
table de la plataforma Spin Hokuyo. También, se facilita su uso dentro del ecosistema
de ROS, puesto que cada elemento utilizado tiene un paquete dedicado al control del
Hardware que facilita el acceso y tratamiento de los datos. Para operar el Hardware
| descrito | se hace uso | de los siguientes | paquetes | de ROS: |
| -------- | ----------- | ----------------- | -------- | ------- |
43

1. Hokuyo Node: Paquete de ROS desarrollado que permite operar un sensor Li-
DAR Hokuyo. Este paquete permite obtener un escaneo bidimensaional del sensor
en un tópico específico de ROS
2. Dynamixel Motors: Paquete de ROS encargado de controlar robots de la com-
pañía Dynamixel. Este permite operar el motor que está acoplado al sensor y a
su vez conocer su posición en todo momento.
3. Laser Assembler: Este paquete define un servicio que permite ensamblar dife-
rentes escaneos de un sensor láser. Los escaneos deben haber sido previamente
transformados a un frame fijo.
El conjunto de estos paquete sumados a los nodos desarrollados en Spin Hokuyo, se
utilizan para filtrar los escaneos y transformar el frame de los mismos, permitiendo la
generación de nubes de puntos tridimensionales. En la figura 3.4 se muestran los nodos
que ejcutan el paquete y los tópicos que estos componen en el entorno de ROS:
Figura 3.4. Nodos y Tópicos del paquete Spin Hokuyo
3.1.7. Uso de contenedores
Durante la implementación del sistema de captura tridimensional fue necesario integrar
el paquete spin_hokuyo, el cual estaba originalmente desarrollado y soportado única-
mente en la distribución ROS Indigo. Dado que esta versión de ROS es obsoleta y no se
encuentra disponible en los sistemas operativos actuales, la solución adoptada consistió
en la creación de un contenedor Docker que emulase el entorno requerido.
Para ello, se definió un archivo docker-compose.yml en el cual se configuró un ser-
vicio denominado ros_indigo, basado en una imagen personalizada de ROS Indigo
(ros_indigo_container_updated:latest). El contenedor se ejecuta en modo privilegiado
con acceso directo a los dispositivos seriales (ttyUSB0 y ttyACM0), necesarios para
la comunicación con el sensor Hokuyo y el sistema de servomotores Dynamixel. Asi-
mismo, se establecieron volúmenes compartidos para montar el espacio de trabajo de
ROS (ros_workspace) y un script de entrada (entrypoint.sh) encargado de preparar el
entorno de ejecución.
El script de entrada realiza la configuración básica del entorno de ROS, incluyendo la
carga de los workspaces (setup.bash) y la compilación del espacio de trabajo mediante
44

catkin_make. De esta manera, el contenedor queda listo para lanzar los archivos de con-
figuración del paquete spin_hokuyo, en particular el archivo spin_hokuyo.launch, jun-
to con sus dependencias (dynamixel_manager.yaml, dynamixel_servos_tilting.yaml y
hokuyo_angle.yaml). En los anexos es posible visualizar la configuración del entorno
| usando | los archivos |                    | y          |     |     |
| ------ | ------------ | ------------------ | ---------- | --- | --- |
|        |              | dokcer-compose.yml | setup.bash |     |     |
La configuración del contenedor incluyó, además, el uso de network_mode: "host"para
facilitar la comunicación con otros nodos ROS y la exportación de la variable DIS-
PLAY, lo cual permite la ejecución de interfaces gráficas bajo X11. Con ello fue posible
ejecutar el nodo de visualización en RViz sin necesidad de realizar configuraciones adi-
cionales de red para necesidades de desarrollo. La figura 3.5 muestra el esquema lógico
| de interconexión | del         | contendor. |                  |                |           |
| ---------------- | ----------- | ---------- | ---------------- | -------------- | --------- |
|                  | Figura 3.5. | DIagrama   | de interconexión | del contenedor | de Docker |
Debido a que el archivo launch está mapeado en un volume del contenedor, antes de
ejecutar el nodo, los parámetros de escaeno de la interfaz gráfica se mapean un nuevo
archivo spin_hokuyo.launch el cual es copiado en el espacio de trabajo del contenedor.
En conclusión, el uso de un contenedor Docker con ROS Indigo permitió garantizar
la compatibilidad del paquete spin_hokuyo en un entorno moderno, asegurando la
ejecuciónestabledelsistemasinnecesidadderecurrirainstalacionesnativasdesoftware
| obsoleto | en la máquina | anfitriona. |     |     |     |
| -------- | ------------- | ----------- | --- | --- | --- |
45

| 3.2. | Implementación | del | aplicativo |     |
| ---- | -------------- | --- | ---------- | --- |
Enestecapítulosepresentalaimplementacióndelaplicativodesarrolladoparalaadqui-
sición, procesamiento y visualización de nubes de puntos tridimensionales, integrando
tanto los componentes de hardware como los de software requeridos para su funciona-
miento. La solución fue concebida desde la creación y gestión de sesiones de escaneo,
pasando por la configuración y control del sensor de captura, hasta el procesamiento
y registro de los datos obtenidos y su posterior presentación en formatos exportables.
A continuación, se detallan los módulos principales que conforman el aplicativo y su
| integración | con la base | de datos    | y la plataforma | ROS.         |
| ----------- | ----------- | ----------- | --------------- | ------------ |
| 3.2.1.      | Módulo de   | información | general         | de la sesión |
Figura 3.6. Módulo de información general (Captura generada por el sistema
|     |     | desarrollado | en este | trabajo.) |
| --- | --- | ------------ | ------- | --------- |
En la fiugra 3.6 se muestra el módulo de ingreso de información general. En primera
instancia se debe de seleccionar una sesión o crearla en su defecto. La selección de una
nueva sesión se realiza en el menú superior. En caso de elegir abrir se despliega una
46

ventana emergente con los nombre de las sesiones. En caso de elegir nuevo se pregunta
al usuario el nombre de la nueva sesión
LapestañaSesióncorrespondealprimerpasodelflujodetrabajodelsistemadeescaneo
3D, y permite registrar los datos básicos de la sesión de escaneo antes de iniciar el
proceso de adquisición de nubes de puntos.
Este módulo recopila información relevante sobre el responsable y el lugar a escanear,
la cual es posteriormente almacenada junto con los resultados del escaneo y el regis-
tro, permitiendo una trazabilidad completa del proceso. La interfaz está diseñada para
facilitar la entrada de datos mediante campos estructurados y controles desplegables.
Los campos disponibles en este módulo son (Ver figura 3.6):
1. Responsable: Nombre completo del usuario encargado de la sesión.
2. Número de teléfono: Número de contacto del responsable.
3. Email: Dirección de correo electrónico asociada al usuario.
4. Fecha y hora: Fecha y hora programada de la sesión, seleccionable mediante un
calendario y reloj integrados.
5. Departamento y Ciudad: Seleccionables desde menús desplegables. Estos campos
permiten categorizar geográficamente la sesión.
6. Dirección: Campo libre para especificar la ubicación exacta del lugar a escanear.
7. Nombredellugar:Etiquetaonombreasignadoalentornoaescanear(porejemplo,
“Laboratorio de Física” o “Sala 102”).
8. Descripción del lugar: Área de texto donde el usuario puede ingresar informa-
ción adicional relevante sobre el espacio (dimensiones, mobiliario, condiciones de
iluminación, etc.).
Una vez completados los campos, se habilita el botón Guardar, el cual almacena la
información en la base de datos local, permitiendo su reutilización durante las fases
siguientes del escaneo y la generación del mapa.
Este módulo garantiza que cada sesión de escaneo esté debidamente contextualizada,
facilitando la organización de los datos, el análisis posterior y la trazabilidad de las
condiciones bajo las cuales fue adquirido el entorno 3D.
47

| 3.2.2. Módulo | de adquisición | de  | datos |     |
| ------------- | -------------- | --- | ----- | --- |
En esta sección se describe la implementación del módulo encargado de recolectar las
nubes de puntos individuales previas a ser procesadas por el usuario, el cual se observa
en la figura 3.7. En esta etapa de uso, se controla el Hardware listado en la sección 3.1.5
para obtener los datos de la nubes de puntos. Para ello, se hace uso del paquete de ROS
Spin Hokuyo. Debido a que es necesario configurar los parámetros de la adquisición en
la interfaz gráfica de usuario, se integraron los parámetros del paquete Spin Hokuyo
a la GUI, incluyendo la visualización de las unidades asociadas a cada uno de ellos.
Adicionalmente, en la figura 3.7 se aprecia un ejemplo del uso de tooltips, los cuales
ofrecen al usuario una breve orientación sobre la función de cada parámetro al situar el
| cursor sobre | el campo correspondiente. |     |     |     |
| ------------ | ------------------------- | --- | --- | --- |
Figura 3.7. Interfaz gráfica de usuario - Módulo de adquisición de datos (Captura
|     | generada por | el sistema | desarrollado | en este trabajo.) |
| --- | ------------ | ---------- | ------------ | ----------------- |
Durante el desarrollo de esta fase del proyecto se tuvieron en cuenta algunas conside-
raciones importantes a la hora de usar el paquete spin_hokuyo descrito previamente
| para la adquisición | de datos: |     |     |     |
| ------------------- | --------- | --- | --- | --- |
1. Si bien, los paquetes numerados presentan soporte para ROS NOETIC, el paque-
te integrador SPIN HOKUYO dejó de ser actualizado a las futuras versiones de
48

ROS, por lo tanto, no fue posible ejecutar este paquete directamente en la má-
quina que aloja la aplicación. Por esta razón, se optó por alojar el paquete en un
contenedor de Docker que contuviera una imagen de la última versión soportada
por el paquete Spin Hokuyo, ROS Indigo.
De este modo, cada vez que se requiere inicializar el módulo de adquisición de
datos, se levanta un contenedor que tiene acceso al ROS MASTER que se ejecuta
en la máquina del host del usuario. Una vez finalizado el escaneo del entorno, el
contenedor se destruye y los datos persisten en un ROSBAG.
2. La última versión del repositorio del paquete a la fecha de publicación de este
documento, tiene un problema en el nodo hokuyo_robot_filter a la hora de ma-
nejar mensajes del hokuyo node que contengan valores de intensidad del escaneo.
Como se puede ver en la figura 3.4, el nodo hokuyo_robot_filter esta suscrito al
topic \scan. El mensaje del tópico publicado por el nodo filtro, se veía corrupto
si se permitía que el láser publicara los datos adicionando los valores intensidad.
Este error fue corregido en el nodo realizando una modificación sobre el código
del script.
3. Se implementó la capacidad del elegir realizar escaneos asíncronos. De esta for-
ma, el operador puede posicionarse estáticamente mientras realiza los escaneos y
después desplazar
Los campos disponibles en este módulo son (Ver figura 3.7):
1. LiDAR
a) SerialPort:PuertoseriealcualestáconectadoelsensorLiDAR(/dev/ttyACM0).
b) ID: Identificador único del LiDAR, obtenido con el botón Get ID.
c) Min angle: Ángulo mínimo de apertura del escaneo (en radianes).
d) Max angle: Ángulo máximo de apertura del escaneo (en radianes).
2. Motor
a) Serial Port: Puerto serie al cual está conectado el motor (/dev/ttyUSB0).
b) Speed: Velocidad angular del motor.
c) Baud Rate: Velocidad de transmisión de datos en baudios.
d) Max angle: Ángulo máximo hacia un lado (en grados).
e) Min angle: Ángulo mínimo hacia el otro lado (en grados).
f) Pause: Tiempo de pausa entre movimientos (en segundos).
3. Cloud
a) Max Clouds: Número máximo de nubes de puntos almacenadas.
49

b) Continuous Scan: Escaneo continuo sin interrupción.
c) Scan Time: Tiempo de duración de cada escaneo (en segundos).
4. Controles de Escaneo
a) Guardar Parámetros: Botón para almacenar configuraciones.
b) Top View / Side View: Cambio de visualización de la nube de puntos.
c) Tiempo: Cronómetro del proceso de escaneo.
d) Detener Escaneo: Finaliza manualmente el proceso de captura.
e) Escaneos: Número de escaneos completados en la sesión.
f) Siguiente Escaneo: Inicia un nuevo escaneo en caso de que Continuos Scan
esté desactivado.
En primera instancia, cuando el usuario entra al módulo verá valores previamente car-
gados por defecto. Si lo desea, el usuario puede modificar estos parámetros. Cada vez
que el usuario cambie el dato, este será validado. En caso de una validación incorrec-
ta, se deshabilita el botón de escaneo y de guardado de datos, como se muestra en el
algoritmo 1:
Algoritmo 1: Flujo de adquisición de parámetros
Entrada: Ingreso al módulo de adquisición
Salida: Parámetros validados y escaneo iniciado
Presentar datos por defecto;
Modificar parámetros;
if Parámetro es válido then
Habilitar interfaz;
Guardar parámetros o iniciar escaneo;
else
Señalar parámetro inválido;
Deshabilitar guardado y escaneo;
Volver a modificación de parámetros;
Cuando se valide el dato, se habilitará la interfaz y será posible bien sea iniciar la
captura de datos o guardar en la base de datos los parámetros digitados en la sesión.
50

| En el algoritmo |     | 2 se | muestra el | procedimiento | para ambos | casos. |
| --------------- | --- | ---- | ---------- | ------------- | ---------- | ------ |
Algoritmo 2: Gestión de Guardado de Parámetros e Inicio de Escaneo
| Guardar |         | Parámetros:; |        |             |     |     |
| ------- | ------- | ------------ | ------ | ----------- | --- | --- |
| if Hay  | sesión  | seleccionada | then   |             |     |     |
|         | Generar | diccionario  | de los | parámetros; |     |     |
|         | Guardar | diccionario  | en la  | DB;         |     |     |
else
|         | Esperar       | selección    | de sesión;      |           |     |     |
| ------- | ------------- | ------------ | --------------- | --------- | --- | --- |
| Iniciar | Escaneo:;     |              |                 |           |     |     |
| if Hay  | sesión        | seleccionada | then            |           |     |     |
|         | if El escaneo | ya           | inició then     |           |     |     |
|         | Detener       | roslaunch;   |                 |           |     |     |
|         | Destruir      | contenedor;  |                 |           |     |     |
|         | Detener       | ROSBAG;      |                 |           |     |     |
|         | Extraer       | nubes        | de puntos;      |           |     |     |
|         | Enviar        | nubes        | a la base       | de datos; |     |     |
|         | Detener       | contador;    |                 |           |     |     |
|         | El escaneo    |              | no ha iniciado; |           |     |     |
else
|     | Generar  | diccionario | de         | los parámetros; |     |     |
| --- | -------- | ----------- | ---------- | --------------- | --- | --- |
|     | Generar  | archivo     | roslaunch; |                 |     |     |
|     | Levantar | contenedor; |            |                 |     |     |
|     | Ejecutar | roslaunch   | en         | el contenedor;  |     |     |
Iniciar ROSBAG;
|     | Iniciar    | contador | de tiempo  | y de escaneos; |     |     |
| --- | ---------- | -------- | ---------- | -------------- | --- | --- |
|     | Mostrar    | nube     | de puntos  | en RVIZ;       |     |     |
|     | El escaneo |          | ya inició; |                |     |     |
else
|     | Esperar | selección | de sesión; |     |     |     |
| --- | ------- | --------- | ---------- | --- | --- | --- |
Desde esta misma ventana, es posible visualizar el resultado de cada escaneo en el
momento en que este termina para demostrar que efectivamente los datos están siendo
registrados. Para ello, se utilizó la librería de python Rviz. Cuando el usuario decide
finalizar la ejecución, el contenedor se destruye y los datos se guardan en un rosbag.
Para enviar los datos a la base de datos, se extrae cada mensaje del tópico assem-
bled_cloud en un archivo formato PCD haciendo uso del paquete de ROS ROS_PCL.
Estas nubes son guardadas en formato binario en la base de datos y sus archivos de
origen se eliminan. Un ejemplo de la nube de puntos obtenida se muestra en la figura
3.8.
51

Figura 3.8. Escaneo individual en el formato PDC. (Imagen elaborada con datos
|     |     | generados | en este trabajo.) |
| --- | --- | --------- | ----------------- |
Un escaneo de calidad aceptable dependerá de la frecuencia de generación de una nube
de puntos (Scan Time), la velocidad de giro del motor (Speed), y una cantidad máxima
| de nubes | de puntos suficientes   | en el buffer | (Max Clouds). |
| -------- | ----------------------- | ------------ | ------------- |
| 3.2.3.   | Módulo de procesamiento |              | de datos      |
En esta sección se describe la implementación del módulo de procesamiento de los
datos adquiridos. Una vez los datos son guardados, estos se reflejan asociados a la
sesión actual. Cada sesión tiene un único set de múltiples escaneos. El objetivo de este
módulo es proveer las herramientas para combinar todas las nubes en un único marco
global. Es decir, alinearlas. Para ello, se recurre a las técnicas de alineación descritas
| en las secciones | 2.3.5 y 2.3.6. |     |     |
| ---------------- | -------------- | --- | --- |
Una sesión puede tener múltiples resultados de alineación asociados a la misma. Esto
es debido a que el registro de nubes de puntos puede ser un proceso que requiera de
re intentos dependiendo los parámetros ingresados. Dicho de otra forma, una mala
parametrización de los algoritmos de registro puede conllevar una alineación errónea, y
por ende, inutilizable, de las nubes escaneadas. Por ello se implementó una herramienta
que permite al usuario visualizar en pares contiguos el resultado de sus escaneos.
52

Como se aprecia en la figura 3.9, wl módulo consta de 3 botones. Cada uno implementa
una funcionalidad específica. Antes de dar inicio al escaneo, primero se debe crear
un registro. A este registro serán asociados los resultados del proceso y cada nube
intermedia. Cuando el usuario selecciona Nuevo Registro se abre una ventana emergente
solicitando el nombre del registro. Si el nombre ingresado no existe, se ingresa el registro
en la base de datos y selecciona en la lista desplegable Registros, en la parte superior.
Figura 3.9. Inicio del proceso de registro (Captura generada por el sistema
desarrollado en este trabajo.)
Unavezseleccionadounregistroenlalistadesplegable,esposibleguardarlosdatos.Los
datos se guardan asociados al registro seleccionado en la lista. Si ya había información
asociada a este registro, esta se sobrescribe. El usuario debe ingresar los parámetros de
todo el algoritmo de registro. Adicionalmente, cada parámetro cuenta con un tooltip
informativo que aparece al situar el cursor sobre el campo correspondiente, lo que
facilita la comprensión de su función, tanto en los títulos como en cada parámetro. A
continuación, se describe el proceso y se explican los parámetros. En la Figura 3.9 se
observaquelainterfazmuestralasunidadescorrespondientesacadaparámetro,además
de un ejemplo de cómo se despliegan los tooltips informativos.
53

1. FPFH:
a) TamañodelVoxeldesubmuestreo:reducelacantidaddepuntosmanteniendo
la nube de puntos general. Afecta el tiempo de cómputo y precisión.
b) Radio de generación de normales de superficie: define qué tan grande es
la vecindad usada para calcular la normal de cada punto. Un radio mayor
suaviza más pero puede perder detalles.
c) :Radiodebúsquedadecaracterísticas:estableceelradioenelcualsecompu-
tan las características FPFH. Debe ser coherente con la escala de la nube.
2. SAC-IA:
a) Distancia mínima entre muestras: evita que los puntos usados estén dema-
siado cerca entre sí, lo cual mejora la diversidad de las correspondencias.
b) Distancia máxima de correspondencia: límite de distancia para que dos pun-
tos coincidan. Si son más distantes, se descartan como correspondencia.
c) Número de iteraciones: cantidad de intentos aleatorios para encontrar la
mejor transformación inicial.
3. ICP:
a) Distancia máxima de correspondencia: límite para considerar que dos puntos
coinciden en cada iteración.
b) Máximo número de iteraciones: cuántas veces se repite el ajuste hasta con-
siderar que se ha alineado.
c) Tolerancia de transformación: umbral mínimo de cambio entre iteraciones
para detener el algoritmo si ya no hay mejoras significativas en la transfor-
mación.
d) Umbral de convergencia (MSE): criterio de parada adicional: si el error cua-
drático medio no mejora significativamente, se detiene.
Los parámetros serán guardados únicamente si el usuario tiene una sesión y un registro
seleccionado. Ahora es posible iniciar el registro de las nubes. Para ello, se oprime el
botón de iniciar registro. El progreso se denota en la barra de progreso inferior.
54

Figura 3.10. Inicio del proceso de registro (Captura generada por el sistema
|     |     |     | desarrollado | en este trabajo.) |     |     |     |
| --- | --- | --- | ------------ | ----------------- | --- | --- | --- |
Cuando se inicia el registro, se extraen las nubes de la base de datos en una carpeta
temporal. Posteriormente, se llama un cliente del servicio de ROS aling_server imple-
mentado para realizar la alineación de múltiples nubes. A medida que los resultados de
la alineación se presentan, estos se visualizan en la tabla de la sección mapa.
| Implementación |     | del | registro: |     |     |     |     |
| -------------- | --- | --- | --------- | --- | --- | --- | --- |
Debido a que se buscan alinear múltiples nubes de puntos es necesario elegir un úni-
co marco referencial. Entonces, la primera nube no sufre ninguna transformación. La
segunda nube se transforma respecto a la primera, la tercera respecto a la segunda ya
| trasnformada, | etc, | como | se muestran | en la ecuación3.6. |     |     |     |
| ------------- | ---- | ---- | ----------- | ------------------ | --- | --- | --- |
Siendo T(P ,P ) la matriz de transformación para alinear dos nubes de puntos bajo
src dst
una técnica específica, el proceso la alineación utilizando dos técnicas de registro se
| muestra | en la ecuación |     | 3.1:    |               |           |         |       |
| ------- | -------------- | --- | ------- | ------------- | --------- | ------- | ----- |
|         | ´´R(P          | ,P  | ) = T   | (T (P ,P      | ),P )·T   | (P ,P ) | (3.1) |
|         |                | src | dst icp | sacia src dst | dst sacia | src dst |       |
55

Es decir, según la ecuación 3.1, R es la matriz de transformación después de aplicar de
| sac-ia y luego | afinar este | resultado | usando | icp. |     |
| -------------- | ----------- | --------- | ------ | ---- | --- |
Ahora, siendo P la i − esima nube de puntos sin registrar y P(cid:48) la i − sima nube de
i i
| puntos registrada, | entonces: |     |     |     |     |
| ------------------ | --------- | --- | --- | --- | --- |
La primera nube no se registra, como se muestra en la ecuación 3.2:
|     |     |     | P =                          | P(cid:48) | (3.2) |
| --- | --- | --- | ---------------------------- | --------- | ----- |
|     |     |     | 0                            | 0         |       |
|     |     |     | P(cid:48) = P ·R(P(cid:48),P | )         | (3.3) |
|     |     |     | 1                            | 1         |       |
|     |     |     | 1                            | 0         |       |
De igual forma, para la segunda nube se opera como se muestra en la ecuación 3.4:
P(cid:48) ·R(P(cid:48),P
|     |     |     | = P | )   | (3.4) |
| --- | --- | --- | --- | --- | ----- |
|     |     |     | 2 2 | 1 2 |       |
En general, la i-ésima nube se registra coomo se muestra en la ecuación 3.5:
|     |     |     | P(cid:48) = P ·R(P(cid:48) | ,P ) | (3.5) |
| --- | --- | --- | -------------------------- | ---- | ----- |
|     |     |     | i                          | i    |       |
|     |     |     | i                          | i−1  |       |
Finalmente, las nubes alineadas se concantenan, como se muestra en la ecucación 3.6:
n
(cid:91)
|     |     |     |     | P(cid:48) | (3.6) |
| --- | --- | --- | --- | --------- | ----- |
i
i=0
Ahora se explica el proceso de registro como tal, es decir, la implementación de R. Los
algoritmos de registro y obtención de descriptores fueron explicados en la sección 2.3.4.
1. FPFH: Como el registro grueso se realiza utilizando SAC-IA, es necesario ob-
tener los descriptores de cada nube de puntos. Primero, se submuestrea la nube
utilizando Voxels de tamaño fijo. Esto permite alivianar el proceso de obtención
de los descriptores, pues varios puntos contiguos pueden redundar en la informa-
ción geométrica de la superficie. Después se calculan las normales de superficie
de la nube en cuestión para finalmente obtener los descriptores de cada nube de
punto utilizando FPFH. Los parámetros de estos tres procesos son ajustables por
| el usuario. |     |     |     |     |     |
| ----------- | --- | --- | --- | --- | --- |
2. SAC-IA: Una vez realizado el proceso de extracción de características, se itera
utilizando el algoritmo de registro SAC-IA según se tenga parametrizados sus
| valores | de parada | o su máxima | cantidad | de iteraciones. |     |
| ------- | --------- | ----------- | -------- | --------------- | --- |
56

3. ICP: El resultado de la alinación anterior es el insumo de la alineación fina
utilizando ICP. De igual forma, se itera usando este algoritmo hasta cumplir los
valores de parada o hasta cumplir la máxima cantidad de iteraciones.
LaimplementacióndescritaseconstruyócomounserviciodeROSllamadoaling_server.
Este servicio recibe como parámetros: el path donde se alamcena las nubes en formato
PCD, una lista de las nubes de puntos a registrar, y los parámetros numéricos del regis-
tro como tal. Además, este servicio publica sobre el topic: /align_result que actualiza
el resultado de cada alineación individual.
SeimplementócomounserviciodeROSdebidoaqueelalgoritmoICPestádesarrollado
en C++. Dado que la aplicación principal está escrita en Python, se invoca al cliente
del servicio desde la interfaz, utilizando ROS como middleware y el sistema de archivos
del sistema operativo como medio de comunicación entre el servidor y la aplicación.
Para asegurarse que todos los registros fueron exitosos, es posible visualizar como má-
ximo dos nubes de puntos a la vez. Así, el usuario puede seleccionar dos nubes al mismo
tiempo para identificar la calidad de la transformación. Un ejemplo de esta comproba-
ción se muestra en la figura 3.11.
Figura 3.11. Dos nubes continuas después del registro (Captura generada por el
sistema desarrollado en este trabajo.)
Esta implementación se realizó utilizando la librería rviz. De esta forma, las nubes se
publican en un tópico utilizando un script desarrollado para el paquete propio de este
proyecto, el cual transforma y publica las nubes de puntos en el tópico integrado en la
interfaz.
57

| 3.2.4. | Módulo | de  | presentación |     | de datos |
| ------ | ------ | --- | ------------ | --- | -------- |
En este módulo se concentran las herramientas finales de visualización y exportación
de resultados obtenidos durante la sesión de escaneo, como se muestra en la figura 3.12.
La interfaz presenta dos botones principales: Exportar Informe, que genera un docu-
mento en formato PDF con toda la información relacionada a la sesión y a los registros
seleccionados; y Exportar Malla, que permite guardar la superficie tridimensional
resultante en formato .ply, facilitando así la utilización del modelo en otros entornos
| de software | de  | procesamiento |     | y análisis | 3D. |
| ----------- | --- | ------------- | --- | ---------- | --- |
Figura 3.12. Visualización de la nube concatenada (Captura generada por el sistema
|     |     |     |     | desarrollado | en este trabajo.) |
| --- | --- | --- | --- | ------------ | ----------------- |
Comosepuedenotarenlafigura3.12,enlapartelateralderechaseencuentraunatabla
con los registros capturados, cada uno almacenado en archivos .pcd. La primera
entrada corresponde al registro total concatenado, el siguiente corresponde al registro
de referencia, mientras que los registros subsiguientes son los que se alinean respecto
a este. Junto a cada registro se muestran los valores de Fitness Score, tanto para el
algoritmo SAC-IA como para la etapa final de refinamiento mediante ICP, lo cual
permite evaluar la calidad del proceso de alineación. Adicionalmente, el módulo incluye
el botón Concatenar nubes, que combina los diferentes registros en una única nube
| de puntos | para | generar | la  | nube de | puntos final. |
| --------- | ---- | ------- | --- | ------- | ------------- |
La construcción de la superficie se realiza utilizando el algoritmo Ball Pivoting, cuyo
radio de bola se determina automáticamente en función del nivel de muestreo definido
| por el usuario. |     | El cálculo | del | radio | se expresa como: |
| --------------- | --- | ---------- | --- | ----- | ---------------- |
58

El radio de la bola se calcula de forma automática a partir del nivel de muestreo elegido
por el usuario en el registro. El radio de la bola es resultado de la multiplicación de un
factor escalar y la distancia promedio al punto vecino más cernano, como se ve en la
| expresión | de la ecuación | 3.7. |     |     |     |     |
| --------- | -------------- | ---- | --- | --- | --- | --- |
|           |                |      |    |     |    |     |
1 n n
(cid:88)
|     |     | radius(P,f) | = f · | m´ın(cid:107)p −p | (cid:107) | (3.7) |
| --- | --- | ----------- | ------ | ----------------- | ---------- | ----- |
|     |     |             |        | i                 | j          |       |
n j=1
i=1
j(cid:54)=i
Para reducir las discontinuidades en la superficie, se emplea un factor escalar 1.6. En
| la figura | 3.13 se muestra | un ejemplo | de la superficie | generada. |     |     |
| --------- | --------------- | ---------- | ---------------- | --------- | --- | --- |
Figura 3.13. Superficie Generada Exportada (Imagen elaborada con datos generados
|     |     |     | en este trabajo.) |     |     |     |
| --- | --- | --- | ----------------- | --- | --- | --- |
De igual forma, se genera el informe en formato PDF volcando todos los datos de la
sesión. Se calculan medidas de tendencia simple sobre la calificación de los registros.
| Un ejemplo | de este | se muestra | en la figura 3.14: |     |     |     |
| ---------- | ------- | ---------- | ------------------ | --- | --- | --- |
59

Figura 3.14. Informe de la sesión (Imagen elaborada con datos generados en este
trabajo.)
3.3. Conclusiones
En este capítulo se detalló el proceso de implementación del aplicativo desde la etapa
de diseño. Se mostró la implementación modular de cada parte del proceso de mapeo
y su integración con la base de datos, lo que permitió cumplir con los requerimientos
funcionales estipulados. La solución desarrollada permite registrar los datos del usuario
y del entorno escaneado, configurar los parámetros de operación del sensor antes del
proceso, garantizar la conexión con el dispositivo Hokuyo UTM-30LX y controlar el
inicio y la detención del escaneo continuo.
La interfaz gráfica se construyó usando el framework PyQt, mientras que en el backend
se implementó un servidor de ROS con PCL para realizar el registro de múltiples nubes
60

de puntos consecutivas. Para cada etapa se definieron parámetros específicos almace-
nados en la base de datos. En la adquisición, se utilizó el paquete Spin Hokuyo para
la captura de nubes de puntos, ejecutado en un contenedor Docker con ROS-Indigo
debido a la falta de soporte en ROS Noetic. Además, se realizaron cambios correctivos
menores sobre los nodos de filtrado y escaneo no continuo.
En el módulo de procesamiento de datos se emplearon los algoritmos SAC-IA e ICP
para el registro grueso y fino, cuyos parámetros también se almacenan en la base de
datos. Finalmente, el módulo de presentación permite visualizar las nubes registradas
en un mapa 3D interactivo y exportar en PDF los parámetros y resultados obtenidos,
consolidando así una herramienta, portable y alineada con los objetivos planteados para
la captura, procesamiento, almacenamiento y presentación de nubes de puntos 3D.
61

|     |     | 4.  | PRUEBAS |     |
| --- | --- | --- | ------- | --- |
Contenido
| 4.1 Introducción |                  |          |              | 62  |
| ---------------- | ---------------- | -------- | ------------ | --- |
| 4.2 Pruebas      | de Integración   |          |              | 62  |
| 4.2.1 Módulo     | de Información   | General  | de la Sesión | 63  |
| 4.2.2 Módulo     | de adquisición   | de datos |              | 67  |
| 4.2.3 Módulo     | de procesamiento | de datos |              | 70  |
| 4.2.4 Módulo     | de presentación  | de datos |              | 74  |
| 4.3 Pruebas      | de campo         |          |              | 76  |
| 4.3.1 Prueba     | Interior         |          |              | 76  |
| 4.3.1 Prueba     | Exterior         |          |              | 76  |
| 4.4 Conclusiones |                  |          |              | 88  |
4.1. Introducción
Con el fin de evaluar el correcto funcionamiento del sistema desarrollado, en este capí-
tulo se presentan las pruebas realizadas sobre cada uno de los módulos de la aplicación.
El objetivo principal de estas pruebas es verificar que los parámetros configurados en la
interfaz gráfica se traduzcan adecuadamente en el control del hardware, que los algorit-
mos de registro y concatenación de nubes de puntos produzcan resultados consistentes
y que los mecanismos de exportación generen archivos utilizables en otros entornos de
software.
Las pruebas se diseñaron para cubrir tanto el aspecto funcional, es decir, que cada com-
ponente de la interfaz responda de acuerdo con su propósito, como el aspecto técnico,
relacionado con la calidad de los datos adquiridos y la eficiencia de los algoritmos im-
plementados. Asimismo, se incluyen evaluaciones sobre la precisión de la reconstrucción
tridimensional y la usabilidad del sistema desde la perspectiva del usuario.
El capítulo se organiza en diferentes secciones que corresponden a los principales módu-
los del sistema: Sesión, Escaneo, Registro y Mapeo. En cada apartado se describen los
escenarios de prueba, los parámetros utilizados, los resultados obtenidos y un análisis
de su desempeño.
| 4.2. Pruebas | de integración |     |     |     |
| ------------ | -------------- | --- | --- | --- |
Las pruebas de integración tienen como propósito verificar que los distintos módulos
del aplicativo funcionen de manera conjunta de acuerdo con los requerimientos espe-
cificados.Las pruebas de integración evalúan la interacción entre módulos, servicios y
62

bases de datos, garantizando que la información fluya de forma correcta en escenarios
de uso reales.
En este proyecto, las pruebas de integración se diseñaron a partir de los requerimientos
funcionales definidos en la fase de especificación. Cada prueba busca comprobar que
el sistema cumple con la funcionalidad prevista, validando desde la entrada de datos
por parte del usuario hasta el procesamiento, almacenamiento y visualización de los
resultados.
Para facilitar su organización, las pruebas se agrupan en categorías según la naturaleza
del requerimiento:
Sesión: Registro e inicio de sesión de usuarios, así como la validación de la infor-
mación ingresada.
Adquisición: Inicio, detención y almacenamiento de los datos obtenidos en cada
escaneo.
Registro: Configuración y ejecución de algoritmos de alineación y combinación
de nubes de puntos.
Visualización: Presentación interactiva de los resultados en un entorno tridi-
mensional.
Cada categoría incluye una tabla de pruebas donde se especifican los objetivos, los
datos de entrada, el procedimiento a seguir, los resultados esperados y los resultados
obtenidos. De esta manera, se asegura la trazabilidad entre los requerimientos definidos
y la validación de su cumplimiento en el aplicativo.
4.2.1. Ingreso de datos de la sesión.
El módulo de Datos constituye la sección donde el usuario registra la información des-
criptivadelasesióndeescaneo.Adiferenciadelosdemásmódulos,queestánorientados
a la configuración técnica y al procesamiento de la nube de puntos, este módulo tie-
ne como propósito capturar los metadatos asociados al entorno y al responsable de la
prueba.
Entre los campos que se diligencian se encuentran: nombre del responsable, número de
teléfono, correo electrónico, ubicación geográfica (departamento, ciudad, dirección) y
tipo de lugar en el que se desarrolla el escaneo. Esta información es fundamental, ya
que queda almacenada junto con los registros de la sesión y se incorpora posteriormente
en los informes exportados en formato PDF.
De esta manera, el módulo asegura que cada sesión de escaneo no solo cuente con
los datos técnicos de adquisición, sino también con un contexto claro que facilite la
trazabilidad de las sesiones y la correcta documentación de los resultados.
63

|     |        |     |             | Universidad |     | del     | Valle |       |     |           |     |
| --- | ------ | --- | ----------- | ----------- | --- | ------- | ----- | ----- | --- | --------- | --- |
|     |        |     |             |             | –3D | Mapper– |       |       |     |           |     |
|     | PRUEBA | DE  | INTEGRACIÓN |             | -   | INGRESO | DE    | DATOS | DE  | LA SESIÓN |     |
1. El aplicativo permitirá el ingreso de datos del entorno escaneado y del usuario.
Requerimiento
|     |     | Estos      | son: | Nombre      | de usuario, |     | Número | de Teléfono, |     | Email, | País, Ciudad, |
| --- | --- | ---------- | ---- | ----------- | ----------- | --- | ------ | ------------ | --- | ------ | ------------- |
|     |     | Dirección, |      | Condiciones | climáticas, |     | Lugar, | Tipo         | de  | lugar. |               |
8. El aplicativo almacenará toda la información en una base de datos relacional.
| Tipo de  | Prueba | Integración |     |           |     |     |     |     |     |     |     |
| -------- | ------ | ----------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
| Hardware |        | Computador  |     | portatil. |     |     |     |     |     |     |     |
Requerido
| Software Requerido |     | Aplicación |     | 3d Mapper | instalada. |     |     |     |     |     |     |
| ------------------ | --- | ---------- | --- | --------- | ---------- | --- | --- | --- | --- | --- | --- |
Objetivo del Garantizar que el aplicativo registre, valide y persista los datos generales de la
requerimiento sesión (responsable, contacto, ubicación, condiciones y descripción del lugar),
asociándolos a un identificador de sesión y dejándolos almacenados en la base de
datos.
|     |     |     | INGRESO |     | DE DATOS |     | DE LA | SESIÓN |     |     |     |
| --- | --- | --- | ------- | --- | -------- | --- | ----- | ------ | --- | --- | --- |
Objetivo de la Comprobar que el aplicativo permite el ingreso de datos generales de la sesión y
prueba es capaz de persistir los mismos. Estos datos son los relacionados al operador
|     |     | responsable    |     | y al lugar  | escaneado.  |            |              |           |        |            |            |
| --- | --- | -------------- | --- | ----------- | ----------- | ---------- | ------------ | --------- | ------ | ---------- | ---------- |
|     |     | 1.Inicar       | el  | aplicativo. |             |            |              |           |        |            |            |
|     |     | 2. Seleccionar |     | Sesion      | ->New       | en         | el menu      | superior. |        |            |            |
|     |     | 3. Ingresar    |     | el nombre   | de          | la sesión. |              |           |        |            |            |
|     |     | 4. Ingresar    |     | datos en    | los campos: |            | Responsable, |           | Email, | Dirección, | Nombre del |
Procedimiento
lugar, Número de teléfono, Fecha y Hora, Departamento, Ciudad, Descripción del
lugar.
|           |          | 5. Seleccionar |     | el botón       | "Guardar". |               |         |            |        |                |               |
| --------- | -------- | -------------- | --- | -------------- | ---------- | ------------- | ------- | ---------- | ------ | -------------- | ------------- |
|           |          | 6. Reiniciar   |     | el aplicativo. |            |               |         |            |        |                |               |
|           |          | 7. Seleccionar |     | Sesion         | ->Open     | en            | el menú | superior.  |        |                |               |
|           |          | 8. Seleccionar |     | la sesión      | creada.    |               |         |            |        |                |               |
|           |          | 1. Despliegue  |     | de la          | interfaz   | gráfica       | sobre   | la sección |        | "Sesión".      |               |
|           |          | 2. Despliegue  |     | de un          | cuadro     | de ingreso    |         | de texto   | para   | el nombre      | de la sesión. |
|           |          | 3. Creación    |     | de la sesión.  |            | Actualización |         | del nombre |        | en la interfaz | gráfica.      |
|           |          | 4. Permitir    |     | el Ingreso     | de         | datos acordes |         | a cada     | campo. |                |               |
| Resultado | esperado |                |     |                |            |               |         |            |        |                |               |
5. N/A
|     |     | 6. Despliegue |     | sin sesión    | seleccionada. |     |     |     |     |     |     |
| --- | --- | ------------- | --- | ------------- | ------------- | --- | --- | --- | --- | --- | --- |
|     |     | 7. Despliegue |     | del menú.     |               |     |     |     |     |     |     |
|     |     | 8. Carga      |     | de parámetros | guardados.    |     |     |     |     |     |     |
64

| 1.         | Inicio del aplicativo |              |
| ---------- | --------------------- | ------------ |
| 2. Ingreso | del nombre            | de la sesión |
Resultado
Obtenido
|     | 3. Ingreso de | datos |
| --- | ------------- | ----- |
65

|     |     |     | 4. Despliegue | de la lista   | de sesiones |
| --- | --- | --- | ------------- | ------------- | ----------- |
|     |     |     | 5. Carga      | de parámetros | guardados   |
Las pruebas de integración realizadas sobre de ingreso de datos de ls sesión permiten
concluir que la aplicación cumple con el requerimiento planteado. El sistema posibilita
el ingreso de la información asociada al responsable y al entorno de la sesión de escaneo
| y los persiste | en la base | de datos | de manera íntegra. |     |     |
| -------------- | ---------- | -------- | ------------------ | --- | --- |
Asimismo, se comprobó que los datos permanecen disponibles después de reiniciar el
aplicativo y pueden ser recuperados al abrir la sesión correspondiente, lo cual garantiza
la trazabilidad y la correcta asociación de los metadatos a cada sesión. Con ello se
aseguraqueelmóduloproporcionaunsoporteconfiableparaladocumentaciónygestión
| de los registros | generados. |     |     |     |     |
| ---------------- | ---------- | --- | --- | --- | --- |
66

| 4.2.2. | Adquisición | de  | datos. |     |     |     |     |     |     |     |     |
| ------ | ----------- | --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
El módulo de adquisición de datos representa el vínculo directo entre la interfaz gráfi-
ca de usuario, el hardware de sensado y la base de datos. Por esta razón, las pruebas
de integración en este módulo se orienta a verificar que cada uno de los componentes
involucrados en el flujo de adquisición —parámetros configurados en la GUI, ejecu-
ción del paquete spin_hokuyo dentro del contenedor Docker, generación de rosbags y
almacenamiento final de las nubes en la base de datos— funcionen de manera conjunta.
|     |     |     |     | Universidad |     |     | del Valle |     |     |     |     |
| --- | --- | --- | --- | ----------- | --- | --- | --------- | --- | --- | --- | --- |
–3D Mapper–
|     |               | PRUEBA    |               | DE INTEGRACIÓN |       |          | - ADQUISICIÓN |               | DE DATOS |                |     |
| --- | ------------- | --------- | ------------- | -------------- | ----- | -------- | ------------- | ------------- | -------- | -------------- | --- |
|     |               | 2.        | El aplicativo | permitirá      |       | ingresar | la            | configuración | de       | los parámetros | de  |
|     | Requerimiento | operación |               | del sensor     | antes | del      | escaneo.      |               |          |                |     |
4. El aplicativo permititrá indicar el inicio y la parada del escaneo continuo del
entorno efectuado por el sensor LiDAR. Al iniciar se comenzará a mostrar cada
|     |     | escaneo |     | actual. |     |     |     |     |     |     |     |
| --- | --- | ------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
5. El aplicativo almacenará el resultado de cada escaneo individual en una base
|      |           | de          | datos | relacional. |     |     |     |     |     |     |     |
| ---- | --------- | ----------- | ----- | ----------- | --- | --- | --- | --- | --- | --- | --- |
| Tipo | de Prueba | Integración |       |             |     |     |     |     |     |     |     |
Hardware Computador portatil. Sistema Spin Hokuyo (Sensor Hokuyo UTM30-LX, Motor
|          | Requerido | Dynamixel  |     | MX28,     | Base | de acople  | del | motor | y el sensor) |     |     |
| -------- | --------- | ---------- | --- | --------- | ---- | ---------- | --- | ----- | ------------ | --- | --- |
| Software | Requerido | Aplicación |     | 3d Mapper |      | instalada. |     |       |              |     |     |
Objetivo del Garantizar que el aplicativo configure los parámetros del LiDAR, motor y
requerimiento almacenamiento, ejecute el proceso de escaneo y persista las nubes de puntos
obtenidas en la base de datos, asegurando la disponibilidad de los datos para su
|     |     | posterior |             | procesamiento. |     |       |     |           |     |     |     |
| --- | --- | --------- | ----------- | -------------- | --- | ----- | --- | --------- | --- | --- | --- |
|     |     |           | ADQUISICIÓN |                | DE  | DATOS | DE  | LA SESIÓN |     |     |     |
Objetivo de la Comprobar que el aplicativo permite la configuración y la correcta adquisición de
|     | prueba | las      | nubes       | de puntos      | del | entorno  | a escanear. |                |     |     |     |
| --- | ------ | -------- | ----------- | -------------- | --- | -------- | ----------- | -------------- | --- | --- | --- |
|     |        | 1.Inicar |             | el aplicativo. |     |          |             |                |     |     |     |
|     |        | 2.       | Seleccionar | "Sesion",      |     | .Open.en | el          | menú superior. |     |     |     |
3. Ingresar Parámetros de configuración del escnaeo: LiDAR Serial Port, LiDAR
|     |     | ID, | LiDAR | Min | angle, | LiDAR | Max | angle, | Motor Serial | Port, Motor | Speed, |
| --- | --- | --- | ----- | --- | ------ | ----- | --- | ------ | ------------ | ----------- | ------ |
Motor Baud Rate, Motor Max angle, Motor Min angle, Motor Pause, Cloud Max
Procedimiento
|     |     | Clouds, |             | Cloud Continuous |             | Scan,      | Cloud    | Scan    | Time             |                  |     |
| --- | --- | ------- | ----------- | ---------------- | ----------- | ---------- | -------- | ------- | ---------------- | ---------------- | --- |
|     |     | 4.      | Seleccionar | el               | botón       | "Guardar". |          |         |                  |                  |     |
|     |     | 5.      | Seleccionar | el               | botón       | Iniciar    | escaneo. |         |                  |                  |     |
|     |     | 6.      | Confirmar   | sobreescribir    |             | las        | nubes    | (si las | hay).            |                  |     |
|     |     | 7.      | Oprimir     | Siguiente        | escaneo,    |            | en caso  | de que  | el escaneo       | no sea continuo. |     |
|     |     | 8.      | Terminar    | el Escaneo.      |             |            |          |         |                  |                  |     |
|     |     | 9.      | Confirmar   | el guardado.     |             |            |          |         |                  |                  |     |
|     |     | 1.      | Despliegue  | de               | la interfaz | gráfica    | sobre    | la      | sección Escaneo. |                  |     |
|     |     | 2.      | Cargue      | del nombre       | de          | la sesión. |          |         |                  |                  |     |
67

| 3. Permitir | el Ingreso | de  | datos acordes | a cada campo. |     |
| ----------- | ---------- | --- | ------------- | ------------- | --- |
4. N/A
Resultado esperado 5. Si existían nubes previamente en la sesión, se levanta un recuadro pidiendo
| confirmación | de          | sobreescrituta |                      |           |     |
| ------------ | ----------- | -------------- | -------------------- | --------- | --- |
| 6. Inicio    | del escaneo |                |                      |           |     |
| 7. Ver e     | interactuar | con            | las nubes escaneadas |           |     |
| 8. Recuadro  | preguntando |                | si guardar           | las nubes |     |
9. N/A
|     | 1.  | Inicio | del aplicativo | en la pestaña | .Escaneo" |
| --- | --- | ------ | -------------- | ------------- | --------- |
|     |     |        | 2. Cargue      | de la sesión  |           |
Resultado
Obtenido
68

| 3. Ingreso       | de parámetros   | de configuración |
| ---------------- | --------------- | ---------------- |
|                  | 5. Confirmación | del escaneo      |
| 7. Visualización | de              | nube escaneada   |
En primera instancia, se evaluó que los parámetros ingresados en la interfaz (puertos
69

de conexión, ángulos de apertura, velocidad del motor, número máximo de nubes, etc.)
se validaran correctamente. Posteriormente, se comprobó que al iniciar un escaneo, la
aplicación generara los archivos de lanzamiento adecuados, levantara el contenedor con
ROS Indigo y ejecutara el nodo spin_hokuyo, garantizando la adquisición continua de
datos.
Asimismo, se verificó que las nubes de puntos generadas fueran almacenadas en un
rosbag, exportadas en formato .pcd mediante el paquete ROS_PCL y enviadas a la base
de datos de manera íntegra. Finalmente, se incluyó la visualización en tiempo real con
RViz como parte de la validación, comprobando que el usuario pudiera observar de
inmediato el resultado de forma interactiva y los datos persistieran en el sistema.
De esta forma, las pruebas de integración confirmaron la correcta interacción entre los
distintos subsistemas de adquisición, asegurando que la configuración desde la interfaz
gráfica se refleje en un flujo de datos confiable y documentado desde el sensor hasta la
base de datos.
4.2.3. Procesamiento de datos.
Elmódulodeprocesamientodedatostienecomofinalidadintegraryalinearlasnubesde
puntos adquiridas en un único marco de referencia global. Para ello, se implementaron
herramientas que permiten al usuario configurar y ejecutar los algoritmos de registro,
de modo que cada nube individual sea transformada progresivamente hasta conformar
un modelo tridimensional integral.
El proceso de alineación se estructura en tres etapas principales: la extracción de des-
criptores mediante FPFH, la estimación inicial de la transformación con SAC-IA y el
ajuste fino utilizando ICP. Estos algoritmos están integrados en un servicio de ROS y
permiten manejar múltiples intentos de registro en una misma sesión, ya que la calidad
del resultado depende directamente de la parametrización definida por el usuario.
Adicionalmente, el módulo ofrece métodos de visualización que facilitan la comparación
entre pares de nubes, lo que permite verificar la precisión de las transformaciones,
comprobando que estas sean utilizables en etapas posteriores de reconstrucción. Debido
a que el proceso de registro suele ser costoso computacionalmente costoso, se integró
una herramienta capaz de modificar únicamente un registro individual con su nube
anterior.
De esta forma, es posible parametrizar un registro laxo sobre el conjunto de todas
las nubes de puntos y mejorar únicamente los registros que requieran parámetros más
estrictos. El usuario puede visualizar qué registro resultaron no satisfactorios y reiniciar
el proceso con parámetros diferentes en esa única nube.
70

|     |     |        |     |                | Universidad |     |                 | del Valle |     |          |     |     |
| --- | --- | ------ | --- | -------------- | ----------- | --- | --------------- | --------- | --- | -------- | --- | --- |
|     |     |        |     |                |             | –3D | Mapper–         |           |     |          |     |     |
|     |     | PRUEBA |     | DE INTEGRACIÓN |             |     | - PROCESAMIENTO |           |     | DE DATOS |     |     |
6. El aplicativo permitirá especificar los parámetros del algoritmo para el registro
Requerimiento
|     |     |     | de las | nubes | de puntos.      |     | Estos | son:       | Distancia | mínima de    | muestreo, | distancia |
| --- | --- | --- | ------ | ----- | --------------- | --- | ----- | ---------- | --------- | ------------ | --------- | --------- |
|     |     |     | máxima | de    | correspondencia |     |       | y cantidad | de        | iteraciones. |           |           |
7. El aplicativo combinará las nubes de puntos almacenadas en la Base de Datos
|      |           |     | de cada     | escaneo |           | individual | a   | través | del algoritmo | de registro | SAC-IA. |     |
| ---- | --------- | --- | ----------- | ------- | --------- | ---------- | --- | ------ | ------------- | ----------- | ------- | --- |
| Tipo | de Prueba |     | Integración |         |           |            |     |        |               |             |         |     |
|      | Hardware  |     | Computador  |         | portatil. |            |     |        |               |             |         |     |
Requerido
| Software | Requerido |     | Aplicación |     | 3d Mapper |     | instalada. |     |     |     |     |     |
| -------- | --------- | --- | ---------- | --- | --------- | --- | ---------- | --- | --- | --- | --- | --- |
Objetivo del Permitir que el usuario configure los parámetros de los algoritmos de registro y
requerimiento garantizar que el sistema sea capaz de alinear y combinar correctamente las
|     |     |     | nubes         | de puntos |     | almacenadas |     | en la | base | de datos. |     |     |
| --- | --- | --- | ------------- | --------- | --- | ----------- | --- | ----- | ---- | --------- | --- | --- |
|     |     |     | PROCESAMIENTO |           |     |             | DE  | DATOS | DE   | LA SESIÓN |     |     |
Objetivo de la Comprobar que el aplicativo realiza el proceso de registro y combinación de
|     | prueba |     | nubes    | de puntos |            | utilizando | los        | algoritmos |           | planteados. |     |     |
| --- | ------ | --- | -------- | --------- | ---------- | ---------- | ---------- | ---------- | --------- | ----------- | --- | --- |
|     |        |     | 1.Inicar | el        | aplicativo | en         | la pestaña |            | Registro. |             |     |     |
2. Seleccionar "Sesion", .Open.en el menu superior y seleccionar la sesión actual.
|     |     |     | 3. Seleccionar |     | Nuevo     | Registro. |           |     |     |     |     |     |
| --- | --- | --- | -------------- | --- | --------- | --------- | --------- | --- | --- | --- | --- | --- |
|     |     |     | 4. Ingresar    |     | el nombre | del       | Registro. |     |     |     |     |     |
5. Ingresar datos en los campos de configuración de registro para FPFH, SAC-IA
y ICP.
Procedimiento
|     |     |     | 6. Seleccionar   |     | el           | botón        | "Guardar". |           |          |                       |              |     |
| --- | --- | --- | ---------------- | --- | ------------ | ------------ | ---------- | --------- | -------- | --------------------- | ------------ | --- |
|     |     |     | 7. Seleccionar   |     | Iniciar      | Registro     |            |           |          |                       |              |     |
|     |     |     | 8. Terminar      |     | el registro. |              |            |           |          |                       |              |     |
|     |     |     | 9. Verificar     |     | Registros.   |              |            |           |          |                       |              |     |
|     |     |     | 10. Corregir     |     | Registros    |              | erróneos.  |           |          |                       |              |     |
|     |     |     | 11. Concatenar   |     | Nube.        |              |            |           |          |                       |              |     |
|     |     |     | 12. Visualizar   |     | nube         | concatenada. |            |           |          |                       |              |     |
|     |     |     | 1. Despliegue    |     | de           | la interfaz  | gráfica    |           | sobre    | la sección Registro". |              |     |
|     |     |     | 2. Despliegue    |     | de           | la interfaz  | con        | la sesión |          | seleccionada.         |              |     |
|     |     |     | 3. Levantamiento |     |              | de un        | recuadro   | para      | escribir | el nombre             | de Registro. |     |
|     |     |     | 4. Selección     |     | del registro |              | en la      | ventana.  |          |                       |              |     |
|     |     |     | 5. Permitir      |     | el Ingreso   | de           | datos      | acordes   | a        | cada campo.           |              |     |
6. N/A.
| Resultado | esperado |     |                   |     |            |                 |                |     |           |       |     |     |
| --------- | -------- | --- | ----------------- | --- | ---------- | --------------- | -------------- | --- | --------- | ----- | --- | --- |
|           |          |     | 7. Cambio         |     | en la      | barra           | de carga       | del | registro. |       |     |     |
|           |          |     | 8. Notificación   |     | de         | la finalización |                | del | proceso.  |       |     |     |
|           |          |     | 9. Visualizar     |     | Registros  |                 | seleccionados. |     |           |       |     |     |
|           |          |     | 10. Ventana       |     | de Reincio |                 | de registro    |     | para ese  | item. |     |     |
|           |          |     | 11. Notificación  |     | de         | la finalización |                | del | proceso.  |       |     |     |
|           |          |     | 12. Visualización |     |            | de la           | nube.          |     |           |       |     |     |
71

|     | 2. Inicio    | del aplicativo | en           | la pestaña | Registro" |
| --- | ------------ | -------------- | ------------ | ---------- | --------- |
|     | 4. Selección |                | del registro | en la      | ventanan  |
Resultado
Obtenido
| 5. Permitir | el  | Ingreso | de datos | acordes | a cada campo. |
| ----------- | --- | ------- | -------- | ------- | ------------- |
72

| 9. Visualizar | Registros         | seleccionados. |                |
| ------------- | ----------------- | -------------- | -------------- |
| 10. Ventana   | de Reincio        | de registro    | para ese item. |
|               | 12. Visualización | de la          | nube.          |
La prueba de integración del módulo de procesamiento de datos permitió comprobar
73

que el aplicativo cumple con los requerimientos establecidos. El sistema posibilita la
configuración de los parámetros de FPFH, SAC-IA e ICP, ejecuta el registro de las
nubes de puntos y concatena los resultados en un marco global coherente. Además, se
verificó que el usuario puede identificar registros con alineación deficiente, reiniciar el
proceso con parámetros ajustados y visualizar la nube final. Con ello, se confirma que
el módulo ofrece un flujo flexible para el procesamiento de los datos adquiridos.
| 4.2.4. Presentación | de  | datos |     |     |     |
| ------------------- | --- | ----- | --- | --- | --- |
El módulo de presentación de datos constituye la fase final del flujo de trabajo, en la
cual se integran y documentan los resultados obtenidos durante la sesión de escaneo.
Desde esta sección, el usuario puede generar un informe en formato PDF que resume
toda la información de la sesión y exportar la superficie tridimensional reconstruida en
formato .ply, lo que facilita su utilización en otros entornos de visualización y análisis.
La interfazpermitegestionar los registros almacenados,visualizar sus valores deFitness
Score yconcatenarlasnubesenunúnicoconjuntodedatos,apartirdelcualsegenerala
reconstrucción de la superficie. Esta se lleva a cabo mediante el algoritmo Ball Pivoting.
|     |     | Universidad | del | Valle |     |
| --- | --- | ----------- | --- | ----- | --- |
–3D Mapper–
|     | PRUEBA | DE INTEGRACIÓN | - PRESENTACIÓN |     | DE DATOS |
| --- | ------ | -------------- | -------------- | --- | -------- |
1. El aplicativo permitirá visualizar las nubes de puntos registradas a través de
Requerimiento
un mapa 3D interactivo generado con base en un método de reconstrucción de
superficie.
| Tipo de Prueba | Integración |           |     |     |     |
| -------------- | ----------- | --------- | --- | --- | --- |
| Hardware       | Computador  | portatil. |     |     |     |
Requerido
| Software Requerido | Aplicación | 3d Mapper | instalada. |     |     |
| ------------------ | ---------- | --------- | ---------- | --- | --- |
Objetivo del Garantizar que el aplicativo permita visualizar las nubes de puntos registradas y
requerimiento exportar los resultados en formatos estándar, generando tanto un mapa
tridimensional reconstruido como un informe en PDF con la información de la
|     | sesión | y los registros | asociados. |       |     |
| --- | ------ | --------------- | ---------- | ----- | --- |
|     |        | PRESENTACIÓN    | DE         | DATOS |     |
Objetivo de la Verificar que el módulo de presentación de datos integra correctamente la
prueba información de los registros, permite la generación de la superficie 3D mediante
el algoritmo Ball Pivoting y exporta satisfactoriamente tanto la malla en formato
|     | .ply           | como el informe   | en formato    | PDF.              |     |
| --- | -------------- | ----------------- | ------------- | ----------------- | --- |
|     | 1. Seleccionar | la sesión         | y el registro | correspondientes. |     |
|     | 2. Oprimir     | el botón exportar | malla.        |                   |     |
|     | 3. Seleccionar | el path           | de salida.    |                   |     |
|     | 4. Generación  | del mapa.         |               |                   |     |
Procedimiento
|     | 5. Seleccionar | el botón    | Exportar Informe. |      |     |
| --- | -------------- | ----------- | ----------------- | ---- | --- |
|     | 6. Seleccionar | el path     | de salida.        |      |     |
|     | 7. Generación  | del informe | en formato        | PDF. |     |
74

|     |     | 1. Despliegue |     | de la interfaz | gráfica      | sobre | la sección  | "Mapa".        |     |
| --- | --- | ------------- | --- | -------------- | ------------ | ----- | ----------- | -------------- | --- |
|     |     | 2. Despliegue |     | de una ventana | de selección |       | de archivos | y directorios. |     |
3. N/A
|           |          | 4. Visulización |     | del mapa       | y el archivo | existente. |             |                |     |
| --------- | -------- | --------------- | --- | -------------- | ------------ | ---------- | ----------- | -------------- | --- |
| Resultado | esperado |                 |     |                |              |            |             |                |     |
|           |          | 5. Despliegue   |     | de una ventana | de selección |            | de archivos | y directorios. |     |
6. N/A
|     |     | 7. Visualización |               | del informe     | y al archivo |         | existente.   |            |         |
| --- | --- | ---------------- | ------------- | --------------- | ------------ | ------- | ------------ | ---------- | ------- |
|     |     |                  | 1. Despliegue | de              | la interfaz  | gráfica | sobre        | la sección | "Mapa". |
|     |     |                  |               | 4. Visulización | del          | mapa    | y el archivo | existente. |         |
Resultado
Obtenido
|     |     |     | 7.  | Visualización | del | informe | y al | archivo existente. |     |
| --- | --- | --- | --- | ------------- | --- | ------- | ---- | ------------------ | --- |
La prueba de integración del módulo de presentación de datos permitió comprobar
que el sistema cumple con lo requerido. El aplicativo visualiza las nubes de puntos
registradas, genera la superficie tridimensional a partir de la concatenación de registros
y exporta correctamente los resultados en los formatos .ply y PDF, asegurando la
| disponibilidad | de los | productos | finales | de la | sesión. |     |     |     |     |
| -------------- | ------ | --------- | ------- | ----- | ------- | --- | --- | --- | --- |
75

| 4.3. | Pruebas | de Campo |     |     |     |     |     |
| ---- | ------- | -------- | --- | --- | --- | --- | --- |
Con el fin de evaluar el desempeño del sistema en escenarios reales, se realizaron dos
pruebas de campo: una en interiores y otra en exteriores. Estos ensayos tuvieron como
objetivo validar la capacidad del sistema para adquirir, registrar y reconstruir nubes
de puntos en condiciones distintas de iluminación, espacio y presencia de obstáculos
dinámicos. A continuación, se describen los resultados más relevantes de cada entorno.
Cabe resaltar que todas las prubeas fueron realizadas con un computador portatil. Las
| características | de     | este computador       |            | se muestran |       | en         | 4.5.          |
| --------------- | ------ | --------------------- | ---------- | ----------- | ----- | ---------- | ------------- |
|                 | Tabla  | 4.5. Especificaciones |            |             | del   | computador | de la prueba. |
|                 |        |                       | Hardware   |             |       |            | Valor         |
|                 |        |                       | CPU        |             |       | 4 Núcleos  | @ 2.70        |
|                 |        |                       | Procesador |             | Inter | Core       | i7-7500U      |
|                 |        |                       | Memoria    |             |       | 12         | GB            |
|                 |        | Almacenamiento        |            |             |       | 512        | GB            |
| 4.3.1.          | Prueba | en interiores         |            |             |       |            |               |
La primera prueba se llevó a cabo en el segundo piso de la Escuela de Ingeniería Elec-
trónica. El tiempo de recolección de datos fue de considerable extensión y se registró
un costo computacional elevado durante el procesamiento de las nubes. No obstante,
el sistema mostró un buen comportamiento en la adquisición y registro de los datos en
| espacios | cerrados. |     |     |     |     |     |     |
| -------- | --------- | --- | --- | --- | --- | --- | --- |
El proceso inició el primero de julio a las 9:30 p.m. y se realizó el escaneo durante 25
minutos.Elprocesoderegistrofueextensodebidoaqueserequirióunaparametrización
| rigurosa | del algortimo | para | lograr | una | alineación | correcta. |     |
| -------- | ------------- | ---- | ------ | --- | ---------- | --------- | --- |
Cabe anotar que durante la prueba se encontraban estudiantes en una de las mesas
del lugar, lo que generó distorsiones en esa zona de la nube de puntos al momento
de la alineación. Este hecho sugiere la pertinencia de implementar en trabajos futuros
un módulo de SLAM con mapas de ocupación, que permita identificar y gestionar
| obstáculos | dinámicos | durante | el  | escaneo. |     |     |     |
| ---------- | --------- | ------- | --- | -------- | --- | --- | --- |
Las figuras 4.1 y 4.2 muestra un ejemplo de pares de escaneo con una alineación exitosa.
76

Figura 4.1. Dos nube de puntos alineadas del inicio del escaneo al interior.
Figura 4.2. Dos nube de puntos alineadas en un tramo intermedio del escaneo al
interior.
Para validar la calidad de la alineación, la figura 4.3 muestra el puntaje de registro en
función del escaneo.
77

|     | Figura | 4.3. Puntaje | de  | escaneos | del registro | al interior. |
| --- | ------ | ------------ | --- | -------- | ------------ | ------------ |
En la Figura 4.4 se presenta la nube de puntos generada. De igual forma la figura 4.5
| muestra | el mapa de | la superficie | generado. |          |           |                |
| ------- | ---------- | ------------- | --------- | -------- | --------- | -------------- |
|         | Figura     | 4.4. Nube     | de puntos | obtenida | en prueba | de interiores. |
78

Figura 4.5. Mapa 3D obtenido en prueba de interiores.
Las páginas que siguen presentan el informe exportado correspondiente a la sesión
de adquisición y registro del entorno interior del segundo piso del edificio E52 de la
Universidad del Valle. El informe está estructurado en cuatro partes: (1) Información
General, (2) Parámetros del Escaneo, (3) Parámetros del Registro y (4) Visualización
Final, donde se detallan los datos ingresados, los parámetros configurados, la cantidad
de nubes escaneadas, datos estadísticos del resultado del registro y el número de puntos
y triángulos obtenidos en la nube de puntos y en la malla, respectivamente.
79

3D Mapper
Reporte de Sesión Mesitas – Registro de Nube de Puntos
1. Información General
Nombre del
Juan Pablo Orozco
operador
Número de
3143114768
teléfono
Email juan.orozco.rios@correounivalle.edu.co
Fecha 2025-07-01
Hora 21:30:00
Departamento Valle del Cauca
Ciudad Cali
Dirección Calle 13 # 100 - 00
Nombre del
Exterior edificio E55.
lugar
Se realiza la medición en horas de la noche para asegurar una baja afluencia de personas.
Descripción Condiciones climáticas normales. Se va a realizar el escaneo del exterior del edicio E55 de la
escuela de ingeniería eléctrica y electrónica.
2. Parámetros del Escaneo
Parámetro Valor
Puerto Serial /dev/ttyACM0
ID del sensor
Ángulo mínimo None
Ángulo máximo None
Parámetro Valor
Puerto Serial /dev/ttyUSB0
Velocidad de rotación 0.4
Baud Rate 57142
Ángulo máximo 92
Ángulo mínimo -92
Pausa 0.1
Parámetro Nube
Máxima cantidad de nubes en el buffer 2000
Escaneo Contínuo 0
Tiempo entre escaneos 10

3.	Parámetros	del	Registro
|                                               |     | Parámetro |     |     | Valor |
| --------------------------------------------- | --- | --------- | --- | --- | ----- |
| Tamaño	del	voxel	de	submuestreo               |     |           |     |     | 0.07  |
| Radio	de	generación	de	normales	de	superficie |     |           |     |     | 0.15  |
| Radio	de	búsqueda	de	características          |     |           |     |     | 0.3   |
|                                               |     | Parámetro |     |     | Valor |
| Distancia	mínima	entre	muestras               |     |           |     |     | 0.5   |
| Distancia	máxima	de	correspondencia           |     |           |     |     | 0.2   |
| Máximo	número	de	iteraciones                  |     |           |     |     | 5000  |
|                                               |     | Parámetro |     |     | Valor |
Distnacia	máxima	de	correspondencia
| Máximo	número	de	iteraciones    |     |     |     |     | 5000  |
| ------------------------------- | --- | --- | --- | --- | ----- |
| Tolerancia	de	la	transformación |     |     |     |     | 1e-07 |
| Umbral	de	convergencia          |     |     |     |     | 1e-07 |
3.	Resultados
|                          | Resultado |     |        |          | Valor |
| ------------------------ | --------- | --- | ------ | -------- | ----- |
| Tiempo	total	de	escaneos |           |     |        | 00:25:37 |       |
| Número	de	escaneos       |           |     |        | 41       |       |
|                          | Resultado |     | SAC-IA |          | ICP   |
Puntaje	Promedio	de	registro 0.023705459438355232 0.3584226476619156
| Puntaje	mínimo	de	registro |     | 0.0      |     | 0.0     |     |
| -------------------------- | --- | -------- | --- | ------- | --- |
| Puntaje	maximo	de	registro |     | 0.149774 |     | 5.17635 |     |
4.	Visualización	Final
|                                   | Resultado |     |     |         | SAC-IA |
| --------------------------------- | --------- | --- | --- | ------- | ------ |
| Cantidad	de	puntos	en	el	registro |           |     |     | 1165489 |        |
| Cantidad	de	triángulos            |           |     |     | 1196230 |        |
Reporte	generado	automáticamente	por	la	herramienta	de	alineación	3D	|

4.3.2. Prueba en exteriores
La segunda prueba se desarrolló en un espacio abierto, donde igualmente se reportó un
tiempo extenso de adquisición de datos y un mayor volumen de información recolectada
en comparación con la prueba en interiores. Se anexan en los apéndices los reportes
completos, junto con las superficies reconstruidas y las nubes de puntos obtenidas.
El proceso inició el primero de agosto a las 6:30 p.m. y se realizó el escaneo durante 32
minutos.Elprocesoderegistrofuesatisfactorioyrequiriódepocasmejorasindividuales
en el registro. Sin embargo, el registro global requirió un tiempo de 26 horas de proce-
samiento. Si bien, se considera un proceso de registro de 76 nubes de puntos en total,
el tiempo de procesamiento y el costo de cómputo representan una gran oportunidad
de mejora sobre el sistema implementado.
En este escenario no fue posible realizar una comparación directa con otro sistema de
mapeotridimensional,porloquenosedimensionóelerrorabsolutodelareconstrucción.
Sin embargo, los valores de fitness score reportados en el proceso de registro fueron
satisfactorios, evidenciando que el sistema logra un alineamiento correcto incluso en
entornos amplios y con condiciones ambientales distintas.
Es importante señalar que el tiempo de procesamiento puede variar significativamente
en función de los parámetros seleccionados para los algoritmos de registro. En escena-
rios con configuraciones estrictas o con un alto número de nubes de puntos, el proceso
puede tardar varias horas en completarse, lo que representa un costo computacional
considerable. Por este motivo, se incluyó la posibilidad de reparametrizar y procesar
únicamente registros individuales, optimizando así los tiempos de ejecución sin com-
prometer la calidad del modelo final.
Las figuras 4.6 y 4.7 muestra un ejemplo de pares de escaneo con una alineación exitosa
en el entorno exterior.
82

Figura 4.6. Dos nube de puntos alineadas del inicio del escaneo al exterior del edificio.
Figura 4.7. Dos nube de puntos alineadas en un tramo intermedio del escaneo al
exterior del edificio.
Para validar la calidad de la alineación, la figura 4.8 muestra el puntaje de registro en
función del escaneo.
83

|     | Figura | 4.8. Puntaje | de escaneos | del registro | al exterior. |
| --- | ------ | ------------ | ----------- | ------------ | ------------ |
Las Figuras 4.9 y 4.10 muestra un ejemplo de la nube de puntos obtenida en exteriores
| y la superficie | generada    | a partir de    | ella.    |           |                |
| --------------- | ----------- | -------------- | -------- | --------- | -------------- |
|                 | Figura 4.9. | Nube de puntos | obtenida | en prueba | de exteriores. |
84

Figura 4.10. Mapa 3D obtenido en prueba de exteriores del exterior del edifcio E53 de
la escuela de Ingeniería eléctrica y electrónica de la univerisidad del Valle.
A continuación, se presenta el informe exportado correspondiente a la sesión de adquisi-
ción y registro del entorno exterior edificio E53, siguiendo la misma estructura descrita
anteriormente: (1) Información General, (2) Parámetros del Escaneo, (3) Parámetros
del Registro y (4) Visualización Final. Este informe muestra los datos específicos del
escenario exterior y los resultados obtenidos en dicho entorno.
85

3D Mapper
Reporte de Sesión Exterior E55 – Registro de Nube de Puntos
1. Información General
Nombre del
Juan Pablo Orozco
operador
Número de
3143114768
teléfono
Email juan.orozco.rios@correounivalle.edu.co
Fecha 2025-08-01
Hora 18:30:00
Departamento Valle del Cauca
Ciudad Cali
Dirección Calle 13 # 100 - 00
Nombre del
Exterior edificio E55.
lugar
Se realiza la medición en horas de la noche para asegurar una baja afluencia de personas.
Descripción Condiciones climáticas normales. Se va a realizar el escaneo del exterior del edicio E53 de la
escuela de ingeniería eléctrica y electrónica.
2. Parámetros del Escaneo
Parámetro Valor
Puerto Serial /dev/ttyACM0
ID del sensor
Ángulo mínimo None
Ángulo máximo None
Parámetro Valor
Puerto Serial /dev/ttyUSB0
Velocidad de rotación 0.4
Baud Rate 57142
Ángulo máximo 92
Ángulo mínimo -92
Pausa 0.1
Parámetro Nube
Máxima cantidad de nubes en el buffer 2000
Escaneo Contínuo 0
Tiempo entre escaneos 10

3.	Parámetros	del	Registro
|                                               |     | Parámetro |     |     | Valor |
| --------------------------------------------- | --- | --------- | --- | --- | ----- |
| Tamaño	del	voxel	de	submuestreo               |     |           |     |     | 0.08  |
| Radio	de	generación	de	normales	de	superficie |     |           |     |     | 0.3   |
| Radio	de	búsqueda	de	características          |     |           |     |     | 0.6   |
|                                               |     | Parámetro |     |     | Valor |
| Distancia	mínima	entre	muestras               |     |           |     |     | 0.5   |
| Distancia	máxima	de	correspondencia           |     |           |     |     | 0.3   |
| Máximo	número	de	iteraciones                  |     |           |     |     | 8000  |
|                                               |     | Parámetro |     |     | Valor |
Distnacia	máxima	de	correspondencia
| Máximo	número	de	iteraciones    |     |     |     |     | 8000  |
| ------------------------------- | --- | --- | --- | --- | ----- |
| Tolerancia	de	la	transformación |     |     |     |     | 1e-07 |
| Umbral	de	convergencia          |     |     |     |     | 1e-07 |
3.	Resultados
|                          | Resultado |     |        |          | Valor |
| ------------------------ | --------- | --- | ------ | -------- | ----- |
| Tiempo	total	de	escaneos |           |     |        | 00:32:20 |       |
| Número	de	escaneos       |           |     |        | 78       |       |
|                          | Resultado |     | SAC-IA |          | ICP   |
Puntaje	Promedio	de	registro 0.02352759150119546 0.29964344683461464
| Puntaje	mínimo	de	registro |     | 0.0       |     | 0.0    |     |
| -------------------------- | --- | --------- | --- | ------ | --- |
| Puntaje	maximo	de	registro |     | 0.0731288 |     | 2.6819 |     |
4.	Visualización	Final
|                                   | Resultado |     |     |         | SAC-IA |
| --------------------------------- | --------- | --- | --- | ------- | ------ |
| Cantidad	de	puntos	en	el	registro |           |     |     | 2180986 |        |
| Cantidad	de	triángulos            |           |     |     | 443872  |        |
Reporte	generado	automáticamente	por	la	herramienta	de	alineación	3D	|

4.4. Conclusiones
Las pruebas de integración permitieron verificar que los distintos módulos de la apli-
cación funcionan de manera conjunta y coherente, garantizando el flujo completo de la
información desde la adquisición hasta la presentación de los resultados. En particular,
se comprobó que el sistema permite el ingreso de metadatos de las sesiones, la confi-
guración y ejecución del escaneo, el procesamiento mediante los algoritmos de registro
(FPFH, SAC-IA e ICP) y la exportación de los productos finales en formatos estándar
(.pdf, .ply). No obstante, se evidenció que el procesamiento puede demandar tiempos
extensos —incluso de varias horas— dependiendo de los parámetros seleccionados, lo
queconstituyeunalimitaciónanivelcomputacionalquedebeserconsideradaenfuturas
optimizaciones.
Por su parte, las pruebas de campo confirmaron que el sistema es capaz de operar
en condiciones reales, tanto en interiores como en exteriores. En interiores se logró
una adquisición confiable de datos, aunque se observaron distorsiones asociadas a la
presencia de personas en movimiento, lo cual sugiere la necesidad de incorporar técnicas
deSLAMparagestionarobstáculosdinámicos.Enexteriores,sibienelvolumendedatos
y los tiempos de adquisición fueron mayores, se obtuvieron resultados satisfactorios en
las métricas de registro, demostrando la robustez del sistema en escenarios abiertos.
Se pudo notar un diferencia en los resultados del registro entre las pruebas al interior y
el exterior. Debido a que en el espacio interior había una mayor densidad de puntos por
cada escaneo, existía una mayor probabilidad de obtener una transformación cercana al
resultado esperado, pero no completamente satisfactoria. Esto se reflejó en la necesidad
de repetir el registro de pares de nubes en varias ocasiones. En cambio, en el registro
del registro exterior, las nubes presentaban agrupaciones de puntos por zonas y existía
una mayor cantidad de espacio vacío, por ende habían mejores condiciones para obtener
una alineación de buena calidad.
En conjunto, las pruebas validaron que el sistema cumple con los objetivos propues-
tos, ofreciendo una herramienta funcional y flexible para la adquisición, procesamiento
y reconstrucción de nubes de puntos tridimensionales. Al mismo tiempo, se identifi-
caron oportunidades de mejora orientadas a optimizar el rendimiento y ampliar sus
capacidades en entornos dinámicos y de mayor escala.
88

5. CONCLUSIONES Y TRABAJO FUTURO
“La esperanza es el sueño del hombre despierto.”
Aristóteles
5.1. Conclusiones
El desarrollo del aplicativo portable para la creación de mapas 3D con sensores láser
permitió cumplir los objetivos planteados en la fase inicial del proyecto. Se logró diseñar
e implementar un sistema capaz de capturar, registrar y procesar nubes de puntos en
entornos interiores y exteriores, integrando una interfaz gráfica de usuario y módulos
independientes bajo ROS. La validación mediante pruebas de integración y de campo
evidenció que la herramienta cumple con los objetivos de adquisición, procesamiento y
presentación de datos.
El desarrollo del aplicativo portable para la creación de mapas 3D con sensores láser dio
lugar a una solución completa y funcional que integra, las fases de adquisición, registro,
procesamiento y visualización de datos tridimensionales. La revisión del estado del arte
permitió construir un fundamento técnico sólido, identificando tecnologías, algoritmos y
metodologías que sirvieron como base para una implementación robusta. La indagación
de antecedentes permitió aterrizar una base sólida referente a técnicas de alineación
3D, adquisición de datos en tiempo real y fuera de línea, y técnicas avanzadas como
segmentación de objetos. El análisis de referentes nacionales e internacionales evidenció
un contraste significativo entre el contexto nacional y el internacional. En Colombia, las
aplicaciones con sensores LiDAR se han orientado principalmente a técnicas de locali-
zación y mapeo simultáneo (SLAM) para navegación autónoma, sin alcanzar soluciones
integrales de reconstrucción 3D. A nivel internacional, por el contrario, se han consoli-
dado marcos de trabajo maduros que integran múltiples sensores, algoritmos robustos,
como los basados en RANSAC, mejoras a los algoritmos ya implementados y técnicas
avanzadas de segmentación y optimización, incluso en tiempo real.
Basado en lo consultado en el marco teórico, se seleccionaron los algoritmos de registro
Sample Consensus Initial Alignment (SAC-IA) e Iterative Closest Point (ICP) como
parte fundamental del proceso de alineación de nubes de puntos. Estos algoritmos,
ampliamente utilizados en aplicaciones de reconstrucción 3D, fueron implementados
mediante la Point Cloud Library (PCL), lo que permitió aprovechar su eficiencia y
robustez, integrando de forma efectiva las técnicas teóricas revisadas con herramientas
de software libre para garantizar resultados consistentes en la etapa de registro.
El diseño modular del sistema integró requerimientos funcionales organizados en torno
a la gestión de metadatos,la adquisición de datos mediante el paquete Spin Hokuyo,
el procesamiento de la información mediante técnicas de registro, y la presentación de
89

resultados a través de la exportación de superficies reconstruidas e informes. El proceso
se desarrolló sobre la plataforma ROS y fue complementado con la encapsulación en
contenedores, asegurando la operación del Hardware utilizado. Así mismo, la interfaz
gráfica desarrollada aporta una capa de usabilidad que favorece la interacción con el
sistema, simplificando procesos de configuración, procesamiento y visualización.
Uno de los principales desafíos afrontados fue debido al estado desactualizado del pa-
quete Spin Hokuyo, lo que obligó a desplegar los módulos en contenedores para asegurar
la compatibilidad con las antiguas versiones de los controladores de los fabricantes. Es-
ta estrategia no solo permitió superar limitaciones de dependencia, sino que también
constituyó una buena práctica para otros desarrollos del campo, al evidenciar un primer
paso hacia la capacidad de ejecutar estos sistemas de forma interoperable y portable
en diferentes plataformas, reduciendo la dependencia del sistema operativo local del
equipo host y sentando las bases para una futura independencia del entorno.
Las pruebas realizadas, tanto de integración como en campo, mostraron que la herra-
mienta es capaz de capturar datos precisos, procesarlos adecuadamente y generar repre-
sentaciones tridimensionales fiables del entorno. Estos resultados validan la efectividad
de los algoritmos implementados y la solidez del diseño planteado. Al mismo tiempo,
se identificaron áreas de mejora, como la alta demanda computacional del proceso de
registro, lo que abre camino hacia futuras optimizaciones.
Otro aporte relevante consiste en considerar el mapa tridimensional generado no solo
como un fin en sí mismo, sino como la base para la construcción de un mapa de ocu-
pación estático, el cual pueda integrarse en etapas posteriores de procesamiento SLAM
para detallar con mayor precisión la representación del entorno. De igual manera, se
identificó la necesidad de validar la portabilidad de la malla resultante, asegurando su
utilización en diferentes plataformas y aplicaciones externas.
En resumen, este trabajo evidencia que es posible implementar una solución portable
para la generación de mapas 3D a partir de sensores láser, cumpliendo con los requeri-
mientos planteados y estableciendo un marco sólido para investigaciones y desarrollos
futuros.
5.2. Trabajo futuro
En cuanto al procesamiento, el algoritmo de registro implementado, aunque funcional,
presentó un costo computacional elevado frente a la densidad de las nubes tratadas.
Como línea de trabajo futuro, se recomienda:
1. Explorar la incorporación de redes neuronales y algoritmos entrenados para au-
tomatizar y acelerar la alineación de nubes de puntos.
2. Implementaresquemasderegistrosimultáneo,quepermitanprocesarvariasnubes
en paralelo, reduciendo significativamente los tiempos de cálculo.
90

3. Considerar el mapa tridimensional generado como base para mapas de ocupación
estáticos, integrables en etapas posteriores de procesamiento SLAM, incremen-
tando la precisión en la representación del entorno.
4. Realizar el desarrollo de paquetes más actualizados para el proceso de adquisi-
ción de datos utilizando los últimos drivers y paquetes proporcionados por los
fabricantes.
Estas proyecciones buscan consolidar y extender el trabajo realizado, aportando al
desarrollo de soluciones más robustas, eficientes y aplicables a un espectro más amplio
de aplicaciones tecnológicas.
91

BIBLIOGRAFÍA
[1] Filip Rooms. Point Clouds 6 - Scan-to-BIM - Bricsys CAD Blog, apr 2019. 6, 8
[2] EIWAA. LiDAR Scanning Services I Revit BIM Modeling I Revit Architecture. 6,
9
[3] Ying He, Jun Yang, Xingming Hou, Shiyan Pang, and Jia Chen. Icp registration
with dca descriptor for 3d point clouds. Optics Express, 29:20423, 6 2021. 6, 24
[4] Radu Bogdan Rusu, Nico Blodow, and Michael Beetz. Fast Point Feature Histo-
grams (FPFH) for 3D Registration. pages 3212–3217, 2009. 6, 24, 28, 29, 34
[5] Radu Bogdan Rusu and Steve Cousins. About point cloud library. disponible en
https://pointclouds.org/about/#open. 6, 34
[6] Harold F. Murcia and Cristian F. Rubio. A Comparison of LiDAR Odometry and
Mapping Techniques. In Proceedings of the 2021 IEEE 5th Colombian Conference
on Automatic Control, CCAC 2021, pages 192–197. Institute of Electrical and
Electronics Engineers Inc., 2021. 8, 15, 16
[7] ChenBinjin,YaoShouyan,YuXin,JiangQichen,andLiXin. ANovelconstruction
quality control and management method based on bim and 3D laser scanning
technology. In 2018 International Conference on 3D Immersion, IC3D 2018 -
Proceedings. Institute of Electrical and Electronics Engineers Inc., mar 2018. 8
[8] Qian Wang, Yi Tan, and Zhongya Mei. Computational methods of acquisition
and processing of 3d point cloud data for construction applications. Archives of
Computational Methods in Engineering, 27:479–499, 4 2020. 8, 22, 23, 31, 32
[9] ChenBinjin,YaoShouyan,YuXin,JiangQichen,andLiXin. ANovelconstruction
quality control and management method based on bim and 3D laser scanning
technology. In 2018 International Conference on 3D Immersion, IC3D 2018 -
Proceedings. Institute of Electrical and Electronics Engineers Inc., 2018. 8, 9
[10] Open Robotics. spin_hokuyo - ros wiki, 2017. 8
[11] BreynerPosso-Bautista,EvalBladimirBacca-Cortés,andEduardoCaicedo-Bravo.
Autonomous vehicle localization method based on an extended Kalman filter
and geo-referenced landmarks. Revista de Investigación, Desarrollo e Innovación,
12(1):121–136, feb 2022. 9
[12] David Szajowicz Schueftan, M. Julian Colorado, and Ivan F.Mondragon Bernal.
Indoor mapping using SLAM for applications in Flexible Manufacturing Systems.
In 2015 IEEE 2nd Colombian Conference on Automatic Control, CCAC 2015 -
Conference Proceedings, 2015. 9
92

[13] Jingdao Chen and Yong K. Cho. Real-time 3D mobile mapping for the built
environment. In ISARC 2016 - 33rd International Symposium on Automation and
| Robotics | in  | Construction, |     | pages 226–233, |     | apr | 2016. 9, | 15, 17 |     |
| -------- | --- | ------------- | --- | -------------- | --- | --- | -------- | ------ | --- |
[14] Hernán Porras, Jhon Jairo Cáceres, and Elver Omar Gallo. Three-dimensional ur-
ban models generated from point clouds of a terrestrial laser scanner. 134(41):134–
| 153, 2014. | 9   |     |     |     |     |     |     |     |     |
| ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
[15] Takafumi Taketomi, Hideaki Uchiyama, and Sei Ikeda. Visual SLAM algorithms:
| A survey | from | 2010 | to 2016, | 2017. | 10  |     |     |     |     |
| -------- | ---- | ---- | -------- | ----- | --- | --- | --- | --- | --- |
[16] JakobIglhaut,CarlosCabo,StefanoPuliti,LiviaPiermattei,JamesO’connor,Jac-
queline Rosette, A Ac Uk, and Gonzalo Gutiérrez Quirós. Structure from Motion
| Photogrammetry |     | in  | Forestry: | a Review. |     | 2019. | 10  |     |     |
| -------------- | --- | --- | --------- | --------- | --- | ----- | --- | --- | --- |
[17] Sofía Falip and Daniel Del Cogliano. Generation of 3d point clouds with terrestrial
laser scanner: Georeferencing and quality evaluation. Ingeniería, 24(2):171–197,
2021. 10
[18] William Fernando Quintero. DISEÑO E IMPLEMENTACIÓN DE SISTEMA DE
| LOCALIZACIÓN |     |          | Y MAPEO | SIMULTANEO |     |     | (SLAM) | 3D PARA RECONOCI- |       |
| ------------ | --- | -------- | ------- | ---------- | --- | --- | ------ | ----------------- | ----- |
| MIENTO       | DE  | ENTORNOS |         | MEDIANTE   |     | EL  | USO DE | ROBOT MÓVIL.      | 2022. |
15, 16
[19] Harold F. Murcia, Maria Fernanda Monroy, and Luis Fernando Mora. 3D Scene
Reconstruction Based on a 2D Moving LiDAR, volume 942. Springer International
| Publishing, |     | Bogotá, | 1 edition, | 2018. | 15, | 16  |     |     |     |
| ----------- | --- | ------- | ---------- | ----- | --- | --- | --- | --- | --- |
[20] Mark Schadler, Jorg Stii, and Sven Behnke. Multi-Resolution Surfel Mapping and
Real-Time Pose Tracking using a Continuously Rotating 2D Laser Scanner. 2013.
15, 17
[21] Jianing Yang, Meize Chen, and Guangze Cao. System Design of 3D LiDAR-based
Underground Integrated Pipeline Corridor Inspection Robot for Positioning and
| Map Building. |     | pages | 359–362, | feb | 2023. | 15, | 18  |     |     |
| ------------- | --- | ----- | -------- | --- | ----- | --- | --- | --- | --- |
[22] Chenglu Wen, Jinbin Tan, Fashuai Li, Chongrong Wu, Yitai Lin, Zhiyong Wang,
and Cheng Wang. Cooperative indoor 3D mapping and modeling using LiDAR
| data. Information |     |     | Sciences, | 574:192–209, |     | oct | 2021. 15, | 18  |     |
| ----------------- | --- | --- | --------- | ------------ | --- | --- | --------- | --- | --- |
[23] HuiChen,YanFeng,JianYang,andChenggangCui. 3DReconstructionApproach
for Outdoor Scene Based on Multiple Point Cloud Fusion. Journal of the Indian
| Society | of Remote |     | Sensing, | 47(10):1761–1772, |     |     | oct 2019. | 15, 18 |     |
| ------- | --------- | --- | -------- | ----------------- | --- | --- | --------- | ------ | --- |
[24] Mehul Arora, Louis Wiesmann, Xieyuanli Chen, and Cyrill Stachniss. Static map
generation from 3D LiDAR point clouds exploiting ground segmentation. Robotics
| and Autonomous |     | Systems, |     | 159:104287, |     | 2023. | 15, 19 |     |     |
| -------------- | --- | -------- | --- | ----------- | --- | ----- | ------ | --- | --- |
93

[25] Raul Villajos. Integración de un sensor laser 3D en el manipulador móvil Manfred,
| jul 2013. | 15, 19 |     |     |     |
| --------- | ------ | --- | --- | --- |
[26] Carlos Cano. Telémetro láser 3D con sensor Hokuyo UTM-30lX. 16, 19
[27] Ngoc Thi Huynh and Anh Thu Thi Phan. Generating a 3d point cloud of a small
steel bridge model structure using a hokuyo utm 30lx laser scanner, volume 80.
| Springer | Singapore, | Singapore, | 2020. | 16, 20 |
| -------- | ---------- | ---------- | ----- | ------ |
[28] Matthew A. Cooper, John F. Raquet, and Rick Patton. Range information cha-
racterization of the Hokuyo UST-20LX LIDAR sensor. Photonics, 5(2), 2018. 16,
20
[29] Xueyang Kang, Shengjiong Yin, and Yinglong Fen. 3D reconstruction assessment
framework based on affordable 2D lidar. IEEE/ASME International Conference
on Advanced Intelligent Mechatronics, AIM, pages 292–297, 2018. 16, 20
| [30] Dronica. | Servicios | de escaneo | 3D, 2021. | 16, 20 |
| ------------- | --------- | ---------- | --------- | ------ |
[31] Dror Aiger, Niloy J. Mitra, and Daniel Cohen-Or. 4-points congruent sets for
robust pairwise surface registration. In SIGGRAPH’08: International Conference
on Computer Graphics and Interactive Techniques, ACM SIGGRAPH 2008 Papers
| 2008. | Association | for Computing | Machinery, | 2008. 23 |
| ----- | ----------- | ------------- | ---------- | -------- |
[32] Jun Lu, Wei Wang, Hongxu Shao, and Su Li. Point cloud registration algorithm
| fusing | of super4pcs | and icp | based on the | key points. 23 |
| ------ | ------------ | ------- | ------------ | -------------- |
[33] Andreas Nüchter. Springer Tracts in Advanced Robotics Volume 52, volume 52.
| Springer, | 2009. | 24  |     |     |
| --------- | ----- | --- | --- | --- |
[34] Neil D. Besl, P.J. and McKay. A method for registration of 3-D shapes. IEEE
Transactions on Pattern Analysis and Machine Intelligence, 14(2):239–256, 1992.
29
[35] Xiaoshui Huang, Guofeng Mei, Jian Zhang, and Rana Abbas. A comprehensive
survey on point cloud registration. ArXiv, abs/21.030:1–17, 2021. 30
[36] Michael Syskind Pedersen, Bill Baxter, Brian Templeton, Christian Rishøj, Dou-
glas L Theobald, Esben Hoegh-rasmussen, Glynne Casteel, Jun Bin Gao, Kamil
Dedecius, Korbinian Strim, Lars Christiansen, Lars Kai Hansen, Leland Wilkin-
son, Liguo He, Miguel Bar, Ole Winther, Pavel Sakov, Stephan Hattinger, Kaa-
reBreandtPetersen,andChristianRishøj. TheMatrixCookbook. Matrix,M:1–71,
| 2008. | 30  |     |     |     |
| ----- | --- | --- | --- | --- |
[37] Anh Nguyen and Bac Le. 3d point cloud segmentation: A survey. 31
[38] Shi-Min Hu, Jun-Xiong Cai, and Yu-Kun Lai. Semantic labeling and instance
segmentation of 3d point clouds using patch context analysis and multiscale pro-
cessing. IEEE Transactions on Visualization and Computer Graphics, 26(7):2485–
| 2498, | 2020. 32 |     |     |     |
| ----- | -------- | --- | --- | --- |
94

[39] Open Robotics. Ros, 2021. Disponible en https://www.ros.org/. 33
| [40] Capítulo | 5 Proceso | Unificado | Rational Aplicado. | 2022. 34 |     |
| ------------- | --------- | --------- | ------------------ | -------- | --- |
[41] Bai Shi . Bertussi Sarah Szenher Paul. Github - robustfieldautonomy-
| lab/spin_hokuyo: |     | spinning | hokuyo form 3d point | cloud, 2017. | 41  |
| ---------------- | --- | -------- | -------------------- | ------------ | --- |
95

|     |     | 6.  | ANEXOS |     |
| --- | --- | --- | ------ | --- |
En los anexos se recopila la información complementaria generada durante el desarro-
llo del proyecto. Se incluyen los documentos elaborados bajo la metodología Rational
Unified Process (RUP), tales como casos de uso, especificación de requerimientos fun-
cionales y no funcionales. Adicionalmente, se anexan las nubes de puntos obtenidas
en las pruebas realizadas en interiores y exteriores, en formatos .pcd y .ply, con sus
respectivos metadatos. Se agregan también los informes de las pruebas de integración
y de campo. Finalmente, se incluyen las mallas 3D reconstruidas a partir de los datos
adquiridos en ambas pruebas, en formatos .ply mostrando ejemplos del resultado final
del aplicativo.
Todos los archivos se encuentran organizados en cuatro carpetas principales, como se
| muestra | a continuación: |     |     |     |
| ------- | --------------- | --- | --- | --- |
Anexos/
|
+-- Documentacion_RUP/
| | +-- | 1. Requerimientos_Funcionales.pdf    |     |     |     |
| ----- | ------------------------------------ | --- | --- | --- |
| | +-- | 2. Requerimientos_No_Funcionales.pdf |     |     |     |
| | +-- | 3. Diagrama_Conceptual.pdf           |     |     |     |
| | +-- | 4. Casos_de_Uso.pdf                  |     |     |     |
| | +-- | 5. Diagramas_De_Secuencia.pdf        |     |     |     |
| | +-- | 6. Diagrama_Relacional.pdf           |     |     |     |
|
+-- Nubes_de_Puntos/
| | +-- | 1. Nube_interior.pcd |     |     |     |
| ----- | -------------------- | --- | --- | --- |
| | +-- | 2. Nube_exterior.pcd |     |     |     |
|
+-- Informes_Pruebas/
| | +-- | 1. Informe_Interior.pdf |     |     |     |
| ----- | ----------------------- | --- | --- | --- |
| | +-- | 2. Informe_Exterior.pdf |     |     |     |
|
+-- Mallas_3D/
| +--        | Malla_interior.ply |             |                 |         |
| ---------- | ------------------ | ----------- | --------------- | ------- |
| +--        | Malla_exterior.ply |             |                 |         |
| Los anexos | digitales pueden   | consultarse | en el siguiente | enlace: |
https://drive.google.com/drive/folders/15dptrTQes0mKm6x-Qvhr9oFjp9wHsIqk?
usp=sharing
96