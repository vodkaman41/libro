METODOLOGÍA PARA EL DESARROLLO DE UNA HERRAMIENTA PARA LA
IDENTIFICACIÓN SEMIAUTOMÁTICA DE COBERTURAS A PARTIR DE
IMÁGENES DE BAJO COSTO.
ASLLY RUT VALENCIA TORRES
BRENDA VALLES LONDOÑO
UNIVERSIDAD DEL VALLE
FACULTAD DE INGENIERÍA
PROGRAMA DE INGENIERÍA TOPOGRÁFICA
SANTIAGO DE CALI
2025

METODOLOGÍA PARA EL DESARROLLO DE UNA HERRAMIENTA PARA LA
IDENTIFICACIÓN SEMIAUTOMÁTICA DE COBERTURAS A PARTIR DE
IMÁGENES DE BAJO COSTO.
AUTORES:
ASLLY RUT VALENCIA TORRES
BRENDA VALLES LONDOÑO
DIRECTOR:
FRANCISCO LUIS HERNANDEZ
UNIVERSIDAD DEL VALLE
FACULTAD DE INGENIERÍA
PROGRAMA DE INGENIERÍA TOPOGRÁFICA
SANTIAGO DE CALI
2025
2

NOTA DE ACEPTACIÓN
__________________________
__________________________
__________________________
__________________________
__________________________
__________________________
__________________________
Firma del director
__________________________
Firma del jurado 1
__________________________
Firma del jurado 2
3

AGRADECIMIENTOS
Quiero agradecer, en primer lugar, a Dios por haberme permitido culminar este trabajo de
grado, dándome la fortaleza y la persistencia necesarias para afrontar cada desafío. A mis
padres, Jorge Hernán Valles y Marleny Londoño, quienes han sido motivación, brindándome
su amor y apoyo constante, durante cada etapa de este camino. A mi novio, Raúl Fernando
Mendoza, por ser ejemplo de esfuerzo y dedicación, y por estar siempre a mi lado con paciencia
y empuje. Finalmente, a mi amiga y compañera de tesis, Aslly Rut Valencia, por recorrer
conmigo esta trayectoria, haciéndola más llevadera y enriquecedora con su apoyo y amistad.
Brenda Valles Londoño
Quiero expresar mi agradecimiento a Dios, quien me ha brindado sabiduría y perseverancia
durante toda esta emocionante travesía académica. A mi amada madre, Ruth Torres, mi mayor
inspiración y pilar incondicional, a mis hermanos Samuel y Axel, por estar a mi lado
animándome en cada paso de este viaje; agradezco a Jeisson Linares por su inquebrantable
apoyo y por brindarme aliento cuando más lo necesité. Y a mi amiga Brenda Valles, con quien
he compartido este proceso de crecimiento y aprendizaje, haciendo de cada desafío una
experiencia valiosa.
Aslly Rut Valencia Torres
Expresamos nuestro profundo agradecimiento a nuestro director, Francisco Hernández, por su
guía, experiencia y apoyo incondicional a lo largo de este proceso. Su conocimiento,
disposición y el espacio que nos brindó fueron fundamentales para la culminación de este
proyecto. Asimismo, agradecemos a la Universidad del Valle por proporcionarnos las
herramientas y el conocimiento necesario para llevar a cabo este trabajo, así como por
contribuir a nuestro crecimiento tanto personal como profesional. A todas las personas que, de
una u otra forma, nos acompañaron en este camino, nuestro más sincero agradecimiento.
4

TABLA DE CONTENIDO
RESUMEN................................................................................................................................ 8
INTRODUCCIÓN ................................................................................................................... 9
PROBLEMÁTICA ................................................................................................................ 10
OBJETIVOS ........................................................................................................................... 11
OBJETIVO GENERAL ............................................................................................................... 11
OBJETIVOS ESPECÍFICOS ........................................................................................................ 11
JUSTIFICACIÓN .................................................................................................................. 12
MARCO TEÓRICO .............................................................................................................. 13
MARCO CONCEPTUAL ............................................................................................................ 13
MARCO REFERENCIAL ........................................................................................................... 15
MARCO TEÓRICO ................................................................................................................... 18
Segmentación de imágenes ............................................................................................... 18
Redes neuronales artificiales............................................................................................ 19
Redes neuronales convolucionales ................................................................................... 20
Resnet-50: ......................................................................................................................... 21
U-Net: ............................................................................................................................... 22
Función de Activación en Redes Neuronales: Función Sigmoide .................................... 23
Clasificación Supervisada: Definición y Proceso:........................................................... 24
Vectorización: Concepto y Utilidad ................................................................................. 25
Evaluación de la Precisión en Clasificación.................................................................... 25
Tamaño de la muestra ...................................................................................................... 26
Matriz de Confusión ......................................................................................................... 26
Coeficiente Kappa ............................................................................................................ 27
METODOLOGÍA .................................................................................................................. 28
ADQUISICIÓN DE DATOS........................................................................................................ 29
PREPROCESAMIENTO ............................................................................................................. 29
Generación de máscaras .................................................................................................. 29
Normalización .................................................................................................................. 29
División del conjunto de datos ......................................................................................... 30
MODELO DE RED NEURONAL ................................................................................................ 30
Encoder: ResNet-50.......................................................................................................... 30
Decoder: U-Net ................................................................................................................ 31
Activación de Salida y Clases........................................................................................... 31
Parámetros del Entrenamiento......................................................................................... 32
Evaluación y Validación................................................................................................... 33
Predicción......................................................................................................................... 34
Postprocesamiento de Predicciones ................................................................................. 35
PRODUCTO CARTOGRÁFICO................................................................................................... 35
VALIDACIÓN ESCENARIOS URBANOS Y RURALES ................................................................... 36
RESULTADOS Y ANÁLISIS ............................................................................................... 36
5

TRANSFORMACIÓN DEL DATASET .......................................................................................... 36
GENERACIÓN DE MÁSCARAS DE ETIQUETADO........................................................................ 37
MODELOS RED NEURONAL ................................................................................................... 38
Evaluación de modelos por matriz de confusión .............................................................. 49
Selección del mejor modelo .............................................................................................. 53
Validación (IGAC)............................................................................................................ 55
DISCUSIÓN ........................................................................................................................... 61
CONCLUSIONES.................................................................................................................. 63
FUTUROS TRABAJOS ........................................................................................................ 65
BIBLIOGRAFÍA.................................................................................................................... 66
TABLA DE FIGURAS
Figura 1. Esquema del flujo metodológico. ............................................................................. 28
Figura 2. Generación de máscaras para segmentación ............................................................ 29
Figura 3. Recorte de imágenes. ................................................................................................ 30
Figura 4. Transformación de formatos..................................................................................... 36
Figura 5. Cambio de extensión de TIFF a PNG....................................................................... 37
Figura 6. Muestra del etiquetado de las máscaras del dataset.................................................. 38
Figura 7. Representación gráfica del Modelo 1 para la clase Vegetación. .............................. 40
Figura 8. Representación gráfica del Modelo 2 para la clase Vegetación. .............................. 40
Figura 9. Representación gráfica del Modelo 3 para la clase Vegetación. .............................. 40
Figura 10. Representación gráfica del Modelo 1 para la clase Construcciones....................... 41
Figura 11. Representación gráfica del Modelo 2 para la clase Construcciones....................... 42
Figura 12. Representación gráfica del Modelo 3 para la clase Construcciones....................... 42
Figura 13. Representación gráfica del Modelo 1 para la clase Vías. ....................................... 43
Figura 14. Representación gráfica del Modelo 2 para la clase Vías. ....................................... 43
Figura 15. Representación gráfica del Modelo 3 para la clase Vías. ....................................... 44
Figura 16. Representación gráfica del Modelo 1 para la clase Cuerpos de agua..................... 44
Figura 17. Representación gráfica del Modelo 2 para la clase Cuerpos de agua..................... 45
Figura 18. Representación gráfica del Modelo 1 para la clase Otros. ..................................... 45
Figura 19. Representación gráfica del Modelo 2 para la clase Otros. ..................................... 46
Figura 20. Predicciones Vegetación......................................................................................... 48
Figura 21. Predicciones Construcciones. ................................................................................. 49
Figura 22. Predicciones Vías. .................................................................................................. 49
Figura 23. Construcciones IGAC - Urbano (a), Construcciones IGAC - Rural (b)................. 56
Figura 24. Diferencia construcciones en sector urbano. .......................................................... 56
Figura 25. Diferencia construcciones en sector rural............................................................... 58
6

TABLA DE TABLAS
Tabla 1. Características de imágenes TIFF y PNG. ................................................................. 37
Tabla 2. Parámetros modelos Vegetación, Coberturas y Vías. ................................................ 39
Tabla 3. Parámetros modelos Cuerpos de agua y Otros. ......................................................... 39
Tabla 4. Parámetros de entrenamiento por modelo.................................................................. 46
Tabla 5. Perdida y precisión en entrenamiento y validación de los modelos. ......................... 47
Tabla 6. Modelos preseleccionados por cobertura. .................................................................. 47
Tabla 7. Matriz de confusión e índice Kappa. Modelo 2 - Vegetación. .................................. 49
Tabla 8. Matriz de confusión e índice Kappa. Modelo 3 – Vegetación................................... 50
Tabla 9. Matriz de confusión e índice Kappa. Modelo 1 – Construcciones. ........................... 51
Tabla 10. Matriz de confusión e índice Kappa. Modelo 2 – Construcciones. ......................... 51
Tabla 11. Matriz de confusión e índice Kappa. Modelo 1 – Vías............................................ 52
Tabla 12. Matriz de confusión e índice Kappa. Modelo 2 – Vías............................................ 53
Tabla 13. Modelos seleccionados por cobertura. ..................................................................... 55
Tabla 14. Matriz de confusión - Validación zona urbana. ....................................................... 57
Tabla 15. Matriz de confusión - Validación zona rural. .......................................................... 58
7

RESUMEN
Este trabajo propone una metodología semiautomática para identificar coberturas del suelo
mediante imágenes aéreas de bajo costo obtenidas con vehículos aéreos no tripulados (VANTs)
y técnicas de aprendizaje profundo. El modelo desarrollado permite segmentar eficientemente
distintas coberturas para mejorar la gestión de información geoespacial y posible vinculación
en el ámbito catastral de Colombia.
Se utilizaron arquitecturas avanzadas de redes neuronales como U-Net y ResNet-50, conocidas
por su efectividad en segmentación semántica y clasificación de imágenes. El proceso incluyó
la adquisición y preprocesamiento de imágenes, configuración, entrenamiento y validación del
modelo en entornos urbanos y rurales, aplicando ajustes de hiperparámetros y reducción de
resolución para optimizar el rendimiento.
Los resultados alcanzaron una precisión global del 94% y un índice Kappa promedio de 0.87.
Clases como "Vegetación" y "Vías" lograron sensibilidades superiores al 97%, mientras que
"Cuerpos de agua" presentó una sensibilidad menor (78%) debido a la escasez de muestras.
Reducir la resolución de las imágenes de 5 cm/píxel a 15 cm/píxel disminuyó el tiempo de
entrenamiento en un 50% sin afectar significativamente la precisión. La validación se realizó
con datos oficiales del Instituto Geográfico Agustín Codazzi (IGAC), confirmando la
aplicabilidad del modelo en proyectos reales de gestión catastral. El sistema demostró una
buena generalización en diversos entornos geográficos.
En conclusión, la metodología presentada ofrece una solución técnica y económica para la
gestión catastral basada en VANTs y redes neuronales profundas. Se recomiendan futuras
mejoras como el uso de plataformas de computación en la nube, el aumento de datos con redes
generativas antagónicas y pruebas en regiones geográficas más diversas.
8

INTRODUCCIÓN
La gestión adecuada de la información geográfica es un desafío crítico para el desarrollo
territorial, especialmente en países como Colombia, donde gran parte de la superficie carece
de registros catastrales actualizados. La falta de datos precisos sobre el uso y la cobertura del
suelo afecta directamente la planificación urbana, el desarrollo rural y la gestión de recursos
naturales. El crecimiento urbano acelerado y los cambios en las coberturas de suelo exigen
métodos precisos y eficientes para su identificación y clasificación. Las imágenes tomadas por
vehículos aéreos no tripulados (VANTs) han emergido como una herramienta poderosa debido
a su alta resolución espacial, flexibilidad operativa y costos relativamente bajos en
comparación con otros métodos de teledetección (Colomina & Molina, 2014).
Los VANTs permiten la adquisición de imágenes aéreas de alta resolución a costos
significativamente menores en comparación con métodos tradicionales como el levantamiento
terrestre o el uso de imágenes satelitales comerciales. Sin embargo, el volumen y la
complejidad de los datos generados requieren técnicas avanzadas de procesamiento, como el
aprendizaje profundo, para realizar análisis precisos y automatizados. En este contexto, las
redes neuronales profundas han demostrado un potencial significativo en el análisis y
clasificación de imágenes geoespaciales. Modelos como U-Net y ResNet-50, ampliamente
utilizados en tareas de segmentación y clasificación de imágenes, se han convertido en
estándares dentro de la comunidad científica debido a su capacidad para extraer características
complejas y reconocer patrones espaciales (Ronneberger et al., 2015; He et al., 2016). No
obstante, la integración de estas arquitecturas en modelos híbridos para la segmentación de
imágenes aéreas es un campo en constante evolución.
Este trabajo de investigación tiene como objetivo desarrollar una metodología semiautomática
para la identificación indirecta de cambios en las coberturas del suelo en una zona piloto
utilizando imágenes de alta resolución obtenidas con VANTs. Se propone una aproximación
híbrida que combina las capacidades de ResNet-50 como extractor de características y U-Net
como segmentador, para crear un modelo robusto capaz de identificar coberturas clave, como
construcciones, vegetación y cuerpos de agua. El desarrollo de esta metodología incluye la
construcción de un modelo de reconocimiento de coberturas, la generación de cartografía
urbana a partir de los resultados obtenidos y la validación del modelo en entornos urbanos y
rurales para evaluar su aplicabilidad en diferentes contextos (Chen et al., 2019). La
combinación de técnicas avanzadas de aprendizaje profundo con datos de VANTs busca
proporcionar una solución eficiente y escalable para la gestión territorial y el monitoreo
ambiental.
La metodología desarrollada contribuirá en la eficiencia y la precisión en la clasificación de
coberturas del suelo, considerando las necesidades específicas del contexto catastral en
Colombia. Además, contribuirá con la reducción de costos operativos y mejora en la precisión
en el análisis geoespacial. La investigación se enmarca en la estrategia de catastro
multipropósito promovida por el documento del Consejo nacional de política económica y
social (CONPES) 3958 del año 2018, que recomienda el uso de tecnologías emergentes para
fortalecer la gestión territorial en Colombia. El desarrollo de esta metodología responde a la
necesidad de actualizar y gestionar datos geográficos con un enfoque práctico, económico y
escalable.
9

PROBLEMÁTICA
En Colombia, la actualización catastral y la gestión de la información geográfica son
actividades clave para el desarrollo territorial y la planificación urbana y rural. Sin embargo, la
desactualización de los registros catastrales y la escasa disponibilidad de metodologías
tecnológicas eficaces para el levantamiento de información actualizada han generado un retraso
significativo en el manejo de las coberturas del suelo a nivel nacional. Esto impacta la
administración pública, la toma de decisiones y el desarrollo económico local, ya que la
información actualizada sobre el uso del suelo es fundamental para la correcta implementación
de políticas de gestión territorial y fiscalización, como lo establece el Documento CONPES
3958 (DNP, 2018).
Según el Departamento Nacional de Planeación (DNP), solo el 30% de los municipios
colombianos cuentan con catastros actualizados, un porcentaje alarmante considerando la
obligación legal de actualizar estos registros cada 5 años, establecida por la Ley 1450 de 2011
(DNP, 2018). Sin embargo, en la realidad, el promedio de actualización catastral es de 12,2
años (Procuraduría General de la Nación, 2021). Esta desactualización afecta especialmente a
las zonas rurales, donde la cobertura del suelo puede cambiar rápidamente debido a procesos
como la expansión urbana, la deforestación y el uso agropecuario intensivo, lo que complica
aún más la planificación territorial y la gestión sostenible de los recursos naturales (DNP,
2019).
De acuerdo con las proyecciones realizadas por el IGAC para el periodo 2019-2025, se
esperaba implementar un escalamiento progresivo en donde se incrementaría el número de
municipios actualizados, lo que permitiría que para el año 2024 se completaran alrededor de
1.000 municipios actualizados, sin embargo, un informe realizado por el CONPES para finales
del año 2023, indica qué, la desactualización catastral es un escenario que continuó
sobresaliendo, al representar el 60,48 % en el área urbana y el 87,77 % en el área rural de los
municipios del país, donde de un total de 1.123 municipios, el 79,79 % presenta
desactualización catastral de más de 10 años en la zona urbana y 82,55 % en la zona rural
(DNP, 2019; DNP, 2023).
Para el año 2024 se estimó unos costos de 92.399 millones de pesos para el proceso de
actualización catastral, valor que asciende a los 110.505 millones de pesos para el año 2025,
buscando finalizar este año habiendo alcanzado una cobertura del 100 % del área geográfica
del país, según lo proyectado por el DNP (DNP, 2022), por lo anterior se puede considerar que
el proceso de actualización catastral vigente, es tardío acorde a las cifras esperadas, reflejando
una inversión elevada de recursos económicos por parte del IGAC, además la desactualización
catastral repercute en la recolección del impuesto predial unificado el cual es utilizado para
múltiples áreas de desarrollo tanto a nivel nacional como aquellos que son descentralizados y
se manejan a nivel municipal.
Por lo anterior surge la pregunta central que este trabajo de grado busca responder; ¿Cómo
puede desarrollarse una metodología para la identificación semiautomática de coberturas del
suelo a partir de imágenes de bajo costo que permita mejorar la actualización y gestión de la
información geográfica en un contexto catastral en Colombia?
10

OBJETIVOS
Objetivo general
Desarrollar una metodología para la identificación indirecta de cambios en las coberturas de
suelos en una zona piloto a partir de imágenes de alta resolución tomadas con vehículos aéreos
no tripulados.
Objetivos específicos
1. Desarrollar un modelo para el reconocimiento de coberturas de suelos en imágenes
aéreas para una zona piloto.
2. Obtener la cartografía urbana de la zona piloto a partir de los datos adquiridos con el
modelo de reconocimiento.
3. Validar el modelo de reconocimiento de coberturas en escenarios urbanos y rurales de
la zona piloto para determinar su aplicabilidad en diferentes contextos.
11

