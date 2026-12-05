DETECCIÓN DE CANCER DE MAMA EN IMÁGENES MICROSCOPICAS DE BIOPSIAS
JOHN BREYNER TACAN PASCUAZA
UNIVERSIDAD DEL VALLE
FACULTAD DE INGENIERÍA
ESCUELA DE INGENIERIA ELÉCTRICA Y ELECTRÓNICA
SANTIAGO DE CALI
JUNIO 2023

DETECCIÓN DE CANCER DE MAMA EN IMÁGENES MICROSCOPICAS DE BIOPSIAS
JOHN BREYNER TACAN PASCUAZA
TRABAJO PRESENTADO PARA OPTAR
POR EL TITULO DE INGENIERO
ELECTRÓNICO
DIRECTORES
HUMBERTO LOAIZA CORREA, PHD
SANDRA ESPERANZA NOPE, PHD
Grupo de investigación Percepción y sistemas inteligentes
ESCUELA DE INGENIERIA ELÉCTRICA Y ELECTRÓNICA
FACULTAD DE INGENIERÍA
UNIVERSIDAD DEL VALLE
SANTIAGO DE CALI
JUNIO 2023

Contenido
RESUMEN
ABSTRACT
1 INTRODUCCION 5
1.1 justificación 5
1.2 Objetivos 6
1.2.1 Objetivo General 6
1.2.2 Objetivos específicos 6
1.3 Descripción del trabajo 7
1.4 Organización de los capítulos 7
2 ANTECEDENTES Y MARCO TEORICO 8
2.1 Revisión Bibliográfica 8
2.1.1 Antecedentes Nacionales 8
2.1.2 Antecedentes Internacionales 8
2.1.3 Discusión 10
2.2 Marco Teórico 11
2.2.1 Imágenes histológicas 11
2.2.2 Histograma 11
2.2.3 segmentación 11
2.2.4 Discusión 11
3 SOLUCION PROPUESTA 11
3.1 Etapa 1: Preprocesamiento 11
3.2 Etapa 2: segmentación 11
3.3 Etapa 3: Extracción de características 11
3.4 Etapa 4: Clasificación 11
3.5 Conclusiones 11
4 PRUEBAS Y RESULTADOS 11
4.1 Descripción del dataset 11
4.2 Etapa 1: Preprocesamiento 11
4.2.1 Descripción 11
4.2.2 Procedimiento 11
4.2.3 Resultado y análisis 11
4.3 Etapa 2: Segmentación 11

4.3.1 Descripción 11
4.3.2 Procedimiento 11
4.3.3 Resultado y análisis 11
4.4 Etapa 3: Extracción de características 11
4.4.1 Descripción 11
4.4.2 Procedimiento 11
4.4.3 Resultado y análisis 11
4.5 Etapa 4: Clasificación 12
4.5.1 Descripción 12
4.5.2 Procedimiento 12
4.5.3 Resultado y análisis 12
4.6 Post-procesamiento 12
4.7 Alcances y limitaciones del sistema desarrollado 12
5 CONCLUSIONES GENERALES 12
6 TRABAJOS FUTUROS 12
7 REFERENCIAS 33

RESUMEN
ABSTRACT
1 INTRODUCCIÓN
En este Trabajo propuesto se pretende implementar un método de detección de cáncer presente
en imágenes microscópicas del tejido mamario de pacientes, aplicando técnicas de aprendizaje de
maquina y reconocimiento de patrones.
El diagnóstico temprano de enfermedades como el cáncer de mama puede ampliar
considerablemente las posibilidades de supervivencia de una persona ya que facilita un rápido
tratamiento y manejo clínico posterior. Desde hace varias décadas con el advenimiento de las
nuevas tecnologías se vienen desarrollando diferentes herramientas como los clasificadores
automáticos, que se espera en un futuro puedan ser utilizadas para el diagnóstico temprano de
enfermedades. Estos sistemas automáticos en la actualidad hacen parte de trabajos académicos y
de investigación que buscan explorar las posibilidades de las máquinas de aprendizaje y su
aplicación en diversos campos de la salud.
En las investigaciones sobre herramientas de apoyo para la detección de cáncer en sus diferentes
etapas se han desarrollado varios modelos de predicción, destacándose en tiempos recientes las
máquinas de aprendizaje automático (Machine Learning), los cuales a partir de conjuntos de datos
complejos pueden descubrir e identificar patrones y relaciones entre ellos, con el objetivo de
predecir la presencia o ausencia de cáncer en imágenes diagnosticas.
El propósito del trabajo de grado es implementar un método de detección de cáncer de mama por
medio de clasificación de características presentes en imágenes microscópicas de biopsias utilizando
máquinas de aprendizaje. Inicialmente se procesa el conjunto de datos de cáncer de mama para
realizar la extracción de características, a continuación, se realiza un análisis y selección de los datos,
y por último se realiza el entrenamiento y prueba de los algoritmos de aprendizaje. El desempeño
de los clasificadores se evaluará mediante métricas estadísticas.
Para cumplir el propósito presentado, se plantea un procedimiento en donde cada objetivo
específico se alcanza mediante la realización de una serie de actividades cronológicamente
ordenadas que aportan a la realización y alcance del objetivo general del trabajo de grado.
1.1 justificación
El cáncer de mama es una problemática de salud muy acentuada en países en vía de desarrollo, y
Colombia no es la excepción. Según un informe presentado por el fondo colombiano de

enfermedades de alto costo, el tiempo promedio general para la confirmación de un diagnóstico de
cáncer de mama es de 36 días, y hasta el primer tratamiento es de 60 días, sin embargo, este
promedio varía según la región del país, por ejemplo, en Bogotá y la región central se reportaron los
tiempos más cortos para la confirmación del diagnóstico, con estimaciones inferiores a la nacional.
Por su parte, en la región Caribe se observó la espera más larga. Uno de los muchos motivos por los
cuales se acentúan los tiempos de demora en la entrega de resultados es que muchas veces la
demanda de muestras histológicas a evaluar excede la capacidad operativa del experto, induciendo
a posibles malos diagnósticos por consecuencia de factores como: cansancio, pérdida de la agudeza
visual, falta de recursos mínimos para los laboratorios de anatomía patológica. lo que sugiere que
se deben fortalecer las acciones que dirijan a mecanismos de detección temprana del cáncer. Las
nuevas tecnologías juegan un papel importante para establecer estrategias que contribuyan a la
solución del problema. El desarrollo de la Inteligencia Artificial se posiciona con fuerza como
herramienta de apoyo en sectores donde los centros médicos no tienen la capacidad operativa, ya
sea como personal médico o de infraestructura.
De acuerdo con una nota publicada por la revista Science Daily [1], investigadores del Houston
Methodist Hospital desarrollaron un software de inteligencia artificial (IA) que traduce de forma
intuitiva información sobre el diagnóstico de cáncer de mama, 30 veces más rápido que un humano
y con 99 por ciento de precisión. Mientras que la revisión manual de 50 gráficos les tomó a dos
médicos entre 50 a 70 horas. (IA), el software revisó 500 gráficos en un par de horas, lo que ahorró
más de 500 horas al médico. "La revisión precisa de tantos gráficos sería prácticamente imposible
sin la IA", dice Stephen T. Wong, Ph.D., PE, presidente del Departamento de Medicina de Sistemas
y Bioingeniería del Instituto de Investigación Metodista de Houston.
En la propuesta presentada se desarrollará un clasificador que permita indicar si en imágenes
microscópicas de tejido mamario hay presencia de cáncer. Se espera contribuir al avance y
apropiación del conocimiento en sistemas automáticos de ayuda en el diagnóstico de imágenes
histológicas y contribuir a la reducción de muertes por cáncer de mama.
1.2 Objetivos
1.2.1 Objetivo General
Establecer la presencia o ausencia de tejido canceroso en imágenes microscópicas de biopsia de
tejido mamario, utilizando técnicas de procesamiento de imágenes y de aprendizaje máquina.
1.2.2 Objetivos específicos
I. Implementar algoritmos de visión artificial que extraigan de manera automática
características observables en imágenes microscópicas de biopsias usadas por los
especialistas, para establecer la presencia o ausencia de cáncer
II. Entrenar una máquina de aprendizaje para establecer la presencia o ausencia de cáncer,
a partir de las características extraídas automáticamente de las imágenes microscópicas.
III. Determinar el desempeño del sistema propuesto mediante un protocolo de pruebas.
IV. Establecer los alcances y limitaciones del sistema.

