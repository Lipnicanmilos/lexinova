"""Veľké anglické balíčky rozdelené na lekcie (services/packs.py).

Prvá lekcia každého balíčka je zadarmo, ostatné odomyká PLUS.

Riadok: slovo | preklad | veta | preklad vety. Pri frázových slovesách je heslo
bez „to" a vo vete stojí sloveso pokope a v základnom tvare: inak by z nej
nevznikla úloha na dopĺňanie (services/cloze.py). Z toho istého dôvodu má heslo
z troch a viac slov vo vete presne to isté znenie.
"""

# {balíček: [(názov lekcie, ikona, slová), …]}
_TEXT = {
    "maturita-b1": [
        ("Ľudia a vzťahy", "fa-solid fa-people-roof", """
relationship | vzťah | She has a good relationship with her parents. | So svojimi rodičmi má dobrý vzťah.
friendship | priateľstvo | A real friendship lasts for years. | Skutočné priateľstvo trvá roky.
to trust | dôverovať | You can trust me, I won't tell anyone. | Môžeš mi dôverovať, nikomu to nepoviem.
honest | úprimný | Be honest and tell me the truth. | Buď úprimný a povedz mi pravdu.
reliable | spoľahlivý | He is reliable, he always keeps his promises. | Je spoľahlivý, vždy dodrží, čo sľúbi.
generous | štedrý | My grandad is generous and often buys us presents. | Dedko je štedrý a často nám kupuje darčeky.
selfish | sebecký | Don't be selfish, share it with your sister. | Nebuď sebecký, podeľ sa so sestrou.
stubborn | tvrdohlavý | She is so stubborn that she never changes her mind. | Je taká tvrdohlavá, že nikdy nezmení názor.
polite | zdvorilý | It is polite to say thank you. | Je zdvorilé poďakovať sa.
shy | hanblivý | He is too shy to speak in front of the class. | Je príliš hanblivý na to, aby hovoril pred triedou.
patient | trpezlivý | A teacher has to be patient with children. | Učiteľ musí byť s deťmi trpezlivý.
to argue | hádať sa | We never argue about money. | Nikdy sa nehádame o peniaze.
to apologise | ospravedlniť sa | You should apologise for being late. | Mal by si sa ospravedlniť, že meškáš.
to forgive | odpustiť | I can't forgive him for that lie. | Nemôžem mu odpustiť tú lož.
to admire | obdivovať | I admire people who help others. | Obdivujem ľudí, ktorí pomáhajú iným.
to respect | vážiť si | Young people should respect the elderly. | Mladí by si mali vážiť starších ľudí.
role model | vzor | My mum is my role model. | Mojím vzorom je mama.
upbringing | výchova | A good upbringing starts at home. | Dobrá výchova sa začína doma.
peer pressure | tlak rovesníkov | Some people start smoking because of peer pressure. | Niektorí ľudia začnú fajčiť pre tlak rovesníkov.
teenager | tínedžer | The film is about a teenager who runs away from home. | Film je o tínedžerovi, ktorý utečie z domu.
"""),
        ("Škola a budúcnosť", "fa-solid fa-school", """
secondary school | stredná škola | I go to a secondary school in Nitra. | Chodím na strednú školu v Nitre.
university | univerzita | She wants to study medicine at university. | Chce študovať medicínu na univerzite.
to graduate | skončiť vysokú školu | He will graduate next summer and look for a job. | Budúce leto skončí vysokú školu a bude si hľadať prácu.
compulsory | povinný | School is compulsory until the age of sixteen. | Škola je povinná do šestnástich rokov.
optional | nepovinný, voliteľný | The Spanish course is optional, so you don't have to take it. | Kurz španielčiny je nepovinný, takže naň nemusíš chodiť.
knowledge | vedomosti | He has a good knowledge of history. | Má dobré vedomosti z histórie.
ability | schopnosť | She has the ability to learn languages quickly. | Má schopnosť učiť sa jazyky rýchlo.
career | kariéra | He started his career as a journalist. | Svoju kariéru začal ako novinár.
goal | cieľ | My goal is to speak English fluently. | Mojím cieľom je hovoriť plynule po anglicky.
to achieve | dosiahnuť | You can achieve a lot if you work hard. | Môžeš veľa dosiahnuť, ak budeš tvrdo pracovať.
opportunity | príležitosť | Studying in another country is a great opportunity. | Štúdium v inej krajine je skvelá príležitosť.
abroad | v zahraničí | Many young Slovaks want to live abroad. | Veľa mladých Slovákov chce žiť v zahraničí.
to improve | zlepšiť | I need to improve my pronunciation. | Potrebujem si zlepšiť výslovnosť.
foreign language | cudzí jazyk | Everyone should learn at least one foreign language. | Každý by sa mal naučiť aspoň jeden cudzí jazyk.
mistake | chyba | Don't be afraid to make a mistake. | Neboj sa urobiť chybu.
effort | úsilie, snaha | Learning a language takes time and effort. | Učenie sa jazyka si vyžaduje čas a úsilie.
to earn | zarábať | Doctors earn more than teachers. | Lekári zarábajú viac ako učitelia.
unemployment | nezamestnanosť | Unemployment is high in the east of the country. | Na východe krajiny je vysoká nezamestnanosť.
employer | zamestnávateľ | My employer pays for the language course. | Jazykový kurz mi platí zamestnávateľ.
employee | zamestnanec | Every employee gets a laptop from the company. | Každý zamestnanec dostane od firmy notebook.
"""),
        ("Médiá a technika", "fa-solid fa-laptop", """
news | správy | I watch the news every evening. | Každý večer pozerám správy.
newspaper | noviny | My grandfather still reads a newspaper every morning. | Dedko ešte stále každé ráno číta noviny.
headline | titulok | The headline on the front page caught my eye. | Zaujal ma titulok na prednej strane.
advertisement | reklama | There is an advertisement before every video. | Pred každým videom je reklama.
social media | sociálne siete | Teenagers spend hours on social media. | Tínedžeri trávia na sociálnych sieťach celé hodiny.
to share | zdieľať | Don't share private photos online. | Nezdieľaj súkromné fotky na internete.
addicted to | závislý od | He is addicted to computer games. | Je závislý od počítačových hier.
influence | vplyv | Parents have a big influence on their children. | Rodičia majú na svoje deti veľký vplyv.
reliable source | dôveryhodný zdroj | Check that the information comes from a reliable source. | Over si, či informácia pochádza z dôveryhodného zdroja.
fake news | falošné správy | Fake news spreads quickly on the internet. | Falošné správy sa na internete šíria rýchlo.
journalist | novinár | The journalist asked the minister a difficult question. | Novinár položil ministrovi ťažkú otázku.
privacy | súkromie | Famous people have very little privacy. | Slávni ľudia majú veľmi málo súkromia.
invention | vynález | The wheel was an important invention. | Koleso bolo dôležitým vynálezom.
to invent | vynájsť | Who invented the telephone? | Kto vynašiel telefón?
research | výskum | New research shows that sleep helps us learn. | Nový výskum ukazuje, že spánok nám pomáha učiť sa.
artificial intelligence | umelá inteligencia | Artificial intelligence can translate a text in seconds. | Umelá inteligencia dokáže preložiť text za pár sekúnd.
useful | užitočný | This app is useful for learning words. | Táto appka je užitočná na učenie slovíčok.
harmful | škodlivý | Too much sugar is harmful to your health. | Priveľa cukru je škodlivé pre zdravie.
to communicate | komunikovať | We communicate mostly by email. | Komunikujeme hlavne e-mailom.
access | prístup | Not everyone has access to the internet. | Nie každý má prístup na internet.
"""),
        ("Príroda a spoločnosť", "fa-solid fa-leaf", """
environment | životné prostredie | Plastic is bad for the environment. | Plasty škodia životnému prostrediu.
global warming | globálne otepľovanie | Global warming is melting the ice at the poles. | Globálne otepľovanie topí ľad na póloch.
to reduce | znížiť | We need to reduce the amount of plastic. | Musíme znížiť množstvo plastov.
to throw away | vyhodiť | It is a pity to throw away good food. | Je škoda vyhodiť dobré jedlo.
packaging | obaly | The shop sells food without plastic packaging. | Obchod predáva potraviny bez plastových obalov.
public transport | verejná doprava | I use public transport instead of a car. | Namiesto auta používam verejnú dopravu.
species | druh (živočícha, rastliny) | This species of bird lives only on one island. | Tento druh vtáka žije len na jednom ostrove.
to damage | poškodiť | Heavy traffic can damage old buildings. | Hustá doprava môže poškodiť staré budovy.
disaster | katastrofa | The flood was the worst natural disaster in years. | Povodeň bola najhoršou prírodnou katastrofou za celé roky.
poverty | chudoba | Millions of people live in poverty. | Milióny ľudí žijú v chudobe.
homeless | bez domova | They give hot soup to homeless people. | Ľuďom bez domova dávajú teplú polievku.
charity | dobročinná organizácia | She works for a charity that helps sick children. | Pracuje pre dobročinnú organizáciu, ktorá pomáha chorým deťom.
crime | zločinnosť, zločin | There is less crime in small towns. | V malých mestách je menšia zločinnosť.
law | zákon | Driving without a licence is against the law. | Šoférovať bez vodičského preukazu je proti zákonu.
government | vláda | The government wants to build new hospitals. | Vláda chce postaviť nové nemocnice.
citizen | občan | Every citizen over eighteen can take part in elections. | Na voľbách sa môže zúčastniť každý občan starší ako osemnásť rokov.
to vote | voliť | This year I will vote for the first time. | Tento rok budem prvýkrát voliť.
human rights | ľudské práva | The organisation fights for human rights. | Organizácia bojuje za ľudské práva.
equal | rovnaký, rovnocenný | All children should have equal chances. | Všetky deti by mali mať rovnaké šance.
minority | menšina | Hungarians are the largest minority in Slovakia. | Maďari sú najväčšou menšinou na Slovensku.
"""),
        ("Kultúra a Slovensko", "fa-solid fa-crown", """
castle | hrad | The castle stands on a hill above the town. | Hrad stojí na kopci nad mestom.
capital city | hlavné mesto | Bratislava is the capital city of Slovakia. | Bratislava je hlavné mesto Slovenska.
population | počet obyvateľov | Slovakia has a population of over five million. | Slovensko má viac ako päť miliónov obyvateľov.
border | hranica | Slovakia has a border with five countries. | Slovensko má hranicu s piatimi krajinami.
inhabitant | obyvateľ | Every inhabitant of the village knows him. | Pozná ho každý obyvateľ dediny.
cave | jaskyňa | Hundreds of bats live in the cave. | V jaskyni žijú stovky netopierov.
national park | národný park | You can't light a fire in the national park. | V národnom parku sa nesmie zakladať oheň.
spa | kúpele | My grandmother spent two weeks at a spa. | Babka strávila dva týždne v kúpeľoch.
folk music | ľudová hudba | The band plays folk music at weddings. | Kapela hráva na svadbách ľudovú hudbu.
folk costume | kroj | She danced in a beautiful folk costume. | Tancovala v krásnom kroji.
to celebrate | oslavovať | In Slovakia we celebrate Christmas on 24 December. | Na Slovensku oslavujeme Vianoce 24. decembra.
Easter | Veľká noc | Children paint eggs at Easter. | Na Veľkú noc deti maľujú vajíčka.
public holiday | štátny sviatok | The shops are closed because it is a public holiday. | Obchody sú zatvorené, lebo je štátny sviatok.
ancestor | predok | My ancestor came here from Germany. | Môj predok sem prišiel z Nemecka.
exhibition | výstava | There is an exhibition of modern art in the gallery. | V galérii je výstava moderného umenia.
performance | predstavenie | The performance starts at seven at the National Theatre. | Predstavenie sa začína o siedmej v Národnom divadle.
audience | publikum | The audience clapped for five minutes. | Publikum tlieskalo päť minút.
painting | obraz, maľba | She bought a painting of the sea. | Kúpila si obraz mora.
character | postava (v knihe, filme) | The main character is a young detective. | Hlavnou postavou je mladý detektív.
plot | dej, zápletka | The plot of the film was hard to follow. | Dej filmu sa dal ťažko sledovať.
"""),
    ],
    "praca-v-zahranici": [
        ("Nástup do práce", "fa-solid fa-handshake", """
employment contract | pracovná zmluva | Read the employment contract before you sign it. | Kým pracovnú zmluvu podpíšeš, prečítaj si ju.
wage | mzda | The wage is paid every Friday. | Mzda sa vypláca každý piatok.
hourly rate | hodinová sadzba | The hourly rate is twelve pounds. | Hodinová sadzba je dvanásť libier.
payslip | výplatná páska | Check your payslip at the end of the month. | Na konci mesiaca si skontroluj výplatnú pásku.
tax | daň | One fifth of my pay goes on tax. | Pätina môjho platu ide na daň.
net pay | čistý plat | What will my net pay be? | Aký bude môj čistý plat?
health insurance | zdravotné poistenie | Does the company pay my health insurance? | Platí mi firma zdravotné poistenie?
work permit | pracovné povolenie | Do I need a work permit in this country? | Potrebujem v tejto krajine pracovné povolenie?
employment agency | agentúra práce | I found this job through an employment agency. | K tejto práci som sa dostal cez agentúru práce.
to sign | podpísať | Please sign here and write the date. | Podpíšte sa, prosím, sem a napíšte dátum.
supervisor | nadriadený, vedúci | If you have a problem, tell your supervisor. | Ak máš problém, povedz to nadriadenému.
to start work | nastúpiť do práce | I'm ready to start work on Monday. | Do práce môžem nastúpiť v pondelok.
night shift | nočná zmena | I'm on the night shift this week. | Tento týždeň mám nočnú zmenu.
rota | rozpis zmien | Look at the rota to see when you work. | Pozri sa do rozpisu zmien, kedy pracuješ.
to clock in | zaznamenať príchod do práce | Don't forget to clock in when you arrive. | Keď prídeš, nezabudni si zaznamenať príchod.
lunch break | obedná prestávka | We have a lunch break at twelve. | O dvanástej máme obednú prestávku.
training | zaškolenie | New workers get two days of training. | Noví pracovníci majú dva dni zaškolenia.
to hand in your notice | dať výpoveď | You have to hand in your notice two weeks before you leave. | Výpoveď musíš dať dva týždne pred odchodom.
paid holiday | platená dovolenka | You get twenty-five days of paid holiday a year. | Ročne máš dvadsaťpäť dní platenej dovolenky.
reference | odporúčanie, referencia | My old boss gave me a good reference. | Bývalý šéf mi dal dobré odporúčanie.
"""),
        ("Sklad", "fa-solid fa-layer-group", """
warehouse | sklad | The warehouse is open 24 hours a day. | Sklad je otvorený 24 hodín denne.
shelf | polica, regál | Put the boxes on the top shelf. | Polož krabice na najvyššiu policu.
pallet | paleta | There are forty boxes on each pallet. | Na každej palete je štyridsať krabíc.
forklift | vysokozdvižný vozík | You need a licence to drive a forklift. | Na riadenie vysokozdvižného vozíka potrebuješ preukaz.
box | krabica | This box is too heavy for one person. | Táto krabica je pre jedného človeka priťažká.
parcel | balík | The parcel must reach the customer by Friday. | Balík sa musí dostať k zákazníkovi do piatka.
to pick | vychystávať (tovar) | You have to pick a hundred items an hour. | Za hodinu musíš vychystať sto položiek.
to pack | baliť | We pack the orders at this table. | Pri tomto stole balíme objednávky.
to label | označiť štítkom | Label every box before you send it. | Každú krabicu pred odoslaním označ štítkom.
to load | naložiť | Help me load the van, please. | Pomôž mi, prosím, naložiť dodávku.
to unload | vyložiť | First we unload the lorry, then we have a break. | Najprv vyložíme kamión, potom máme prestávku.
lorry | kamión, nákladné auto | The lorry arrives at six in the morning. | Kamión príde o šiestej ráno.
delivery | dodávka (tovaru) | We are expecting a delivery from Germany. | Čakáme dodávku z Nemecka.
stock | zásoby | We check the stock once a month. | Zásoby kontrolujeme raz za mesiac.
barcode | čiarový kód | The barcode is on the bottom of the box. | Čiarový kód je na spodku krabice.
scanner | skener, čítačka | The scanner beeps when the code is right. | Keď je kód správny, skener pípne.
loading bay | nakladacia rampa | Park the van at the loading bay. | Zaparkuj dodávku pri nakladacej rampe.
fragile | krehký | Be careful, the glasses are fragile. | Dávaj pozor, poháre sú krehké.
aisle | ulička (medzi regálmi) | You will find the item in aisle seven. | Položku nájdeš v uličke číslo sedem.
to lift | zdvihnúť, dvíhať | Bend your knees when you lift something heavy. | Keď dvíhaš niečo ťažké, pokrč kolená.
"""),
        ("Výroba", "fa-solid fa-gear", """
factory | továreň | The factory makes parts for cars. | Továreň vyrába súčiastky do áut.
production line | výrobná linka | Don't leave the production line without telling anyone. | Neodchádzaj od výrobnej linky bez toho, aby si to niekomu povedal.
conveyor belt | dopravný pás | The bottles move on a conveyor belt. | Fľaše sa posúvajú na dopravnom páse.
machine | stroj | Switch off the machine before you clean it. | Pred čistením stroj vypni.
tool | nástroj | Put every tool back in its place. | Každý nástroj odlož na jeho miesto.
screwdriver | skrutkovač | I need a smaller screwdriver for this screw. | Na túto skrutku potrebujem menší skrutkovač.
spanner | kľúč (na matice) | Use a spanner to tighten the nut. | Maticu utiahni kľúčom.
hammer | kladivo | He hit his finger with a hammer. | Udrel si prst kladivom.
drill | vŕtačka | Take the drill and make a hole here. | Vezmi vŕtačku a urob sem dieru.
spare part | náhradný diel | We are waiting for a spare part from Italy. | Čakáme na náhradný diel z Talianska.
to assemble | montovať, zložiť | We assemble doors for new cars. | Montujeme dvere do nových áut.
to repair | opraviť | The technician will repair it this afternoon. | Technik to opraví dnes popoludní.
to break down | pokaziť sa | Old machines tend to break down. | Staré stroje sa zvyknú pokaziť.
quality control | kontrola kvality | Every piece goes through quality control. | Každý kus prechádza kontrolou kvality.
fault | porucha, chyba | The technician found a fault in the engine. | Technik našiel v motore poruchu.
target | norma, plán | Our target is five hundred pieces per shift. | Naša norma je päťsto kusov za zmenu.
button | tlačidlo | Press the red button to stop the line. | Linku zastavíš červeným tlačidlom.
steel | oceľ | These parts are made of steel. | Tieto súčiastky sú z ocele.
welder | zvárač | The company is looking for an experienced welder. | Firma hľadá skúseného zvárača.
to measure | odmerať, merať | Measure it twice before you cut it. | Skôr než to odrežeš, odmeraj to dvakrát.
"""),
        ("Kuchyňa a gastro", "fa-solid fa-utensils", """
chef | šéfkuchár | The chef decides what is on the menu. | O tom, čo je na jedálnom lístku, rozhoduje šéfkuchár.
kitchen porter | pomocník v kuchyni | The kitchen porter washes the pots and pans. | Pomocník v kuchyni umýva hrnce a panvice.
dishwasher | umývačka riadu | Put the dirty plates in the dishwasher. | Daj špinavé taniere do umývačky riadu.
frying pan | panvica | Heat some oil in the frying pan. | Na panvici rozohrej trochu oleja.
saucepan | hrniec | Boil the potatoes in a saucepan. | Zemiaky uvar v hrnci.
chopping board | doska na krájanie | Cut the meat on the red chopping board. | Mäso krájaj na červenej doske na krájanie.
oven | rúra | The bread is still in the oven. | Chlieb je ešte v rúre.
tray | podnos, tácka | Carry the drinks on a tray. | Nápoje nos na podnose.
to peel | ošúpať | Peel the carrots and wash them. | Ošúp mrkvu a umy ju.
to chop | nakrájať | Chop the onion into small pieces. | Nakrájaj cibuľu na malé kúsky.
to wipe | utrieť | Wipe the table when the guests leave. | Keď hostia odídu, utri stôl.
to serve | podávať, obsluhovať | We serve breakfast until ten. | Raňajky podávame do desiatej.
to lay the table | prestrieť stôl | Don't forget to lay the table for six people. | Nezabudni prestrieť stôl pre šiestich ľudí.
raw | surový | Keep raw meat away from cooked food. | Surové mäso drž ďalej od uvareného jedla.
use-by date | dátum spotreby | Check the use-by date on the milk. | Skontroluj dátum spotreby na mlieku.
apron | zástera | Put on a clean apron before your shift. | Pred zmenou si daj čistú zásteru.
hairnet | sieťka na vlasy | Cooks with long hair must wear a hairnet. | Kuchári s dlhými vlasmi musia nosiť sieťku na vlasy.
food allergy | potravinová alergia | The guest at table four has a food allergy. | Hosť pri stole číslo štyri má potravinovú alergiu.
customer | zákazník | The customer at the bar is still waiting for his coffee. | Zákazník pri bare stále čaká na kávu.
freezer | mraznička | Put the ice cream back in the freezer. | Daj zmrzlinu späť do mrazničky.
"""),
        ("Bezpečnosť a bývanie", "fa-solid fa-shield-halved", """
safety shoes | bezpečnostná obuv | You can't come in without safety shoes. | Bez bezpečnostnej obuvi sem nemôžeš vojsť.
gloves | rukavice | Wear gloves when you work with chemicals. | Pri práci s chemikáliami nos rukavice.
helmet | prilba | Put a helmet on your head, this is a building site. | Daj si na hlavu prilbu, toto je stavba.
hi-vis vest | reflexná vesta | Wear a hi-vis vest so that drivers can see you. | Nos reflexnú vestu, aby ťa vodiči videli.
fire extinguisher | hasiaci prístroj | The fire extinguisher is next to the door. | Hasiaci prístroj je vedľa dverí.
emergency exit | núdzový východ | Don't put boxes in front of the emergency exit. | Neukladaj krabice pred núdzový východ.
first aid kit | lekárnička | There are plasters in the first aid kit. | V lekárničke sú náplasti.
accident | nehoda, úraz | Report every accident to your manager. | Každý úraz nahlás vedúcemu.
slippery | šmykľavý | The floor is wet and slippery. | Podlaha je mokrá a šmykľavá.
dangerous | nebezpečný | It is dangerous to use a broken ladder. | Používať pokazený rebrík je nebezpečné.
to watch out | dávať si pozor | You have to watch out for forklifts here. | Tu si musíš dávať pozor na vysokozdvižné vozíky.
instructions | pokyny, návod | Follow the instructions on the wall. | Riaď sa pokynmi na stene.
forbidden | zakázaný | Smoking is forbidden in the whole building. | Fajčenie je zakázané v celej budove.
accommodation | ubytovanie | The agency offers accommodation near the factory. | Agentúra ponúka ubytovanie blízko továrne.
to commute | dochádzať (do práce) | I commute an hour every day. | Každý deň dochádzam hodinu.
bus pass | predplatný lístok na autobus | A monthly bus pass is cheaper than single tickets. | Mesačný predplatný lístok na autobus je lacnejší než jednorazové lístky.
to register | zaregistrovať sa | You should register with a doctor in the first week. | V prvom týždni by si sa mal zaregistrovať u lekára.
to send money home | posielať peniaze domov | I use this app to send money home. | Cez túto appku posielam peniaze domov.
exhausted | vyčerpaný | After a twelve-hour shift I was exhausted. | Po dvanásťhodinovej zmene som bol vyčerpaný.
to complain | sťažovať sa | If they don't pay you, complain to the agency. | Ak ti nezaplatia, sťažuj sa agentúre.
"""),
    ],
    "frazove-slovesa": [
        ("Každý deň", "fa-solid fa-clock", """
wake up | zobudiť sa | I usually wake up at six. | Zvyčajne sa zobudím o šiestej.
get up | vstať | It is hard to get up on Monday morning. | V pondelok ráno je ťažké vstať.
put on | obliecť si | Put on a coat, it's cold. | Obleč si kabát, je zima.
turn on | zapnúť | Can you turn on the light? | Môžeš zapnúť svetlo?
turn off | vypnúť | Turn off the TV and go to bed. | Vypni telku a choď spať.
sit down | sadnúť si | Please sit down and wait here. | Sadnite si, prosím, a počkajte tu.
stand up | postaviť sa | The pupils stand up when the teacher comes in. | Keď vojde učiteľ, žiaci sa postavia.
lie down | ľahnúť si | I have a headache, I need to lie down. | Bolí ma hlava, potrebujem si ľahnúť.
hurry up | poponáhľať sa | Hurry up, the bus leaves in two minutes! | Poponáhľaj sa, autobus ide o dve minúty!
come back | vrátiť sa | I'll come back in an hour. | Vrátim sa o hodinu.
go away | odísť preč | Go away and leave me alone! | Choď preč a nechaj ma na pokoji!
pick up | vyzdvihnúť, zdvihnúť | I'll pick up the children from school. | Vyzdvihnem deti zo školy.
put down | položiť | Put down your phone and listen to me. | Polož telefón a počúvaj ma.
tidy up | upratať | Tidy up your room before dinner. | Pred večerou si uprac izbu.
wash up | umyť riad | You cook and I'll wash up. | Ty varíš a ja umyjem riad.
eat out | ísť sa najesť do reštaurácie | We eat out once a week. | Raz do týždňa ideme jesť do reštaurácie.
stay up | zostať dlho hore | Don't stay up late, you have school tomorrow. | Nezostávaj dlho hore, zajtra máš školu.
run out of | minúť sa (niekomu niečo) | We often run out of milk. | Často sa nám minie mlieko.
look for | hľadať | Help me look for my keys. | Pomôž mi hľadať kľúče.
throw out | vyhodiť | Throw out that old bread. | Vyhoď ten starý chlieb.
"""),
        ("Ľudia a vzťahy", "fa-solid fa-people-roof", """
get along with | vychádzať (s niekým) | I get along with my brother very well. | S bratom vychádzam veľmi dobre.
fall out | pohádať sa | They fall out every time they talk about money. | Pohádajú sa vždy, keď hovoria o peniazoch.
make up | udobriť sa | Let's make up and be friends again. | Udobrime sa a buďme zase kamaráti.
break up | rozísť sa | Did Tom and Eva really break up? | Naozaj sa Tom a Eva rozišli?
ask out | pozvať na rande | He is too shy to ask out a girl he likes. | Je príliš hanblivý na to, aby pozval na rande dievča, ktoré sa mu páči.
grow up | vyrásť | Children grow up so fast. | Deti tak rýchlo vyrastú.
bring up | vychovať | It isn't easy to bring up three children. | Nie je ľahké vychovať tri deti.
look after | postarať sa o | Can you look after the dog this weekend? | Môžeš sa cez víkend postarať o psa?
look up to | vzhliadať k | Young players look up to him. | Mladí hráči k nemu vzhliadajú.
look down on | pozerať sa zvrchu na | Never look down on people who earn less. | Nikdy sa nepozeraj zvrchu na ľudí, ktorí zarábajú menej.
count on | spoľahnúť sa na | You can always count on me. | Vždy sa na mňa môžeš spoľahnúť.
let down | sklamať | I don't want to let down my parents. | Nechcem sklamať rodičov.
calm down | upokojiť sa | Calm down and tell me what happened. | Upokoj sa a povedz mi, čo sa stalo.
open up | otvoriť sa, zdôveriť sa | It took him years to open up about his childhood. | Trvalo mu roky, kým sa zdôveril s tým, aké mal detstvo.
settle down | usadiť sa | They want to settle down and have children. | Chcú sa usadiť a mať deti.
meet up | stretnúť sa | Let's meet up after work. | Stretnime sa po práci.
come over | prísť na návštevu | Do you want to come over for dinner? | Nechceš prísť k nám na večeru?
show off | predvádzať sa | He bought that car just to show off. | To auto si kúpil len preto, aby sa predvádzal.
put up with | znášať, trpieť | I can't put up with his lies any more. | Už nedokážem znášať jeho klamstvá.
tell off | vyhrešiť | Our teacher used to tell off anyone who was late. | Náš učiteľ vždy vyhrešil každého, kto prišiel neskoro.
"""),
        ("Škola a práca", "fa-solid fa-briefcase", """
find out | zistiť | I need to find out when the exam is. | Potrebujem zistiť, kedy je skúška.
look up | vyhľadať (napr. v slovníku) | Look up the word in a dictionary. | Vyhľadaj si to slovo v slovníku.
fill in | vyplniť | Fill in this form, please. | Vyplňte, prosím, tento formulár.
hand in | odovzdať | Hand in your homework by Friday. | Odovzdajte domácu úlohu do piatka.
hand out | rozdať | The teacher will hand out the tests now. | Učiteľ teraz rozdá testy.
write down | zapísať si | Write down my number. | Zapíš si moje číslo.
go over | prejsť si, zopakovať si | Let's go over the main points once more. | Prejdime si hlavné body ešte raz.
catch up | dohnať, dobehnúť | I missed a week, so I have to catch up. | Týždeň som chýbal, takže to musím dohnať.
fall behind | zaostať | If you don't study, you will fall behind. | Ak sa nebudeš učiť, zaostaneš.
carry on | pokračovať | Carry on without me, I'll be back soon. | Pokračujte bezo mňa, hneď som späť.
take on | prijať (do práce) | The company wants to take on ten new people. | Firma chce prijať desať nových ľudí.
set up | založiť | She wants to set up her own business. | Chce si založiť vlastnú firmu.
take over | prevziať | Who will take over the company when he retires? | Kto prevezme firmu, keď pôjde do dôchodku?
put off | odložiť (na neskôr) | Don't put off your work until tomorrow. | Neodkladaj prácu na zajtra.
call off | zrušiť | They had to call off the match because of the rain. | Zápas museli zrušiť pre dážď.
bring forward | presunúť na skôr | Can we bring forward the meeting to Monday? | Môžeme poradu presunúť na skôr, už na pondelok?
work on | pracovať na | They work on the same project. | Pracujú na tom istom projekte.
burn out | vyhorieť (od práce) | Take a holiday before you burn out. | Vezmi si dovolenku, kým nevyhoríš.
log out | odhlásiť sa | Log out when you finish, other people use this computer. | Keď skončíš, odhlás sa, tento počítač používajú aj iní.
point out | upozorniť na | I'd like to point out one mistake. | Chcem upozorniť na jednu chybu.
"""),
        ("Na cestách a doma", "fa-solid fa-key", """
set off | vyraziť (na cestu) | We should set off early to avoid the traffic. | Mali by sme vyraziť skoro, aby sme sa vyhli zápcham.
get on | nastúpiť (do autobusu, vlaku) | Get on the bus and buy a ticket from the driver. | Nastúp do autobusu a kúp si lístok u vodiča.
get in | nasadnúť (do auta) | Get in the car, it's raining. | Nasadni do auta, prší.
get back | vrátiť sa domov | We get back from holiday on Sunday. | Z dovolenky sa vrátime domov v nedeľu.
see off | odprevadiť | We went to the airport to see off our friends. | Išli sme na letisko odprevadiť priateľov.
drop off | vysadiť (z auta) | I'll drop off the kids at school. | Vysadím deti pri škole.
pull over | zastaviť pri krajnici | The police told us to pull over. | Policajti nám prikázali zastaviť pri krajnici.
slow down | spomaliť | Slow down, there's a school here. | Spomaľ, je tu škola.
speed up | zrýchliť | Don't speed up on a wet road. | Na mokrej ceste nezrýchľuj.
break down | pokaziť sa (o aute) | I hope the car won't break down again. | Dúfam, že sa auto znova nepokazí.
fill up | natankovať doplna | We need to fill up before the motorway. | Pred diaľnicou musíme natankovať doplna.
look around | poobzerať si | We had an hour to look around the old town. | Mali sme hodinu na to, aby sme si poobzerali staré mesto.
stop over | zastaviť sa (cestou na noc) | We'll stop over in Vienna for one night. | Cestou sa na jednu noc zastavíme vo Viedni.
get away | vypadnúť (na dovolenku) | I want to get away for the weekend. | Na víkend chcem niekam vypadnúť.
turn down | stíšiť | Turn down the music, the baby is asleep. | Stíš hudbu, bábätko spí.
move out | odsťahovať sa | I want to move out of my parents' flat. | Chcem sa odsťahovať z bytu rodičov.
do up | zrenovovať | We want to do up the old kitchen. | Chceme zrenovovať starú kuchyňu.
lock up | zamknúť | Who will lock up the shop tonight? | Kto dnes večer zamkne obchod?
plug in | zapojiť do zásuvky | Plug in the charger. | Zapoj nabíjačku do zásuvky.
clean out | vypratať | On Saturday we'll clean out the garage. | V sobotu vypraceme garáž.
"""),
        ("Problémy a rozhodnutia", "fa-solid fa-check-circle", """
give up | vzdať sa, vzdať to | Don't give up, you're nearly there. | Nevzdávaj to, už si skoro v cieli.
deal with | riešiť, poradiť si s | I have to deal with this problem today. | Tento problém musím riešiť dnes.
sort out | dať do poriadku | We need to sort out the documents before we leave. | Pred odchodom musíme dať do poriadku doklady.
figure out | prísť na to, pochopiť | I can't figure out how it works. | Neviem prísť na to, ako to funguje.
go on | pokračovať, ísť ďalej | It can't go on like this. | Takto to nemôže ísť ďalej.
turn out | dopadnúť (nejako) | I hope everything will turn out well. | Dúfam, že všetko dobre dopadne.
come up with | vymyslieť, prísť s (nápadom) | We have to come up with a better plan. | Musíme vymyslieť lepší plán.
think over | premyslieť si | Think over my offer and call me tomorrow. | Premysli si moju ponuku a zajtra mi zavolaj.
give in | ustúpiť, povoliť | My parents will give in if I ask long enough. | Rodičia ustúpia, ak budem prosiť dosť dlho.
go through | prežiť si (niečo ťažké) | Nobody should go through this alone. | Toto by si nemal nikto prežiť sám.
get over | dostať sa z, prekonať | It took her a month to get over the flu. | Trvalo jej mesiac, kým sa dostala z chrípky.
cut down on | obmedziť | You should cut down on sugar. | Mal by si obmedziť cukor.
give away | darovať, rozdať | I want to give away my old clothes. | Svoje staré oblečenie chcem darovať.
keep on | neprestávať | Keep on trying and you will learn it. | Neprestávaj to skúšať a naučíš sa to.
break in | vlámať sa | Someone tried to break in last night. | Minulú noc sa sem niekto pokúsil vlámať.
blow up | vybuchnúť | The gas bottle could blow up. | Plynová fľaša by mohla vybuchnúť.
fall for | naletieť na | Don't fall for that trick. | Nenaleť na ten trik.
face up to | postaviť sa čelom k | You have to face up to your problems. | Musíš sa postaviť čelom k svojim problémom.
leave out | vynechať | Don't leave out any details. | Nevynechaj žiadne podrobnosti.
come across | natrafiť na | You may come across this word in a test. | Na toto slovo môžeš natrafiť v teste.
"""),
    ],
}


def _rows(text: str) -> tuple:
    return tuple(tuple(part.strip() for part in line.split("|")) for line in text.strip().splitlines())


# {balíček: [(názov lekcie, ikona, ((slovo, preklad, veta, preklad vety), …)), …]}
LESSONS = {
    pack: [(name, icon, _rows(text)) for name, icon, text in lessons]
    for pack, lessons in _TEXT.items()
}