JUSTIFICACIÓN
La actualización catastral en Colombia es un proceso esencial para la gestión eficiente del
territorio, ya que impacta directamente en la planeación urbana, la gestión de recursos naturales
y la recaudación de impuestos locales, como el impuesto predial. Sin embargo, a la fecha,
persiste un atraso significativo en la actualización de esta información, lo cual limita la
capacidad de los municipios para implementar políticas de desarrollo adecuadas. Según el
IGAC, para el año 2022, la desactualización catastral en Colombia alcanzaba un 91,76% en
zonas urbanas y un 88,04% en zonas rurales (DNP, 2018). Esto refleja la necesidad urgente de
adoptar metodologías más eficientes que permitan mantener la información geográfica
actualizada y relevante para la toma de decisiones.
El Plan Nacional de Desarrollo 2022-2026 subraya la importancia de mejorar la precisión de
los registros catastrales y promover el uso de tecnologías emergentes para la recolección de
datos (DNP, 2022). En este sentido, el uso de imágenes de bajo costo, como las capturadas por
satélites de acceso gratuito o VANTs combinadas con técnicas de procesamiento mediante
redes neuronales, ofrece una oportunidad para desarrollar herramientas que automatizan y
agilizan la identificación de coberturas de suelo (vegetación, vías, construcciones, cuerpos de
agua, entre otros) (IGAC, 2020). Estas tecnologías no solo permiten reducir los costos
operativos de los procesos tradicionales, sino que también mejoran la rapidez y precisión en la
generación de información geoespacial.
La presente investigación se enfoca en desarrollar una metodología para la identificación
semiautomática de coberturas del suelo en una zona piloto a partir de imágenes de bajo costo.
Esto no solo facilitará la actualización de registros catastrales, sino que también contribuirá a
la Estrategia de Catastro Multipropósito impulsada por el Gobierno Nacional, que busca
garantizar la disponibilidad de información geográfica actualizada, precisa y accesible para la
administración de los territorios (DNP, 2019). La implementación de esta metodología podría
reducir significativamente los tiempos y costos del proceso de actualización catastral, lo que
redundaría en una mejor gestión del territorio y un incremento en la eficiencia del recaudo
fiscal.
La metodología propuesta en esta investigación pretende validar la viabilidad de usar redes
neuronales y técnicas de aprendizaje automático para la identificación automática de coberturas
del suelo, como lo establece el Artículo 2.2.2.2.1. del Decreto 148 de 2020 (DANE, 2020).
Esto se llevará a cabo en una zona piloto, permitiendo evaluar la precisión y eficiencia del
modelo en un contexto real. Así, se espera que los resultados de esta investigación contribuyan
a la creación de herramientas tecnológicas que puedan ser replicadas en otros municipios del
país, facilitando la adopción de tecnologías de bajo costo para la actualización catastral y la
gestión territorial en Colombia.
12

MARCO TEÓRICO
Marco conceptual
En la ingeniería topográfica, la clasificación de usos y coberturas del suelo ha evolucionado
significativamente en las últimas décadas, impulsada por técnicas de teledetección,
fotogrametría y análisis mediante sistemas de información geográfica (GIS). Estas tecnologías
han facilitado el monitoreo de cambios temporales y espaciales en las coberturas del suelo,
permitiendo una mayor precisión en la planificación y gestión del territorio (Mohamed , 2017).
Las coberturas del suelo, definidas como las construcciones vegetativas y artificiales que
ocupan la superficie terrestre, incluyen tanto características naturales como artificiales
(Anderson, Hardy, & Roach, 1976). Su estudio y mapeo son fundamentales para la gestión de
recursos, el monitoreo ambiental y la planificación urbana
En este contexto, la evolución en la adquisición de datos geoespaciales ha sido significativa
gracias a la incorporación de los VANTs o drones en la práctica topográfica. Estos sistemas
permiten la captura de imágenes de alta resolución con una flexibilidad y eficiencia sin
precedentes, facilitando vuelos manuales, semiautomatizados y autónomos con diversas
plataformas y cámaras digitales (Nex & Remondino, 2014). Las imágenes obtenidas mediante
estos sistemas se caracterizan por su alta resolución espacial y frecuencia temporal de
adquisición, lo que permite una perspectiva detallada de las coberturas del suelo y facilita la
identificación de cambios sutiles en el paisaje que podrían pasar desapercibidos en imágenes
satelitales convencionales (Colomina & Molina, 2014).
En el entorno de los Sistemas de Información Geográfica (SIG), el procesamiento y análisis de
imágenes satelitales resulta esencial para la clasificación y monitoreo de coberturas del suelo.
La integración de datos en formatos ráster y vectoriales, particularmente en formato shapefile,
permite una representación precisa de los elementos geográficos y facilita análisis complejos,
fundamentales para el desarrollo de mapas temáticos utilizados en la planificación urbana y la
gestión de recursos (Mohamed , 2017). La cartografía, en este contexto, emerge como un
componente crítico para la representación y el seguimiento continuo de los territorios
analizados, ya que la creación y actualización de mapas respalda el control y monitoreo de
zonas urbanas y garantiza que los planes de desarrollo u ordenamiento territorial estén basados
en datos precisos y actualizados (Bambó & García, 2018).
Este proceso cartográfico se complementa con la fotogrametría digital, que permite obtener
información detallada sobre las propiedades de superficies y objetos a través de imágenes
fotográficas de alta precisión (Rosado & María, 2018). Estas herramientas facilitan que la
información espacial obtenida en campo sea procesada y utilizada para generar productos
cartográficos de alta calidad. No obstante, trabajar con grandes volúmenes de imágenes
presenta el desafío de interpretar y procesar los datos de manera eficiente. Las técnicas
avanzadas, como la segmentación de imágenes, desempeñan un papel fundamental en la
automatización de la identificación y análisis de características clave dentro de las imágenes,
mejorando así la precisión y eficiencia del proceso de mapeo (Cheng & Li, 2021; Raj, et al.,
2017).
13

En la clasificación de coberturas del suelo, el preprocesamiento de imágenes capturadas por
VANTs es esencial para maximizar la precisión. Este proceso abarca correcciones
radiométricas y geométricas, así como técnicas de mejora de imagen, que aseguran que los
datos estén en óptimas condiciones para su análisis posterior. La calidad del preprocesamiento
es particularmente importante en imágenes de alta resolución, ya que influye directamente en
la precisión de la clasificación final, como demuestra la efectividad de técnicas como el SAM
y SVM aplicadas a datos de VANTs (Lim, Kim, Kim, & Song, 2023). De hecho, el
preprocesamiento de imágenes se ha convertido en un paso crucial en el flujo de trabajo de
clasificación de coberturas. Este proceso incluye técnicas de mejora de imagen y ajustes
geométricos que preparan los datos para su análisis (Richards, 2022). La importancia del
preprocesamiento es notable al trabajar con imágenes de alta resolución capturadas por drones,
cuya precisión final depende de esta etapa (Colomina & Molina, 2014).
Recientemente, la clasificación de coberturas del suelo ha experimentado un avance
significativo con la implementación de técnicas de aprendizaje profundo, especialmente redes
neuronales convolucionales (CNN). Inspiradas en el procesamiento visual del cerebro humano,
estas redes han demostrado una capacidad excepcional para reconocer patrones complejos en
imágenes (LeCun, Bengio, & Hinton, 2015). En el contexto de clasificación de coberturas del
suelo, las CNN son altamente efectivas para extraer características de nivel medio y alto en
imágenes de teledetección, superando en muchos casos a métodos tradicionales de clasificación
supervisada. Estas redes, que intercalan capas de convolución, pueden aprender
representaciones de características adecuadas para tareas de reconocimiento a gran escala, lo
que las hace especialmente útiles en el análisis de imágenes de alta resolución (Zhu, et al.,
2017).
La ResNet-50 es una arquitectura de red neuronal profunda ampliamente utilizada en tareas de
reconocimiento de imágenes y segmentación, destacándose por su capacidad para extraer
características complejas de manera eficiente y precisa. Introducida por He et al. (2016) como
parte de la familia de redes residuales (ResNet), incorpora conexiones residuales o "skip
connections" que permiten el flujo de información entre capas no consecutivas, mitigando el
problema de la degradación del gradiente, común en redes profundas (He et al., 2016). La
arquitectura de ResNet-50 consta de 50 capas que incluyen bloques residuales, los cuales
facilitan el flujo de información y mejoran la capacidad de aprendizaje sin incrementar
excesivamente la complejidad computacional. Esta estructura hace de ResNet-50 una elección
óptima para aplicaciones que requieren precisión y profundidad en la extracción de
características, como la clasificación de coberturas del suelo en imágenes geoespaciales de alta
resolución (Zhu, et al., 2017).
La arquitectura U-Net, una variante de la CNN, ha demostrado ser altamente eficaz en la
segmentación de imágenes geoespaciales, especialmente en la clasificación de imágenes de alta
resolución. Su diseño de codificador-decodificador permite conservar detalles espaciales
significativos mientras se realiza una clasificación precisa. La U-Net ha sido eficaz en la
segmentación de imágenes de alta resolución y es una herramienta valiosa para la clasificación
de diferentes clases de cobertura del suelo (Hao, et al., 2024).
14

La función de activación sigmoide es ampliamente utilizada en redes neuronales para
problemas de clasificación binaria, ya que permite transformar la salida de una neurona en una
probabilidad, con valores entre 0 y 1. Esto la hace ideal para tareas de segmentación binaria,
donde cada píxel de una imagen debe clasificarse en una de dos categorías, como presencia o
ausencia de una clase específica (Heaton, 2018). La activación sigmoide también ayuda a
manejar problemas de no linealidad, permitiendo que el modelo aprenda relaciones complejas
en los datos y, al mismo tiempo, asegurando una salida acotada, lo cual es fundamental para
una segmentación precisa en imágenes geoespaciales de alta resolución. Esta característica
permite que los modelos interpreten la salida como una probabilidad de pertenencia a una clase,
facilitando la clasificación de cada píxel en la categoría correcta (Nwankpa, et al., 2018).
La clasificación supervisada, una técnica del aprendizaje automático y la teledetección, se basa
en el uso de datos etiquetados para entrenar un modelo que clasifique elementos en nuevas
imágenes. En el contexto de coberturas del suelo, esta metodología implica proporcionar al
modelo un conjunto de datos de entrenamiento en el que cada píxel o segmento de la imagen
esté asociado a una categoría predefinida, como vegetación, cuerpos de agua o infraestructuras
(Richards, 2022). La clasificación supervisada ha demostrado ser particularmente útil en
estudios de cambio de uso del suelo, planificación urbana y monitoreo ambiental, ya que ofrece
un enfoque sistemático para interpretar imágenes de alta resolución de forma consistente y
replicable (Lu & Weng, 2007).
Finalmente, la vectorización es el proceso mediante el cual los datos ráster, compuestos por
celdas o píxeles, se convierten en datos vectoriales, representados mediante puntos, líneas o
polígonos. Esta conversión permite simplificar y estructurar la información geoespacial para
su análisis en sistemas de información geográfica (SIG), facilitando la manipulación,
almacenamiento y análisis de las características espaciales de las coberturas del suelo (Gao,
2009). La vectorización es particularmente valiosa en estudios de cobertura y uso del suelo, ya
que permite realizar mediciones de área, perímetro y relaciones espaciales entre distintas clases
de cobertura, aspectos esenciales para la planificación y gestión territorial.
Marco referencial
La clasificación de coberturas de la tierra es un método esencial para comprender de manera
más eficaz el entorno, por ello se le ha otorgado gran importancia al uso de imágenes aéreas,
al considerarse como una herramienta valiosa para su análisis e identificación, principalmente
por la capacidad de cubrir grandes extensiones de terreno en cortos períodos de tiempo, lo que
facilita el monitoreo a gran escala y a largo plazo (Colomina & Molina, 2014; Ruwaimana et
al., 2018; Xiang & Tian, 2011). Los VANTs son una de las tecnologías preferidas a nivel global,
en términos de extracción de datos geoespaciales, por su potencial para generar imágenes
aéreas con una mayor flexibilidad temporal y operativa, que requieren menor costo,
demostrando a su vez, ofrecer una precisión geométrica similar o superior a los métodos
convencionales (Liu et al., 2022). El uso de estas tecnologías y la implementación de técnicas
avanzadas de procesamiento de imágenes, han demostrado ser una combinación practica en el
proceso de identificación automatizada de coberturas (Lu et al., 2023; Shin et al., 2015)
15

La segmentación semántica, es una técnica de visión por computadora que permite la
identificación de objetos y regiones en la escena (Dong et al., 2022; Yuan et al., 2021). Este
procesamiento ha sido impulsado de manera significativa por el desarrollo de arquitecturas de
redes neuronales profundas que han mejorado la precisión de la clasificación a nivel de píxel
en imágenes aéreas, demostrando ser extremadamente eficaces en la clasificación y
automatización, al permitir la identificación de patrones complejos y características que serían
difíciles de detectar con métodos convencionales, mejorando notablemente la precisión en el
mapeo y monitoreo del suelo(Liu et al., 2021; Trenčanová et al., 2022; Zhang et al., 2021).
Uno de los trabajos pioneros en este campo es el de Long et al., 2015, quienes introdujeron las
Fully Convolutional Networks (FCN), permitiendo la segmentación de imágenes completas sin
necesidad de ajustar el tamaño de las entradas. Este enfoque marcó un hito en la segmentación
semántica, demostrando una gran versatilidad para aplicaciones en teledetección.
Posteriormente, Ronneberger et al., (2015) desarrollaron U-Net, una arquitectura diseñada
originalmente para imágenes biomédicas, pero que ha demostrado ser muy efectiva en la
segmentación de coberturas terrestres, gracias a su capacidad de combinar características
locales y globales en los datos de entrada.
Li et al., (2021) y Su et al., (2022) demuestran la capacidad de U-Net para manejar imágenes
VANTs de alta resolución y ofrecer segmentaciones detalladas a nivel de píxel. En su
desarrollo metodológico implementaron técnicas de aumento de datos y regularización,
logrando una mejora en la precisión de la clasificación, superando métodos tradicionales de
clasificación supervisada. Es así como ellos demostraron cómo las arquitecturas de redes
neuronales convolucionales pueden adaptarse y optimizarse para aplicaciones específicas en
teledetección, mejorando significativamente la precisión frente a métodos más convencionales.
Majidizadeh et al., (2023) implementaron un marco de aprendizaje profundo basado en la
arquitectura codificador-decodificador U-Net, que permite extraer y clasificar características
mediante un proceso de extremo a extremo que incluye capas de convolución, agrupamiento
máximo, activación y concatenación, obteniendo así un alto rendimiento en la segmentación
semántica, incluso en clases de pequeña escala. Para optimizar este rendimiento, sugieren el
uso de modelos pre-entrenados en conjuntos de datos grandes y generales, lo cual coincide con
los hallazgos de (Marmanis et al., 2016), quienes demostraron que la transferencia de
aprendizaje desde modelos pre-entrenados en bases de datos de imágenes naturales, como
ImageNet, resulta eficaz para mejorar la precisión en la segmentación de imágenes aéreas. Al
transferir el conocimiento adquirido en dominios más amplios, estos modelos pre-entrenados
mejoran su desempeño en tareas de segmentación semántica en dominios de datos limitados,
mostrando el valor de la adaptación de modelos previos a contextos específicos.
Por la adaptabilidad que estas arquitecturas permiten, se ha llegado a la exploración del uso de
dos o más arquitecturas diferentes, buscando aprovechar las fortalezas individuales de cada una
y mitigar sus limitaciones, conformado así arquitecturas hibridas que buscan combinar las
características particulares de varios modelos para resolver tareas complejas de manera más
16

eficaz, que permitan mejorar el rendimiento y la precisión en aplicaciones específicas, como la
segmentación de imágenes.
El uso de arquitecturas híbridas ha mostrado resultados notables en la segmentación y
clasificación de coberturas de suelo en imágenes aéreas, un campo donde la precisión en la
segmentación de detalles es crucial (Fayaz et al., 2024). Ahmed et al., (2021) proponen un
sistema eficiente en tiempo real, utilizando U-Net con VGG-16, ResNet-50 y MobileNet como
codificadores para la segmentación de objetos en imágenes aéreas capturadas por drones. Ellos
aplicaron técnicas de aumento de datos y transferencia de aprendizaje para mejorar la eficiencia
del modelo. Los resultados experimentales demuestran que el aumento de datos mejora el
rendimiento de los modelos al lograr una precisión de segmentación del 92%, 93% y 95% con
las arquitecturas base VGG-16, ResNet-50 y MobileNet, respectivamente.
Lu et al. (2023), exploraron el uso de redes híbridas que combinan modelos preentrenados
como ResNet con estructuras de segmentación de alto rendimiento como U-Net para el análisis
de imágenes de cobertura terrestre. A través de este experimento, lograron la mayor precisión
de clasificación, aumentando la precisión general promedio en un 0,28% y 4,81%, para UNet
y UNet++, respectivamente. Demostrando que la introducción de un transformador mejora la
capacidad de ajuste del modelo, obteniendo mejores resultados en comparación con
arquitecturas convencionales.
Purba et al. (2023), emplearon un modelo ResNet50 preentrenado en un esquema
autosupervisado para clasificar imágenes de cobertura terrestre, integrando datos provenientes
de imágenes aéreas, utilizando el conjunto de datos SEN12MS. Los resultados obtenidos
muestran una precisión del 98,1 % en la clasificación de áreas de cultivo del caucho con solo
el 25 % de los datos de entrenamiento, y una precisión del 74,9 % en la clasificación de bosques
empleando apenas el 5 % de los datos etiquetados. Este enfoque resalta la capacidad de los
modelos autosupervisados para lograr una clasificación precisa incluso con conjuntos de datos
limitados, demostrando el potencial de ajustar modelos preexistentes para abordar tareas
específicas en la clasificación de coberturas terrestres.
La arquitectura híbrida U-Net con ResNet-50 ha sido ampliamente estudiada en aplicaciones
de segmentación semántica debido a su alto rendimiento en la clasificación de píxeles y la
delimitación precisa de bordes, especialmente en dominios de datos limitados, por lo que es
especialmente adecuada para el monitoreo ambiental y la cartografía de alta precisión (Chen et
al., 2019). Shafiq & Gu, (2022) y Z. Li et al., (2023) destacan la facilidad que brinda esta
arquitectura para abordar problemas de variabilidad en escala y la complejidad de las formas
de las coberturas, al combinar la capacidad de ResNet50 para aprender representaciones
profundas y robustas, y la arquitectura de U-Net para garantizar una segmentación precisa y
detallada, adaptándose a las complejidades propias de las imágenes VANTs de alta resolución.
17

Marco teórico
A continuación, se proporcionan los fundamentos y conceptos claves necesarios para
comprender el proceso de clasificación y segmentación de coberturas de suelos mediante
imágenes capturadas por VANTs. Este marco examina las técnicas modernas de procesamiento
de imágenes y algoritmos de segmentación, detallando la aplicación y fundamentos
matemáticos que soportan su funcionamiento.
Segmentación de imágenes
La segmentación de imágenes es el proceso de dividir una imagen en regiones o segmentos
significativos que comparten características similares, como el color, la textura o la forma. Este
proceso es fundamental en teledetección y análisis geoespacial, ya que permite identificar y
clasificar diferentes coberturas del suelo en imágenes aéreas, como vegetación, cuerpos de
agua, y construcciones. En lugar de analizar cada píxel individualmente, la segmentación
agrupa píxeles en regiones homogéneas, lo que facilita el análisis detallado y automatizado de
grandes áreas, optimizando la interpretación y clasificación de los datos capturados (Blaschke,
et al., 2014).
Segmentación Orientada a Objetos
El enfoque de segmentación orientada a objetos (Object-Based Image Analysis, OBIA) va más
allá de la segmentación a nivel de píxel, incorporando características espaciales y contextuales
en el análisis. En OBIA, los píxeles similares se agrupan en objetos que se describen mediante
atributos como el color, la forma, el tamaño y la textura. Esto es especialmente útil en imágenes
de alta resolución, donde las propiedades espaciales y espectrales de los objetos del mundo real
deben preservarse (Benz, et a., 2004).
Algoritmo de Segmentación Multiresolución (MR)
El algoritmo de segmentación multiresolución (Ecuación 1) es uno de los métodos más
utilizados en OBIA este algoritmo crea segmentos en función de un parámetro de escala que
controla el nivel de detalle. Los segmentos se generan minimizando una función de
heterogeneidad que combina características espectrales y geométricas (Benz, et al., 2004).
Matemáticamente, se expresa como:
𝑓(𝑆) = ∑𝑛 𝜔 ℎ (𝑆) (1)
𝑖=1 𝑖 𝑖
Donde:
• 𝑆 representa el segmento,
• 𝜔 es el peso asignado a cada característica (como color o forma) definida por el
𝑖
usuario,
• ℎ (𝑆)es la medida de heterogeneidad para el atributo i.
𝑖
Componente de Heterogeneidad
18

