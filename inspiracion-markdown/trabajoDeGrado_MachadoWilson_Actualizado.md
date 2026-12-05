| PROTOTIPO | PARA | EXPERIMENTACIO´N |     | LOCAL | Y REMOTA | EN SISTEMAS |
| --------- | ---- | ---------------- | --- | ----- | -------- | ----------- |
AUTOMA´TICOS
|     |          |                |             | DE CONTROL     | SISO           |     |
| --- | -------- | -------------- | ----------- | -------------- | -------------- | --- |
|     |          | WILSON         | DANIEL      | MACHADO        | TORO           |     |
|     |          |                | CO´DIGO:    | 1727663        |                |     |
|     |          | UNIVERSIDAD    |             | DEL VALLE      |                |     |
|     |          | FACULTAD       |             | DE INGENIERI´A |                |     |
|     | ESCUELA  | DE INGENIERI´A |             | ELE´CTRICA     | Y ELECTRO´NICA |     |
|     |          |                | INGENIERI´A | ELECTRO´NICA   |                |     |
|     | PROGRAMA |                | DE          |                |                |     |
INVESTIGACIO´N
|     | GRUPO | DE  |          | EN CONTROL | INDUSTRIAL |     |
| --- | ----- | --- | -------- | ---------- | ---------- | --- |
|     |       |     | SANTIAGO | DE CALI    |            |     |
2022

| PROTOTIPO |     | PARA | EXPERIMENTACIO´N |     |     |     | LOCAL | Y REMOTA | EN SISTEMAS |
| --------- | --- | ---- | ---------------- | --- | --- | --- | ----- | -------- | ----------- |
AUTOMA´TICOS
|     |     |     |        |        |     | DE CONTROL |     | SISO |     |
| --- | --- | --- | ------ | ------ | --- | ---------- | --- | ---- | --- |
|     |     |     | WILSON | DANIEL |     | MACHADO    |     | TORO |     |
CO´DIGO:
1727663
TRABAJODEGRADOPARAOBTENERELTI´TULODEINGENIEROELECTRO´NICO
DIRECTOR
|     |     |     | ING. | EDINSON | FRANCO |     | MEJIA, | Dr-Ing. |     |
| --- | --- | --- | ---- | ------- | ------ | --- | ------ | ------- | --- |
CODIRECTOR
|     |     | ING. | CARLOS | ANDRE´S     |     | DELGADO |           | SAAVEDRA, | M.Sc. |
| --- | --- | ---- | ------ | ----------- | --- | ------- | --------- | --------- | ----- |
|     |     |      |        | UNIVERSIDAD |     |         | DEL VALLE |           |       |
INGENIERI´A
|     |         |          |     | FACULTAD    |             | DE         |              |                |     |
| --- | ------- | -------- | --- | ----------- | ----------- | ---------- | ------------ | -------------- | --- |
|     | ESCUELA |          | DE  | INGENIERI´A |             | ELE´CTRICA |              | Y ELECTRO´NICA |     |
|     |         | PROGRAMA |     | DE          | INGENIERI´A |            | ELECTRO´NICA |                |     |
INVESTIGACIO´N
|     | GRUPO |     | DE  |          |     | EN  | CONTROL | INDUSTRIAL |     |
| --- | ----- | --- | --- | -------- | --- | --- | ------- | ---------- | --- |
|     |       |     |     | SANTIAGO |     | DE  | CALI    |            |     |
2022

Agradecimientos
Amipadre,mimadre,mihermanoymifamilia
porsuconstanteapoyoyresiliencia.
AlprofesorFrancoyalprofesorCarlos,
porsuconfianza,susconocimientosysusconsejos.
AKaterine,porsucarin˜o,comprensio´nya´nimo
comoamiga,parejaycompan˜eradevida.
APablo,JuanJo,Davidyatodosmiscompan˜erosdelacarrera,
porlasrisas,discusiones,ayudasyestudiadasjuntos.
iii

´
Indice general
1 Introduccio´n 2
COVID-19 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
ModeloPAT . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
Problemadeingenier´ıa . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
Objetivogeneral . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
Objetivosespec´ıficos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
Resultadosesperados . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
Metodolog´ıa . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
2 Marcoconceptual 5
2.1 Antecedentes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5
2.2 Marcoreferencial . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
2.2.1 Arquitecturadelaboratoriosremotos . . . . . . . . . . . . . . . . . . . . 8
2.2.2 Montajesparaexperimentacio´n . . . . . . . . . . . . . . . . . . . . . . . 9
2.2.3 Metodolog´ıaparadesarrollodesoftware . . . . . . . . . . . . . . . . . . 11
2.2.3.1 Metodolog´ıastradicionales . . . . . . . . . . . . . . . . . . . . 11
2.2.3.2 Metodolog´ıasa´giles . . . . . . . . . . . . . . . . . . . . . . . . 11
3 Descripcio´nydisen˜odelprototipo 12
3.1 Servomecanismo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13
3.2 Requerimientosdelprototipo . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
3.2.1 Requerimientoshardware . . . . . . . . . . . . . . . . . . . . . . . . . . 17
3.2.2 Requerimientossoftware . . . . . . . . . . . . . . . . . . . . . . . . . . . 18
3.3 Disen˜oconceptualdelasolucio´n . . . . . . . . . . . . . . . . . . . . . . . . . . 18
3.3.1 Disen˜ohardware . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
3.3.2 Disen˜osoftware . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
3.4 Disen˜odetalladodelasolucio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
3.4.1 Tarjetadeinterfaz . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
3.4.1.1 ADCyDACseleccionados . . . . . . . . . . . . . . . . . . . . . 23
3.4.1.2 Circuitosdeadecuacio´ndesen˜al . . . . . . . . . . . . . . . . . 24
3.4.1.3 Aislamiento . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
3.4.1.4 Entradasdigitales . . . . . . . . . . . . . . . . . . . . . . . . . 28
3.4.1.5 Salidasdigitales . . . . . . . . . . . . . . . . . . . . . . . . . . 28
3.4.2 Interfazgra´fica . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29
iv

3.4.3 Ca´maraweb . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 32
3.4.4 Controladorprincipal . . . . . . . . . . . . . . . . . . . . . . . . . . . . 33
3.4.4.1 Controldeperife´ricos . . . . . . . . . . . . . . . . . . . . . . . 34
3.4.4.2 Implementacio´ndelaaccio´ndecontrol . . . . . . . . . . . . . 35
3.4.5 Servidorweb . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 40
3.4.6 Firewall. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41
4 Implementacio´nyvalidacio´n 43
4.1 Solucio´nfinalyme´todosdeacceso . . . . . . . . . . . . . . . . . . . . . . . . . 43
4.1.1 Accesolocal . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44
4.1.2 Accesoremoto . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 44
4.2 Pruebasyana´lisisderesultados . . . . . . . . . . . . . . . . . . . . . . . . . . . 45
4.3 Verificacio´ndeuncontroladorensimulacio´nyenelprototipodesarrollado . . 47
5 Conclusionesytrabajosfuturos 50
5.1 Conclusiones . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 50
5.2 Trabajosfuturos . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 51
Referencias 53
Anexos 55
A PlataformaExperimentalRemotaenIngenierı´a(PERI) 57
A.1 Descripcio´n. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 57
A.2 Mejorasimplementadas . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 58
A.2.1 Interfazgra´fica . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 59
A.2.2 Controldeacceso . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 61
A.2.3 Primerprototipoparaexperimentacio´nremotaensistemasdecontrol
SISO . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 62
A.2.4 Sistemadesimulacio´nenRaspberryPi . . . . . . . . . . . . . . . . . . . 63
B Disen˜oelectro´nicodelprototipo 64
B.1 Circuitoelectro´nicodelatarjetadeinterfaz . . . . . . . . . . . . . . . . . . . . 64
B.2 Repositoriodelatarjetadeinterfaz . . . . . . . . . . . . . . . . . . . . . . . . . 68
C DesplieguedelaHMIpararealizarlaexperimentacio´n 69
C.1 Desplieguedelaaplicacio´n . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 69
C.2 Repositoriodeldesarrollosoftware . . . . . . . . . . . . . . . . . . . . . . . . . 71

´
Indice de figuras
Figura2.1 Arquitecturadeunlaboratorioremoto. . . . . . . . . . . . . . . . . . . . 9
Figura 2.2 Proceso real para deteccio´n de fallas, ubicada en el laboratorio de
automa´ticadelaEIEEdelaUniversidaddelValle. . . . . . . . . . . . . . . . . 10
Figura3.1 Fotograf´ıadelservomecanismoFeedbackMS150-4(plantaacontrolar). 13
Figura3.2 Gra´ficasdelasrespuestasdelservomecanismoFeedback®MS150-4. . 15
Figura 3.3 Tarjeta de adquisicio´n de datos NI MyDAQ junto con un programa en
LabVIEW®. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
Figura3.4 Diagramadebloquesgeneraldelprototipo. . . . . . . . . . . . . . . . . 19
Figura 3.5 Diagrama de bloques conceptual para el disen˜o de la parte hardware
delprototipo. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20
Figura 3.6 Boceto de la HMI para visualizacio´n de datos e interaccio´n con el
prototipo. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22
Figura3.7 Diagramaesquema´ticodelamplificadoroperacionalrestador. . . . . . 24
Figura 3.8 Gra´fica de la tensio´n de entrada (±10 V) versus la tensio´n de salida (0
-3V). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26
Figura 3.9 Gra´fica de la tensio´n de entrada (0 - 3 V) versus la tensio´n de salida
(±10V). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
Figura 3.10 Circuito con optoacoplador para las entradas digitales del prototipo
desarrollado. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29
Figura 3.11 Circuito con relevador para las salidas digitales del prototipo
desarrollado. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30
Figura 3.12 Vista de la interfaz gra´fica (HMI), donde el usuario puede realizar
pra´cticasensistemasdecontrolatrave´sdelprototipodesarrollado. . . . . . . 30
Figura 3.13 Rutas de websockets disen˜adas para el env´ıo de informacio´n entre el
serviciodelaHMI,elvidolivestreamingylaadquisico´ndedatos. . . . . . . . . 31
Figura3.14 Ca´maraLogitechC920eseleccionadamontadaensutr´ıpode. . . . . . . 32
Figura3.15 DiagramadepinesdisponibleenlatarjetaRaspberryPi4B. . . . . . . 34
Figura3.16 Diagramadeflujoparaelalgoritmoqueimplementaelcontroladordel
prototipodesarrollado. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 39
Figura3.17 Ejemplodeaccesoatrave´sdeescritorioremotoalcontroladorprincipal
usando Apache Guacamole (a trave´s del protocolo VNC) para cambiar el
algoritmodecontrol. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 41
Figura 3.18 Fotograf´ıa del firewall Sophos que hace parte del laboratorio de
automa´ticadelaUniversidaddelValleenlaEIEE. . . . . . . . . . . . . . . . . 42
vi

Figura4.1 Buclat´ıpicaquemuestrado´ndehanquedadolosdiferenteselementos
yserviciosdelprototipoyco´mosecomunicanentreellos. . . . . . . . . . . . . 44
Figura 4.2 Montaje experimental para realizar las pruebas de validacio´n del
prototipodesarrollado. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46
Figura 4.3 Respuesta de la planta luego de llevarla al punto de operacio´n en su
zonalineal. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 46
Figura4.4 Respuestadelaplantaanteunescalo´nunitarioenlazonadeoperacio´n
lineal. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 47
Figura 4.5 Controlador para validar el prototipo desarrollado usando la
herramientaControlSystemDesignerdeMatlab®. . . . . . . . . . . . . . . . . . 48
Figura4.6 Respuestadelaplanta,luegodeimplementarelcontroladorusandola
herramientaControlSystemDesignerdeMatlab®. . . . . . . . . . . . . . . . . . 49
Figura 4.7 Rechazo de perturbacio´n durante la implementacio´n del controlador
disen˜adousandolaherramientaControlSystemDesignerdeMatlab®. . . . . . 49
Figura A.1 Arquitectura inicial para la implementacio´n de la Plataforma
ExperimentalRemotaenIngenier´ıa. . . . . . . . . . . . . . . . . . . . . . . . . 58
Figura A.2 Nueva arquitectura para permitir realizar pra´cticas en sistemas de
controlSISOusandolaPlataformaExperimentalRemotaenIngenier´ıa. . . . . 59
Figura A.3 Pa´gina de inicio de la interfaz gra´fica desarrollada para el acceso a la
plataforma. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 60
Figura A.4 Pa´gina de login de la interfaz gra´fica desarrollada para el acceso a la
plataforma. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 60
Figura A.5 Pa´gina de herramientas de la interfaz gra´fica desarrollada para el
accesoalaplataforma. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 61
Figura A.6 Diagrama de flujo que explica co´mo es el proceso para permitir las
accionesdeaccesoyreservaderecursosdentrodelaplataforma. . . . . . . . . 62
FiguraA.7 PlataformaderecursosremotosPERI,UniversidaddelValle. . . . . . . 63
Figura B.1 Diagrama esquema´tico de la entrada de las fuentes de alimentacio´n
paralatarjetadeinterfazdelprototipodesarrollado. . . . . . . . . . . . . . . . 65
FiguraB.2 Diagramaesquema´ticodelasentradasysalidasdigitalesparalatarjeta
deinterfazdelprototipodesarrollado. . . . . . . . . . . . . . . . . . . . . . . . 66
Figura B.3 Diagrama esquema´tico de los circuitos de adecuacio´n de sen˜al para la
tarjetadeinterfazdelprototipodesarrollado. . . . . . . . . . . . . . . . . . . . 66
FiguraB.4 Tarjetadeinterfazrealizada. . . . . . . . . . . . . . . . . . . . . . . . . . 67
FiguraC.1 Diagramadecomparacio´nqueejemplificaelusodema´quinasvirtuales
yelusodelmotordecontenedoresDocker. . . . . . . . . . . . . . . . . . . . . 70

´
Indice de tablas
Tabla 2.1 Equipos disponibles en el laboratorio de automa´tica de la Universidad
delValle. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10
Tabla 3.1 Caracter´ısiticas del servomecanismo Feedback ® MS150-4 segu´n el
manualdeusuarioproporcionadoporelfabricante. . . . . . . . . . . . . . . . 14
Tabla3.2 ResultadosenlazoabiertoparaelservomecanismoFeedbackMS150-4.
Relacio´nentreelvoltajedeentrada,voltajedesalidayRPM. . . . . . . . . . . 15
Tabla3.3 Comparacio´ndeADCsconsideradosparaeldesarrollodelprototipo. . . 23
Tabla3.4 Comparacio´ndeDACsconsideradosparaeldesarrollodelprototipo. . . 24
Tabla 3.5 Comparacio´n de controladores considerados para el desarrollo del
prototipo. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 33
viii

Resumen
En este documento se presenta el disen˜o e implementacio´n de un prototipo para
la experimentacio´n local y remota en sistemas automa´ticos de control SISO (Single-Input
Single-Output), como respuesta a las necesidades que se han presentado para realizar
pra´cticas en esta a´rea en la Universidad del Valle, debido a la pandemia causada por el
COVID-19.
Este trabajo de grado hace parte del proyecto de experimentacio´n remota (PERI)
desarrolladoenelLaboratoriodeAutoma´ticadelaEscueladeIngenier´ıaEle´ctrica,Facultad
de Ingenier´ıa de Universidad del Valle; algunos detalles del proyecto PERI se presentan en
elAnexoA.Paraempezar,seintroduceelplanteamientodelproblemaconelfindeesbozar
las dificultades encontradas para la experimentacio´n en sistemas de control automa´tico
SISOquehaocasionadoelvirus.Acontinuacio´nserealizaunarevisio´ndeantecedentesyse
explicaelmarcoreferencial,quepermitentenerelpanoramaparallevaracaboeldisen˜ode
lasolucio´n,conbaseenlostrabajosencontradosylasdefinicionesrealizadas.
Posteriormente se presenta el proceso de disen˜o e implementacio´n del prototipo,
pasando por las fases de especificacio´n de requerimientos, disen˜o de las herramientas
hardware y software, la seleccio´n de componentes, disen˜o detallado y el resultado final.
Adema´s, se define un protocolo de validacio´n para corroborar que la solucio´n desarrollada
es funcional. Finalmente, se concluye acerca de los resultados obtenidos durante la fase de
validacio´n y se mencionan los trabajos futuros que podr´ıan desprenderse de este trabajo de
grado.
Palabras claves: Cliente, Control digital, COVID-19, Laboratorios remotos, PAT,
RaspberryPi,Servidor,Sistemasdecontrol.
ix

Abstract
This document designs and implements a prototype solution for local and remote
experimentation in SISO (Single-Input Single-Output) automatic control systems, as a
response to the needs that have arisen to perform practices in this area at the Universidad
delValle,inthecontextofthepandemiccausedbyCOVID-19.
This work is part of the Remote Experimentation Project (PERI) developed in the
Automation Laboratory of the School of Electrical Engineering, Faculty of Engineering of
Universidad del Valle; some details of the PERI project are presented in Annex A. First,
the problem statement is introduced, in order to outline the difficulties encountered for
experimentationinSISOautomaticcontrolsystemscausedbythevirus.Next,abackground
review is made and the referential framework is explained, which allows to have the
panorama to carry out the design of the solution, based on the works found and the
definitionsmade.
Subsequently, the design and implementation process of the prototype is presented,
goingthroughthephasesofrequirementsspecification,hardwareandsoftwaretoolsdesign,
component selection, detailed design and the final result. In addition, a validation protocol
is defined to corroborate that the developed solution is functional. Finally, we conclude
about the results obtained during the validation phase and mention the future works that
couldbederivedfromthisdegreework.
Keywords: Client, Control systems, COVID-19, Digital control, PAT, Raspberry Pi,
Remotelaboratories,Server.
x

