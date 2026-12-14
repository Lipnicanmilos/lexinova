"""Talianske slová do balíčkov (services/packs.py).

Riadok = taliansky | slovensky | veta. Témy majú rovnaké kľúče ako anglické,
slová sú vybrané pre taliančinu (scontrino, bancomat, coincidenza).

Podstatné meno má vždy člen. Vo vete stojí slovo v tvare z prvého stĺpca (člen sa
meniť smie), aby sa z nej dala spraviť úloha na dopĺňanie; stráži to test.
"""

_TEXT = {
    "cestovanie-a-letisko": """
la partenza | odlet | La partenza è alle dieci.
l'arrivo | prílet | L'arrivo è previsto per le sei.
la carta d'imbarco | palubný lístok | Ecco la sua carta d'imbarco.
l'uscita | brána (nástupná) | La nostra uscita è la B12.
il check-in | odbavenie | Il check-in chiude tra un'ora.
il bagaglio | batožina | Il mio bagaglio non è arrivato.
il bagaglio a mano | príručná batožina | Il bagaglio a mano non può pesare più di dieci chili.
il ritardo | meškanie | Il volo ha due ore di ritardo.
imbarcarsi | nastúpiť do lietadla | I passeggeri possono imbarcarsi.
il posto corridoio | sedadlo pri uličke | Ho le gambe lunghe, preferisco un posto corridoio.
il posto finestrino | sedadlo pri okne | Dal posto finestrino si vedono le montagne.
la dogana | colnica | Ci hanno fermato alla dogana.
il controllo passaporti | pasová kontrola | C'è molta fila al controllo passaporti.
la coincidenza | nadväzujúci spoj | Ho perso la coincidenza per Roma.
il volo di andata | let tam | Il volo di andata dura due ore.
il volo di ritorno | spiatočný let | Il nostro volo di ritorno è domenica.
atterrare | pristáť | Stiamo per atterrare a Milano.
decollare | vzlietnuť | L'aereo sta per decollare.
i controlli di sicurezza | bezpečnostná kontrola | I controlli di sicurezza sono stati veloci.
il ritiro bagagli | výdaj batožiny | Dov'è il ritiro bagagli?
""",
    "v-hoteli": """
la reception | recepcia | La reception è aperta 24 ore su 24.
registrarsi | prihlásiť sa (v hoteli) | Bisogna registrarsi alla reception.
lasciare la camera | odhlásiť sa (z izby) | Dobbiamo lasciare la camera entro le undici.
la camera singola | jednolôžková izba | Vorrei una camera singola per due notti.
la camera doppia | dvojlôžková izba | La camera doppia ha il balcone.
il bagno | kúpeľňa | La camera ha il bagno privato?
libero | voľný | Questo tavolo è libero?
al completo | úplne obsadený | Mi dispiace, l'hotel è al completo.
la colazione | raňajky | La colazione è inclusa.
la sveglia telefonica | budenie telefónom | Vorrei la sveglia telefonica alle sei.
il servizio in camera | izbová služba | Il servizio in camera è attivo fino a mezzanotte.
le pulizie | upratovanie | Le pulizie si fanno la mattina.
la tessera | karta (kľúč) | La tessera non apre la porta.
l'ascensore | výťah | L'ascensore è a sinistra.
il pianterreno | prízemie | Il ristorante è al pianterreno.
la caparra | záloha | Bisogna versare una caparra di cento euro.
prolungare | predĺžiť (pobyt) | Vorremmo prolungare il soggiorno.
il reclamo | sťažnosť | Vorrei fare un reclamo.
l'aria condizionata | klimatizácia | L'aria condizionata è troppo rumorosa.
il deposito bagagli | úschovňa batožiny | C'è un deposito bagagli?
""",
    "v-restauracii": """
l'antipasto | predjedlo | Come antipasto prendo il prosciutto.
il primo | prvý chod (cestoviny, polievka) | Come primo prendo gli spaghetti.
il secondo | hlavné jedlo (mäso, ryba) | Come secondo c'è il pesce.
il dolce | dezert | Come dolce abbiamo il tiramisù.
il menù | jedálny lístok | Possiamo avere il menù, per favore?
il cameriere | čašník | Il cameriere porta le bevande.
ordinare | objednať si | Siete pronti per ordinare?
il conto | účet | Il conto, per favore.
la mancia | sprepitné | Abbiamo lasciato due euro di mancia.
la prenotazione | rezervácia | Ho una prenotazione per le otto.
il tavolo | stôl (v reštaurácii) | Vorremmo un tavolo per due.
avere fame | byť hladný | Non puoi avere fame, hai appena mangiato.
il contorno | príloha | Come contorno ci sono le patate.
al sangue | krvavý (steak) | Vorrei la bistecca al sangue.
ben cotto | prepečený | Preferisco il filetto ben cotto.
vegetariano | vegetariánsky | Avete un piatto vegetariano?
allergico | alergický | Sono allergico alle noci.
da asporto | so sebou | Vorrei una pizza da asporto.
pagare separatamente | platiť každý zvlášť | Possiamo pagare separatamente?
le posate | príbor | Mancano le posate.
""",
    "v-meste-a-doprava": """
la metropolitana | metro | La metropolitana passa ogni cinque minuti.
il tram | električka | Il tram si ferma davanti al museo.
la fermata | zastávka | La fermata è dietro l'angolo.
il biglietto | lístok | Il biglietto costa due euro.
l'abbonamento | predplatný lístok | L'abbonamento mensile conviene di più.
il binario | koľaj, nástupište | Il treno parte dal binario tre.
cambiare | prestúpiť | A Bologna dobbiamo cambiare treno.
l'incrocio | križovatka | All'incrocio giri a destra.
il semaforo | semafor | Il semaforo è rosso.
le strisce pedonali | priechod pre chodcov | Attraversa sempre sulle strisce pedonali.
la rotatoria | kruhový objazd | Alla rotatoria prenda la seconda uscita.
sempre dritto | stále rovno | Vada sempre dritto fino alla piazza.
scendere | vystúpiť | Dobbiamo scendere qui.
l'ingorgo | dopravná zápcha | C'è un ingorgo per un incidente.
il parcheggio | parkovisko | Il parcheggio è pieno.
la tariffa | cestovné (tarifa) | La tariffa è aumentata quest'anno.
l'orario | cestovný poriadok | L'orario è appeso in stazione.
puntuale | načas (presný) | Oggi l'autobus è puntuale.
""",
    "nakupovanie": """
la commessa | predavačka | Chieda alla commessa.
il camerino | skúšobná kabínka | Dov'è il camerino?
provare | vyskúšať si (oblečenie) | Posso provare questa giacca?
la taglia | veľkosť (oblečenia) | Avete la mia taglia?
stare bene | pristať (slušať) | Questo colore ti può stare bene.
lo scontrino | pokladničný blok | Le serve lo scontrino?
lo sconto | zľava | Sulle giacche c'è uno sconto del venti per cento.
i saldi | výpredaj | Con i saldi costa tutto meno.
l'affare | výhodná kúpa | Questa borsa è stata un affare.
permettersi | dovoliť si (finančne) | Non tutti possono permettersi una macchina nuova.
i contanti | hotovosť | Non ho contanti con me.
pagare con carta | platiť kartou | Posso pagare con carta?
il resto | výdavok | Ecco il resto.
la cassa | pokladňa | C'è molta fila alla cassa.
il carrello | nákupný vozík | Mi serve una moneta per il carrello.
il rimborso | vrátenie peňazí | Vorrei un rimborso.
cambiare | vymeniť (tovar) | Posso cambiare questa camicia?
rotto | pokazený, rozbitý | L'apparecchio è rotto.
esaurito | vypredaný | Mi dispiace, questo modello è esaurito.
la data di scadenza | dátum spotreby | Guarda la data di scadenza.
""",
    "jedlo-a-potraviny": """
la verdura | zelenina | Mangia più verdura.
la frutta | ovocie | In estate la frutta costa meno.
la carne | mäso | Non mangio carne.
il pollo | kura (mäso) | Il pollo con le patate è pronto.
i latticini | mliečne výrobky | Non può mangiare latticini.
il pane | chlieb | Il pane è ancora caldo.
la farina | múka | Per l'impasto ci vuole la farina.
la patata | zemiak | La patata è ancora dura.
i fagioli | fazuľa | I fagioli devono cuocere a lungo.
il cavolo | kapusta | Con il cavolo si può fare una zuppa.
il cetriolo | uhorka | Metti il cetriolo nell'insalata.
l'uva | hrozno | L'uva è molto dolce.
cucinare | variť | Stasera voglio cucinare la pasta.
friggere | smažiť | Bisogna friggere il pesce nell'olio.
cuocere al forno | piecť (v rúre) | Le patate si possono cuocere al forno.
la ricetta | recept (kuchársky) | La ricetta è di mia nonna.
l'ingrediente | prísada | Manca un ingrediente.
gli avanzi | zvyšky jedla | Domani mangiamo gli avanzi.
buono | chutný (dobrý) | Il risotto è molto buono.
piccante | štipľavý | Il curry è troppo piccante per me.
""",
    "rodina": """
i genitori | rodičia | I miei genitori abitano qui vicino.
i fratelli | bratia, súrodenci | Ho due fratelli e una sorella.
il parente | príbuzný | È un lontano parente di mio padre.
il cugino | bratranec | Mio cugino studia a Roma.
la cugina | sesternica | Mia cugina si chiama Eva.
il nipote | synovec, vnuk | Mio nipote ha cinque anni.
la nipote | neter, vnučka | Sua nipote va già a scuola.
la zia | teta | Mia zia fa la torta più buona.
lo zio | strýko | Mio zio è medico.
i nonni | starí rodičia | Nel fine settimana andiamo dai nonni.
la suocera | svokra | Mia suocera cucina molto bene.
il suocero | svokor | Suo suocero è già in pensione.
il patrigno | nevlastný otec | Il suo patrigno è molto simpatico.
il figlio unico | jedináčik | Sono figlio unico.
i gemelli | dvojčatá | I gemelli sono identici.
sposarsi | oženiť sa, vydať sa | Vogliono sposarsi a giugno.
fidanzato | zasnúbený | Paolo è fidanzato da maggio.
divorziato | rozvedený | Mio fratello è divorziato.
crescere | vychovávať | Non è facile crescere tre figli.
assomigliare | podobať sa | Un figlio può assomigliare al nonno.
""",
    "byvanie-a-domacnost": """
l'appartamento | byt | L'appartamento ha tre stanze.
il padrone di casa | prenajímateľ, domáci | Il padrone di casa abita nello stesso palazzo.
l'inquilino | nájomník | Il nuovo inquilino arriva domani.
l'affitto | nájomné | Paghiamo l'affitto all'inizio del mese.
la cauzione | kaucia | La cauzione è di due mesi.
il pianterreno | prízemie | Abitiamo al pianterreno.
le spese | výdavky, poplatky | Le spese sono comprese nell'affitto.
arredato | zariadený (nábytkom) | L'appartamento è arredato.
la lavatrice | práčka | La lavatrice è in funzione.
il frigorifero | chladnička | Il latte è nel frigorifero.
l'armadio | skriňa | L'armadio non passa dalla porta.
il rubinetto | vodovodný kohútik | Il rubinetto perde.
lavare i piatti | umývať riad | A chi tocca lavare i piatti?
la spazzatura | smeti | Porta fuori la spazzatura, per favore.
l'aspirapolvere | vysávač | L'aspirapolvere fa molto rumore.
il vicino | sused | Il nostro vicino ha un cane.
traslocare | presťahovať sa | Vogliono traslocare in autunno.
la chiave | kľúč | Non trovo la mia chiave.
""",
    "pocasie": """
le previsioni | predpoveď počasia | Le previsioni per domani sono buone.
nuvoloso | zamračené | Oggi è nuvoloso.
soleggiato | slnečno | Sabato il tempo sarà soleggiato.
la pioggia | dážď | La pioggia smetterà presto.
il rovescio | prehánka | Nel pomeriggio può arrivare qualche rovescio.
l'acquazzone | lejak | Un acquazzone ci ha sorpreso senza ombrello.
il temporale | búrka | Il temporale si avvicina.
il fulmine | blesk | Un fulmine ha colpito l'albero.
la nebbia | hmla | Con la nebbia non si vede niente.
il gelo | mráz | Il gelo ha rovinato i fiori.
gelido | ľadový (veľmi studený) | Il vento è gelido.
mite | mierny | Quest'anno l'inverno è mite.
umido | vlhký | Sulla costa il clima è umido.
la brezza | vánok | In spiaggia c'è una brezza piacevole.
la bufera | víchrica | La bufera ha spezzato molti rami.
la neve | sneh | C'è molta neve in montagna.
la temperatura | teplota | La temperatura sale a trenta gradi.
sotto zero | pod nulou | Stanotte siamo a cinque gradi sotto zero.
l'ondata di caldo | vlna horúčav | L'ondata di caldo dura già da una settimana.
la pozzanghera | mláka | Il bambino salta nella pozzanghera.
""",
    "telo": """
la spalla | rameno | Mi fa male la spalla.
il gomito | lakeť | Ho battuto il gomito.
il polso | zápästie | Porta l'orologio al polso sinistro.
il pollice | palec (na ruke) | Mi sono tagliato il pollice.
il petto | hrudník | Ha un dolore al petto.
la vita | pás (driek) | Il vestito è stretto in vita.
l'anca | bedro | La nonna ha un'anca nuova.
la coscia | stehno | Dopo la corsa mi fa male la coscia.
il ginocchio | koleno | È caduto e si è fatto male al ginocchio.
la caviglia | členok | Ho la caviglia gonfia.
il tallone | päta | Ho una vescica sul tallone.
il sopracciglio | obočie | Ha alzato un sopracciglio.
il ciglio | mihalnica | Hai un ciglio sulla guancia.
la guancia | líce | Gli ha dato un bacio sulla guancia.
il mento | brada (časť tváre) | Ha una cicatrice sul mento.
la gola | hrdlo | Mi fa male la gola.
i polmoni | pľúca | Il fumo danneggia i polmoni.
il fegato | pečeň | L'alcol danneggia il fegato.
l'osso | kosť | L'osso è rotto.
la pelle | koža | Ho la pelle molto secca.
""",
    "u-lekara": """
l'appuntamento | objednanie (termín) | Vorrei un appuntamento con il medico.
il medico di base | všeobecný lekár | Vada prima dal medico di base.
il sintomo | príznak | La tosse è un sintomo tipico.
il dolore | bolesť | Il dolore è iniziato all'improvviso.
il mal di gola | bolesť hrdla | Da ieri ho mal di gola.
il mal di testa | bolesť hlavy | Ho un forte mal di testa.
la febbre | horúčka | Il bambino ha la febbre alta.
la tosse | kašeľ | La tosse non passa.
l'eruzione cutanea | vyrážka | L'eruzione cutanea prude molto.
la ricetta | recept (na lieky) | Per questo farmaco ci vuole la ricetta.
la farmacia | lekáreň | La farmacia è aperta fino alle otto.
l'antidolorifico | liek proti bolesti | Prenda un antidolorifico.
la dose | dávka | La dose è scritta sulla scatola.
l'effetto collaterale | vedľajší účinok | La stanchezza è un effetto collaterale frequente.
la tessera sanitaria | kartička poistenca | Ha con sé la tessera sanitaria?
avere la nausea | mať nevoľnosť | In barca è normale avere la nausea.
slogarsi | vyvrtnúť si | In montagna è facile slogarsi una caviglia.
gonfio | opuchnutý | Ho il dito gonfio.
il pronto soccorso | pohotovosť | Siamo dovuti andare al pronto soccorso.
guarire | vyzdravieť | Deve riposare per guarire.
""",
    "oblecenie-a-moda": """
i vestiti | oblečenie | Ho bisogno di vestiti nuovi.
i pantaloni | nohavice | I pantaloni mi stanno lunghi.
la camicia | košeľa | Devo stirare la camicia.
il maglione | sveter | Il maglione è di lana.
la giacca | bunda, sako | Mettiti la giacca, fa freddo.
l'abito | šaty (oblek) | Indossa un abito rosso.
le scarpe da ginnastica | tenisky | Le mie scarpe da ginnastica sono sporche.
la taglia | veľkosť (oblečenia) | Che taglia porta?
provare | vyskúšať si (oblečenie) | Vuole provare il vestito?
il camerino | skúšobná kabínka | Il camerino è occupato.
la gonna | sukňa | La gonna è troppo corta.
stare bene | pristať (slušať) | Il blu ti deve stare bene.
stretto | úzky, tesný | Il maglione mi sta stretto.
largo | voľný (široký) | Il cappotto mi sta largo.
indossare | mať na sebe (nosiť) | In ufficio non serve indossare la cravatta.
cambiarsi | prezliecť sa | Va a cambiarsi prima di uscire.
il cappotto | kabát | In inverno porto un cappotto lungo.
la cintura | opasok | Senza cintura mi cadono i pantaloni.
""",
    "cas-a-datumy": """
in punto | presne (celá hodina) | Sono le otto in punto.
e mezza | pol (po hodine) | Ci vediamo alle due e mezza.
meno un quarto | trištvrte na | Sono le otto meno un quarto.
e un quarto | štvrť hodiny po | Il treno parte alle nove e un quarto.
la mezzanotte | polnoc | A mezzanotte comincia l'anno nuovo.
il mezzogiorno | poludnie | A mezzogiorno pranziamo in mensa.
il giorno feriale | pracovný deň | Il lunedì è un giorno feriale.
il fine settimana | víkend | Nel fine settimana dormo fino a tardi.
dopodomani | pozajtra | Partiamo per Parigi dopodomani.
l'altro ieri | predvčerom | Sono arrivati l'altro ieri.
la scadenza | termín (lehota) | La scadenza è venerdì.
l'appuntamento | dohodnutá schôdzka | Stasera ho un appuntamento.
puntuale | načas (presný) | Sii puntuale, per favore.
fare tardi | meškať (prísť neskoro) | Non voglio fare tardi.
presto | skoro (zavčasu) | Mi alzo presto tutti i giorni.
rimandare | odložiť (na neskôr) | Possiamo rimandare la riunione?
durare | trvať | Quanto può durare?
finora | doteraz | È andato tutto bene finora.
""",
    "cislovky": """
tredici | trinásť | Mia figlia ha tredici anni.
trenta | tridsať | Il corso ha trenta studenti.
sedici | šestnásť | Ha solo sedici anni.
sessanta | šesťdesiat | Un'ora ha sessanta minuti.
settanta | sedemdesiat | Il biglietto costa settanta euro.
cento | sto | Costa cento euro.
cinquecento | päťsto | Il cellulare costa cinquecento euro.
mille | tisíc | In sala c'erano mille persone.
il milione | milión | La città ha un milione di abitanti.
primo | prvý | Il primo treno parte alle cinque.
secondo | druhý | Il secondo libro è più bello.
terzo | tretí | Abito al terzo piano.
settimo | siedmy | La domenica è il settimo giorno della settimana.
la metà | polovica | La metà degli ospiti è già qui.
il quarto | štvrtina | È rimasto un quarto della torta.
un paio | pár (niekoľko) | Resto solo un paio di giorni.
la dozzina | tucet | Una dozzina di uova, per favore.
una volta | raz | Sono stato a Venezia solo una volta.
due volte | dvakrát | Mi alleno due volte alla settimana.
per cento | percento (percent) | Solo l'uno per cento ha votato contro.
""",
    "farby-a-tvary": """
il colore | farba | Di che colore è la tua macchina?
azzurro | svetlomodrý | Oggi il cielo è azzurro.
verde scuro | tmavozelený | Il divano è verde scuro.
grigio | sivý | Il suo cappotto è grigio.
viola | fialový | Il suo maglione è viola.
marrone | hnedý | Il cane è marrone.
giallo | žltý | Il limone è giallo.
a righe | pruhovaný | Porta una maglietta a righe.
a pois | bodkovaný | Mi piace il tuo vestito a pois.
in tinta unita | jednofarebný | Preferisco una camicia in tinta unita.
colorato | farebný (pestrý) | Il mercato è molto colorato.
il quadrato | štvorec | Un quadrato ha quattro lati uguali.
il cerchio | kruh | I bambini sono seduti in cerchio.
il triangolo | trojuholník | Disegna un triangolo.
il rettangolo | obdĺžnik | La porta è un rettangolo.
rotondo | okrúhly | Lo specchio è rotondo.
piatto | plochý | Il tetto è piatto.
la forma | tvar | La nuvola ha la forma di un cuore.
""",
    "pracovny-pohovor": """
il curriculum | životopis | Ci mandi il suo curriculum, per favore.
la lettera di presentazione | motivačný list | La lettera di presentazione deve essere breve.
il posto di lavoro | pracovné miesto | Il posto di lavoro è ancora libero.
candidarsi | uchádzať sa (o prácu) | Chi vuole può candidarsi entro lunedì.
il candidato | uchádzač | Il candidato arriva alle dieci.
l'esperienza | skúsenosť | Ha esperienza nelle vendite?
le competenze | zručnosti, znalosti | Ci parli delle sue competenze.
il punto di forza | silná stránka | Il mio punto di forza è la pazienza.
il punto debole | slabá stránka | Qual è il suo punto debole?
la formazione | vzdelanie (príprava) | Ha una buona formazione tecnica.
il preavviso | výpovedná lehota | Il preavviso è di un mese.
lo stipendio | plat | Che stipendio si aspetta?
il colloquio | pracovný pohovor | Domani ho un colloquio.
a tempo pieno | na plný úväzok | Lavoro a tempo pieno.
a tempo parziale | na čiastočný úväzok | Lei lavora a tempo parziale.
il periodo di prova | skúšobná doba | Il periodo di prova dura tre mesi.
promuovere | povýšiť | L'azienda lo vuole promuovere.
il datore di lavoro | zamestnávateľ | Il mio datore di lavoro paga il biglietto.
lavorare in gruppo | pracovať v tíme | Mi piace lavorare in gruppo.
assumere | prijať (do práce) | Vogliono assumere due persone.
""",
    "praca-a-kancelaria": """
la riunione | porada | La riunione comincia alle nove.
la scadenza | termín (uzávierka) | La scadenza è oggi.
il compito | úloha | Questo compito è urgente.
il collega | kolega | Il mio collega è malato.
il capo | šéf | Il capo è in viaggio.
il personale | personál (zamestnanci) | Il personale è molto gentile.
il turno | zmena (pracovná) | Il turno finisce alle dieci.
gli straordinari | nadčasy | Ci pagano gli straordinari.
il giorno libero | voľný deň | Domani ho il giorno libero.
le ferie | dovolenka | Ad agosto vado in ferie.
in malattia | práceneschopný (na PN) | È in malattia da lunedì.
l'ufficio | kancelária | L'ufficio è al terzo piano.
assumere | prijať (do práce) | L'azienda vuole assumere dieci persone.
licenziarsi | dať výpoveď (odísť) | Il direttore ha deciso di licenziarsi.
il contratto | zmluva | Il contratto dura un anno.
la relazione | správa (report) | Devo finire la relazione oggi.
occuparsi | mať na starosti | Chi può occuparsi del progetto?
lo stipendio | plat | Lo stipendio arriva a fine mese.
""",
    "telefonovanie-a-emaily": """
Pronto? | Prosím? (do telefónu) | Pronto? Chi parla?
Sono io | To som ja (pri telefóne) | Sì, sono io, mi dica.
richiamare | zavolať späť | Posso richiamare più tardi?
restare in linea | zostať na linke | Può restare in linea un momento?
passare | prepojiť (na niekoho) | Le posso passare la mia collega.
la segreteria telefonica | odkazová schránka | Ti ho lasciato un messaggio nella segreteria telefonica.
riattaccare | zavesiť (telefón) | Devo riattaccare, ti chiamo dopo.
Può ripetere? | Môžete to zopakovať? | Scusi, non la sento. Può ripetere?
La linea è disturbata | Spojenie je zlé | Non ti sento bene. La linea è disturbata.
Gentili signori | Vážení páni (v liste) | Gentili signori, vi scrivo per l'annuncio.
il destinatario | príjemca | Il destinatario non ha ricevuto l'e-mail.
l'oggetto | predmet (e-mailu) | Scriva il tema nell'oggetto.
l'allegato | príloha (e-mailu) | Non riesco ad aprire l'allegato.
rispondere | odpovedať | Può rispondere entro venerdì?
inoltrare | preposlať | Mi puoi inoltrare l'e-mail?
Fammi sapere | Daj mi vedieť | Fammi sapere quando hai finito.
Cordiali saluti | S pozdravom | Cordiali saluti, Anna Rossi
Resto in attesa di una sua risposta | Teším sa na vašu odpoveď | Resto in attesa di una sua risposta. Grazie mille.
""",
    "peniaze-a-banka": """
il conto | účet (v banke) | Vorrei aprire un conto.
i contanti | hotovosť | Qui si paga solo in contanti.
la carta | karta | Mi hanno bloccato la carta.
prelevare | vybrať (peniaze) | Dove posso prelevare dei soldi?
il bonifico | bankový prevod | Ti faccio il bonifico oggi.
il saldo | zostatok na účte | Il mio saldo è molto basso.
la commissione | poplatok (banky) | La banca chiede una commissione.
la multa | pokuta | La multa è di cinquanta euro.
gli interessi | úroky | Gli interessi sono aumentati.
il prestito | pôžička | Abbiamo chiesto un prestito per la macchina.
il mutuo | hypotéka | Il mutuo dura ancora vent'anni.
i risparmi | úspory | I miei risparmi non bastano per il viaggio.
permettersi | dovoliť si (finančne) | Non possono permettersi una casa.
la fattura | faktúra | La fattura non è ancora pagata.
la ricevuta | potvrdenka | Mi dà una ricevuta, per favore?
le spese | výdavky | Le nostre spese sono troppo alte.
il bancomat | bankomat | Il bancomat non funziona.
risparmiare | šetriť | Vogliamo risparmiare per una cucina nuova.
""",
    "pocitac-a-internet": """
l'account | účet (používateľský) | Il tuo account è bloccato.
la password | heslo | Ho dimenticato la password.
accedere | prihlásiť sa | Qui puoi accedere con la tua e-mail.
registrarsi | zaregistrovať sa | Prima bisogna registrarsi.
le impostazioni | nastavenia | Apri le impostazioni.
il file | súbor | Il file è troppo grande.
la cartella | priečinok | La cartella è vuota.
scaricare | stiahnuť | Puoi scaricare l'app gratis.
caricare | nahrať (na internet) | Qui puoi caricare le foto.
lo schermo | obrazovka | Lo schermo è nero.
la schermata | snímka obrazovky | Mandami una schermata del messaggio.
il browser | prehliadač | Apri la pagina in un altro browser.
il link | odkaz | Il link non funziona.
aggiornare | aktualizovať | Devo aggiornare il programma.
bloccarsi | zaseknúť sa (prestať reagovať) | Il computer continua a bloccarsi.
salvare | uložiť | Non dimenticare di salvare le modifiche.
il dispositivo | zariadenie | Spenga il dispositivo.
il caricabatterie | nabíjačka | Dov'è il mio caricabatterie?
""",
    "skola": """
la materia | predmet | La matematica è la mia materia preferita.
l'orario | rozvrh | L'orario è appeso alla porta.
la lezione | vyučovacia hodina | La prima lezione comincia alle otto.
l'intervallo | prestávka | Durante l'intervallo giochiamo a calcio.
i compiti | domáce úlohy | Non ho ancora fatto i compiti.
la ricerca | referát (školská práca) | Devo consegnare una ricerca su Dante.
la verifica | písomka | La verifica dura venti minuti.
l'esame | skúška | La settimana prossima ho un esame.
superare | urobiť (skúšku) | Voglio superare l'esame.
essere bocciato | prepadnúť (pri skúške) | Nessuno vuole essere bocciato.
il voto | známka | Ha preso un bel voto.
la pagella | vysvedčenie | Venerdì ci danno la pagella.
il quadrimestre | polrok (školský) | Il primo quadrimestre è già finito.
il preside | riaditeľ školy | Il preside saluta i nuovi studenti.
il compagno di classe | spolužiak | Il mio compagno di classe mi aiuta.
ripassare | opakovať (učivo) | Bisogna ripassare tutto prima dell'esame.
gli appunti | poznámky | Mi presti i tuoi appunti?
la presenza | prítomnosť (dochádzka) | La presenza è obbligatoria.
la laurea | vysokoškolský titul | Ha una laurea in medicina.
la borsa di studio | štipendium | Le hanno dato una borsa di studio.
""",
    "zvierata": """
l'animale domestico | domáci miláčik | Hai un animale domestico?
il cane | pes | Il cane dorme in giardino.
il gatto | mačka | Il gatto beve il latte.
il cucciolo | šteňa (mláďa) | Il cucciolo ha tre mesi.
il gattino | mačiatko | Il gattino gioca con la palla.
il cavallo | kôň | Il cavallo corre nel prato.
la mucca | krava | La mucca mangia l'erba.
la pecora | ovca | La pecora ha molta lana.
il maiale | prasa | Il maiale è nel fango.
la gallina | sliepka | La gallina fa un uovo al giorno.
l'uccello | vták | L'uccello canta la mattina.
il pesce | ryba | Il pesce nuota nell'acquario.
il topo | myš | Il topo ha paura del gatto.
l'orso | medveď | L'orso dorme in inverno.
la volpe | líška | La volpe vive nel bosco.
selvatico | divoký | È un animale selvatico.
dare da mangiare | kŕmiť | Puoi dare da mangiare al cane?
abbaiare | brechať | Il cane ha cominciato ad abbaiare.
""",
    "priroda-a-zivotne-prostredie": """
la natura | príroda | Ci piace stare nella natura.
il bosco | les | Nel bosco c'è molto silenzio.
la montagna | hora | La montagna è coperta di neve.
il fiume | rieka | Il fiume attraversa la città.
il lago | jazero | In inverno il lago gela.
il campo | pole | Il contadino lavora nel campo.
il clima | podnebie | Il clima del sud è caldo.
il cambiamento climatico | klimatická zmena | Il cambiamento climatico riguarda tutti.
l'inquinamento | znečistenie | L'inquinamento del mare è un grande problema.
i rifiuti | odpad | Bisogna separare i rifiuti.
riciclare | recyklovať | Il vetro si può riciclare.
il cestino | kôš na odpad | Buttalo nel cestino.
rinnovabile | obnoviteľný | Il sole è una fonte di energia rinnovabile.
risparmiare energia | šetriť energiu | Dobbiamo risparmiare energia.
in pericolo | v ohrození | Molte specie sono in pericolo.
proteggere | chrániť | Dobbiamo proteggere l'ambiente.
la siccità | sucho | La siccità dura già da tre mesi.
l'alluvione | povodeň | L'alluvione ha danneggiato molte case.
""",
    "sport-a-fitness": """
la palestra | posilňovňa | Vado in palestra due volte alla settimana.
l'allenamento | tréning | L'allenamento dura un'ora.
allenarsi | trénovať | Vogliono allenarsi ogni martedì.
il riscaldamento | rozcvička | Il riscaldamento è molto importante.
fare stretching | naťahovať sa | Dopo la corsa bisogna fare stretching.
la partita | zápas | La partita comincia alle sei.
la squadra | tím | La nostra squadra è molto forte.
l'allenatore | tréner | L'allenatore è severo, ma giusto.
il punteggio | skóre | Il punteggio è due a uno.
vincere | vyhrať | Oggi dobbiamo vincere.
perdere | prehrať | Nessuno vuole perdere.
il pareggio | remíza | La partita è finita con un pareggio.
l'arbitro | rozhodca | L'arbitro mostra il cartellino rosso.
l'infortunio | zranenie | Non gioca per un infortunio.
la forma fisica | kondícia | Voglio migliorare la mia forma fisica.
il tapis roulant | bežecký pás | Preferisco il parco al tapis roulant.
i pesi | činky | Solleva i pesi tre giorni alla settimana.
nuotare | plávať | D'estate andiamo a nuotare nel lago.
""",
    "volny-cas-a-konicky": """
il passatempo | koníček (záľuba) | Il mio passatempo è la fotografia.
il tempo libero | voľný čas | Che cosa fai nel tempo libero?
interessarsi | zaujímať sa | Ha cominciato a interessarsi di arte.
uscire | ísť von (zabávať sa) | Sabato vogliamo uscire.
incontrarsi | stretnúť sa | Gli amici vogliono incontrarsi al bar.
leggere | čítať | La sera mi piace leggere.
il romanzo | román | Il romanzo ha quattrocento pagine.
disegnare | kresliť | I miei figli amano disegnare.
suonare la chitarra | hrať na gitare | Sto imparando a suonare la chitarra.
il concerto | koncert | Non ci sono più biglietti per il concerto.
la serie | seriál | La nuova serie è molto bella.
il gioco da tavolo | spoločenská hra | Abbiamo comprato un gioco da tavolo per tutta la famiglia.
l'escursione | výlet (túra) | Domenica facciamo un'escursione in montagna.
andare in bici | bicyklovať sa | Domenica vogliamo andare in bici.
ballare | tancovať | Ti piace ballare?
viaggiare | cestovať | Ci piace viaggiare in treno.
rilassarsi | oddychovať (uvoľniť sa) | La musica aiuta a rilassarsi.
divertirsi | zabávať sa | I bambini vogliono solo divertirsi.
""",
    "emocie-a-pocity": """
felice | šťastný | Con lei è molto felice.
contento | rád (spokojný) | Sono contento di vederti.
entusiasta | nadšený | Mio figlio è entusiasta del viaggio.
nervoso | nervózny | Prima dell'esame era nervoso.
preoccupato | ustarostený | Mio padre è preoccupato.
spaventato | vystrašený | Il bambino è un po' spaventato.
arrabbiato | nahnevaný | Perché sei così arrabbiato?
stufo | znechutený (mať niečoho dosť) | Sono stufo del rumore.
triste | smutný | Il film è molto triste.
deluso | sklamaný | Sono deluso dal risultato.
sollevato | s pocitom úľavy | Dopo l'esame mi sono sentito sollevato.
orgoglioso | hrdý | Sono orgoglioso di te.
confuso | zmätený | Adesso sono davvero confuso.
stanco | unavený | Dopo il lavoro sono stanco.
annoiato | znudený | Marco sembra annoiato.
solo | sám (osamelý) | Nella nuova città si sente solo.
grato | vďačný | Ti sono molto grato.
tirare su | rozveseliť | Un gelato ti può tirare su.
""",
}

# {téma: ((slovo, preklad, veta), …)}
WORDS = {
    topic: tuple(tuple(part.strip() for part in line.split("|")) for line in text.strip().splitlines())
    for topic, text in _TEXT.items()
}
