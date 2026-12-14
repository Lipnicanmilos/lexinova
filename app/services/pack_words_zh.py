"""Čínske slová do balíčkov (services/packs.py).

Riadok = znaky | pinyin | slovensky | veta | preklad vety. Témy majú rovnaké
kľúče ako anglické, slová sú vybrané pre štandardnú čínštinu z pevninskej Číny,
zjednodušené znaky.

Heslo na kartičke je „出发 (chūfā)": kto sa znaky len učí, bez pinyinu by slovo
neprečítal. Zátvorku appka nečíta nahlas a pri hľadaní slova vo vete ju vynechá.
Veta má na rozdiel od ostatných jazykov aj preklad, lebo zo samých znakov si
začiatočník význam nedomyslí.

Pinyin má slovníkové tóny (bù, yī), zmeny tónov vo výslovnosti nezapisuje.
Vo vete musia stáť presne tie isté znaky ako v hesle; stráži to test.
"""

_TEXT = {
    "cestovanie-a-letisko": """
出发 | chūfā | odísť, vydať sa na cestu | 我们明天早上出发。 | Zajtra ráno odchádzame.
到达 | dàodá | prísť, doraziť | 飞机六点到达北京。 | Lietadlo priletí do Pekingu o šiestej.
登机牌 | dēngjīpái | palubný lístok | 请出示您的登机牌。 | Ukážte, prosím, palubný lístok.
登机口 | dēngjīkǒu | brána (nástupná) | 请问，登机口在哪里？ | Prosím vás, kde je nástupná brána?
办理登机手续 | bànlǐ dēngjī shǒuxù | odbaviť sa (na let) | 请到柜台办理登机手续。 | Odbavte sa, prosím, pri prepážke.
行李 | xíngli | batožina | 我的行李还没到。 | Moja batožina ešte neprišla.
随身行李 | suíshēn xíngli | príručná batožina | 这是我的随身行李。 | Toto je moja príručná batožina.
晚点 | wǎndiǎn | meškať (o spoji) | 飞机晚点两个小时。 | Lietadlo mešká dve hodiny.
登机 | dēngjī | nastúpiť do lietadla | 我们现在可以登机了。 | Teraz už môžeme nastúpiť do lietadla.
靠过道的座位 | kào guòdào de zuòwèi | sedadlo pri uličke | 我想要一个靠过道的座位。 | Chcem sedadlo pri uličke.
靠窗的座位 | kào chuāng de zuòwèi | sedadlo pri okne | 你喜欢靠窗的座位吗？ | Páči sa ti sedadlo pri okne?
海关 | hǎiguān | colnica | 过海关要排队。 | Na colnici treba stáť v rade.
护照 | hùzhào | pas | 别忘了带护照！ | Nezabudni si vziať pas!
转机 | zhuǎnjī | prestúpiť na iný let | 我要在上海转机。 | Prestupujem v Šanghaji.
单程票 | dānchéngpiào | jednosmerný lístok | 我只买单程票。 | Kupujem len jednosmerný lístok.
往返票 | wǎngfǎnpiào | spiatočný lístok | 往返票多少钱？ | Koľko stojí spiatočný lístok?
降落 | jiàngluò | pristáť | 飞机十分钟后降落。 | Lietadlo pristane o desať minút.
起飞 | qǐfēi | vzlietnuť | 飞机马上起飞。 | Lietadlo hneď vzlietne.
安检 | ānjiǎn | bezpečnostná kontrola | 过安检要脱鞋吗？ | Treba sa pri bezpečnostnej kontrole vyzuť?
签证 | qiānzhèng | vízum | 去中国需要签证吗？ | Treba do Číny vízum?
""",
    "v-hoteli": """
前台 | qiántái | recepcia | 前台二十四小时有人。 | Na recepcii je niekto nepretržite.
办理入住 | bànlǐ rùzhù | ubytovať sa (pri príchode) | 您好，我要办理入住。 | Dobrý deň, chcem sa ubytovať.
退房 | tuìfáng | odhlásiť sa (uvoľniť izbu) | 我们几点要退房？ | O koľkej máme uvoľniť izbu?
单人间 | dānrénjiān | jednolôžková izba | 我想订一个单人间。 | Chcem si rezervovať jednolôžkovú izbu.
双人间 | shuāngrénjiān | dvojlôžková izba | 双人间一晚多少钱？ | Koľko stojí dvojlôžková izba na noc?
浴室 | yùshì | kúpeľňa | 浴室里没有毛巾。 | V kúpeľni nie je uterák.
房间 | fángjiān | izba | 请问，还有房间吗？ | Prosím vás, máte ešte voľnú izbu?
客满 | kèmǎn | úplne obsadený | 对不起，今天客满了。 | Prepáčte, dnes máme plno.
早餐 | zǎocān | raňajky | 房费包括早餐吗？ | Sú raňajky v cene izby?
叫醒服务 | jiàoxǐng fúwù | budenie (služba) | 我需要六点的叫醒服务。 | Potrebujem budenie o šiestej.
客房服务 | kèfáng fúwù | izbová služba | 客房服务到几点？ | Dokedy funguje izbová služba?
打扫 | dǎsǎo | upratať | 请打扫一下我的房间。 | Upracte mi, prosím, izbu.
房卡 | fángkǎ | karta (od izby) | 我的房卡打不开门。 | Moja karta neotvára dvere.
电梯 | diàntī | výťah | 电梯在左边。 | Výťah je vľavo.
一楼 | yī lóu | prízemie (v Číne prvé poschodie) | 餐厅在一楼。 | Reštaurácia je na prízemí.
押金 | yājīn | záloha | 押金要付多少？ | Akú zálohu treba zaplatiť?
毛巾 | máojīn | uterák | 请再给我一条毛巾。 | Dajte mi, prosím, ešte jeden uterák.
投诉 | tóusù | sťažovať sa | 我要投诉，房间太吵了。 | Chcem sa sťažovať, izba je príliš hlučná.
空调 | kōngtiáo | klimatizácia | 空调坏了。 | Klimatizácia je pokazená.
无线网络 | wúxiàn wǎngluò | wifi | 房间里有无线网络吗？ | Je na izbe wifi?
""",
    "v-restauracii": """
菜单 | càidān | jedálny lístok | 请给我菜单。 | Dajte mi, prosím, jedálny lístok.
服务员 | fúwùyuán | čašník, čašníčka | 这个服务员很热情。 | Tento čašník je veľmi milý.
点菜 | diǎncài | objednať si jedlo | 现在可以点菜吗？ | Môžeme si teraz objednať?
买单 | mǎidān | zaplatiť (účet) | 服务员，买单！ | Čašník, zaplatím!
筷子 | kuàizi | paličky | 我不会用筷子。 | Neviem jesť paličkami.
勺子 | sháozi | lyžica | 请给我一把勺子。 | Dajte mi, prosím, lyžicu.
米饭 | mǐfàn | ryža (varená) | 我要一碗米饭。 | Dám si misku ryže.
面条 | miàntiáo | rezance | 这家的面条很有名。 | Tunajšie rezance sú známe.
饺子 | jiǎozi | plnené taštičky | 我们点了二十个饺子。 | Objednali sme si dvadsať taštičiek.
汤 | tāng | polievka | 这个汤太咸了。 | Táto polievka je príliš slaná.
订位 | dìngwèi | rezervovať si stôl | 周末要提前订位。 | Cez víkend si treba stôl rezervovať vopred.
饿 | è | hladný | 我饿了，我们去吃饭吧。 | Mám hlad, poďme jesť.
渴 | kě | smädný | 天太热了，我很渴。 | Je veľmi teplo, mám smäd.
吃素 | chīsù | jesť vegetariánsky | 我吃素，不吃肉。 | Jem vegetariánsky, mäso nejem.
过敏 | guòmǐn | mať alergiu | 我对花生过敏。 | Mám alergiu na arašidy.
辣 | là | štipľavý | 这个菜太辣了。 | Toto jedlo je príliš štipľavé.
打包 | dǎbāo | zabaliť jedlo so sebou | 剩下的菜可以打包吗？ | Môžete nám zvyšok zabaliť?
饮料 | yǐnliào | nápoj | 您要什么饮料？ | Aký nápoj si dáte?
好吃 | hǎochī | chutný | 中国菜很好吃。 | Čínske jedlo je chutné.
干杯 | gānbēi | na zdravie (prípitok) | 来，我们干杯！ | Poďme si pripiť, na zdravie!
""",
    "v-meste-a-doprava": """
地铁 | dìtiě | metro | 坐地铁最快。 | Metrom je to najrýchlejšie.
公交车 | gōngjiāochē | autobus (mestský) | 公交车来了！ | Autobus už ide!
出租车 | chūzūchē | taxík | 我们坐出租车去吧。 | Poďme taxíkom.
火车站 | huǒchēzhàn | železničná stanica | 去火车站怎么走？ | Ako sa dostanem na železničnú stanicu?
车站 | chēzhàn | zastávka, stanica | 车站就在前面。 | Zastávka je hneď vpredu.
单程票 | dānchéngpiào | jednosmerný lístok | 我要一张去上海的单程票。 | Prosím si jednosmerný lístok do Šanghaja.
往返票 | wǎngfǎnpiào | spiatočný lístok | 往返票便宜一点。 | Spiatočný lístok je trochu lacnejší.
站台 | zhàntái | nástupište | 火车停在三号站台。 | Vlak stojí na treťom nástupišti.
换车 | huànchē | prestúpiť | 去机场要换车吗？ | Treba cestou na letisko prestupovať?
十字路口 | shízì lùkǒu | križovatka | 到了十字路口往右拐。 | Na križovatke zaboč doprava.
红绿灯 | hónglǜdēng | semafor | 在红绿灯那里停一下。 | Zastavte pri tom semafore.
往左拐 | wǎng zuǒ guǎi | zabočiť doľava | 到了前面往左拐。 | Vpredu zabočte doľava.
一直走 | yīzhí zǒu | ísť stále rovno | 一直走，五分钟就到。 | Choďte stále rovno, o päť minút ste tam.
下车 | xiàchē | vystúpiť | 我们在下一站下车。 | Vystupujeme na ďalšej zastávke.
堵车 | dǔchē | dopravná zápcha | 早上这里总是堵车。 | Ráno je tu vždy zápcha.
停车场 | tíngchēchǎng | parkovisko | 停车场已经满了。 | Parkovisko je už plné.
地图 | dìtú | mapa | 你看一下手机地图。 | Pozri si mapu v mobile.
准时 | zhǔnshí | načas | 火车很准时。 | Vlak ide načas.
""",
    "nakupovanie": """
售货员 | shòuhuòyuán | predavač, predavačka | 你去问问售货员。 | Choď sa opýtať predavačky.
试衣间 | shìyījiān | skúšobná kabínka | 试衣间在哪儿？ | Kde je skúšobná kabínka?
试穿 | shìchuān | vyskúšať si (oblečenie) | 这件衣服可以试穿吗？ | Môžem si toto vyskúšať?
尺码 | chǐmǎ | veľkosť (oblečenia) | 您穿什么尺码？ | Akú veľkosť nosíte?
合适 | héshì | akurát, vhodný | 这条裤子很合适。 | Tieto nohavice sú akurát.
小票 | xiǎopiào | pokladničný blok | 请给我小票。 | Dajte mi, prosím, blok.
打折 | dǎzhé | byť v zľave | 这双鞋打折吗？ | Sú tieto topánky v zľave?
便宜 | piányi | lacný | 这里的水果很便宜。 | Ovocie je tu lacné.
贵 | guì | drahý | 太贵了，我不买。 | Je to príliš drahé, nekúpim to.
多少钱 | duōshao qián | koľko to stojí | 请问，这个多少钱？ | Prosím vás, koľko toto stojí?
讲价 | jiǎngjià | zjednávať cenu | 在市场可以讲价。 | Na trhu sa dá zjednávať.
现金 | xiànjīn | hotovosť | 这里只收现金。 | Tu berú len hotovosť.
刷卡 | shuākǎ | platiť kartou | 我可以刷卡吗？ | Môžem platiť kartou?
手机支付 | shǒujī zhīfù | platba mobilom | 在中国，手机支付很普遍。 | V Číne je platba mobilom veľmi bežná.
找钱 | zhǎoqián | vydať (peniaze) | 您还没找钱呢。 | Ešte ste mi nevydali.
收银台 | shōuyíntái | pokladňa | 请到收银台付钱。 | Zaplaťte, prosím, pri pokladni.
购物车 | gòuwùchē | nákupný vozík | 购物车里有什么？ | Čo je v nákupnom vozíku?
退货 | tuìhuò | vrátiť tovar | 七天内可以退货。 | Tovar možno vrátiť do siedmich dní.
换货 | huànhuò | vymeniť tovar | 坏了可以换货吗？ | Dá sa pokazený tovar vymeniť?
卖完 | màiwán | vypredať | 对不起，已经卖完了。 | Prepáčte, už je vypredané.
""",
    "jedlo-a-potraviny": """
蔬菜 | shūcài | zelenina | 多吃蔬菜对身体好。 | Jesť veľa zeleniny je zdravé.
水果 | shuǐguǒ | ovocie | 夏天的水果很便宜。 | V lete je ovocie lacné.
肉 | ròu | mäso | 我不吃肉。 | Nejem mäso.
鸡肉 | jīròu | kuracie mäso | 我喜欢吃鸡肉。 | Kuracie mäso mi chutí.
牛奶 | niúnǎi | mlieko | 冰箱里还有牛奶。 | V chladničke je ešte mlieko.
鸡蛋 | jīdàn | vajce | 我早上吃两个鸡蛋。 | Ráno jem dve vajcia.
面包 | miànbāo | chlieb | 面包还是热的。 | Chlieb je ešte teplý.
豆腐 | dòufu | tofu | 豆腐是用大豆做的。 | Tofu sa robí zo sóje.
面粉 | miànfěn | múka | 做饺子需要面粉。 | Na taštičky treba múku.
土豆 | tǔdòu | zemiak | 土豆还没熟。 | Zemiaky ešte nie sú uvarené.
白菜 | báicài | čínska kapusta | 白菜可以做汤。 | Z čínskej kapusty sa dá spraviť polievka.
黄瓜 | huángguā | uhorka | 把黄瓜切成片。 | Nakrájaj uhorku na plátky.
苹果 | píngguǒ | jablko | 这个苹果很甜。 | Toto jablko je veľmi sladké.
做饭 | zuòfàn | variť | 今天晚上谁做饭？ | Kto dnes večer varí?
炒菜 | chǎocài | smažiť (vo woku) | 炒菜的时候要小心。 | Pri smažení treba dávať pozor.
蒸 | zhēng | variť v pare | 鱼要蒸十分钟。 | Rybu treba variť v pare desať minút.
酱油 | jiàngyóu | sójová omáčka | 再加一点酱油。 | Pridaj ešte trochu sójovej omáčky.
剩菜 | shèngcài | zvyšky jedla | 明天我们吃剩菜。 | Zajtra dojeme zvyšky.
甜 | tián | sladký | 这个蛋糕太甜了。 | Táto torta je príliš sladká.
盐 | yán | soľ | 汤里没放盐。 | V polievke nie je soľ.
""",
    "rodina": """
父母 | fùmǔ | rodičia | 我父母住在附近。 | Moji rodičia bývajú neďaleko.
爸爸 | bàba | otec | 我爸爸是医生。 | Môj otec je lekár.
妈妈 | māma | mama | 妈妈在做饭。 | Mama varí.
哥哥 | gēge | starší brat | 我哥哥比我大三岁。 | Môj starší brat je odo mňa o tri roky starší.
弟弟 | dìdi | mladší brat | 我弟弟还在上学。 | Môj mladší brat ešte chodí do školy.
姐姐 | jiějie | staršia sestra | 她姐姐在北京工作。 | Jej staršia sestra pracuje v Pekingu.
妹妹 | mèimei | mladšia sestra | 我妹妹今年五岁。 | Moja mladšia sestra má päť rokov.
兄弟姐妹 | xiōngdì jiěmèi | súrodenci | 你有兄弟姐妹吗？ | Máš súrodencov?
亲戚 | qīnqi | príbuzný | 过年的时候亲戚都来了。 | Na čínsky Nový rok prišli všetci príbuzní.
爷爷 | yéye | starý otec (z otcovej strany) | 爷爷每天早上打太极拳。 | Starý otec každé ráno cvičí tchaj-ťi.
奶奶 | nǎinai | stará mama (z otcovej strany) | 奶奶做的菜最好吃。 | Najlepšie varí stará mama.
叔叔 | shūshu | strýko (otcov mladší brat) | 叔叔开车来接我们。 | Strýko po nás príde autom.
阿姨 | āyí | teta (mamina sestra) | 阿姨给我买了礼物。 | Teta mi kúpila darček.
丈夫 | zhàngfu | manžel | 她丈夫很会做饭。 | Jej manžel vie výborne variť.
妻子 | qīzi | manželka | 我妻子是老师。 | Moja manželka je učiteľka.
儿子 | érzi | syn | 他们有一个儿子。 | Majú jedného syna.
女儿 | nǚ'ér | dcéra | 我女儿十三岁。 | Moja dcéra má trinásť rokov.
双胞胎 | shuāngbāotāi | dvojčatá | 他们是双胞胎。 | Sú to dvojčatá.
结婚 | jiéhūn | oženiť sa, vydať sa | 他们六月结婚。 | V júni sa budú brať.
离婚 | líhūn | rozviesť sa | 他去年离婚了。 | Vlani sa rozviedol.
""",
    "byvanie-a-domacnost": """
公寓 | gōngyù | byt | 这套公寓有三个房间。 | Tento byt má tri izby.
房东 | fángdōng | prenajímateľ | 房东住在楼下。 | Prenajímateľ býva o poschodie nižšie.
租客 | zūkè | nájomník | 新租客明天来。 | Nový nájomník príde zajtra.
房租 | fángzū | nájomné | 房租每个月付一次。 | Nájomné sa platí raz mesačne.
水电费 | shuǐdiànfèi | poplatky za vodu a elektrinu | 水电费一个月多少钱？ | Koľko sa mesačne platí za vodu a elektrinu?
厨房 | chúfáng | kuchyňa | 厨房有点小。 | Kuchyňa je trochu malá.
卧室 | wòshì | spálňa | 卧室在二楼。 | Spálňa je na prvom poschodí.
客厅 | kètīng | obývačka | 大家都在客厅看电视。 | Všetci pozerajú televíziu v obývačke.
家具 | jiājù | nábytok | 房间里没有家具。 | V izbe nie je nábytok.
洗衣机 | xǐyījī | práčka | 洗衣机坏了。 | Práčka je pokazená.
冰箱 | bīngxiāng | chladnička | 牛奶在冰箱里。 | Mlieko je v chladničke.
衣柜 | yīguì | skriňa | 把衣服放进衣柜里。 | Daj oblečenie do skrine.
水龙头 | shuǐlóngtóu | vodovodný kohútik | 水龙头漏水。 | Kohútik tečie.
洗碗 | xǐwǎn | umývať riad | 今天谁洗碗？ | Kto dnes umýva riad?
垃圾桶 | lājītǒng | smetný kôš | 垃圾桶满了。 | Smetný kôš je plný.
邻居 | línjū | sused | 我们的邻居有一只狗。 | Náš sused má psa.
搬家 | bānjiā | sťahovať sa | 我们下个月搬家。 | Budúci mesiac sa sťahujeme.
钥匙 | yàoshi | kľúč | 我找不到钥匙。 | Neviem nájsť kľúč.
""",
    "pocasie": """
天气预报 | tiānqì yùbào | predpoveď počasia | 天气预报说明天下雨。 | Podľa predpovede bude zajtra pršať.
天气 | tiānqì | počasie | 今天天气很好。 | Dnes je pekné počasie.
阴天 | yīntiān | zamračené | 今天是阴天。 | Dnes je zamračené.
晴天 | qíngtiān | slnečno, jasno | 明天是晴天。 | Zajtra bude jasno.
下雨 | xiàyǔ | pršať | 外面在下雨。 | Vonku prší.
阵雨 | zhènyǔ | prehánka | 下午有阵雨。 | Popoludní budú prehánky.
暴雨 | bàoyǔ | lejak | 昨天下了一场暴雨。 | Včera bol lejak.
打雷 | dǎléi | hrmieť | 孩子害怕打雷。 | Dieťa sa bojí, keď hrmí.
闪电 | shǎndiàn | blesk | 你看见闪电了吗？ | Videl si ten blesk?
雾 | wù | hmla | 早上雾很大。 | Ráno bola hustá hmla.
刮风 | guāfēng | fúkať (o vetre) | 今天刮风，很冷。 | Dnes fúka a je zima.
台风 | táifēng | tajfún | 台风快来了。 | Blíži sa tajfún.
下雪 | xiàxuě | snežiť | 北京冬天会下雪。 | V Pekingu v zime sneží.
冰 | bīng | ľad | 湖上有冰。 | Na jazere je ľad.
冷 | lěng | studený, zima | 外面很冷，多穿点。 | Vonku je zima, obleč sa viac.
热 | rè | horúci, teplo | 夏天太热了。 | V lete je príliš teplo.
潮湿 | cháoshī | vlhký | 南方的夏天很潮湿。 | Na juhu je leto vlhké.
温度 | wēndù | teplota | 今天的温度是三十度。 | Dnes je teplota tridsať stupňov.
零下 | língxià | pod nulou | 晚上零下五度。 | V noci je päť stupňov pod nulou.
雨伞 | yǔsǎn | dáždnik | 别忘了带雨伞。 | Nezabudni si vziať dáždnik.
""",
    "telo": """
头 | tóu | hlava | 我的头很疼。 | Veľmi ma bolí hlava.
头发 | tóufa | vlasy | 她的头发很长。 | Má dlhé vlasy.
眼睛 | yǎnjing | oko | 她的眼睛很大。 | Má veľké oči.
耳朵 | ěrduo | ucho | 兔子的耳朵很长。 | Zajac má dlhé uši.
鼻子 | bízi | nos | 天冷，我的鼻子红了。 | Je zima a mám červený nos.
嘴巴 | zuǐba | ústa | 请张开嘴巴。 | Otvorte, prosím, ústa.
牙齿 | yáchǐ | zub | 牙齿每天要刷两次。 | Zuby si treba čistiť dvakrát denne.
脖子 | bózi | krk | 长颈鹿的脖子很长。 | Žirafa má dlhý krk.
喉咙 | hóulóng | hrdlo | 我的喉咙很疼。 | Veľmi ma bolí hrdlo.
肩膀 | jiānbǎng | rameno | 他的肩膀很宽。 | Má široké ramená.
胳膊 | gēbo | ruka (od ramena po zápästie) | 他的胳膊断了。 | Má zlomenú ruku.
手 | shǒu | ruka (od zápästia po prsty) | 吃饭前要洗手。 | Pred jedlom si treba umyť ruky.
手指 | shǒuzhǐ | prst (na ruke) | 我切到手指了。 | Porezalo ma na prste.
胸口 | xiōngkǒu | hrudník | 他的胸口很疼。 | Veľmi ho bolí na hrudníku.
后背 | hòubèi | chrbát | 我的后背很酸。 | Mám ubolený chrbát.
肚子 | dùzi | brucho | 我肚子疼。 | Bolí ma brucho.
腿 | tuǐ | noha (celá) | 跑步以后腿很酸。 | Po behu ma bolia nohy.
膝盖 | xīgài | koleno | 她摔伤了膝盖。 | Pri páde si poranila koleno.
脚 | jiǎo | chodidlo, noha | 鞋太小，我的脚很疼。 | Topánky sú malé, bolia ma nohy.
皮肤 | pífū | koža | 冬天皮肤很干。 | V zime je koža suchá.
""",
    "u-lekara": """
医院 | yīyuàn | nemocnica | 医院离这里不远。 | Nemocnica nie je odtiaľto ďaleko.
医生 | yīshēng | lekár | 你应该去看医生。 | Choď radšej k lekárovi.
挂号 | guàhào | zaregistrovať sa u lekára | 看病要先挂号。 | U lekára sa treba najprv zaregistrovať.
生病 | shēngbìng | ochorieť | 他生病了，没来上班。 | Ochorel a neprišiel do práce.
症状 | zhèngzhuàng | príznak | 你有什么症状？ | Aké máš príznaky?
疼 | téng | bolieť | 你哪儿疼？ | Kde ťa bolí?
感冒 | gǎnmào | prechladnúť, nádcha | 我感冒了。 | Mám nádchu.
头疼 | tóuténg | bolesť hlavy | 我从昨天开始头疼。 | Od včera ma bolí hlava.
发烧 | fāshāo | mať horúčku | 孩子发烧了。 | Dieťa má horúčku.
咳嗽 | késou | kašlať | 他晚上一直咳嗽。 | V noci stále kašle.
流鼻涕 | liú bítì | tečie z nosa | 我流鼻涕，没有发烧。 | Tečie mi z nosa, horúčku nemám.
拉肚子 | lā dùzi | mať hnačku | 他吃坏了东西，拉肚子。 | Zjedol niečo zlé a má hnačku.
恶心 | ěxin | je mi zle od žalúdka | 我坐船会恶心。 | Na lodi mi býva zle.
药 | yào | liek | 这个药一天吃三次。 | Tento liek sa užíva trikrát denne.
药店 | yàodiàn | lekáreň | 附近有药店吗？ | Je nablízku lekáreň?
处方 | chǔfāng | recept (na lieky) | 买这个药要处方。 | Na tento liek treba recept.
打针 | dǎzhēn | dostať injekciu | 我最怕打针。 | Najviac sa bojím injekcie.
急诊 | jízhěn | pohotovosť | 我们晚上去了急诊。 | Večer sme išli na pohotovosť.
休息 | xiūxi | oddychovať | 你需要多休息。 | Potrebuješ viac oddychovať.
康复 | kāngfù | vyzdravieť | 祝你早日康复！ | Prajem ti skoré uzdravenie!
""",
    "oblecenie-a-moda": """
衣服 | yīfu | oblečenie | 我想买新衣服。 | Chcem si kúpiť nové oblečenie.
裤子 | kùzi | nohavice | 这条裤子太长了。 | Tieto nohavice sú príliš dlhé.
衬衫 | chènshān | košeľa | 他穿着白衬衫。 | Má na sebe bielu košeľu.
毛衣 | máoyī | sveter | 这件毛衣很暖和。 | Tento sveter je teplý.
外套 | wàitào | bunda, kabát | 外面冷，穿上外套吧。 | Vonku je zima, obleč si bundu.
裙子 | qúnzi | sukňa | 这条裙子太短了。 | Táto sukňa je príliš krátka.
连衣裙 | liányīqún | šaty | 她穿着红色的连衣裙。 | Má na sebe červené šaty.
帽子 | màozi | čiapka, klobúk | 冬天要戴帽子。 | V zime treba nosiť čiapku.
鞋子 | xiézi | topánky | 你的鞋子很脏。 | Máš špinavé topánky.
运动鞋 | yùndòngxié | tenisky | 跑步要穿运动鞋。 | Na behanie treba tenisky.
袜子 | wàzi | ponožky | 我少了一只袜子。 | Chýba mi jedna ponožka.
手套 | shǒutào | rukavice | 太冷了，戴上手套。 | Je veľká zima, daj si rukavice.
围巾 | wéijīn | šál | 这条围巾是妈妈送的。 | Tento šál mám od mamy.
皮带 | pídài | opasok | 没有皮带，裤子会掉。 | Bez opaska nohavice padajú.
穿 | chuān | obliecť si, mať na sebe | 今天我穿什么？ | Čo si dnes oblečiem?
脱 | tuō | vyzliecť si, vyzuť si | 进门请脱鞋。 | Pri vstupe sa, prosím, vyzujte.
换衣服 | huàn yīfu | prezliecť sa | 等一下，我换衣服。 | Počkaj chvíľu, prezlečiem sa.
漂亮 | piàoliang | pekný | 你的裙子真漂亮！ | Máš naozaj peknú sukňu!
""",
    "cas-a-datumy": """
现在 | xiànzài | teraz | 现在几点？ | Koľko je teraz hodín?
小时 | xiǎoshí | hodina (60 minút) | 这部电影有两个小时。 | Tento film má dve hodiny.
分钟 | fēnzhōng | minúta | 再等五分钟。 | Počkaj ešte päť minút.
一刻 | yī kè | štvrťhodina | 现在八点一刻。 | Je osem hodín a pätnásť minút.
半 | bàn | pol | 我们三点半见。 | Stretneme sa o pol štvrtej.
早上 | zǎoshang | ráno | 我早上六点起床。 | Ráno vstávam o šiestej.
中午 | zhōngwǔ | poludnie | 我们中午在食堂吃饭。 | Na poludnie jeme v jedálni.
晚上 | wǎnshang | večer | 你晚上有空吗？ | Máš večer čas?
昨天 | zuótiān | včera | 昨天很冷。 | Včera bola zima.
今天 | jīntiān | dnes | 今天几号？ | Koľkého je dnes?
明天 | míngtiān | zajtra | 明天我不上班。 | Zajtra nejdem do práce.
后天 | hòutiān | pozajtra | 我们后天去上海。 | Pozajtra ideme do Šanghaja.
星期一 | xīngqīyī | pondelok | 星期一我很忙。 | V pondelok mám veľa práce.
周末 | zhōumò | víkend | 周末你做什么？ | Čo robíš cez víkend?
生日 | shēngrì | narodeniny | 我的生日在五月。 | Narodeniny mám v máji.
迟到 | chídào | prísť neskoro | 对不起，我迟到了。 | Prepáčte, že idem neskoro.
已经 | yǐjīng | už | 已经很晚了。 | Už je neskoro.
日期 | rìqī | dátum | 请写上日期。 | Napíšte, prosím, dátum.
""",
    "cislovky": """
一 | yī | jeden | 桌子上有一个苹果。 | Na stole je jedno jablko.
二 | èr | dva (pri počítaní) | 二加三等于五。 | Dva plus tri je päť.
两 | liǎng | dva (kusy, ľudia) | 我有两个孩子。 | Mám dve deti.
三 | sān | tri | 我学了三年中文了。 | Čínštinu sa učím tri roky.
四 | sì | štyri | 一年有四个季节。 | Rok má štyri ročné obdobia.
五 | wǔ | päť | 我们一周工作五天。 | Pracujeme päť dní v týždni.
六 | liù | šesť | 我每天六点起床。 | Každý deň vstávam o šiestej.
七 | qī | sedem | 一个星期有七天。 | Týždeň má sedem dní.
八 | bā | osem | 很多中国人喜欢八这个数字。 | Veľa Číňanov má rado číslo osem.
九 | jiǔ | deväť | 商店九点开门。 | Obchod otvárajú o deviatej.
十 | shí | desať | 等我十分钟。 | Počkaj na mňa desať minút.
一百 | yī bǎi | sto | 这本书一百块钱。 | Táto kniha stojí sto jüanov.
一千 | yī qiān | tisíc | 一公里是一千米。 | Kilometer je tisíc metrov.
一万 | yī wàn | desaťtisíc | 这里住着一万人。 | Žije tu desaťtisíc ľudí.
零 | líng | nula | 一减一等于零。 | Jeden mínus jeden je nula.
第一 | dì yī | prvý | 这是我第一次来中国。 | V Číne som prvýkrát.
第二 | dì èr | druhý | 第二天我们去了长城。 | Na druhý deň sme išli na Čínsky múr.
一半 | yībàn | polovica | 一半的学生没来。 | Polovica študentov neprišla.
几 | jǐ | koľko (do desať) | 你家有几口人？ | Koľkí ste v rodine?
多少 | duōshao | koľko (hocijaký počet) | 你们学校有多少学生？ | Koľko žiakov má vaša škola?
""",
    "farby-a-tvary": """
颜色 | yánsè | farba | 你喜欢什么颜色？ | Aká farba sa ti páči?
红色 | hóngsè | červený | 在中国，红色代表好运。 | Červená v Číne znamená šťastie.
蓝色 | lánsè | modrý | 他的车是蓝色的。 | Jeho auto je modré.
绿色 | lǜsè | zelený | 树叶是绿色的。 | Listy stromov sú zelené.
黄色 | huángsè | žltý | 香蕉是黄色的。 | Banán je žltý.
白色 | báisè | biely | 雪是白色的。 | Sneh je biely.
黑色 | hēisè | čierny | 我有一只黑色的猫。 | Mám čiernu mačku.
灰色 | huīsè | sivý | 今天的天空是灰色的。 | Obloha je dnes sivá.
棕色 | zōngsè | hnedý | 这只熊是棕色的。 | Tento medveď je hnedý.
紫色 | zǐsè | fialový | 葡萄是紫色的。 | Hrozno je fialové.
粉色 | fěnsè | ružový | 她的房间是粉色的。 | Jej izba je ružová.
浅蓝色 | qiǎnlánsè | svetlomodrý | 他的衬衫是浅蓝色的。 | Jeho košeľa je svetlomodrá.
深绿色 | shēnlǜsè | tmavozelený | 沙发是深绿色的。 | Gauč je tmavozelený.
圆形 | yuánxíng | kruh | 盘子是圆形的。 | Tanier má tvar kruhu.
正方形 | zhèngfāngxíng | štvorec | 正方形有四条一样长的边。 | Štvorec má štyri rovnako dlhé strany.
长方形 | chángfāngxíng | obdĺžnik | 门是长方形的。 | Dvere majú tvar obdĺžnika.
三角形 | sānjiǎoxíng | trojuholník | 请画一个三角形。 | Nakreslite, prosím, trojuholník.
形状 | xíngzhuàng | tvar | 这朵云的形状像一颗心。 | Tento oblak má tvar srdca.
""",
    "pracovny-pohovor": """
简历 | jiǎnlì | životopis | 请把您的简历发给我们。 | Pošlite nám, prosím, váš životopis.
面试 | miànshì | pracovný pohovor | 我明天有一个面试。 | Zajtra mám pohovor.
工作 | gōngzuò | práca | 他在找工作。 | Hľadá si prácu.
职位 | zhíwèi | pracovné miesto | 这个职位还空着吗？ | Je toto miesto ešte voľné?
申请 | shēnqǐng | uchádzať sa, žiadať | 我想申请这份工作。 | Chcem sa uchádzať o túto prácu.
经验 | jīngyàn | skúsenosť | 您有销售经验吗？ | Máte skúsenosti s predajom?
能力 | nénglì | schopnosť | 他的工作能力很强。 | V práci je veľmi schopný.
优点 | yōudiǎn | silná stránka | 我的优点是有耐心。 | Moja silná stránka je trpezlivosť.
缺点 | quēdiǎn | slabá stránka | 你的缺点是什么？ | Aká je tvoja slabá stránka?
学历 | xuélì | dosiahnuté vzdelanie | 这个工作对学历有要求。 | Na túto prácu treba určité vzdelanie.
毕业 | bìyè | skončiť školu | 我去年大学毕业。 | Vysokú školu mám skončenú od minulého roka.
工资 | gōngzī | plat | 您希望工资是多少？ | Aký plat očakávate?
全职 | quánzhí | na plný úväzok | 我想找全职工作。 | Hľadám prácu na plný úväzok.
兼职 | jiānzhí | brigáda, čiastočný úväzok | 她在咖啡馆做兼职。 | Brigáduje v kaviarni.
试用期 | shìyòngqī | skúšobná doba | 试用期是三个月。 | Skúšobná doba je tri mesiace.
公司 | gōngsī | firma | 我们公司有五十个人。 | Naša firma má päťdesiat ľudí.
老板 | lǎobǎn | šéf, majiteľ | 老板对我很满意。 | Šéf je so mnou spokojný.
团队 | tuánduì | tím | 我喜欢在团队里工作。 | Práca v tíme ma baví.
会说 | huì shuō | vedieť hovoriť (jazykom) | 您会说几种语言？ | Koľkými jazykmi hovoríte?
录用 | lùyòng | prijať (do práce) | 恭喜，您被录用了！ | Gratulujem, prijali sme vás!
""",
    "praca-a-kancelaria": """
上班 | shàngbān | ísť do práce, byť v práci | 我九点上班。 | Do práce chodím na deviatu.
下班 | xiàbān | skončiť v práci | 你几点下班？ | O koľkej končíš v práci?
加班 | jiābān | robiť nadčas | 今天又要加班。 | Dnes treba zase robiť nadčas.
开会 | kāihuì | mať poradu | 我们十点开会。 | O desiatej máme poradu.
任务 | rènwu | úloha | 这个任务很急。 | Táto úloha je súrna.
截止日期 | jiézhǐ rìqī | termín (uzávierka) | 截止日期是星期五。 | Termín je v piatok.
同事 | tóngshì | kolega, kolegyňa | 我的同事生病了。 | Môj kolega je chorý.
经理 | jīnglǐ | vedúci, manažér | 经理不在办公室。 | Vedúci nie je v kancelárii.
出差 | chūchāi | ísť na služobnú cestu | 我下周去广州出差。 | Budúci týždeň idem na služobnú cestu do Kantonu.
请假 | qǐngjià | vziať si voľno | 我明天想请假。 | Zajtra si chcem vziať voľno.
假期 | jiàqī | dovolenka, prázdniny | 假期你去哪儿？ | Kam ideš na dovolenku?
病假 | bìngjià | práceneschopnosť (PN) | 她从星期一开始休病假。 | Od pondelka je na PN.
办公室 | bàngōngshì | kancelária | 办公室在三楼。 | Kancelária je na druhom poschodí.
合同 | hétong | zmluva | 请在合同上签字。 | Podpíšte, prosím, zmluvu.
报告 | bàogào | správa (report) | 我今天要写完报告。 | Dnes musím dopísať správu.
负责 | fùzé | mať na starosti | 谁负责这个项目？ | Kto má na starosti tento projekt?
辞职 | cízhí | dať výpoveď (odísť) | 他上个月辞职了。 | Minulý mesiac dal výpoveď.
打印机 | dǎyìnjī | tlačiareň | 打印机没有纸了。 | V tlačiarni nie je papier.
""",
    "telefonovanie-a-emaily": """
喂 | wéi | haló (do telefónu) | 喂，请问王老师在吗？ | Haló, prosím vás, je tam učiteľ Wang?
打电话 | dǎ diànhuà | telefonovať | 我晚上给你打电话。 | Večer ti zavolám.
接电话 | jiē diànhuà | zdvihnúť telefón | 他没接电话。 | Nezdvihol telefón.
回电话 | huí diànhuà | zavolať späť | 请给我回电话。 | Zavolajte mi, prosím, späť.
请稍等 | qǐng shāo děng | počkajte chvíľu, prosím | 请稍等，我去叫他。 | Počkajte chvíľu, prosím, zavolám ho.
您找哪位 | nín zhǎo nǎ wèi | s kým chcete hovoriť | 您好，您找哪位？ | Dobrý deň, s kým chcete hovoriť?
号码 | hàomǎ | číslo (telefónne) | 你的手机号码是多少？ | Aké máš číslo na mobil?
打错 | dǎcuò | vytočiť zlé číslo | 对不起，您打错了。 | Prepáčte, máte zlé číslo.
占线 | zhànxiàn | obsadená linka | 他的电话一直占线。 | Má stále obsadené.
信号 | xìnhào | signál | 这里信号不好。 | Je tu slabý signál.
再说一遍 | zài shuō yī biàn | povedať ešte raz | 请您再说一遍。 | Povedzte to, prosím, ešte raz.
短信 | duǎnxìn | správa SMS | 我给你发了短信。 | Na mobil som ti poslal správu.
邮件 | yóujiàn | e-mail | 你收到我的邮件了吗？ | Prišiel ti môj e-mail?
附件 | fùjiàn | príloha (e-mailu) | 附件打不开。 | Príloha sa nedá otvoriť.
主题 | zhǔtí | predmet (e-mailu) | 这封信没有主题。 | Táto správa nemá predmet.
回复 | huífù | odpovedať (písomne) | 请在星期五以前回复。 | Odpovedzte, prosím, do piatka.
转发 | zhuǎnfā | preposlať | 你能转发给我吗？ | Môžeš mi to preposlať?
尊敬的 | zūnjìng de | vážený (oslovenie) | 尊敬的王先生，您好！ | Vážený pán Wang, dobrý deň!
""",
    "peniaze-a-banka": """
银行 | yínháng | banka | 银行几点关门？ | O koľkej zatvárajú banku?
账户 | zhànghù | účet (v banke) | 我想开一个账户。 | Chcem si otvoriť účet.
现金 | xiànjīn | hotovosť | 我身上没有现金。 | Nemám pri sebe hotovosť.
银行卡 | yínhángkǎ | platobná karta | 我的银行卡丢了。 | Stratila sa mi karta.
取钱 | qǔqián | vybrať peniaze | 我去取钱，等我一下。 | Idem vybrať peniaze, počkaj na mňa.
存钱 | cúnqián | odkladať si peniaze | 我每个月都存钱。 | Každý mesiac si odkladám peniaze.
转账 | zhuǎnzhàng | previesť peniaze | 我今天给你转账。 | Dnes ti prevediem peniaze.
余额 | yú'é | zostatok na účte | 我想查一下余额。 | Chcem si pozrieť zostatok na účte.
手续费 | shǒuxùfèi | poplatok (v banke) | 银行收手续费吗？ | Berie si banka poplatok?
罚款 | fákuǎn | pokuta | 车停在这里会被罚款。 | Za auto odstavené na tomto mieste hrozí pokuta.
利息 | lìxī | úrok | 现在的利息很低。 | Teraz sú úroky nízke.
贷款 | dàikuǎn | pôžička | 我们想申请贷款。 | Chceme požiadať o pôžičku.
借 | jiè | požičať, požičať si | 我可以借一点钱吗？ | Môžem si požičať trochu peňazí?
还钱 | huán qián | vrátiť peniaze | 你什么时候还钱？ | Kedy vrátiš peniaze?
账单 | zhàngdān | účet (na zaplatenie) | 账单还没付。 | Účet ešte nie je zaplatený.
人民币 | rénmínbì | čínska mena (jüan) | 我想换人民币。 | Chcem si vymeniť peniaze na jüany.
取款机 | qǔkuǎnjī | bankomat | 取款机坏了。 | Bankomat je pokazený.
省钱 | shěngqián | šetriť peniaze | 自己做饭可以省钱。 | Keď si varíš doma, ušetríš.
""",
    "pocitac-a-internet": """
电脑 | diànnǎo | počítač | 我的电脑很慢。 | Môj počítač je pomalý.
手机 | shǒujī | mobil | 我的手机没电了。 | Vybil sa mi mobil.
密码 | mìmǎ | heslo | 我忘了密码。 | Nepamätám si heslo.
用户名 | yònghùmíng | používateľské meno | 请输入用户名。 | Zadajte, prosím, používateľské meno.
登录 | dēnglù | prihlásiť sa | 用邮箱就能登录。 | Prihlásiť sa dá e-mailom.
注册 | zhùcè | zaregistrovať sa | 你要先注册。 | Najprv sa musíš zaregistrovať.
设置 | shèzhì | nastavenia | 请打开手机的设置。 | Otvorte, prosím, nastavenia mobilu.
文件 | wénjiàn | súbor | 这个文件太大了。 | Tento súbor je príliš veľký.
文件夹 | wénjiànjiā | priečinok | 这个文件夹是空的。 | Tento priečinok je prázdny.
下载 | xiàzài | stiahnuť | 这个应用可以免费下载。 | Táto aplikácia sa dá stiahnuť zadarmo.
上传 | shàngchuán | nahrať (na internet) | 照片正在上传。 | Fotky sa práve nahrávajú.
屏幕 | píngmù | obrazovka | 手机屏幕碎了。 | Obrazovka mobilu je rozbitá.
截图 | jiétú | snímka obrazovky | 请发给我一张截图。 | Pošli mi, prosím, snímku obrazovky.
链接 | liànjiē | odkaz | 这个链接打不开。 | Tento odkaz sa nedá otvoriť.
更新 | gēngxīn | aktualizovať | 软件需要更新。 | Program treba aktualizovať.
保存 | bǎocún | uložiť | 别忘了保存文件。 | Nezabudni uložiť súbor.
上网 | shàngwǎng | byť na internete | 我晚上喜欢上网。 | Večer bývam na internete.
充电器 | chōngdiànqì | nabíjačka | 我的充电器在哪儿？ | Kde je moja nabíjačka?
""",
    "skola": """
学校 | xuéxiào | škola | 学校离我家很近。 | Škola je blízko nášho domu.
老师 | lǎoshī | učiteľ, učiteľka | 老师，我有一个问题。 | Pani učiteľka, mám otázku.
学生 | xuésheng | žiak, študent | 我们班有三十个学生。 | V našej triede je tridsať žiakov.
同学 | tóngxué | spolužiak | 我的同学帮助我。 | Môj spolužiak mi pomáha.
上课 | shàngkè | mať vyučovanie | 我们八点上课。 | Vyučovanie máme od ôsmej.
下课 | xiàkè | skončiť vyučovanie | 下课以后我们去踢足球。 | Po vyučovaní ideme hrať futbal.
课程表 | kèchéngbiǎo | rozvrh | 课程表在墙上。 | Rozvrh je na stene.
作业 | zuòyè | domáca úloha | 我还没做完作业。 | Ešte nemám hotovú domácu úlohu.
考试 | kǎoshì | skúška | 下星期有考试。 | Budúci týždeň je skúška.
及格 | jígé | prejsť na skúške | 太好了，我及格了！ | Super, skúška mi vyšla!
成绩 | chéngjì | známky, výsledky | 她的成绩很好。 | Má dobré známky.
复习 | fùxí | opakovať (učivo) | 考试以前要复习。 | Pred skúškou treba opakovať.
练习 | liànxí | precvičovať | 我每天练习写字。 | Každý deň precvičujem písanie.
汉字 | hànzì | čínsky znak | 这个汉字怎么读？ | Ako sa číta tento znak?
课本 | kèběn | učebnica | 请打开课本。 | Otvorte si, prosím, učebnicu.
词典 | cídiǎn | slovník | 我用手机词典。 | Používam slovník v mobile.
教室 | jiàoshì | učebňa, trieda | 教室里很安静。 | V triede je ticho.
校长 | xiàozhǎng | riaditeľ školy | 校长欢迎新学生。 | Riaditeľ víta nových žiakov.
大学 | dàxué | univerzita | 她在大学学习历史。 | Na univerzite študuje históriu.
奖学金 | jiǎngxuéjīn | štipendium | 他拿到了奖学金。 | Dostal štipendium.
""",
    "zvierata": """
宠物 | chǒngwù | domáci miláčik | 你家有宠物吗？ | Máte doma domáceho miláčika?
狗 | gǒu | pes | 狗在院子里睡觉。 | Pes spí na dvore.
猫 | māo | mačka | 猫喜欢睡觉。 | Mačky rady spia.
兔子 | tùzi | zajac, králik | 兔子有长耳朵。 | Zajac má dlhé uši.
鸟 | niǎo | vták | 鸟在树上唱歌。 | Vták spieva na strome.
鱼 | yú | ryba | 鱼在水里游。 | Ryba pláva vo vode.
马 | mǎ | kôň | 你会骑马吗？ | Vieš jazdiť na koni?
牛 | niú | krava, býk | 牛在吃草。 | Krava sa pasie.
羊 | yáng | ovca, koza | 山上有很多羊。 | Na kopci je veľa oviec.
猪 | zhū | prasa | 猪很聪明。 | Prasa je veľmi múdre.
鸡 | jī | sliepka | 鸡每天下一个蛋。 | Sliepka znesie každý deň vajce.
老鼠 | lǎoshǔ | myš, potkan | 猫在抓老鼠。 | Mačka chytá myš.
老虎 | lǎohǔ | tiger | 老虎是很危险的动物。 | Tiger je veľmi nebezpečné zviera.
熊猫 | xióngmāo | panda | 熊猫喜欢吃竹子。 | Pandy rady jedia bambus.
猴子 | hóuzi | opica | 猴子爱吃香蕉。 | Opice majú rady banány.
龙 | lóng | drak | 龙在中国文化里很重要。 | Drak je v čínskej kultúre dôležitý.
动物园 | dòngwùyuán | zoologická záhrada | 我们周日去动物园。 | V nedeľu ideme do zoo.
喂 | wèi | kŕmiť | 你喂狗了吗？ | Dostal už pes najesť?
""",
    "priroda-a-zivotne-prostredie": """
大自然 | dàzìrán | príroda | 我喜欢大自然。 | Príroda sa mi páči.
森林 | sēnlín | les | 森林里很安静。 | V lese je ticho.
山 | shān | hora | 山上有雪。 | Na hore je sneh.
河 | hé | rieka | 这条河很长。 | Táto rieka je dlhá.
湖 | hú | jazero | 冬天湖会结冰。 | V zime jazero zamrzne.
海 | hǎi | more | 我想去看海。 | Chcem ísť k moru.
树 | shù | strom | 门前有一棵大树。 | Pred dverami je veľký strom.
花 | huā | kvet | 春天花都开了。 | Na jar všetky kvety rozkvitli.
草地 | cǎodì | lúka, trávnik | 孩子们在草地上玩。 | Deti sa hrajú na trávniku.
气候 | qìhòu | podnebie | 南方的气候很温暖。 | Na juhu je teplé podnebie.
气候变化 | qìhòu biànhuà | klimatická zmena | 气候变化影响每个人。 | Klimatická zmena sa týka každého.
污染 | wūrǎn | znečistenie | 这条河的污染很严重。 | Znečistenie tejto rieky je vážne.
空气 | kōngqì | vzduch | 山里的空气很好。 | V horách je dobrý vzduch.
垃圾 | lājī | odpad | 请不要乱扔垃圾。 | Neodhadzujte, prosím, odpad.
回收 | huíshōu | recyklovať | 玻璃可以回收。 | Sklo sa dá recyklovať.
保护 | bǎohù | chrániť | 我们要保护动物。 | Musíme chrániť zvieratá.
环境 | huánjìng | životné prostredie | 我们都要爱护环境。 | Všetci musíme šetriť životné prostredie.
洪水 | hóngshuǐ | povodeň | 洪水冲坏了很多房子。 | Povodeň poškodila veľa domov.
""",
    "sport-a-fitness": """
运动 | yùndòng | šport, športovať | 你喜欢什么运动？ | Aký šport sa ti páči?
健身房 | jiànshēnfáng | posilňovňa | 我一周去两次健身房。 | Do posilňovne chodím dvakrát týždenne.
跑步 | pǎobù | behať | 我每天早上跑步。 | Každé ráno behám.
游泳 | yóuyǒng | plávať | 夏天我们去湖里游泳。 | V lete chodíme plávať do jazera.
足球 | zúqiú | futbal | 我弟弟喜欢踢足球。 | Môj mladší brat rád hrá futbal.
篮球 | lánqiú | basketbal | 我们下课后打篮球。 | Po škole hráme basketbal.
乒乓球 | pīngpāngqiú | stolný tenis | 乒乓球在中国很流行。 | Stolný tenis je v Číne veľmi obľúbený.
羽毛球 | yǔmáoqiú | bedminton | 我们去公园打羽毛球吧。 | Poďme do parku hrať bedminton.
太极拳 | tàijíquán | tchaj-ťi | 很多老人打太极拳。 | Veľa starších ľudí cvičí tchaj-ťi.
骑自行车 | qí zìxíngchē | bicyklovať sa | 我骑自行车上班。 | Do práce chodím na bicykli.
比赛 | bǐsài | zápas, súťaž | 比赛六点开始。 | Zápas sa začína o šiestej.
球队 | qiúduì | mužstvo | 我们的球队很强。 | Naše mužstvo je silné.
教练 | jiàoliàn | tréner | 我们的教练很严格。 | Náš tréner je prísny.
赢 | yíng | vyhrať | 今天我们一定要赢。 | Dnes musíme určite vyhrať.
输 | shū | prehrať | 没有人喜欢输。 | Nikto nerád prehráva.
平局 | píngjú | remíza | 比赛的结果是平局。 | Zápas sa skončil remízou.
受伤 | shòushāng | zraniť sa | 他受伤了，不能比赛。 | Zranil sa a nemôže hrať.
训练 | xùnliàn | trénovať, tréning | 我们每周训练三次。 | Trénujeme trikrát týždenne.
""",
    "volny-cas-a-konicky": """
爱好 | àihào | koníček (záľuba) | 你的爱好是什么？ | Aký máš koníček?
有空 | yǒu kòng | mať čas | 你星期六有空吗？ | Máš v sobotu čas?
看书 | kàn shū | čítať (knihy) | 我睡觉前喜欢看书。 | Čítanie pred spaním ma baví.
看电影 | kàn diànyǐng | pozerať film | 我们今晚去看电影。 | Dnes večer ideme do kina.
听音乐 | tīng yīnyuè | počúvať hudbu | 我一边走路一边听音乐。 | Po ceste počúvam hudbu.
画画 | huà huà | kresliť, maľovať | 我的孩子喜欢画画。 | Moje dieťa rado kreslí.
弹吉他 | tán jítā | hrať na gitare | 我在学弹吉他。 | Učím sa hrať na gitare.
唱歌 | chànggē | spievať | 她唱歌很好听。 | Pekne spieva.
跳舞 | tiàowǔ | tancovať | 你会跳舞吗？ | Vieš tancovať?
拍照 | pāizhào | fotiť | 这里可以拍照吗？ | Môže sa tu fotiť?
旅游 | lǚyóu | cestovať | 我们喜欢坐火车旅游。 | Radi cestujeme vlakom.
爬山 | páshān | ísť na túru do hôr | 星期天我们去爬山。 | V nedeľu ideme na túru do hôr.
玩游戏 | wán yóuxì | hrať hry | 他每天晚上玩游戏。 | Každý večer hrá hry.
下棋 | xiàqí | hrať šach | 爷爷教我下棋。 | Starý otec ma učí hrať šach.
聊天 | liáotiān | rozprávať sa | 我们在咖啡馆聊天。 | Rozprávame sa v kaviarni.
见面 | jiànmiàn | stretnúť sa | 我们在哪儿见面？ | Kde sa stretneme?
放松 | fàngsōng | uvoľniť sa | 音乐让我放松。 | Pri hudbe sa uvoľním.
书法 | shūfǎ | kaligrafia | 她在学中国书法。 | Učí sa čínsku kaligrafiu.
""",
    "emocie-a-pocity": """
高兴 | gāoxìng | rád, potešený | 见到你很高兴。 | Teší ma, že ťa vidím.
幸福 | xìngfú | šťastný | 他们过得很幸福。 | Žijú si šťastne.
难过 | nánguò | smutný | 听到这个消息，我很难过。 | Táto správa ma zarmútila.
生气 | shēngqì | nahnevaný | 你为什么生气？ | Prečo sa hneváš?
害怕 | hàipà | báť sa | 别害怕，我在这里。 | Neboj sa, som tu.
担心 | dānxīn | robiť si starosti | 妈妈总是担心我。 | Mama si o mňa stále robí starosti.
紧张 | jǐnzhāng | nervózny | 考试以前他很紧张。 | Pred skúškou bol nervózny.
激动 | jīdòng | vzrušený, dojatý | 孩子们激动得睡不着。 | Deti sú také vzrušené, že nevedia zaspať.
惊讶 | jīngyà | prekvapený | 听到这件事，我很惊讶。 | Veľmi ma to prekvapilo.
失望 | shīwàng | sklamaný | 我对结果很失望。 | Výsledok ma sklamal.
骄傲 | jiāo'ào | hrdý | 我为你骄傲。 | Som na teba hrdý.
累 | lèi | unavený | 下班以后我很累。 | Po práci bývam unavený.
无聊 | wúliáo | nudný | 这部电影很无聊。 | Tento film je nudný.
孤独 | gūdú | osamelý | 在新的城市，他觉得很孤独。 | V novom meste sa cíti osamelo.
感谢 | gǎnxiè | ďakovať | 非常感谢你的帮助。 | Veľmi ti ďakujem za pomoc.
爱 | ài | milovať | 我爱你。 | Milujem ťa.
想念 | xiǎngniàn | cnie sa mi (za niekým) | 我很想念我的家人。 | Veľmi sa mi cnie za rodinou.
开心 | kāixīn | veselý, spokojný | 今天我们玩得很开心。 | Dnes sme sa výborne zabavili.
""",
}


def _row(line: str) -> tuple:
    word, pinyin, *rest = (part.strip() for part in line.split("|"))
    return (f"{word} ({pinyin})", *rest)


# {téma: ((slovo s pinyinom, preklad, veta, preklad vety), …)}
WORDS = {
    topic: tuple(_row(line) for line in text.strip().splitlines())
    for topic, text in _TEXT.items()
}