1.3 Descripción del trabajo
1.4 Organización de los capítulos
El documento se estructura en siete capítulos que se interrelacionan entre sí, ya que cada uno se
apoya en la información proporcionada en los capítulos precedentes. A continuación, se presenta
una breve descripción del contenido de cada capítulo.
Capítulo uno: titulado "Introducción", tiene como objetivo proporcionar una visión completa del
trabajo. En este capítulo se expone la motivación y la razón detrás de la realización del estudio,
Además, se establecen los objetivos que se pretenden lograr y se ofrece una breve descripción de
la solución propuesta.
Capitulo dos: titulado “Antecedentes y marco teórico”, se lleva a cabo una exhaustiva revisión
bibliográfica sobre el procesamiento y segmentación de regiones de interés en imágenes
histológicas, así como de clasificación de estas regiones de interés. Este proceso de búsqueda se
realiza con el propósito de identificar las mejores prácticas llevadas a cabo por diversos autores en
este campo. A partir del análisis de la literatura recopilada, se construye un marco teórico en el que
se describen los conceptos fundamentales que se emplearán en la solución propuesta.
Capitulo tres: titulado “Solución propuesta”, se fundamenta en la exhaustiva búsqueda bibliográfica
y se respalda en el marco teórico establecido. En este capítulo se presenta de manera técnica y
detallada la implementación de la solución, abordando cada una de las etapas clave del proceso de
análisis de las imágenes histológicas. Estas etapas incluyen el preprocesamiento de las imágenes, la
extracción y selección de características relevantes, así como la clasificación de las mismas. Se brinda
una descripción minuciosa de cada una de estas etapas, ofreciendo un enfoque completo.
Capitulo cuatro: titulado “Pruebas y resultados”, se lleva a cabo una evaluación detallada de la
solución propuesta, y se presentan los resultados obtenidos. Se pone énfasis en aspectos
fundamentales, como la identificación del modelo de clasificación con el mejor rendimiento.
Además, se destacan las características seleccionadas para el entrenamiento de las máquinas de
aprendizaje, resaltando su relevancia en el logro de los resultados alcanzados, Finalmente, se
describen los alcances y limitaciones del modelo implementado, a partir de los resultados.
Capitulo cinco: titulado “Conclusiones generales”, aquí se presentan las conclusiones obtenidas del
desarrollo, revisando cada etapa del proceso y evaluando el cumplimiento de los objetivos
establecidos.
Capitulo seis: titulado “Trabajos futuros”, se exploran las posibles mejoras en el desarrollo de la
solución propuesta, basadas en las conclusiones obtenidas. Se identifican áreas de oportunidad y se
sugieren enfoques para futuros trabajos que podrían impulsar y perfeccionar la solución planteada.
Capitulo siete: titulado “Referencias bibliográficas”, Como cierre del documento, se presenta una
lista detallada de las fuentes bibliográficas consultadas. Esta lista incluye diversos recursos, como
artículos, libros, informes y revistas, que fueron fundamentales para obtener la información
presentada a lo largo del documento. Además de estas fuentes, también se consultaron otras
fuentes relevantes, como conferencias, tesis y documentos técnicos, que enriquecieron el

contenido y respaldaron el desarrollo del trabajo. Esta lista de fuentes proporciona una base sólida
y confiable para aquellos interesados en profundizar en los temas abordados en este documento.
2 ANTECEDENTES Y MARCO TEORICO
Es de conocimiento general que con apoyo de herramientas tecnológicas es posible desarrollar e
implementar sistemas de diagnóstico de cáncer de seno, lo cual permite agilizar procesos, aumentar
la confiabilidad del diagnóstico, agilizar la entrega de resultados. Por lo cual existen diversos aportes
a nivel nacional e internacional en este campo interdisciplinario. los artículos seleccionados como
referentes del trabajo de grado se muestran a continuación:
La consulta Bibliográfica para la realización de los antecedes se realizó en revistas indexadas por
Colciencias publicadas por las mejores universidades de Colombia y a nivel internacional en las bases
de datos de IEEE, Scopus, Deusto knowledge hub, PeerJ Computer Science. Es importante resaltar
que las fechas de publicación de los antecedes que se mencionan en cuestión tienen un periodo de
publicación desde 2014 hasta 2022.
Las palabras claves utilizadas en la búsqueda bibliográfica fueron:
Machine Learning, Breast Cáncer, feature extraction, pattern recognition, artificial vision, Computer
vision, histological images.
2.1 Revisión Bibliográfica
2.1.1 Antecedentes Nacionales
En [2], se presenta un proyecto de colaboración entre la Universidad Nacional de Colombia con
universidades e instituciones médicas de Estados Unidos, Donde se propuso un método de
detección automática de carcinoma ductal invasivo en imágenes de portaobjetos, donde se
presentan enfoques que utilizan redes neuronales profundas para el análisis de estas imágenes. Por
el cual se comparan redes neuronales convolucionales con un sistema de clasificación basado en
bosque aleatorio (random forest), logrando resultados de detección con una exactitud entre 77% y
84%.
En [3], se presenta un proyecto de colaboración del grupo de investigación eVida de la Universidad
de Deusto en Bilbao España con la clínica Colsanitas de Colombia, donde se propone un método de
clasificación competitivo, especialmente en la clase de carcinoma mediante deep learning a partir
de imágenes histopatológicas, empleando modelos pre-entrenados de arquitectura VGG16 y
VGG19, que siguiendo una estrategia de conjunto para la toma del promedio de las probabilidades
de predicción ajustan el rendimiento de clasificación de las arquitecturas. El modelo se probó sobre
un conjunto de datos de 845 imágenes; reportando resultados que alcanzan el 95% de exactitud en
la clasificación.
2.1.2 Antecedentes Internacionales
En [4], se presenta un método de detección de cáncer de mama usando algoritmo fuzzy-ID3 con
método FUZZYDBD. El cual tenía como objetivo resolver las limitaciones del algoritmo ID3 mediante
la implementación de sistemas difusos y técnicas de árbol de decisión con el algoritmo ID3, este
estudio también analizó los resultados utilizando tres conjuntos de datos de cáncer de mama: WBCD

(Original), WDBC (Diagnóstico) y Coimbra. Además, se realiza la comparación del algoritmo con los
métodos existentes para verificar la capacidad y el rendimiento del método propuesto. Este estudio
identificó que la combinación del algoritmo con el método FUZZYDBD es confiable, robusto y logró
un buen desempeño en la clasificación del cáncer de mama.
En [5], se propone un sistema novedoso de diagnóstico asistido por computadora (CADx) utilizado
para el diagnóstico automático de detección de cáncer de mama a partir de imágenes
histopatológicas (Histo-CADx). Este método se basa en dos etapas de fusión. La primera etapa
implica la investigación del impacto de fusionar varias técnicas de aprendizaje profundo (DL) con
métodos de extracción de características como (handcrafted feature extraction), utilizando el
método de auto-encoder en deep learning para examinar y buscar un conjunto adecuado de
funciones que podrían mejorar el rendimiento de Histo-CADx. La segunda etapa de fusión construye
un sistema de clasificación múltiple (MCS) para fusionar las salidas de tres clasificadores, para
mejorar aún más la precisión del Histo-CADx propuesto. El rendimiento de Histo-CADx se evaluó
utilizando dos conjuntos de datos públicos BreakHis y ICIAR 2018. Los resultados del análisis de
ambos conjuntos de datos verificaron que las dos etapas de fusión de Histo-CADx mejoraron con
éxito la precisión del CADx en relación a otros métodos que usaron redes neuronales
convolucionales y deep learning.
En [6], se propone un modelo de conjunto en el que agrupa cuatro modelos machine learning:
Support Vector Machine, Logistic Regression, Decision Tree y k-Nearest Neighbours (kNN) que
mediante el método SLSQP asigna cada peso a cada modelo de clasificación y la predicción de cada
clasificador se combina mediante la técnica “soft voting” logrando como resultado una precisión del
modelo combinado del 97.88%
En [7], se integra un algoritmo de extracción de características no supervisado basado en
aprendizaje profundo. Los stacked auto-encoders, con un modelo de máquina de vector de soporte
(SAE-SVM) para el diagnóstico de cáncer de mama. Los stacked auto-encoders con el pre-
entrenamiento greedy layerwise y un algoritmo de actualización de impulso mejorado son usados
para extraer características necesarias de los datos originales para luego emplear un modelo
“support vector machine” que se encarga de clasificar las muestras con nuevas características en
tumores malignos y benignos. Se evaluó el modelo propuesto con el conjunto de datos de cáncer
de mama de diagnósticos de Wisconsin obteniendo como resultado una precisión del 98.25%
En [8], se analiza un conjunto de datos de cáncer de mama de Wisconsin para evaluar el desempeño
de modelos supervisados y no supervisados en la clasificación de cáncer de mama. El procesamiento
del dataset para la selección de características se realiza mediante “Feature scaling” y el análisis de
componentes principales (PCA). Para el análisis de los datos se crea un modelo de referencia
utilizando el algoritmo Random Forest y a continuación se entrenan y prueban varios modelos en
los datos. Entre todos los modelos evaluados, solo cuatro modelos, es decir, Ensemble Voting
Classifier, Logistics Regression, SVM Tuning y AdaBoost tuvieron una precisión de al menos 98 %.
Basado en los resultados de la precisión, ROC-AUC, medición F1 y tiempo computacional de los
modelos, el conjunto mostró el mayor potencial en la clasificación del cáncer de mama del conjunto
de datos dado. Concluyendo que el enfoque ensemble voting es excelente como modelo de
predicción para el diagnóstico de cáncer de mama.