La heterogeneidad total (ℎ(𝑆)) de un segmento combina dos componentes principales (Benz,
et al., 2004; Blaschke et al., 2014):
1. Heterogeneidad Espectral (ℎ ):
𝑒𝑠𝑝𝑒𝑐𝑡𝑟𝑎𝑙
ℎ (𝑆) = ∑ (𝑥 − 𝜇 )2 (2)
𝑒𝑠𝑝𝑒𝑐𝑡𝑟𝑎𝑙 𝑝∈𝑆 𝑝 𝑆
Donde:
• 𝑥 es el valor espectral del píxel 𝑝.
𝑝
• 𝜇 es el valor promedio de 𝑆.
𝑆
2. Heterogeneidad de Forma (ℎ ):
𝑓𝑜𝑟𝑚𝑎
ℎ (𝑆) = 𝜔 ∗ ℎ + 𝜔 ∗ ℎ (3)
𝑓𝑜𝑟𝑚𝑎 𝑐𝑜𝑚𝑝 𝑐𝑜𝑚𝑝 𝑠𝑚𝑜𝑜𝑡ℎ 𝑠𝑚𝑜𝑜𝑡ℎ
Donde:
• ℎ mide la compacidad del segmento:
𝑐𝑜𝑚𝑝
𝑃𝑒𝑟í𝑚𝑒𝑡𝑟𝑜2
ℎ = (4)
𝑓𝑜𝑟𝑚𝑎
Á𝑟𝑒𝑎
• ℎ mide la suavidad de los bordes del segmento:
𝑠𝑚𝑜𝑜𝑡ℎ
𝐿𝑜𝑛𝑔𝑖𝑡𝑢𝑑 𝑑𝑒 𝑙𝑜𝑠 𝑏𝑜𝑟𝑑𝑒𝑠 𝑟𝑒𝑐𝑡𝑖𝑙í𝑛𝑒𝑜𝑠
ℎ = (5)
𝑠𝑚𝑜𝑜𝑡ℎ
𝑃𝑒𝑟í𝑚𝑒𝑡𝑟𝑜 𝑡𝑜𝑡𝑎𝑙.
• 𝜔 ∗ ℎ son pesos ajustables definidos por el usuario
𝑐𝑜𝑚𝑝 𝑐𝑜𝑚𝑝
El balance entre las heterogeneidades espectral y de forma permite que el algoritmo genere
segmentos que se adapten a las necesidades del análisis, ya sea priorizando la homogeneidad
espectral o preservando formas geométricas regulares.
Redes neuronales artificiales
Las redes neuronales artificiales (ANN) son modelos matemáticos inspirados en la estructura
y funcionamiento del cerebro humano. Estos están compuestos por unidades de procesamiento
de llamadas neuronales, que se organizan en capas y se conectan entre sí mediante pesos
sinápticos. Las ANN pueden aprender a partir de datos de entrada y ajustar sus parámetros
internos para minimizar una función de pérdida, lo que permite mejorar su rendimiento en
tareas de clasificación y reconocimiento de patrones. Los elementos que constituyen dicha
neurona son:
Entradas: 𝑋 (𝑡). Las variables de entrada y salida pueden ser binarias (digitales) o continuas
𝑗
(analógicas) dependiendo del modelo de aplicación.
Pesos sinápticos: 𝑊 . Representan la intensidad de interacción entre cada neurona presináptica
𝑖𝑗
j y la neurona postsináptica i.
19

Regla de propagación: 𝜎(𝑊 ,𝑋 (𝑡)). Proporciona el valor del potencial postsináptico, ℎ (𝑡),
𝑖𝑗 𝑗 𝑖
de la neurona i en función de sus pesos y entradas (Rojas, 2013). Es decir (Ecuación 6):
ℎ (𝑡) = 𝜎(𝑊 ,𝑋 (𝑡)) (6)
𝑖 𝑖𝑗 𝑗
La función de tipo lineal se basa en la suma ponderada de las entradas con los pesos sinápticos
(Bishop,2006) (Ecuación 7¡Error! No se encuentra el origen de la referencia.).
ℎ (𝑡) = ∑ 𝑊 𝑋 = 𝑊𝑇𝑋 (7)
𝑖 𝑗 𝑖𝑗 𝑗 𝐼
Redes neuronales convolucionales
Estas redes son una variante del perceptrón multicapa y son especialmente efectivas para tareas
de visión artificial, como la clasificación y segmentación de imágenes. Las CNN constan de
múltiples capas de filtros convolucionales de una o más dimensiones, seguidas generalmente
por funciones de mapeo causal no lineal (Barrios, 2022). Estas redes aprenden características
y conceptos abstractos a partir de píxeles de imagen sin procesar, lo que les permite reconocer
objetos y patrones en imágenes con mayor precisión que los algoritmos tradicionales definidos
por humanos (Molnar, 2021).
El proceso de aprendizaje en una CNN implica realizar convoluciones, que consisten en tomar
grupos de píxeles cercanos de la imagen de entrada y operar matemáticamente contra una
pequeña matriz llamada kernel (Ecuación 8). Este kernel recorre la imagen, multiplicando las
matrices elemento por elemento y generando una nueva matriz de salida que conforma la
siguiente capa de neuronas ocultas. Para este proceso se realiza una convolución entre un kernel
y una imagen.
La expresión general de una convolución es (Goodfellow, 2016):
𝑔(𝑥,𝑦) = 𝑤 ∗𝑓(𝑥,𝑦) = ∑𝑎 ∑𝑏 𝑤(𝑑𝑥,𝑑𝑦)𝑓(𝑥 +𝑑𝑥,𝑦+ 𝑑𝑦) (8)
𝑑𝑥=−𝑎 𝑑𝑦=−𝑏
Donde:
• 𝑔(𝑥,𝑦) es la imagen filtrada
• 𝑓(𝑥,𝑦) es la imagen original
• 𝑤 el núcleo de filtro
• Cada elemento del núcleo de filtro es considerado por −𝑎 ≤ 𝑑𝑥 ≤ 𝑎 y −𝑏 ≤ 𝑑𝑦 ≤ 𝑏.
Y dependiendo del valor de los elementos, el kernel puede representar una amplia gama de
efectos.
La aplicación de la convulsión 2D (Ecuación 9) según Goodfellow et al. (2016), se calcula
mediante la siguiente ecuación:
20

𝑣 𝑥,𝑦 = 𝜙( ∑ ∑𝐻−1∑𝑊−1𝑤 ℎ𝑤 𝑜 (𝑥+ℎ)(𝑦+𝑤) + 𝑏) (9)
𝑙,𝑗 𝑛 ℎ=0 𝑤=0 𝑙 𝑗𝑛 (𝑙−1)𝑛
Donde:
𝑥,𝑦
• 𝑣 es el valor del píxel de la posición 𝑥,𝑦 en el j-ésimo mapa de características de la
𝑙,𝑗
capa l (la capa de la operación actual).
• ϕ es la función de activación.
• b es un parámetro de sesgo.
• 𝑤ℎ𝑤 es el valor del peso en la posición (ℎ𝑤) en el enésimo núcleo compartido H×W,
𝑙 𝑗𝑛
donde n es el número de mapas de características en la capa (l - 1).
• 𝑜
(𝑥+ℎ)(𝑦+𝑤)
es la entrada en la posición (𝑥 + ℎ)(𝑦+𝑤) y ℎ𝑤 denota su
(𝑙−1)𝑛
desplazamiento hacia (𝑥,𝑦).
La generación de las coberturas rasterizadas se obtiene mediante la ecuación 10, la
combinación de valores codificados 𝑉𝑖𝑗, combinando los valores de la cobertura del suelo 𝐶𝑖𝑗,
la categoría del suelo 𝑈𝑖𝑗 y el ID de la parcela 𝑃𝑖𝑗 (Tomlin, 1990).
𝑉𝑖𝑗 = 𝑃𝑖𝑗 × 104 + 𝑈𝑖𝑗 × 102+ 𝐶𝑖𝑗 ∀ (𝑖,𝑗) (10)
Resnet-50:
La ResNet-50 es una arquitectura de red neuronal convolucional profunda que se distingue por
su uso de conexiones residuales, introducidas para abordar el problema de la degradación del
gradiente en redes muy profundas. Este modelo, desarrollado por He et al. (2016), se compone
de 50 capas y es una de las variantes de la familia ResNet (Red Residual), diseñada
específicamente para permitir que la información fluya sin restricciones entre capas de la red.
Las conexiones residuales en ResNet-50 emplean un mecanismo de "skip connections" que
evita que la información se degrade al pasar por múltiples capas, permitiendo que el modelo
aprenda características profundas sin perder gradiente en el proceso.
La arquitectura de ResNet-50 sigue una estructura de bloques residuales en los que cada bloque
incluye dos o tres capas convolucionales y un bypass o conexión de salto. Estas conexiones de
salto realizan una suma directa entre la salida de una capa y la salida de una capa posterior, lo
que se puede describir matemáticamente según He et al. (2016), como:
𝑦 = 𝑓(𝑥,𝑊)+𝑥 (11)
donde:
• y es la salida del bloque residual,
• 𝑓 = (𝑥,𝑊) representa la transformación aplicada a la entrada x mediante un conjunto
de pesos W.
21

• x es la entrada directa al bloque.
Este diseño facilita el aprendizaje de características profundas y permite que la red mantenga
un rendimiento alto en tareas de clasificación y segmentación, como la identificación de
coberturas del suelo en imágenes de alta resolución. Al entrenarse en conjuntos de datos
extensos como ImageNet, la ResNet-50 puede transferir conocimiento a tareas específicas,
aprovechando su capacidad para extraer representaciones complejas y jerárquicas de las
imágenes (He, et al., 2016).
U-Net:
La U-Net es una arquitectura de red neuronal convolucional (CNN) diseñada para tareas de
segmentación de imágenes. Fue presentada por Ronneberger et al. en su artículo de 2015 "U-
Net: Convolutional Networks for Biomedical Image Segmentation". La arquitectura U-Net
consta de una ruta de contracción y una ruta de expansión, con conexiones de salto que
permiten que las características de la ruta de contracción se propaguen directamente a la ruta
de expansión. Esto permite a la red aprender a segmentar objetos con formas y estructuras
complejas. La arquitectura U-Net, fue desarrollada originalmente para segmentación de
imágenes biomédicas, y se ha convertido en una de las herramientas más efectivas en tareas de
segmentación semántica de imágenes, especialmente en aplicaciones geoespaciales
(Ronneberger, Fischer, & Brox, 2015).
El funcionamiento de U-Net se basa en la combinación de convoluciones descendentes
(downsampling) en el encoder y convoluciones ascendentes (upsampling) en el decoder. A
medida que la red desciende, extrae características importantes mediante capas
convolucionales, y en la fase ascendente, cada capa convolucional se fusiona con la capa
correspondiente del encoder. Esta combinación de características se conoce como skip
connections, y permite conservar detalles espaciales de la imagen original, aumentando así la
precisión en la segmentación.
La operación de convolución y upsampling en U-Net se representa matemáticamente mediante
una función de convolución (Ronneberger, Fischer, & Brox, 2015), que puede describirse
como:
𝑛
𝑦(𝑥)= 𝑓(∑𝜔 𝑥 +𝑏) (12)
𝑖 𝑖
𝑖=1
Donde:
• y(x) es la salida de la convolución en la posición x,
• 𝜔 representa los pesos en el kernel de convolución,
𝑖
• 𝑥 son los valores de la imagen en la vecindad de x,
𝑖
• b es el parámetro de sesgo,
• f es la función de activación, típicamente ReLU para U-Net.
Este modelo es particularmente útil para segmentación a nivel de píxel en imágenes de alta
resolución de coberturas del suelo, ya que permite clasificar cada píxel según diferentes
22

categorías (vegetación, construcciones, cuerpos de agua, etc.) y preservar los detalles
espaciales necesarios para análisis precisos (Ronneberger, Fischer, & Brox, 2015).
Función de Activación en Redes Neuronales: Función Sigmoide
En las redes neuronales artificiales, las funciones de activación son fundamentales para
introducir no linealidad en el modelo, lo que permite que las redes aprendan relaciones
complejas entre las entradas y salidas. Una de las funciones más utilizadas, especialmente en
tareas de clasificación binaria, es la función sigmoide (Ecuación 13). Esta función convierte la
salida de una neurona en un valor continuo entre 0 y 1, interpretado comúnmente como una
probabilidad, lo cual es ideal para tareas como la segmentación de imágenes píxel a píxel
(Goodfellow, Bengio, & Courville, 2016).
La función sigmoide se define matemáticamente como:
1
𝜎(𝑥) = (13)
1+𝑒−𝑥
Donde:
• 𝜎(𝑥) representa la salida de la función sigmoide
• 𝑥 es la entrada lineal combinada de la red, que se calcula como la suma ponderada de
las entradas 𝑥 y los pesos 𝜔 :𝑥 = ∑𝜔 𝑥 +𝑏
𝑖 𝑖 𝑖 𝑖
• 𝑒 es la base del logaritmo natural, aproximadamente 2.718 (Nwankpa, et al., 2018;
Heaton, 2018).
El comportamiento de la sigmoide asegura que, para entradas grandes y positivas, la salida
tiende a 1, mientras que, para entradas negativas, la salida se aproxima a 0. Esta propiedad
permite modelar relaciones probabilísticas entre las entradas y las salidas de una red neuronal.
Propiedades Matemáticas y Derivada de la Sigmoide:
La derivada de la función sigmoide es crucial para el proceso de retro propagación durante el
entrenamiento de redes neuronales (Goodfellow et al., 2016; Rojas, 2013). La derivada se
expresa como:
𝜎′(𝑥) = 𝜎(𝑥)∗(1−𝜎(𝑥)) (14)
Esta propiedad simplifica los cálculos durante el ajuste de pesos, ya que la derivada se puede
expresar en términos de la salida de la función. Sin embargo, debido a que los valores de 𝜎′(𝑥)
son muy pequeños cuando x es grande o pequeño, la función sigmoide puede causar el
problema de gradientes desvaneciente, dificultando el entrenamiento de redes profundas
(Goodfellow, et al., 2016; Rojas, 2013).
Aplicaciones en Segmentación Binaria: En tareas de segmentación de imágenes, la función
sigmoide es utilizada en la capa de salida de una red neuronal para asignar probabilidades a
cada píxel de pertenecer a una clase específica. Por ejemplo, si la salida de la red es z, la
sigmoide convierte z en una probabilidad σ(z):
23

1
|     |     | 1 = 𝜎(𝑧) | =   |       |     |   (15)  |
| --- | --- | -------- | --- | ----- | --- | ------- |
1+𝑒−𝑧

