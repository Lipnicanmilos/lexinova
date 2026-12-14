"""Španielske slová do balíčkov (services/packs.py).

Riadok = španielsky | slovensky | veta. Témy majú rovnaké kľúče ako anglické,
slová sú však vybrané pre španielčinu zo Španielska (coche, móvil, ordenador).

Podstatné meno má vždy člen. Vo vete stojí slovo v tvare z prvého stĺpca (člen sa
meniť smie), aby sa z nej dala spraviť úloha na dopĺňanie; stráži to test.
"""

_TEXT = {
    "cestovanie-a-letisko": """
la salida | odlet | La salida es a las diez.
la llegada | prílet | La llegada está prevista para las seis.
la tarjeta de embarque | palubný lístok | Aquí tiene su tarjeta de embarque.
la puerta de embarque | brána (nástupná) | Nuestra puerta de embarque es la B12.
la facturación | odbavenie (batožiny) | La facturación cierra en una hora.
el equipaje | batožina | Mi equipaje no ha llegado.
el equipaje de mano | príručná batožina | El equipaje de mano no puede pesar más de diez kilos.
el retraso | meškanie | El vuelo tiene dos horas de retraso.
embarcar | nastúpiť do lietadla | Ya podemos embarcar.
el asiento de pasillo | sedadlo pri uličke | Tengo las piernas largas, prefiero un asiento de pasillo.
el asiento de ventanilla | sedadlo pri okne | Desde el asiento de ventanilla se ven las montañas.
la aduana | colnica | Nos pararon en la aduana.
el control de pasaportes | pasová kontrola | Hay mucha cola en el control de pasaportes.
el vuelo de conexión | nadväzujúci let | He perdido mi vuelo de conexión.
el vuelo de ida | let tam | El vuelo de ida dura dos horas.
el vuelo de vuelta | spiatočný let | Nuestro vuelo de vuelta es el domingo.
aterrizar | pristáť | Vamos a aterrizar en diez minutos.
despegar | vzlietnuť | El avión está a punto de despegar.
el control de seguridad | bezpečnostná kontrola | El control de seguridad fue rápido.
la recogida de equipajes | výdaj batožiny | ¿Dónde está la recogida de equipajes?
""",
    "v-hoteli": """
la recepción | recepcia | La recepción está abierta las 24 horas.
registrarse | prihlásiť sa (v hoteli) | Hay que registrarse en la recepción.
dejar la habitación | odhlásiť sa (z izby) | Tenemos que dejar la habitación antes de las once.
la habitación individual | jednolôžková izba | Necesito una habitación individual para dos noches.
la habitación doble | dvojlôžková izba | La habitación doble tiene balcón.
el baño | kúpeľňa | ¿La habitación tiene baño propio?
libre | voľný | ¿Tienen alguna habitación libre?
completo | úplne obsadený | Lo siento, el hotel está completo.
el desayuno | raňajky | El desayuno está incluido.
la llamada despertador | budenie telefónom | Quisiera una llamada despertador a las seis.
el servicio de habitaciones | izbová služba | El servicio de habitaciones funciona hasta medianoche.
la limpieza | upratovanie | La limpieza se hace por la mañana.
la tarjeta | karta (kľúč) | La tarjeta no abre la puerta.
el ascensor | výťah | El ascensor está a la izquierda.
la planta baja | prízemie | El restaurante está en la planta baja.
el depósito | záloha | Hay que pagar un depósito de cien euros.
prolongar | predĺžiť (pobyt) | Queremos prolongar la estancia.
la queja | sťažnosť | Tengo una queja.
el aire acondicionado | klimatizácia | El aire acondicionado hace mucho ruido.
la consigna | úschovňa batožiny | ¿Puedo dejar la maleta en la consigna?
""",
    "v-restauracii": """
el entrante | predjedlo | De entrante quiero una ensalada.
el plato principal | hlavné jedlo | ¿Qué plato principal nos recomienda?
el postre | dezert | De postre hay helado.
la carta | jedálny lístok | ¿Nos trae la carta, por favor?
el camarero | čašník | El camarero trae las bebidas.
pedir | objednať si | ¿Ya saben qué van a pedir?
la cuenta | účet | La cuenta, por favor.
la propina | sprepitné | Hemos dejado dos euros de propina.
la reserva | rezervácia | Tengo una reserva para las nueve.
la mesa | stôl | Queríamos una mesa para dos.
tener hambre | byť hladný | No puedes tener hambre, acabas de comer.
la guarnición | príloha | De guarnición hay arroz.
poco hecho | krvavý (steak) | Me gusta el filete poco hecho.
muy hecho | prepečený | Prefiero el filete muy hecho.
vegetariano | vegetariánsky | ¿Tienen algún plato vegetariano?
alérgico | alergický | Soy alérgico a los frutos secos.
para llevar | so sebou | Un café para llevar, por favor.
pagar por separado | platiť každý zvlášť | ¿Podemos pagar por separado?
los cubiertos | príbor | Faltan los cubiertos.
la bebida | nápoj | ¿Qué bebida quieren?
""",
    "v-meste-a-doprava": """
el metro | metro | El metro pasa cada cinco minutos.
el tranvía | električka | El tranvía para delante del museo.
la parada | zastávka | La parada está a la vuelta de la esquina.
el billete sencillo | jednosmerný lístok | Un billete sencillo, por favor.
el abono | predplatný lístok | El abono mensual sale más barato.
el andén | nástupište | El tren ya está en el andén.
hacer transbordo | prestúpiť | Hay que hacer transbordo en Sol.
el cruce | križovatka | En el cruce, gire a la derecha.
el semáforo | semafor | El semáforo está en rojo.
el paso de peatones | priechod pre chodcov | Cruza siempre por el paso de peatones.
la rotonda | kruhový objazd | En la rotonda, tome la segunda salida.
todo recto | stále rovno | Siga todo recto hasta la plaza.
bajarse | vystúpiť | Hay que bajarse por la puerta de atrás.
el atasco | dopravná zápcha | Hay un atasco por el accidente.
el aparcamiento | parkovisko | El aparcamiento está lleno.
la tarifa | cestovné | La tarifa ha subido este año.
el horario | cestovný poriadok | El horario está colgado en la estación.
puntual | načas (presný) | Hoy el autobús ha sido puntual.
""",
    "nakupovanie": """
la dependienta | predavačka | Pregunte a la dependienta.
el probador | skúšobná kabínka | ¿Dónde está el probador?
probarse | vyskúšať si (oblečenie) | Aquí puede probarse la chaqueta.
la talla | veľkosť (oblečenia) | ¿Lo tienen en mi talla?
quedar bien | pristať (sedieť) | Ese color te va a quedar bien.
el tique | pokladničný blok | ¿Necesita el tique?
el descuento | zľava | Las chaquetas tienen un veinte por ciento de descuento.
las rebajas | výpredaj | En las rebajas todo es más barato.
la ganga | výhodná kúpa | Este bolso fue una ganga.
permitirse | dovoliť si (finančne) | No todos pueden permitirse un coche nuevo.
el efectivo | hotovosť | No llevo efectivo.
pagar con tarjeta | platiť kartou | ¿Puedo pagar con tarjeta?
el cambio | výdavok (drobné) | Aquí tiene el cambio.
la caja | pokladňa | Hay mucha cola en la caja.
el carrito | nákupný vozík | Necesito una moneda para el carrito.
la devolución | vrátenie (tovaru, peňazí) | Quiero hacer una devolución.
cambiar | vymeniť (tovar) | ¿Puedo cambiar esta camisa?
roto | pokazený, rozbitý | El aparato está roto.
agotado | vypredaný | Lo siento, este modelo está agotado.
la fecha de caducidad | dátum spotreby | Mira la fecha de caducidad.
""",
    "jedlo-a-potraviny": """
la verdura | zelenina | Come más verdura.
la fruta | ovocie | En verano la fruta es más barata.
la carne | mäso | No como carne.
el pollo | kura (mäso) | El pollo con arroz está listo.
los lácteos | mliečne výrobky | No puede tomar lácteos.
el pan | chlieb | El pan todavía está caliente.
la harina | múka | Para la masa necesitamos harina.
la patata | zemiak | La patata todavía está dura.
las judías | fazuľa | Las judías tienen que cocer mucho tiempo.
la col | kapusta | Con la col se puede hacer sopa.
el pepino | uhorka | Pon el pepino en la ensalada.
las uvas | hrozno | Las uvas están muy dulces.
cocinar | variť | Esta noche voy a cocinar pasta.
freír | smažiť | Hay que freír el pescado en aceite.
hornear | piecť (v rúre) | Vamos a hornear un pastel.
la receta | recept (kuchársky) | La receta es de mi abuela.
el ingrediente | prísada | Falta un ingrediente.
las sobras | zvyšky jedla | Mañana comemos las sobras.
rico | chutný | El arroz está muy rico.
picante | štipľavý | El curry es demasiado picante para mí.
""",
    "rodina": """
los padres | rodičia | Mis padres viven cerca.
los hermanos | súrodenci | ¿Tienes hermanos?
el pariente | príbuzný | Es un pariente lejano de mi padre.
el primo | bratranec | Mi primo estudia en Madrid.
la prima | sesternica | Mi prima se llama Eva.
el sobrino | synovec | Mi sobrino tiene cinco años.
la sobrina | neter | Su sobrina ya va al colegio.
la tía | teta | Mi tía hace la mejor tarta.
el tío | strýko | Mi tío es médico.
los abuelos | starí rodičia | El fin de semana visitamos a los abuelos.
la suegra | svokra | Mi suegra cocina muy bien.
el suegro | svokor | Su suegro ya está jubilado.
el padrastro | nevlastný otec | Mi padrastro es muy simpático.
el hijo único | jedináčik | Soy hijo único.
los gemelos | dvojčatá | Los gemelos son iguales.
casarse | oženiť sa, vydať sa | Quieren casarse en junio.
prometido | zasnúbený | Pablo está prometido desde mayo.
divorciado | rozvedený | Mi hermano está divorciado.
educar | vychovávať | No es fácil educar a los hijos.
parecerse | podobať sa | Dicen que los hermanos suelen parecerse.
""",
    "byvanie-a-domacnost": """
el piso | byt | El piso tiene tres habitaciones.
el casero | prenajímateľ | El casero vive en el mismo edificio.
el inquilino | nájomník | El nuevo inquilino llega mañana.
el alquiler | nájomné | Pagamos el alquiler a principios de mes.
la fianza | kaucia | La fianza es de dos meses.
la planta baja | prízemie | Vivimos en la planta baja.
los gastos | poplatky, výdavky | Los gastos están incluidos en el alquiler.
amueblado | zariadený (nábytkom) | El piso está amueblado.
la lavadora | práčka | La lavadora está en marcha.
la nevera | chladnička | La leche está en la nevera.
el armario | skriňa | El armario no pasa por la puerta.
el grifo | vodovodný kohútik | El grifo gotea.
fregar los platos | umývať riad | ¿A quién le toca fregar los platos?
la basura | smeti | Saca la basura, por favor.
la aspiradora | vysávač | La aspiradora hace mucho ruido.
el vecino | sused | Nuestro vecino tiene un perro.
mudarse | presťahovať sa | Quieren mudarse en otoño.
la llave | kľúč | No encuentro mi llave.
""",
    "pocasie": """
el pronóstico | predpoveď počasia | El pronóstico para mañana es bueno.
nublado | zamračené | Hoy está nublado.
soleado | slnečno | El sábado va a estar soleado.
la lluvia | dážď | La lluvia va a parar pronto.
el chubasco | prehánka | Por la tarde puede caer algún chubasco.
el chaparrón | lejak | Nos pilló un chaparrón sin paraguas.
la tormenta | búrka | La tormenta se acerca.
el relámpago | blesk | Un relámpago iluminó el cielo.
la niebla | hmla | Con la niebla no se ve nada.
la helada | mráz | La helada ha dañado las flores.
helado | ľadový (veľmi studený) | El viento está helado.
suave | mierny | Este año el invierno ha sido suave.
húmedo | vlhký | En la costa el clima es húmedo.
la brisa | vánok | En la playa hay una brisa agradable.
el vendaval | víchrica | El vendaval rompió varias ramas.
la nieve | sneh | Hay mucha nieve en las montañas.
la temperatura | teplota | La temperatura sube a treinta grados.
bajo cero | pod nulou | Esta noche estamos a cinco grados bajo cero.
la ola de calor | vlna horúčav | La ola de calor dura ya una semana.
el charco | mláka | El niño salta en el charco.
""",
    "telo": """
el hombro | rameno | Me duele el hombro.
el codo | lakeť | Me he dado un golpe en el codo.
la muñeca | zápästie | Lleva el reloj en la muñeca izquierda.
el pulgar | palec (na ruke) | Me he cortado el pulgar.
el pecho | hrudník | Tiene dolor en el pecho.
la cintura | pás (driek) | El vestido me aprieta en la cintura.
la cadera | bedro | La abuela tiene una cadera nueva.
el muslo | stehno | Después de correr me duele el muslo.
la rodilla | koleno | Se cayó y se hizo daño en la rodilla.
el tobillo | členok | Tengo el tobillo hinchado.
el talón | päta | Tengo una ampolla en el talón.
la ceja | obočie | Levantó una ceja.
la pestaña | mihalnica | Tienes una pestaña en la cara.
la mejilla | líce | Le dio un beso en la mejilla.
la barbilla | brada (časť tváre) | Tiene una cicatriz en la barbilla.
la garganta | hrdlo | Me duele la garganta.
los pulmones | pľúca | Fumar daña los pulmones.
el hígado | pečeň | El alcohol daña el hígado.
el hueso | kosť | El hueso está roto.
la piel | koža | Tengo la piel muy seca.
""",
    "u-lekara": """
la cita | objednanie (termín) | Necesito una cita con el médico.
el médico de cabecera | všeobecný lekár | Vaya primero al médico de cabecera.
el síntoma | príznak | La tos es un síntoma típico.
el dolor | bolesť | El dolor empezó de repente.
el dolor de garganta | bolesť hrdla | Desde ayer tengo dolor de garganta.
el dolor de cabeza | bolesť hlavy | Tengo un dolor de cabeza terrible.
la fiebre | horúčka | El niño tiene mucha fiebre.
la tos | kašeľ | La tos no mejora.
el sarpullido | vyrážka | El sarpullido pica mucho.
la receta | recept (na lieky) | Para este medicamento necesita una receta.
la farmacia | lekáreň | La farmacia abre hasta las ocho.
el analgésico | liek proti bolesti | Tómese un analgésico.
la dosis | dávka | La dosis está indicada en la caja.
el efecto secundario | vedľajší účinok | El cansancio es un efecto secundario frecuente.
la tarjeta sanitaria | kartička poistenca | ¿Ha traído la tarjeta sanitaria?
tener náuseas | mať nevoľnosť | Es normal tener náuseas en el barco.
torcerse | vyvrtnúť si | Es fácil torcerse el tobillo en la montaña.
hinchado | opuchnutý | Tengo el dedo hinchado.
las urgencias | pohotovosť | Tuvimos que ir a urgencias.
recuperarse | zotaviť sa | Necesita descansar para recuperarse.
""",
    "oblecenie-a-moda": """
la ropa | oblečenie | Necesito ropa nueva.
los pantalones | nohavice | Los pantalones me quedan largos.
la camisa | košeľa | Tengo que planchar la camisa.
el jersey | sveter | El jersey es de lana.
la chaqueta | bunda | Ponte la chaqueta, hace frío.
el vestido | šaty | Lleva un vestido rojo.
las zapatillas | tenisky | Mis zapatillas están sucias.
la talla | veľkosť (oblečenia) | ¿Qué talla tiene?
probarse | vyskúšať si (oblečenie) | ¿Quiere probarse el vestido?
el probador | skúšobná kabínka | El probador está ocupado.
la falda | sukňa | La falda es demasiado corta.
quedar bien | pristať (sedieť) | Los colores claros te suelen quedar bien.
estrecho | úzky, tesný | El jersey me queda muy estrecho.
ancho | voľný (široký) | El abrigo me queda ancho.
llevar | mať na sebe (nosiť) | En la oficina no hace falta llevar corbata.
cambiarse | prezliecť sa | Va a cambiarse antes de salir.
el abrigo | kabát | En invierno llevo un abrigo largo.
el cinturón | opasok | Sin cinturón se me caen los pantalones.
""",
    "cas-a-datumy": """
en punto | presne (celá hodina) | Son las ocho en punto.
y media | pol (po hodine) | Quedamos a las dos y media.
menos cuarto | trištvrte na | Son las ocho menos cuarto.
y cuarto | štvrť hodiny po | El tren sale a las nueve y cuarto.
la medianoche | polnoc | A medianoche empieza el año nuevo.
el mediodía | poludnie | Al mediodía comemos en la cantina.
el día laborable | pracovný deň | El lunes es día laborable.
el fin de semana | víkend | El fin de semana duermo hasta tarde.
pasado mañana | pozajtra | Nos vamos a Roma pasado mañana.
anteayer | predvčerom | Llegaron anteayer.
el plazo | termín (lehota) | El plazo termina el viernes.
la cita | dohodnutá schôdzka | Esta noche tengo una cita.
puntual | načas (presný) | Sé puntual, por favor.
llegar tarde | prísť neskoro | No quiero llegar tarde.
temprano | skoro (zavčasu) | Me levanto temprano todos los días.
aplazar | odložiť (na neskôr) | ¿Podemos aplazar la reunión?
durar | trvať | ¿Cuánto va a durar?
hasta ahora | doteraz | Todo ha ido bien hasta ahora.
""",
    "cislovky": """
trece | trinásť | Mi hija tiene trece años.
treinta | tridsať | El curso tiene treinta alumnos.
dieciséis | šestnásť | Solo tiene dieciséis años.
sesenta | šesťdesiat | Mi padre va a cumplir sesenta.
setenta | sedemdesiat | El abuelo tiene setenta años.
cien | sto | Cuesta cien euros.
quinientos | päťsto | El móvil cuesta quinientos euros.
mil | tisíc | En la sala había mil personas.
el millón | milión | La ciudad tiene un millón de habitantes.
primero | prvý | El primero de la lista soy yo.
segundo | druhý | El segundo libro es mejor.
tercero | tretí | Nuestro equipo ha quedado tercero.
séptimo | siedmy | El domingo es el séptimo día de la semana.
la mitad | polovica | La mitad de los invitados ya está aquí.
el cuarto | štvrtina | Queda un cuarto de la tarta.
un par | pár (niekoľko) | Me quedo solo un par de días.
la docena | tucet | Una docena de huevos, por favor.
una vez | raz | Solo he estado una vez en Sevilla.
dos veces | dvakrát | Entreno dos veces por semana.
por ciento | percento (percent) | Solo el uno por ciento votó en contra.
""",
    "farby-a-tvary": """
el color | farba | ¿De qué color es tu coche?
azul claro | svetlomodrý | Su camisa es azul claro.
verde oscuro | tmavozelený | El sofá es verde oscuro.
gris | sivý | Hoy el cielo está gris.
morado | fialový | Su jersey es morado.
marrón | hnedý | El perro es marrón.
amarillo | žltý | El limón es amarillo.
a rayas | pruhovaný | Lleva una camiseta a rayas.
de lunares | bodkovaný | Me gusta tu vestido de lunares.
liso | jednofarebný (bez vzoru) | Prefiero un jersey liso.
colorido | pestrý (farebný) | El mercado es muy colorido.
el cuadrado | štvorec | Un cuadrado tiene cuatro lados iguales.
el círculo | kruh | Los niños están sentados en círculo.
el triángulo | trojuholník | Dibuja un triángulo.
el rectángulo | obdĺžnik | La puerta es un rectángulo.
redondo | okrúhly | El espejo es redondo.
plano | plochý | El tejado es plano.
la forma | tvar | La nube tiene forma de corazón.
""",
    "pracovny-pohovor": """
el currículum | životopis | Envíenos su currículum, por favor.
la carta de presentación | motivačný list | La carta de presentación debe ser corta.
el puesto | pracovné miesto | El puesto sigue libre.
solicitar | uchádzať sa o (žiadať) | Quiero solicitar este puesto.
el candidato | uchádzač | El candidato llega a las diez.
la experiencia | skúsenosť | ¿Tiene experiencia en ventas?
las habilidades | zručnosti | Hable de sus habilidades.
el punto fuerte | silná stránka | Mi punto fuerte es la paciencia.
el punto débil | slabá stránka | ¿Cuál es su punto débil?
la formación | vzdelanie (príprava) | Tiene una buena formación técnica.
el preaviso | výpovedná lehota | El preaviso es de quince días.
el sueldo | plat | ¿Qué sueldo espera?
la entrevista | pracovný pohovor | Mañana tengo una entrevista.
a tiempo completo | na plný úväzok | Trabajo a tiempo completo.
a tiempo parcial | na čiastočný úväzok | Ella trabaja a tiempo parcial.
el período de prueba | skúšobná doba | El período de prueba dura tres meses.
ascender | povýšiť | La empresa lo quiere ascender.
el jefe | šéf | El jefe hace muchas preguntas.
trabajar en equipo | pracovať v tíme | Me gusta trabajar en equipo.
contratar | prijať (do práce) | Van a contratar a dos personas.
""",
    "praca-a-kancelaria": """
la reunión | porada | La reunión empieza a las nueve.
el plazo | termín (uzávierka) | El plazo termina hoy.
la tarea | úloha | Esta tarea es urgente.
el compañero | kolega | Mi compañero está enfermo.
el jefe | šéf | El jefe está de viaje.
el personal | personál (zamestnanci) | El personal es muy amable.
el turno | zmena (pracovná) | El turno termina a las diez.
las horas extra | nadčasy | Nos pagan las horas extra.
el día libre | voľný deň | Mañana tengo el día libre.
las vacaciones | dovolenka | En agosto tengo vacaciones.
la baja | práceneschopnosť (PN) | Está de baja desde el lunes.
la oficina | kancelária | La oficina está en la tercera planta.
contratar | prijať (do práce) | La empresa quiere contratar a diez personas.
dimitir | dať výpoveď | El director va a dimitir.
el contrato | zmluva | El contrato es de un año.
el informe | správa (report) | Tengo que terminar el informe hoy.
encargarse | mať na starosti | ¿Quién puede encargarse del proyecto?
el sueldo | plat | El sueldo llega a fin de mes.
""",
    "telefonovanie-a-emaily": """
¿Diga? | Prosím? (do telefónu) | ¿Diga? ¿Quién es?
Soy yo | To som ja (pri telefóne) | Sí, soy yo, dígame.
devolver la llamada | zavolať späť | Le voy a devolver la llamada esta tarde.
esperar | počkať | ¿Puede esperar un momento?
pasar | prepojiť (na niekoho) | Le voy a pasar con mi compañera.
el contestador | odkazová schránka | Te he dejado un mensaje en el contestador.
colgar | zavesiť (telefón) | Tengo que colgar, luego te llamo.
¿Puede repetirlo? | Môžete to zopakovať? | Perdone, no le oigo. ¿Puede repetirlo?
Se corta | Seká sa to (hovor) | No te oigo bien. Se corta todo el tiempo.
Estimados señores | Vážení páni (v liste) | Estimados señores: Les escribo por el anuncio.
el destinatario | príjemca | El destinatario no ha recibido el correo.
el asunto | predmet (e-mailu) | Escriba el tema en el asunto.
el archivo adjunto | príloha (e-mailu) | No puedo abrir el archivo adjunto.
responder | odpovedať | ¿Puede responder antes del viernes?
reenviar | preposlať | ¿Me puedes reenviar el correo?
Avísame | Daj mi vedieť | Avísame cuando termines.
Un saludo | S pozdravom | Un saludo, Ana García
Quedo a la espera de su respuesta | Teším sa na vašu odpoveď | Quedo a la espera de su respuesta. Muchas gracias.
""",
    "peniaze-a-banka": """
la cuenta | účet (v banke) | Quiero abrir una cuenta.
el efectivo | hotovosť | Aquí solo se puede pagar en efectivo.
la tarjeta | karta | Me han bloqueado la tarjeta.
sacar dinero | vybrať peniaze | ¿Dónde puedo sacar dinero?
transferir | previesť (peniaze) | Te puedo transferir el dinero hoy.
el saldo | zostatok na účte | Mi saldo es muy bajo.
la comisión | poplatok (banky) | El banco cobra una comisión.
la multa | pokuta | La multa es de cincuenta euros.
los intereses | úroky | Los intereses han subido.
el préstamo | pôžička | Hemos pedido un préstamo para el coche.
la hipoteca | hypotéka | Nos quedan veinte años de hipoteca.
los ahorros | úspory | Mis ahorros no llegan para el viaje.
permitirse | dovoliť si (finančne) | No pueden permitirse una casa.
la factura | faktúra | La factura está sin pagar.
el recibo | potvrdenka | ¿Me da un recibo, por favor?
los gastos | výdavky | Nuestros gastos son demasiado altos.
el cajero | bankomat | El cajero no funciona.
ahorrar | šetriť | Queremos ahorrar para una cocina nueva.
""",
    "pocitac-a-internet": """
la cuenta | účet (používateľský) | Tu cuenta está bloqueada.
la contraseña | heslo | He olvidado mi contraseña.
iniciar sesión | prihlásiť sa | Aquí puedes iniciar sesión.
registrarse | zaregistrovať sa | Primero hay que registrarse.
los ajustes | nastavenia | Abre los ajustes.
el archivo | súbor | El archivo es demasiado grande.
la carpeta | priečinok | La carpeta está vacía.
descargar | stiahnuť | Puedes descargar la aplicación gratis.
subir | nahrať (na internet) | Aquí puedes subir fotos.
la pantalla | obrazovka | La pantalla está negra.
la captura de pantalla | snímka obrazovky | Envíame una captura de pantalla.
el navegador | prehliadač | Abre la página en otro navegador.
el enlace | odkaz | El enlace no funciona.
actualizar | aktualizovať | Tengo que actualizar el programa.
bloquearse | zaseknúť sa (prestať reagovať) | El ordenador suele bloquearse.
guardar | uložiť | No olvides guardar los cambios.
el dispositivo | zariadenie | Apague el dispositivo.
el cargador | nabíjačka | ¿Dónde está mi cargador?
""",
    "skola": """
la asignatura | predmet | Las matemáticas son mi asignatura favorita.
el horario | rozvrh | El horario está en la puerta.
la clase | vyučovacia hodina | La primera clase empieza a las ocho.
el recreo | prestávka | En el recreo jugamos al fútbol.
los deberes | domáce úlohy | Todavía no he hecho los deberes.
el trabajo | referát (zadanie) | Tengo que entregar un trabajo sobre Goya.
la prueba | písomka (test) | La prueba dura veinte minutos.
el examen | skúška | La semana que viene tengo un examen.
aprobar | urobiť (skúšku) | Quiero aprobar el examen.
suspender | neurobiť (skúšku) | Es fácil suspender este examen.
la nota | známka | Ha sacado muy buena nota.
el boletín de notas | vysvedčenie | El viernes nos dan el boletín de notas.
el trimestre | štvrťrok (školský) | El primer trimestre ya ha terminado.
el director | riaditeľ | El director saluda a los alumnos nuevos.
el compañero de clase | spolužiak | Mi compañero de clase me ayuda.
repasar | opakovať (učivo) | Hay que repasar todo antes del examen.
los apuntes | poznámky | ¿Me dejas tus apuntes?
la asistencia | dochádzka | La asistencia es obligatoria.
la carrera | vysokoškolské štúdium | La carrera dura cuatro años.
la beca | štipendium | Le han dado una beca.
""",
    "zvierata": """
la mascota | domáci miláčik | ¿Tienes alguna mascota?
el perro | pes | El perro duerme en el jardín.
el gato | mačka | El gato bebe leche.
el cachorro | šteňa | El cachorro tiene tres meses.
el gatito | mačiatko | El gatito juega con la pelota.
el caballo | kôň | El caballo corre por el campo.
la vaca | krava | La vaca come hierba.
la oveja | ovca | La oveja tiene mucha lana.
el cerdo | prasa | El cerdo está en el barro.
la gallina | sliepka | La gallina pone un huevo al día.
el pájaro | vták | El pájaro canta por la mañana.
el pez | ryba (živá) | El pez nada en el acuario.
el ratón | myš | El ratón tiene miedo del gato.
el oso | medveď | El oso duerme en invierno.
el zorro | líška | El zorro vive en el bosque.
salvaje | divoký | Es un animal salvaje.
dar de comer | kŕmiť | ¿Puedes dar de comer al perro?
ladrar | brechať | El perro empezó a ladrar.
""",
    "priroda-a-zivotne-prostredie": """
la naturaleza | príroda | Nos gusta estar en la naturaleza.
el bosque | les | En el bosque hay mucho silencio.
la montaña | hora | La montaña tiene nieve todo el año.
el río | rieka | El río pasa por la ciudad.
el lago | jazero | En invierno el lago se congela.
el campo | vidiek, pole | Vivimos en el campo.
el clima | podnebie | El clima del sur es cálido.
el cambio climático | klimatická zmena | El cambio climático nos afecta a todos.
la contaminación | znečistenie | La contaminación del mar es un gran problema.
los residuos | odpad | Hay que separar los residuos.
reciclar | recyklovať | El vidrio se puede reciclar.
el cubo de basura | kôš na odpad | Tíralo al cubo de basura.
renovable | obnoviteľný | El sol es una fuente de energía renovable.
ahorrar energía | šetriť energiu | Tenemos que ahorrar energía.
en peligro | v ohrození | Muchas especies están en peligro.
proteger | chrániť | Debemos proteger el medio ambiente.
la sequía | sucho | La sequía dura ya tres meses.
la inundación | povodeň | La inundación dañó muchas casas.
""",
    "sport-a-fitness": """
el gimnasio | posilňovňa | Voy al gimnasio dos veces por semana.
el entrenamiento | tréning | El entrenamiento dura una hora.
entrenar | trénovať | Vamos a entrenar todos los martes.
el calentamiento | rozcvička | El calentamiento es muy importante.
estirar | naťahovať (svaly) | Después de correr hay que estirar.
el partido | zápas | El partido empieza a las seis.
el equipo | tím | Nuestro equipo es muy bueno.
el entrenador | tréner | El entrenador es exigente, pero justo.
el marcador | skóre (tabuľa) | El marcador está dos a uno.
ganar | vyhrať | Hoy tenemos que ganar.
perder | prehrať | Nadie quiere perder.
el empate | remíza | El partido terminó en empate.
el árbitro | rozhodca | El árbitro saca la tarjeta roja.
la lesión | zranenie | No juega por una lesión.
la forma física | kondícia | Quiero mejorar mi forma física.
la cinta de correr | bežecký pás | Prefiero el parque a la cinta de correr.
las pesas | činky | Levanta pesas tres días a la semana.
nadar | plávať | En verano vamos a nadar al lago.
""",
    "volny-cas-a-konicky": """
la afición | koníček (záľuba) | Mi afición es la fotografía.
el tiempo libre | voľný čas | ¿Qué haces en tu tiempo libre?
interesarse | zaujímať sa | Los niños suelen interesarse por los animales.
salir | ísť von (zabávať sa) | El sábado queremos salir.
quedar | stretnúť sa (dohodnúť sa) | ¿Quieres quedar para tomar un café?
leer | čítať | Por la noche me gusta leer.
la novela | román | La novela tiene cuatrocientas páginas.
dibujar | kresliť | A mis hijos les encanta dibujar.
tocar la guitarra | hrať na gitare | Estoy aprendiendo a tocar la guitarra.
el concierto | koncert | No quedan entradas para el concierto.
la serie | seriál | La nueva serie es muy buena.
el juego de mesa | spoločenská hra | Compramos un juego de mesa para toda la familia.
el senderismo | turistika (pešia) | En otoño hacemos senderismo en la sierra.
montar en bici | bicyklovať sa | El domingo vamos a montar en bici.
bailar | tancovať | ¿Te gusta bailar?
viajar | cestovať | Nos gusta viajar en tren.
relajarse | oddychovať (uvoľniť sa) | La música ayuda a relajarse.
divertirse | zabávať sa | Los niños solo quieren divertirse.
""",
    "emocie-a-pocity": """
feliz | šťastný | Con ella es muy feliz.
contento | rád (spokojný) | Estoy contento de verte.
ilusionado | natešený | Mi hijo está ilusionado con el viaje.
nervioso | nervózny | Antes del examen estaba nervioso.
preocupado | ustarostený | Mi padre está preocupado.
asustado | vystrašený | El niño está un poco asustado.
enfadado | nahnevaný | ¿Por qué estás tan enfadado?
harto | znechutený (mať niečoho dosť) | Estoy harto del ruido.
triste | smutný | La película es muy triste.
decepcionado | sklamaný | Me siento decepcionado con el resultado.
aliviado | s pocitom úľavy | Después del examen me sentí aliviado.
orgulloso | hrdý | Estoy orgulloso de ti.
confundido | zmätený | Ahora estoy totalmente confundido.
cansado | unavený | Después del trabajo estoy cansado.
aburrido | znudený | Pedro está aburrido en casa.
solo | sám (osamelý) | En la nueva ciudad se siente solo.
agradecido | vďačný | Te estoy muy agradecido.
animar | povzbudiť | Un helado te va a animar.
""",
}

# {téma: ((slovo, preklad, veta), …)}
WORDS = {
    topic: tuple(tuple(part.strip() for part in line.split("|")) for line in text.strip().splitlines())
    for topic, text in _TEXT.items()
}