En [9], se implementa un método que combina el método de ganancia de información y el sistema
de inferencia difusa neuronal adaptativa de agrupamiento sustractivo (IG-SCANFIS), para el
diagnóstico del cáncer de mama, se reduce la dimensión de los atributos mediante el método de
ganancia de información para luego aplicar los atributos seleccionados como entrada a SCANFIS.
mediante el algoritmo de agrupamiento sustractivo El modelo SCANFIS agrupa los datos de entrada
para obtener las reglas difusas y establecer el sistema de razonamiento difuso neuronal. Utilizando
un conjunto de datos para entrenamiento y pruebas de la biblioteca de aprendizaje automático de
la Universidad de California, Irvine (UCI), se obtuvo como resultado que el método propuesto tiene
una alta precisión de predicción y la tasa de precisión llega al 99,44 %.
2.1.3 Discusión
Después de realizar un análisis de diversos documentos científicos relacionados con el
procesamiento, extracción de características y clasificación de imágenes histológicas de cáncer de
mama. Se identificaron los procesos más relevantes y recurrentes a lo largo de la revisión
bibliográfica.
I. Mejoramiento de imágenes
II. Segmentación semántica
III. Extracción de características
IV. normalización de la base de datos
V. Modelos de clasificación
VI. validación
VII. métricas de desempeño
En la tabla 2.1 se presenta de manera resumida las métricas de evaluación y las máquinas de
aprendizaje empleadas para la clasificación expuestas en los antecedentes consultados. De la tabla
se destaca que la precisión, es la métrica más usada por los modelos de clasificación. Los resultados
avalan el buen desempeño que genera usar técnicas combinadas de extracción y clasificación tal
como se observa con el modelo de conjunto [5], obteniendo una precisión de 98,88 %.
Tabla 2.1 Resultados de los trabajos presentados en los antecedentes bibliográficos.

2.2 Marco Teórico
En esta sección se presentan las definiciones de diversos conceptos relacionados con áreas de salud
e ingeniería, lo cual permite contextualizar el modelo propuesto para el desarrollo de este trabajo.
El objetivo es establecer una comprensión clara y precisa de los conceptos fundamentales que se
aplican en este proyecto
2.2.1 Cáncer de mama
El cáncer de mama es una enfermedad caracterizada por el crecimiento descontrolado de células
en las glándulas mamarias.
Las células de nuestro organismo siguen un ciclo celular normal en el que crecen y se dividen,
generando copias de sí mismas cuando es necesario para reemplazar células envejecidas o
anormales. Además de recibir señales para crecer, también reciben señales para morir en caso de
daño. En el núcleo de las células se ubican genes responsables de la regulación y crecimiento de
estas, los cuales con el tiempo pueden llegar a presentar mutaciones o cambios anormales que
pueden generar que la célula adquiera la capacidad de seguir dividiéndose sin control ni orden,
produciendo más células iguales y formando neoplasias conocidas también como tumores [1]
2.2.1.1 Tumor benigno
Un tumor benigno es un crecimiento anormal de células que se forma dentro del cuerpo, pero no
se propaga a otras partes del organismo. Aunque puede crecer en tamaño y ejercer presión sobre
los tejidos circundantes, generalmente no invade los tejidos vecinos ni se disemina a través del
torrente sanguíneo o linfático. En general, los tumores benignos no representan un riesgo grave
para la salud y se pueden extirpar mediante cirugía si causan síntomas o complicaciones. [1] [2]
2.2.1.2 Tumor maligno
Un tumor maligno es un crecimiento de células anormales que tienen la capacidad de invadir tejidos
cercanos y propagarse a otras partes del cuerpo a través del sistema sanguíneo o linfático. Estos

tumores malignos se conocen como cáncer. La capacidad de invasión y metástasis (diseminación)
de las células cancerosas es lo que distingue a los tumores malignos de los benignos. El cáncer puede
tener efectos perjudiciales en la salud y puede requerir tratamientos como cirugía, radioterapia,
quimioterapia u otras terapias dirigidas para controlar su crecimiento y prevenir su propagación.
2.2.1.3 Tipos de cáncer de mama
2.2.1.3.1 Cáncer de mama invasivo
Existen dos tipos principales de cáncer de mama invasivo que se definen según el lugar donde
comienzan a crecer:
I. Carcinoma ductal invasivo (IDC, por sus siglas en inglés): Es un cáncer de mama invasivo que
se origina en los conductos lácteos, los conductos que llevan la leche desde los lóbulos hasta
el pezón. Este tipo de cáncer de mama es el más común, representando aproximadamente
el 80% de todos los casos de cáncer de mama. [1]
II. Carcinoma ductal invasivo (IDC, por sus siglas en inglés): Es un cáncer de mama invasivo que
se origina en los conductos lácteos, los conductos que llevan la leche desde los lóbulos hasta
el pezón. Este tipo de cáncer de mama es el más común, representando aproximadamente
el 80% de todos los casos de cáncer de mama.[1]
2.2.1.3.2 Cáncer de mama no invasivo
también conocido como in situ, significa que no se ha extendido más allá del tejido mamario donde
se originó. Estos tipos de cáncer de mama no invasivos a menudo se denominan precánceres.
Existen dos tipos principales de cáncer de mama no invasivo:
I. Carcinoma ductal invasivo (IDC, por sus siglas en inglés): Es un cáncer de mama invasivo
que se origina en los conductos lácteos, los conductos que llevan la leche desde los lóbulos
hasta el pezón. Este tipo de cáncer de mama es el más común, representando
aproximadamente el 80% de todos los casos de cáncer de mama.[1]
II. Carcinoma ductal invasivo (IDC, por sus siglas en inglés): Es un cáncer de mama invasivo
que se origina en los conductos lácteos, los conductos que llevan la leche desde los lóbulos
hasta el pezón. Este tipo de cáncer de mama es el más común, representando
aproximadamente el 80% de todos los casos de cáncer de mama.[1]
2.2.2 Imágenes hispatológicas
2.2.2.1 Biopsia
La biopsia de mama es un procedimiento mediante el cual se extrae tejido o líquido de un área
sospechosa. Estas secciones de tejido se colocan en portaobjetos de vidrio y se tiñen con colorantes
específicos para resaltar diferentes componentes celulares y estructuras. Luego, se cubren con una
cubierta de vidrio y se examinan al microscopio para obtener imágenes de alta resolución llamadas
imágenes hispatológicas.[3]

La evaluación de imágenes histopatológicas es ampliamente utilizada para la clasificación del
cáncer. En comparación con otras técnicas como mamografías y tomografías computarizadas, las
láminas de histopatología proporcionan información más completa para el diagnóstico, ya que
permiten el análisis detallado de tejidos y células en las lesiones [4]. Estos sistemas permiten
identificar y clasificar imágenes de consulta, ayudando así a los patólogos en la descripción de las
muestras de tejido y en la clasificación de su benignidad o malignidad.
2.2.2.2 Tinción con hematoxilina eosina
El protocolo de tinción más comúnmente utilizado en histopatología es la tinción de hematoxilina y
eosina (H&E). Este protocolo consiste en agregar hematoxilina al tejido, lo que provoca que los
núcleos celulares se tiñan de color azul o púrpura debido a la unión de la hematoxilina con el ácido
desoxirribonucleico. Por otro lado, la eosina se utiliza para teñir las proteínas presentes en el
citoplasma y el estroma, lo que resulta en un color rosa para estas estructuras relevantes. Este
método de tinción proporciona un contraste adecuado y permite la visualización y distinción de los
componentes celulares y tisulares en las muestras histopatológicas [5].
2.2.3 Espacios de color
2.2.3.1 RGB
Un espacio de color RGB se refiere a cualquier sistema de color aditivo que se basa en el modelo
de color RGB. En este modelo, los colores se crean mediante la mezcla de diferentes proporciones
de tres componentes primarios de color: rojo (R), verde (G) y azul (B). Cada componente se
representa por un valor numérico que va desde 0 hasta un valor máximo, generalmente 255. [6]
2.2.3.2 LAB
El espacio de color CIELAB, también conocido como LAB, es un sistema de color desarrollado por la
Comisión Internacional de Iluminación (CIE) en 1976. Este espacio de color se utiliza para
representar el color en términos de tres componentes: L para la luminosidad perceptual y (a) y (b)
para los componentes cromáticos que representan los colores únicos de la visión humana, como el
magenta, verde, azul y amarillo. [7]
2.2.4 Histograma
El histograma es una representación gráfica de la distribución de los niveles de intensidad de píxel
presentes en una imagen, muestra la cantidad de píxeles en la imagen que tienen un determinado
valor de intensidad.
2.2.5 Normalización de color
La normalización de color en imágenes histopatológicas es un proceso utilizado para estandarizar la
apariencia cromática de las imágenes y reducir las variaciones de color que pueden estar presentes
en la imagen debido a diferencias en la adquisición de imágenes, condiciones de iluminación,
concentración de tintes utilizados en el procesamiento histológico, entre otros factores. El proceso