A partir de esta probabilidad, se clasifica cada píxel aplicando un umbral t, típicamente t=0.5:
1 𝑠𝑖 𝜎(𝑧) ≥𝑡,
|     |     | 𝐶𝑙𝑎𝑠𝑒 = { |            |      |     |   (16)  |
| --- | --- | --------- | ---------- | ---- | --- | ------- |
|     |     |           | 0  𝑠𝑖𝜎(𝑧)< | 𝑡    |     |         |
Este proceso permite generar mapas de segmentación binaria con precisión, clasificando cada
píxel en función de la probabilidad de pertenecer a una clase, como cuerpos de agua o zonas
de vegetación (Nielsen, 2015).
Clasificación Supervisada: Definición y Proceso:
La clasificación supervisada es una técnica de aprendizaje automático ampliamente utilizada
en teledetección para identificar y etiquetar coberturas del suelo en imágenes geoespaciales.
Este método se basa en el uso de datos previamente etiquetados (conocidos como datos de
entrenamiento), que permiten al modelo aprender las características de cada clase de interés,
como vegetación, cuerpos de agua, infraestructuras, entre otros (Richards, 2022).
El proceso de clasificación supervisada implica los siguientes pasos:
•  Selección de Regiones de Entrenamiento: Se seleccionan muestras representativas de
cada clase objetivo directamente en la imagen. Estas regiones proporcionan los datos
necesarios para que el algoritmo aprenda las características espectrales y espaciales de
cada clase.
•  Entrenamiento del  Modelo: Con  las muestras etiquetadas, el  modelo ajusta sus
parámetros para minimizar la diferencia entre las predicciones y las etiquetas reales.
•  Clasificación: El modelo entrenado se aplica a toda la imagen para asignar a cada píxel
una clase específica.
•  Validación y Evaluación: Se comparan las predicciones del modelo con datos de prueba
independientes utilizando métricas como la matriz de confusión y el coeficiente Kappa.
El principio matemático detrás de la clasificación supervisada puede representarse mediante
un modelo discriminante basado en probabilidad condicional (Richards, 2022):
|     |     |         | 𝑃(𝑋|𝐶 𝑘)𝑃(𝐶𝑘 | )    |     |          |
| --- | --- | ------- | ------------ | ---- | --- | -------- |
|     |     | 𝑃(𝐶 |𝑋) | =            |      |     |          |
|     |     | 𝑘       |              |      |     |    (17)  |
𝑃(𝑋)
Donde:
•  𝑃(𝐶 |𝑋) es la probabilidad de que el píxel 𝑋 pertenezca a la clase 𝐶
|          | 𝑘                                                         |     |     |     | 𝑘1  |     |
| -------- | --------------------------------------------------------- | --- | --- | --- | --- | --- |
| •  𝑃(𝑋|𝐶 | ) es la probabilidad de observar 𝑋 dado que pertenece a 𝐶 |     |     |     |     |     |
|          | 𝑘                                                         |     |     |     | 𝑘1  |     |
| •  𝑃(𝐶   | ) es la probabilidad a priori de la clase de la clase 𝐶   |     |     |     |     |     |
|          | 𝑘                                                         |     |     | 𝑘1  |     |     |
•  𝑃(𝑋) es la probabilidad total de observar 𝑋 en la imagen.
24

El algoritmo busca maximizar 𝑃(𝐶 |𝑋) para asignar cada píxel a la clase 𝐶 con mayor
𝑘 𝑘
probabilidad, utilizando clasificadores comunes como Máxima Verosimilitud, Máquinas de
Vectores de Soporte (SVM) o Árboles de Decisión (Lu & Weng, 2007).
Vectorización: Concepto y Utilidad
La vectorización es el proceso de convertir datos ráster, que representan información
geoespacial en formato matricial (píxeles), a un formato vectorial, compuesto por entidades
definidas como puntos, líneas y polígonos. Esta conversión permite una representación más
precisa y manipulable de las características espaciales, lo cual es fundamental en Sistemas de
Información Geográfica (SIG) para tareas como análisis de coberturas del suelo, planificación
urbana y gestión de recursos naturales (Gao, 2009).
Matemáticamente, la vectorización puede describirse como el proceso de identificación de
contornos y agrupación de píxeles conectados que comparten valores similares (como una clase
de cobertura), lo que se traduce en la creación de polígonos que representan áreas homogéneas
(Lillesand, Kiefer, & Chipma, 2015). En términos de álgebra lineal, esto puede representarse
como:
𝑉 = {(𝑥,𝑦) ∈ ℝ2:𝑓(𝑥,𝑦) = 𝑐} (18)
Donde:
• 𝑉 es el conjunto de vértices del polígono vectorial,
• 𝑓(𝑥,𝑦) representa la función de intensidad o clase en el espacio ráster,
• 𝑐 es el valor constante que define la clase homogénea (ej. vegetación, vías, etc.).
Este proceso se realiza mediante algoritmos como el Marching Squares o el algoritmo de
detección de contornos de Canny, que identifican los bordes entre regiones homogéneas en el
ráster y los convierten en segmentos vectoriales (Lillesand, Kiefer, & Chipma, 2015).
Evaluación de la Precisión en Clasificación
La evaluación de la precisión es una etapa crucial en la clasificación de imágenes, ya que
permite cuantificar la calidad del modelo y su capacidad para asignar correctamente las clases
en un conjunto de datos. Dos herramientas fundamentales en este análisis son la Matriz de
Confusión y el Coeficiente Kappa, que proporcionan métricas detalladas para interpretar el
rendimiento de la clasificación y detectar posibles errores.
25

Tamaño de la muestra
Establecer un correcto tamaño de muestra equilibra representatividad, precisión y eficiencia.
Esto no solo garantiza la validez de los resultados, sino que también permite tomar decisiones
informadas basadas en los datos analizados (Olofsson, P. et al,2014). Para determinar un
óptimo tamaño de muestra se aplica la siguiente ecuación:
𝐴
𝑛 =
(19)
𝑇 𝐹𝑐
Donde:
• A Área de estudio
• T Tamaño del píxel
• Fc Factor de muestreo
Matriz de Confusión
La matriz de confusión es una representación tabular que compara las etiquetas reales
(verdaderas) de un conjunto de datos con las etiquetas predichas por el modelo. Cada elemento
de la matriz muestra el número de observaciones clasificadas correcta o incorrectamente en
cada clase. Esta herramienta es ampliamente utilizada en teledetección para analizar la
precisión de mapas temáticos y segmentaciones (Congalton, 1991).
Para una clasificación con n clases, la matriz de confusión tiene la siguiente estructura:
𝑇𝑃 𝐹𝑃 ⋯ 𝐹𝑃
11 12 1𝑛
𝑀𝑎𝑡𝑟𝑖𝑧 𝑑𝑒 𝐶𝑜𝑛𝑓𝑢𝑠𝑖ó𝑛 = [ ⋮ ⋱ ⋮ ] (20)
𝐹𝑁 𝐹𝑁 ⋯ 𝑇𝑃
𝑛1 𝑛2 𝑛𝑛
Donde:
• 𝑇𝑃 Verdaderos Positivos para la clase i (correctamente clasificados).
𝑖𝑖
• 𝐹𝑃 Falsos Positivos para la clase i (incorrectamente asignados o a otra clase).
𝑖𝑗
• 𝐹𝑁 Falsos Negativos para la clase i (pertenecen a la clase i pero asignados
𝑖𝑗
incorrectamente).
A partir de esta matriz, se derivan las siguientes métricas clave (Richards, 2022):
Precisión Global (Overall Accuracy):
∑𝑛 𝑇𝑃
𝑂𝐴 = 𝑖=1 𝑖𝑖 (21)
𝑇𝑜𝑡𝑎𝑙 𝑜𝑏𝑠𝑒𝑟𝑣𝑎𝑐𝑖𝑜𝑛𝑒𝑠
Donde 𝑇𝑃 representa los elementos de la diagonal principal.
𝑖𝑖
26

Precisión del Usuario (User's Accuracy):
𝑇𝑃
𝑈𝐴 = 𝑖𝑖 (22)
∑𝑛 𝐹𝑃
𝑗=1 𝑖𝑗
Precisión del Productor (Producer's Accuracy):
𝑇𝑃
𝑃𝐴 = 𝑖𝑖 (23)
∑𝑛 𝐹𝑁
𝑗=1 𝑗𝑖
Estas métricas ayudan a identificar errores específicos en la clasificación y evaluar el modelo
desde diferentes perspectivas (Richards, 2022).
Coeficiente Kappa
El coeficiente Kappa (k) es una métrica que mide el acuerdo entre las predicciones del modelo
y las etiquetas reales, teniendo en cuenta la probabilidad de clasificación correcta por azar. Es
ampliamente utilizado en teledetección para evaluar la calidad de los mapas temáticos
derivados de la clasificación supervisada (Cohen, 1960).
La fórmula del coeficiente Kappa es:
𝑃 − 𝑃
𝑘 = 𝑜 𝑒
(24)
1− 𝑃
𝑒
Donde:
• 𝑃 : Precisión observada (proporción de clasificaciones correctas (¡Error! No se encuentra el o
𝑜
rigen de la referencia.)):
• 𝑃: Precisión esperada (Clasificaciones correctas esperadas al azar):
𝑒
𝑃
𝑒
=
∑𝑛
𝑖=1
(𝑇𝑜𝑡𝑎𝑙 𝑝𝑟𝑒𝑑𝑖𝑐𝑐𝑖𝑜𝑛𝑒𝑠 𝑝𝑎𝑟𝑎
𝑇
𝑐𝑙
𝑜
𝑎
𝑡
𝑠
𝑎
𝑒
𝑙
𝑖
𝑜
×
𝑏𝑠
𝑇
𝑒
𝑜
𝑟
𝑡
𝑣
𝑎
𝑎
𝑙
𝑐
𝑜
𝑖𝑜
𝑏
𝑛
𝑠𝑒
𝑒
𝑟
𝑠
𝑣
2
𝑎𝑐𝑖𝑜𝑛𝑒𝑠 𝑟𝑒𝑎𝑙𝑒𝑠 𝑝𝑎𝑟𝑎 𝑙𝑎 𝑐𝑙𝑎𝑠𝑒 𝑖)
(25)
El valor de 𝑘 varía entre -1 y 1:
• 𝑘 = 1: Clasificación perfecta.
• 𝑘 = 0: Clasificación no mejor que al azar.
• 𝑘 < 0: Clasificación peor que al azar.
El coeficiente Kappa es especialmente útil en problemas multiclase, donde la precisión global
puede no reflejar adecuadamente los errores de clasificación en clases (Foody, 2002).
27

METODOLOGÍA
En este apartado, se presenta de manera organizada y detallada cada uno de los procedimientos
planteados que permitirán dar cumplimiento a los objetivos establecidos en este trabajo de
grado, y a su vez, abordar la pregunta central de “¿Cómo se llevará a cabo?”. La Figura 1 hace
relación al flujo de trabajo, donde se detallan los procedimientos que se seguirán para recopilar,
analizar y presentar los datos necesarios con el fin de alcanzar el objetivo de este estudio.
Imágenes aéreas (VANTS)
Adquisición de datos
Diversas coberturas
Información vectorial
IGAC
Vegetación, Vías,
Construcciones, Cuerpos
de agua y Otros.
Generación de máscaras de
etiquetado Dimensiones, formato y
rotación
Preprocesamiento
Transformación de datos
Division del conjunto de
datos
Arquitectura ResNet-50
Encoder y U-NET Decoder
Entrenamiento de la red
Pesos de entrenamiento
para coberturas
Modelo de Red Neuronal
Validación
Georreferenciación y
vectorización
Posprocesamiento
Generación de mapas
Análisi de cambios
Figura 1. Esquema del flujo metodológico.
28

Adquisición de Datos
El conjunto de datos fue construido mediante la recolección y selección de imágenes RGB, que
cuentan con la particularidad de haber sido capturadas mediante VANTs y la visualización de
diversas coberturas, donde se incluían clases como zonas verdes, cuerpos de agua e
infraestructuras. Se adquirieron 8 ortomosaicos de una zona urbana en el municipio de
Florencia, Caquetá, con dimensiones aproximadas de 18705 x 18880 píxeles y una resolución
espacial de 5 cm, cada una.
Para realizar el análisis de los resultados, se obtuvo información secundaria, en formato
vectorial, con fuente del Instituto geográfico Agustín Codazzi, correspondiente al año 2023.
.
Preprocesamiento
Generación de máscaras
El etiquetado para la generación de las máscaras multiclases fue realizado mediante un proceso
de segmentación y clasificación de imágenes. Se establecieron cinco tipos de coberturas como
áreas de interés (Cuerpos de agua, construcciones, vías, zonas verdes y otros), que fueron
identificadas en cada imagen (Ver Figura 2).
Se realizó una segmentación por objetos, dividiendo las regiones basadas en características
similares, para ello, como primera medida, se hizo el entrenamiento del clasificador, al que se
le suministraron muestras de entrenamiento, definiendo manualmente regiones de interés y
asignando la etiqueta respectiva, orientando de este modo al software en el proceso de
etiquetado. Cada máscara etiquetada representa una clase o categoría específica y muestra las
regiones de la imagen que han sido identificadas como pertenecientes a esa clase.
En casos donde se detectaban inconsistencias por coberturas mal etiquetadas, se llevó a cabo
un proceso de corrección de forma manual, para disminuir el error relacionado con la
clasificación y garantizar una mayor precisión.
Figura 2. Generación de máscaras para segmentación
Normalización
Al trabajar con imágenes georreferenciadas es importante considerar el tamaño y pesos de
estas, que podía representar un desafío adicional para la red neuronal, teniendo una repercusión
directa en su entrenamiento y rendimiento.
29

Por lo anterior, se hizo la normalización en los datos para mejorar la convergencia y eficiencia
del modelo, realizando como primera medida, una transformación en el formato de los
ortomosaicos, pasando inicialmente de una extensión TIFF (Tag Image File Format), a una
extensión sin pérdida, como PNG, que permite disponer de un dataset de alta calidad. Esta
transformación se realizó mediante un algoritmo que permite extraer la información geográfica
de la imagen y conservar este metadato, para ser incorporado cuando sea necesario, volviendo
de tal modo a su extensión original.
Posteriormente, como segunda medida, se redimensionaron los ortomosaicos, en un tamaño
fijo de 512 x 512 píxeles, garantizando que todas las imágenes tengan las mismas dimensiones,
lo que es necesario para el procesamiento en lotes.
Finalmente, se normalizaron las máscaras de segmentación, estableciendo un formato binario
(0 y 1), para que los píxeles con valores iguales a 1 indican la presencia de la clase de interés
y 0 su ausencia.
Figura 3. Recorte de imágenes.
División del conjunto de datos
El conjunto de datos generado consta de 10.952 imágenes, de las que un 70% fue destinado
para el entrenamiento del modelo y el 30% utilizado para la validación y la fase de prueba.
Modelo de Red Neuronal
La arquitectura de red neuronal utilizada para la clasificación de coberturas mediante imágenes
obtenidas con drones se basa en una combinación de ResNet-50 como encoder y U-Net como
decoder. Este enfoque ha sido elegido por su capacidad para extraer características profundas
de las imágenes, a la vez que mantiene la precisión espacial necesaria para la segmentación
píxel a píxel.
Encoder: ResNet-50
El encoder de la red neuronal es un modelo ResNet-50 preentrenado en ImageNet, lo que
permite aprovechar las características aprendidas con un conjunto de datos amplio y variado.
30

ResNet-50 es una red residual de 50 capas que incluye conexiones residuales o skip
connections, que facilitan el flujo de información entre capas profundas, mejorando el proceso
de entrenamiento y evitando la pérdida de gradiente. Esta estructura es ideal para extraer
características jerárquicas y complejas, que es fundamental en la tarea de segmentación
semántica. Las conexiones residuales permiten que el modelo aprenda características más
robustas sin sufrir el problema de la degradación, algo común en redes muy profundas. El uso
de esta arquitectura acelera el entrenamiento y permite obtener mejores resultados, incluso con
un número limitado de datos etiquetados, lo que resulta beneficioso en el contexto de la
clasificación de coberturas.
Decoder: U-Net
El decoder ejecuta un esquema de U-Net, esta arquitectura es comúnmente utilizada en tareas
de segmentación semántica. Su objetivo es reconstruir las características aprendidas por el
encoder y mapearlas de vuelta a la resolución original de la imagen. Se logra a través de
operaciones de upsampling que recuperan la resolución espacial, permitiendo que la salida
conserve los detalles necesarios para segmentar con precisión las coberturas presentes en las
imágenes.
Activación de Salida y Clases
El modelo utiliza una activación sigmoide en la capa de salida, lo que convierte el problema en
una clasificación binaria píxel a píxel. La red predice si cada píxel de la imagen pertenece a
una de las clases: Construcciones, Vías, Cuerpos de agua, Vegetación y Otros. Para este caso,
la red genera el entrenamiento para una clase al tiempo, por ello esta elección de activación es
ideal para la segmentación binaria, ya que la función sigmoide genera probabilidades entre 0 y
1, lo que facilita la clasificación de los píxeles.
Cada clase está representada por valores RGB específicos, donde el fondo se codifica como
[0, 0, 0] (negro) y cada clase se clasifica según el color definido para cada una (Tabla 1):
Tabla 1. Clasificación RGB por cobertura.
RGB COBERTURA
[0, 255, 0] Vegetación
[0, 0, 255] Cuerpos Agua
[255, 0, 0] Construcción
[255, 255, 0] Vías
[128, 128, 128] Otros
El modelo procesa las imágenes de entrada y genera una máscara de segmentación con el
mismo tamaño que la imagen original, y cada píxel es clasificado en una de las clases
predefinidas.
31

Parámetros del Entrenamiento
El proceso de entrenamiento de la red neuronal para la clasificación de coberturas con
imágenes de drones requiere la configuración de varios parámetros fundamentales, que
permiten ajustar el modelo de manera adecuada y optimizar su rendimiento en la tarea de
segmentación.
Tasa de Aprendizaje
La tasa de aprendizaje es uno de los parámetros más importantes, ya que determina la velocidad
con la que el modelo ajusta sus pesos durante el entrenamiento. Una tasa de aprendizaje
demasiado alta podría llevar a que el modelo se salte mínimos importantes, mientras que una
tasa muy baja podría resultar en un proceso de convergencia extremadamente lento. En general,
se opta por una tasa de aprendizaje pequeña que permita una convergencia gradual, asegurando
que el modelo sea capaz de aprender de manera estable y sin sobreajuste.
Tamaño del Batch
El tamaño del batch define cuántas imágenes se procesan simultáneamente antes de que los
gradientes se actualicen. En el entrenamiento de modelos de redes neuronales profundas, se
busca un tamaño de batch que equilibre el uso eficiente de la memoria y la estabilidad del
entrenamiento. Tamaños de batch pequeños pueden ofrecer una estimación más precisa del
gradiente, pero aumentan el tiempo de entrenamiento, mientras que tamaños grandes aceleran
el proceso, pero podrían llevar a un aprendizaje menos preciso. Se selecciona un tamaño de
batch intermedio que aproveche los recursos computacionales y al mismo tiempo mantenga la
precisión del modelo.
Número de Épocas
El número de épocas define cuántas veces el modelo pasará por el conjunto completo de datos
durante el entrenamiento. El objetivo es entrenar el modelo hasta que alcance un punto en el
que su rendimiento en el conjunto de validación se estabilice. Sin embargo, un número excesivo
de épocas podría conducir a sobreajuste, donde el modelo aprende demasiado bien los datos de
entrenamiento y pierde capacidad de generalización. Por lo tanto, se establece un número de
épocas lo suficientemente grande como para garantizar que el modelo aprenda las
características esenciales de las imágenes, pero sin llegar a un punto de sobre entrenamiento.
Optimización y Función de Pérdida
Para ajustar los pesos de la red neuronal, se utiliza un optimizador adecuado. Este optimizador
actualiza los pesos del modelo para minimizar la función de pérdida, que mide qué tan lejos
están las predicciones del modelo de las etiquetas reales. La elección de la función de pérdida
depende del tipo de problema; en el caso de segmentación binaria, una función de pérdida como
la entropía cruzada binaria es común, ya que compara las probabilidades generadas por el
modelo para cada clase con los valores reales.
32

Variación de Datos
Para mejorar la capacidad de generalización del modelo y prevenir el sobreajuste, se
implementan técnicas de aumento de datos. Estas técnicas consisten en aplicar
transformaciones aleatorias a las imágenes de entrenamiento, como rotaciones, efecto espejo y
cambios de escala, sin alterar las etiquetas de las clases. Esto incrementa la variabilidad del
conjunto de datos y permite que el modelo aprenda características más robustas y
generalizables, especialmente útil en tareas de segmentación de imágenes con alta variabilidad,
como las coberturas terrestres.
Tamaño y Resolución de Imágenes
El tamaño de las imágenes de entrada juega un papel importante en el entrenamiento del
modelo. Imágenes de mayor resolución proporcionan más detalles, pero también incrementan
la carga computacional. En este caso, se elige un tamaño de imagen que balancee el nivel de
detalle y el uso eficiente de recursos. Esto garantiza que el modelo pueda capturar los aspectos
más importantes de las coberturas, sin sacrificar demasiado en términos de tiempo de
entrenamiento o consumo de memoria.
Evaluación y Validación
El proceso de evaluación y validación del modelo se basa en la verificación del rendimiento
del modelo entrenado en conjuntos de datos no utilizados durante el entrenamiento. Este
proceso es crucial para medir la capacidad de generalización del modelo y evitar el sobreajuste.
Validación durante el Entrenamiento
Durante el entrenamiento, se realiza la evaluación periódica del modelo utilizando un conjunto
de validación. Este conjunto no se utiliza para ajustar los pesos del modelo, sino para evaluar
su desempeño en datos no vistos, permitiendo detectar posibles problemas de sobreajuste. El
código implementa un procedimiento para dividir el conjunto de datos en subconjuntos de
entrenamiento y validación, utilizando técnicas como la división estratificada (StratifiedKFold)
para asegurar que las clases estén balanceadas en ambos subconjuntos.
Validación Cruzada
El proceso de validación del modelo se realiza mediante validación cruzada, una técnica que
permite evaluar el desempeño de la red utilizando diferentes subconjuntos del conjunto de
datos. Este enfoque asegura que el modelo no se limite a aprender las características específicas
de los datos de entrenamiento (sobreajuste), sino que también logre un buen rendimiento en
datos no vistos. En la validación cruzada, los datos se dividen en varias particiones, y en cada
iteración, una partición se utiliza como conjunto de validación mientras que las demás se
emplean para el entrenamiento.
Este método es especialmente útil cuando se dispone de un conjunto de datos limitado, ya que
permite que todas las muestras se utilicen tanto para el entrenamiento como para la validación
33

en algún punto. Al promediar los resultados obtenidos en las distintas particiones, se puede
obtener una estimación más confiable del rendimiento del modelo en general.
Métricas de Evaluación
Para evaluar el rendimiento del modelo, se utilizan métricas de segmentación que miden la
calidad de las predicciones píxel a píxel en relación con las etiquetas verdaderas. Entre las
métricas más comunes para tareas de segmentación se incluyen:
• Precisión: Durante el proceso de validación, se calcula la precisión de las predicciones del
modelo. Esta métrica mide la proporción de píxeles correctamente clasificados en relación
con el total de píxeles, lo que proporciona una indicación general del desempeño del
modelo.
• Visualización de las predicciones: El código permite visualizar las máscaras de predicción
generadas por el modelo, comparándolas con las etiquetas de verdad (ground truth) durante
la validación. Esto proporciona una retroalimentación directa sobre la calidad de las
predicciones y permite detectar errores visibles, como bordes mal segmentados o áreas
incorrectamente clasificadas.
Ajuste de Hiperparámetros
El modelo ajusta automáticamente varios hiperparámetros durante el proceso de
entrenamiento, como la tasa de aprendizaje y el tamaño del batch, con el fin de optimizar su
rendimiento en el conjunto de validación. Si se observa una disminución en la precisión en el
conjunto de validación, se puede ajustar la tasa de aprendizaje o implementar mecanismos
como early stopping (detención temprana) para detener el entrenamiento cuando el modelo
comienza a sobre ajustarse.
Validación Final
Una vez completado el entrenamiento, el modelo se evalúa en un conjunto de datos final que
no fue utilizado durante el entrenamiento ni la validación intermedia. Este conjunto de datos
sirve para verificar la capacidad de generalización del modelo en condiciones nuevas,
proporcionando una evaluación final de su rendimiento en el mundo real. El código genera
predicciones que luego pueden ser comparadas con las etiquetas reales para medir su precisión
y calidad de segmentación.
Predicción
La fase de predicción en el modelo de clasificación de coberturas consiste en aplicar el modelo
entrenado para segmentar nuevas imágenes de drones, generando máscaras de segmentación
donde cada píxel se clasifica en una de las clases definidas. Este proceso sigue un flujo similar
al utilizado durante el entrenamiento, pero sin la actualización de los pesos del modelo.
34

Flujo del Proceso de Predicción
Durante la predicción, las imágenes de entrada pasan por el modelo para generar las máscaras
de segmentación. El proceso incluye los siguientes pasos:
• Carga de imágenes: Las imágenes de prueba son cargadas desde un directorio
predeterminado y procesadas a través de las transformaciones necesarias (tamaño,
normalización, etc.) para que coincidan con las condiciones del entrenamiento.
• Propagación a través del modelo: Cada imagen es convertida en un tensor y pasada por el
modelo previamente entrenado. Este modelo, que utiliza ResNet-50 como encoder y U-Net
como decoder, predice una máscara de segmentación donde cada píxel es asignado a una
de las clases (fondo o cuerpos de agua).
Postprocesamiento de Predicciones
Una vez generada la predicción, el modelo realiza un proceso de decodificación para traducir
los resultados del formato tensorial a imágenes interpretables:
• Decodificación One-Hot: La predicción inicial es transformada mediante una técnica de
reverse one-hot encoding, que asigna cada píxel a su clase correspondiente.
• Codificación de Color: Las máscaras de predicción son coloreadas utilizando valores RGB
predefinidos, donde el fondo se representa con el color negro ([0, 0, 0]) y las diferentes
coberturas.
• Ajuste de la máscara: Se realiza un ajuste de las imágenes predichas para asegurarse de que
coincidan con el tamaño original de la imagen de entrada.
Exportación de Resultados
Una vez procesadas, las imágenes predichas se guardan en un directorio de salida. Cada
máscara de predicción es exportada como un archivo de imagen, en el que las clases se
representan visualmente mediante los colores RGB. Este paso permite revisar visualmente la
segmentación generada por el modelo y verificar la calidad de las predicciones.
Evaluación Visual de Predicciones
Las imágenes generadas pueden ser comparadas visualmente con las imágenes originales para
evaluar el rendimiento del modelo. Esta comparación permite detectar posibles áreas donde el
modelo no segmentó correctamente, proporcionando retroalimentación para futuras iteraciones
del entrenamiento o ajustes en el modelo.
Producto Cartográfico
35

Se realiza la transformación de las imágenes generadas en los procesos previos, cambiando su
extensión de PNG a TIFF, conforme a lo descrito en el subproceso de normalización de los
datos. En esta etapa, se utiliza el metadato extraído inicialmente, que conserva la información
necesaria para georreferenciar las imágenes resultantes de la red neuronal, lo cual facilita su
manipulación y análisis. Posteriormente, se transforma el formato raster a vectorial (shapefile)
mediante un software de sistemas de información geográfica (GIS). Este procedimiento traduce
los valores de los píxeles del raster a elementos vectoriales, preservando la clasificación
realizada por el modelo de red neuronal y asegurando su compatibilidad con análisis
cartográficos.
Figura 4. Transformación de formatos.
Validación escenarios urbanos y rurales
La validación de los resultados se realiza mediante la comparación con datos oficiales, en este
caso, al estar trabajando con un nivel de detalle alto y considerar que este tipo de ejercicio,
recobra sentido cuando se compara con información con características similares, se seleccionó
los datos proporcionados por el IGAC, quienes manejan una escala similar a la aborda en esta
metodología, teniendo la delimitación de construcciones, tanto para zonas urbana y rurales, lo
que resulta equiparable con la cobertura de “Construcciones” definida en este trabajo.
El contar con cartografía en formato vectorial, permite hacer un ejercicio de superposición
entre la delimitación de las construcciones obtenida para la zona y la presentada por la entidad,
e identificar las zonas donde no coinciden geométricamente estas dos clasificaciones
(diferencia simétrica), lo que permite obtener áreas de posibles cambios.
RESULTADOS Y ANÁLISIS
En esta sección se presentan los resultados obtenidos con la metodología planteada
anteriormente para la extracción semiautomática de coberturas a partir de imágenes tomadas
con VANTs, con la implementación de redes neuronales. El proceso de identificación de
coberturas se realiza con una arquitectura híbrida diseñada para aprovechar las fortalezas de
cada una de las arquitecturas individuales y así mitigar las limitaciones, en este caso la
combinación es de una U-Net con la red pre entrenada ResNet-50.
Transformación del dataset
36

Considerando que los ortomosaicos obtenidos de Florencia son en extensión TIFF, se ejecuta
el cambio de las imágenes ya que al ser una extensión que guarda información rasterizada tiene
un mayor peso, que puede ser contraproducente para el entrenamiento. Como se puede apreciar
en la Figura 5, el cambio de extensión no afectada la resolución de la imagen, lo que permite
conservar las características que se busca identificar y minimizar el peso de estas para que el
entrenamiento tenga un mejor rendimiento.
Figura 5. Cambio de extensión de TIFF a PNG.
En la Tabla 2 se puede observar un ejemplo de las características con las que cuentan las
imágenes en sus diferentes extensiones. Al realizar esta trasformación, el peso de las imágenes
disminuye en promedio un 58%, permitiéndole a la red neuronal ser más eficiente.
Tabla 2. Características de imágenes TIFF y PNG.
CARACTERISTICAS TIFF PNG
Resolución 5 cm x píxel 5 cm x píxel
Tamaño 1010,42 MB 582 MB
Dimensiones 18705 x 18881 píxeles 18705 x 18881 píxeles
Generación de máscaras de etiquetado
Del proceso de etiquetado, se obtuvieron 40 máscaras en extensión PNG, que son el resultado
de la identificación de las 5 clases en cada uno de los ortomosaicos y, además, se generaron 5
máscaras que compilan las diferentes clases (Ver Figura 6).
37

|     |     |     |
| --- | --- | --- |
|     |     |     |
|     |     |     |
|     |     |     |
|     |     |     |
|     |     |     |
Figura 6. Muestra del etiquetado de las máscaras del dataset

Modelos Red Neuronal
En  búsqueda  de  unos  resultados  más  precisos,  se  realizaron  diferentes  modelos  de
entrenamiento para los pesos con los que se hizo la predicción la red. Este ejercicio se hizo por
38

cada cobertura, con una cantidad fija de 50 épocas por entrenamiento y un dataset de 10.952
imágenes. Como variables se encuentran el tamaño y resolución de las imágenes a emplear.
Para las coberturas “Vegetación”, “Construcciones” y “Vías”, se generaron 3 modelos para
cada una, con sus parámetros definidos como se muestra en la Tabla 3.
Tabla 3. Parámetros modelos Vegetación, Coberturas y Vías.
| Cobertura     | Modelo  | Tamaño  | Resolución  |
| ------------- | ------- | ------- | ----------- |
|               | 1       | 512     | 5 cm        |
| Vegetación    | 2       | 320     | 8 cm        |
|               | 3       | 128     | 20 cm       |
|               | 1       | 512     | 5 cm        |
| Construcción  | 2       | 320     | 8 cm        |
|               | 3       | 128     | 20 cm       |
|               | 1       | 512     | 5 cm        |
| Vías          | 2       | 320     | 8 cm        |
|               | 3       | 128     | 20 cm       |

En la Tabla 4 se puede observar los parámetros establecidos para las coberturas “Cuerpos de
agua” y “Otros”, donde se generaron 2 modelos diferentes por clase.

Tabla 4. Parámetros modelos Cuerpos de agua y Otros.
| Cobertura   | Modelo  | Tamaño  | Resolución  |
| ----------- | ------- | ------- | ----------- |
| Cuerpos de  | 1       | 320     | 8 cm        |
| Agua        | 2       | 128     | 20 cm       |
|             | 1       | 320     | 8 cm        |
Otros
|     | 2   | 128  | 20 cm  |
| --- | --- | ---- | ------ |

De este modo se obtuvo un total de 13  modelos, para los que se evaluó su eficiencia,
considerando la perdida y precisión en la fase de entrenamiento y validación de la red neuronal,
cada modelo fue representado gráficamente; en la gráfica de pérdida, el “eje y” representa el
valor de la función de  pérdida, mientras que el  “eje x”  muestra el número de épocas
transcurridas durante el entrenamiento. En la gráfica de precisión, el “eje y” representa el
porcentaje de precisión alcanzado, mientras que el “eje x” también corresponde al número de
épocas.
De la Figura 7 – 9 se presenta gráficamente el comportamiento de los 3 modelos creados para
la clase de Vegetación.
En la Figura 7 se evidencia un comportamiento equilibrado entre el ajuste y la generalización
para el primer modelo. La pérdida de entrenamiento disminuye rápidamente en las primeras
épocas y se mantiene cercana a la pérdida de validación. Aunque ambas curvas presentan
ligeras fluctuaciones, estas no parecen afectar significativamente la estabilidad ni la capacidad
de generalización del modelo. En cuanto a la precisión, tanto el entrenamiento como la
validación  alcanzan  valores  estables,  con  un  comportamiento alineado  y  sin  grandes
discrepancias, lo  que  indica que  el  modelo clasifica la  clase "Vegetación"  de  manera
razonablemente confiable. Sin embargo, las fluctuaciones observadas en las curvas de pérdida
y precisión podrían indicar oportunidades de mejora en los hiperparámetros.
39

Figura 7. Representación gráfica del Modelo 1 para la clase Vegetación.
De acuerdo con las gráficas de perdidas, los modelos 2 y 3 están aprendiendo y generalizando
de forma correcta (Ver Figura 8 y Figura 9). Respecto a la precisión, el modelo 2, presenta
inestabilidad durante la validación, señal de un posible sobreajuste. El modelo 3, entrenamiento
y validación evidencia un comportamiento gradualmente creciente, sin embargo, hay una
mayor brecha entre el entrenamiento validación en la precisión.
Figura 8. Representación gráfica del Modelo 2 para la clase Vegetación.
Figura 9. Representación gráfica del Modelo 3 para la clase Vegetación.
40

De la Figura 10 – 12 se presenta gráficamente el comportamiento de los 3 modelos creados
para la clase de Construcciones.
El modelo 1 (Figura 10), la pérdida de ambos conjuntos (entrenamiento y validación)
disminuye progresivamente a medida que avanzan las épocas. La pérdida del conjunto de
entrenamiento es consistentemente más baja que la del conjunto de validación. Hacia las
últimas épocas (después de la época 30 aproximadamente), las curvas de pérdida parecen
estabilizarse, lo que sugiere que el modelo ha llegado a un punto de convergencia. Por otra
parte, la precisión aumenta rápidamente durante las primeras épocas para ambos conjuntos.
Después de unas 10-15 épocas, las curvas comienzan a estabilizarse, pero con pequeñas
fluctuaciones hacia el final. La precisión del conjunto de validación es similar a la del
entrenamiento, aunque en algunas épocas muestra valores ligeramente superiores o inferiores.
La pérdida disminuye continuamente, alcanzando un nivel estable hacia las últimas épocas. La
precisión tanto en entrenamiento como en validación es alta (cerca de 97%).
Figura 10. Representación gráfica del Modelo 1 para la clase Construcciones.
Las gráficas del modelo 2 (Figura 11), muestran un comportamiento estable y eficiente. La
pérdida disminuye de forma constante tanto en entrenamiento como en validación,
estabilizándose alrededor de las 25-30 épocas. Aunque la pérdida de validación es
consistentemente mayor que la de entrenamiento, esto es normal y no indica sobreajuste, ya
que la curva de validación no aumenta hacia el final del entrenamiento. En términos de
precisión, el modelo alcanza valores cercanos al 94%, con una ligera diferencia entre
entrenamiento y validación, lo cual refleja un ajuste adecuado sin signos de
sobreentrenamiento.
41

Figura 11. Representación gráfica del Modelo 2 para la clase Construcciones.
En el tercer modelo (Figura 12) la pérdida se estabiliza después de unas 20-25 épocas, y las
curvas de entrenamiento y validación son notablemente cercanas, lo que significa que el
modelo tiene un correcto desempeño. La precisión alcanza valores cercanos al 92%. Su
comportamiento generalizado indica que es eficiente al trabajar con datos no vistos. Aunque
requiere más tiempo para estabilizarse, ofrece un buen desempeño de forma general.
Figura 12. Representación gráfica del Modelo 3 para la clase Construcciones.
De la Figura 13 – 15 se presenta gráficamente el comportamiento de los 3 modelos creados
para la clase de Vías.
El primer modelo (Figura 13) presenta un comportamiento consistente y equilibrado. Su
pérdida disminuye rápidamente durante las primeras épocas y se estabiliza alrededor de la
época 25, manteniéndose en niveles bajos tanto para entrenamiento como validación. Aunque
la pérdida de validación es ligeramente superior a la de entrenamiento, esto es un
comportamiento esperado que indica buena generalización. En cuanto a la precisión, el modelo
logra valores cercanos al 96%, con curvas de entrenamiento y validación bastante alineadas, lo
que refleja un ajuste adecuado y una gran capacidad de generalización.
42

Figura 13. Representación gráfica del Modelo 1 para la clase Vías.
El segundo modelo (Figura 14) tiene un comportamiento similar al Modelo 1 en cuanto a la
disminución de la pérdida, pero con una brecha más pronunciada entre las curvas de
entrenamiento y validación. Aunque la pérdida también se estabiliza alrededor de la época 25-
30, las pequeñas fluctuaciones en validación podrían indicar una menor capacidad de
generalización. En términos de precisión, este modelo alcanza valores cercanos al 95%, pero
las fluctuaciones en la curva de validación son más notorias, lo que sugiere una menor
estabilidad y un ajuste menos efectivo en comparación con el Modelo 1.
Figura 14. Representación gráfica del Modelo 2 para la clase Vías.
En el tercer modelo (Figura 15) la pérdida disminuye rápidamente y, al igual que los otros
modelos, se estabiliza en las últimas épocas. En precisión, el Modelo 3 alcanza valores entre
95%, con curvas de precisión estables y prácticamente paralelas, que presentan fluctuaciones
mínimas, lo que indica una buena estabilidad y ajuste.
43

Figura 15. Representación gráfica del Modelo 3 para la clase Vías.
De la Figura 16 – 17 se presenta gráficamente el comportamiento de los 2 modelos creados
para la clase de Cuerpos de agua.
En el gráfico de pérdida del Modelo 1 (Figura 16), se observa un comportamiento esperado,
con una disminución constante de la pérdida en el conjunto de entrenamiento, lo que indica un
aprendizaje progresivo del modelo. La pérdida de validación también disminuye, aunque a un
ritmo ligeramente más lento, sin signos de sobreajuste evidentes, ya que no hay un aumento
hacia las últimas épocas. Este desempeño es razonable, aunque sería útil verificar si ambas
curvas se estabilizan completamente o si se requieren ajustes adicionales, como una tasa de
aprendizaje menor o mayor regularización. En cuanto a la precisión, el Modelo 1 muestra un
incremento gradual en el conjunto de entrenamiento, alcanzando valores cercanos a 0.8,
mientras que la precisión de validación presenta fluctuaciones, pero se estabiliza en valores
ligeramente menores. Este comportamiento refleja una buena generalización, aunque podría
beneficiarse de optimizaciones adicionales para mejorar la precisión en validación.
Figura 16. Representación gráfica del Modelo 1 para la clase Cuerpos de agua.
El Modelo 2 (Figura 17) presenta un buen equilibrio entre las curvas de pérdida de
entrenamiento (línea amarilla) y validación (línea azul). Ambas disminuyen consistentemente
y se mantienen cercanas a lo largo de las épocas, lo que sugiere un menor riesgo de sobreajuste
y una capacidad de generalización superior en comparación con el Modelo 1. En términos de
44

precisión, el Modelo 2 evidencia grandes fluctuaciones, mostrando dificultades para lograr
estabilizarse, especialmente en la curva de validación. Este modelo demuestra menor
confiabilidad y estabilidad, en la segmentación de cuerpos de agua.
Figura 17. Representación gráfica del Modelo 2 para la clase Cuerpos de agua.
De la Figura 18 – 19 se presenta gráficamente el comportamiento de los 2 modelos creados
para la clase de Otros.
En el gráfico de pérdida, el Modelo 1, (Figura 18) muestra una disminución rápida de la pérdida
de entrenamiento durante las primeras épocas, estabilizándose después de aproximadamente
10 épocas. Sin embargo, la pérdida de validación se estabiliza en un valor más bajo que la de
entrenamiento, lo cual es inusual y podría indicar infra ajuste o un efecto derivado de la
regularización. En términos de precisión, el modelo alcanza un 0.65 en el entrenamiento y un
0.78 en la validación, con curvas estables y cercanas. Este comportamiento, aunque
equilibrado, sugiere que el modelo tiene dificultades para separar correctamente la clase
"Otros", lo que limita su desempeño global en esta categoría.
Figura 18. Representación gráfica del Modelo 1 para la clase Otros.
45

El Modelo 2 (Figura 19), por otro lado, presenta una pérdida de entrenamiento y validación
con disminución rápida, que tiene a estabilizarse rápidamente, sin embargo, en términos de
precisión, el modelo tiene un comportamiento inusual en la validación, con una alineación
sólida entre ambas curvas y una brecha amplia entre ambos parámetros, reflejando una
deficiencia en del modelo.

Figura 19. Representación gráfica del Modelo 2 para la clase Otros.

Los parámetros establecidos para cada modelo, en relación con la cobertura, se exponen en la
Tabla 5. Durante el entrenamiento se aplicó la técnica de early stopping, permitiendo detener
el entrenamiento cuando el rendimiento en el conjunto de validación deja de mejorar. Se
estableció 50 épocas como umbral en el entrenamiento.
En la Tabla 5 se presenta la época en la que el modelo alcanzó su máximo rendimiento.
Asimismo, se incluye información sobre el tiempo requerido para su entrenamiento, con el fin
de proporcionar un contexto más completo.
Tabla 5. Parámetros de entrenamiento por modelo
Mejor  Tiempo
| Cobertura  | Modelo  | Tamaño  | Resolución  | Épocas  |     |
| ---------- | ------- | ------- | ----------- | ------- | --- |
Época  Total
|               | 1   | 512  | 5 cm   | 50  | 48  62h 35m  |
| ------------- | --- | ---- | ------ | --- | ------------ |
| Vegetación    | 2   | 320  | 8 cm   | 50  | 43  37h 50m  |
|               | 3   | 128  | 20 cm  | 50  | 26  25h 36m  |
|               | 1   | 512  | 5 cm   | 50  | 46  62h 35m  |
| Construcción  | 2   | 320  | 8 cm   | 50  | 42  37h 50m  |
|               | 3   | 128  | 20 cm  | 50  | 40  25h 36m  |
|               | 1   | 512  | 5 cm   | 50  | 37  62h 35m  |
| Vías          | 2   | 320  | 8 cm   | 50  | 44  37h 42m  |
|               | 3   | 128  | 20 cm  | 50  | 41  29h 10m  |
|               | 1   | 320  | 8 cm   | 50  | 15  32h 15m  |
Cuerpos de
| Agua  | 2   | 128  | 20 cm  | 50  | 33  21h 08m  |
| ----- | --- | ---- | ------ | --- | ------------ |
|       | 1   | 320  | 8 cm   | 50  | 4  32h 28m   |
Otros
|     | 2   | 128  | 20 cm  | 50  | 42  20h 50m  |
| --- | --- | ---- | ------ | --- | ------------ |

46

Analizando la tendencia de los entrenamientos, se evidencia notablemente un comportamiento
que indica problemas de sobreajuste y falta de generalización, en las coberturas “Cuerpos de
Agua” y “Otros”, cómo se puede apreciar de la Figuras 16 a la Figura 19.
De forma general durante el entrenamiento de estas dos coberturas, se observa una disminución
constante en la pérdida del conjunto de entrenamiento, acompañada de una precisión creciente,
lo que indica que el modelo aprende efectivamente los patrones de los datos de entrenamiento.
Sin embargo, la pérdida del conjunto de validación se estabiliza en un valor significativamente
más alto, mientras que su precisión permanece baja, mostrando una brecha persistente entre
ambos  conjuntos. Esto  sugiere que  el  modelo memoriza características específicas del
entrenamiento sin lograr una representación adecuada para nuevos datos.
Además, la ausencia de mejoras sustanciales en las métricas de validación después de varias
épocas indica un posible estancamiento en el proceso de aprendizaje, probablemente debido a
la complejidad de la arquitectura en relación con el tamaño y la diversidad del dataset. Factores
como la falta de regularización, datos insuficientes y posibles desbalances en las clases
contribuyen a este comportamiento. Por estas razones, se descartan las coberturas de Cuerpos
de Agua y Otros, priorizando la búsqueda de enfoques más representativos y generalizables.
Por lo expuesto anteriormente, se presenta en la Tabla 6, los valores de precisión y perdida en
el  entrenamiento  y  validación,  para  los  modelos  correspondientes  a  las  coberturas
“Vegetación”, “Construcciones” y “Vías”.

Tabla 6. Perdida y precisión en entrenamiento y validación de los modelos.
|                 |             |     |         |            | Entrenamiento  |          |     |            | Validación  |          |
| --------------- | ----------- | --- | ------- | ---------- | -------------- | -------- | --- | ---------- | ----------- | -------- |
|                 | Cobertura   |     | Modelo  |            |                |          |     |            |             |          |
|                 |             |     |         | Precisión  |                | Perdida  |     | Precisión  |             | Perdida  |
|                 |             |     | 1       | 0,91       |                | 0,10     |     | 0,92       |             | 0,11     |
|                 | Vegetación  |     | 2       | 0,96       |                | 0,05     |     | 0,97       |             | 0,04     |
|                 |             |     | 3       | 0,94       |                | 0,06     |     | 0,93       |             | 0,05     |
|                 |             |     | 1       | 0,93       |                | 0,04     |     | 0,96       |             | 0,02     |
| Construcciones  |             |     | 2       | 0,96       |                | 0,02     |     | 0,94       |             | 0,04     |
|                 |             |     | 3       | 0,92       |                | 0,16     |     | 0,92       |             | 0,15     |
|                 |             |     | 1       | 0,97       |                | 0,01     |     | 0,93       |             | 0,03     |
|                 | Vías        |     | 2       | 0,95       |                | 0,02     |     | 0,91       |             | 0,04     |
|                 |             |     | 3       | 0,95       |                | 0,03     |     | 0,91       |             | 0,05     |

A partir de los resultados obtenidos, se escoge los 2 mejores modelos para cada una de las
coberturas (Ver Tabla 7).
Tabla 7. Modelos preseleccionados por cobertura.
|     |           | Vegetación  |           |           | Construcción  |           |           | Vías  |           |     |
| --- | --------- | ----------- | --------- | --------- | ------------- | --------- | --------- | ----- | --------- | --- |
|     | Modelo 2  |             | Modelo 3  | Modelo 1  |               | Modelo 2  | Modelo 1  |       | Modelo 2  |     |

En la Figura 20 se presentan los resultados para la cobertura de Vegetación, comparando el
modelo 2 y 3.
47

3
o
l
e
d
o
M
2
o
l
e
d
o
M
a
r
a
c
s
á
M
Figura 20. Predicciones Vegetación.
Se presentan los resultados para la cobertura de Construcciones, comparando el modelo 1 y 2
(Ver Figura 21).
2
o
l
e
d
o
M
1
o
l
e
d
o
M
a
r
a
c
s
á
M
48

Figura 21. Predicciones Construcciones.
En la Figura 22 se presentan los resultados para la cobertura de Vías, comparando el modelo 1
y 2.
2
o
l
e
d
o
M
1
o
l
e
d
o
M
a
r
a
c
s
á
M
Figura 22. Predicciones Vías.
Evaluación de modelos por matriz de confusión
La calidad de la clasificación realizada con el modelo 2, para la cobertura de vegetación, fue
evaluada mediante una matriz de confusión (ver Tabla 8), se evaluaron las zonas identificadas
como vegetación y no vegetación.
Tabla 8. Matriz de confusión e índice Kappa. Modelo 2 - Vegetación.
VALORES REALES
POSITIVOS NEGATIVOS TOTAL U_ACCURACY KAPPA
POSITIVOS 1994,00 99,00 2093,00 0,95 0,00
N
Ó
I
C
C NEGATIVOS 192,00 927,00 1119,00 0,83 0,00
I
D
E
R
P TOTAL 2186,00 1026,00 3212,00 0,00 0,00
S
E
R
O P_ACCURACY 0,91 0,90 0,00 0,91 0,00
L
A
V
KAPPA 0,00 0,00 0,00 0,00 0,80
49

La clase de Vegetación, como clase de interés, muestra métricas sólidas, especialmente en
términos de confiabilidad de las predicciones (U_Accuracy = 95%), logrando a su vez,
identificar correctamente el 91% de los píxeles reales de "Vegetación", lo que indica una buena
sensibilidad. El modelo presenta una clasificación muy confiable con un índice de Kappa de
0.80 y una precisión global de 91%. Sin embargo, hay 192 píxeles clasificados incorrectamente
como vegetación (falsos positivos), que deberían ser evaluados para determinar si hay patrones
recurrentes en los errores.
La calidad de la clasificación realizada con el modelo 3, para la cobertura de vegetación, fue
evaluada mediante una matriz de confusión (ver Tabla 9), se evaluaron las zonas identificadas
como vegetación y no vegetación.
Tabla 9. Matriz de confusión e índice Kappa. Modelo 3 – Vegetación.
VALORES REALES
POSITIVOS NEGATIVOS TOTAL U_ACCURACY KAPPA
POSITIVOS 2123,00 185,00 2308,00 0,92 0,00
N
Ó
I
C
C NEGATIVOS 63,00 841,00 904,00 0,93 0,00
I
D
E
R
P TOTAL 2186,00 1026,00 3212,00 0,00 0,00
S
E
R
O P_ACCURACY 0,97 0,82 0,00 0,92 0,00
L
A
V
KAPPA 0,00 0,00 0,00 0,00 0,82
La clase Vegetación tiene la mayor precisión del productor (97%), indicando que el modelo
identificó correctamente la mayoría de los píxeles reales de vegetación. La clase No vegetación
tiene la mayor precisión del usuario (93%), reflejando que los píxeles clasificados como "No
vegetación" son, en su mayoría, correctos. El índice de Kappa calculado para toda la matriz fue
de 0.82, refuerza la idea de que el modelo tiene un rendimiento confiable para la cobertura
evaluada.
Se evaluó la calidad de la clasificación realizada con el modelo 2, para la cobertura de
construcciones, mediante una matriz de confusión (Tabla 10), se determinaron las zonas
identificadas como construcción y no construcción.
50

Tabla 10. Matriz de confusión e índice Kappa. Modelo 1 – Construcciones.
|       |            |            | VALORES REALES  |          |             |        |
| ----- | ---------- | ---------- | --------------- | -------- | ----------- | ------ |
|       |            | POSITIVOS  | NEGATIVOS       | TOTAL    | U_ACCURACY  | KAPPA  |
|       | POSITIVOS  | 1202,00    | 26,00           | 1228,00  | 0,98        | 0,00   |
N
Ó
I
| C NEGATIVOS  |     | 186,00  | 1798,00  | 1984,00  | 0,98  | 0,00  |
| ------------ | --- | ------- | -------- | -------- | ----- | ----- |
C
I
D
E
R
| P   | TOTAL  | 1388,00  | 1824,00  | 3212,00  | 0,00  | 0,00  |
| --- | ------ | -------- | -------- | -------- | ----- | ----- |
 S
E
R
| O P_ACCURACY  |     | 0,87  | 0,99  | 0,00  | 0,93  | 0,00  |
| ------------- | --- | ----- | ----- | ----- | ----- | ----- |
L
A
V
|     | KAPPA  | 0,00  | 0,00  | 0,00  | 0,00  | 0,86  |
| --- | ------ | ----- | ----- | ----- | ----- | ----- |

El modelo tiene un desempeño muy alto para detectar las zonas con construcciones y aquellas
sin construcciones, con una precisión de usuario más alta para "Construcciones" del 98%, esto
significa que solo el 2% de los píxeles clasificados como "Construcciones" son falsos positivos
(es decir, píxeles que en realidad son "No construcciones"). Este valor indica que el modelo es
confiable al clasificar algo como "Construcción", ya que rara vez comete errores.
La eficiencia del modelo es algo menor para identificar los píxeles reales de "Construcciones",
con una sensibilidad del 87%. Esto significa que el 13% de los píxeles reales de esta clase se
clasificaron incorrectamente como "No construcciones".
El índice de Kappa general es 0,86, lo que indica un nivel muy alto de acuerdo entre las
predicciones del modelo y las etiquetas reales, reflejando que el modelo no solo es preciso,
sino que también evita errores al azar en gran medida. Sin embargo, hay un margen de mejora
en la clasificación de "Construcciones" debido a los 26 falsos negativos.
La identificación de los pixeles que pertenecen a la clase “Construcciones” es casi perfecta,
con una sensibilidad del 99%. Esto significa que solo el 1% de los píxeles que realmente son
"No construcciones" se clasifican incorrectamente como "Construcciones".
La calidad de la clasificación realizada con el modelo 3, para la cobertura de construcciones,
mÓaN triz de
fue  analizaP mReEdiDan I teC uCna I   confusión (ver  Tabla  11),  se  evaluaron las zonas
identificadas como construcción y no construcción.
Tabla 11. Matriz de confusión e índice Kappa. Modelo 2 – Construcciones.
|       |            |            | VALORES REALES  |          |             |        |
| ----- | ---------- | ---------- | --------------- | -------- | ----------- | ------ |
|       |            | POSITIVOS  | NEGATIVOS       | TOTAL    | U_ACCURACY  | KAPPA  |
|       | POSITIVOS  | 1236,00    | 32,00           | 1299,00  | 0,97        | 0,00   |
 S
E
R
| O NEGATIVOS  |     | 152,00  | 1792,00  | 1913,00  | 0,92  | 0,00  |
| ------------ | --- | ------- | -------- | -------- | ----- | ----- |
L
A
V
|     | TOTAL  | 1388,00  | 1824,00  | 3212,00  | 0,00  | 0,00  |
| --- | ------ | -------- | -------- | -------- | ----- | ----- |
51

P_ACCURACY 0,89 0,98 0,00 0,94 0,00
KAPPA 0,00 0,00 0,00 0,00 0,88
El modelo tiene alta confianza en clasificar píxeles como "Construcciones", ya que el 97% son
correctos, lo que significa que cuando el modelo clasifica un píxel como "Construcción", es
casi siempre correcto. Por otra parte, la sensibilidad (0,89) es más baja que la precisión, lo que
indica que el modelo pierde algunos píxeles reales de "Construcciones" (32 falsos negativos).
Aun así, el modelo muestra una precisión general del 94% y un índice de Kappa de 0.88, lo
que indica una muy buena concordancia entre las predicciones del modelo y los valores reales,
superando lo esperado por azar.
Se evaluó la calidad de la clasificación realizada con el modelo 1, para la cobertura de vías,
mediante una matriz de confusión (Tabla 12), se determinaron las zonas identificadas como vías
y no vías.
Tabla 12. Matriz de confusión e índice Kappa. Modelo 1 – Vías.
VALORES REALES
POSITIVOS NEGATIVOS TOTAL U_ACCURACY KAPPA
POSITIVOS 2553,00 51,00 2604,00 0,98 0,00
N
Ó
I
C
C NEGATIVOS 41,00 567,00 608,00 0,93 0,00
I
D
E
R
P TOTAL 2594,00 618,00 3212,00 0,00 0,00
S
E
R
O P_ACCURACY 0,98 0,92 0,00 0,97 0,00
L
A
V
KAPPA 0,00 0,00 0,00 0,00 0,91
La evaluación de la clasificación realizada con el modelo 1 para la cobertura de vías muestra
un desempeño excepcional, según la matriz de confusión presentada (Tabla 12). La precisión
del usuario (U_Accuracy) para la clase "Vías" es del 98%, indicando que casi todos los píxeles
clasificados como "Vías" son correctos, con solo un 2% de falsos positivos (51 píxeles). Esto
muestra una alta confiabilidad en las predicciones positivas realizadas por el modelo.
La sensibilidad (P_Accuracy) para la clase "Vías" también es notablemente alta, con un 98%.
Esto significa que el modelo detecta correctamente casi la totalidad de los píxeles reales de
"Vías", dejando solo 41 píxeles sin identificar, lo que representa una tasa de error mínima en
la clasificación de esta clase. La clase "No vías" también presenta buenos resultados, con una
precisión del usuario del 93%, lo que indica que la gran mayoría de los píxeles identificados
como "No vías" son correctos, aunque existen algunos falsos negativos que podrían ser
mejorados.
52

El índice de Kappa obtenido es 0,91, lo que indica una coincidencia casi perfecta entre las
predicciones del modelo y los valores reales. Esto refleja que el modelo no solo es preciso, sino
que también minimiza errores aleatorios de clasificación. Los resultados demuestran que el
modelo es altamente confiable para la clasificación de la cobertura de vías.
Tabla 13. Matriz de confusión e índice Kappa. Modelo 2 – Vías.
VALORES REALES
POSITIVOS NEGATIVOS TOTAL U_ACCURACY KAPPA
POSITIVOS 2515,00 110,00 2625,00 0,96 0,00
N
Ó
I
C
C NEGATIVOS 79,00 508,00 587,00 0,87 0,00
I
D
E
R
P TOTAL 2594,00 618,00 3212,00 0,00 0,00
S
E
R
O P_ACCURACY 0,97 0,82 0,00 0,94 0,00
L
A
V
KAPPA 0,00 0,00 0,00 0,00 0,81
La clasificación realizada con el modelo 2 para la cobertura de vías muestra resultados
satisfactorios según la matriz de confusión (Tabla 13). El modelo presenta una alta precisión en
la detección de píxeles correspondientes a "Vías", con una precisión del usuario del 96%. Esto
indica que solo el 4% de los píxeles clasificados como "Vías" son falsos positivos, lo que refleja
una baja tasa de errores.
En términos de sensibilidad, el modelo logra identificar correctamente el 97% de los píxeles
reales de "Vías", lo que interpreta como un excelente desempeño en la detección de la clase de
interés. Sin embargo, existen 79 píxeles clasificados incorrectamente como "No vías", esto
sugiere una leve reducción en la capacidad del modelo para captar completamente la clase
positiva.
El índice de Kappa obtenido es 0,81, lo que indica una coincidencia notable entre las
predicciones del modelo y los valores reales. Esto confirma que el modelo es confiable y
robusto para la clasificación de la cobertura de vías.
Selección del mejor modelo
Vegetación
Al analizar el desempeño de los modelos 2 y 3 en la clasificación de la clase de interés
"Vegetación" (positivos), se observa que ambos modelos presentan diferencias relevantes en
términos de sensibilidad y precisión. El modelo 3 destaca por su mayor sensibilidad
(P_Accuracy: 0,97), lo que significa que identifica correctamente el 97% de los píxeles reales
de vegetación, con solo 63 falsos negativos. Por otro lado, el modelo 2 tiene una sensibilidad
menor (P_Accuracy: 0,91), dejando 192 píxeles reales de vegetación sin detectar. Sin embargo,
53

el modelo 2 muestra una mayor precisión (U_Accuracy: 0,95), indicando que el 95% de las
predicciones positivas son correctas, mientras que el modelo 3 tiene una precisión ligeramente
menor (U_Accuracy: 0,92), con 185 falsos positivos. En términos de acuerdo global ajustado,
el índice Kappa favorece al modelo 3 (0,82 frente a 0,80), lo que refleja un desempeño más
consistente.
Con base en la evaluación de las métricas, se determina que el modelo 3 es el más adecuado
para esta tarea de clasificación. Su alta sensibilidad (0,97) asegura una detección más
exhaustiva de la vegetación, lo que es crucial para minimizar los falsos negativos y garantizar
que la mayor cantidad de áreas de vegetación sean correctamente clasificadas. Aunque el
modelo 2 tiene una precisión superior (0,95), el modelo 3 equilibra mejor la identificación de
píxeles reales de vegetación con una buena precisión (0,92), lo que, junto con su índice Kappa
más alto (0,82), lo convierte en la opción más confiable y eficiente para la identificación de
zonas con vegetación.
Construcciones
Al comparar el desempeño de los modelos 1 y 2 en la identificación de construcciones, se
observa que ambos presentan métricas destacables, aunque con diferencias significativas. El
modelo 2 demuestra una mayor sensibilidad (0,89), lo que significa que identifica
correctamente una mayor proporción de píxeles reales de construcciones, reduciendo los falsos
negativos a 32. Por otro lado, el modelo 1, con una sensibilidad ligeramente menor (0,87),
muestra una leve ventaja en precisión (0,98 frente a 0,97 en el modelo 2), lo que indica que un
mayor porcentaje de sus predicciones como construcciones son correctas. Sin embargo, en
términos de acuerdo global, el índice Kappa del modelo 2 (0,88) supera al del modelo 1 (0,86),
lo que sugiere un mejor desempeño general ajustado por coincidencias aleatorias.
Con base en el análisis, se concluye que el modelo 2 es el más adecuado para la tarea de
identificación de construcciones. Su mayor sensibilidad garantiza una detección más efectiva
de los píxeles reales de construcciones, un factor esencial para minimizar la pérdida de
elementos importantes en procesos de segmentación. Además, su índice Kappa más elevado
refuerza su consistencia global, manteniendo al mismo tiempo una precisión competitiva.
Aunque el modelo 1 reduce ligeramente los falsos positivos, el modelo 2 ofrece un balance
más sólido entre sensibilidad, precisión y confiabilidad general, haciéndolo óptimo para
aplicaciones donde la detección exhaustiva de construcciones es prioritaria.
Vías
En la clasificación de la clase de interés "Vías", se observan diferencias notables en las métricas
de desempeño de los modelos 1 y 2. El modelo 1 destaca por tener una mayor sensibilidad
(P_Accuracy: 0,98), lo que indica que identifica correctamente el 98% de los píxeles reales de
vías, dejando solo 41 falsos negativos. Por otro lado, el modelo 2 presenta una sensibilidad
ligeramente menor (P_Accuracy: 0,97), lo que implica que pierde más píxeles reales de vías
(79 falsos negativos). En términos de precisión, el modelo 1 también es superior, alcanzando
un 98%, lo que refleja que solo el 2% de sus predicciones como vías son incorrectas (51 falsos
positivos), mientras que el modelo 2 tiene una precisión del 96%, con 110 falsos positivos.
Finalmente, el índice Kappa del modelo 1 (0,91) es significativamente más alto que el del
modelo 2 (0,81), lo que sugiere un mejor acuerdo general entre las predicciones y las etiquetas
reales.
54

Tras el análisis, se concluye que el modelo 1 es el óptimo para la clasificación de vías. Su
combinación de alta sensibilidad (0,98) y elevada precisión (0,98) garantiza una detección más
exhaustiva y confiable de los píxeles de vías, minimizando tanto los falsos negativos como los
falsos positivos. Además, su índice Kappa más alto (0,91) confirma un desempeño más
consistente y equilibrado, ideal para aplicaciones donde es crítico detectar y clasificar
correctamente las vías. Aunque el modelo 2 tiene un desempeño aceptable, sus métricas más
bajas en sensibilidad, precisión y Kappa lo colocan en desventaja frente al modelo 1, que ofrece
resultados más robustos y confiables.
Finalmente, en la Tabla 14, se recopilan los modelos que presentaron mejores resultados en la
segmentación de las diferentes coberturas.
Parámetros
Cobertura Modelo
Tamaño Resolución Mejor Época Tiempo
Vegetación 3 218 20cm 26 25h 36m
Construcción 2 320 8cm 42 37h 50m
Vías 1 512 5cm 37 62h 35m
Tabla 14. Modelos seleccionados por cobertura.
Validación (IGAC)
Para el proceso de validación se utilizó los datos abiertos proporcionados por el IGAC, al
identificar una similitud con la escala cartográfica empleada en este trabajo. El instituto en su
modelo de almacenamiento de datos geográficos maneja el levantamiento catastral por clases,
entre las que se encuentran las Construcciones Urbanas y las Construcciones Rurales. En la
Figura 23 (a) se observa una zona que han cartografiado como construcciones urbanas y en la
Figura 23. Construcciones IGAC - Urbano (a), Construcciones IGAC - Rural (b). una zona donde han
delimitado construcciones rurales.
(a)
55

(b)
Figura 23. Construcciones IGAC - Urbano (a), Construcciones IGAC - Rural (b).
Zona urbana
En la Figura 24, resaltada en color rojo, se representa la diferencia simétrica resultante del
contraste entre la capa de las construcciones urbanas del IGAC y la delimitación realizada con
el modelo generado.
Figura 24. Diferencia construcciones en sector urbano.
56

Se evalúa el mejor modelo seleccionado en este trabajo para la cobertura “Construcciones”
mediante una matriz de confusión, tomando como valor verdadero las construcciones urbanas
de fuente IGAC (Ver Tabla 15).
Tabla 15. Matriz de confusión - Validación zona urbana.
VALORES REALES
POSITIVOS NEGATIVOS TOTAL U_ACCURACY KAPPA
POSITIVOS 125 119 244 0,51 0,00
N
Ó
I
C
C NEGATIVOS 14 111 125 0,89 0,00
I
D
E
R
P TOTAL 139 230 369 0,00 0,00
S
E
R
O P_ACCURACY 0,90 0,48 0,00 0,64 0,00
L
A
V
KAPPA 0,00 0,00 0,00 0,00 0,33
En términos generales, el modelo identificó correctamente 125 de los 244 píxeles reales
pertenecientes a la clase "Construcción", lo que representa una precisión del usuario
(U_Accuracy) del 51%. Esto indica que poco más de la mitad de los píxeles clasificados como
"Construcción" son correctos, mientras que el resto son errores de comisión, es decir, píxeles
que fueron asignados erróneamente a esta categoría. Sin embargo, la precisión del productor
(P_Accuracy) de esta clase es notablemente alta, alcanzando el 90%, lo que implica que la
mayoría de los píxeles reales de "Construcción" fueron correctamente identificados.
Por otro lado, para las zonas de "No construcción", se identificaron correctamente 111 de los
125 píxeles reales, con una precisión del usuario (U_Accuracy) de 89%. Sin embargo, se
observa un alto número de falsos negativos (119 píxeles), en los que píxeles reales de
"Construcción" fueron clasificados como "No construcción". Esto evidencia que el modelo
tiene dificultades para diferenciar entre estas dos clases en ciertos contextos.
La precisión global del modelo es del 64%, lo que refleja una mejora moderada en el
desempeño general en comparación con el análisis previo. Sin embargo, el índice Kappa de
0.33 indica un acuerdo leve entre las predicciones del modelo y los datos reales, ajustado por
azar. Esto sugiere que, aunque el modelo tiene un desempeño aceptable en términos globales,
la calidad de la clasificación podría mejorarse considerablemente.
Zona rural
En la Figura 25, resaltada en color rojo, se representa la diferencia simétrica resultante del
contraste entre la capa de las construcciones rurales del IGAC y la delimitación realizada con
el modelo generado.
57

Figura 25. Diferencia construcciones en sector rural
Se evalúa el mejor modelo seleccionado en este trabajo para la cobertura “Construcciones”
mediante una matriz de confusión, tomando como valor verdadero las construcciones rurales
de fuente IGAC (Ver Tabla 16).
Tabla 16. Matriz de confusión - Validación zona rural.
VALORES REALES
POSITIVOS NEGATIVOS TOTAL U_ACCURACY KAPPA
POSITIVOS 40 58 98 0,41 0,00
N
Ó
I
C
C NEGATIVOS 10 172 182 0,95 0,00
I
D
E
R
P TOTAL 50 230 280 0,00 0,00
S
E
R
O P_ACCURACY 0,80 0,75 0,00 0,76 0,00
L
A
V
KAPPA 0,00 0,00 0,00 0,00 0,40
El modelo evaluado presenta resultados dispares en la clasificación de las clases
"Construcción" y "No construcción". Si bien muestra un desempeño aceptable en la
identificación de "No construcción", los resultados para la clase de interés, "Construcción",
evidencian importantes limitaciones.
58

En términos generales, el modelo logró identificar correctamente solo 40 de los 98 píxeles
reales de la clase "Construcción", lo que representa una precisión del productor (P_Accuracy)
del 41%. Este valor indica que, del total de píxeles predichos como "Construcción", solo un
41% pertenece realmente a esa categoría, mientras que el resto fue clasificado incorrectamente.
Además, los errores de omisión en esta clase son significativos, con 58 píxeles que pertenecían
a "Construcción" clasificados erróneamente como "No construcción".
En comparación, la clase "No construcción" obtuvo un mejor desempeño, con un 95% de
precisión del usuario (U_Accuracy), lo que significa que la gran mayoría de los píxeles
clasificados en esta categoría son correctos. Sin embargo, dado que el enfoque del análisis se
centra en las construcciones, este desequilibrio en el rendimiento es una clara limitación para
la aplicabilidad del modelo.
La precisión global del modelo es del 76%, pero el índice Kappa de 0.40 refleja un acuerdo
moderado entre las predicciones del modelo y las etiquetas reales, ajustado por el azar. Este
valor sugiere que, aunque el modelo supera una clasificación aleatoria, su desempeño en la
clase "Construcción" requiere mejoras.
Contraste entre zona urbana y zona rural
El desempeño del modelo al clasificar construcciones varió notablemente entre los sectores
rural y urbano. En el sector rural, aunque el modelo alcanzó una precisión global del 76% y un
índice Kappa de 0.40, su capacidad para identificar correctamente la clase "Construcción" fue
limitada. Esto se refleja en una precisión del usuario (U_Accuracy) de solo el 41%, indicando
un alto número de errores de comisión. La baja diferenciación entre construcciones y elementos
del entorno natural, como vegetación o caminos no pavimentados, podría ser la causa principal
de esta confusión. A pesar de ello, el modelo tuvo una alta precisión del productor
(P_Accuracy) del 80%, lo que sugiere que logró captar la mayoría de las construcciones reales,
aunque con errores al clasificar otros elementos como tales.
Por otro lado, en el sector urbano, el modelo mostró una mejor capacidad para identificar
construcciones, con un U_Accuracy del 51% y un P_Accuracy del 90%. Sin embargo, la
precisión global disminuyó al 64% y el índice Kappa fue de 0.33, lo que indica un menor
acuerdo general entre las predicciones y las etiquetas reales en comparación con el sector rural.
Este resultado puede deberse a la complejidad del entorno urbano, donde las construcciones
están más densamente distribuidas y pueden variar en tamaño y características. Aunque se
logró reducir la confusión entre clases, persisten errores de omisión significativos, con
construcciones reales clasificadas erróneamente como "No construcción". Estas diferencias
resaltan la necesidad de ajustar el modelo para abordar las particularidades de cada tipo de
entorno.
Interpretación visual
Al analizar la Figura 24 y la Figura 25, se observa un leve desfase entre los polígonos
delimitados por el IGAC y la imagen utilizada para el ejercicio, lo que lleva a considerar una
posible imprecisión en la georreferenciación de la imagen base utilizada por la entidad o
divergencia respecto al sistema de referencia utilizado para la misma; consideraciones que
resultan difícil de rectificar debido a que esta información es de acceso restringido. Por otra
59

parte, se observan diferencias en los bordes de las construcciones; el IGAC presenta bordes
rectos, mientras que el modelo genera bordes con ligeras irregularidades.
Existen factores externos por considerar, como el ángulo de captura de la imagen base, la
exposición solar (determinada por la hora y las condiciones climáticas) y la presencia de
sombras.
Aunque se observan discrepancias, que no se relacionan por la diferencia temporal entre
imágenes, la delimitación generada por el modelo muestra un desempeño aceptable respecto al
área contrastada, principalmente en zonas urbanas. El principal interés de este análisis radica
en identificar cambios en la cobertura en diferentes momentos, por lo que es de gran
importancia trabajar con imágenes correctamente georreferenciadas, ya que es el suministro
base para la detección de los cambios. La metodología planteada permite llegar a obtener áreas
con posibles cambios en la cobertura, al establecer un área mínima de alerta, de modo que, al
superar este umbral, se proceda a realizar una revisión detallada de la situación identificada.
60

DISCUSIÓN
Este trabajo tuvo como propósito el planteamiento de una metodología para la identificación
indirecta de cambios en las coberturas de suelos, a través de la aplicación de redes neuronales
y el uso de imágenes de bajo costo y de alta resolución. A partir de imágenes de bajo costo
obtenidas mediante VANTs, este trabajo implementa técnicas de aprendizaje profundo para
segmentación y clasificación de coberturas del suelo, proponiendo una alternativa viable para
la generación de información espacial de manera semiautomática.
El trabajo aporta un enfoque práctico al equilibrio entre precisión y eficiencia en la
segmentación de coberturas con VANTs, lo que lo distingue de investigaciones centradas
exclusivamente en optimizar métricas sin considerar restricciones reales de recursos (Colomina
& Molina, 2014; Liu et al., 2022; Lu et al., 2023; Shin et al., 2015). El uso de imágenes de bajo
costo es una tendencia creciente en estudios catastrales. Investigaciones previas, como la
realizada por Colomina y Molina (2014), demuestran que los VANTs proporcionan imágenes
de alta resolución con costos operativos significativamente menores que los métodos
tradicionales.
Al evaluar los resultados obtenidos en este estudio sobre la identificación de coberturas del
suelo mediante imágenes aéreas de alta resolución y modelos de aprendizaje profundo, es
fundamental compararlos con investigaciones previas para contextualizar su eficacia y
relevancia.
La utilización de la arquitectura U-Net, combinada con ResNet-50 como codificador, ha
demostrado ser efectiva en la segmentación de imágenes aéreas. Estudios previos han indicado
que U-Net, al integrarse con diferentes arquitecturas base como VGG-16, ResNet-50 y
MobileNet, logra precisiones de segmentación del 92%, 93% y 95%, respectivamente (Ahmed
et al., 2021). En este trabajo, el modelo seleccionado para la clase "Vegetación" alcanzó una
sensibilidad del 97% y un índice Kappa de 0,82, el modelo para "Construcciones" obtuvo una
sensibilidad del 89% y un índice Kappa de 0,88 y el modelo para “Vías” alcanzó una
sensibilidad del 98% y un índice Kappa de 0,91. Estos resultados son consistentes con los
hallazgos mencionados, confirmando la eficacia de estas arquitecturas en tareas de
segmentación de alta resolución.
La resolución de las imágenes es un factor determinante en la precisión de la clasificación y la
eficiencia computacional. Investigaciones han demostrado que resoluciones extremadamente
detalladas pueden aumentar la complejidad computacional sin mejoras significativas en la
precisión, Murtaza & Romshoo (2014) destacan que la resolución espacial afecta
significativamente la precisión de la clasificación de coberturas del suelo. Sin embargo,
también señalan que aumentar la resolución más allá de un punto óptimo puede generar
complejidades computacionales sin mejoras proporcionales en la precisión, esto se evidencia
en sus resultados, las imágenes con resolución de 23 m mostraron mayores precisiones,
mientras que resoluciones más finas habrían incrementado la carga computacional sin un
beneficio claro en términos de exactitud. En este estudio, al reducir la resolución de 5 cm/píxel
a 15 cm/píxel, se observó una disminución del tiempo de entrenamiento por época en un 50%,
sin afectar significativamente la precisión de los resultados. Este hallazgo coincide con Murtaza
& Romshoo (2014), que menciona que resoluciones extremadamente detalladas incrementan
la complejidad computacional sin proporcionar beneficios proporcionales en precisión. De
61

manera similar, Benz et al. (2004) concluyeron que resoluciones más altas solo mejoran
marginalmente la precisión en aplicaciones de clasificación de uso del suelo, mientras que
incrementan significativamente el tiempo de procesamiento y los requerimientos de memoria.
Además, Bishop & Nasrabadi (2006) sugieren que, para tareas de clasificación en grandes
áreas, una resolución de 15 cm/píxel puede ser óptima, ya que proporciona suficiente detalle
para identificar clases clave sin sobrecargar los recursos computacionales.
La representación insuficiente de ciertas clases, como "Cuerpos de agua" y "Otros", afectó la
precisión en su identificación. Este desafío es común en estudios de clasificación de uso y
cobertura del suelo, donde la falta de datos balanceados puede conducir a un rendimiento
subóptimo en clases minoritarias (Zhao et al., 2023). Para abordar este problema, la literatura
sugiere el uso de técnicas avanzadas como redes generativas antagónicas para generar datos
sintéticos y ampliar muestras de clases poco representadas: Según Benz et al. (2004), las redes
generativas son eficaces para mejorar la representatividad de clases minoritarias al generar
nuevas instancias sintéticas sin necesidad de recolección de datos adicionales. Además, la
capacidad de las GANs para generar datos realistas ha sido explorada en el contexto de
imágenes de alta resolución (Ahmed et al., 2021), donde se muestra que la generación de
imágenes sintéticas puede contribuir significativamente a mejorar la clasificación,
especialmente en áreas donde los datos de entrenamiento son limitados. Por su parte, Anderson
et al. (1976) también señalan que la ampliación de las muestras de entrenamiento mediante
datos sintéticos puede ayudar a reducir el sesgo en modelos de clasificación, permitiendo una
representación más precisa de las clases poco representadas. Además, métodos como el
aprendizaje por transferencia, el aprendizaje activo y el aprendizaje débilmente supervisado
pueden mejorar la generalización del modelo y aumentar su capacidad para identificar
correctamente categorías con menos datos como lo mencionan investigaciones previas, como
las de Ahmed et al. (2021), que han demostrado que el aprendizaje por transferencia, al
aprovechar modelos previamente entrenados, puede ser eficaz en la mejora de la precisión en
tareas de clasificación con datos limitados. En cuanto al aprendizaje activo, Shin et al. (2015)
destacan cómo este enfoque puede optimizar el proceso de selección de datos para etiquetar,
maximizando la eficiencia del modelo al enfocarse en las muestras más informativas.
La validación del modelo en escenarios urbanos y rurales es esencial para garantizar su
aplicabilidad en diversos contextos geográficos. Los estudios en clasificación de uso y
cobertura del suelo destacan la importancia de evaluar modelos en entornos complejos para
mejorar su robustez y adaptabilidad (Naushad et al., 2021). Resultados positivos obtenidos en
este trabajo sugieren que el modelo propuesto es capaz de generalizar en diferentes escenarios
geográficos cuando se aplican técnicas de ajuste fino y validación cruzada. Los resultados
positivos obtenidos en ambos escenarios en este estudio respaldan la versatilidad del modelo
propuesto.
62

CONCLUSIONES
Los resultados obtenidos en esta investigación confirman que es posible desarrollar una
metodología efectiva para la identificación semiautomática de coberturas del suelo mediante
imágenes de bajo costo y técnicas de aprendizaje profundo, cumpliendo con los objetivos
planteados en este trabajo. El modelo propuesto, basado en la integración de arquitecturas de
redes neuronales como U-Net y ResNet-50, logró niveles de precisión adecuados en la
segmentación de imágenes aéreas obtenidas por VANTs, mostrando un alto potencial en la
generación de información cartográfica para la gestión catastral en Colombia.
A pesar de las limitaciones computacionales y el desbalance de datos en ciertas clases, los
resultados fueron consistentes con investigaciones previas, destacando el potencial de esta
metodología para aplicarse en la generación de información cartográfica para la gestión
catastral en Colombia. El estudio confirma que una resolución moderada puede ofrecer un buen
compromiso entre precisión y eficiencia computacional, especialmente en aplicaciones de gran
escala.
Se implementó un proceso completo desde la adquisición de imágenes aéreas hasta la
segmentación de coberturas del suelo, con un enfoque práctico y ajustado a las necesidades del
contexto catastral colombiano. El modelo alcanzó una precisión global del 94%, con un índice
Kappa promedio de 0.87, lo que evidencia la robustez del enfoque propuesto.
En cuanto a la segmentación de las coberturas del suelo, el modelo mostró un excelente
desempeño en diversas clases. Para vegetación, alcanzó una sensibilidad del 97% y un índice
Kappa de 0.82, lo que demuestra una segmentación precisa y una clasificación confiable. En
el caso de construcciones, a pesar de la similitud espectral con otras coberturas, el modelo logró
una sensibilidad del 89% y una precisión del usuario del 98%, evidenciando su capacidad para
identificar construcciones en entornos variados. Por último, en la segmentación de vías, el
modelo destacó por su alta precisión, obteniendo una sensibilidad del 98% y un índice Kappa
de 0.91, lo que indica una clasificación precisa y generalizable.
La reducción de la resolución de 5 cm/píxel a 15 cm/píxel permitió disminuir el tiempo de
entrenamiento en un 50%, manteniendo una precisión comparable. Esto confirma que un ajuste
adecuado de la resolución puede reducir significativamente los costos computacionales sin
sacrificar la precisión.
La validación se llevó a cabo en áreas urbanas y rurales utilizando cartografía oficial
proporcionada por el IGAC. Los resultados fueron consistentes con los datos oficiales,
confirmando la aplicabilidad del modelo en entornos diversos y su potencial para integrarse en
procesos catastrales a gran escala. Esto refuerza la idea de que tecnologías basadas en redes
neuronales y VANTs pueden desempeñar un papel central en la actualización catastral en
Colombia, reduciendo costos operativos y mejorando la gestión de la información geoespacial.
El modelo propuesto alcanzó resultados comparables a investigaciones previas como las de
Ahmed et al. (2021) y Zhao et al. (2023), con una precisión global superior al 90% en múltiples
clases.
63

El uso de imágenes de VANTs resultó ser una alternativa viable y económica frente a métodos
tradicionales, permitiendo actualizar la información catastral de manera eficiente y asequible.
La metodología propuesta se alinea con la Estrategia Nacional de Catastro Multipropósito del
CONPES 3958, demostrando su aplicabilidad para proyectos de gestión territorial en regiones
con recursos limitados.
En conclusión, este estudio demuestra que la integración de redes neuronales profundas y
VANTs puede transformar significativamente el proceso de actualización catastral, mejorando
la precisión, reduciendo costos y aumentando la eficiencia en la gestión territorial en Colombia.
Con recursos técnicos adecuados y metodologías de validación robustas, esta tecnología tiene
el potencial de escalar y aplicarse a nivel nacional, contribuyendo al desarrollo territorial
sostenible.
64

FUTUROS TRABAJOS
Durante el desarrollo de este trabajo, se identificaron algunos inconvenientes que influyeron
en el desempeño general del proyecto y en los resultados obtenidos. Estas limitaciones, si bien
no desvirtúan el aporte del estudio, constituyen puntos importantes a considerar para
investigaciones futuras:
1. Limitaciones del equipo de cómputo: El procesamiento de imágenes aéreas de alta
resolución demandó un esfuerzo significativo del equipo utilizado, lo que resultó en
largos tiempos de entrenamiento y, en algunos casos, en cuellos de botella que limitaron
la posibilidad de experimentar con configuraciones más complejas de la red neuronal.
Este factor subraya la importancia de contar con equipos más robustos para abordar
proyectos de esta naturaleza.
2. Restricción del dataset: El tamaño del conjunto de datos utilizado no fueron suficientes
para garantizar un buen desempeño en la identificación de todas las clases de coberturas
definidas. Específicamente, en las coberturas de “Cuerpos de agua” y “Otros” al ser de
las cinco coberturas analizadas quienes presentaron resultados poco satisfactorios,
probablemente debido a la insuficiencia de datos representativos en estas categorías.
Esto pone de manifiesto la necesidad de ampliar y diversificar el dataset en futuros
estudios para lograr una mejor generalización del modelo.
3. Resolución extremadamente detallada de las imágenes: Aunque la resolución de 5 cm
por píxel permitió un análisis muy detallado, esta alta resolución resultó
contraproducente en algunos casos. Además de agravar las limitaciones del equipo
(como se menciona en el punto 1), la complejidad computacional aumentó
considerablemente, lo que prolongó el tiempo de entrenamiento. No obstante, al reducir
la resolución de las imágenes a 15 cm por píxel, se observó una mejora significativa en
el rendimiento computacional: el tiempo de entrenamiento por época disminuyó casi
un 50%, pasando de 50 minutos a 20 minutos, sin afectar significativamente la precisión
de los resultados. Este cambio demostró que una resolución más adecuada al alcance
del análisis puede equilibrar precisión y eficiencia computacional.
Estos aspectos resaltan la necesidad de equilibrar las decisiones técnicas y metodológicas según
los recursos disponibles y el alcance esperado de la investigación. Mejorar las capacidades
computacionales, ajustar la resolución de las imágenes a la escala requerida, y disponer de
datasets más completos y balanceados serán acciones clave para superar estas limitaciones y
mejorar los resultados en estudios futuros sobre segmentación de coberturas a partir de
imágenes aéreas.
65

BIBLIOGRAFÍA
Ahmed, I., Ahmad, M., & Jeon, G. (2021). A real-time efficient object segmentation system based on
U-Net using aerial drone images. Journal of Real-Time Image Processing, 18(5).
https://doi.org/10.1007/s11554-021-01166-z
Anderson, J., Hardy, E., & Roach, J. (1976). A Land Use and Land Cover Classification System for
Use with Remote Sensor Data. GEOLOGICAL SURVEY PROFESSIONAL PAPER 964. doi:
https://doi.org/10.3133/pp964
Bambó, R., & García, M. (2018). Mapping Urbanism, Urban Mapping. In C. Díez, & J. Monclús, Urban
Visions (pp. 237 - 246). Zaragoza: Abada editores.
Barrios, J. I. (2022). Health Big DATA. From Redes Neuronales Convolucionales:
https://www.juanbarrios.com/redes-neurales-convolucionales/
Benz, U., Hofmann, P., Willhauck, G., Lingenfelder, I., & Heynen, M. (2004). Multi-resolution, object-
oriented fuzzy analysis of remote sensing data for GIS-ready information. ISPRS Journal of
Photogrammetry and Remote Sensing, Volume 58(Issues 3–4), Pages 239-258.
Bishop, C. M., & Nasrabadi, N. M. (2006). Pattern recognition and machine learning (Vol. 4, No. 4, p.
738). New York: springer.
Blaschke, T. (2010). Object based image analysis for remote sensing. ISPRS Journal of
Photogrammetry and Remote Sensing, Volume 65, Issue 1(ISSN 0924-2716), Pages 2-16. doi:
https://doi.org/10.1016/j.isprsjprs.2009.06.004.
Blaschke, T., Hay, G., Kelly, M., Lang, S., Hofmann, P., Addink, E., Feitosa, R. Q., Van der Meer, F.,
Van der Werff, H., Van Coillie, F., & Tiede, D. (2014). Geographic Object-Based Image Analysis
– Towards a new paradigm. ISPRS Journal of Photogrammetry and Remote Sensing, Volume 87,
Pages 180-191.
Chen, L., Bentley, P., Mori, K., Misawa, K., Fujiwara, M., & Rueckert, D. (2019). Self-supervised
learning for medical image analysis using image context restoration. Medical Image Analysis, 58.
https://doi.org/10.1016/j.media.2019.101539
Cheng, Y., & Li, B. (2021). Image Segmentation Technology and Its Application in Digital Image
Processing. In Asia-Pacific Conference on Image Processing, Electronics and Computers (IPEC)
(pp. 1174 - 1177). IEEE.
Cohen, J. (1960). A Coefficient of Agreement for Nominal Scales. Educational and Psychological
Measurement, 20, 37 - 46. doi: https://doi.org/10.1177/001316446002000104
Colomina, I., & Molina, P. (2014). Unmanned aerial systems for photogrammetry and remote sensing:
A review. ISPRS Journal of Photogrammetry and Remote Sensing, 92, 79-97. doi:
10.1016/j.isprsjprs.2014.02.013
Congalton, R. (1991). A review of assessing the accuracy of classifications of remotely sensed data.
Remote Sensing of Environment, Volume 37, 35-46. doi: https://doi.org/10.1016/0034-
4257(91)90048-B
DANE. (2020). Decreto 148 DE 2020. Por el cual se modifican los Capítulos 1 y 2 del Título 2 de la
Parte 2 del Libro 2 “DISPOSICIONES ESPECÍFICAS INSTITUTO GEOGRÁFICO AGUSTÍN
CODAZZI (IGAC)" del Decreto número 1170 de 2015.
66

DNP, D. N. (2018). Documento CONPES 3958: Estrategia para la implementación del Catastro
Multipropósito en Colombia. Departamento Nacional de Planeación. Bogotá, Colombia.
DNP, D. N. (2019). Plan Nacional de Desarrollo 2018-2022: Pacto por Colombia, Pacto por la Equidad.
Bogotá, Colombia.
DNP, D. N. (2022). Plan Nacional de Desarrollo 2022-2026. Bogotá, Colombia.
DNP, D. N. (2023). Documento CONPES 4128: Reajuste de avalúos catastrales para la vigencia 2024.
Departamento Nacional de Planeación. Bogotá, Colombia.
Dong, S., Zhao, Y., & Chen, Z. (2022). Remote Sensing Road Segmentation Based on Feature
Extraction Optimization and Skeleton Detection Optimization. Lecture Notes in Electrical
Engineering, 757. https://doi.org/10.1007/978-981-16-5735-1_28
Fayaz, M., Nam, J., Dang, L. M., Song, H. K., & Moon, H. (2024). Land-Cover Classification Using
Deep Learning with High-Resolution Remote-Sensing Imagery. Applied Sciences (Switzerland),
14(5). https://doi.org/10.3390/app14051844
Foody, G. (2002). Status of land cover classification accuracy assessment. Remote Sensing of
Environment, 80, 185-201. doi: https://doi.org/10.1016/S0034-4257(01)00295-4
Gao, J. (2009). Digital Analysis of Remotely Sensed Imagery. McGraw Hill Professional.
Goodfellow, I., Bengio, Y., & Courville, A. (2016). Deep Learning. The MIT Press.
Hao, M., Dong, X., Jiang, D., Yu, X., Ding, F., & Zhuo, J. (2024). Land-use classification based on
high-resolution remote sensing imagery and deep learning models. PLOS ONE, 19(4). doi:
10.1371/journal.pone.0300473
He, K., Zhang, X., Ren, S., & Sun, J. (2016). Deep Residual Learning for Image Recognition. 2016
IEEE Conference on Computer Vision and Pattern Recognition (CVPR). Las Vegas, NV, USA:
IEEE. doi:10.1109/CVPR.2016.90
Heaton, J. (2018). Artificial Intelligence for Humans, Vol 3: Neural Networks and Deep Learning.
Heaton Research, Inc.
IGAC, I. G. (2020). Uso de tecnologías emergentes para la actualización catastral. Bogotá, Colombia.
LeCun, Y., Bengio, Y., & Hinton, G. (2015). Deep learning. Nature, 521(7553), 436-444.
doi:10.1038/nature14539
Li, W., Li, Y., Gong, J., Feng, Q., Zhou, J., Sun, J., Shi, C., & Hu, W. (2021). Urban water extraction
with uav high-resolution remote sensing data based on an improved u-net model. Remote Sensing,
13(16). https://doi.org/10.3390/rs13163165
Li, Z., Liu, W., Wu, G., & Yang, S. (2023). Semantic segmentation of unmanned aerial vehicle image
based on Resnet-Unet. ICIIBMS 2023 - 8th International Conference on Intelligent Informatics
and Biomedical Sciences. https://doi.org/10.1109/ICIIBMS60103.2023.10347663
Lillesand, T., Kiefer, R., & Chipma, J. (2015). Remote Sensing and Image Interpretation, 7th Edition.
Wiley. From https://www.bkbcollege.in/upload/dpt_book/1669887716.pdf
Lim, T., Kim, J., Kim, W., & Song, W. (2023). A Study on Wetland Cover Map Formulation and
Evaluation Using Unmanned Aerial Vehicle High-Resolution Images. Drones, 7.
doi:10.3390/drones7080536
67

Liu, X., Lian, X., Yang, W., Wang, F., Han, Y., & Zhang, Y. (2022). Accuracy Assessment of a UAV
Direct Georeferencing Method and Impact of the Configuration of Ground Control Points. Drones,
6(2). https://doi.org/10.3390/drones6020030
Liu, Y., Sun, Y., Tao, S., Wang, M., Shen, Q., & Huang, J. (2021, Abril). Discovering Potential Illegal
Construction Within Building Roofs from UAV Images Using Semantic Segmentation and
Object-Based Change Detection. Photogrammetric Engineering & Remote Sensing, 87 (4), 263–
271.
Long, J., Shelhamer, E., & Darrell, T. (2015). Fully Convolutional Networks for Semantic
Segmentation (pp. 3431–3440).
Lu, D., & Weng, Q. (2007). A survey of image classification methods and techniques for improving
classification performance. International Journal of Remote Sensing, 28(5), 823–870. doi:
https://doi.org/10.1080/01431160600746456
Lu, T., Wan, L., Qi, S., & Gao, M. (2023). Land Cover Classification of UAV Remote Sensing Based
on Transformer–CNN Hybrid Architecture. Sensors, 23(11). https://doi.org/10.3390/s23115288
Majidizadeh, A., Hasani, H., & Jafari, M. (2023, febrero). Semantic Segmentation of Uav Images Based
on U-Net in Urban Area. ISPRS Annals of the Photogrammetry, Remote Sensing and Spatial
Information Sciences, 10, 451-457.
Marmanis, D., Datcu, M., Esch, T., & Stilla, U. (2016). Deep learning earth observation classification
using ImageNet pretrained networks. IEEE Geoscience and Remote Sensing Letters, 13(1).
https://doi.org/10.1109/LGRS.2015.2499239
Mohamed, A. (2017). Monitoring of Temporal and Spatial Changes of Land Use and Land Cover in
Metropolitan Regions through Remote Sensing and GIS. Natural Resources, 8, 353-369.
doi:10.4236/nr.2017.85022
Molnar, C. (2021, 08 17). Interpretable Machine Learning. In C. Molnar, A Guide for Making Black
Box Models Explainable. Leanpub.
Murtaza, K. O., & Romshoo, S. A. (2014). Assessing the Impact of Spatial Resolution on the Accuracy
of Land Cover Classification. Journal of Himalayan Ecology & Sustainable Development, 9.
Naushad, R., Kaur, T., & Ghaderpour, E. (2021). Deep transfer learning for land use and land cover
classification: A comparative study. Sensors, 21(23). https://doi.org/10.3390/s21238083
Nex, F., & Remondino, F. (2014). UAV for 3D mapping applications: a review. Applied Geomatics,
6(1), 1-15. doi:10.1007/s12518-013-0120-x
Nielsen, M. (2015). Neural Networks and Deep Learning.
Nwankpa, C., Ijomah, W., Gachagan, A., & Marshall, S. (2018). Activation Functions: Comparison of
trends in Practice and Research for Deep Learning.
Olofsson, P., Foody, G. M., Herold, M., Stehman, S. V., Woodcock, C. E., & Wulder, M. A. (2014).
Good practices for estimating area and assessing accuracy of land change. Remote sensing of
Environment, 148, 42-57.
Procuraduría General de la Nación. (2021). Informe sobre la situación de la actualización catastral en
Colombia. Bogotá, Colombia.
Purba, A., Perceka, D., Wardhana, W., & Adisaputro, D. (2023). Land-Cover Classification with Self-
Supervised ResNet50 (Integrating Plantation Data). 2023 International Workshop on Artificial
68

Intelligence and Image Processing (IWAIIP), 76–81.
https://doi.org/10.1109/IWAIIP58158.2023.10462815
Raj, S., Jose, C., & Supriya, M. (2017). Hardware realization of canny edge detection algorithm for
underwater image segmentation using field programmable gate arrays. journal of Engineering
Science and Technology, 12(9), 2536-2550.
Richards, J. (2022). Remote Sensing Digital Image Analysis. Springer. doi:
https://doi.org/10.1007/978-3-030-82327-6
Rojas, R. (2013). Neural Networks A Systematic Introduction. Springer Berlin, Heidelberg. doi:
https://doi.org/10.1007/978-3-642-61068-4
Ronneberger, O., Fischer, P., & Brox, T. (2015). U-Net: Convolutional Networks for Biomedical Image
Segmentation. Lecture Notes in Computer Science (Including Subseries Lecture Notes in
Artificial Intelligence and Lecture Notes in Bioinformatics), 9351, 234–241.
https://doi.org/10.1007/978-3-319-24574-4_28
Rosado, Q., & María, E. (2018). Introduction to applied photogrammetry and cartography for civil
engineering. Retrieved 4 12, 2024 from http://dehesa.unex.es/handle/10662/7337.
Ruwaimana, M., Satyanarayana, B., Otero, V., Muslim, A. M., Muhammad Syafiq, A., Ibrahim, S.,
Raymaekers, D., Koedam, N., & Dahdouh-Guebas, F. (2018). The advantages of using drones
over space-borne imagery in the mapping of mangrove forests. PLoS ONE, 13(7).
https://doi.org/10.1371/journal.pone.0200288
Shafiq, M., & Gu, Z. (2022). Deep Residual Learning for Image Recognition: A Survey. In Applied
Sciences (Switzerland) (Vol. 12, Issue 18). https://doi.org/10.3390/app12188972
Shin, J. S., Lee, T. H., Jung, P. M., & Kwon, H. S. (2015). A Study on Land Cover Map of UAV
Imagery using an Object-based Classification Method. Journal of Korean Society for Geospatial
Information System, 23(4). https://doi.org/10.7319/kogsis.2015.23.4.025
Su, Z., Li, W., Ma, Z., & Gao, R. (2022). An improved U-Net method for the semantic segmentation of
remote sensing images. Applied Intelligence, 52(3). https://doi.org/10.1007/s10489-021-02542-9
Tomlin, C. D. (1990). Geographic information systems and cartographic modeling (Vol. 249).
Englewood Cliffs, NJ: Prentice Hall.
Trenčanová, B., Proença, V., & Bernardino, A. (2022). Development of Semantic Maps of Vegetation
Cover from UAV Images to Support Planning and Management in Fine-Grained Fire-Prone
Landscapes. Remote Sensing, 14(5). https://doi.org/10.3390/rs14051262
Xiang, H., & Tian, L. (2011). Development of a low-cost agricultural remote sensing system based on
an autonomous unmanned aerial vehicle (UAV). Biosystems Engineering, 108(2).
https://doi.org/10.1016/j.biosystemseng.2010.11.010
Yuan, X., Shi, J., & Gu, L. (2021). A review of deep learning methods for semantic segmentation of
remote sensing imagery. In Expert Systems with Applications (Vol. 169).
https://doi.org/10.1016/j.eswa.2020.114417
Zhang, C., Jiang, W., & Zhao, Q. (2021). Semantic segmentation of aerial imagery via split‐attention
networks with disentangled nonlocal and edge supervision. Remote Sensing, 13(6).
https://doi.org/10.3390/rs13061176
69

Zhao, S., Tu, K., Ye, S., Tang, H., Hu, Y., & Xie, C. (2023). Land Use and Land Cover Classification
Meets Deep Learning: A Review. In Sensors (Basel, Switzerland) (Vol. 23, Issue 21).
https://doi.org/10.3390/s23218966
Zhu, X., Tuia, D., Mou, L., Xia, G.-S., Zhang, L., Xu, F., & Fraundorfer, F. (2017). Deep Learning in
Remote Sensing: A Comprehensive Review and List of Resources. IEEE Geoscience and Remote
Sensing Magazine, 5(4), 8-36. doi:10.1109/MGRS.2017.2762307
70