Capı´tulo 1
Introduccio´n
“Enlaadversidadconviene,muchasveces,tomaruncaminoatrevido.”
-Se´neca.
COVID-19, Virtualidad y PAT son te´rminos bien conocidos, que protagonizaron la crisis
en el sector educativo durante la pandemia decretada en el an˜o 2020. A continuacio´n, se
describen los te´rminos mencionados, dando un contexto del problema identificado y se
especificaco´mosehaestructuradolainformacio´nenestelibro.
La COVID-19 es una enfermedad causada por el virus “Severe Acute Respiratory
Syndrome Coronavirus 2” (SARS-Cov-2), que afecta al ser humano atacando el sistema
respiratorio. El virus fue notiicado por primera vez el 31 de diciembre del 2019 en Wuhan,
China [1]. Se estima que esta enfermedad tiene una tasa de contagio del 1,4% al 2,5% [2].
Debidoaesto,enColombiasedecretarondiferentesmedidasparaprevenirelcontagio;entre
las cuales, evitar que las personas fuesen presencialmente a las instituciones educativas de
preescolar,ba´sicaprimaria,secuandariaytambie´ndenivelsuperior[3].
El Modelo PAT, por sus siglas “Presencialidad Asistida por Tecnolog´ıa”, fue la
estrategia implementada por la Universidad del Valle con el fin de prevenir la propagacio´n
del virus. Esta medida, aunque permite a la comunidad universitaria acceder a las clases
magistrales, no resuelve la necesidad de experimentacio´n f´ısica, ya que los laboratorios
en las instalaciones de la Universidad del Valle esta´n estructurados para ser usados
presencialmente.
Por esto, se ha identificado como problema de ingenierı´a “Implementar soluciones
quepermitanexperimentacio´nlocalyremota,paraquelosestudiantesdelaUniversidaddel
Vallepuedanadelantarpra´cticasensistemasautoma´ticosdecontrolSISO”.Paralasolucio´n
de este problema se propuso como objetivo general “Desarrollar una solucio´n prototipo
sobre un servomecanismo del Laboratorio de Automa´tica de la Universidad del Valle, que
permita experimentacio´n local y remota en sistemas automa´ticos de control SISO”. De la
mismamanera,losobjetivosespecı´ficosfuerondefinidoscomo:
1. Especificarlascaracter´ısticasynecesidadesdelhardwareydelsoftwarequepermitan
2

CAPI´TULO1. INTRODUCCIO´N
el acceso local y remoto a un servomecanismo del Laboratorio de Automa´tica de la
UniversidaddelValle.
2. Disen˜ar las soluciones que permitan el control y el acceso local y remoto a un
servomecanismodelLaboratoriodeAutoma´ticadelaUniversidaddelValle.
3. Implementar los mo´dulos disen˜ados que permiten el cumplimiento de las
especificaciones para el acceso local y remoto de un servomecanismo del Laboratorio
deAutoma´ticadelaUniversidaddelValle.
4. Validar los desarrollos realizados en un servomecanismo del Laboratorio de
Automa´ticadelaUniversidaddelValle.
Dentro de los resultados esperados, se proyecto´ implementar un prototipo que
permita el control remoto del servomecanismo Feedback® MS150-4 que hace parte del
Laboratorio de Automa´tica de la Universidad del Valle, sin alterar su funcionamiento local.
Otra caracter´ıstica esperada, es que el prototipo se pueda usar para la experimentacio´n
remotadelasdema´splantasdelLaboratoriodeAutoma´tica.
En la metodologı´a, este proyecto se estructuro´ para ser desarrollado en 4 fases; cada
unadeellascorrespondealosobjetivosespec´ıficos,yseestablecierondiferentesactividades
parallevarlosacabo.Lasfasespropuestassedescribenacontinuacio´n.
1. Fase de revisio´n bibliogra´fica (Marco teo´rico): con el fin de satisfacer el primer
objetivo,serealizo´ unarevisio´nbibliogra´ficadondeseabordensistemasquepermiten
dar solucio´n al problema planteado; ya sea en el mismo contexto o en uno diferente.
Tambie´n, se realizo´ un levantamiento de los requerimientos hardware y software que
permitanimplementarlasolucio´n.
1ra Actividad: revisio´n bibliogra´fica para realizar una correcta identificacio´n de
losrequerimientoshardware,softwareycomunicacio´nparaelservomecanismo.
2da Actividad: identificacio´n de los requerimientos de hardware, software y
comunicacio´nparaelservomecanismoencampo(laboratoriodeautoma´tica).
2. Fasededescripcio´nydisen˜o: para satisfacer el segundo objetivo, se realizo´ el disen˜o
de la soluciones de hardware y software; teniendo en cuenta los requerimientos
identificados anteriormente y siguiendo una metodolog´ıa de trabajo a´gil. Adema´s, se
realizaron pruebas parciales de simulacio´n para corroborar que el disen˜o concebido
permiteresolverelproblema.
3ra Actividad:disen˜odelaherramientasoftwareparallevaracaboelcontroldel
servomecanismo.
4ta Actividad:disen˜odelatarjetadeinterfazdecomunicacio´n.
5ta Actividad: simulacio´n de los disen˜os realizados para corroborar su
funcionamiento.
WilsonDanielMachadoToro Pag.3

CAPI´TULO1. INTRODUCCIO´N
3. Fase de desarrollo e implementacio´n: luego, para cumplir con el tercer objetivo, se
desarrollaronlosdisen˜osconcebidos.Seguidamente,serealizanpruebasparaverificar
el correcto funcionamiento de las implementaciones, antes de integrarlas con el
servomecanismo.
6ta Actividad:construccio´ndelatarjetadeinterfazencircuitoimpreso.
7ma Actividad:construccio´ndelaherramientasoftwaredisen˜ada.
8va Actividad:pruebasenf´ısicodeldesarrollosoftwareylatarjetadeinterfaz.
4. Fase de validacio´n: finalmente, para culminar este trabajo, se hizo la validacio´n de
los disen˜os implementados; junto con la integracio´n en el servomecanismo, a trave´s
de un protocolo de pruebas definido para corroborar el correcto funcionamiento del
prototipo.
9na Actividad: disen˜o y elaboracio´n del protocolo de validacio´n para la solucio´n
prototipodesarrollada.
10ma Actividad: integracio´n y ajuste de los desarrollos realizados sobre el
servomecanismoconbaseenelprotocolodevalidacio´ndefinido.
El libro de informe final contiene 4 cap´ıtulos adicionales a este, de acuerdo con cada
una de las actividades descritas anteriormente en la metodolog´ıa. En el Capı´tulo 2 se da
un contexto de los trabajos encontrados que ayudaron a esclarecer y trazar el camino de
la solucio´n al problema planteado. Adicionalmente, se realiza una descripcio´n conceptual
de los conocimientos utilizados para construir los disen˜os que hacen parte del prototipo
implementado.
El disen˜o conceptual de la solucio´n, sus especificaciones y requerimientos
identificados, su esquema general y descripcio´n detallada, se tratan en el Capı´tulo 3.
Inicialmente, se describen las necesidades que debe cumplir el prototipo para controlar la
planta. Seguidamente, se muestra el diagrama de bloques general de la solucio´n concebida
y co´mo se relacionan los diferentes elementos que hacen parte de esta. Luego, se detallan
cada uno de estos elementos, describiendo su funcio´n, configuracio´n, diagramas y dema´s
figurasquepermitenentenderco´mofuerondisen˜ados.
Despue´s,enelCapı´tulo4,sepresentanlosdetallesdelaimplementacio´ndelprototipo
desarrollado, su validacio´n y el protocolo de pruebas definido para ello. Finalmente, en el
Capı´tulo5conelana´lisisdelosresultadosobtenidos,semencionanlostrabajosfuturosque
sepuedendesprenderdeesteproyectodegradoyseresaltanlasprincipalesconclusiones.
WilsonDanielMachadoToro Pag.4

Capı´tulo 2
Marco conceptual
“Investigaresverloquetodoelmundohavisto,ypensarloquenadiema´shapensado.”
-AlbertSzent-Gyo¨rgyi.
El presente cap´ıtulo cuenta con dos secciones, donde se realiza una descripcio´n de los
conceptos y bases necesarias para el desarrollo de este trabajo de grado. En primer lugar,
se realiza una investigacio´n bibliogra´fica de trabajos similares que se presenta en la seccio´n
de Antecedentes. Por u´ltimo, en la seccio´n de Marco referencial, se revisa el manual de la
planta; y se definen los conceptos principales sobre los cuales se fundamento´ el desarrollo
delprototipoqueresuelveelproblemadeingenier´ıaplanteado.
2.1. Antecedentes
En la bu´squeda de soluciones previas reportadas en la literatura o en pa´ginas
web relacionadas con herramientas para la experimentacio´n local y remota en sistemas
automa´ticosdecontrolSISO,sehaceunarevisio´nanivelinternacional,nacionalyregional.
A continuacio´n, se consignan los art´ıculos y las propuestas ma´s relevantes que se han
encontrado teniendo en cuenta el problema planteado y los objetivos definidos en este
documento.
W. Hu, G. Liu, D. Rees, and Y. Qiao. “Design and Implementation of Web-Based
ControlLaboratoryforTestRigsinGeographicallyDiverseLocations”(2008)
Este art´ıculo muestra el disen˜o e implementacio´n de un laboratorio para sistemas de
control,usandolaredwww.ncslab.netdelaUniversidaddeGlamoran,ubicadaenTrefforest,
Wales, Reino Unido [4]. El disen˜o propuesto, proporciona una interfaz web que permite
acceder a las distintas plataformas que hacen parte de la infraestructura del laboratrio; ya
que cuenta con distintos “sublaboratorios” alrededor del mundo. Todos los equipos para
pruebasquehacenpartedeestesistema,seconectanyseunificanatrave´sdelaredNCSLab.
5

CAPI´TULO2. MARCOCONCEPTUAL
Para administrar esta estructura, se plantea un disen˜o de tres capas que consta de:
servidorprincipal,subservidoresyequiposdepruebas.Losalgoritmosdecontrolserealizan
por parte del usuario, utilizando laboratorios en tiempo real a trave´s de Matlab ®. Cada
usuario puede desarrollar sus propios algoritmos y controlar los equipos de pruebas. La
interfaz esta´ desarrollada en Java JSP/Serverlet para dar flexibilidad y monitoreo remoto,
junto con la lo´gica de control. Finalmente, para administrar la informacio´n y permitir el
acceso, se utiliza una base de datos MySQL que hace parte del sistema. Cabe resaltar que,
al momento de realizar este trabajo de grado, la pa´gina web mencionada en este art´ıculo
(www.ncslab.net),noesta´ disponible.
G. Kossingou, G. Mervyl Saint-Juste and De´gboe´, B. Melckior and Ouya, Samuel
and Mendy, Gervais. “Mutualisation of ICT laboratory resources between West and
CentralAfricanuniversitiesinpost-crisissituations:thecaseofSenegalandtheCentral
AfricanRepublic”(2020)
Esta conferencia llevada a cabo en Sakhir (Bare´in), da cuenta de una propuesta para
organizar una plataforma que permita compartir recursos de hardware y software; que
no son usados a tiempo completo entre universidades de A´frica Occidental y Central, en
situaciones posteriores a una crisis [5]. Se plantea usar Apache Guacamole, un servicio que
permite acceder a una computadora usando protocolos de escritorio remoto (RDP, VNC,
SSH y TELNET) a trave´s de un navegador web. La conexio´n a la intranet implementada se
realiza a trave´s de una VPN creada con WireGuard VPN. El objetivo de este desarrollo es
contribuiralamejoradelsistemaeducativodepa´ısesqueseencuentranconstantementeen
conflicto;fortaleciendolashabilidadesdelosestudiantesydocentesinvestigadores.
O. Cornelio, I. Ching y J. Gonza´les. “Sistema de Laboratorios Remotos para la
pra´cticadeIngenierı´adeControl”(2019)
En este art´ıculo, se describe el problema que se tiene en la formacio´n de ingenieros
enautoma´ticaenCuba.All´ı,losespecialistasenautoma´ticarealizansuspra´cticasdeforma
presencial o a distancia en dispositivos f´ısicos mediante Sistemas de Laboratorios Remotos
(SLR) [6]; no obstante, las soluciones que se han implementado actualmente no tienen
soporteonosonpropiedaddelainstitucio´n.Estou´ltimosebuscaresolverconlapropuesta
planteada en este art´ıculo, donde se describe una solucio´n a partir de un sistema que
permite la experimentacio´n en identificacio´n de sistemas, sinton´ıa de controladores y la
ejecucio´ndepra´cticasendispositivosreales.
El trabajo descrito da una vista amplia a la implementacio´n de un laboratorio remoto
en experimentacio´n de sistemas de control, que cuente con las principales herramientas
para cubrir las tema´ticas de los cursos teo´ricos. Adema´s, al final de la implementacio´n, se
propone evaluar la solucio´n desarrollada a trave´s de una encuesta y as´ı determinar el nivel
desatisfaccio´ndelosusuarios.
WilsonDanielMachadoToro Pag.6

CAPI´TULO2. MARCOCONCEPTUAL
A.Escobar.“Implementacio´ndeunaplataformadeprocesamientodistribuidopara
emulacio´ndeprocesoseningenierı´a”(2007)
Este trabajo de investigacio´n presenta los resultados obtenidos durante la
implementacio´n de un disen˜o puesto en pra´ctica para emular sistemas f´ısicos-dina´micos
de forma distribuida, para lo cual se usaron 4 servidores con sistema operativo Linux,
cuyo kernel ha sido modificado para ejecutar tareas en tiempo real [7]. Este trabajo fue
realizado en la Universidad del Valle - Sede Mele´ndez, Cali, Colombia, para desarrollar
una herramienta que permite emulacio´n de sistemas para la educacio´n en control;
espec´ıficamente,ensistemasautoma´ticosdecontrol.
C. Delgado. I. “Disen˜o y construccio´n de un prototipo de laboratorio remoto y
virtual para la educacio´n en fundamentos de control usando herramientas de libre
distribucio´n”(2010)
Enestetrabajodegradodepregrado,realizadoenlaUniversidaddelValle,seplantea
el desarrollo y la construccio´n de un laboratorio remoto y virtual basado en herramientas
software de distribucio´n libre [8]; para el desarrollo de este trabajo se usaron recursos
hardware disponibles en el Laboratorio de Automa´tica y los equipos en la Plataforma
ExperimentalRemotaenIngenier´ıa(PERI).
A trave´s de este desarrollo, se propone una implementacio´n remota y virtual,
proponiendo una herramienta orientada al aprendizaje de la teor´ıa de control sin requerir
delaoperacio´nf´ısicadeequiposyestandoadisposicio´ndelosestudiantes.Adicionalmente,
se plantea como prototipo para realizar un proyecto ma´s grande que tenga como objetivo
operartodoelLaboratoriodeAutoma´ticadelaUniversidaddelValledeformaremota.
2.2. Marco referencial
La investigacio´n en el a´rea de los laboratorios remotos para educacio´n en sistemas de
control, empezo´ a tomar fuerza a finales de los an˜os 90’s y principios del 2000; y asociado
a las necesidades impuestas por la pandemia del COVID-19, se retoma a finales del 2019 y
durante el 2020. Para experimentacio´n en el a´rea de educacio´n en ingenier´ıa, se reconoce 4
tiposdelaboratorios[9]:
1. Laboratorio fı´sico de acceso local: consiste en el laboratorio cla´sico y tradicional. En
e´l,selebrindaalestudianteunmontajeexperimentalparaquerealicesupra´ctica.
2. Laboratorio simulado de acceso local: consiste en un laboratorio basado en modelos
matema´ticos que representan los sistemas para desarrollar experimentacio´n. No
cuentaconmontajesf´ısicos,todoserealizaapartirdeca´lculosnume´ricos.
3. Laboratorio virtual: consiste en un laboratorio simulado, que puede ser accedido a
trave´sdeinternet.
WilsonDanielMachadoToro Pag.7

CAPI´TULO2. MARCOCONCEPTUAL
4. Laboratorioremoto:consisteenunlaboratoriof´ısico,quepuedeseraccedidoatrave´s
deinternet.
En conclusio´n, un laboratorio virtual (de tipo 3) y un laboratorio remoto (de tipo 4)
difieren en que el primero usa modelos matema´ticos para simular el montaje y as´ı llevar
a cabo la experimentacio´n; el segundo, usa un montaje real sobre el que se desarrolla la
pra´ctica.
De acuerdo con el art´ıculo “Importancia de los laboratorios remotos y virtuales en
la educacio´n superior”, los laboratorios remotos en los campos de la ciencia e ingenier´ıa
aparecieroncomocomplementoalaensen˜anzadelaexperimentacio´npresencialytomaron
fuerza en los centros de educacio´n superior [9]. Los avances existentes en esta tema´tica son
gracias a la evolucio´n de las tecnolog´ıas de la informacio´n y a las crisis como la pandemia
de la COVID-19. Para establecer las diferentes variantes que tienen los laboratorios para
educacio´neningenier´ıa,separtededoscriterios[10]:
Elmedioatrave´sdelqueseaccedealambiente(localy/oremoto).
El proceso o montaje para experimentacio´n, que puede ser simulado, un montaje
experimentaldeunprocesoreal(aescala)ounsistemareal.
De los trabajos consultados se puede observar que para la implementacio´n de un
laboratorioremotosedebe:
1. Determinarlaarquitecturadellaboratorio.
2. Definirelmontajeparadesarrollarlaexperimentacio´n.
2.2.1. Arquitecturadelaboratoriosremotos
Enelart´ıculo“SistemadeLaboratoriosRemotoparalaspra´cticasdecontroldelacarrerade
Ingenier´ıaenAutoma´tica”,sepresentalaarquitecturadeunlaboratorioremotocomoaparece
enlafigura2.1.
Aqu´ı se muestra co´mo los usuarios acceden a trave´s de internet por un protocolo
web (HTTPS, en este caso) a las estaciones de trabajo f´ısicas que se encuentran en las
instalaciones del laboratorio. De acuerdo con el libro “Development of a Remote Laboratory
for Engineering Education”, para implementar un protocolo de comunicacio´n que admita la
conexio´n multiusuarios y que este´ fundamentada en tecnolog´ıas actuales, es recomendable
usarwebsocketsparaelintercambiodedatosentreelusuarioyelsistemaremoto[12].
WilsonDanielMachadoToro Pag.8

CAPI´TULO2. MARCOCONCEPTUAL
Figura2.1:Arquitecturadeunlaboratorioremoto.Fuente:[11].
2.2.2. Montajesparaexperimentacio´n
Dentro de los montajes que se pueden encontrar para realizar experimentacio´n en
sistemasdecontrolseencuentran[9]:
1. Plantasaescala:plantaspilotoomaquetas.
2. Plantasemuladasysimuladas.
3. Plantasreales.
Las plantas a escala son maquetas o prototipos piloto de procesos como presio´n,
temperatura, velocidad y/o posicio´n (servosistemas), flujo, entre otros. La idea de estos
montajesestenerunsistemaf´ısico,quenoocupeelespacioquetendr´ıaunaplantareal.Son
ideales para educacio´n y experimentacio´n en sistemas de control. La Universidad del Valle,
en el laboratorio de automa´tica de la Escuela de Ingenier´ıa Ele´ctrica y Electro´nica (EIEE),
cuentaconlosprototipospilotoqueaparecenenlaTabla2.1.
Un sistema de emulacio´n es una combinacio´n software-hardware que permite
reproducirunfeno´menof´ısico,sistemadina´micooprogramaconlascaracter´ısticaspropias
de este en tiempo real. Esta forma de recreacio´n difiere de la simulacio´n en que, esta
u´ltima solo intenta reproducir el comportamiento del feno´meno, sistema o programa sin
tenerencuentacaracter´ısticastemporalesodeamplituddelassen˜alesreales.Ens´ıntesis,la
emulacio´nintentamodelardeformaprecisaparaquesurepuestaseasimilaraladelproceso
original[13].LatesisdeChurch-Turingindicaque,teo´ricamente,cualquierambientepuede
ser emulado dentro de otro [14]. Sin embargo, en la pra´ctica es complicado de conseguir
debidoaquesielsistemaemuladoresma´slentoqueelsistemaemulado,entonceselsistema
emuladosera´ ma´slentoqueeloriginal(ydeber´ıanresponderenelmismotiempo).
WilsonDanielMachadoToro Pag.9