de normalización de color implica la aplicación de técnicas de procesamiento de imágenes para
mapear los valores de color de una imagen a un rango estándar o para igualar las distribuciones de
color de varias imágenes. [8]
2.2.6 Filtro de suavizado
Las imágenes pueden contener diferentes tipos de ruido, como resultado de las condiciones de
captura. El suavizado de imágenes (también llamado desenfoque) puede ayudar a eliminar
pequeñas variaciones y detalles innecesarios en la imagen, difuminando los bordes y suavizando las
transiciones abruptas de intensidad, lo que puede facilitar la identificación y delimitación de las
regiones de interés
2.2.6.1 Filtro de suavizado gaussiano
Este tipo de filtro aplica una función de distribución gaussiana para calcular los valores de los píxeles
vecinos y los combina para generar un nuevo valor de píxel suavizado, la principal ventaja de este
tipo de filtros es que preserva los bordes importantes de la imagen al reducir gradualmente la
intensidad de los píxeles a medida que se alejan de un borde. Esto evita que los bordes se vuelvan
borrosos o se difuminen durante el proceso de suavizado.
2.2.7 Operaciones morfológicas
Las operaciones morfológicas en el procesamiento de imágenes son una colección de operaciones
no lineales relacionadas con la forma o morfología de las características de una imagen binarizada.
Son herramientas poderosas para preprocesar y mejorar la calidad de las imágenes antes de realizar
la segmentación. Permiten eliminar ruido, rellenar huecos, cerrar brechas y resaltar características
importantes, lo que ayuda a obtener segmentaciones más precisas y significativas. [9]
2.2.7.1 Elemento estructurante
Un elemento estructurante, también conocido como kernel, es una matriz bidimensional que se
utiliza para determinar la interacción entre los píxeles de una imagen. El elemento estructurante
define la forma y el tamaño del vecindario que se utilizará al aplicar la operación morfológica.
2.2.7.2 Operaciones fundamentales
2.2.7.2.1 Erosión
La operación de erosión se aplica entre el elemento estructurante sobre la imagen original,
realizando la resta entre los píxeles correspondientes en cada posición. Si todos los píxeles del
elemento estructurante tienen un valor de 1 (o blanco) en la imagen original, el resultado será 1 en
la imagen erosionada. De lo contrario, el resultado será 0 (o negro).
2.2.7.2.2 Dilatación
La operación de dilatación se aplica entre el elemento estructurante sobre la imagen original,
realizando la suma entre los píxeles correspondientes en cada posición. Si al menos uno de los
píxeles del elemento estructurante tiene un valor de 1 (o blanco) en la imagen original, el resultado
será 1 en la imagen dilatada. De lo contrario, el resultado será 0 (o negro).

2.2.7.3 Operaciones Compuestas
Muchas operaciones morfológicas se representan como combinaciones de erosión, dilatación y
operaciones simples de teoría de conjuntos.
2.2.7.3.1 Apertura
la apertura es una combinación secuencial de dos operaciones: erosión seguida de dilatación. Se
utiliza principalmente para eliminar pequeños objetos o detalles no deseados en una imagen, así
como para suavizar los bordes de los objetos de interés.
2.2.7.3.2 Cierre
El cierre es una combinación secuencial de dos operaciones: dilatación seguida de erosión. La
dilatación expande los objetos de la imagen, rellenando huecos y conectando regiones adyacentes.
Luego, la erosión suaviza y remodela los contornos de los objetos, eliminando el exceso de
expansión causada por la dilatación. Esta combinación de operaciones permite eliminar pequeñas
brechas o fragmentos dentro de los objetos y lograr una conexión más continua y uniforme entre
las regiones cercanas.
2.2.8 Thresholding
También conocido como umbralización, es un método utilizado en el procesamiento de imágenes
para convertir una imagen en escala de grises en una imagen binaria. En este proceso, los píxeles
se clasifican en dos categorías: blanco (representado por el valor 1) o negro (representado por el
valor 0), según si su valor de intensidad supera o no un umbral predefinido.
2.2.8.1 Umbral global
Este método implica la selección de un único umbral global para toda la imagen. Se calcula un valor
de umbral único basado en el cálculo del histograma de la imagen.
2.2.8.2 Umbral adaptativo
El umbral adaptativo varía según las características locales de la imagen. Se divide la imagen en
pequeñas regiones y se calcula un umbral diferente para cada región. Esto permite tener en cuenta
las variaciones locales de iluminación y contraste en la imagen.
2.2.9 Watershed
La segmentación de cuencas hidrográficas es una técnica de segmentación basada en regiones que
utiliza la morfología de la imagen. Para aplicar este enfoque, se requiere seleccionar al menos un
marcador (también conocido como "semilla") dentro de cada objeto de la imagen, incluyendo el
fondo como un objeto separado. [10]
En este caso, los marcadores utilizados en la segmentación de cuencas hidrográficas son obtenidos
mediante un proceso de umbralización previo, el cual ha sido explicado en el punto anterior. Una
vez que se ha realizado la umbralización y se han identificado los objetos de interés, se selecciona
al menos un marcador (semilla) dentro de cada objeto, incluyendo el fondo como un objeto
separado.

Una vez que se han establecido los marcadores, se procede a aplicar la transformación
morfológica de cuenca hidrográfica. Este proceso implica “inundar” la imagen desde los puntos de
semilla y permitir que el agua se propague a través de las regiones contiguas, siguiendo el flujo de
intensidades en la imagen. Como resultado, se forman regiones separadas correspondientes a
cada objeto, incluyendo el fondo como una región adicional.
2.2.10 Extracción de características
Después de realizar la segmentación de las regiones de interés utilizando el algoritmo Watershed,
se obtienen máscaras binarias que representan la ubicación y forma de cada región en la imagen
original. Este enfoque permite extraer características y realizar análisis específicamente en las zonas
de interés definidas por las máscaras binarias en función de los métodos de análisis de textura.
2.2.10.1 Matriz de co-ocurrencia de niveles de gris (GLCMs)
El Matriz de Co-ocurrencia de Niveles de Gris (GLCM, por sus siglas en inglés) desarrollado por
Haralick et al. [11] es un método de análisis de texturas utilizado para estimar las propiedades de
la imagen relacionadas con los píxeles, basado en las frecuencias de cada nivel de gris que ocurre
en los píxeles.
En este estudio, se extraen 5 características del GLCM de las regiones de interés. Estas
características son:
Contraste: Mide las variaciones locales en las intensidades de los píxeles. Representa las diferencias
en los valores de nivel de gris entre un píxel y sus píxeles vecinos.
𝑘𝑘 2
𝑓𝑓1 = � � |𝑖𝑖−𝑗𝑗| 𝑝𝑝(𝑖𝑖,𝑗𝑗) (2.1)
Correlación: Describe la dependencia𝑖𝑖 linea𝑗𝑗l entre los valores de nivel de gris de los píxeles vecinos.
Indica cómo se correlacionan los niveles de gris en una imagen a lo largo de diferentes direcciones.
�∑𝑖𝑖 ∑𝑗𝑗 (𝑖𝑖𝑗𝑗)𝑝𝑝(𝑖𝑖,𝑗𝑗)−𝜇𝜇𝑥𝑥𝜇𝜇𝑦𝑦�
𝑓𝑓2 = (2.2)
Homogeneidad: Mide la similitud o uniformida𝜎𝜎d𝑥𝑥 d𝜎𝜎e𝑦𝑦 los valores de nivel de gris en los píxeles
vecinos. Indica qué tan cerca están los niveles de gris de los elementos diagonales en el GLCM.
1
𝑓𝑓3 = � � 𝑝𝑝(𝑖𝑖,𝑗𝑗) 2 (2.3)
Energía (también conocida como M𝑖𝑖 ome𝑗𝑗nto Angular 1 de + S ( e 𝑖𝑖 g − un 𝑗𝑗 d ) o Orden): Representa la "suavidad"
o "uniformidad" general de la textura de la imagen.

