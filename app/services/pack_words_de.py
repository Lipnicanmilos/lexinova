"""Nemecké slová do balíčkov (services/packs.py).

Riadok = nemecky | slovensky | veta. Témy majú rovnaké kľúče ako anglické, ale
nie je to ich doslovný preklad: britsko-americké dvojice sú vynechané a pribudlo,
čo treba v Nemecku a Rakúsku (Straßenbahn, Nebenkosten, Feierabend).

Podstatné meno má vždy člen. Vo vete stojí slovo v tvare z prvého stĺpca (člen sa
meniť smie), aby sa z nej dala spraviť úloha na dopĺňanie; stráži to test.
"""

_TEXT = {
    "cestovanie-a-letisko": """
der Abflug | odlet | Der Abflug ist um zehn Uhr.
die Ankunft | prílet | Die Ankunft ist um 18 Uhr.
die Bordkarte | palubný lístok | Halten Sie bitte die Bordkarte bereit.
das Gate | brána (nástupná) | Unser Gate ist B12.
der Check-in | odbavenie | Der Check-in schließt in einer Stunde.
das Gepäck | batožina | Mein Gepäck ist noch nicht da.
das Handgepäck | príručná batožina | Ich reise nur mit Handgepäck.
die Verspätung | meškanie | Der Flug hat zwei Stunden Verspätung.
einsteigen | nastúpiť | Wir können jetzt einsteigen.
der Gangplatz | sedadlo pri uličke | Ich habe lange Beine und nehme lieber den Gangplatz.
der Fensterplatz | sedadlo pri okne | Vom Fensterplatz aus sieht man die Berge.
der Zoll | colnica | Am Zoll mussten wir lange warten.
die Passkontrolle | pasová kontrola | Vor der Passkontrolle steht eine lange Schlange.
der Anschlussflug | nadväzujúci let | Ich habe meinen Anschlussflug verpasst.
der Hinflug | let tam | Der Hinflug dauert zwei Stunden.
der Rückflug | spiatočný let | Unser Rückflug ist am Sonntag.
landen | pristáť | Wir landen in zehn Minuten.
abheben | vzlietnuť | Das Flugzeug kann gleich abheben.
die Sicherheitskontrolle | bezpečnostná kontrola | Die Sicherheitskontrolle ging schnell.
die Gepäckausgabe | výdaj batožiny | Wo ist die Gepäckausgabe, bitte?
""",
    "v-hoteli": """
die Rezeption | recepcia | Die Rezeption ist rund um die Uhr besetzt.
einchecken | ubytovať sa (prihlásiť sa) | Ab 15 Uhr können Sie einchecken.
auschecken | odhlásiť sa (z hotela) | Wir müssen bis elf Uhr auschecken.
das Einzelzimmer | jednolôžková izba | Ich brauche ein Einzelzimmer für zwei Nächte.
das Doppelzimmer | dvojlôžková izba | Das Doppelzimmer hat einen Balkon.
das Badezimmer | kúpeľňa | Hat das Zimmer ein eigenes Badezimmer?
frei | voľný | Haben Sie noch ein Zimmer frei?
ausgebucht | úplne obsadený | Das Hotel ist leider ausgebucht.
das Frühstück | raňajky | Das Frühstück ist inklusive.
der Weckruf | budenie telefónom | Ich möchte einen Weckruf um sechs Uhr.
der Zimmerservice | izbová služba | Der Zimmerservice bringt das Essen aufs Zimmer.
die Zimmerreinigung | upratovanie izby | Die Zimmerreinigung kommt jeden Vormittag.
die Schlüsselkarte | kartový kľúč | Meine Schlüsselkarte funktioniert nicht.
der Aufzug | výťah | Der Aufzug ist gleich links.
das Erdgeschoss | prízemie | Das Restaurant ist im Erdgeschoss.
die Anzahlung | záloha | Die Anzahlung beträgt hundert Euro.
verlängern | predĺžiť (pobyt) | Wir möchten den Aufenthalt verlängern.
die Beschwerde | sťažnosť | Ich habe eine Beschwerde.
die Klimaanlage | klimatizácia | Die Klimaanlage ist zu laut.
die Gepäckaufbewahrung | úschovňa batožiny | Gibt es hier eine Gepäckaufbewahrung?
""",
    "v-restauracii": """
die Vorspeise | predjedlo | Als Vorspeise nehme ich eine Suppe.
das Hauptgericht | hlavné jedlo | Welches Hauptgericht empfehlen Sie?
der Nachtisch | dezert | Zum Nachtisch gibt es Eis.
die Speisekarte | jedálny lístok | Können wir bitte die Speisekarte haben?
der Kellner | čašník | Der Kellner bringt die Getränke.
bestellen | objednať si | Wir möchten gern bestellen.
die Rechnung | účet | Die Rechnung, bitte!
das Trinkgeld | sprepitné | Wir haben zehn Prozent Trinkgeld gegeben.
die Reservierung | rezervácia | Ich habe eine Reservierung für acht Uhr.
der Tisch | stôl | Wir hätten gern einen Tisch für zwei Personen.
hungrig | hladný | Ich bin sehr hungrig.
die Beilage | príloha | Als Beilage gibt es Reis.
blutig | krvavý (steak) | Ich esse mein Steak gern blutig.
durchgebraten | prepečený | Das Fleisch ist gut durchgebraten.
vegetarisch | vegetariánsky | Ist dieses Gericht vegetarisch?
allergisch | alergický | Ich bin allergisch gegen Nüsse.
zum Mitnehmen | so sebou | Einen Kaffee zum Mitnehmen, bitte.
getrennt zahlen | platiť každý zvlášť | Können wir getrennt zahlen?
das Besteck | príbor | Könnten wir noch Besteck bekommen?
das Getränk | nápoj | Welches Getränk möchten Sie?
""",
    "v-meste-a-doprava": """
die U-Bahn | metro | Die U-Bahn fährt alle fünf Minuten.
die Straßenbahn | električka | Mit der Straßenbahn sind es drei Stationen.
die Haltestelle | zastávka | Die Haltestelle ist gleich um die Ecke.
die einfache Fahrt | cesta jedným smerom | Was kostet die einfache Fahrt?
die Rückfahrkarte | spiatočný lístok | Eine Rückfahrkarte nach Wien, bitte.
der Bahnsteig | nástupište | Der Zug steht schon am Bahnsteig.
umsteigen | prestúpiť | In Linz müssen wir umsteigen.
die Kreuzung | križovatka | An der Kreuzung biegen Sie rechts ab.
die Ampel | semafor | Die Ampel ist rot.
der Zebrastreifen | priechod pre chodcov | Gehen Sie am Zebrastreifen über die Straße.
der Kreisverkehr | kruhový objazd | Im Kreisverkehr nehmen Sie die zweite Ausfahrt.
geradeaus | rovno | Gehen Sie immer geradeaus.
aussteigen | vystúpiť | Wir müssen hier aussteigen.
der Stau | dopravná zápcha | Wegen des Unfalls gibt es einen Stau.
der Parkplatz | parkovisko | Der Parkplatz ist voll.
der Fahrpreis | cestovné | Der Fahrpreis ist gestiegen.
der Fahrplan | cestovný poriadok | Der Fahrplan hängt an der Haltestelle.
pünktlich | načas (presný) | Der Bus ist heute pünktlich.
""",
    "nakupovanie": """
die Verkäuferin | predavačka | Fragen Sie bitte die Verkäuferin.
die Umkleidekabine | skúšobná kabínka | Wo ist die Umkleidekabine?
anprobieren | vyskúšať si (oblečenie) | Kann ich die Hose anprobieren?
die Größe | veľkosť | Haben Sie das in meiner Größe?
passen | sedieť (veľkosťou) | Die Schuhe passen mir gut.
der Kassenbon | pokladničný blok | Brauchen Sie den Kassenbon?
der Rabatt | zľava | Auf Jacken gibt es zwanzig Prozent Rabatt.
der Ausverkauf | výpredaj | Im Ausverkauf ist alles billiger.
das Schnäppchen | výhodná kúpa | Die Tasche war ein echtes Schnäppchen.
sich leisten | dovoliť si (finančne) | Das kann ich mir nicht leisten.
das Bargeld | hotovosť | Ich habe kein Bargeld dabei.
mit Karte zahlen | platiť kartou | Kann ich mit Karte zahlen?
das Wechselgeld | výdavok (drobné) | Hier ist Ihr Wechselgeld.
die Kasse | pokladňa | An der Kasse ist eine lange Schlange.
der Einkaufswagen | nákupný vozík | Für den Einkaufswagen brauche ich eine Münze.
die Rückerstattung | vrátenie peňazí | Ich möchte eine Rückerstattung.
umtauschen | vymeniť (tovar) | Kann ich das Hemd umtauschen?
kaputt | pokazený | Das Gerät ist kaputt.
ausverkauft | vypredaný | Diese Größe ist leider ausverkauft.
das Haltbarkeitsdatum | dátum trvanlivosti | Achten Sie auf das Haltbarkeitsdatum.
""",
    "jedlo-a-potraviny": """
das Gemüse | zelenina | Iss mehr Gemüse!
das Obst | ovocie | Im Sommer ist Obst billiger.
das Fleisch | mäso | Ich esse kein Fleisch.
das Geflügel | hydina | Geflügel hat wenig Fett.
die Milchprodukte | mliečne výrobky | Sie verträgt keine Milchprodukte.
das Brot | chlieb | Das Brot ist noch warm.
das Mehl | múka | Für den Teig brauchen wir Mehl.
die Kartoffel | zemiak | Die Kartoffel ist noch hart.
die Bohnen | fazuľa | Die Bohnen müssen lange kochen.
der Kohl | kapusta | Aus Kohl kann man Suppe kochen.
die Gurke | uhorka | Die Gurke kommt in den Salat.
die Trauben | hrozno | Die Trauben sind süß.
kochen | variť | Heute Abend kochen wir Nudeln.
braten | smažiť (na panvici) | Du musst das Fleisch kurz braten.
backen | piecť | Am Sonntag backen wir Kuchen.
das Rezept | recept (kuchársky) | Das Rezept ist von meiner Oma.
die Zutat | prísada | Eine Zutat fehlt noch.
die Reste | zvyšky jedla | Die Reste essen wir morgen.
lecker | chutný | Die Suppe ist sehr lecker.
scharf | štipľavý | Das Curry ist mir zu scharf.
""",
    "rodina": """
die Eltern | rodičia | Meine Eltern wohnen in der Nähe.
die Geschwister | súrodenci | Hast du Geschwister?
der Verwandte | príbuzný | Der Verwandte aus Prag kommt morgen.
der Cousin | bratranec | Mein Cousin studiert in Wien.
die Cousine | sesternica | Meine Cousine heißt Eva.
der Neffe | synovec | Mein Neffe ist fünf Jahre alt.
die Nichte | neter | Ihre Nichte geht schon zur Schule.
die Tante | teta | Meine Tante backt den besten Kuchen.
der Onkel | strýko | Mein Onkel arbeitet als Arzt.
die Großeltern | starí rodičia | Am Wochenende besuchen wir die Großeltern.
die Schwiegermutter | svokra | Meine Schwiegermutter kocht sehr gut.
der Schwiegervater | svokor | Sein Schwiegervater ist schon in Rente.
der Stiefvater | nevlastný otec | Mein Stiefvater ist sehr nett.
das Einzelkind | jedináčik | Ich bin ein Einzelkind.
die Zwillinge | dvojčatá | Die Zwillinge sehen gleich aus.
heiraten | oženiť sa, vydať sa | Sie wollen im Juni heiraten.
verlobt | zasnúbený | Die beiden sind seit Mai verlobt.
geschieden | rozvedený | Seine Eltern sind geschieden.
erziehen | vychovávať | Es ist nicht leicht, Kinder zu erziehen.
ähnlich | podobný | Sie ist ihrer Mutter sehr ähnlich.
""",
    "byvanie-a-domacnost": """
die Wohnung | byt | Die Wohnung hat drei Zimmer.
der Vermieter | prenajímateľ | Der Vermieter wohnt im selben Haus.
der Mieter | nájomník | Der neue Mieter zieht morgen ein.
die Miete | nájomné | Die Miete zahlen wir am Monatsanfang.
die Kaution | kaucia | Die Kaution beträgt zwei Monatsmieten.
das Erdgeschoss | prízemie | Wir wohnen im Erdgeschoss.
die Nebenkosten | poplatky za energie a služby | Die Nebenkosten sind in der Miete enthalten.
möbliert | zariadený (nábytkom) | Das Zimmer ist möbliert.
die Waschmaschine | práčka | Die Waschmaschine läuft gerade.
der Kühlschrank | chladnička | Die Milch steht im Kühlschrank.
der Schrank | skriňa | Der Schrank passt nicht durch die Tür.
der Wasserhahn | vodovodný kohútik | Der Wasserhahn tropft.
abwaschen | umývať riad | Wer muss heute abwaschen?
der Müll | smeti | Bring bitte den Müll raus.
der Staubsauger | vysávač | Der Staubsauger ist sehr laut.
der Nachbar | sused | Unser Nachbar hat einen Hund.
einziehen | nasťahovať sa | Wann können wir einziehen?
der Schlüssel | kľúč | Ich finde meinen Schlüssel nicht.
""",
    "pocasie": """
die Vorhersage | predpoveď počasia | Die Vorhersage für morgen ist gut.
bewölkt | zamračené | Heute ist es bewölkt.
sonnig | slnečno | Am Wochenende wird es sonnig.
der Regen | dážď | Der Regen hört bald auf.
der Schauer | prehánka | Am Nachmittag gibt es einen Schauer.
der Wolkenbruch | lejak | Nach dem Wolkenbruch war die Straße nass.
das Gewitter | búrka | Das Gewitter kommt näher.
der Blitz | blesk | Ein Blitz hat den Baum getroffen.
der Nebel | hmla | Im Nebel sieht man kaum etwas.
der Frost | mráz | In der Nacht gibt es Frost.
eiskalt | ľadový (veľmi studený) | Der Wind ist eiskalt.
mild | mierny | Der Winter war dieses Jahr mild.
schwül | dusno | Vor dem Gewitter ist es schwül.
die Brise | vánok | Am Meer weht eine leichte Brise.
der Sturm | víchrica | Der Sturm hat das Dach beschädigt.
der Schnee | sneh | Der Schnee liegt bis in den April.
die Temperatur | teplota | Die Temperatur steigt auf dreißig Grad.
unter null | pod nulou | Heute Nacht sind es zehn Grad unter null.
die Hitzewelle | vlna horúčav | Die Hitzewelle dauert schon eine Woche.
die Pfütze | mláka | Das Kind springt in die Pfütze.
""",
    "telo": """
die Schulter | rameno | Meine Schulter tut weh.
der Ellbogen | lakeť | Ich habe mir den Ellbogen gestoßen.
das Handgelenk | zápästie | Die Uhr trägt er am linken Handgelenk.
der Daumen | palec (na ruke) | Ich habe mir den Daumen verletzt.
die Brust | hrudník | Er hat Schmerzen in der Brust.
die Taille | pás (driek) | Das Kleid ist an der Taille zu eng.
die Hüfte | bedro | Oma hat eine neue Hüfte.
der Oberschenkel | stehno | Nach dem Laufen schmerzt mein Oberschenkel.
das Knie | koleno | Sie ist auf das Knie gefallen.
der Knöchel | členok | Der Knöchel ist geschwollen.
die Ferse | päta | Ich habe eine Blase an der Ferse.
die Augenbraue | obočie | Er zog eine Augenbraue hoch.
die Wimper | mihalnica | Du hast eine Wimper auf der Wange.
die Wange | líce | Sie gab ihm einen Kuss auf die Wange.
das Kinn | brada (časť tváre) | Er hat eine Narbe am Kinn.
der Hals | krk, hrdlo | Mein Hals tut weh.
die Lunge | pľúca | Rauchen schadet der Lunge.
die Leber | pečeň | Zu viel Alkohol schadet der Leber.
der Knochen | kosť | Der Knochen ist gebrochen.
die Haut | koža | Meine Haut ist sehr trocken.
""",
    "u-lekara": """
der Termin | objednanie (termín) | Ich brauche einen Termin beim Arzt.
der Hausarzt | všeobecný lekár | Gehen Sie zuerst zum Hausarzt.
das Symptom | príznak | Husten ist ein typisches Symptom.
der Schmerz | bolesť | Der Schmerz kam plötzlich.
die Halsschmerzen | bolesť hrdla | Seit gestern habe ich Halsschmerzen.
die Kopfschmerzen | bolesť hlavy | Ich habe starke Kopfschmerzen.
das Fieber | horúčka | Das Kind hat hohes Fieber.
der Husten | kašeľ | Der Husten wird nicht besser.
der Ausschlag | vyrážka | Der Ausschlag juckt sehr.
das Rezept | recept (na lieky) | Für dieses Medikament brauchen Sie ein Rezept.
die Apotheke | lekáreň | Die Apotheke hat bis acht Uhr geöffnet.
das Schmerzmittel | liek proti bolesti | Nehmen Sie ein Schmerzmittel.
die Dosis | dávka | Die Dosis steht auf der Packung.
die Nebenwirkung | vedľajší účinok | Müdigkeit ist eine häufige Nebenwirkung.
die Versichertenkarte | kartička poistenca | Haben Sie Ihre Versichertenkarte dabei?
übel | nevoľno (na vracanie) | Mir ist übel.
verstauchen | vyvrtnúť si | Man kann sich leicht den Fuß verstauchen.
geschwollen | opuchnutý | Mein Finger ist geschwollen.
die Notaufnahme | pohotovosť | Wir mussten in die Notaufnahme fahren.
sich erholen | zotaviť sa | Du musst dich gut erholen.
""",
    "oblecenie-a-moda": """
die Kleidung | oblečenie | Ich brauche neue Kleidung.
die Hose | nohavice | Die Hose ist mir zu lang.
das Hemd | košeľa | Das Hemd muss ich noch bügeln.
der Pullover | sveter | Der Pullover ist aus Wolle.
die Jacke | bunda | Zieh dir eine Jacke an!
das Kleid | šaty | Sie trägt ein rotes Kleid.
die Turnschuhe | tenisky | Meine Turnschuhe sind schmutzig.
die Größe | veľkosť | Welche Größe haben Sie?
anprobieren | vyskúšať si (oblečenie) | Möchten Sie das Kleid anprobieren?
die Umkleidekabine | skúšobná kabínka | Die Umkleidekabine ist gerade besetzt.
passen | sedieť (veľkosťou) | Die Schuhe passen mir nicht.
stehen | pristať (slušať) | Diese Farben stehen dir gut.
eng | tesný | Der Pullover ist zu eng.
weit | voľný (široký) | Die Hose ist an den Beinen weit.
tragen | mať na sebe (nosiť) | Im Büro tragen wir keine Krawatte.
sich umziehen | prezliecť sa | Ich muss mich noch umziehen.
der Rock | sukňa | Der Rock ist zu kurz.
umtauschen | vymeniť (tovar) | Kann ich die Jacke umtauschen?
""",
    "cas-a-datumy": """
die Uhr | hodiny, hodinky | Die Uhr an der Wand geht falsch.
halb drei | pol tretej | Wir treffen uns um halb drei.
Viertel vor | trištvrte na | Es ist Viertel vor acht.
Viertel nach | štvrť hodiny po | Der Zug fährt um Viertel nach neun.
die Mitternacht | polnoc | Um Mitternacht beginnt das neue Jahr.
der Mittag | poludnie | Am Mittag essen wir in der Kantine.
der Werktag | pracovný deň | Das Paket kommt am nächsten Werktag.
das Wochenende | víkend | Am Wochenende schlafe ich lange.
übermorgen | pozajtra | Wir fliegen übermorgen nach Rom.
vorgestern | predvčerom | Es hat vorgestern geschneit.
die Frist | termín (lehota) | Die Frist endet am Freitag.
die Verabredung | dohodnutá schôdzka | Ich habe heute Abend eine Verabredung.
pünktlich | načas (presný) | Sei bitte pünktlich!
sich verspäten | oneskoriť sa | Der Zug wird sich verspäten.
früh | skoro (zavčasu) | Ich stehe jeden Tag früh auf.
verschieben | odložiť (na neskôr) | Können wir das Treffen verschieben?
dauern | trvať | Wie lange wird es dauern?
bisher | doteraz | Es läuft bisher alles gut.
""",
    "cislovky": """
dreizehn | trinásť | Meine Tochter ist dreizehn Jahre alt.
dreißig | tridsať | Der Kurs hat dreißig Teilnehmer.
sechzehn | šestnásť | Er ist erst sechzehn.
siebzig | sedemdesiat | Mein Opa wird bald siebzig.
einundzwanzig | dvadsaťjeden | Die Fahrkarte kostet einundzwanzig Euro.
hundert | sto | Das kostet hundert Euro.
tausend | tisíc | In der Halle waren tausend Leute.
die Million | milión | Die Stadt hat eine Million Einwohner.
erste | prvý | Der erste Zug fährt um fünf.
zweite | druhý | Das zweite Buch ist besser.
dritte | tretí | Nehmen Sie die dritte Straße links.
siebte | siedmy | Das ist schon seine siebte Frage.
zwölfte | dvanásty | Der zwölfte Monat ist der Dezember.
die Hälfte | polovica | Die Hälfte der Gäste ist schon da.
das Viertel | štvrtina | Ein Viertel der Torte ist noch übrig.
ein paar | pár (niekoľko) | Ich bleibe nur ein paar Tage.
das Dutzend | tucet | Ein Dutzend Eier, bitte.
einmal | raz | Ich war nur einmal in Berlin.
zweimal | dvakrát | Ich trainiere zweimal pro Woche.
das Prozent | percento | Nur ein Prozent war dagegen.
""",
    "farby-a-tvary": """
die Farbe | farba | Welche Farbe hat dein Auto?
hellblau | svetlomodrý | Der Himmel ist heute hellblau.
dunkelgrün | tmavozelený | Das Sofa ist dunkelgrün.
grau | sivý | Seine Haare sind schon grau.
lila | fialový | Ihr Pullover ist lila.
braun | hnedý | Der Hund ist braun.
gelb | žltý | Die Zitrone ist gelb.
gestreift | pruhovaný | Das Hemd ist blau-weiß gestreift.
gepunktet | bodkovaný | Ihr Kleid ist gepunktet.
einfarbig | jednofarebný | Die Krawatte ist einfarbig.
bunt | pestrý (farebný) | Im Herbst sind die Blätter bunt.
das Quadrat | štvorec | Ein Quadrat hat vier gleiche Seiten.
der Kreis | kruh | Die Kinder sitzen im Kreis.
das Dreieck | trojuholník | Zeichne ein Dreieck.
das Rechteck | obdĺžnik | Das Fenster ist ein Rechteck.
rund | okrúhly | Der Tisch ist rund.
flach | plochý | Das Dach ist flach.
die Form | tvar | Die Wolke hat die Form eines Herzens.
""",
    "pracovny-pohovor": """
der Lebenslauf | životopis | Bitte schicken Sie uns Ihren Lebenslauf.
das Bewerbungsschreiben | motivačný list | Das Bewerbungsschreiben sollte kurz sein.
die Stelle | pracovné miesto | Die Stelle ist noch frei.
sich bewerben | uchádzať sa (o prácu) | Ich möchte mich um die Stelle bewerben.
der Bewerber | uchádzač | Der Bewerber kommt um zehn Uhr.
die Erfahrung | skúsenosť | Haben Sie Erfahrung im Verkauf?
die Kenntnisse | znalosti | Ihre Kenntnisse in Englisch sind sehr gut.
die Stärke | silná stránka | Meine größte Stärke ist Geduld.
die Schwäche | slabá stránka | Nennen Sie bitte eine Schwäche.
die Ausbildung | odborné vzdelanie (vyučenie) | Er hat eine Ausbildung als Koch gemacht.
die Kündigungsfrist | výpovedná lehota | Die Kündigungsfrist beträgt zwei Monate.
die Gehaltsvorstellung | platová predstava | Was ist Ihre Gehaltsvorstellung?
das Vorstellungsgespräch | pracovný pohovor | Morgen habe ich ein Vorstellungsgespräch.
die Vollzeit | plný úväzok | Ich arbeite in Vollzeit.
die Teilzeit | čiastočný úväzok | Sie arbeitet in Teilzeit.
die Probezeit | skúšobná doba | Die Probezeit dauert drei Monate.
befördern | povýšiť | Die Firma will ihn befördern.
der Arbeitgeber | zamestnávateľ | Mein Arbeitgeber zahlt das Ticket.
teamfähig | schopný pracovať v tíme | Wir suchen jemanden, der teamfähig ist.
sich freuen | tešiť sa | Wir freuen uns auf das Gespräch.
""",
    "praca-a-kancelaria": """
die Besprechung | porada | Die Besprechung beginnt um neun.
die Frist | termín (uzávierka) | Wir haben die Frist verpasst.
die Aufgabe | úloha | Diese Aufgabe ist dringend.
der Kollege | kolega | Mein Kollege ist heute krank.
der Chef | šéf | Der Chef ist auf Dienstreise.
das Personal | personál (zamestnanci) | Das Personal ist sehr freundlich.
die Schicht | zmena (pracovná) | Die Schicht endet um 22 Uhr.
die Überstunde | nadčasová hodina | Jede Überstunde wird bezahlt.
der Feierabend | koniec pracovného dňa | Um fünf habe ich Feierabend.
der Urlaub | dovolenka | Im August habe ich Urlaub.
krankgeschrieben | práceneschopný (na PN) | Sie ist seit Montag krankgeschrieben.
das Büro | kancelária | Das Büro ist im dritten Stock.
einstellen | prijať (do práce) | Die Firma will zehn Leute einstellen.
kündigen | dať výpoveď | Er möchte zum Monatsende kündigen.
der Vertrag | zmluva | Der Vertrag gilt ein Jahr.
der Bericht | správa (report) | Der Bericht muss heute fertig werden.
verantwortlich | zodpovedný | Wer ist für das Projekt verantwortlich?
das Gehalt | plat | Das Gehalt kommt am Monatsende.
""",
    "telefonovanie-a-emaily": """
Guten Tag | Dobrý deň | Guten Tag, hier ist Anna Novak.
am Apparat | pri telefóne | Ja, Novak am Apparat.
zurückrufen | zavolať späť | Kann ich Sie später zurückrufen?
dranbleiben | zostať na linke | Können Sie bitte kurz dranbleiben?
verbinden | prepojiť | Ich kann Sie gleich verbinden.
die Mailbox | odkazová schránka | Ich habe dir auf die Mailbox gesprochen.
auflegen | zavesiť (telefón) | Bitte nicht auflegen!
Können Sie das wiederholen? | Môžete to zopakovať? | Können Sie das wiederholen? Ich habe Sie nicht verstanden.
Die Verbindung ist schlecht. | Spojenie je zlé. | Ich höre Sie kaum. Die Verbindung ist schlecht.
Sehr geehrte Damen und Herren | Vážené dámy, vážení páni | Sehr geehrte Damen und Herren, ich habe eine Frage.
der Empfänger | príjemca | Der Empfänger hat die E-Mail nicht bekommen.
der Betreff | predmet (e-mailu) | Schreiben Sie das Thema in den Betreff.
der Anhang | príloha (e-mailu) | Im Anhang finden Sie die Rechnung.
antworten | odpovedať | Bitte antworten Sie bis Freitag.
weiterleiten | preposlať | Können Sie mir die E-Mail weiterleiten?
Sag mir Bescheid | Daj mi vedieť | Sag mir Bescheid, wenn du fertig bist.
Mit freundlichen Grüßen | S pozdravom | Mit freundlichen Grüßen Anna Novak
Ich freue mich auf Ihre Antwort | Teším sa na vašu odpoveď | Ich freue mich auf Ihre Antwort und wünsche Ihnen einen schönen Tag.
""",
    "peniaze-a-banka": """
das Konto | účet (v banke) | Ich möchte ein Konto eröffnen.
das Bargeld | hotovosť | Hier kann man nur mit Bargeld zahlen.
die Karte | karta | Meine Karte wurde gesperrt.
abheben | vybrať (peniaze) | Wo kann ich Geld abheben?
überweisen | previesť (peniaze) | Ich kann dir das Geld heute überweisen.
der Kontostand | zostatok na účte | Mein Kontostand ist niedrig.
die Gebühr | poplatok | Für die Karte zahlt man eine Gebühr.
das Bußgeld | pokuta | Das Bußgeld beträgt fünfzig Euro.
die Zinsen | úroky | Die Zinsen sind gestiegen.
der Kredit | úver (pôžička) | Für das Auto haben wir einen Kredit aufgenommen.
die Hypothek | hypotéka | Die Hypothek läuft noch zwanzig Jahre.
die Ersparnisse | úspory | Meine Ersparnisse reichen für die Reise.
sich leisten | dovoliť si (finančne) | Ein Haus können wir uns nicht leisten.
die Rechnung | faktúra (účet) | Die Rechnung ist noch nicht bezahlt.
die Quittung | potvrdenka (účtenka) | Ich brauche bitte eine Quittung.
die Ausgaben | výdavky | Unsere Ausgaben sind zu hoch.
der Geldautomat | bankomat | Der Geldautomat ist außer Betrieb.
sparen | šetriť | Wir sparen für eine neue Küche.
""",
    "pocitac-a-internet": """
das Benutzerkonto | používateľský účet | Mein Benutzerkonto ist gesperrt.
das Passwort | heslo | Ich habe mein Passwort vergessen.
sich anmelden | prihlásiť sa | Hier kannst du dich anmelden.
sich registrieren | zaregistrovať sa | Sie müssen sich zuerst registrieren.
die Einstellungen | nastavenia | Öffnen Sie die Einstellungen.
die Datei | súbor | Die Datei ist zu groß.
der Ordner | priečinok | Der Ordner ist leer.
herunterladen | stiahnuť | Die App kann man kostenlos herunterladen.
hochladen | nahrať (na internet) | Du kannst hier Fotos hochladen.
der Bildschirm | obrazovka | Der Bildschirm ist schwarz.
das Bildschirmfoto | snímka obrazovky | Schick mir bitte ein Bildschirmfoto.
der Browser | prehliadač | Öffne die Seite in einem anderen Browser.
der Link | odkaz | Der Link funktioniert nicht.
aktualisieren | aktualizovať | Ich muss das Programm aktualisieren.
abstürzen | spadnúť (zlyhať) | Alte Programme können leicht abstürzen.
sichern | zálohovať | Du solltest deine Daten sichern.
das Gerät | zariadenie | Schalten Sie das Gerät aus.
das Ladegerät | nabíjačka | Wo ist mein Ladegerät?
""",
    "skola": """
das Fach | predmet | Mathe ist mein liebstes Fach.
der Stundenplan | rozvrh | Der Stundenplan hängt an der Tür.
die Stunde | vyučovacia hodina | Die erste Stunde beginnt um acht.
die Pause | prestávka | In der Pause spielen wir Fußball.
die Hausaufgabe | domáca úloha | Die Hausaufgabe war schwer.
das Referat | referát | Morgen halte ich ein Referat über Wien.
der Test | písomka | Der Test dauert zwanzig Minuten.
die Prüfung | skúška | Nächste Woche habe ich eine Prüfung.
bestehen | urobiť (skúšku) | Ich möchte die Prüfung bestehen.
durchfallen | neurobiť (skúšku) | Bei dieser Prüfung kann man leicht durchfallen.
die Note | známka | Sie hat eine gute Note bekommen.
das Zeugnis | vysvedčenie | Am Freitag bekommen wir das Zeugnis.
das Halbjahr | polrok | Das erste Halbjahr ist vorbei.
der Schulleiter | riaditeľ školy | Der Schulleiter begrüßt die neuen Schüler.
der Mitschüler | spolužiak | Mein Mitschüler hilft mir in Mathe.
wiederholen | opakovať (učivo) | Vor dem Test müssen wir alles wiederholen.
die Notizen | poznámky | Kann ich deine Notizen sehen?
der Unterricht | vyučovanie | Der Unterricht endet um zwei.
das Studium | vysokoškolské štúdium | Das Studium dauert fünf Jahre.
das Stipendium | štipendium | Er hat ein Stipendium bekommen.
""",
    "zvierata": """
das Haustier | domáci miláčik | Hast du ein Haustier?
der Hund | pes | Der Hund schläft im Garten.
die Katze | mačka | Die Katze trinkt Wasser.
der Welpe | šteňa | Der Welpe ist drei Monate alt.
das Kätzchen | mačiatko | Das Kätzchen spielt mit dem Ball.
das Pferd | kôň | Das Pferd steht auf der Wiese.
die Kuh | krava | Die Kuh frisst Gras.
das Schaf | ovca | Das Schaf hat dicke Wolle.
das Schwein | prasa | Das Schwein liegt im Schlamm.
das Huhn | sliepka (kura) | Das Huhn legt jeden Tag ein Ei.
der Vogel | vták | Der Vogel singt am Morgen.
der Fisch | ryba | Der Fisch schwimmt im Teich.
die Maus | myš | Die Maus hat Angst vor der Katze.
der Bär | medveď | Im Winter schläft der Bär.
der Fuchs | líška | Der Fuchs lebt im Wald.
wild | divoký | Diese Tiere sind wild.
füttern | kŕmiť | Kannst du bitte den Hund füttern?
bellen | brechať | Nachts bellen die Hunde.
""",
    "priroda-a-zivotne-prostredie": """
die Natur | príroda | Am Wochenende sind wir gern in der Natur.
der Wald | les | Im Wald ist es ruhig.
der Berg | hora (vrch) | Der Berg ist 2000 Meter hoch.
der Fluss | rieka | Der Fluss fließt durch die Stadt.
der See | jazero | Der See ist im Winter zugefroren.
die Wiese | lúka | Auf der Wiese blühen Blumen.
das Klima | podnebie | Das Klima im Süden ist warm.
der Klimawandel | klimatická zmena | Der Klimawandel betrifft uns alle.
die Verschmutzung | znečistenie | Die Verschmutzung der Meere ist ein großes Problem.
der Abfall | odpad | Der Abfall gehört in die Tonne.
recyceln | recyklovať | Glas kann man gut recyceln.
der Mülleimer | kôš na odpad | Wirf das in den Mülleimer.
erneuerbar | obnoviteľný | Sonnenenergie ist erneuerbar.
Energie sparen | šetriť energiu | Wir müssen mehr Energie sparen.
bedroht | ohrozený (druh) | Viele Tierarten sind bedroht.
schützen | chrániť | Wir müssen die Umwelt schützen.
die Dürre | sucho | Die Dürre dauert schon drei Monate.
das Hochwasser | povodeň | Das Hochwasser hat viele Häuser beschädigt.
""",
    "sport-a-fitness": """
das Fitnessstudio | posilňovňa | Ich gehe zweimal pro Woche ins Fitnessstudio.
das Training | tréning | Das Training dauert eine Stunde.
trainieren | trénovať (cvičiť) | Wir trainieren jeden Dienstag.
das Aufwärmen | rozcvička | Das Aufwärmen ist sehr wichtig.
sich dehnen | naťahovať sa | Nach dem Laufen solltest du dich dehnen.
das Spiel | zápas (hra) | Das Spiel beginnt um sechs.
die Mannschaft | tím (mužstvo) | Unsere Mannschaft ist gut.
der Trainer | tréner | Der Trainer ist streng, aber fair.
der Spielstand | stav zápasu (skóre) | Wie ist der Spielstand?
gewinnen | vyhrať | Heute müssen wir gewinnen.
verlieren | prehrať | Niemand will verlieren.
das Unentschieden | remíza | Das Spiel endete mit einem Unentschieden.
der Schiedsrichter | rozhodca | Der Schiedsrichter zeigt die rote Karte.
die Verletzung | zranenie | Wegen einer Verletzung spielt er nicht.
die Kondition | kondícia | Meine Kondition wird langsam besser.
das Laufband | bežecký pás | Ich laufe lieber draußen als auf dem Laufband.
die Hantel | činka | Die Hantel wiegt zehn Kilo.
schwimmen | plávať | Im Sommer schwimmen wir im See.
""",
    "volny-cas-a-konicky": """
das Hobby | koníček | Mein Hobby ist Fotografieren.
die Freizeit | voľný čas | Was machst du in deiner Freizeit?
sich interessieren | zaujímať sa | Viele Kinder interessieren sich für Tiere.
ausgehen | ísť von (zabávať sa) | Am Samstag wollen wir ausgehen.
sich treffen | stretnúť sa | Wir können uns im Café treffen.
lesen | čítať | Am Abend lesen wir gern.
der Roman | román | Der Roman hat vierhundert Seiten.
zeichnen | kresliť | Meine Kinder zeichnen gern.
das Instrument | nástroj (hudobný) | Spielst du ein Instrument?
das Konzert | koncert | Das Konzert war ausverkauft.
die Serie | seriál | Die neue Serie ist spannend.
das Brettspiel | spoločenská hra | Am Abend spielen wir ein Brettspiel.
wandern | chodiť na turistiku | Im Herbst wandern wir in den Bergen.
Rad fahren | bicyklovať sa | Am Sonntag wollen wir Rad fahren.
backen | piecť | Zu Weihnachten backen wir Plätzchen.
reisen | cestovať | Wir reisen gern mit dem Zug.
sich entspannen | oddychovať (uvoľniť sa) | In der Sauna kann ich mich entspannen.
sich freuen | tešiť sa | Die Kinder freuen sich auf die Ferien.
""",
    "emocie-a-pocity": """
glücklich | šťastný | Sie ist mit ihm sehr glücklich.
froh | rád (potešený) | Ich bin froh, dass du da bist.
aufgeregt | rozrušený (natešený) | Vor der Reise bin ich immer aufgeregt.
nervös | nervózny | Vor der Prüfung war er nervös.
besorgt | ustarostený | Die Mutter ist sehr besorgt.
ängstlich | bojazlivý | Das Kind ist ein bisschen ängstlich.
wütend | nahnevaný | Warum bist du so wütend?
genervt | otrávený (podráždený) | Ich bin vom Lärm genervt.
traurig | smutný | Der Film war sehr traurig.
enttäuscht | sklamaný | Wir waren vom Essen enttäuscht.
erleichtert | s pocitom úľavy | Nach der Prüfung war ich erleichtert.
stolz | hrdý | Ich bin stolz auf dich.
verwirrt | zmätený | Ich bin jetzt ganz verwirrt.
müde | unavený | Nach der Arbeit bin ich müde.
gelangweilt | znudený | Die Schüler sehen gelangweilt aus.
einsam | osamelý | In der neuen Stadt fühlt er sich einsam.
dankbar | vďačný | Ich bin dir sehr dankbar.
aufmuntern | rozveseliť | Ein Eis wird dich aufmuntern.
""",
}

# {téma: ((slovo, preklad, veta), …)}
WORDS = {
    topic: tuple(tuple(part.strip() for part in line.split("|")) for line in text.strip().splitlines())
    for topic, text in _TEXT.items()
}