CAPI´TULO2. MARCOCONCEPTUAL
Tabla2.1:Equiposdisponiblesenellaboratoriodeautoma´ticadelaUniversidaddelValle.
| Marca | Modelo | Descripcio´n | Variablesacontrolar |
| ----- | ------ | ------------ | ------------------- |
Feedback ES151 Servosistema Velocidad(RPM)yPosicio´nangular(grados)
| Feedback | ESP721 | Servosistema | Posicio´nangular(grados) |
| -------- | ------ | ------------ | ------------------------ |
| Feedback | MS150  | Servosistema | Velocidad(RPM)           |
| Feedback | PE483  | Servosistema | Velocidad(RPM)           |
| Quanser  | SRV02  | Servosistema | Posicio´nangular(grados) |
Flujo(cm3/min)
| Feedback | PCT-9  | Procesodeflujo       |                 |
| -------- | ------ | -------------------- | --------------- |
| Feedback | PCT-13 | Procesodetemperatura | Temperatura(°C) |
| Feedback | PCT-14 | Procesodepresio´n    | Presio´n(PSI)   |
Lasplantasrealessonsistemasindustrialescompletos,talycomoseencuentranenlas
fa´bricas [9]. No son comunes de encontrar en a´reas educativas porque instalarlas demanda
unespacioconsiderableyemplearecursosconsiderablementealtos.Enlafigura2.2,aparece
un proceso usado para deteccio´n de fallas, que pertenece a la EIEE de la Universidad del
Valle.
Figura2.2:Plantarealparadeteccio´ndefallas,ubicadaenellaboratoriodeautoma´ticadelaEIEEdelaUniversidaddelValle.
Fuente:propia.
WilsonDanielMachadoToro Pag.10

CAPI´TULO2. MARCOCONCEPTUAL
2.2.3. Metodologı´aparadesarrollodesoftware
Lasmetodolog´ıasdedesarrollodesoftwareseempleanenelcampodelaprogramacio´n
con el fin de organizar las tareas, hacer seguimiento de las actividades e identificar
dificultades en el proceso. A lo largo de los an˜os, han surgido diferentes metodolog´ıas que
sepuedenagruparendoscategor´ıasprincipales[15]:
2.2.3.1. Metodologı´astradicionales
Lasmetodolog´ıastradicionalesdesoftwaresecaracterizanporejecutardeformalineal
lasetapasdeunproyecto,esdecir,nosepuederegresaraunaetapasiyasehaempezadocon
otra. Por esta razo´n, al inicio del proyecto se definen r´ıgidamente todos los requerimientos
y no se permiten cambios durante el proceso, haciendo que estas metodolog´ıas sean
poco flexibles. Entre estas metodolog´ıas se destacan las metodolog´ıas Waterfall o cascada,
incremental,espiral,prototipoydesarrollora´pidodeaplicaciones.
2.2.3.2. Metodologı´asa´giles
Las metodolog´ıas a´giles surgieron como solucio´n para integrar los posibles cambios
enlosrequisitosdesoftwareylasexpectativasdelosclientes.Estasmetodolog´ıaspriorizan
la interaccio´n en los procesos y facilitan la colaboracio´n con el cliente ante la necesidad
de cambios durante la construccio´n del proyecto. Adema´s, plantean una comunicacio´n
constante entre el equipo a trave´s de reuniones cortas para socializar las novedades. Entre
estasmetodolog´ıassedestacanKanban,Scrum,LeanyExtremeProgramming.
WilsonDanielMachadoToro Pag.11

Capı´tulo 3
Descripcio´n y disen˜o del prototipo
“Elquehacomenzadobien,esta´ alamitaddelaobra.”
-Horacio.
En este cap´ıtulo se realiza la descripcio´n de los requerimientos y las especificaciones que
debecumplirelprototipoadesarrollar,apartirdeunacaracterizacio´ndelaplanta.Paralas
especificacionesseconsideranlosaspectosele´ctricos,meca´nicosyfuncionales.Duranteeste
ana´lisis, se recogen los puntos importantes a tener en cuenta para escoger adecuadamente
los componentes que hara´n parte de la solucio´n. Considerando que el trabajo se realiza
siguiendo los pasos de un proyecto de ingenier´ıa, se inicia con el disen˜o conceptual de la
solucio´n,cubriendolascomponentesdeldisen˜ohardwareysoftware.
Inicialmente, se reconoce, a trave´s de inspeccio´n visual y pruebas, la planta o proceso
a operar con el laboratorio remoto; en este caso el “servomecanismo MS150-4”.
Posteriormente se describen las caracter´ısticas de comunicacio´n que se requieren para
operar el servomecanismo local y remotamente; as´ı mismo, se determinan las necesidades
de comunicacio´n entre el controlador y la planta. Luego, con base en las especificaciones
dina´micas de funcionamiento y requerimientos de operacio´n identificados, se determina la
topolog´ıa y estrategia del controlador a implementar. Para finalizar el disen˜o conceptual de la
solucio´nhardware,seseleccionanloscomponentesquehacenpartedelatarjetadeinterfaz.
El cap´ıtulo continua con el disen˜o hardware en detalle de los componentes del prototipo,
considerandoquevariosdeellossonelementosdefabricantesreconocidos.
Terminados los detalles de disen˜o de hardware, se muestran los requerimientos a cumplir
con la herramienta software, que actu´a como puente entre el usuario (que visualiza e
interactu´aconlaplanta)yelsistema.Todasestasherramientasenconjuntopermitenqueel
usuario realice una pra´ctica satisfactoriamente. Finalmente, considerando las necesidades
que tiene el usuario para interactuar con el sistema y llevar a cabo una pra´ctica de
laboratorio,sedisen˜aunalgoritmodecontrolPIDcla´sico,configurableporelusuario.
12

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
3.1. Servomecanismo
A continuacio´n, se detalla la identificacio´n del servomecanismo considerado en el
problemaaresolverconlaimplementacio´ndeesteprototipo.
ServomecanismoFeedback®MS150-4
Comosemenciono´ enelCapı´tulo1,elobjetivodeestetrabajodegradoesdesarrollar
unprototipoquepermitaexperimentacio´nlocalyremotaensistemasautoma´ticosdecontrol
SISO; en este proyecto se usara´ como planta el servomecanismo Feedback MS150-4, ver
figura3.1.
Figura3.1:Fotograf´ıadelservomecanismoFeedbackMS150-4(plantaacontrolar).Fuente:propia.
Esta planta a escala, se ubica en el Laboratorio de Automa´tica de la Universidad del
Valle-SedeMele´ndezyesusadopararealizarexperimentacio´nensistemasautoma´ticosde
control. Su funcionamiento esta´ limitado al uso presencial; es decir, la persona que desee
llevar a cabo su pra´ctica necesita ir obligatoriamente al Laboratorio de Automa´tica donde
se encuentra ubicado el servosistema. Este servomecanismo permite realizar control de
velocidad o control de posicio´n, dependiendo de la configuracio´n que se realice entre sus
conexiones.
En la Tabla 3.1 se describen las caracter´ısticas del servomecanismo
Feedback ® MS150-4 de acuerdo con el manual provisto por el fabricante: la planta
tieneunaentradadetensio´nqueesta´ enelrangode±10[V];esdecir,cuandolaentradade
WilsonDanielMachadoToro Pag.13

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
la planta esta´ en -10 V, se tiene la ma´xima velocidad hacia la izquierda; y, cuando la planta
tiene+10Vensuentrada,tienelama´ximavelocidadhacialaderecha.Tambie´ncuentacon
una salida, en el mismo rango (±10 [V]), que indica a que´ velocidad y en que´ sentido esta´
girandoelservomecanismoactualmente.
Tabla 3.1: Caracter´ısiticas del servomecanismo Feedback ® MS150-4 segu´n el manual de usuario proporcionado por el
fabricante.
Caracterı´stica Detalles
Rangodevelocidad 0a7600[RPM]
Salidade±10[V]paraindicar
Tacogeneradorparacontroldevelocidad
estadodelavelocidad
Fuentedealimentacio´ndual ±15[V]@200[mA]
Alimentacio´ndetodoelsistema AC120V /60[Hz]
ac
Seobservaqueexisteunarelacio´nentrelavelocidaddelaplanta,sutensio´ndesaliday
latensio´nqueseestableceasuentrada.Conelfindevalidarestainformacio´nseexperimento´
con la planta en lazo abierto, extrayendo la caracter´ıstica esta´tica; para ese fin se uso´ la
tarjeta de adquisicio´n de datos NI MyDAQ, un programa realizado en LabVIEW ® para
tomarlosdatosyuntaco´metroparamedirlasrevolucionesporminutodelservomecanismo;
los resultados obtenidos se relacionan en la Tabla 3.2. La gra´fica de la informacio´n anterior
aparece en la figura 3.2; al analizar la gra´fica del voltaje de salida con respecto al voltaje de
entrada,esposibledeterminarqueexisten:
1. Doszonasmuertas.
2. Doszonaslineales.
3. Doszonasnolineales.
4. Doszonasdesaturacio´n.
La gra´fica de revoluciones por minuto (RPM) con respecto a la tensio´n de entrada
(figura3.2derecha),muestraquesetienen:
1. Doszonaslineales(aproximadamente).
2. Doszonasdesaturacio´n.
Durantelaspruebasserealizo´ unamedidadelacantidaddecorrientequedemandala
entradadelaplanta,encontrandoqueseencuentraentre5µ[A]y1[mA].Estainformacio´n
esimportante,yaquelatarjetadeinterfazdebera´ entregarlosnivelesdetensio´nadecuados
(±10V),garantizandolacorrientesuficienteparaqueelsistemafuncionecorrectamente.
Pararealizarlaexperimentacio´n,losmiembrosdelacomunidaduniversitariausanuna
tarjetadeadquisicio´ndedatosdeNationalInstruments(NI)®MyDAQjuntoconelsoftware
LabVIEW ® [16]. En la figura 3.3 se puede apreciar la tarjeta de adquisicio´n de datos que,
juntoaunprogramarealizadoenLabVIEW®,permiterealizarexperimentacio´nensistemas
decontrol.
WilsonDanielMachadoToro Pag.14

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
Tabla3.2:ResultadosenlazoabiertoparaelservomecanismoFeedbackMS150-4.Relacio´nentreelvoltajedeentrada,voltaje
desalidayRPM.
| Vin[V] | Vout[V] | RPM    | Vin[V] | Vout[V] | RPM    |
| ------ | ------- | ------ | ------ | ------- | ------ |
| -10    | -9,98   | 7282,4 | 0      | 0       | 0      |
| -9,5   | -9,98   | 7282,4 | 0,5    | 0       | 0      |
| -9     | -9,98   | 7282,4 | 1      | 0       | 0      |
| -8,5   | -9,98   | 7282,4 | 1,5    | 1,16    | 838,2  |
| -8     | -9,98   | 7282,4 | 2      | 2,43    | 1726,3 |
| -7,5   | -9,98   | 7282,4 | 2,5    | 3,48    | 2520,9 |
| -7     | -9,98   | 7282,4 | 3      | 4,41    | 3218,5 |
| -6,5   | -9,98   | 7282,4 | 3,5    | 5,32    | 3855,6 |
| -6     | -9,98   | 7282,4 | 4      | 6,12    | 4518,5 |
| -5,5   | -9,22   | 6746,5 | 4,5    | 6,78    | 4988,9 |
| -5     | -8,42   | 6126,8 | 5      | 7,43    | 5301,7 |
| -4,5   | -7,48   | 5469,7 | 5,5    | 7,98    | 5813,4 |
| -4     | -6,57   | 4769,4 | 6      | 8,51    | 6186,8 |
| -3,5   | -5,63   | 4050,8 | 6,5    | 8,94    | 6459,5 |
| -3     | -4,46   | 3278,1 | 7      | 9,27    | 6776,8 |
| -2,5   | -3,19   | 2307,8 | 7,5    | 9,41    | 6840,4 |
| -2     | -1,66   | 1234,3 | 8      | 9,51    | 6887,2 |
| -1,5   | 0       | 0      | 8,5    | 9,57    | 6889,3 |
| -1     | 0       | 0      | 9      | 9,59    | 6897,1 |
| -0,5   | 0       | 0      | 9,5    | 9,59    | 6916,7 |
| 0      | 0       | 0      | 10     | 9,59    | 6928,3 |
Figura3.2:Gra´ficasdelasrespuestasdelservomecanismoFeedback®MS150-4.Izquierda:respuestadelvoltajedesalidacon
respectoalvoltajedeentrada.Derecha:respuestadelasrevolucionesporminuto(RPM)conrespectoalvoltajedeentrada.
Fuente:propia.
WilsonDanielMachadoToro Pag.15

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
(a)Tarjetadeadquisicio´ndedatosNIMyDAQdeNationalInstruments®.
(b)ProgramarealizadoenLabVIEW®pararealizarexperimentacio´nensistemasautoma´ticosdecontrolSISO.
Figura3.3:Tarjetadeadquisicio´ndedatosNIMyDAQjuntoconunprogramaenLabVIEW®.Fuente:propia.
3.2. Requerimientos del prototipo
Con base en la identificacio´n realizada durante la discusio´n del servomecanismo,
ahoraseconsideranlasnecesidadesdecomunicacio´nentreelcontroladorylaplanta.Conla
identificacio´n previa, se hace necesario que el controlador sea capaz de leer una entrada de
WilsonDanielMachadoToro Pag.16

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
±10Vyentregarunasalidaenelmismorangodetensio´n.Dichasalidadebecorrespondera
la accio´n de control, de acuerdo con la configuracio´n de para´metros que se realice durante
la pra´ctica de laboratorio. Adicionalmente, como el controlador realizara´ mediciones de
las variables de la planta, se requiere que cuente con aislamiento para evitar interferencias
asociadasalasconexionesentresusterminalesparaadquirir(oenviar)losdatosdecontrol.
Para conseguir que el controlador pueda comunicarse con el usuario, enviar y recibir
datos y permitir visualizar en todo momento las variables de intere´s, el controlador
debe tener interfaces de comunicacio´n. Dentro de las consideraciones, se plantea que el
controladorpermitacomunicacio´natrave´sdelprotocoloTCP/IP(conexio´nala´mbrica),y/o
WiFi (inala´mbrica). Durante la discusio´n para la seleccio´n del controlador que se hara´ ma´s
adelante,estascaracter´ısticassonconsideradasadetalle.
Tambie´n,seconsidero´ implementarentradasysalidasdigitales.Loanterior,conelfin
de combinar estos perife´ricos con las acciones de control que se ejecuten en el prototipo;
dependiendo de las necesidades de la estrategia de control a usar. Las entradas digitales
debera´n contar con aislamiento o´ptico y las salidas digitales debera´n ser por relevador. De
estamanera,sera´ posibleaccionarelencendidodelprocesoremotamenteysuiluminacio´n.
Debido a que el prototipo no debe alterar el funcionamiento local de la planta,
sera´ necesario que cuente con una interfaz que permita al usuario visualizar los datos e
interactuarconelservomecanismo.Todoloanterior,sinimportarsiseencuentraf´ısicamente
enellaboratoriooencualquierpartedelmundo(conconexio´nainternet).
Como u´ltimo requerimiento, se considera que el estudiante que tiene acceso local al
servomecanismo puede visualizar la planta. Tambie´n interactuar f´ısicamente con ella y ver
los cambios que produce su experimentacio´n. No obstante, el estudiante que se encuentra
de forma remota, no tiene esta posibilidad. Por este motivo, se plantea usar una ca´mara
web que permita la visualizacio´n f´ısica de la planta para el usuario que realice su pra´ctica
remotamente.
De acuerdo a lo anterior, es posible dividir los requerimientos del prototipo en dos
partesfundamentales:losrequerimientosdehardwareylosrequerimientosdesoftware.
3.2.1. Requerimientoshardware
1. Uncanaldevoltaje±10V(1entrada,1salida).
2. Aislamientogalva´nicoentreelcontroladorylaplanta.
3. Comunicacio´nTCP/IPEthernet.
4. Comunicacio´ninala´mbircaporWiFi.
5. PuertoHDMIparavisualicio´nendisplayLCDomonitor.
WilsonDanielMachadoToro Pag.17

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
6. Disen˜omodularparadiferentesaplicacionesdecontrol(secuencialoregulatorio).
7. Paracontrolregulatorio:ON/OFF,PIDylaposibilidaddeunaarquitecturaabiertade
programacio´n.
8. Almenos3canalesdesalidasdigitalesporrele´.
9. Almenos3entradasdigitalesconaislamientoo´ptico.
10. Al menos 1 canal PWM para control de conmutadores electro´nicos (IGBT, MOSFET,
BJT,FET,etc).
11. Contarconunaca´maraquepermitalavisualizacio´ndelservomemcanismodurantela
pra´cticadelaboratorio.
3.2.2. Requerimientossoftware
1. Permitirestablecerlareferenciadelaplanta.
2. Permitirestablecerlospara´metrosdelcontrolador.
3. Graficarentiemporeallareferenciaestablecidaylarespuestadelaplanta.
4. Permitirlavisualizacio´ndelaplantaatrave´sdeunaca´maraweb.
5. Permitirlacapturadeunaimagendelarespuestadelaplanta.
6. Permitirelcontroldelosrelevadores.
7. Permitirladescargadelosdatosdelexperimento(archivoCSV).
8. Contarconunboto´ndeayudaqueindiqueco´mousarlaherramienta.
9. Serdeco´digoabierto,as´ıcomosuslibrer´ıasyherramientas.
10. Serindependientedelsistemaoperativo.
11. Definirrigurosamentesusdependenciasparaevitarlaobsolescencia.
12. Permitirconexio´nmultiusuario,paradesarrollarpra´cticasengruposdetrabajo.
3.3. Disen˜o conceptual de la solucio´n
Acontinuacio´n,enlafigura3.4,sepresentaeldiagramadebloquesgeneralconcebido
para el desarrollo del prototipo. La arquitectura definida se baso´ en las propuestas
de[11]y[12].
Como se puede observar, el diagrama de bloques se ha dividido por una l´ınea
punteada. A la derecha de la l´ınea esta´n las herramientas que requieren de desarrollo
hardware; a la izquierda de la l´ınea, aparecen las herramientas software que hace parte de
WilsonDanielMachadoToro Pag.18

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
Figura3.4:Diagramadebloquesgeneraldelprototipo.Fuente:propia.
la solucio´n. Esta divisio´n es importante, porque permite que el lector interprete de forma
expl´ıcitalasdospartesprincipalesqueconformaneldisen˜odelprototipo.
Ahora, se describe el disen˜o conceptual para cada una de las dos partes mencionadas
anteriormente.
3.3.1. Disen˜ohardware
En la figura 3.5, se puede ver la concepcio´n del disen˜o para la parte hardware del
prototipo. Se considero´ la implementacio´n de convertidores de voltaje a voltaje, ya que los
niveles de tensio´n que provienen del servomecanismo esta´n en el rango de ±10 [V] (como
se vio en el apartado de Caracterizacio´ndelaplantayespecificaciones). Debido a que los
convertidoresanalo´gicoadigital(ADC,porsussiglaseningle´s),porlogeneral,trabajancon
rangosdetensionesde0a3.3Vode0a5V;seconcibeuncircuitoquepermitatransformar
de±10[V]alosrangosdevoltajeadecuados.
Tambie´n, es importante tener presente que el controlador y el convertidor digital a
analo´gico(DAC,porsussiglaseningle´s)escogidopuedentenernivelesdetensio´ndiferentes
a los rangos del servomecanismo. Ma´s adelante, cuando se definan el ADC y el DAC a usar
WilsonDanielMachadoToro Pag.19

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
Figura3.5:Diagramadebloquesconceptualparaeldisen˜odelapartehardwaredelprototipo.Fuente:propia.
y se escoja el controlador, el lector encontrara´ la importancia de estas consideraciones.
Adicionalmente,losrangosdetensio´nsera´nelcriteriodedisen˜oparalosbloquesllamados:
“Convertidordevoltajeavoltaje”alaentradaysalidadelaplanta.
Despue´s de tener la adecuacio´n de los niveles de tensio´n, es necesario contar con
aislamiento galva´nico entre la planta y el controlador, como se establecio´ en el apartado
de Requerimientos del prototipo. Esta caracter´ıstica se concibe como un amplificador de
aislamiento que permite “separar” ele´ctricamente al controlador del servomecanismo. Esto
implicaquesedebentenerdosalimentaciones:unaparalaplantayotraparaelcontrolador.
Eldetalleanterioresmencionadoduranteladiscusio´ndelDisen˜odetalladodelasolucio´n.
As´ıpues,paraelbloquequerepresentael“Aislamientoo´pticoparalasentradas”,sedebe
tenerunaalimentacio´ndiferentealadelcontrolador-conelfindemantenerelaislamiento
requerido-. Dicho aislamiento se ha concebido a trave´s de optoacopladores. Para el bloque
de “Salidas por rele´”, es importante considerar los consumos de corriente para encender el
sistemaydesuiluminacio´n.
Para culminar con el hardware que hace parte de la solucio´n, es necesario contar con
una ca´mara web que permita la visualizacio´n del servomecanismo. Este servicio se plantea
paraqueelusuarioqueseencuentraremotopuedaevidenciarloscambiosquerealizaenla
planta, de acuerdo a la estructura de control que implemento´. El servicio de v´ıdeo debe ser
WilsonDanielMachadoToro Pag.20

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
entiemporealypermitirlaconexio´ndemu´ltiplesusuariosparalaspra´cticasqueserealizan
engruposdetrabajo.
3.3.2. Disen˜osoftware
Deacuerdoconlosrequerimientosdesoftwareidentificados,eldesarrollodesoftware
deesteproyectosedividio´ encuatroservicios:
ServiciodelaHMI.
Serviciodelcontroladorprincipal.
Serviciodevideolivestreaming.
Serviciodeaccesoparacambiarlaestrategiadecontrol.
El servicio de la HMI(Human-Machine Interface, por sus siglas en ingle´s) se refiere a
la interfaz de usuario que permite la interaccio´n entre el servomecanismo y la persona que
realiza la pra´ctica. Debido a que los requerimientos de software mencionan que debe ser
independiente del sistema operativo, se penso´ como un aplicativo web; de esta manera,
cualquierusuariopodr´ıaacceder,sinnecesidaddeinstalarprogramasadicionales.
Paraeldesarrollodelsoftwaredelcontroladorprincipal,sepropusocrearunservidor
para que sirviera de API. Una API (Application Programming Interface, por sus siglas en
ingle´s) consiste en un grupo de instrucciones, funciones y procesos en un servicio para que
otro programa las use [17]. En este caso, el programa que usa el servicio API creado es la
HMI. Durante el desarrollo de la interfazgra´fica, el lector encontrara´ ma´s detalle de co´mo
seconsumeelservicio.LasAPIsrealizanpeticionesalservidoryesterespondeconlosdatos
solicitadosporlaaplicacio´n.
El servicio de video live streaming permite que el usuario pueda visualizar el
servomecanismo en tiempo real. Este u´ltimo servicio, al igual que los dos servicios
mencionados anteriormente, deben permitir que varios usuarios puedan conectarse
simulta´neamente para realizar pra´cticas grupales y colaborativas. Por lo anterior, el
protocolo escogido para esta implementacio´n fueron los websockets. Los Websockets son
una tecnolog´ıa avanzada que hace posible abrir una sesio´n de comunicacio´n interactiva
entre el navegador del usuario y un servidor. Con esta API, puede enviar mensajes a un
servidor y recibir respuestas controladas por eventos sin tener que consultar al servidor
paraunarespuesta;adema´sdepermitirlaconexio´nmultiusuarioentiemporeal[18].
Para el servicio que permite cambiar la estrategia de control, se utiliza un programa
quecorresobreunservidorweb.Enelapartadodelservidorweb,ellectorpodra´ encontrar
ma´s detalles de esta implementacio´n. Finalmente, en la figura 3.6, se puede observar el
boceto realizado para llevar a cabo la HMI. En e´l se definio´ la ubicacio´n de los distintos
elemento, buscando que todo quede continido en una sola vista. El desarrollo del boceto se
realizo´ usando la herramienta gratuita Pencil Project. Con ella es posible crear wireframes,
esdecir,lasvistasquesedeseanenunaplicativoweb.
WilsonDanielMachadoToro Pag.21

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
Figura3.6:BocetodelaHMIparavisualizacio´ndedatoseinteraccio´nconelprototipo.Fuente:propia.
WilsonDanielMachadoToro Pag.22