2
𝑓𝑓4 = � � 𝑝𝑝(𝑖𝑖,𝑗𝑗) (2.4)
𝑖𝑖 𝑗𝑗
Entropía: Refleja la cantidad de información o aleatoriedad en la textura de la imagen. Mide la
incertidumbre de la distribución de niveles de gris en GLCM.
𝑓𝑓5 = � � 𝑝𝑝(𝑖𝑖,𝑗𝑗)𝑙𝑙𝑙𝑙𝑙𝑙𝑙𝑙𝑙𝑙𝑙𝑙 �𝑝𝑝(𝑖𝑖,𝑗𝑗)� (2.5)
Donde es la frecuencia de𝑖𝑖 los pi𝑗𝑗xeles y en escala de niveles de gris de 0 a 255.
𝑝𝑝(𝑖𝑖,𝑗𝑗) son la media y la desviación es𝑖𝑖tán𝑗𝑗dar de la matriz de probabilidad marginal.
𝜇𝜇𝑥𝑥,𝜇𝜇𝑦𝑦,𝜎𝜎𝑥𝑥,𝜎𝜎𝑦𝑦
2.2.11 Normalización
La normalización en clasificadores es una técnica utilizada para mejorar el rendimiento y la
estabilidad de los algoritmos de clasificación. Consiste en ajustar los datos de entrada de tal manera
que tengan una escala común o una distribución específica. La normalización es importante debido
a que los diferentes atributos o características de los datos pueden tener rangos de valores muy
diferentes. Algunos atributos pueden tener un rango amplio de valores, mientras que otros pueden
tener valores más pequeños. Esto puede llevar a un desequilibrio en la contribución de cada atributo
durante el proceso de clasificación.
2.2.11.1 Evaluación de gaussianidad
El concepto de evaluación de gaussianidad se refiere al proceso de examinar si un conjunto de datos
sigue una distribución gaussiana o normal. La distribución gaussiana, es una de las distribuciones
más comunes en estadística y se caracteriza por tener una forma de campana simétrica alrededor
de su media.
2.2.11.2 Normalización estándar
Su propósito principal es transformar los datos de manera que tengan una distribución con media
cero y una desviación estándar de uno.
𝑥𝑥−𝜇𝜇
𝑧𝑧 = (2.6)
Donde es la media, la varianza y es el vector de características.
𝜎𝜎
𝜇𝜇 𝜎𝜎 𝑥𝑥𝑖𝑖

2.2.11.3 Escalamiento Min-Max
Escalamiento Min-Max: No asumen una función de distribución en los datos; Ajusta los valores de
las características dentro de un rango específico, generalmente [-1,1] o [0,1].
2.2.12 Selección de características
En el contexto de la selección de características en clasificación, se busca identificar aquellas
características que contengan información discriminante y sean más relevantes para el proceso de
clasificación. Esto se logra siguiendo los siguientes principios:
Maximizar la distancia entre clases: Se busca seleccionar características que tengan una alta
variabilidad entre las clases distintas. Esto implica que las características seleccionadas permitan
una mejor separación y discriminación entre las diferentes clases.
Minimizar la varianza entre clases: Se busca reducir la variabilidad dentro de cada clase
seleccionando características que tengan una baja varianza intrínseca. Esto asegura que las
características elegidas sean consistentes y representativas de cada clase.
Elegir un número de características menor al original y lograr una buena generalización: Se busca
reducir la dimensionalidad del conjunto de características seleccionando solo aquellas más
relevantes. Al hacerlo, se evita la redundancia y el exceso de información, lo que puede llevar a una
mejor generalización y un modelo más eficiente [12].
2.2.12.1 Relief:
El algoritmo Relief es una técnica de selección de características utilizado en problemas de
clasificación. Su objetivo principal es identificar y seleccionar las características más relevantes para
el proceso de clasificación. A diferencia de algunos métodos que asumen una distribución específica,
el algoritmo Relief se basa en el enfoque de vecinos cercanos para estimar la importancia de las
características, por lo cual el algoritmo funciona de manera eficiente incluso cuando las
características no siguen una distribución gaussiana [12].
𝐴𝐴𝑙𝑙𝑙𝑙𝑙𝑙𝐴𝐴𝑖𝑖𝐴𝐴𝐴𝐴𝑙𝑙 𝑅𝑅𝑅𝑅𝑙𝑙𝑖𝑖𝑅𝑅𝑓𝑓:
𝑤𝑤 = 0;
𝑓𝑓𝑙𝑙𝐴𝐴 𝑘𝑘 = 1:𝐴𝐴
𝑤𝑤 = 𝑑𝑑𝑐𝑐𝑐𝑐𝑐𝑐𝑐𝑐𝑐𝑐𝑐𝑐𝑐𝑐𝑘𝑘 −𝑑𝑑𝑤𝑤𝑐𝑐𝑐𝑐𝑤𝑤𝑤𝑤𝑘𝑘;
𝑅𝑅𝑒𝑒𝑑𝑑
𝑤𝑤
𝑤𝑤 = ;
𝐴𝐴
Donde, d es la distancia euclidiana y m es la cantidad de muestras en el vector. El criterio de decisión
que se usa es el siguiente:
la característica es relevante;
𝑠𝑠𝑖𝑖 𝑤𝑤 > 0 & 𝑤𝑤 ≥ 𝜏𝜏

la característica es irrelevante, donde es el umbral que define la relevancia.
𝑠𝑠𝑖𝑖 𝑤𝑤 < 𝜏𝜏 𝜏𝜏
2.2.12.2 Wrappers:
Los Wrappers son un método de selección de características que evalúa la utilidad de un
subconjunto de características utilizando un clasificador. Este método utiliza una búsqueda
heurística para encontrar el subconjunto óptimo, ya sea mediante una selección hacia adelante o
hacia atrás.
La selección hacia adelante comienza con un conjunto vacío y va agregando características una a
una, evaluando cuál es el mejor subconjunto en cada paso, hasta alcanzar el número deseado de
características. Por otro lado, la selección hacia atrás comienza con todas las características y va
eliminando una característica a la vez, evaluando cuál es el mejor subconjunto hasta llegar a la
cantidad deseada. Estos métodos de selección de características se representan gráficamente en las
figuras 2.1 y 2.2.
Figura 2.1 Estructura wrapper (selección hacia adelante). Fuente: “Notas de clase reconocimiento de patrones”.
Figura 2.2 Estructura wrapper selección hacia atrás. Fuente: “Notas de clase Reconocimiento de patrones”.

2.2.13 Machine learning
Es una disciplina de la inteligencia artificial que permite a las computadoras aprender y mejorar
automáticamente a partir de datos, sin requerir una programación explícita. A través del uso de
algoritmos y modelos, el Machine Learning (ML) es capaz de identificar patrones y tomar
decisiones basadas en ejemplos y datos previos. ML tiene tres subconjuntos, aprendizaje
supervisado, no supervisado y de refuerzo.
● Aprendizaje supervisado: En este enfoque, se tiene un conjunto de datos de entrenamiento
que contiene ejemplos de entrada junto con sus salidas o etiquetas correspondientes.
● Aprendizaje no supervisado: En este enfoque, el algoritmo se entrena sin etiquetas o
información explícita sobre las salidas esperadas. El objetivo es descubrir patrones o
estructuras ocultas en los datos y organizarlos de manera significativa
● Aprendizaje de refuerzo: En este enfoque, el algoritmo aprende a tomar decisiones y
realizar acciones en un entorno para maximizar una recompensa acumulativa. Se basa en la
interacción con el entorno y la retroalimentación de recompensa para aprender una
estrategia óptima.
2.2.14 Clasificadores
En la tarea de clasificación se emplean diferentes máquinas de aprendizaje para asignar etiquetas
o categorías a los datos en función de sus características. Estos modelos se entrenan utilizando
ejemplos etiquetados y se utilizan para hacer predicciones en nuevos datos.
2.2.14.1 Clasificador Bayesiano (NB)
𝑝𝑝(𝑥𝑥|𝑤𝑤𝑖𝑖)𝑝𝑝(𝑤𝑤𝑖𝑖)
𝑃𝑃(𝑤𝑤𝑖𝑖|𝑥𝑥)= (2.7)
Donde es la probabilidad condicional de c𝑝𝑝la(s𝑥𝑥e), representa la probabilidad de los valores que
puede tomar la variable x dado que la clase sea ; ( ) es la probabilidad a priori, probabilidad
𝑝𝑝(𝑥𝑥|𝑤𝑤𝑖𝑖)
que refleja la información que se tiene antes de que ocurra un experimento o medición; ( ) es la
𝑤𝑤𝑖𝑖 𝑝𝑝 𝑤𝑤
probabilidad incondicional, genera la probabilidad de observar el valor de en una medición
𝑝𝑝 𝑥𝑥
respecto a todo el conjunto de datos, sin importar la pertenencia de clase; corresponde a
𝒙𝒙
la probabilidad a posteriori, proporciona la probabilidad de que la membresía sea dado que el
𝑃𝑃(𝑤𝑤𝑖𝑖|𝑥𝑥)
valor del patrón es [13].
𝑤𝑤𝑖𝑖
Regla de decisión de𝑥𝑥 bayes:
se asigna a la clase si:
𝑥𝑥 𝑤𝑤𝑖𝑖
2.2.14.2 Máquinas de𝑃𝑃 s(o𝑤𝑤p𝑖𝑖o|r𝑥𝑥te) >Vec𝑃𝑃t�o𝑤𝑤ri𝑗𝑗a|l𝑥𝑥 (�S V(M2.8) )
Las SVM son algoritmos de aprendizaje automático supervisado utilizados para resolver problemas
de clasificación y regresión. Una SVM busca encontrar un hiperplano óptimo en un espacio de
características que pueda separar de manera eficiente las muestras de diferentes clases. El
hiperplano se selecciona de manera que maximice la distancia entre las muestras más cercanas de

