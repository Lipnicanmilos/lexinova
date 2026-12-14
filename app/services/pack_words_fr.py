"""Francúzske slová do balíčkov (services/packs.py).

Riadok = francúzsky | slovensky | veta. Témy majú rovnaké kľúče ako anglické,
slová sú vybrané pre francúzštinu z Francúzska (petit déjeuner, soixante-dix).

Podstatné meno má vždy člen. Vo vete stojí slovo v tvare z prvého stĺpca (člen sa
meniť smie), aby sa z nej dala spraviť úloha na dopĺňanie; stráži to test.
"""

_TEXT = {
    "cestovanie-a-letisko": """
le départ | odlet, odchod | Le départ est à dix heures.
l'arrivée | prílet, príchod | L'arrivée est prévue à six heures.
la carte d'embarquement | palubný lístok | Voici votre carte d'embarquement.
la porte d'embarquement | brána (nástupná) | Notre porte d'embarquement est la B12.
l'enregistrement | odbavenie | L'enregistrement ferme dans une heure.
les bagages | batožina | Mes bagages ne sont pas arrivés.
le bagage à main | príručná batožina | Le bagage à main ne doit pas dépasser dix kilos.
le retard | meškanie | Le vol a deux heures de retard.
embarquer | nastúpiť do lietadla | Nous pouvons embarquer maintenant.
le siège côté couloir | sedadlo pri uličke | J'ai de longues jambes, je préfère un siège côté couloir.
le siège côté hublot | sedadlo pri okne | D'un siège côté hublot, on voit les montagnes.
la douane | colnica | On nous a arrêtés à la douane.
le contrôle des passeports | pasová kontrola | Il y a la queue au contrôle des passeports.
la correspondance | nadväzujúci spoj | J'ai raté ma correspondance pour Paris.
le vol aller | let tam | Le vol aller dure deux heures.
le vol retour | spiatočný let | Notre vol retour est dimanche.
atterrir | pristáť | Nous allons atterrir dans dix minutes.
décoller | vzlietnuť | L'avion va bientôt décoller.
le contrôle de sécurité | bezpečnostná kontrola | Le contrôle de sécurité a été rapide.
le retrait des bagages | výdaj batožiny | Où est le retrait des bagages ?
""",
    "v-hoteli": """
la réception | recepcia | La réception est ouverte jour et nuit.
s'enregistrer | prihlásiť sa (v hoteli) | Il faut s'enregistrer à la réception.
libérer la chambre | odhlásiť sa (uvoľniť izbu) | Nous devons libérer la chambre avant onze heures.
la chambre simple | jednolôžková izba | Je voudrais une chambre simple pour une personne.
la chambre double | dvojlôžková izba | La chambre double est assez grande pour nous deux.
la salle de bains | kúpeľňa | La chambre a une salle de bains privée.
libre | voľný | Avez-vous encore quelque chose de libre ?
complet | úplne obsadený | Désolé, l'hôtel est complet.
le petit déjeuner | raňajky | Le petit déjeuner est compris.
le réveil | budenie, budík | Je voudrais un réveil par téléphone à six heures.
le service en chambre | izbová služba | Le service en chambre fonctionne jusqu'à minuit.
le ménage | upratovanie | On fait le ménage le matin.
la carte | karta (kľúč) | Ma carte n'ouvre pas la porte.
l'ascenseur | výťah | L'ascenseur est à gauche.
le rez-de-chaussée | prízemie | Le restaurant est au rez-de-chaussée.
l'acompte | záloha | Il faut verser un acompte de cent euros.
prolonger | predĺžiť (pobyt) | Nous voudrions prolonger notre séjour.
la réclamation | sťažnosť | J'ai une réclamation à faire.
la climatisation | klimatizácia | La climatisation est trop bruyante.
la consigne | úschovňa batožiny | Puis-je laisser ma valise à la consigne ?
""",
    "v-restauracii": """
l'entrée | predjedlo | Comme entrée, je prends une salade.
le plat principal | hlavné jedlo | Quel plat principal nous conseillez-vous ?
le dessert | dezert | Comme dessert, il y a de la glace.
la carte | jedálny lístok | Est-ce qu'on peut avoir la carte ?
le serveur | čašník | Le serveur apporte les boissons.
commander | objednať si | Vous êtes prêts à commander ?
l'addition | účet (v reštaurácii) | L'addition, s'il vous plaît !
le pourboire | sprepitné | Nous avons laissé deux euros de pourboire.
la réservation | rezervácia | J'ai une réservation pour huit heures.
la table | stôl | Nous voudrions une table pour deux.
avoir faim | byť hladný | Tu ne peux pas avoir faim, tu viens de manger.
la garniture | príloha | Comme garniture, il y a du riz.
saignant | krvavý (steak) | J'aime mon steak saignant.
bien cuit | prepečený | Je voudrais mon steak bien cuit.
végétarien | vegetariánsky | Avez-vous un plat végétarien ?
allergique | alergický | Je suis allergique aux noix.
à emporter | so sebou | Un café à emporter, s'il vous plaît.
payer séparément | platiť každý zvlášť | On peut payer séparément ?
les couverts | príbor | Il manque les couverts.
la boisson | nápoj | Quelle boisson désirez-vous ?
""",
    "v-meste-a-doprava": """
le métro | metro | Le métro passe toutes les cinq minutes.
le tramway | električka | Le tramway s'arrête devant le musée.
l'arrêt | zastávka | L'arrêt est au coin de la rue.
l'aller simple | jednosmerný lístok | Un aller simple pour Lyon, s'il vous plaît.
l'aller-retour | spiatočný lístok | Je rentre ce soir, donc je prends un aller-retour.
le quai | nástupište | Le train est déjà à quai.
changer | prestúpiť | Il faut changer à Châtelet.
le carrefour | križovatka | Au carrefour, tournez à droite.
le feu | semafor | Le feu est rouge.
le passage piéton | priechod pre chodcov | Traverse toujours au passage piéton.
le rond-point | kruhový objazd | Au rond-point, prenez la deuxième sortie.
tout droit | stále rovno | Continuez tout droit jusqu'à la place.
descendre | vystúpiť | Nous devons descendre ici.
l'embouteillage | dopravná zápcha | Il y a un embouteillage à cause d'un accident.
le parking | parkovisko | Le parking est plein.
le tarif | cestovné (tarifa) | Le tarif a augmenté cette année.
les horaires | cestovný poriadok | Les horaires sont affichés à la gare.
à l'heure | načas | Aujourd'hui, le bus est à l'heure.
""",
    "nakupovanie": """
la vendeuse | predavačka | Demandez à la vendeuse.
la cabine d'essayage | skúšobná kabínka | Où est la cabine d'essayage ?
essayer | vyskúšať si (oblečenie) | Je peux essayer cette veste ?
la taille | veľkosť (oblečenia) | Vous l'avez à ma taille ?
aller bien | pristať (sedieť) | Cette couleur doit aller bien avec ton manteau.
le ticket de caisse | pokladničný blok | Voulez-vous le ticket de caisse ?
la réduction | zľava | Il y a vingt pour cent de réduction sur les vestes.
les soldes | výpredaj | Pendant les soldes, tout est moins cher.
la bonne affaire | výhodná kúpa | Ce sac était une bonne affaire.
se permettre | dovoliť si (finančne) | Tout le monde ne peut pas se permettre une voiture neuve.
les espèces | hotovosť | Je préfère payer en espèces.
payer par carte | platiť kartou | Je peux payer par carte ?
la monnaie | výdavok, drobné | Voici votre monnaie.
la caisse | pokladňa | Il y a la queue à la caisse.
le chariot | nákupný vozík | Il me faut une pièce pour le chariot.
le remboursement | vrátenie peňazí | Je voudrais un remboursement.
échanger | vymeniť (tovar) | Je peux échanger cette chemise ?
cassé | pokazený, rozbitý | L'appareil est cassé.
épuisé | vypredaný | Désolé, ce modèle est épuisé.
la date de péremption | dátum spotreby | Regarde la date de péremption.
""",
    "jedlo-a-potraviny": """
les légumes | zelenina | Mange plus de légumes.
les fruits | ovocie | En été, les fruits sont moins chers.
la viande | mäso | Je ne mange pas de viande.
le poulet | kura (mäso) | Le poulet au riz est prêt.
les produits laitiers | mliečne výrobky | Il ne supporte pas les produits laitiers.
le pain | chlieb | Le pain est encore chaud.
la farine | múka | Pour la pâte, il faut de la farine.
la pomme de terre | zemiak | La pomme de terre est encore dure.
les haricots | fazuľa | Les haricots doivent cuire longtemps.
le chou | kapusta | Avec le chou, on peut faire une soupe.
le concombre | uhorka | Mets le concombre dans la salade.
le raisin | hrozno | Le raisin est très sucré.
cuisiner | variť | Ce soir, je vais cuisiner des pâtes.
frire | smažiť | Il faut faire frire le poisson dans l'huile.
cuire au four | piecť (v rúre) | Le gâteau doit cuire au four une heure.
la recette | recept (kuchársky) | C'est la recette de ma grand-mère.
l'ingrédient | prísada | Il manque un ingrédient.
les restes | zvyšky jedla | Demain, on mange les restes.
délicieux | chutný (výborný) | Ce riz est délicieux.
piquant | štipľavý | Le curry est trop piquant pour moi.
""",
    "rodina": """
les parents | rodičia | Mes parents habitent tout près.
les frères et sœurs | súrodenci | Tu as des frères et sœurs ?
le proche | príbuzný, blízky | Il a perdu un proche l'année dernière.
le cousin | bratranec | Mon cousin fait ses études à Paris.
la cousine | sesternica | Ma cousine s'appelle Eva.
le neveu | synovec | Mon neveu a cinq ans.
la nièce | neter | Sa nièce va déjà à l'école.
la tante | teta | Ma tante fait le meilleur gâteau.
l'oncle | strýko | Mon oncle est médecin.
les grands-parents | starí rodičia | Le week-end, nous allons chez nos grands-parents.
la belle-mère | svokra | Ma belle-mère cuisine très bien.
le beau-père | svokor | Son beau-père est déjà à la retraite.
le petit-fils | vnuk | Ma grand-mère n'a qu'un petit-fils.
le fils unique | jedináčik | Je suis fils unique.
les jumeaux | dvojčatá | Les jumeaux se ressemblent beaucoup.
se marier | oženiť sa, vydať sa | Ils veulent se marier en juin.
fiancé | zasnúbený | Paul est fiancé depuis mai.
divorcé | rozvedený | Mon frère est divorcé.
élever | vychovávať | Il n'est pas facile d'élever trois enfants.
se ressembler | podobať sa | Deux sœurs peuvent se ressembler beaucoup.
""",
    "byvanie-a-domacnost": """
l'appartement | byt | L'appartement a trois pièces.
le propriétaire | prenajímateľ, majiteľ | Le propriétaire habite dans le même immeuble.
le locataire | nájomník | Le nouveau locataire arrive demain.
le loyer | nájomné | Nous payons le loyer au début du mois.
la caution | kaucia | La caution est de deux mois.
le rez-de-chaussée | prízemie | Nous habitons au rez-de-chaussée.
les charges | poplatky za energie a služby | Les charges sont comprises dans le loyer.
meublé | zariadený (nábytkom) | L'appartement est meublé.
le lave-linge | práčka | Le lave-linge est en marche.
le réfrigérateur | chladnička | Le lait est dans le réfrigérateur.
l'armoire | skriňa | L'armoire ne passe pas par la porte.
le robinet | vodovodný kohútik | Le robinet fuit.
faire la vaisselle | umývať riad | Qui doit faire la vaisselle ?
la poubelle | smetný kôš | Tu peux sortir la poubelle ?
l'aspirateur | vysávač | L'aspirateur fait beaucoup de bruit.
le voisin | sused | Notre voisin a un chien.
emménager | nasťahovať sa | Quand pouvons-nous emménager ?
la clé | kľúč | Je ne trouve pas ma clé.
""",
    "pocasie": """
la météo | predpoveď počasia | La météo est bonne pour demain.
nuageux | zamračené | Aujourd'hui, le ciel est nuageux.
ensoleillé | slnečno | Samedi, le temps sera ensoleillé.
la pluie | dážď | La pluie va bientôt s'arrêter.
l'averse | prehánka | Il y aura une averse dans l'après-midi.
le déluge | lejak | Quel déluge, la rue est sous l'eau !
l'orage | búrka | L'orage approche.
l'éclair | blesk | Un éclair a illuminé le ciel.
le brouillard | hmla | Avec ce brouillard, on ne voit rien.
le gel | mráz | Le gel a abîmé les fleurs.
glacial | ľadový (veľmi studený) | Le vent est glacial.
doux | mierny | Cette année, l'hiver est doux.
humide | vlhký | Sur la côte, le climat est humide.
la brise | vánok | À la plage, il y a une brise agréable.
la tempête | víchrica | La tempête a cassé plusieurs branches.
la neige | sneh | Il y a beaucoup de neige en montagne.
la température | teplota | La température monte à trente degrés.
en dessous de zéro | pod nulou | Cette nuit, il fait cinq degrés en dessous de zéro.
la canicule | vlna horúčav | La canicule dure depuis une semaine.
la flaque | mláka | L'enfant saute dans la flaque.
""",
    "telo": """
l'épaule | rameno | J'ai mal à l'épaule.
le coude | lakeť | Je me suis cogné le coude.
le poignet | zápästie | Il porte sa montre au poignet gauche.
le pouce | palec (na ruke) | Je me suis coupé le pouce.
la poitrine | hrudník | Il a une douleur dans la poitrine.
la taille | pás (driek) | La robe me serre à la taille.
la hanche | bedro | Grand-mère a une nouvelle hanche.
la cuisse | stehno | Après la course, j'ai mal à la cuisse.
le genou | koleno | Elle est tombée sur le genou.
la cheville | členok | J'ai la cheville gonflée.
le talon | päta | J'ai une ampoule au talon.
le sourcil | obočie | Il a levé un sourcil.
le cil | mihalnica | Tu as un cil sur la joue.
la joue | líce | Elle lui a fait une bise sur la joue.
le menton | brada (časť tváre) | Il a une cicatrice au menton.
la gorge | hrdlo | J'ai mal à la gorge.
les poumons | pľúca | Fumer abîme les poumons.
le foie | pečeň | L'alcool abîme le foie.
l'os | kosť | L'os est cassé.
la peau | koža | J'ai la peau très sèche.
""",
    "u-lekara": """
le rendez-vous | objednanie (termín) | Je voudrais un rendez-vous chez le médecin.
le médecin traitant | všeobecný lekár | Allez d'abord chez votre médecin traitant.
le symptôme | príznak | La toux est un symptôme typique.
la douleur | bolesť | La douleur a commencé d'un coup.
le mal de gorge | bolesť hrdla | Depuis hier, j'ai un mal de gorge terrible.
le mal de tête | bolesť hlavy | Ce bruit me donne un mal de tête.
la fièvre | horúčka | L'enfant a beaucoup de fièvre.
la toux | kašeľ | La toux ne passe pas.
l'éruption | vyrážka | L'éruption sur la peau me démange.
l'ordonnance | recept (na lieky) | Pour ce médicament, il faut une ordonnance.
la pharmacie | lekáreň | La pharmacie est ouverte jusqu'à huit heures.
l'antidouleur | liek proti bolesti | Prenez un antidouleur.
la dose | dávka | La dose est indiquée sur la boîte.
l'effet secondaire | vedľajší účinok | La fatigue est un effet secondaire fréquent.
la carte d'assuré | kartička poistenca | Avez-vous votre carte d'assuré ?
avoir la nausée | mať nevoľnosť | En bateau, il est normal d'avoir la nausée.
se fouler | vyvrtnúť si | On peut vite se fouler la cheville.
gonflé | opuchnutý | J'ai le doigt gonflé.
les urgences | pohotovosť | Nous avons dû aller aux urgences.
guérir | vyzdravieť | Il faut du repos pour guérir.
""",
    "oblecenie-a-moda": """
les vêtements | oblečenie | J'ai besoin de nouveaux vêtements.
le pantalon | nohavice | Ce pantalon est trop long.
la chemise | košeľa | Je dois repasser ma chemise.
le pull | sveter | Le pull est en laine.
la veste | bunda, sako | Mets ta veste, il fait froid.
la robe | šaty | Elle porte une robe rouge.
les baskets | tenisky | Mes baskets sont sales.
la taille | veľkosť (oblečenia) | Quelle taille faites-vous ?
essayer | vyskúšať si (oblečenie) | Voulez-vous essayer la robe ?
la cabine d'essayage | skúšobná kabínka | La cabine d'essayage est occupée.
la jupe | sukňa | La jupe est trop courte.
aller bien | pristať (sedieť) | Le bleu doit aller bien avec tes yeux.
serré | úzky, tesný | Le pull est trop serré.
large | voľný (široký) | Le manteau est trop large.
porter | mať na sebe (nosiť) | Au bureau, il ne faut pas porter de cravate.
se changer | prezliecť sa | Il va se changer avant de sortir.
le manteau | kabát | En hiver, je porte un long manteau.
la ceinture | opasok | Sans ceinture, mon pantalon tombe.
""",
    "cas-a-datumy": """
pile | presne (celá hodina) | Il est huit heures pile.
et demie | pol (po hodine) | On se voit à deux heures et demie.
moins le quart | trištvrte na | Il est huit heures moins le quart.
et quart | štvrť hodiny po | Le train part à neuf heures et quart.
minuit | polnoc | À minuit, la nouvelle année commence.
midi | poludnie | À midi, nous mangeons à la cantine.
le jour ouvrable | pracovný deň | Le lundi est un jour ouvrable.
le week-end | víkend | Le week-end, je dors longtemps.
après-demain | pozajtra | Nous partons à Rome après-demain.
avant-hier | predvčerom | Ils sont arrivés avant-hier.
le délai | termín (lehota) | Le délai se termine vendredi.
le rendez-vous | dohodnutá schôdzka | Ce soir, j'ai un rendez-vous.
à l'heure | načas | Sois à l'heure, s'il te plaît.
être en retard | meškať | Je ne veux pas être en retard.
tôt | skoro (zavčasu) | Je me lève tôt tous les jours.
reporter | odložiť (na neskôr) | On peut reporter la réunion ?
durer | trvať | Combien de temps ça va durer ?
jusqu'ici | doteraz | Tout s'est bien passé jusqu'ici.
""",
    "cislovky": """
treize | trinásť | Ma fille a treize ans.
trente | tridsať | Le cours compte trente élèves.
seize | šestnásť | Il a seulement seize ans.
soixante | šesťdesiat | Une heure a soixante minutes.
soixante-dix | sedemdesiat | Le billet coûte soixante-dix euros.
cent | sto | Ça coûte cent euros.
cinq cents | päťsto | Le portable coûte cinq cents euros.
mille | tisíc | Il y avait mille personnes dans la salle.
le million | milión | La ville a un million d'habitants.
premier | prvý | Le premier train part à cinq heures.
deuxième | druhý | Le deuxième livre est meilleur.
troisième | tretí | J'habite au troisième étage.
septième | siedmy | Dimanche est le septième jour de la semaine.
la moitié | polovica | La moitié des invités est déjà là.
le quart | štvrtina | Il reste un quart du gâteau.
quelques | niekoľko | Je reste seulement quelques jours.
la douzaine | tucet | Une douzaine d'œufs, s'il vous plaît.
une fois | raz | Je suis allé à Nice une fois.
deux fois | dvakrát | Je m'entraîne deux fois par semaine.
pour cent | percento (percent) | Seulement un pour cent a voté contre.
""",
    "farby-a-tvary": """
la couleur | farba | De quelle couleur est ta voiture ?
bleu clair | svetlomodrý | Son pull est bleu clair.
vert foncé | tmavozelený | Le canapé est vert foncé.
gris | sivý | Aujourd'hui, le ciel est gris.
violet | fialový | Son manteau est violet.
marron | hnedý | Le chien est marron.
jaune | žltý | Le citron est jaune.
à rayures | pruhovaný | Il porte un tee-shirt à rayures.
à pois | bodkovaný | J'aime ta robe à pois.
uni | jednofarebný | Je préfère un pull uni.
coloré | farebný (pestrý) | Le marché est très coloré.
le carré | štvorec | Un carré a quatre côtés égaux.
le cercle | kruh | Les enfants sont assis en cercle.
le triangle | trojuholník | Dessine un triangle.
le rectangle | obdĺžnik | La porte est un rectangle.
rond | okrúhly | Le miroir est rond.
plat | plochý | Le toit est plat.
la forme | tvar | Le nuage a la forme d'un cœur.
""",
    "pracovny-pohovor": """
le CV | životopis | Envoyez-nous votre CV, s'il vous plaît.
la lettre de motivation | motivačný list | La lettre de motivation doit être courte.
le poste | pracovné miesto | Le poste est encore libre.
postuler | uchádzať sa (o prácu) | Je voudrais postuler chez vous.
le candidat | uchádzač | Le candidat arrive à dix heures.
l'expérience | skúsenosť | Avez-vous de l'expérience dans la vente ?
les compétences | zručnosti, schopnosti | Parlez-nous de vos compétences.
le point fort | silná stránka | Mon point fort, c'est la patience.
le point faible | slabá stránka | Quel est votre point faible ?
la formation | vzdelanie (príprava) | Il a une bonne formation technique.
le préavis | výpovedná lehota | Le préavis est d'un mois.
le salaire | plat | Quel salaire attendez-vous ?
l'entretien | pracovný pohovor | Demain, j'ai un entretien.
à temps plein | na plný úväzok | Je travaille à temps plein.
à temps partiel | na čiastočný úväzok | Elle travaille à temps partiel.
la période d'essai | skúšobná doba | La période d'essai dure trois mois.
promouvoir | povýšiť | L'entreprise veut le promouvoir.
l'employeur | zamestnávateľ | Mon employeur paie le billet.
travailler en équipe | pracovať v tíme | J'aime travailler en équipe.
embaucher | prijať (do práce) | Ils vont embaucher deux personnes.
""",
    "praca-a-kancelaria": """
la réunion | porada | La réunion commence à neuf heures.
le délai | termín (uzávierka) | Nous avons dépassé le délai.
la tâche | úloha | Cette tâche est urgente.
le collègue | kolega | Mon collègue est malade.
le chef | šéf | Le chef est en voyage.
le personnel | personál (zamestnanci) | Le personnel est très aimable.
l'équipe de nuit | nočná zmena | Il travaille dans l'équipe de nuit.
les heures supplémentaires | nadčasy | On nous paie les heures supplémentaires.
le jour de congé | voľný deň | Demain, c'est mon jour de congé.
les vacances | dovolenka, prázdniny | En août, je suis en vacances.
l'arrêt maladie | práceneschopnosť (PN) | Elle est en arrêt maladie depuis lundi.
le bureau | kancelária | Le bureau est au troisième étage.
embaucher | prijať (do práce) | L'entreprise veut embaucher dix personnes.
démissionner | dať výpoveď (odísť) | Le directeur va démissionner.
le contrat | zmluva | Le contrat dure un an.
le rapport | správa (report) | Je dois finir le rapport aujourd'hui.
s'occuper | mať na starosti | Qui peut s'occuper du projet ?
le salaire | plat | Le salaire arrive à la fin du mois.
""",
    "telefonovanie-a-emaily": """
Allô ? | Haló? (do telefónu) | Allô ? Qui est à l'appareil ?
C'est moi | To som ja | Oui, c'est moi, je vous écoute.
rappeler | zavolať späť | Je peux vous rappeler plus tard ?
patienter | počkať (na linke) | Pouvez-vous patienter un instant ?
passer | prepojiť (na niekoho) | Je vais vous passer ma collègue.
la messagerie | odkazová schránka | Je t'ai laissé un message sur la messagerie.
raccrocher | zavesiť (telefón) | Je dois raccrocher, je t'appelle plus tard.
Pouvez-vous répéter ? | Môžete to zopakovať? | Pardon, je n'ai pas compris. Pouvez-vous répéter ?
Ça coupe | Seká sa to (hovor) | Je ne t'entends pas bien. Ça coupe tout le temps.
Madame, Monsieur | Vážená pani, vážený pán | Madame, Monsieur, je vous écris au sujet de l'annonce.
le destinataire | príjemca | Le destinataire n'a pas reçu l'e-mail.
l'objet | predmet (e-mailu) | Écrivez le thème dans l'objet.
la pièce jointe | príloha (e-mailu) | Je n'arrive pas à ouvrir la pièce jointe.
répondre | odpovedať | Pouvez-vous répondre avant vendredi ?
transférer | preposlať | Tu peux me transférer l'e-mail ?
Tiens-moi au courant | Daj mi vedieť | Tiens-moi au courant quand tu auras fini.
Cordialement | S pozdravom | Cordialement, Anne Martin
Dans l'attente de votre réponse | V očakávaní vašej odpovede | Dans l'attente de votre réponse, je vous remercie.
""",
    "peniaze-a-banka": """
le compte | účet (v banke) | Je voudrais ouvrir un compte.
les espèces | hotovosť | Ici, on paie seulement en espèces.
la carte | karta | Ma carte est bloquée.
retirer | vybrať (peniaze) | Où puis-je retirer de l'argent ?
le virement | bankový prevod | Je te fais le virement aujourd'hui.
le solde | zostatok na účte | Mon solde est très bas.
les frais | poplatky | La banque prend des frais.
l'amende | pokuta | L'amende est de cinquante euros.
les intérêts | úroky | Les intérêts ont augmenté.
le prêt | pôžička | Nous avons demandé un prêt pour la voiture.
le crédit immobilier | hypotéka | Le crédit immobilier court encore vingt ans.
les économies | úspory | Mes économies ne suffisent pas pour le voyage.
se permettre | dovoliť si (finančne) | Ils ne peuvent pas se permettre une maison.
la facture | faktúra | La facture n'est pas encore payée.
le reçu | potvrdenka | Je peux avoir un reçu ?
les dépenses | výdavky | Nos dépenses sont trop élevées.
le distributeur | bankomat | Le distributeur ne marche pas.
économiser | šetriť | Nous voulons économiser pour une nouvelle cuisine.
""",
    "pocitac-a-internet": """
le compte | účet (používateľský) | Ton compte est bloqué.
le mot de passe | heslo | J'ai oublié mon mot de passe.
se connecter | prihlásiť sa | Il faut se connecter avec son e-mail.
s'inscrire | zaregistrovať sa | Il faut d'abord s'inscrire.
les paramètres | nastavenia | Ouvre les paramètres.
le fichier | súbor | Le fichier est trop gros.
le dossier | priečinok | Le dossier est vide.
télécharger | stiahnuť | Tu peux télécharger l'application gratuitement.
mettre en ligne | nahrať (na internet) | Ici, tu peux mettre en ligne tes photos.
l'écran | obrazovka | L'écran est noir.
la capture d'écran | snímka obrazovky | Envoie-moi une capture d'écran.
le navigateur | prehliadač | Ouvre la page dans un autre navigateur.
le lien | odkaz | Le lien ne marche pas.
mettre à jour | aktualizovať | Je dois mettre à jour le programme.
planter | spadnúť (zlyhať) | Ce programme va encore planter.
enregistrer | uložiť | N'oublie pas d'enregistrer les modifications.
l'appareil | zariadenie | Éteignez l'appareil.
le chargeur | nabíjačka | Où est mon chargeur ?
""",
    "skola": """
la matière | predmet | Les maths sont ma matière préférée.
l'emploi du temps | rozvrh | L'emploi du temps est sur la porte.
le cours | vyučovacia hodina | Le premier cours commence à huit heures.
la récréation | prestávka | À la récréation, nous jouons au foot.
les devoirs | domáce úlohy | Je n'ai pas encore fait mes devoirs.
l'exposé | referát | Demain, je fais un exposé sur Paris.
le contrôle | písomka | Le contrôle dure vingt minutes.
l'examen | skúška | La semaine prochaine, j'ai un examen.
réussir | urobiť (skúšku) | Je veux réussir mon examen.
rater | neurobiť (skúšku) | Il a peur de rater son examen.
la note | známka | Elle a eu une bonne note.
le bulletin | vysvedčenie | Vendredi, nous recevons le bulletin.
le semestre | polrok (semester) | Le premier semestre est déjà terminé.
le directeur | riaditeľ | Le directeur salue les nouveaux élèves.
le camarade de classe | spolužiak | Mon camarade de classe m'aide.
réviser | opakovať (učivo) | Il faut tout réviser avant l'examen.
les notes | poznámky | Je peux voir tes notes de cours ?
la présence | prítomnosť (dochádzka) | La présence est obligatoire.
le diplôme | diplom | Elle a un diplôme de médecine.
la bourse | štipendium | Il a obtenu une bourse.
""",
    "zvierata": """
l'animal de compagnie | domáci miláčik | Tu as un animal de compagnie ?
le chien | pes | Le chien dort dans le jardin.
le chat | mačka | Le chat boit du lait.
le chiot | šteňa | Le chiot a trois mois.
le chaton | mačiatko | Le chaton joue avec la balle.
le cheval | kôň | Le cheval court dans le pré.
la vache | krava | La vache mange de l'herbe.
le mouton | ovca | Le mouton a beaucoup de laine.
le cochon | prasa | Le cochon est dans la boue.
la poule | sliepka | La poule pond un œuf par jour.
l'oiseau | vták | L'oiseau chante le matin.
le poisson | ryba | Le poisson nage dans l'aquarium.
la souris | myš | La souris a peur du chat.
l'ours | medveď | L'ours dort en hiver.
le renard | líška | Le renard vit dans la forêt.
sauvage | divoký | C'est un animal sauvage.
nourrir | kŕmiť | Tu peux nourrir le chien ?
aboyer | brechať | Le chien a commencé à aboyer.
""",
    "priroda-a-zivotne-prostredie": """
la nature | príroda | Nous aimons être dans la nature.
la forêt | les | Dans la forêt, tout est calme.
la montagne | hora | La montagne est couverte de neige.
la rivière | rieka | La rivière traverse la ville.
le lac | jazero | En hiver, le lac gèle.
le champ | pole | Le paysan travaille dans son champ.
le climat | podnebie | Le climat du sud est chaud.
le changement climatique | klimatická zmena | Le changement climatique nous concerne tous.
la pollution | znečistenie | La pollution de la mer est un grand problème.
les déchets | odpad | Il faut trier les déchets.
recycler | recyklovať | On peut recycler le verre.
la poubelle | kôš na odpad | Jette ça à la poubelle.
renouvelable | obnoviteľný | Le soleil est une source d'énergie renouvelable.
économiser l'énergie | šetriť energiu | Nous devons économiser l'énergie.
menacé | ohrozený (druh) | L'ours blanc est menacé.
protéger | chrániť | Nous devons protéger l'environnement.
la sécheresse | sucho | La sécheresse dure depuis trois mois.
l'inondation | povodeň | L'inondation a abîmé beaucoup de maisons.
""",
    "sport-a-fitness": """
la salle de sport | posilňovňa | Je vais à la salle de sport deux fois par semaine.
l'entraînement | tréning | L'entraînement dure une heure.
s'entraîner | trénovať | Ils veulent s'entraîner tous les mardis.
l'échauffement | rozcvička | L'échauffement est très important.
s'étirer | naťahovať sa | Après la course, il faut s'étirer.
le match | zápas | Le match commence à six heures.
l'équipe | tím | Notre équipe est très forte.
l'entraîneur | tréner | L'entraîneur est sévère, mais juste.
le score | skóre | Le score est de deux à un.
gagner | vyhrať | Aujourd'hui, nous devons gagner.
perdre | prehrať | Personne ne veut perdre.
le match nul | remíza | Ils ont fait un match nul, un partout.
l'arbitre | rozhodca | L'arbitre sort le carton rouge.
la blessure | zranenie | Il ne joue pas à cause d'une blessure.
la forme physique | kondícia | Je veux améliorer ma forme physique.
le tapis de course | bežecký pás | Je préfère le parc au tapis de course.
les haltères | činky | Il soulève des haltères trois fois par semaine.
nager | plávať | En été, nous allons nager dans le lac.
""",
    "volny-cas-a-konicky": """
le passe-temps | koníček (záľuba) | Mon passe-temps, c'est la photo.
le temps libre | voľný čas | Que fais-tu pendant ton temps libre ?
s'intéresser | zaujímať sa | Elle commence à s'intéresser à l'art.
sortir | ísť von (zabávať sa) | Samedi soir, nous voulons sortir.
se retrouver | stretnúť sa | On peut se retrouver au café.
lire | čítať | Le soir, j'aime lire.
le roman | román | Le roman a quatre cents pages.
dessiner | kresliť | Mes enfants aiment dessiner.
jouer de la guitare | hrať na gitare | J'apprends à jouer de la guitare.
le concert | koncert | Il n'y a plus de billets pour le concert.
la série | seriál | La nouvelle série est très bonne.
le jeu de société | spoločenská hra | Nous avons acheté un jeu de société pour toute la famille.
la randonnée | turistika (túra) | Dimanche, nous faisons une randonnée en montagne.
faire du vélo | bicyklovať sa | Dimanche, nous allons faire du vélo.
danser | tancovať | Tu aimes danser ?
voyager | cestovať | Nous aimons voyager en train.
se détendre | oddychovať (uvoľniť sa) | La musique aide à se détendre.
s'amuser | zabávať sa | Les enfants veulent seulement s'amuser.
""",
    "emocie-a-pocity": """
heureux | šťastný | Il est très heureux avec elle.
content | rád (spokojný) | Je suis content de te voir.
enthousiaste | nadšený | Mon fils est enthousiaste à l'idée de partir.
nerveux | nervózny | Avant l'examen, il était nerveux.
inquiet | ustarostený | Mon père est inquiet.
effrayé | vystrašený | L'enfant est un peu effrayé.
en colère | nahnevaný | Pourquoi es-tu en colère ?
agacé | podráždený | Je suis agacé par le bruit.
triste | smutný | Le film est très triste.
déçu | sklamaný | Je suis déçu du résultat.
soulagé | s pocitom úľavy | Après l'examen, j'étais soulagé.
fier | hrdý | Je suis fier de toi.
perdu | zmätený (stratený) | Je suis complètement perdu, explique-moi encore une fois.
fatigué | unavený | Après le travail, je suis fatigué.
surpris | prekvapený | Je suis surpris de te voir ici.
seul | sám (osamelý) | Dans la nouvelle ville, il se sent seul.
reconnaissant | vďačný | Je te suis très reconnaissant.
remonter le moral | povzbudiť, rozveseliť | Une glace va te remonter le moral.
""",
}


def _row(line: str) -> tuple:
    word, translation, sentence = (part.strip() for part in line.split("|"))
    # Pred „?" a „!" sa po francúzsky píše medzera; pevná, aby znak neskočil
    # sám na nový riadok.
    return word, translation, sentence.replace(" ?", "\u00a0?").replace(" !", "\u00a0!")


# {téma: ((slovo, preklad, veta), …)}
WORDS = {
    topic: tuple(_row(line) for line in text.strip().splitlines())
    for topic, text in _TEXT.items()
}