| CAPI´TULO3.              | DESCRIPCIO´NYDISEN˜ODELPROTOTIPO |           |       |           |     |     |
| ------------------------ | -------------------------------- | --------- | ----- | --------- | --- | --- |
| 3.4. Disen˜o             |                                  | detallado | de la | solucio´n |     |     |
| 3.4.1. Tarjetadeinterfaz |                                  |           |       |           |     |     |
El circuito que contiene los perife´ricos adicionales para que el controlador interactu´e
con la planta es la tarjeta de interfaz. En ella se encuentra el ADC para leer la salida
de la planta y el DAC para establecer la accio´n de control, as´ı como las entradas y las
salidas digitales. Durante las siguientes sub-secciones, el lector encontrara´ el detalle y las
consideracionesparaestedesarrollo.
| 3.4.1.1. ADCyDACseleccionados |     |     |     |     |     |     |
| ----------------------------- | --- | --- | --- | --- | --- | --- |
ParaseleccionarelADCautilizarenlaimplementacio´n,serealizo´ unestudiodecostos,
protocolo de comunicacio´n utilizado por el dispositivo, resolucio´n, velocidad de muestreo,
nu´mero de canales, tensio´n de funcionamiento y disponibilidad. Durante la revisio´n de
antecedentes se menciono´ que en la EIEE de la Universidad del Valle se utiliza una tarjeta
de adquisicio´n de datos NI MyDAQ. Esta tarjeta posee un ADC de 16 bits a una velocidad
de muestreo de hasta 200 k-SPS; considerando el criterio anterior, los ADCs contemplados
aparecenenlaTabla3.3.
Tabla3.3:Comparacio´ndeADCsconsideradosparaeldesarrollodelprototipo.
|            |            | Protocolosde  | Resolucio´n | Velocidadde     | Nu´merode | Voltajede         |
| ---------- | ---------- | ------------- | ----------- | --------------- | --------- | ----------------- |
| Referencia | Costo(USD) |               |             |                 |           | Disponibilidad    |
|            |            | comunicacio´n | (bits)      | muestreo(k-SPS) | canales   | funcionamiento(V) |
Soloenstock
| ADS8517 | 19,6 | SPI | 16  | 200 | 1   | 3,3-5 |
| ------- | ---- | --- | --- | --- | --- | ----- |
internacional
Enstocknacional
| MCP3008 | 2,95 | SPI | 10  | 75-200 | 8   | 2,7-5 |
| ------- | ---- | --- | --- | ------ | --- | ----- |
einternacional
Soloenstock
| LTC2348 | 46,32 | SPI | 18  | 200 | 8   | Vcc-Vee=40 |
| ------- | ----- | --- | --- | --- | --- | ---------- |
internacional
Deacuerdoalarevisio´ndelaliteratura,seselecciono´ elADCMCP3008.Laeleccio´nde
este dispositivo esta´ fundamentada, principalmente, por su bajo costo y su disponibilidad
en el comercio local; sacrificando la resolucio´n del dispositivo. Adema´s, se cuenta con
una librer´ıa para Python desarrollada por la empresa Adafruit. Lo anterior permite la
implementacio´ndirectaconeldesarrolloquesedescribio´ anteriormente.
Para la seleccio´n del DAC usado en este prototipo, se usaron como criterios: costo,
protocolo de comunicacio´n usado, resolucio´n, tiempo de establecimiento (es decir, cua´nto
demora el dispositivo en cambiar de un nivel de tensio´n a otro en su salida), nu´mero de
canales, voltaje de funcionamiento y disponibilidad. Al igual que con el ADC, los criterios
de seleccio´n del DAC partieron con base en la tarjeta de adquisicio´n de datos NI MyDAQ.
El DAC que posee esta tarjeta (NI MyDAQ) es de 16 bits de resolucio´n, con un tiempo de
establecimiento de 10[µs] y un solo canal. El resumen del ana´lisis realizado aparece en la
Tabla3.4.
ElDACseleccionadoentoncesfueelMCP4725.Lasrazonesquejustificanestadecisio´n
sonsimilaresalasquesedieronparalaeleccio´ndelADC:subajocostoysudisponibilidad
WilsonDanielMachadoToro Pag.23

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
Tabla3.4:Comparacio´ndeDACsconsideradosparaeldesarrollodelprototipo.
Protocolosde Resolucio´n Tiempode Nu´merode Voltajede
Referencia Costo(USD) Disponibilidad
comunicacio´n (bits) establecimiento(µs) canales funcionamiento(V)
Soloenstock
DAC8551 6,31 SPI 16 10 1 2,7-5
internacional
Soloenstock
MCP4725 1,79 I2C 12 6 1 2,7-5
nacional
Soloenstock
MCP4728 3,29 I2C 12 6 4 2,7-5
internacional
enel comerciolocal,sacrificando laresolucio´n.De igualmanera,se cuentaconuna librer´ıa
realizada en Python por la empresa Adafruit que permite integrar directamente este
dispositivoenelprogramadesarrolladoparaelcontroladorprincipal(RaspberryPi).
Es importante mencionar que los datos de costo y disponibilidad consignados en las
tablas3.3y3.4setomaronconreferenciaalmotordebu´squedadecomponenteselectro´nicos
www.octopart.com. De la misma manera que con la seleccio´n del controlador principal, el
lectorpuedebuscardenuevoestospreciosyesaltamenteprobablequehayancambiado.
3.4.1.2. Circuitosdeadecuacio´ndesen˜al
Con la seleccio´n del ADC MCP3008 y del DAC MCP4725, se establecio´ que los
niveles de tensio´n en los que trabaja el controlador principal sera´n de 0 a 3[V]. Como el
servosistemafuncionaconnivelesdetensio´nde±10[V],esnecesarioimplementarcircuitos
de adecuacio´n de tensio´n que permitan cambiar entre estos dos niveles de tensio´n para
comunicar el controlador con la planta. Para el disen˜o de estos convertidores de tensio´n, se
partio´ del circuito basado en amplificador operacional que aparece en la figura 3.7. Dicho
circuitorecibeelnombredeamplificadoroperacionalrestador.
Figura3.7:Diagramaesquema´ticodelamplificadoroperacionalrestador.Fuente:propia.
La funcio´n de transferencia del circuito de la figura 3.7 se obtiene considerando la
WilsonDanielMachadoToro Pag.24

| CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO |     |     |     |     |     |     |     |
| -------------------------------------------- | --- | --- | --- | --- | --- | --- | --- |
realimentacio´n negativa (cortocircuito o masa virtual). De esta manera, se asume que la
corriente que ingresa por la termina inversora y no inversora del amplificador operacional
es pra´cticamente cero; entonces I = I . Del mismo modo, los puntos E = E = V . Luego,
|     |     | 1   | 2   |     |     | 1 2 | x   |
| --- | --- | --- | --- | --- | --- | --- | --- |
aplicandoelana´lisisdenodosseobtieneque
|     |     |     | −V    | −V    |     |     |       |
| --- | --- | --- | ----- | ----- | --- | --- | ----- |
|     |     |     | V     | V     |     |     |       |
|     |     |     | 1 x = | x out | .   |     | (3.1) |
|     |     |     | R     | R     |     |     |       |
|     |     |     | 1     | 2     |     |     |       |
El valor de V se obtiene del divisor de tensio´n presente en la entrada inversora del
x
amplificadornoinversoradelamplificadoroperacional,luego:
|     |     |     | ·(   | R 2   |     |     |       |
| --- | --- | --- | ---- | ----- | --- | --- | ----- |
|     |     |     | V =V |       | ).  |     | (3.2) |
|     |     |     | x 2  | +R    |     |     |       |
|     |     |     |      | R 1 2 |     |     |       |
Reemplazandolaecuacio´n(3.2)enlaecuacio´n(3.1),setiene
|                                                   |     |     | V ·R  | V ·R   |     |     |       |
| ------------------------------------------------- | --- | --- | ----- | ------ | --- | --- | ----- |
|                                                   |     | V   | − 2 2 | 2 2 −V |     |     |       |
|                                                   |     | 1   | R +R  | R +R   | out |     |       |
|                                                   |     |     | 1 2 = | 1 2    | .   |     | (3.3) |
|                                                   |     |     | R 1   | R 2    |     |     |       |
| Simplificandolaexpresio´nanteriorydespejandoparaV |     |     |       |        |     | :   |       |
out
|     |     |     | R 2 ·V | − R 2 | ·V  |     |       |
| --- | --- | --- | ------ | ----- | --- | --- | ----- |
|     |     | V   | =      |       | .   |     | (3.4) |
|     |     |     | out    | 2     | 1   |     |       |
|     |     |     | R 1    | R 1   |     |     |       |
Ahora, si la conversio´n de tensio´n deseada es de ±10[V] a 0−3[V], se puede graficar
esta respuesta como una l´ınea recta; como aparece en la figura 3.8. Donde el eje X es el
voltajedeentrada(±10[V])yelejeYeselvoltajedesalidadeseado(0−3[V]).
Laecuacio´ndelarectaquedescribelafigura3.8es:
20
·x−10[V].
|     |     |     | y = |     |     |     | (3.5) |
| --- | --- | --- | --- | --- | --- | --- | ----- |
3
Comparandolaecuacio´n(3.4)conlaecuacio´n(3.5)sepuedeestablecerlarelacio´n
|     |      |        | R   | 20  | R   |            |       |
| --- | ---- | ------ | --- | --- | --- | ---------- | ----- |
|     | V =y | Λ V =x | Λ 2 | =   | Λ − | 2 ·V =−10. | (3.6) |
|     | out  | 2      |     |     |     | 1          |       |
|     |      |        | R   | 3   | R   |            |       |
|     |      |        | 1   |     |     | 1          |       |
De esta manera, se disen˜o´ el circuito de adecuacio´n de sen˜al para la entrada del
controlador principal. Tomando R = 20 kΩ y R = 3 kΩ, con el fin de asignarles valores
|                       |     | 2   |     | 1   |     |     |     |
| --------------------- | --- | --- | --- | --- | --- | --- | --- |
| comerciales,entoncesV | :   |     |     |     |     |     |     |
1
|     |     |     | (cid:18) | (cid:19) |     |     |     |
| --- | --- | --- | -------- | -------- | --- | --- | --- |
3
=10V·
|     |     | V   | 1   | =1,5V. |     |     | (3.7) |
| --- | --- | --- | --- | ------ | --- | --- | ----- |
20
Entonces, para realizar la conversio´n de tensio´n de ±10 V a 0 - 3 V, usando el circuito
delafigura3.7,sehacenecesarioquelasalidadelaplantaseconectealnodoV ,establecer
2
| unareferenciade1,5VenelnodoV |     |     | ,queR =20kΩyR |     | =3kΩ. |     |        |
| ---------------------------- | --- | --- | ------------- | --- | ----- | --- | ------ |
|                              |     |     | 1 2           |     | 1     |     |        |
| WilsonDanielMachadoToro      |     |     |               |     |       |     | Pag.25 |

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
Figura3.8:Gra´ficadelatensio´ndeentrada(±10V)versuslatensio´ndesalida(0-3V).Fuente:propia.
El disen˜o del circuito que convierte de 0 a 3 V a ±10 V, para establecer la accio´n de
control en el servomecanismo, se realizo´ de forma similar. En este caso, la gra´fica de la
respuestadeseadaapareceenlafigura3.9.Laecuacio´nquedescribeestal´ınearectaes
3
y = ·x+1,5[V]. (3.8)
20
Con la misma idea planteada en la ecuacio´n (3.6), pero asumiendo R = 3 kΩ, R =
2 1
20kΩyusando1,5Venlugarde-10V;V es
1
(cid:18) (cid:19)
20
V =−1,5V· =−10V. (3.9)
1
3
Para conseguir las referencias de voltaje necesarias en los dos circuitos disen˜ados, se
decidio´ implementar un resistor variable (trimmer) de 20 kΩ conectado a un amplificador
operacionalconfiguradocomobuffer(seguidordetensio´n).As´ı,esposiblecontarconajustes
ycalibracio´nparacompensarerroresdebidosalatoleranciadelasresistencias.
Los amplificadores operacionales escogidos para el desarrollo del proyecto fueron
2: el TL084 y el LM324. La decisio´n se fundamenta, principalmente, en su bajo costo y la
facilidad de encontrarlos en el comercio local; de la misma manera que el ADC y el DAC
seleccionados. La ventaja de estos dos amplificadores operaciones es que son compatibles
entre s´ı, es decir, se pueden intercambiar entre ellos y su distribucio´n de pines es la
misma. Por lo tanto, son fa´ciles de reemplazar en caso de falla o aver´ıa. Como u´ltimas dos
caracter´ısticasimportantes,soportanalimentacio´ndualhasta±18[V]ypuedenentregaruna
WilsonDanielMachadoToro Pag.26

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
Figura3.9:Gra´ficadelatensio´ndeentrada(0-3V)versuslatensio´ndesalida(±10V).Fuente:propia.
corrientedesalidade40[mA];suficienteparasatisfacerlasnecesidadesdelservomecanismo.
Cabe resaltar que, durante el disen˜o principal, se prefirio´ usar el TL084 sobre el
LM324,yaquesuentradaesta´ basadaentransistoresJ-FET;esdecir,tienengranimpedancia
deentrada.Adicionalmente,suanchodebandaessuperioraldelLM324(1MHzversus5.25
MHz)[19]y[20].EnelAnexoB,ellectorencontrara´ eldiagramaesquema´ticodefinitivopara
el disen˜o de este prototipo, as´ı como el repositorio con los archivos fuente (esquema´tico y
tarjeta).
3.4.1.3. Aislamiento
Con el fin de garantizar el aislamiento galva´nico entre el controlador principal y
servomecanismo, se implementaron amplificadores de aislamiento entre las entradas y
salidas del controlador hacia la planta. El amplificador de aislamiento escogido es el
ISO124P; utilizar este tipo de aislamiento representa un costo elevado, porque necesita dos
fuentes de alimentacio´n (una del lado del controlador y otra del lado de la planta) para
asegurarlaseparacio´ndereferenciasenambossistemas.
El servosistema cuenta con una fuente dual de ±15[V], como se menciono´ en el
apartadodemontajeparadesarrollarlaexperimentacio´n.Paralafuentedualadicional,se
implemento´ una fuente ATX, ya que dispone de 3,3[V] (para alimentar el ADC y el DAC),
5[V] (para alimentar los relevadores de las salidas digitales, como se vera´ ma´s adelante)
y ±12[V] para alimentar la otra etapa de los amplificadores de aislamiento. El costo de
WilsonDanielMachadoToro Pag.27

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
esta fuente es considerable menor que disen˜ar e implementar una fuente que entregue los
nivelesdetensio´nmencionados.
Adema´s, los amplificadores de aislamiento por s´ı mismos son considerablemente
costosos. No obstante, es posible conseguir estos elementos en el comercio local en
aproximadamente $25 USD (fuente: Sigma Electro´nica 1). El sistema usa 2 amplificadores
de aislamiento (uno para la entrada y otro para la salida del controlador). Dentro de las
caracter´ısticasprincipalesdelamplificadordeaislamientoISO124Pseencuentran[21]:
Rangosdealimentacio´nentre±4,5[V]y±18[V].
Gananciafijayaproximadamenteunitaria.
Nolinealidadma´ximade0,010%.
Voltajedeoperacio´ndeentradaysalidabipolarde±10[V].
Esimportanteresaltarque,aunqueeldispositivopermiteentradasysalidasde±10[V],
losamplificadoresoperanenelrangode0a3[V];garantizandoquenoestara´nensusl´ımites
deoperacio´nencondicionesnormales.
3.4.1.4. Entradasdigitales
En la tarjeta de interfaz se encuentran embebidas 3 entradas digitales. Aunque en
el algoritmo principal del controlador no las utiliza, se dispusieron para que se pueda
implementar un interruptor manual/automa´tico en otra estrategia de control diferente
a la que se propone. Las entradas digitales esta´n aisladas o´pticamente a trave´s de un
optoacoplador 4N35. La eleccio´n de este dispositivo, al igual que la de los componentes ya
mencionados,sefundamentaensubajocostoyfacilidaddeadquisicio´nenelcomerciolocal.
Al utilizar un optoacoplador, es necesario contar con dos fuentes alimentacio´n
separadas, como se menciono´ en el apartado del aislamiento. Aprovechando la fuente de
±15[V] del servomecanismo y a la fuente ATX, se consiguio´ mantener el aislamiento entre
el controlador y la planta. El circuito utilizado para las entradas digitales aparece en la
figura 3.10. Se utilizo´ una resistencia de 1kΩ entre la sen˜al del optotacoplador y el pin de
la Raspberry Pi, para proteger en caso de que, por accidente, se declare como salida un
pin destinado a las entradas. Replicando el circuito dos veces ma´s, se consiguieron las tres
entradasdigitalesdelcontrolador.
3.4.1.5. Salidasdigitales
Elu´ltimoperife´ricoincluidoenlatarjetadeinterfazsonlassalidasdigitales.Secuenta
con3salidasdigitales,queseaccionanatrave´srelevadores.Losrelevadoressoncontrolados
a trave´s de la interfaz de usuario, permitiendo que el usuario los active o desactive. Para la
seleccio´ndelrelevadorausarsetuvoencuentalassiguientescaracter´ısticas:
1Esposiblequecuandoellectorconsulte,nohayastockoelpreciohayacambiado.
WilsonDanielMachadoToro Pag.28

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
Figura3.10:Circuitoconoptoacopladorparalasentradasdigitalesdelprototipodesarrollado.Fuente:propia.
Taman˜o.
Tensio´nycorrientesoportadosenloscontactosconectadosalacargadelrelevador.
Tensio´nycorrienteparaaccionarlabobina.
Elcriteriodetaman˜odescarto´ lamayor´ıaderelevadoresenelmercadolocal.Portanto,
elrelevadorseleccionadofueelSRA-05VDC-CL.Secaracterizapor[22]:
Volumenminiatura,paramontajeenPCB(12,2x16,0x14,2[mm]).
Corrientesoportadaporloscontactosde20[A].
Corriente de conmutacio´n (conmutacio´n del contacto normalmente cerrado a
normalmenteabierto)de10[A].
Tensio´ndebobinade5[V].
Consumodecorrientedebobinade120[mA].
Elcircuitoimplementadoapareceenlafigura3.11.No´tesequelabasedeltransistorde
activacio´n esta´ conectada por defecto a GND; de esta manera, se garantiza que el relevador
soloseactivara´ sihayunestadoaltoenlabasedeltransistor.
3.4.2. Interfazgra´fica
Laimagendelresultadofinaldelainterfazgra´fica(HMI)apareceenlafigura3.12.
Comosepuedeobservar,laHMIcuentacon:
Boto´ndeayudaparadarma´sinformacio´nsobreco´mousarelprototipo.
Boto´nparadescargarlosdatosdelexperimentoenformatoCSV.
WilsonDanielMachadoToro Pag.29

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
Figura3.11:Circuitoconrelevadorparalassalidasdigitalesdelprototipodesarrollado.Fuente:propia.
Figura3.12:Vistadelainterfazgra´fica,dondeelusuariopuederealizarpra´cticasensistemasdecontrolatrave´sdelprototipo
desarrollado.Fuente:propia.
WilsonDanielMachadoToro Pag.30

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
Apartado para ingresar la referencia, los para´metros de un controlador tipo PID y la
visualizacio´ndelaplantaentiemporeal.
Apartado para abrir y cerrar el lazo de control, inicial o detener el experimento,
visualizarlamedicio´ndelasalidaysugra´ficaentiemporeal.
Apartado para activar y/o desactivar los relevadores que controlar el encendido de la
planta,suiluminacio´nylasalidadigitaldepropo´sitogeneral.
La informacio´n entre el controlador y la HMI viaja a trave´s de websockets, como
se menciono´ en el apartado de disen˜o software. Las rutas de disen˜adas para obtener la
informacio´nsepuedenverenlafigura3.13.
Figura3.13:Rutasdewebsocketsdisen˜adasparaelenv´ıodeinformacio´nentreelserviciodelaHMI,elvidolivestreamingyla
adquisico´ndedatos.Fuente:propia.
La interfaz gra´fica fue desarrollada en su totalidad usando React. React es una
bibliotecahechaenJavascript,deco´digoabiertoparaconstruirinterfacesgra´ficasdeusuario.
Es posible realizar aplicativos web o de escritorio (para PC, Android y iOS) y su filosof´ıa
consiste en crear componentes, para dividir la aplicacio´n y poder reutilizarlos [23]. Posee
unagrancomunidadasualrededory,paraconstruiraplicativosmo´viles,seusaReactNative.
Para concluir la descripcio´n del desarrollo de software, es importante mencionar
que todas las herramientas ejecutadas fueron “Dockerizadas”2. Docker permite crear
contenedores para “empaquetar” las aplicaciones de software, garantizando que funcionen
exactamente igual en todos los ambientes; incluso cambiando de sistema operativo y
arquitectura [24]. Es decir, las aplicaciones desarrolladas usando esta herramienta son
portables, escalables. Docker ha impusado el desarrollo de aplicaciones de microserivicios,
serverless,automatizacio´nycomputacio´nenlanube.Deestamanera,esposiblecumplircon
el requerimiento de definir rigurosamente las dependencias de cada uno de los servicios
implementados.EnelanexoC,ellectorencontrara´ ma´sinformacio´nsobreelusodeDocker,
as´ıcomoelrepositorioparaelsoftwaredesarrollado.
2Estete´rminoprovienedelapalabraDockeryescomu´nenelargotdelosprogramadores.
WilsonDanielMachadoToro Pag.31

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
3.4.3. Ca´maraweb
La ca´mara web para la visualizacio´n de planta es de marca Logictech C920e. Dicho
dispositivo tambie´n se encuentra en stock inmedianto en la Laboratorio de Automa´tica de
laEIEEycuentaconsusrespectivostr´ıpodesyaccesoriosparaubicarlaensitio.Enlafigura
3.14sepuedeverlaca´maramontadaensutr´ıpode.
Figura3.14:Ca´maraLogitechC920eseleccionadamontadaensutr´ıpode.Fuente:propia.
Cuentaconlassiguientescaracter´ısticasprincipales[25]:
Conexio´nv´ıaUSBtipoA.Lalongituddesucableesde1,5[m].
Resolucio´nde1080pFullHD@30FPSy720p@30FPS.
A´ngulodevisio´nde78°
Autoenfoqueautoma´tico.
Dimensiones43,3x94x71[mm]conunpesode162[g].
Como se debe acceder a la ca´mara de forma remota para que el usuario pueda
visualizar la planta, se propuso que la imagen de la ca´mara fuese enviada por websockets.
Deestamanera,secreaunservicioquecapturalasima´genesdelaca´maraylasenv´ıaatodos
los usuarios conectados. El servidor implementado utiliza la librer´ıa Open CV para Python
y el co´digo fuente fue tomado y modificado del respositorio de Github Camp del usuario
PatrickFuller.
WilsonDanielMachadoToro Pag.32

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
3.4.4. Controladorprincipal
Para determinar el controlador del prototipo propuesto, se realizo´ un ana´lisis de
diferentes sistemas embebidos; teniendo en cuenta sus costos, know-how para llevar a
cabo la implementacio´n, prestaciones (considerando los requerimientos hardware) y
disponibilidad. El resumen del estudio aparece en la Tabla 3.5. Los precios mencionados
en la tabla son con base en el motor de bu´squeda de componentes electro´nicos
www.octopart.com3.Todosloscontroladoresconsideradoscuentanconalmenosunpinpara
realizarcontrolPWM(PulseWidthModulation,porsussiglaseningle´s).
Tabla3.5:Comparacio´ndecontroladoresconsideradosparaeldesarrollodelprototipo.
Prestaciones
Referencia Costo(USD) Know-how Disponibilidad
Voltajede Protocolosde
Ethernet WiFi HDMI
operacio´n(V) comunicacio´n
Enstocknacional
Atmega32 7,86 10 2,7a5,5 No No No I2C,SPI,RS232
einternacional
Enstocknacional
RaspberryPi 35 9 3,3 S´ı S´ı S´ı I2C,SPI,RS232
einternacional
Enstocknacional
ESP32 20,95 10 3,3 No S´ı No I2C,SPI,RS232
einternacional
Se descarto´ el uso de equipos de co´mputo de escritorio (como laptops y torres del
tipo ATX) por su alto costo, el espacio que ocupan, su ra´pida obsolescencia y los problemas
de seguridad que implica permitir el acceso a ellos. El controlador seleccionado para el
desarrollodelasolucio´neslaRaspberryPi,lasventajasprincipalesdeestadecisio´nson:
1. Poseelasinterfacesdecomunicacio´nprincipales(EthernetyWiFi)embebidas.
2. EsundispositivoOpenHardware.
3. Corre bajo un sistema operativo Linux que es Open-Source, permitiendo diferentes
enfoquesyusodedistintoslenguajesdeprogramacio´n.
4. Cuentaconprotocolosdecomunicacio´ncomoI2C,SPI,RS-232,One-Wire,entreotros.
5. Lacomunidadalrededordesuarquitecturaesampliaentodoelmundo.
6. Cuentaconampliadocumentacio´nenlaweb.
7. Esposibleimplementarenellaelserviciodeadquisicio´ndedatos,videolivestreaming
yeldelaHMI.
8. LaEscueladeIngenier´ıaEle´ctricayElectro´nica(EIEE)delaUniversidaddelValletiene
disponibilidadinmediata,yaqueseencuentranensustock.
3Ellectorpuedebuscardenuevoestospreciosyesaltamenteprobablequehayancambiado.
WilsonDanielMachadoToro Pag.33

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
El modelo de Raspberry Pi escogido para el desarrollo del prototipo es la Raspberry
Pi 4 B de 4 GB de RAM y con una memoria Micro-SD de 32 GB, debido a que es la que se
encuentra para uso inmediato en la EIEE al momento de llevar a cabo este proyecto. En la
figura3.15,seveeldiagramadepinesdisponiblesenestemodelo.
Figura3.15:DiagramadepinesdisponibleenlatarjetaRaspberryPi4B.Fuente:Sparkfun.com.
Con base en el diagrama de pines, se ha disen˜ado la forma en que el usuario controla
einteractu´aconlosperife´ricosqueposeelaRaspberryPi.Dichosperife´ricossonlainterfaz
I2C, la interfaz SPI y el control de los pines de entradas y salidas digitales. Para tomar
muestras de la salida de la planta, se usa un ADC (que se comunica con el controlador por
SPI) y para establecer la accio´n de control en el servomecanismo se usa un DAC (que se
comunicaconelcontroladorporI2C).Adicionalmente,lasentradasdigitalesoptoacopladas
son le´ıdas como pulsadores; y el control de las salidas por rele´ se realiza a trave´s salidas
digitales. El detalle de implementacio´n de estos perife´ricos, se puede encontrar en el
apartado de la tarjeta de interfaz. No obstante, a continuacio´n se explica el me´todo usado
paraintegrarlalecturaycontroldeperife´ricos,as´ıcomolaimplementacio´ndelaaccio´nde
control.
3.4.4.1. Controldeperife´ricos
Como se menciono´ anteriormente, la Raspberry Pi ejecuta un sistema operativo
basado en Linux denominado Raspbian. A trave´s de e´l, es posible controlar los diferentes
perife´ricos ilustrados en la figura 3.15. El me´todo de acceso es mediante co´digo, ya sea en
WilsonDanielMachadoToro Pag.34

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
C, Python o Java. Es posible encontrar drivers que permite llamar, leer y escribir sobre los
perife´ricos; de esta manera, se puede integrar una aplicacio´n software para interactuar con
ellos.
Pensando en que la interfaz de usuario necesita contar con acceso a la informacio´n
de los perife´ricos en tiempo real, se ha propuesto el desarrollo de un servidor dentro de la
Raspberry Pi para que estos queden al alcance de la HMI. As´ı, cuando la HMI necesite leer
o escribir sobre un perife´rico, bastara´ con que acceda al servidor dentro de la Raspberry Pi
yentregue(oreciba)lainformacio´nrespectiva.
El servidor se realizo´ usando el framework Flask. Flask es un framework
minimalista escrito usando Python para crear aplicaciones web fa´cilmente, reduciendo
considerablemente las l´ıneas de co´digo para hacerlo de forma convencional [26]. Aunque
existenma´sframeworksparacrearestetipodeaplicaciones,sejustificalaeleccio´ndeFlask
considerandodoscriteriosprincipales:
LaRaspberryPipermiteelcontroldesusperife´ricosatrave´sdePython,yaqueexisten
numerosos drivers para ello. De esta forma, crear un servidor web en Python permite
quelosperife´ricosseanaccesiblesv´ıainternet.
Flaskesliviano.TeniendoencuentaquelaRaspberrynocuentaelespacioquetieneun
equipodeco´mputoconvencional,esnecesarioqueelservidorwebocupepocoespacio
ynecesitebajosrecursosparaejecutarse.
3.4.4.2. Implementacio´ndelaaccio´ndecontrol
Existe una razo´n adicional para trabajar con Flask: su fa´cil integracio´n y
compatibilidad con las dema´s librer´ıas que hay disponibles para Python. No solamente las
que permiten el control de los perife´ricos de la Raspberry Pi. Para concluir la descripcio´n
detallada del controlador, a continuacio´n se comenta el me´todo usado para implementar el
algoritmo que realiza el ca´lculo de la accio´n de control. El lector encontrara´ que la eleccio´n
deFlaskfacilitaestedesarrollo.
Para Python, existe una librer´ıa espec´ıfica para realizar procesamiento de sen˜ales
denominada Scipy. Scipy proporciona algoritmos para la optimizacio´n, integracio´n,
interpolacio´n,solucio´ndeproblemasdevalorespropios,ecuacionesalgebraicas,ecuaciones
diferenciales, estad´ıstica y otra clase de problemas. Los algoritmos y la estructura de datos
proporcionados por Scipy son ampliamente aplicables en todos los dominios. Al igual que
librer´ıas para ca´lculos matema´ticos como Numpy, Pandas, entre otros; Scipy extiende esta
funcionalidadbrindandoherramientasadicionales[27].
Como la Raspberry Pi adquiere el estado actual del servomecanismo a trave´s del
protocoloSPImedianteunADC,conestalecturaesposiblecalcularlaaccio´ndecontrolque
se necesita aplicar a la planta para que tenga el comportamiento deseado. Las mediciones
querealizaelADCsonprocesadasatrave´sdeunfiltrodemediana:setoman9muestrasyse
WilsonDanielMachadoToro Pag.35

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
devuelve la mediana. No obstante, la accio´n de control proviene de la estrategia de control
que se implementa; es decir, la estrategia de control es un algoritmo que devuelve como
resultadolaaccio´ndecontrolqueseimponealaplanta.
Enlaecuacio´n(3.10)sepresentalaestrategiadecontrolpordefectoconlaquecuenta
elprototipodesarrollado:
|     | (cid:32) |     |     | (cid:33) |     |
| --- | -------- | --- | --- | -------- | --- |
·s
|         |      | 1   | τ    |     |        |
| ------- | ---- | --- | ---- | --- | ------ |
| G (s)=K | · 1+ |     | + d  | ,   | (3.10) |
| c       | p    | ·s  | τ    | ·s  |        |
|         |      | τ   | 1+ d |     |        |
|         |      | i   | α    |     |        |
que corresponde a la estructura de un controlador PID cla´sico. En ella se debe
establecer la ganancia proporcional (K ), el tiempo integral (τ ) y el tiempo derivativo (τ ).
|     | p   |     |     | i   | d   |
| --- | --- | --- | --- | --- | --- |
La accio´n derivativa se debe implementar con un filtro pasabajos de ra´pida accio´n (polo
ra´pido)conrespectoalceroquecontiene,porquelaaccio´nderivativapuranoesf´ısicamente
implementable4.
Luego de haber disen˜ado el controlador que se quiere implementar, a trave´s de la
HMI, el usuario puede ingresar K , τ y τ . Este controlador esta´ en tiempo continuo y,
|     | p i | d   |     |     |     |
| --- | --- | --- | --- | --- | --- |
como la Raspberry es un sistema digital, para implementar el controlador es necesario
discretizarlo [28]. La discretizacio´n del controlador se realiza a trave´s de la librer´ıa Scipy
ysufuncio´n
signal.cont2discrete((num, den), Ts, method=’bilinear’, alpha=None).
Donde num y den son el numerador y el denominador de G (s) respectivamente, al
c
desarrollarlaecuacio´n(3.10).Deestamanera:
| num=K | ·[(τ ·α+τ | ·τ  | ), (τ +α), | 1]. |     |
| ----- | --------- | --- | ---------- | --- | --- |
|       | p i       | i   | d i        |     |     |
Y,
·α),
|     | den=[(τ | i   | τ i , 0]. |     |     |
| --- | ------- | --- | --------- | --- | --- |
Delafuncio´nsignal.cont2discretedeScipy,esposibleobtenerelcontrolenZ(discreto)
apartirdelcontroladordisen˜adoenS(continuo).Tsrepresentaeltiempodemuestreopara
discretizar el controlador; en este caso, se fija en 10 ms (considerando que el tiempo de
estabilizacio´ndelservomecanismoesdeaproximadamente1,2s),peropuedesercambiado
a nivel del servidor implementado en la Raspberry Pi (o bien, an˜adiendo un para´metro de
entradaenlaHMI).Elpara´metromethod=’bilineal’indicaelalgoritmodediscretizacio´n;en
estecaso,latransformacio´nbilinealome´tododeTustin.
No obstante, aunque la funcio´n de discretizacio´n permite determinar los coeficientes
del numerador y denominador de la funcio´n de transferencia del controlador discretizado,
lo anterior implica desarrollar un algoritmo que aplique la estrategia de control discreta.
4Esunafraccio´ndetipoimpropia(sunumeradoresdeordenmayorqueeldenominador)[28].
WilsonDanielMachadoToro Pag.36

| CAPI´TULO3. | DESCRIPCIO´NYDISEN˜ODELPROTOTIPO |     |     |     |     |     |     |     |     |     |     |     |
| ----------- | -------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Paraello,teniendoencuentalaecuacio´n3.11ysabiendoquelafuncio´ndetransferenciadel
| controladoresG | (s),aplicandolatransformadaZ: |     |     |     |     |     |     |     |     |     |     |     |
| -------------- | ----------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
c
|     |     |     |     |      | µ   |         |      | µ   |     |     |     |        |
| --- | --- | --- | --- | ---- | --- | ------- | ---- | --- | --- | --- | --- | ------ |
|     |     |     |     |      | (s) | −−T−.→Z |      | (z) |     |     |     |        |
|     |     |     | G   | (s)= |     | G       | (z)= |     | .   |     |     | (3.11) |
|     |     |     |     | c    | e   |         | c    | e   |     |     |     |        |
|     |     |     |     |      | (s) |         |      | (z) |     |     |     |        |
As´ı,
|                              |      |          |       |     |       | ·z −1+a | ·z −2+...+a |      | ·z          | −n       |                  |        |
| ---------------------------- | ---- | -------- | ----- | --- | ----- | ------- | ----------- | ---- | ----------- | -------- | ---------------- | ------ |
|                              |      |          | µ (z) | a   | +a    |         |             |      |             |          |                  |        |
|                              |      | G (z)=   |       | =   | 0 1   |         | 2           |      | n           | .        |                  | (3.12) |
|                              |      | c        |       |     |       | ·z −1+b | ·z −2+...+b |      | ·z          | −m       |                  |        |
|                              |      |          | e     | b   | +b    |         |             |      |             |          |                  |        |
|                              |      |          | (z)   | 0   | 1     |         | 2           |      | m           |          |                  |        |
|                              |      |          |       |     |       | ·(b     | ·z −1+b     |      | ·z −2+...+b |          | ·z −m)setieneque |        |
| Multiplicandoaambosladospore |      |          |       |     |       | +b      |             |      |             |          |                  |        |
|                              |      |          |       |     | (z)   | 0       | 1           | 2    |             | m        |                  |        |
|                              | −1+b | −2+...+b |       |     | −m)=e |         |             | −1+a |             | −2+...+a | −n).             |        |
| µ ·(b +b                     | ·z   | ·z       |       | ·z  |       | ·(a     | +a          | ·z   | ·z          |          | ·z               | (3.13) |
| (z) 0                        | 1    | 2        |       | m   |       | (z)     | 0           | 1    | 2           |          | n                |        |
Entonces,distribuyendoyaplicandotransformadaZinversa:
| ·b  | ·b  | ·b  |     |     | ·b  | ·a  |     | ·a  |     | ·a  | ·a  |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
µ (k) 0 +µ (k−1) 1 +µ (k−2) 2 +...+µ (k−m) =e (k) 0 +e (k−1) 1 +e (k−2) 2 +...+e (k−n) . (3.14)
|     |     |     |     |     | m   |     |     |     |     |     |     | n   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Comoelintere´sesta´ endeterminarlaaccio´ndecontrolquesedebeaplicaralaplanta,
| esdecirµ | ,entoncessedespeja |     |     |     |     |     |     |     |     |     |     |     |
| -------- | ------------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(k)
|     |     | ·a    |       | ·a     |     | ·a    | −(µ | ·b    |        |       | ·b  |        |
| --- | --- | ----- | ----- | ------ | --- | ----- | --- | ----- | ------ | ----- | --- | ------ |
|     |     | e +e  | (k−1) | +...+e |     | (k−n) |     | (k−1) | +...+µ | (k−m) | )   |        |
|     |     | (k) 0 |       | 1      |     |       | n   |       | 1      |       | m   |        |
|     | µ = |       |       |        |     |       |     |       |        |       | .   | (3.15) |
|     | (k) |       |       |        |     | b     |     |       |        |       |     |        |
0
(cid:44)05.
dondeb
0
Finalmente,esposiblerepresentarelresultadodelaecuacio´n(3.15)enformadevector
columna:
|     |     |     |       |                             |                               |                    |                 |                               |                                   |     |     |        |
| --- | --- | --- | ----- | ----------------------------- | ------------------------------- | ------------------- | ---------------- | ------------------------------- | ----------------------------------- | --- | --- | ------ |
|     |     |     |       |                               | a                               | e                   | b                | µ                               | −                                   |     |     |        |
|     |     |     |       |   | 0   | ( k)  |  1 |   ( | k 1 )   |     |     |        |
|     |     |     |       | 1                             | a                               | e −                 | b                | µ                               | −                                   |     |     |        |
|     |     |     |       | ·                             | 1 ·                             | ( k 1)              | − 2              | · (                             | k 2 )                               |     |     |        |
|     |     | µ   | (k) = |                               | .                               | .                   | .                |                                 | .                                   |     |     | (3.16) |
|     |     |     |       | b                             | .                               | .                   | .                |                                 | .                                   |     |     |        |
|     |     |     |       | 0                             | .                               | .                   | .                |                                 | .                                   |     |     |        |
|     |     |     |       |                               | a                               | e                   | b                | µ                               |                                     |     |     |        |
|     |     |     |       |                               | n                               | (k−n)               | m                | (k−m)                           |                                     |     |     |        |
En conclusio´n, la accio´n de control µ es determinada por el producto punto entre
(k)
el vector columna de coeficientes del numerador del controlador discretizado y el vector
5Unabuenapra´cticaeshacerb0=1.
| WilsonDanielMachadoToro |     |     |     |     |     |     |     |     |     |     |     | Pag.37 |
| ----------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------ |

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
columna de los errores medidos anteriormente y el actual. Estos dos vectores tendra´n
longitud n (o bien, cantidad de coeficientes del numerador del controlador discretizado).
Seguidamente, se realiza la diferencia del resultado anterior con el producto punto entre el
vectorcolumnadecoeficientesdeldenominadordelcontroladordiscretizado(exceptuando
elcoeficienteb ),yelvectorcolumnadelasaccionesdecontrolanteriores.Estosdosvectores
0
tendra´n longitud m-1 (o bien, cantidad de coeficientes del denominador del controlador
discretizado,menosuno).
Paraterminarelca´lculo,elresultadodeladiferenciaesdivididoentreelcoeficienteb
0
del denominador del controlador discretizado. La forma de vector columna para el ca´lculo
delaaccio´ndecontrolesu´til,porquepuedeserfa´cilmenteimplementableenco´digousando
arreglos (haciendo las veces de registros de desplazamiento) para almacenar los errores y
lasaccionesdecontrolanteriores.Finalmente,enlafigura3.16sepuedevereldiagramade
flujoparaelalgoritmodescritoanteriormente.
No´tesequesiK (cid:44)0,τ =∞yτ =0,seimplementauncontroladorP.SiK (cid:44)0,τ (cid:44)∞
|     | p i | d   |            |          | p i |
| --- | --- | --- | ---------- | -------- | --- |
|     |     |     | (cid:44) ∞ | (cid:44) |     |
y τ = 0, se implementa un controlador PI. Si K 0, τ = y τ 0, se implementa un
| d   |     |     | p i | d   |     |
| --- | --- | --- | --- | --- | --- |
controladorPD.YsiK (cid:44)0,τ (cid:44)∞yτ (cid:44)0,seimplementauncontroladorPID.
|                         | p i | d   |     |     |        |
| ----------------------- | --- | --- | --- | --- | ------ |
| WilsonDanielMachadoToro |     |     |     |     | Pag.38 |

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
Figura3.16:Diagramadeflujoparaelalgoritmoqueimplementaelcontroladordelprototipodesarrollado.Fuente:propia.
WilsonDanielMachadoToro Pag.39

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
3.4.5. Servidorweb
El lector podra´ notar que hasta este punto, los servicios mencionados (adquisicio´n
de datos, video live streaming y HMI en el apartado de disen˜o software) se ejecutan sobre
la Raspberry Pi gracias a Docker; pero, no se ha mencionado do´nde alojar el servicio para
cambiarlaestrategiadecontrol.Elequipoescogidoparainstalaresteserviciofueunequipo
servidor,comoapareceenlafigura3.4.Elservidoralojaunprogramadecomputadorcapaz
de responder adecuadamente a las peticiones de un programa cliente, esta arquitectura se
denominaCliente-Servidor.Dentrodelservidorseejecutaunoovariosserviciosaloscuales
el cliente puede acceder. La conexio´n entre el servidor y el cliente se realiza, t´ıpicamente,
a trave´s de Internet. Los servidores que funcionan de esta forma son llamados servidores
remotos. No obstante, el servicio al que accede el cliente tambie´n puede encontrarse dentro
de la misma computadora que realiza la peticio´n; en este caso el servidor es denominado
ServidorLocal[29].
Para los tres servicios tratados en las secciones anteriores, la Raspberry Pi se usa
simulta´neamentecomocontroladoryservidor.Entonces,aprovechandoquelaarquitectura
del controlador principal permite ser accedido mediante escritorio remoto, se propuso
implementar una entrada segura usando dicha caracter´ıstica, y as´ı realizar el cambio de
la estrategia de control. La herramienta utilizada para brindar este acceso a trave´s de
escritorio remoto se denomina Apache Guacamole. La idea de usar Apache Guacamole en
esta implementacio´n fue tomada de [5], con la diferencia de que no se utiliza el firewall
WireWardparalaseguridad.Enelapartadodefirewallsedescribeeldispositivoutilizado.
La razo´n por la que se implemento´ este servicio en un equipo servidor, se debe a que
Apache Guacamole no puede correr sobre la Raspberry Pi directamente (al menos hasta
el momento en el que se realizo´ este trabajo de grado); ya que utiliza bases de datos para
administracio´n y el acceso de usuarios. Aprovechando que en la red del laboratorio de
automa´tica de la EIEE de la Universidad del Valle existen 6 equipos servidores, se instalo´
yconfiguro´ ApacheGuacamole.Losservidoresqueseencuentranenellaboratorioson:
4servidoresDellPrecision690usadosparaemulacio´ndesistemasdina´micos.
1servidorDellPowerEdgeT420,usadocomoservidordeaplicativosweb.
1 servidor Hewlett Packard ProLiant ML350 Gen10 para administracio´n de licencias
desoftware.
Aunque el servidor Hewlett Packard ProLiant ML350 Gen10 es el ma´s moderno
de todos, se planteo´ usar el equipo Dell PowerEdge T420. La razo´n de esta decisio´n se
fundamenta en que el servidor escogido ya esta´ destinado para albergar aplicaciones web y
losservidoresDellPrecision690sonma´santiguos.Enlafigura3.17sepuedeverlainterfaz
de acceso al controlador principal mediante acceso remoto. El protolo de escritorio remoto
utilizado fue VNC (Virtual Network Computing, por sus siglas en ingle´s), ya que permite
conexio´nmultiusuario.
WilsonDanielMachadoToro Pag.40

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
Figura3.17:Ejemplodeaccesoatrave´sdeescritorioremotoalcontroladorprincipalusandoApacheGuacamole(atrave´sdel
protocoloVNC)paracambiarelalgoritmodecontrol.Fuente:propia.
3.4.6. Firewall
Paraconcluireldisen˜oadetalledelasolucio´n,esnecesariomencionarlosequiposque
permitenelaccesodesdelainternetpu´blicaalosserviciosdesarrolladosduranteestetrabajo
de grado. Para publicar los servicios se utilizo´ un firewall de marca Sophos modelo SG230.
La eleccio´n de este dispositivo se debe a que el laboratorio de automa´tica de la EIEE ya
contaba con e´l. Dentro de las caracter´ısticas principales con las que cuenta este dispositivo
son[30]:
Puertos:8/1[16].
Firewall[Mbps]:14500
VPN[Mbps]:14500.
IPS[Mbps]:3000.
AV-proxy[Mbps]:800.
Los servicios son direccionados a trave´s de reglas NAT (Network Address Translation,
porsussiglaseningle´s).Cuandoelusuariodeseahacerpeticionesaaladireccio´npu´blica,el
firewall reenv´ıa el tra´fico de datos de acuerdo a la estructura establecida. En la figura 3.18,
se puede ver el equipo con el que cuenta el laboratorio de automa´tica, instalado en un rack
de 19”. Adema´s, la arquitectura cuenta con 2 switches Hewlett Packard 1920-48G JG927A
de48puertos.
WilsonDanielMachadoToro Pag.41

CAPI´TULO3. DESCRIPCIO´NYDISEN˜ODELPROTOTIPO
Figura3.18:Fotograf´ıadelfirewallSophosquehacepartedellaboratoriodeautoma´ticadelaUniversidaddelValleenlaEIEE.
Fuente:propia.
WilsonDanielMachadoToro Pag.42

Capı´tulo 4
Implementacio´n y validacio´n
“Aunquehab´ıaunanubesobremifuturo,
encontre´,paramisorpresa,quedisfrutabama´s
delavidaenelpresentedeloquelahab´ıadisfrutadonunca.”
-StephenHawking.
A continuacio´n se presentan las pruebas realizadas sobre el prototipo desarrollado con el
findecorroborarsufuncionamiento.Paraempezar,seresumenlosserviciosimplementados
en la solucio´n final y el protocolo de comunicacio´n usado para integrarlos. Despue´s, se
describen las formas de acceso a la herramienta: local y remotamente. Seguidamente, se
obtiene el modelo del servomecanismo usando la herramienta, se impone una dina´mica
usando un controlador y se verifica que su comportamiento es similar tanto en simulacio´n
comoenelprototipo.
Para llevar a cabo el experimento, se determina el modelo matema´tico del sistema, usando
lacaracterizacio´nrealizadaenelcap´ıtuloanterior.Finalmente,laspruebassonverificadasy
seanalizalarespuestadelsistema.
4.1. Solucio´n final y me´todos de acceso
La solucio´n final se puede resumir en la figura 4.1. No´tese que la figura es similar a
una bucla t´ıpica de un lazo de cerrado, pero en lugar de indicar las variables principales,
se evidencia la distribuacio´n de los diferentes servicios en el prototipo final. Tambie´n, se
puede apreciar co´mo se relaciona los diferentes elementos que compoenen la solucio´n y el
protocolodecomunicacio´nqueseutiliza.
43

CAPI´TULO4. IMPLEMENTACIO´NYVALIDACIO´N
Figura 4.1: Bucla t´ıpica que muestra do´nde han quedado los diferentes elementos y servicios del prototipo y co´mo se
comunicanentreellos.Fuente:propia.
4.1.1. Accesolocal
Paraaccederlocalmentealprototipo,elusuariodebe:
1. Ingresarallaboratoriodeautoma´ticadelaEIEEdelaUniversidaddelValle.
2. EscogerelpuestodetrabajodelservomecanismoMS150-4.
3. Abrir el navegador de la Raspberry Pi e ingresar a la direccio´n
eieela.univalle.edu.co:5022.
4. Encenderelservomecanismoylailuminacio´n(siserequiere).
5. Realizarsuexperimento.
6. Descargar los datos para analizarlos y tomar las capturas de ima´genes que considere
necesariasparavalidarsuexperimento.
7. Una vez cierre el aplicativo, el sistema pondra´ la referencia a 0 V, apagara´ el
servomecanismo,suiluminacio´nyreiniciara´ todaslasvariablesdelsistema.
4.1.2. Accesoremoto
Paraaccederremotamentealprototipo,elusuariodebe:
1. Abrir el navegador de su equipo personal (esto puede ser desde cualquier parte del
mundo)eingresaraladireccio´neieela.univalle.edu.co:5022.
2. Encenderelservomecanismoylailuminacio´n(siserequiere).
3. Realizarsuexperimento.
4. Descargar los datos para analizarlos y tomar las capturas de ima´genes que considere
necesariasparavalidarsuexperimento.
WilsonDanielMachadoToro Pag.44

CAPI´TULO4. IMPLEMENTACIO´NYVALIDACIO´N
5. Una vez cierre el aplicativo, el sistema pondra´ la referencia a 0 V, apagara´ el
servomecanismo,suiluminacio´nyreiniciara´ todaslasvariablesdelsistema.
En caso de que el usuario desee cambiar la estrategia de control para probar otro
algoritmo,debe:
1. Solicitar al administrador del sistema que prepare el controlador para detener el
serviciopordefecto(eldesarrolladoduranteestetrabajodegrado).
2. Ingresar al navegador de su equipo personal (si desea realizar su experimentacio´n
remotamente) o desde el navegador web de la Raspberry Pi (si se encuentra
localmente).
3. IngresaralaURLdeApacheGuacamole.
4. Ingresarlascredencialesdeaccesoparaestaprimeracapadeseguridad.
5. Una vez se encuentre en el escritorio de la Raspberry Pi, ingresar a la carpeta /daq y
abrirelarchivoserver.py.
6. Ubicarelco´digoquedeseecambiar.Losapartadosseencuentrancomentados.
7. Ejecutarlospasosdelaccesoremoto.
Nota:solicitaraladministradorquedetengaelservicioesdesumaimportancia.Delo
contrario,habra´ unconflictodeservicios.
4.2. Pruebas y ana´lisis de resultados
El montaje realizado para llevar a cabo el experimento que valida el funcionamiento
del prototipo desarrollado, aparece en la figura 4.2. Usando la caracterizacio´n hecha en el
cap´ıtulo anterior (figura 3.2), se escoge como punto de operacio´n 5 V; que hace parte de la
zona lineal de la planta. Pasando la sen˜al de referencia de 5 V a 6 V, se obtiene la respuesta
delafigura4.3.
De la respuesta anterior, se determina el modelo que relaciona la velocidad meca´nica
(expresada en volts despue´s del taco´metro) con la tensio´n de entrada al actuador del
servomecanismo. Se puede aproximar a un sistema de primer orden, cuya funcio´n de
transferenciaesdelaforma:
K
G (s)=
p ·eθ·s.
(4.1)
p τ ·s+1
p
Donde K es la ganancia de la planta, τ la constante de tiempo del sistema y θ el
p p
retardo de tiempo. Al cambiar la referencia de 5 V a 6 V (zona lineal cerca al punto de
operacio´n)yhacerzoom,seobtienelarespuestadelsistemaqueapareceenlafigura4.4.
WilsonDanielMachadoToro Pag.45

CAPI´TULO4. IMPLEMENTACIO´NYVALIDACIO´N
Figura4.2:Montajeexperimentalpararealizarlaspruebasdevalidacio´ndelprototipodesarrollado.Fuente:propia.
Figura4.3:Respuestadelaplantaluegodellevarlaalpuntodeoperacio´nensuzonalineal.Fuente:propia.
WilsonDanielMachadoToro Pag.46

CAPI´TULO4. IMPLEMENTACIO´NYVALIDACIO´N
Figura4.4:Respuestadelaplantaanteunescalo´nunitarioenlazonadeoperacio´nlineal.Fuente:propia.
Larespuestaanteriorindicaque:
7,88−6,89
K = =0,99. (4.2)
p 6−5
Tambie´nque
(896−766)
τ = ·0,01=1,3s. (4.3)
p
4
Yqueelretardodetiempoesdespreciable(θ≈0).Porlotanto,elmodelodelaplanta
es:
0,99
G (s)= (4.4)
p 1,3·s+1
4.3. Verificacio´n de uncontrolador en simulacio´n y enel prototipo
desarrollado
Al ingresar el modelo obtenido en la ecuacio´n (4.4) en la herramienta Control System
DesignerdeMatlab®,sehapuestoelcontrolador
2,6268·(s+0,769)
G (s)= . (4.5)
c
s
La dina´mica del sistema en lazo cerrado puede verse en la figura 4.5, as´ı como la
respuestaesperada.Estecontroladorpermitequeelservomecanismo:
WilsonDanielMachadoToro Pag.47

CAPI´TULO4. IMPLEMENTACIO´NYVALIDACIO´N
Figura4.5:PrimercontroladorimplementadoparavalidarelprototipodesarrolladousandolaherramientaControlSystem
DesignerdeMatlab®.Fuente:propia.
Notengaerrordeestadoestacionario.
Tengauntiempodeestabilizacio´nma´spequen˜oqueeltiempodeestabilizacio´nenlazo
abierto.
Nopresentesobrepasos.
Todas estas caracter´ısticas se pueden comprobar al implementar el controlador de la
ecuacio´n4.5enelprototipo.ConfigurandolasgananciasenlaHMIyllevandoelsistemaal
puntodeoperacio´n,seobtuvolarespuestaqueapareceenlafigura4.6.
Al analizar el resultado obtenido, se encuentra que el tiempo de estabilizacio´n es de
(3212−3158)·0,01 [s]=0,54 [s]. El resultado esperado es de 0,65 [s]; por tanto, el sistema
responde con la dina´mica impuesta a trave´s del controlador. Para terminar la prueba, se
perturbo´ elsistema,interfiriendoelgirodeldiscometa´licodelservomecanismoconunima´n.
Elresultadopuedeapreciarseenlafigura4.7.Seconcluyequeelsistemaescapazderechazar
laperturbacio´n,incrementandolaaccio´ndecontrolysiguelareferenciaestablecida.
WilsonDanielMachadoToro Pag.48

CAPI´TULO4. IMPLEMENTACIO´NYVALIDACIO´N
Figura4.6:Respuestadelaplanta,luegodeimplementarelcontroladorusandolaherramientaControlSystemDesignerde
Matlab®.Fuente:propia.
Figura 4.7: Rechazo de perturbacio´n durante la implementacio´n del controlador disen˜ado usando la herramienta Control
SystemDesignerdeMatlab®.Fuente:propia.
WilsonDanielMachadoToro Pag.49

Capı´tulo 5
Conclusiones y trabajos futuros
“Siustedtieneunamanzanayyotengounamanzana,ylasintercambiamos,
entoncesambosseguiremosteniendounamanzana.
Pero,siustedtieneunaideayyotengounaidea,eintercambiamosideas,
entoncesambostendremosdosideas.”
-GeorgeBernardShaw.
Para terminar este proyecto, se realiza un resumen de las conclusiones resultantes del
prototipo desarrollado. Seguidamente, se mencionan los trabajos futuros, con el fin de
mejorar el prototipo para experimentacio´n local y remota en sistemas de control SISO;
realizandosugerenciasqueampl´ıansusfunciones,sualcanceysusaplicaciones.
5.1. Conclusiones
El prototipo desarrollado es una herramienta dida´ctica para educacio´n en ingenier´ıa,
que se fundamenta principalmente en herramientas de libre distribucio´n, abiertas y
con una enorme documentacio´n en la web. Para su interfaz de usuario se uso´ React,
que es una biblioteca usada por grandes empresas para desarrollar sus aplicaciones.
Elsistemaes completamentemodular,escalabley replicable;adema´s,esta´ construido
conelementosdebajocostoyadquiriblesenelcomerciolocalcolombiano.
Elcontroladorimplementadoparavalidarelfuncionamientodelsistemadesarrollado
permitio´ corroborar que el algoritmo de control, su discretizacio´n y aplicacio´n
funciona adecuadamente. Adema´s, el desempen˜o es comparable con software de
ca´lculo como Matlab ®. No obstante, para sistemas de ra´pida respuesta (menores a
50 ms), el sistema implementado no responde adecuadamente. Esto puede resolverse
utilizando componentes especializados, de ma´s tecnolog´ıa, resolucio´n, menor tiempo
deestablecimientoymayoranchodebanda.
Empaquetar la aplicacio´n usando Docker permitio´ que el equipo servidor fuese
casi prescindible. Se logro´ que la Raspberry Pi actuara como servidor, sistema de
adquisicio´n de datos, servidor de v´ıdeo en tiempo real y controlador. Cambiando
50

CAPI´TULO5. CONCLUSIONESYTRABAJOSFUTUROS
la herramienta de acceso remoto (Apache Guacamole), se podr´ıa eliminar el
equipo servidor definitivamente y dejar todas las funciones y servicios ejecuta´ndose
directamente en la Raspberry Pi. Lo mencionado aqu´ı permitir´ıa reducir los costos de
aplicacio´nydespliegueconsiderablemente.
Elsiguientepasoconelprototipoesllevarloaunproductorcomercial.Sibienlatarjeta
desarrollada permitio´ corroborar el disen˜o realizado, tiene un taman˜o considerable.
Realizandolatarjetadeinterfazentecnolog´ıaSMD,creandounHatparalaRaspberry
Pi, el sistema ser´ıa de fa´cil replicacio´n. El disen˜o modular del prototipo permite
ampliar las interfaces de comunicacio´n. Aunque se desarrollo´ solo un mo´dulo de un
solo canal de ±10 V (una entrada, una salida), es posible incrementar la cantidad de
entradas y salidas para trabajar sobre sistemas MIMO. Tambie´n, es posible integrar
mo´dulosdecomunicacio´nde4-20mAyextenderlasfuncionalidadesdelprototipo.
El algoritmo propuesto para aplicar el controlador discretizado puede usarse para
simular sistemas dina´micos, si se conoce su funcio´n de transferencia. De acuerdo con
lostiposdelaboratoriosparaeducacio´neningenier´ıadescritosenelmarcoreferencial,
el prototipo desarrollado permite tener laboratorios de tipo 1, 2, 3 y 4 a la vez, con la
misma filosof´ıa de disen˜o. Basta con ajustar el hardware para la comunicacio´n y el
software para el procesamiento y tratamiento de los datos. Es completamente posible
simular sistemas usando la Raspberry Pi, manteniendo el protocolo de comunicacio´n
de ±10 V e implementando el sistema de control en un PLC, un microcontrolador,
en Matlab ®, LabVIEW ® o cualquier otro sistema software destinado al estudio de
los sistemas de control. De esta manera, se podr´ıan emular sistemas con dina´micas
relativamentelentas.
El prototipo desarrollado permite ampliar los tiempos en los que esta´ en uso el
laboratorio de automa´tica de la Universidad del Valle, ya que es replicable para todos
los servomecanismos y escalable al laboratorio de procesos. De hecho, disen˜ando el
sistema de adquisicio´n necesario y conecta´ndolo a la Raspberry Pi, es posible tener
cualquier sistema de forma remota. La red que se ha implementado en el laboratorio
de automa´tica permite que el laboratorio este´ en funcionamiento las 24 horas del d´ıa,
los7d´ıasdelasemana;inclusocuandolaUniversidadnoeste´ abiertaalpu´blico.
5.2. Trabajos futuros
Se recomienda cambiar el ADC y el DAC del prototipo por versiones que tengan
mayores prestaciones, como se vio en el apartado de ADC y DAC seleccionados, una
vez cese la crisis de semiconductores que estuvo presente durante la realizacio´n de
estetrabajodegrado.Conloanterior,sepodr´ıanincrementarloscanalesdeentraday
salidapararealizarexperimentacio´nensistemasdecontrolMIMO.Sesugiererealizar
undisen˜oconunaRaspberryPiensuversio´nComputerModule,conelfindetenerun
desarrolloconsiderablementema´scompacto.
Agregar a la tarjeta de interfaz un microcontrolador que funcione como datalogger,
yqueseadebajoconsumo(lowpowerconsumption).As´ı,sepodr´ıausaresteperife´rico
WilsonDanielMachadoToro Pag.51

CAPI´TULO5. CONCLUSIONESYTRABAJOSFUTUROS
comoundispositivodeadquisicio´ndedatosindependiente,quefuncioneconbater´ıas,
para monitorizar smart grids, deteccio´n de fallas en sistemas aislados y/o plantas con
protocolos de comunicacio´n definidos. Este sistema puede conectarse a la red del
laboratorio de automa´tica de la EIEE de la Universidad del Valle y crear un sistema
IoT,disen˜andolosmo´dulosdeinterfazquehaganfalta.
Si se desea expandir la red disen˜ada en el laboratorio de automa´tica, es posible a
trave´s de la VPN que proporciona el firewall Sophos. As´ı, se podr´ıa extender la red
de laboratorios en las sedes regionales de la Universidad del Valle para compartir
recursos, plantas o procesos. Adema´s, como menciona la conferencia [5], se puede
implementarlaVPNWireGuardparacompararsudesempen˜oconrespectoalSophos.
De esta manera, se tendr´ıa tambie´n un acceso remoto usando herramientas de co´digo
abiertoydelibredistribucio´n,liberandolanecesidaddelalicenciadelfirewallSophos.
Finalmente,seproponerealizarmaquetasportablesparaexperimentacio´nensistemas
de control que puedan ser sacadas de la Universidad, usando como controlador el
prototipo propuesto en este trabajo de grado. De esta manera, se garantiza que el
estudiante pueda llevarse la planta o proceso para su hogar, tenga la experiencia
vivencialconlaplantaynodependadeloshorariosdeloslaboratorios,desuconexio´n
ainternetosilaUniversidadseencuentraabierta.
WilsonDanielMachadoToro Pag.52

Referencias
[1] O. M. de la Salud. (2020) Brote de enfermedad por coronavirus (covid-19). [Online].
Available:https://www.who.int/es/emergencies/diseases/novel-coronavirus-2019
[2] I. de Salud Global de Barcelona. (2021) El nuevo coronavirus: algunas respuestas y
muchaspreguntas.[Online].Available:https://www.isglobal.org/coronavirus
[3] M. de Educacio´n de Colombia. (2020) Comunicado del ministerio de educacio´n, el
sistemauniversitarioestatal-sue,laasociacio´ncolombianadeuniversidades-ascun,yla
reddeinstitucioneste´cnicas,tecnolo´gicasyuniversitarias-redttusobrelacontingencia
generada por el covid-19. [Online]. Available: https://www.mineducacion.gov.co/
1759/w3-article-393856.html? noredirect=1
[4] W. Hu, G.-P. Liu, D. Rees, and Y. Qiao, “Design and implementation of web-based
control laboratory for test rigs in geographically diverse locations,” IEEE Transactions
onIndustrialElectronics,vol.55,no.6,pp.2343–2354,2008.
[5] G. M. S.-J. Kossingou, B. M. De´gboe´, S. Ouya, and G. Mendy, “Mutualisation of
ict laboratory resources between west and central african universities in post-crisis
situations: the case of senegal and the central african republic,” in 2020 Sixth
InternationalConferenceone-Learning(econf),2020,pp.1–5.
[6] I.S.OmarMar-CornelioandJ.Gonza´les-Gul´ın,“Sistemadelaboratoriosremotospara
lapra´cticadeingenier´ıadecontrol,”in2019RevistaCient´ıfica,vol.36,no.3,2019,pp.
356–366.
[7] A. M. Escobar Blanco, “Implementacio´n de una plataforma de procesamiento
distribuido para emulacio´n de procesos en ingenier´ıa,” in 2007 Trabajo de grado
presentado para optar el t´ıtulo de Magister en Ingenier´ıa con e´nfasis en Electro´nica.
UniversidaddelValle,2007,pp.5–12.
[8] C.A.DelgadoSaavedra,“Disen˜oyconstruccio´ndeunprototipodelaboratorioremoto
y virtual para la educacio´n en fundamentos de control usando herramientas de libre
distribucio´n,” in 2010 Trabajo de grado presentado para optar el t´ıtulo de Ingeniero
Electro´nico.UniversidaddelValle,2010,pp.5–15.
[9] K. N. Triana Ortiz, D. C. Herrera Mun˜oz, and W. N. Mesa Mendoza, “Importancia de
los laboratorios remotos y virtuales en la educacio´n superior,” Documentos de Trabajo
53

REFERENCIAS
ECBTI, vol. 1, no. 1, ago. 2020. [Online]. Available: https://hemeroteca.unad.edu.co/
index.php/wpecbti/article/view/3976
[10] L. de la Torre, R. Heradio, C. A. Jara, J. Sanchez, S. Dormido, F. Torres, and F. A.
Candelas, “Providing collaborative support to virtual and remote laboratories,” IEEE
TransactionsonLearningTechnologies,vol.6,no.4,pp.312–323,2013.
[11] O.MarCornelio,J.Gonza´lez,andI.Santana,“Sistemadelaboratoriosremotoparalas
pra´cticasdecontroldelacarreradeingenier´ıaenautoma´tica,”vol.15,pp.139–157,05
2021.
[12] N.W.A.Q.L.A.X.C.A.G.S.A.H.P.(Author),DevelopmentofaRemoteLaboratoryfor
EngineeringEducation,1sted. CRCPress,2020.
[13] R.Beuran,IntroductiontoNetworkEmulation. PanStanford,2013.
[14] S. E. of Philosophy. (2017) The church-turing thesis. [Online]. Available: https:
//plato.stanford.edu/entries/church-turing/
[15] K. Schwaber, Agile Project Management with Scrum, ser. Developer Best Practices.
Pearson Education, 2004. [Online]. Available: https://books.google.com.co/books?id=
6pZCAwAAQBAJ
[16] N.Instruments.(2016,Noviembre)Userguideandspecifications:Nimydaq.[Online].
Available:https://mil.ufl.edu/3111/docs/myDAQ/myDAQ user guide and specs.pdf
[17] R.Haider,WebAPIDevelopmentwithPython:ABeginner’sGuideusingFlaskandFastAPI,
2021.
[18] C. Mozilla. (2022) Websockets - referencia de la api web. [Online]. Available:
https://developer.mozilla.org/es/docs/Web/API/WebSockets API
[19] Texas Instruments. (2021, Diciembre) Tl084 datasheet. [Online]. Available: https:
//www.ti.com/lit/ds/symlink/tl082.pdf
[20] Texas Instruments. (2015, Enero) Lm324 datasheet. [Online]. Available: https:
//www.ti.com/lit/ds/snosc16d/snosc16d.pdf
[21] Texas Instruments. (2018, Junio) Iso124p datasheet. [Online]. Available: https:
//www.ti.com/lit/ds/symlink/iso124.pdf
[22] Songle. Sra-05vdc-cl datasheet. [Online]. Available: https://www.snapeda.com/parts/
SRA-05VDC-CL/Songle%20Relay/datasheet/
[23] I. Meta Platforms. (2022) React - una biblioteca de javascript para construir interfaces
deusuario.[Online].Available:https://es.reactjs.org
[24] N.Khare,DockerCookbook. PacktPublishing,2015.
[25] Logitech. (2021) C920e datasheet. [Online]. Available: https://www.logitech.com/
content/dam/logitech/en au/video-collaboration/pdf/c920e-datasheet.pdf
WilsonDanielMachadoToro Pag.54

REFERENCIAS
[26] P. Projects. (2010) Flask web development, one drop at time. [Online]. Available:
https://flask.palletsprojects.com/en/2.1.x/
[27] Scipy.(2010)Scipy.[Online].Available:https://scipy.org
[28] K.Ogata,Discrete-TimeControlSystems,2nded. InternationalEdition,2009,vol.1.
[29] S. C. Yadav and S. Kumar, An Introduction to Client Server Computing. New Age
InternationalPvtLtdPublishers,2009.
[30] Sophos. (2020) Sophos sg series appliances brna. [Online].
Available: https://www.sophos.com/es-es/medialibrary/pdfs/factsheets/
sophos-sg-series-appliances-brna.pdf
[31] Julio Urbano, Andre´s Holgu´ın, David Chiza, Edinson Franco, Jose´ Ram´ırez, Esteban
Rosero, “Herramientas para la experimentaciO´n remota-virtual-local de sistemas de
controlentiemposdepandemia,”vol.UniversidaddelValle,pp.2–6,092021.
WilsonDanielMachadoToro Pag.55

Anexos
56

Anexo A
Plataforma Experimental Remota en
Ingenierı´a (PERI)
“Sen˜or,conce´demeserenidadparaaceptar
todoaquelloquenopuedocambiar;
fortaleza,paracambiarloquesoycapazdecambiar;
ysabidur´ıa,paraentenderladiferencia.”
-ReinholdNiebuhr(PlegariaaLaSerenidad).
A.1. Descripcio´n
La Plataforma de Procesamiento Distribuido para Emulacio´n de Procesos en
Ingenier´ıa (PERI), fue desarrollada a trave´s de dos proyectos de investigacio´n financiados
porColciencias.EnlafiguraA.1aparecelaarquitecturainicialdefinidaenelan˜o2007para
laplataformaPERI.
La plataforma se implemento´ con el fin de emular sistemas f´ısicos dina´micos de
manera distribuida. Esta´ conformada por un servidor maestro y 4 servidores de aplicacio´n
corriendo bajo un sistema operativo Linux con modificaciones en el Kernel que hacen
posible la ejecucio´n tareas de tiempo real, permitiendo al usuario simular sistemas en
tiempo real de manera distribuida o no segu´n lo requiera, interactuando con bloques de
“hardware”y“software”quepuedenserimplementadosenunprogramadeprocesamiento
matema´ticoconmanejodebloquescomoScilab/ScicosoMatlab/Simulink.
Para la emulacio´n tiempo real, se dispone de tarjetas de adquisicio´n de datos que
permiten interactuar con el medio f´ısico y hacer implementaciones “Hardware-in-the-Loop”
(HIL). Adema´s de permitir emulacio´n, la plataforma contiene herramientas para ana´lisis y
disen˜odeSistemasdeControl(enrepresentacio´ncomofuncio´ndetransferencia,enespacio
de estados, en tiempo continu´o y tiempo discreto), una herramienta espec´ıfica para ana´lisis
y disen˜o de sistemas de control inteligentes, una herramienta para procesamiento digital
de sen˜ales, herramientas de simulacio´n, herramientas lu´dicas animadas, herramientas para
57

ANEXOA. PLATAFORMAEXPERIMENTALREMOTAENINGENIERI´A(PERI)
Figura A.1: Diagrama esquema´tico de la entrada de las fuentes de alimentacio´n para la tarjeta de interfaz del prototipo
desarrollado.Fuente:eieela.univalle.edu.co.
ana´lisis,ajusteydeteccio´ndefallasusandouncontroladorPIDenunlazot´ıpicodecontrol
industrialSISOyherramientasparaexperimentacio´nremota.
A.2. Mejoras implementadas
Serealizo´ untrabajosobrelaarquitecturaimplementadaenPERI.Laintencio´ndeeste
trabajo realizado en el an˜o 2021, fue poner a disposicio´n de la comunidad universitaria los
equipospararealizarexperimentacio´nensistemasdecontrol.Comolosequiposusadospara
laspra´cticasnoesta´npensadosparaserusadosdeformaremota,seplanteo´ reestructurarla
arquitecturainicialdePERI(figuraA.1)porlaarquitecturaqueapareceenlafiguraA.2.
Como se puede observar, no solo se ha tenido en cuenta utilizar las herramientas ya
existentes en el Laboratorio de Automa´tica, sino que adema´s se han an˜adido Raspberry Pi
(RBPi) para simular sistemas dina´micos. El objetivo de esta implementacio´n es contar con
plantas discretizadas corriendo en las RBPi y, mediante algoritmos que calculan la salida
de un sistema dina´mico hasta de tercer orden dependiendo de su entrada, enviar los datos
usando el protocolo TCP/IP para que el estudiante pueda implementar un controlador
usandoMatlab®ensucomputadorpersonal.
En el desarrollo realizado, se tuvo en cuenta que los recursos este´n disponibles en
todo momento (durante las clases de laboratorio y para realizar pra´cticas libres), as´ı como
la optimizacio´n de los tiempos en que el laboratorio esta´ en desuso. Para la gestio´n de la
plataforma, se implemento´ un control de acceso v´ıa web. En e´l, el estudiante puede iniciar
sesio´n,visualizarlosrecursosdisponibles,realizarlareservadelosmismosyusarlosdurante
el tiempo de su reserva. A continuacio´n, se describe la interfaz gra´fica, el control de acceso,
WilsonDanielMachadoToro Pag.58

ANEXOA. PLATAFORMAEXPERIMENTALREMOTAENINGENIERI´A(PERI)
laprimeraversio´ndeloslaboratoriosremotosyelsistemadesimulacio´nenlasRBPi.
FiguraA.2:Nuevaarquitecturaparapermitirrealizarpra´cticasensistemasdecontrolSISOusandolaPlataformaExperimental
RemotaenIngenier´ıa.Fuente:propia.
A.2.1. Interfazgra´fica
Lainterfazgra´ficaparaquelosusuariosaccedansecreo´ usandoelmotorWorpress.Esta
herramienta permite que el administrador del sistema pueda crear, eliminar y actualizar el
contenido de la interfaz fa´cilmente. Los usuarios acceden al sistema mediante la direccio´n
web eieela.univalle.edu.co. En la figura A.3 se puede ver la pa´gina de inicio de la interfaz
gra´ficadesarrolladaparaelaccesoalaplataforma.
En la figura A.4, se puede ver el login para que los usuarios accedan a los recursos
queesta´ndisponibleseneldesarrollo.Paraconcluirconlainterfazgra´fica,enlafiguraA.5,
aparecelavistadelosrecursosdisponiblesenlaplataforma.
WilsonDanielMachadoToro Pag.59

ANEXOA. PLATAFORMAEXPERIMENTALREMOTAENINGENIERI´A(PERI)
FiguraA.3:Pa´ginadeiniciodelainterfazgra´ficadesarrolladaparaelaccesoalaplataforma.Fuente:propia.
FiguraA.4:Pa´ginadelogindelainterfazgra´ficadesarrolladaparaelaccesoalaplataforma.Fuente:propia.
WilsonDanielMachadoToro Pag.60

ANEXOA. PLATAFORMAEXPERIMENTALREMOTAENINGENIERI´A(PERI)
FiguraA.5:Pa´ginadeherramientasdelainterfazgra´ficadesarrolladaparaelaccesoalaplataforma.Fuente:propia.
A.2.2. Controldeacceso
Conelfindegarantizarquelaplataformaesaccedidau´nicamentepormiembrosdela
comunidaduniversitariadelaUniversidaddelValle,sesolicitaqueingreseconsucuentade
correo institucional (@correounivalle). De esta manera, la plataforma puede ser explorada
porcualquierpersonaquepertenezcaalaUniversidad.Noobstante,elaccesoalosrecursos
requieredeunaautenticacio´nadicional.
Entonces, el aplicativo cuenta con un sistema de reservas para que u´nicamente
los estudiantes matriculados en los cursos de Fundamentos de control de sistemas lineales
y Ana´lisis y compensacio´n de sistemas lineales puedan hacer reservas. Las reservas de los
equipos pueden realizarse por un ma´ximo de tres horas y hasta dos veces por grupo al d´ıa.
Enlabasededatosserelacionanlosestudiantesyelgrupoalquepertenecen.
En la figura A.6 aparece el diagrama de flujo que explica co´mo es el proceso para
permitirlasaccionesdeaccesoyreservaderecursosdentrodelaplataforma.
WilsonDanielMachadoToro Pag.61

ANEXOA. PLATAFORMAEXPERIMENTALREMOTAENINGENIERI´A(PERI)
FiguraA.6:Diagramadeflujoqueexplicaco´moeselprocesoparapermitirlasaccionesdeaccesoyreservaderecursosdentro
delaplataforma.Fuente:propia.
A.2.3. Primer prototipo para experimentacio´n remota en sistemas de control
SISO
El primer prototipo desarrollado en esta actualizacio´n de PERI fue un sistema de
acceso mediante escritorio remoto a los equipos de co´mputo del laboratorio de automa´tica.
Los equipos poseen una tarjeta de adquisicio´n de datos NI MyDAQ (figura 3.3), de esta
manera es posible que usando el software de LabVIEW ® (o bien, Matlab ®), se pueda
obtenerlosdatosprovenientesdeunservomecanismo(figura3.1)ounprocesoyas´ıllevara
caboexperimentacio´nensistemasdecontrolSISO.Elescritorioremotoselograatrave´sdel
protocolo VNC con el fin de permitir la conexio´n de mu´ltiples usuarios al mismo equipo y
as´ıpoderrealizarpra´cticasgrupales.
Cuando los estudiantes matriculados en los cursos de control realizan una reserva,
pueden acceder a los equipos de co´mputo a trave´s del sistema de gestio´n descrito en la
seccio´n anterior. De esta manera, el acceso al escritorio remoto se realiza a trave´s de un
WilsonDanielMachadoToro Pag.62

ANEXOA. PLATAFORMAEXPERIMENTALREMOTAENINGENIERI´A(PERI)
navegador web en todo momento; es decir, no es necesario que el estudiante instale un
programaespec´ıficooposeaenormesrecursos(u´nicamenteesnecesariotenerundispositivo
conaccesoainternetyquelaconexio´nseaestable).Adema´s,puedeingresardesdecualquier
dispositivo(computador,laptop,tele´fonomo´vil,tablet,etc)ylugar.
A.2.4. Sistemadesimulacio´nenRaspberryPi
Elu´ltimorecursoprincipalan˜adidoenlasmejorasalaplataformaconsisteentarjetas
RBPi ubicadas en el Laboratorio de Automa´tica la Universidad del Valle (figura A.2)
[31]. Estas tarjetas esta´n conectadas a la red del laboratorio y son accedidas a trave´s de
escritorio remoto, mediante el protocolo VNC (de la misma forma que el prototipo descrito
anteriormente). En las RBPi existe un servicio de simulacio´n de sistemas dina´micos para
tener diversidad de plantas a controlar. La intencio´n es que los estudiantes realicen el
controldesdeMatlab®ylaplanta(enlaRBPi)recibalosdatosycalculelasalidadeacuerdo
conloqueseimpoga.
Adicionalmente, es posible usar la versio´n online de Matlab ®. De esta manera,
tampoco se hace necesario que los estudiantes tengan un equipo de recursos considerables
para ejecutar el software. Basta con que los estudiantes ingresen a la versio´n online,
configuren los bloques de Simulink ® e inicien su experimentacio´n. Cabe mencionar que
elintercambiodelosdatossonseguros,dadoquelainformacio´nu´nicamentecorrespondeal
experimento.EnlafiguraA.7semuestraeldiagramadebloquesdelrecursodescritoenesta
seccio´n.
FiguraA.7:PlataformaderecursosremotosPERI,UniversidaddelValle.Fuente:[31].
WilsonDanielMachadoToro Pag.63

Anexo B
Disen˜o electro´nico del prototipo
“Acertarenelblancosepuedeescoger,peronosepuededesear.”
-Cicero´n.
B.1. Circuito electro´nico de la tarjeta de interfaz
En la figura B.1, se puede ver el diagrama esquema´tico para la entrada de las fuente
de tensio´n que alimentan la tarjeta de interfaz. El diagrama esquema´tico de los circuitos
para las entradas y salidas digitales, aparece en la figura B.2. El diagrama esquema´tico del
circuitodeadecuacio´ndetensio´napareceenlafiguraB.3.Finalmente,latarjetadeinterfaz
desarrolladaapareceenlafiguraB.4.
Los colores resaltados en la figura B.4 hacen referencia a las conexiones dispuestas en
latarjetadeinterfaz.Estasson:
Naranja (de arriba hacia abajo): entrada para alimentacio´n de +5 V, +3.3 V, +12 V,
DGNDy-12V.Todasesta´stensionesesta´nreferenciadasaDGND.
Verde,comunicacio´nSPIconelADC(dearribahaciaabajo): DGND (para conectar
unificarlatierradelaRaspberryPiconDGND),CS(Chipselect),DataIn(MOSI),Data
Out(MISO)ySCLK(reloj).
Marro´n, comunicacio´n I2C con el DAC (de arriba hacia abajo): SCL (reloj) y SDA
(Data).
Blanco: conexio´n entre la Raspberry Pi y las salidas digitales (de arriba hacia abajo):
DIN 0,DIN 1,DIN 2.
Azul: borneras para conexio´n de pulsadores o switches con el fin de accionar las
entradasdigitales(deizquierdaaderecha):DIN 0,DIN 1,DIN 2.
Rojo:borneraparalasalidaanalo´gicadelcontrolador(deizquierdaaderecha):OUT+,
AGND.
64

ANEXOB. DISEN˜OELECTRO´NICODELPROTOTIPO
Rosa: bornera para la entrada de alimentacio´n dual de ±15 V provenientes del
servomecanismo(deizquierdaaderecha):-15V,AGND,+15V.
Negro: bornera para la entrada analo´gica del controlador (de izquierda a derecha):
IN+,AGND.
Gris: conexio´n entre la Raspberry Pi y las salidas digitales (de arriba hacia abajo):
EN RELAY2,EN RELAY1,EN RELAY0.
Amarillo: relevadores para las salidas digitales (de izquierda a derecha): RELAY 0,
RELAY 1,RELAY 2.
Figura B.1: Diagrama esquema´tico de la entrada de las fuentes de alimentacio´n para la tarjeta de interfaz del prototipo
desarrollado.Fuente:propia.
WilsonDanielMachadoToro Pag.65

ANEXOB. DISEN˜OELECTRO´NICODELPROTOTIPO
FiguraB.2:Diagramaesquema´ticodelasentradasysalidasdigitalesparalatarjetadeinterfazdelprototipodesarrollado.
Fuente:propia.
FiguraB.3:Diagramaesquema´ticodeloscircuitosdeadecuacio´ndesen˜alparalatarjetadeinterfazdelprototipodesarrollado.
Fuente:propia.
WilsonDanielMachadoToro Pag.66

ANEXOB. DISEN˜OELECTRO´NICODELPROTOTIPO
FiguraB.4:Tarjetadeinterfazrealizada.Fuente:propia.
WilsonDanielMachadoToro Pag.67

ANEXOB. DISEN˜OELECTRO´NICODELPROTOTIPO
B.2. Repositorio de la tarjeta de interfaz
En el repositorio Tarjetadeinterfaz1 el lector encontrara´ los archivos fuente del
desarrollo de la tarjeta de interfaz. Cabe mencionar que la herramienta usada fue Autodesk
Eagle9.6.2Eduaction.
1https://github.com/WilsonMachado/remote-labs-interface-board
WilsonDanielMachadoToro Pag.68

Anexo C
Despliegue de la HMI para realizar la
experimentacio´n
“Mesientosatisfechoporque,sinimportar
elresultadofinal,estoyhaciendo
todoloquepuedo.”
-MassimoPigliucci(Co´moserunestoico).
C.1. Despliegue de la aplicacio´n
Existendistintasformasdedesplegarunaaplicacio´ndesoftwareenproduccio´n,dentro
delasma´scomunesesta´n:
1. Instalarlaaplicacio´njuntoconsusdependenciasdirectamenteenunservidor.
2. Instalarlaaplicacio´njuntoconsusdependenciasenunamaquinavirtual.
3. Instalarlaaplicacio´njuntoconsusdependenciasenuncontenedor.
La primera opcio´n requiere que se tenga un hardware (el servidor), que cuente con
su sistema operativo y all´ı instalar todas las dependencias. El problema de esta solucio´n
aparece cuando existen otras aplicaciones (o servicios) ejecuta´ndose en el servidor y se
necesita que la nueva aplicacio´n (o servicio) sea independiente de las otras. La u´nica
maneradelograrlocompletamenteser´ıaadquiriendounnuevoequiposervidor.
La opcio´n anterior es costosa y poco viable. Como solucio´n a esto, aparecen las
ma´quinas virtuales (segunda opcio´n). La arquitectura ser´ıa similar a la que se menciono´
anteriormente,conladiferenciadequeahorasenecesitaunhipervisorparaasignarrecursos
a las ma´quinas virtuales. Es decir, el hipervisor actuar´ıa de intermediario, ya que las
ma´quinas virtual necesitan recursos dedicado para funcionar: espacio en memoria, nu´cleos
de procesador, entre otros. Ahora, en cada ma´quina virtual se pueden instalar sistemas
operativosdiferentes,dondecadaunopuedeversolamentesuinformacio´n.Deestamanera,
69

ANEXOC. DESPLIEGUEDELAHMIPARAREALIZARLAEXPERIMENTACIO´N
si en cada una de las ma´quinas virtuales se instala una aplicacio´n diferente, se lograr´ıa
independizarcadauna.
No obstante, aunque la opcio´n anterior resuelve el problema de tener cada aplicacio´n
por separado, cada ma´quina virtual necesita un sistema operativo completo; que implica
uso considerable de recursos (si se necesita un gran nu´mero de ma´quinas virtuales).
En este punto entran los contenedores. Mientras el hipervisor virtualiza el hardware, los
contenedores virtualizan a nivel sistema operativo. As´ı, en lugar de instalar el hipervisor,
ahora se instala el motor de un administrador de contenedores. Para el caso de este trabajo
de grado fue Docker. Los contenedores son ma´s ligeros y ma´s pequen˜os, a comparacio´n de
los sistemas operativos virtualizados. Lo anterior implica que ahora es posible tener gran
cantidaddecontenedoresparalasdiferentesaplicaciones,completamenteindependientesy
ejecuta´ndosesobreelmismosistemaoperativo(esdecir,enunmismoservidor).
Larazo´nporlaqueloscontenedoressonma´seficientesquelasma´quinasvirtuales,es
debidoaquetodosellos“reutilizan”elkerneldelsistemaoperativosobreelqueseejecutan.
El kernel es el encargado de administrar los recursos, controladores y procesos que atiende
el hardware (equipo servidor). Una ma´quina virtual usa un sistema operativo completo,
incluyendo el kernel; los contenedores solo an˜aden las dependencias y caracter´ısticas que
necesitanparaejecutarlaaplicacio´n.
As´ı,ladecisio´nparaeldesplieguedelaaplicacio´nfueDocker.EnlafiguraC.1aparece
undiagramadecomparacio´nqueejemplificaelusodema´quinasvirtualesyelusodelmotor
decontenedoresDocker.
FiguraC.1:Diagramadecomparacio´nqueejemplificaelusodema´quinasvirtualesyelusodelmotordecontenedoresDocker.
Fuente:GeekFlare
WilsonDanielMachadoToro Pag.70

ANEXOC. DESPLIEGUEDELAHMIPARAREALIZARLAEXPERIMENTACIO´N
C.2. Repositorio del desarrollo software
El repositorio en el que se encuentra el desarrollo software, se ha dividido en dos
partes: Interfazgra´fica(HMI)1 y Co´digoparaelcontroladorprincipal2. Aqu´ı, el lector
encontrara´ elco´digofuentedeldesarrollodeestetrabajodegrado.
1https://github.com/WilsonMachado/remote-labs-dashboard
2https://github.com/WilsonMachado/remote-labs
WilsonDanielMachadoToro Pag.71