cada clase, lo que se conoce como margen. Estas muestras cercanas al hiperplano se denominan
vectores de soporte [14].
Figura 2.3 hiperplano de separación entre dos clases (SVM)
2.2.15 Métodos de evaluación
Después de procesar los datos y entrenar modelos de aprendizaje automático, es esencial evaluar
el rendimiento de los modelos, así como también la capacidad de generalización sobre datos
nuevos.
2.2.15.1 Métricas de desempeño
La clasificación implica dividir datos en diferentes clases, la clasificación entre dos clases se conoce
como clasificación binaria, en esta configuración, generalmente se designa a una clase como positiva
y a la otra como negativa, lo que da lugar a términos como Verdadero Positivo, Verdadero Negativo,
Falso Positivo y Falso Negativo, los cuales tienen los siguientes significados:
● Verdadero Positivo (VP): cuando una muestra de la clase positiva se clasifica correctamente
como positiva.
● Verdadero Negativo (VN): cuando una muestra de la clase negativa se clasifica
correctamente como negativa.
● Falso Positivo (FP): cuando una muestra de la clase negativa se clasifica incorrectamente
como positiva.
● Falso Negativo (FN): cuando una muestra de la clase positiva se clasifica incorrectamente
como negativa.
Existen diversas métricas que se pueden usar para asignar un valor numérico al desempeño del
clasificador, a continuación, se presentan algunas de las métricas más utilizadas para medir el
rendimiento de los modelos.
● Exactitud (Accuracy): La exactitud representa el porcentaje total de predicciones que
fueron correctas. es el grado en el que la predicción se ajusta al valor verdadero.
𝑉𝑉𝑃𝑃+𝑉𝑉𝑉𝑉
𝐸𝐸𝑥𝑥𝐸𝐸𝐸𝐸𝐴𝐴𝑖𝑖𝐴𝐴𝐸𝐸𝑑𝑑 = (2.9)
𝑉𝑉𝑃𝑃+𝑉𝑉𝑉𝑉+𝐹𝐹𝑃𝑃+𝐹𝐹𝑉𝑉

●  Precisión: La precisión indica el porcentaje de VP dentro del conjunto clasificado en la clase
positiva.
𝑉𝑉𝑃𝑃
| ●  Sensibilidad (Recall o TPR): La sensibilidad es el porcentaje de acierto en la clasificación de  |     | 𝑃𝑃𝐴𝐴𝑅𝑅𝑠𝑠𝑖𝑖𝐸𝐸𝑖𝑖ó𝑒𝑒  | =   |  (2.10)  |     |
| --------------------------------------------------------------------------------------------------- | --- | ------------------ | --- | -------- | --- |
𝑉𝑉𝑃𝑃+𝐹𝐹𝑃𝑃
la clase positiva.
𝑉𝑉𝑃𝑃
|     |     | 𝑅𝑅𝑅𝑅𝐸𝐸𝐸𝐸𝑙𝑙𝑙𝑙 = |     |  (2.11)  |     |
| --- | --- | -------------- | --- | -------- | --- |

𝑉𝑉𝑃𝑃+𝐹𝐹𝑉𝑉
●  Especificidad (TNR): La especificidad representa el porcentaje de acierto en la clasificación
de la clase negativa.
𝑉𝑉𝑉𝑉
|     |     | 𝑇𝑇𝑉𝑉𝑅𝑅  | =   |  (2.12)  |     |
| --- | --- | ------- | --- | -------- | --- |
𝑉𝑉𝑉𝑉+𝐹𝐹𝑃𝑃

●  F1 Score: Es una métrica de evaluación del rendimiento de un clasificador que combina la
precisión y la sensibilidad (Recall) en un solo valor, es especialmente útil cuando las clases
están desequilibradas y hay un costo asimétrico asociado a los errores de clasificación.
2∗𝑃𝑃𝐴𝐴𝑅𝑅𝑠𝑠𝑖𝑖𝐸𝐸𝑖𝑖𝑙𝑙𝑒𝑒∗𝑆𝑆𝑅𝑅𝑒𝑒𝑠𝑠𝑖𝑖𝑆𝑆𝑖𝑖𝑙𝑙𝑖𝑖𝑑𝑑𝐸𝐸𝑑𝑑
|     |     | 𝐹𝐹1 = |     |     |  (2.13)  |
| --- | --- | ----- | --- | --- | -------- |
𝑃𝑃𝐴𝐴𝑅𝑅𝑠𝑠𝑖𝑖𝐸𝐸𝑖𝑖𝑙𝑙𝑒𝑒+𝑆𝑆𝑅𝑅𝑒𝑒𝑠𝑠𝑖𝑖𝑆𝑆𝑖𝑖𝑙𝑙𝑖𝑖𝑑𝑑𝐸𝐸𝑑𝑑

2.2.15.2  Matriz de confusión
La matriz de confusión es una herramienta utilizada en la evaluación de clasificadores para mostrar
el desempeño de un modelo de aprendizaje automático en la tarea de clasificación. Es una tabla que
organiza las predicciones del modelo en función de las clases reales, permitiendo identificar los
verdaderos positivos, falsos positivos, verdaderos negativos y falsos negativos. Esta matriz brinda
una visión detallada del rendimiento del clasificador, revelando información sobre los errores y
aciertos de las predicciones en cada clase.
Tabla 2.1 Matriz de confusión. Fuente: Elaboración propia
|     |     |     |     | Predicción  |     |
| --- | --- | --- | --- | ----------- | --- |
Matriz de confusión
|     |     |     | Positivos    |     | Negativos  |
| --- | --- | --- | ------------ | --- | ---------- |
|     | O   |     | Verdaderos   |     | Falsos     |
Positivos
|     | b   |            | Positivos (VP)  |     | Negativos (FN)  |
| --- | --- | ---------- | --------------- | --- | --------------- |
|     | s   | Negativos  | Falsos          |     | Verdaderos      |
|     | e   |            | Positivos (FP)  |     | Negativos (VN)  |
r
v

a
c
i
ó
n
2.2.15.3 Validación cruzada
La validación cruzada es una técnica que permite evaluar la capacidad de generalización de un
modelo implementado. Su principal objetivo es estimar cómo se comportará el modelo en datos no
vistos, es decir, en datos que no fueron utilizados durante el entrenamiento. Para lograr esto, la
validación cruzada divide el conjunto de datos en varios subconjuntos o "k-folds". Luego, se entrena
el modelo en una parte de los datos y se evalúa en los datos restantes. Este proceso se repite
múltiples veces, utilizando diferentes combinaciones de folds para entrenar y evaluar el modelo.
El beneficio de la validación cruzada es que proporciona una evaluación más sólida y confiable del
modelo, ya que no depende de un conjunto de datos específico. Al realizar múltiples iteraciones de
entrenamiento y evaluación en diferentes subconjuntos de datos, se obtiene una estimación más
precisa del rendimiento del modelo en nuevos datos. Esto ayuda a identificar si el modelo tiene una
capacidad de generalización adecuada y si es capaz de mantener su rendimiento en diferentes
situaciones.
2.2.16 Discusión
A partir de la revisión bibliográfica previa y el marco teórico establecido, se han elegido los métodos
que se implementarán en cada una de las etapas que conforman la solución de este trabajo de
grado.
3 SOLUCION PROPUESTA
Se presenta una descripción del sistema elegido para realizar la tarea de clasificar las muestras del
conjunto de datos BreakHis en dos clases, maligno y benigno. Este sistema toma como entrada una
imagen de una muestra de tejido mamario, la cual pasa por etapas de preprocesamiento,
segmentación y extracción de características. Luego se lleva a cabo la etapa de clasificación, donde
se genera la salida del sistema que indica la clase a la cual pertenece la muestra. En los siguientes
apartados de este capítulo se describirá en detalle cada uno de ellos.
3.1 Etapa 1: Preprocesamiento
3.1.1 Normalización de color
El análisis de imágenes histopatológicas comienza identificando la región de interés potencial (ROI),
en el contexto específico de las imágenes histopatológicas de cáncer de mama, los núcleos celulares
son la ROI más prominente, ya que su estudio revela información crucial sobre la malignidad del
tumor. Por lo tanto, la extracción precisa de los núcleos es un paso fundamental para la clasificación
de las imágenes histopatológicas, La detección de núcleos en imágenes histopatológicas involucra
la aplicación de una variedad de técnicas de procesamiento de imágenes. Sin embargo, esta tarea

se ve desafiada por la presencia de variabilidad en las imágenes debido a diversas dificultades en la
preparación de las muestras. Una de estas dificultades es la tinción inconsistente, la variación en la
intensidad de la tinción a lo largo de la muestra puede hacer que los núcleos se vean diferentes en
términos de brillo y color, lo que dificulta su detección precisa. La variación en la iluminación
también puede afectar la detección de núcleos, debido a las condiciones de iluminación variables
durante la captura de las imágenes, los núcleos pueden aparecer más claros u oscuros en diferentes
partes de la muestra, lo que dificulta su segmentación y análisis [14].
3.1.1.1 Matching Histograma
Estas dificultades en la preparación de las muestras y la variabilidad en las imágenes
histopatológicas resaltan la necesidad de utilizar técnicas de normalización de color en las imágenes.
Una solución comúnmente utilizada es el algoritmo de Matching histograma. Este algoritmo tiene
como objetivo mapear el histograma de una imagen a otro histograma de referencia con las
condicionas óptimas para la segmentación, de manera que se logre una correspondencia en la
distribución de colores entre las imágenes. En el contexto de este proyecto, se aplicaría el Matching
histograma para igualar la apariencia cromática transformando los valores de pixeles de las
imágenes de la muestra para ajustar su distribución de colores y hacerla similar a la imagen de
referencia
Figura 3.1 Diagrama de funcionamiento para el algoritmo matching histograma
3.1.1.2 SVD- Geodesic method for obtaining stain vectors
Como se mencionó anteriormente, el protocolo de tinción de hematoxilina y eosina (H&E), provoca
que los núcleos celulares se tiñan de color azul o púrpura, y la eosina provoca que las proteínas
presentes en el citoplasma y el estroma se tiñan de un color rosado.
En [15] se presenta un algoritmo llamado SVD-Geodesic method for obtaining stain vectors, es una
técnica utilizada para obtener vectores de tinción en imágenes histopatológicas. Estos vectores
capturan la información cromática y permiten identificar los colores característicos de las manchas
específicas. Al proyectar los datos en los vectores, se obtienen imágenes en las cuales se resaltan
las características y componentes cromáticos específicos de interés, como las manchas o tintes
relevantes para el análisis, en este caso la región de interés (ROI).

Figura 3.2 resultados de la deconvolución con los vectores de tinción. Fuente [15]
La imagen en la parte superior izquierda es la imagen original. Las dos imágenes de abajo muestran
una buena separación en las dos tinciones. La imagen de la parte superior derecha muestra los
valores ortogonales al plano creado por los dos vectores de tinción, el hecho de que esta imagen
esté casi vacía es evidencia de que los vectores de tinción fueron seleccionados adecuadamente
[15].
3.2 Etapa 2: segmentación
Una vez se obtienen las imágenes en las cuales se resaltan los componentes cromáticos específicos
de interés se procede a usar algoritmos de segmentación para identificar y segmentar las células en
la imagen. La selección de cada método se ha realizado de manera minuciosa, considerando los
enfoques más ampliamente utilizados en la teoría y respaldados por una exhaustiva revisión
bibliográfica. Se ha tenido en cuenta la literatura científica especializada para identificar los métodos
más adecuados y efectivos en casos similares. A continuación, se presenta un diagrama de flujo
propuesto para el proceso de segmentación de las regiones de interés.

Figura 3.3 Diagrama de bloques del modelo de segmentación. Fuente: elaboración propia.
El orden propuesto de los métodos se justifica en función de la mejora gradual de la calidad de la
imagen, eliminar el ruido, delimitar los núcleos celulares y lograr una segmentación precisa. Cada
etapa utiliza la información proporcionada por las etapas anteriores, lo que permite un proceso más
eficiente y efectivo. A continuación, se ofrece una breve justificación de los métodos
implementados.
1. CLAHE: Mejora el contraste de la imagen para resaltar los detalles y los componentes cromáticos
específicos, facilitando la detección de los núcleos celulares.
2. Filtro de suavizado gaussiano: al aplicar un filtro de suavizado, se eliminan las variaciones bruscas
de intensidad y se suavizan las transiciones abruptas, lo que mejora la uniformidad de la imagen y
facilita la detección de los contornos de los núcleos celulares.
3. Umbralización: El análisis del histograma de la imagen permite identificar un valor de umbral que
separa de manera óptima los núcleos celulares del fondo, al seleccionar el umbral, los píxeles con
intensidades superiores al umbral se clasifican como parte de los núcleos, mientras que los píxeles
con intensidades inferiores se clasifican como fondo. Esto simplifica la tarea de segmentación,
facilitando su posterior análisis y estudio.
4. Operaciones morfológicas: La combinación de estas operaciones morfológicas permite suavizar
los contornos de los núcleos celulares, eliminar pequeñas regiones o ruido y rellenar espacios vacíos.
Esto facilita la identificación y delimitación precisa de los núcleos celulares en la imagen.
5. Transformada de distancia: Determina la distancia de cada píxel al objeto más cercano, la
información de la transformada de distancia se utiliza para identificar los píxeles que están más

cerca de los núcleos celulares, proporcionando una representación cuantitativa de esta proximidad,
esta técnica es especialmente útil para separar y distinguir núcleos que están superpuestos o
cercanos entre sí.
6. Algoritmo Watershed: En este proceso, los píxeles que están más cercanos a los núcleos celulares,
identificados mediante la transformada de distancia, son seleccionados como "semillas". Estas
semillas actúan como puntos iniciales en el algoritmo Watershed, el cual se encarga de determinar
los límites exactos de los núcleos celulares en la imagen. Al utilizar las semillas como puntos de
partida, el algoritmo Watershed puede asignar cada píxel a su respectivo núcleo celular,
permitiendo una segmentación precisa y confiable.
3.3 Etapa 3: Extracción de características
A continuación, se presenta el diagrama de flujo propuesto, para las etapas 3 y 4.

Figura 3.4. Diagrama de flujo para las etapas de extracción de características y clasificación.

3.3.1 Extracción de las características de textura
Después de la segmentación, se hace uso de las regiones segmentadas como mascaras binarias, con
la finalidad de realizar la extracción de características. Esto se hace realizando la extracción de las
características sobre las regiones que ocupan estas mascaras binarias en la imagen original. A
continuación, se presenta el diagrama de bloques para el método de extracción de características
de textura.
Figura 3.5 diagrama de bloques para extracción de características
3.3.2 Características extraídas
Type Texture
No -
1 Contrast
2 Energy
3 Dissimilarity
4 Homogeneity
5 Correlation
Una vez obtenida la base de datos resultante, se procede a dividirla en dos conjuntos: un conjunto
de entrenamiento (70%) y un conjunto de prueba (30%). Durante esta separación, se garantiza que
el conjunto de entrenamiento contenga suficientes datos para lograr un sistema de clasificación
eficiente.
3.3.2.1 Outliers
La eliminación de valores atípicos se hace para evitar que los datos distorsionen el análisis o los
modelos posteriores, también para garantizar que los resultados sean más representativos y
precisos.

3.3.2.1.1 Diagrama de cajas o bigotes
El diagrama de cajas y bigotes se emplea para visualizar la distribución de datos numéricos y
detectar valores atípicos. Este análisis se realiza de forma individual para cada característica.
Figura 3.6 Diagrama de caja y bigotes. Fuente: Elaboración propia
Una vez identificados los outliers en una característica específica, se eliminan estos valores del
Dataset, considerando los siguientes factores.
● Evaluación de la naturaleza de los outliers
● Tamaño de la muestra
3.3.2.2 Normalización
Es importante realizar una evaluación de la gaussianidad de los datos antes de comenzar el proceso
de normalización. Evaluar la gaussianidad en los procesos de clasificación y normalización es
importante porque puede tener implicaciones en la selección y rendimiento de los algoritmos
utilizados. Muchos algoritmos de clasificación, como el clasificador de Bayes asumen que los datos
siguen una distribución gaussiana. Si los datos no cumplen con esta suposición, los resultados del
clasificador pueden ser sesgados o incorrectos.
Es importante utilizar la información de varias pruebas de gaussianidad para tener una evaluación
más completa y confiable de la distribución de los datos.
Test de gaussianidad propuestos para el estudio de esta etapa:
● Test Lilliefors
● Test Anderson-Darling
● Test Kolmogórov-Smirnov
Una vez se cuenta con la información proveniente de las pruebas de gaussianidad, se procede a
seleccionar el método de normalización más adecuado, teniendo en cuenta la información de la
sección 2.2.11
3.3.2.3 Selección de características

Figura 3.7 Diagrama de bloques, etapa de selección de características. Fuente: Elaboración propia.
El diagrama de bloques propuesto ilustra la metodología empleada en la selección de características.
Se utilizó el algoritmo Relief para extraer las características más relevantes del conjunto de datos y
llevar a cabo un proceso de clasificación. Además, se realizó otro proceso de clasificación utilizando
el conjunto de datos completo. De esta forma, se realizó un análisis comparativo del rendimiento
para validar la eficacia del algoritmo Relief.
3.4 Etapa 4: Clasificación
En el campo de detección de cáncer de mama, nos encontramos con una amplia variedad de
métodos de clasificación que difieren en la forma en que están estructurados (arquitectura), en
cómo aprenden de los datos (modelos de aprendizaje) y tipos de datos. Cada uno de estos métodos
puede ajustarse de manera más eficiente a ciertos tipos de problemas. Debido a esta diversidad,
resulta desafiante determinar de antemano cuál es el clasificador que mejor se adapta a nuestros
datos. Por lo tanto, es esencial llevar a cabo pruebas utilizando diferentes clasificadores para
obtener una visión más completa de cómo se comportan en la tarea específica de clasificar la
presencia o ausencia del cáncer de mama.
El procedimiento seguido en esta etapa de clasificación consistió en la realización de pruebas con 2
clasificadores: Bayes y SVM. Para el clasificador bayesiano se implementaron además la matriz de
costo y las probabilidades a priori, al ajustar las probabilidades a priori, se buscó aumentar el
desempeño teniendo en cuenta que, esto puede ser útil en situaciones donde se sabe que la
prevalencia de una enfermedad en particular es baja y se puede ajustar la probabilidad a priori de
esa clase para reflejar su menor frecuencia en la población. La implementación de la matriz de costo
se realizó teniendo en consideración que la clasificación maligna tiene un costo más alto asociado
(mayor riesgo), entonces la regla para decidir por la clase maligna involucra obtener el mínimo
riesgo y un costo más alto. Para la implementación de las máquinas de soporte vectorial, se
implementaron diferentes clasificadores con 3 tipos de Kernel: Lineal, polinómico, y función de base
radial.
Los clasificadores fueron evaluados con las métricas de: exactitud, precisión, F1-score, sensibilidad
y validación cruzada.
3.5 Discusión
En este capítulo se presentaron en detalle las metodologías utilizadas para el diseño de cada etapa
involucrada en la detección de cáncer de mama. En cada una de estas etapas se describió el proceso

a seguir para su realización. Se destaca la importancia del preprocesamiento, el cual permitió
normalizar las variaciones de color en las imágenes. Gracias a ello, el algoritmo "SVD-Geodesic
method for obtaining stain vectors" pudo capturar de manera óptima la información cromática de
las regiones de interés. Esto aseguró que la segmentación no se viera afectada por dichas
variaciones. Además, se utilizó la máscara binaria resultante de la segmentación para extraer
eficientemente las características de la imagen solo en las regiones correspondientes. Esto evitó la
inclusión de datos que no estuvieran relacionados con los núcleos celulares extraídos. También, a
través del proceso de extracción y selección de características se logró identificar el conjunto óptimo
de características para cada clasificador. Por último, durante el proceso de clasificación, se
exploraron distintos clasificadores, lo que permitió presentar una comparativa de los resultados de
clasificación obtenidos para cada uno de ellos.
4 PRUEBAS Y RESULTADOS
4.1 Descripción del dataset
4.2 Etapa 1: Preprocesamiento
4.2.1 Descripción
4.2.2 Procedimiento
4.2.3 Resultado y análisis
4.3 Etapa 2: Segmentación
4.3.1 Descripción
4.3.2 Procedimiento
4.3.3 Resultado y análisis
4.4 Etapa 3: Extracción de características
4.4.1 Descripción
4.4.2 Procedimiento
4.4.3 Resultado y análisis

4.5 Etapa 4: Clasificación
4.5.1 Descripción
4.5.2 Procedimiento
4.5.3 Resultado y análisis
4.6 Post-procesamiento
4.7 Alcances y limitaciones del sistema desarrollado
5 CONCLUSIONES GENERALES
6 TRABAJOS FUTUROS
7 REFERENCIAS BIBLIOGRAFICAS
1.
[1] “What Is Breast Cancer? An Overview.” https://www.breastcancer.org/about-breast-cancer
(accessed Jun. 02, 2023).
[2] American Cancer Society, “What Is Breast Cancer? | American Cancer Society,” Nov. 19, 2021.
https://www.cancer.org/cancer/types/breast-cancer/about/what-is-breast-cancer.html (accessed
Jun. 02, 2023).
[3] “Breast Biopsy: Procedure Types, What to Expect & Results Guide.”
https://www.nationalbreastcancer.org/breast-cancer-biopsy/ (accessed Jun. 02, 2023).
[4] Z. Li, X. Zhang, H. Müller, and S. Zhang, “Large-scale retrieval for medical image analytics: A
comprehensive review,” Med Image Anal, vol. 43, pp. 66–84, Jan. 2018, doi:
10.1016/J.MEDIA.2017.09.007.
[5] C. Munien and S. Viriri, “Classification of Hematoxylin and Eosin-Stained Breast Cancer Histology
Microscopy Images Using Transfer Learning with EfficientNets,” Comput Intell Neurosci, vol. 2021,
2021, doi: 10.1155/2021/5580914.
[6] H. Singh. Saini, Rishi. Sayal, R. Buyya, and Govardhan. Aliseri, “Innovations in computer science and
engineering : Proceedings of 7th ICICSE,” p. 639, 2020.
[7] E. C. Carter et al., Eds., “CIE 15-2004: Colorimetry, 3rd edition,” CIE, vol. 15, 2004, Accessed: Jun.
02, 2023. [Online]. Available: https://cie.co.at/publications/colorimetry-3rd-edition
[8] M. Macenko et al., “A method for normalizing histology slides for quantitative analysis,”
Proceedings - 2009 IEEE International Symposium on Biomedical Imaging: From Nano to Macro,
ISBI 2009, pp. 1107–1110, 2009, doi: 10.1109/ISBI.2009.5193250.
[9] N. Efford, “Digital Image Processing: A Practical Introduction Using Java,” 2000.
[10] J. Rogowska, “Overview and Fundamentals of Medical Image Segmentation,” Handbook of Medical
Imaging, pp. 69–85, Jan. 2000, doi: 10.1016/B978-012077790-7/50009-6.
[11] R. M. Haralick, I. Dinstein, and K. Shanmugam, “Textural Features for Image Classification,” IEEE
Trans Syst Man Cybern, vol. SMC-3, no. 6, pp. 610–621, 1973, doi: 10.1109/TSMC.1973.4309314.

[12] Ph. D. Sandra Esperanza Nope Rodríguez and Ph. D. Humberto Loaiza Correa, “00-710245M-01-
202303041: Selección de Características.” Accessed: Jun. 04, 2023. [Online]. Available:
https://campusvirtual.univalle.edu.co/moodle/mod/resource/view.php?id=1860334
[13] Ph. D. Sandra Esperanza Nope Rodríguez and Ph. D. Humberto Loaiza Correa, “00-710245M-01-
202303041: Clasificación Técnicas Bayesianas.” Accessed: Jun. 04, 2023. [Online]. Available:
https://campusvirtual.univalle.edu.co/moodle/mod/resource/view.php?id=1825049
[14] Ph. D. Sandra Esperanza Nope Rodríguez and Ph. D. Humberto Loaiza Correa, “00-710245M-01-
202303041: Máquinas de Vectores de Soporte.”
https://campusvirtual.univalle.edu.co/moodle/mod/resource/view.php?id=1859463 (accessed
Jun. 04, 2023).
[15] M. Macenko et al., “A method for normalizing histology slides for quantitative analysis,”
Proceedings - 2009 IEEE International Symposium on Biomedical Imaging: From Nano to Macro,
ISBI 2009, pp. 1107–1110, 2009, doi: 10.1109/ISBI.2009.5193250.