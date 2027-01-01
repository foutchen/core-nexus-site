# -*- coding: utf-8 -*-
def FIG(n, alt, leg): return f'<figure class="fig"><img src="/serie-r-plus-2/figures/{n}.svg" alt="{alt}"><figcaption>{leg}</figcaption></figure>'
def TBL(tete, lignes, num=()): return '<div class="tbl"><table><tr>' + ''.join(f'<th>{t}</th>' for t in tete) + '</tr>' + ''.join('<tr>' + ''.join(f'<td class="n">{c}</td>' if i in num else f'<td>{c}</td>' for i, c in enumerate(l)) + '</tr>' for l in lignes) + '</table></div>'
def HERO(alt, t): return f'''<svg viewBox="0 0 480 360" role="img" aria-label="{alt}"><defs><marker id="e12a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<path class="ln thick" d="M16 250H464"/><rect x="150" y="64" width="190" height="186" class="ln" fill="#fff"/><path class="ln" d="M150 126H340M150 188H340"/>
<rect x="24" y="264" width="92" height="56" class="bx"/><text x="70" y="298" class="lb s" text-anchor="middle">{t[0]}</text>
<path class="lc thick" d="M116 296H172V86"/><circle cx="172" cy="226" r="13" class="ok"/><text x="172" y="232" class="lb s" text-anchor="middle">P</text>
<path class="lc" d="M172 88H226V104M172 150H226V166M172 212H226V228"/><path class="lc thin" d="M218 110V122M226 110V122M234 110V122M218 172V184M226 172V184M234 172V184M218 234V246M226 234V246M234 234V246"/>
<path class="ln thick dash" d="M310 44V282L372 292" marker-end="url(#e12a)"/>
<rect x="376" y="270" width="82" height="56" class="fy"/><text x="417" y="304" class="lb s" text-anchor="middle">{t[1]}</text>
<path class="ln" d="M352 70V246"/><path class="lc" d="M262 22l-6 14M292 22l-6 14M322 22l-6 14M352 22l-6 14M382 22l-6 14"/><text x="362" y="120" class="sk">{t[2]}</text><text x="30" y="246" class="sk sm">{t[3]}</text><text x="362" y="246" class="sk sm">{t[4]}</text></svg>'''
T9 = '/serie-r-plus-2/plans/A09-toit'
EP = dict(
num=12, slug='12-plomberie-et-assainissement', pole=2,
titre="Plomberie et assainissement",
question="Comment l'eau arrive-t-elle, et où repart-elle ?",
chapo="Douze habitants, trois jours de coupure, un gros orage et une fosse qui pourrait flotter. On suit l'eau pas à pas, du branchement de la rue jusqu'au sol de la cour.",
hero_svg=HERO("Une maison de trois niveaux : l'eau part d'une bâche, monte avec une pompe, puis redescend vers une fosse, et la pluie a son propre tuyau", ('bâche', 'fosse', 'pluie', 'eau propre', 'eau sale')),
sections=[
dict(id='debit', toc='Le débit', titre="Étape 1 : combien d'eau en même temps ?", html=TBL(("Appareil (un logement)", "Nombre", "Débit de base (L/s)", "Total (L/s)"), (
 ('Évier de cuisine', '1', '0,20', '0,20'), ('Lave-linge', '1', '0,20', '0,20'), ('Bac à laver', '1', '0,20', '0,20'), ('Lavabo', '2', '0,20', '0,40'), ('Baignoire', '1', '0,33', '0,33'), ('Douche', '1', '0,20', '0,20'), ('WC à réservoir', '2', '0,12', '0,24'), ('<b>Total</b>', '<b>9</b>', '', '<b>1,77</b>')), (1, 2, 3)) + '''<div class="col"><p>Origine des débits : DTU 60.11, la règle française de plomberie. Mais personne n'ouvre neuf robinets à la fois. Au-delà de 5 appareils, on réduit donc le total avec un <b>coefficient de simultanéité</b>, noté y. Plus il y a d'appareils (n), plus il baisse.</p></div>
<div class="eq">y = 0,8 ÷ √(n − 1) ; débit probable = y × total ; diamètre = √(4 × débit ÷ (π × vitesse))</div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li><b>Un logement :</b> y = 0,8 ÷ √8 = 0,283. Débit : 0,283 × 1,77 = <b>0,50 L/s</b>.</li>
<li>À 1 m/s, pour rester silencieux dans le logement : diamètre intérieur de <b>25 mm</b>.</li>
<li><b>Les trois logements :</b> 27 appareils et 5,31 L/s au total. y = 0,8 ÷ √26 = 0,157. Débit : 0,157 × 5,31 = <b>0,83 L/s</b>, soit 3,0 m³/h.</li>
<li>À 1,5 m/s dans la colonne montante : diamètre intérieur de <b>27 mm</b>.</li>
</ol></div>
<div class="note"><b>Diamètre intérieur :</b> c'est lui qui compte. Le chiffre écrit sur le tube est souvent l'extérieur. On lit le catalogue, et on prend la taille juste au-dessus. Trop petit, le tube siffle et cogne. Trop gros, il coûte cher et l'eau y stagne.</div>'''),
dict(id='reserve', toc='Bâche et pompe', titre="Étape 2 : la réserve et la pompe", html='''<div class="col"><p><b>Nos hypothèses :</b> 12 habitants, 150 L par personne et par jour, 3 jours de coupure. Posez la vraie question aux voisins : combien de temps dure une coupure chez vous ?</p></div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li><b>Bâche :</b> 12 × 150 × 3 = 5 400 L, soit 5,4 m³. On prend <b>6 m³</b>.</li>
<li><b>Hauteur à monter :</b> du fond de la bâche (1,50 m sous le sol fini) à la pomme de douche du R+2 : 1,50 + 2 × 3,06 + 2,10 = <b>9,72 m</b>.</li>
<li><b>Pression voulue</b> au robinet : 15 m d'eau, soit 1,5 bar.</li>
<li><b>Frottements</b> dans les tuyaux, comptés à 20 % : 0,20 × (9,72 + 15) = <b>4,94 m</b>.</li>
<li><b>Total :</b> 9,72 + 15 + 4,94 = <b>29,7 m</b>. C'est la hauteur que la pompe doit fournir, à 3,0 m³/h.</li>
<li><b>Puissance utile à l'eau :</b> 9,81 × 0,000833 × 29,7 = 0,24 kW. Avec un rendement de 0,5, il faut 0,49 kW. On choisit un moteur courant de <b>0,75 kW</b>.</li>
</ol></div>''' + FIG('ep12-colonne', "Schéma de la bâche enterrée, de la pompe et de la colonne d'eau qui dessert trois logements", "On demande au vendeur un point précis : 3,0 m³/h à 30 m. Pas seulement « une pompe pour trois étages ».") + '''<div class="col"><p>Un <b>surpresseur</b> est une pompe avec un petit ballon et un automate : elle démarre quand la pression baisse. Il coûte plus cher qu'une pompe simple, et sans courant il s'arrête. Il fait donc partie des charges du groupe électrogène (épisode 14). Il faut aussi une sécurité qui coupe la pompe si la bâche est vide.</p></div>'''),
dict(id='chaude', toc="L'eau chaude", titre="Étape 3 : l'eau chaude, près de la douche", html='''<div class="col"><p>Chaque logement a un chauffe-eau de 100 L et 1,5 kW, dans la buanderie. La salle de bains est juste à côté. Mais la douche de la chambre 1 est à l'autre bout.</p></div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li><b>Chauffer :</b> de 25 à 60 °C, 100 L demandent 100 × 4,19 × 35 ÷ 3 600 = 4,1 kWh. À 1,5 kW, cela prend environ <b>2 h 45</b>.</li>
<li><b>Attendre :</b> environ 20 m de tuyau de 13 mm intérieur contiennent 20 × 0,133 = 2,7 L. À 0,20 L/s, l'eau froide coule <b>13 secondes</b> avant l'eau chaude.</li>
</ol></div>
<div class="col"><p>C'est un vrai défaut de notre plan à deux pôles. Deux réponses : isoler le tuyau, ce qui garde l'eau chaude entre deux douches rapprochées, ou ajouter un petit chauffe-eau dans la salle d'eau. Le second évite l'attente, mais prend de la place et ajoute un appareil à entretenir.</p></div>{{rendu:ep12-salle-eau}}'''),
dict(id='usees', toc='Les eaux usées', titre='Étape 4 : faire descendre les eaux usées', html=FIG('ep12-evacuations', "Profil des eaux usées : la chute dépasse le toit, le collecteur descend de 26 cm jusqu'à la fosse, puis l'eau s'infiltre", 'La pente fait le travail. Pas de pompe, pas de courant.') + '''<div class="col"><ul class="lst">
<li><b>La pente :</b> 2 %, soit 26 cm sur nos 12,8 m de collecteur (épisode 7). Trop plat, le tuyau s'encrasse.</li>
<li><b>La chute Ø 100 dépasse le toit.</b> Quand l'eau tombe, elle aspire l'air derrière elle. Sans cette arrivée d'air, elle viderait les <b>siphons</b>, ces coudes pleins d'eau qui bloquent les odeurs.</li>
<li><b>La fosse respire aussi.</b> Un tuyau de 100 mm emmène ses gaz vers le toit, loin des fenêtres.</li>
<li><b>Un regard</b> (une petite trappe de visite) à chaque changement de direction : c'est par là qu'on débouche.</li>
<li><b>Deux réseaux séparés.</b> L'eau de pluie n'entre jamais dans la fosse : un orage la viderait de ses boues, droit vers l'infiltration.</li>
</ul></div>'''),
dict(id='pluie', toc='La pluie', titre="Étape 5 : l'orage sur le toit", html='''<div class="col"><p><b>Notre hypothèse :</b> une pluie de 270 mm par heure. C'est la valeur française de calcul pour l'outre-mer tropical (0,075 L/s par m²). Une mesure locale la remplacera.</p></div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li><b>Surface :</b> le toit de 127,5 m² et le petit toit du balcon de 14,0 m², soit 141,4 m².</li>
<li><b>Débit :</b> 141,4 × 270 ÷ 3 600 = <b>10,6 L/s</b>. Un seau toutes les secondes.</li>
<li><b>Section de nos deux descentes Ø 100 :</b> 2 × 78,5 = <b>157 cm²</b>.</li>
<li><b>Entrée droite :</b> 1 cm² par m² en métropole, majoré de 50 % sous les tropiques. 141,4 × 1,5 = 212 cm² <span class="ko">NON</span></li>
<li><b>Entrée en cône :</b> 0,70 cm² par m², majoré de 50 %. 141,4 × 1,05 = 149 cm² <span class="ok">OK</span></li>
</ol></div>''' + FIG('ep12-entree-pluie', "Deux entrées de pluie en coupe : la droite est trop petite, celle en cône suffit", "Nos deux descentes ensemble font 157 cm². Avec une entrée en cône, elles suffisent. Avec une entrée droite, il faudrait deux tuyaux de 125 mm.") + '''<div class="col"><ul class="lst">
<li><b>Deux trop-pleins</b> (des ouvertures dans le bord du toit). Si une feuille bouche une descente, l'eau sort au lieu de monter. Chacun offre au moins la section d'une descente.</li>
<li><b>Une crapaudine</b>, le petit panier sur chaque entrée, arrête les feuilles. Elle se nettoie, donc on garde un accès au toit.</li>
<li><b>Un chéneau</b> (une rigole de toit) a une pente de 1 % au moins (Furushio, p. 50 et 52). On évite de le faire passer à l'intérieur : une fuite y devient une inondation.</li>
<li><b>Le petit toit du balcon</b> est de l'autre côté du bord relevé. Son eau ne peut pas rejoindre le nord : il a donc sa propre sortie, au sud, sur le plan du toit.</li>
</ul></div>
<div class="calc"><span>Exemple de calcul : jusqu'à la rue</span><ol>
<li><b>Le trajet :</b> un tuyau enterré de chaque côté de la maison, environ 18 m jusqu'au caniveau (plan de l'épisode 7).</li>
<li><b>Débit de chaque côté :</b> 10,6 ÷ 2 = <b>5,3 L/s</b>.</li>
<li><b>Un tuyau de 125 mm</b> posé à 1 % laisse passer environ 9,6 L/s quand il est plein (formule de Manning, n = 0,011) <span class="ok">OK</span></li>
<li><b>Descente :</b> 18 × 0,01 = <b>18 cm</b>. Le fond du caniveau doit être plus bas que l'arrivée du tuyau : on le mesure avant de creuser.</li>
</ol></div>
<div class="col"><p>Ce rejet dans la rue demande l'accord de la mairie. Sans caniveau, ou s'il déborde à chaque orage, il faut garder l'eau sur le terrain et redessiner la cour.</p></div><figure class="fig plan"><img src="/serie-r-plus-2/plans/A09-toit.svg" alt="Plan du toit-terrasse avec ses pentes, ses deux descentes de pluie, ses trop-pleins et la trappe"><figcaption>Le toit-terrasse, vu de dessus : pentes, descentes de pluie et trop-pleins.</figcaption></figure>'''),
dict(id='fosse', toc='La fosse', titre='Étape 6 : une fosse assez grande, et assez lourde', html='''<div class="col"><p><b>Le volume</b> suit le nombre de pièces principales, c'est-à-dire les séjours et les chambres : 3 m³ jusqu'à 5 pièces, puis 1 m³ par pièce (DTU 64.1). Nous en avons 3 par logement, donc 9. Il faut 3 + (9 − 5) = <b>7 m³</b>.</p>
<p><b>Le poids</b> est le piège oublié. Dans un sol plein d'eau, une fosse vide se comporte comme un bateau.</p></div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li><b>Fosse en béton :</b> 3,50 × 2,00 × 2,00 m dehors, parois de 15 cm, dalle de 20 cm. Volume total : 14,0 m³. Volume de béton : 5,02 m³.</li>
<li><b>Poids à vide :</b> 5,02 × 25 = <b>126 kN</b>.</li>
<li><b>Poussée</b> si l'eau du sol monte jusqu'en haut : 14,0 × 10 = <b>140 kN</b>. La poussée gagne : la fosse vide flotte <span class="ko">NON</span></li>
<li><b>Fosse en eau :</b> 7,07 m³ d'eau ajoutent 71 kN. 126 + 71 = <b>196 kN</b>, plus que 140 <span class="ok">OK</span></li>
<li><b>Ou la lester :</b> pour 5 % de marge à vide, il manque 1,05 × 140 − 126 = 21 kN. Sous l'eau, le béton ne pèse plus que 15 kN par m³ : il en faut 1,4 m³ de plus.</li>
</ol></div>''' + FIG('ep12-fosse-flotte', "À gauche une fosse vide qui flotte, à droite une fosse en eau qui reste en place", "Après chaque vidange, on remplit tout de suite la fosse d'eau claire.") + '''<div class="col"><ul class="lst">
<li><b>La règle simple :</b> vidanger en saison sèche, puis remplir aussitôt. Elle ne coûte rien, mais elle dépend d'une personne. Le lest ou l'ancrage coûte plus, et ne s'oublie pas.</li>
<li><b>L'infiltration :</b> 31,6 m² reçoivent 12 × 150 = 1 800 L par jour, soit 57 L par m². L'étude de sol dira si notre terrain sait boire autant.</li>
<li><b>La vidange :</b> quand les boues occupent la moitié du volume, environ tous les 4 ans.</li>
</ul></div>'''),
dict(id='defauts', toc='Ce qui va moins bien', titre='Ce qui va moins bien, et les autres méthodes', html=TBL(("Constat", "Ce qu'on en fait"), (
 ("La salle de bains est à environ 14 m de tuyau de la gaine commune", "Une vanne d'arrêt par pôle d'eau, et un tube de la bonne taille jusqu'au bout"),
 ("La chute de la salle d'eau tombait sur une poutrelle du plancher", "La poutrelle est décalée sur le plan de coffrage, avant le béton (épisode 8)"),
 ("Les eaux usées partent vers la cour, à l'opposé de la rue", "Si un égout arrive un jour dans la rue, il faudra un nouveau tuyau vers le sud. On laisse un fourreau vide sur le côté ouest"),
 ("L'infiltration touche les distances minimales", "Aucune extension de la maison vers le nord"))) + '''<div class="duo"><div><h3><span class="tg">France</span> le coefficient y</h3><p>Une formule courte, avec le nombre d'appareils. Simple à faire à la main. C'est celle que nous suivons.</p></div><div><h3><span class="tg">États-Unis</span> les unités d'appareils</h3><p>Chaque appareil vaut des points, traduits en débit par la courbe de Hunter (1940). Pour les logements récents, un calculateur de l'IAPMO tient compte des robinets économes.</p></div></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>L'eau qui arrive</h3><p>6 m³ de réserve, puis une pompe de 3,0 m³/h à 30 m. Le reste est une question de diamètre.</p></li>
<li><b>2</b><h3>L'eau qui tombe</h3><p>10,6 L/s d'orage : deux descentes Ø 100 suffisent avec des entrées en cône et deux trop-pleins.</p></li>
<li><b>3</b><h3>L'eau qui repart</h3><p>2 % de pente, une fosse de 7 m³, et toujours de l'eau dedans pour qu'elle ne flotte pas.</p></li>
</ol><div class="col"><p>L'eau a trouvé son chemin. À l'épisode 13, on s'occupe de celle qui flotte dans l'air.</p></div>'''),
],
sources=[
 ("DTU 60.11, débits de base des appareils (tableau reproduit dans un mémoire de l'École polytechnique de Thiès)", "https://beep.ird.fr/collect/thies/index/assoc/HASH478a.dir/pfe.gc.0109.pdf"),
 ("Caleffi, Hydraulique n° 7 : coefficient de simultanéité et vitesses", "https://www.caleffi.com/sites/default/files/news/issue-ydraulique-7_0.pdf"),
 ("Fédération française du bâtiment, évacuations des eaux pluviales (NF DTU 60.11 partie 3) : intensités et trop-pleins", "https://www.ffbatiment.fr/techniques-batiment/equipements-techniques/plomberie-sanitaire/dossier/le-dimensionnement-des-evacuations-des-eaux-pluviales"),
 ("Thermexcel, calcul des évacuations : 1 cm² par m², 0,70 cm² avec une entrée conique, majoration outre-mer", "https://www.thermexcel.com/french/divers/Thermexcel%20-%20Programme%20SanitEvac%20-Calcul%20evacuation%202014.pdf"),
 ("Agence qualité construction, fiche C13 : toitures-terrasses en milieu tropical (sections majorées de 50 %, trop-pleins)", "https://qualiteconstruction.com/wp-content/uploads/2024/01/fi-pathologie-batiment-c13-toitures-terrasses-balcons-coursives-milieu-tropical-outre-mer.pdf"),
 ("Exposé du NF DTU 64.1, assainissement autonome : volume de la fosse, distances, pente, ventilation", "https://reseau-eau.educagri.fr/files/fichierRessource1_NF-DTU-64.1.pdf"),
 ("Vienne Condrieu Agglomération, la fosse toutes eaux : ventilation, vidange, remise en eau", "https://www.vienne-condrieu-agglomeration.fr/fileadmin/mediatheque/documents/Cycle_de_l_eau/Fiches_techniques/la_fosse_toutes_eaux.pdf"),
 ("Office international de l'eau, fosses septiques : poussée de l'eau sur une fosse vide", "https://www.oieau.fr/ReFEA/fiches/FossesSeptiques/FSconstruction6.pdf"),
 ("Luis Furushio, Graphic Guide to Residential Design, 2024 : p. 50 et 52 (chéneaux)", None),
 ("NIST, R. B. Hunter, Methods of Estimating Loads in Plumbing Systems (1940)", "https://www.nist.gov/node/1676496"),
 ("IAPMO, Water Demand Calculator", "https://www.iapmo.org/we-stand/water-demand-calculator/"),
 ("Frontin, Des aqueducs de la ville de Rome, chapitre 16, traduction anglaise de C. E. Bennett", "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Frontinus/De_Aquis/Bennett/1*.html"),
],
liens=[("Épisode 7 : les réseaux dans le plan", "/serie-r-plus-2/07-reseaux-dans-le-plan/"), ("Concept clé : cavitation et NPSH", "/concepts/cavitation-et-npsh/"), ("Concept clé : la puissance hydraulique", "/concepts/puissance-hydraulique/")],
fichiers=[],
rendus={'ep12-salle-eau': ("La salle d'eau de la chambre 1, avec une douche sans marche au fond et un lavabo à gauche", "La salle d'eau de la chambre 1. Une douche sans marche demande une pente et une évacuation prévues dans l'épaisseur du sol.")},
image=dict(figure='figures/ep12-colonne.svg', points=["Bâche de 6 m³ : 3 jours d'eau", "Pompe : 3,0 m³/h à 30 m", "Orage sur le toit : 10,6 L/s"]),
post=dict(citation="Devant tant d'ouvrages indispensables, qui portent tant d'eaux, comparez, si vous voulez, les pyramides oisives ou les œuvres des Grecs, inutiles bien que célèbres !", original="With such an array of indispensable structures carrying so many waters, compare, if you will, the idle Pyramids or the useless, though famous, works of the Greeks!", auteur="Frontin", qualite="administrateur des eaux de Rome, auteur d'un traité sur les aqueducs de la ville", source="Des aqueducs de la ville de Rome, chapitre 16, fin du premier siècle, traduit d'après la version anglaise de C. E. Bennett", url_source="https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Frontinus/De_Aquis/Bennett/1*.html", traduit=True, langue="latin, par la version anglaise de C. E. Bennett",
 texte="📐 *Série · Concevoir un R+2* (épisode 12 sur 16)\n\n*L'eau arrive, tombe du ciel et repart : trois calculs.*\n\n💧 12 habitants, 3 jours de coupure : bâche de 6 m³\n⚙️ Pompe : 3,0 m³/h à 30 m\n🌧️ Orage : 10,6 L/s sur le toit, deux descentes à entrée conique\n⚠️ Une fosse vide peut flotter : on la garde en eau\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/12-plomberie-et-assainissement/"),
en=dict(
titre="Plumbing and drainage",
question="How does water arrive, and where does it go?",
chapo="Twelve residents, three days without mains water, a heavy storm and a septic tank that could float. We follow the water step by step, from the street connection to the soil of the yard.",
hero_svg=HERO("A three-storey house: water leaves a tank, rises with a pump, then goes down to a septic tank, and rain has its own pipe", ('tank', 'septic', 'rain', 'clean water', 'waste water')),
sections=[
dict(id='debit', toc='The flow', titre='Step 1: how much water at the same time?', html=TBL(("Appliance (one flat)", "Number", "Basic flow (L/s)", "Total (L/s)"), (
 ('Kitchen sink', '1', '0.20', '0.20'), ('Washing machine', '1', '0.20', '0.20'), ('Laundry sink', '1', '0.20', '0.20'), ('Washbasin', '2', '0.20', '0.40'), ('Bath', '1', '0.33', '0.33'), ('Shower', '1', '0.20', '0.20'), ('WC with cistern', '2', '0.12', '0.24'), ('<b>Total</b>', '<b>9</b>', '', '<b>1.77</b>')), (1, 2, 3)) + '''<div class="col"><p>Origin of the flows: DTU 60.11, the French plumbing code of practice. But nobody opens nine taps at once. Above 5 appliances, we reduce the total with a <b>simultaneity factor</b>, written y. The more appliances there are (n), the lower it gets.</p></div>
<div class="eq">y = 0.8 ÷ √(n − 1); probable flow = y × total; diameter = √(4 × flow ÷ (π × velocity))</div>
<div class="calc"><span>Worked example</span><ol>
<li><b>One flat:</b> y = 0.8 ÷ √8 = 0.283. Flow: 0.283 × 1.77 = <b>0.50 L/s</b>.</li>
<li>At 1 m/s, to stay quiet inside the flat: bore of <b>25 mm</b>.</li>
<li><b>All three flats:</b> 27 appliances and 5.31 L/s in total. y = 0.8 ÷ √26 = 0.157. Flow: 0.157 × 5.31 = <b>0.83 L/s</b>, or 3.0 m³/h.</li>
<li>At 1.5 m/s in the riser: bore of <b>27 mm</b>.</li>
</ol></div>
<div class="note"><b>Bore:</b> the inside diameter is what counts. The figure printed on the pipe is often the outside one. Read the catalogue and take the next size up. Too small, and the pipe whistles and knocks. Too big, and it is expensive and water stagnates in it.</div>'''),
dict(id='reserve', toc='Tank and pump', titre='Step 2: the reserve and the pump', html='''<div class="col"><p><b>Our assumptions:</b> 12 residents, 150 L per person per day, 3 days without mains water. Ask the neighbours the real question: how long does a water cut last here?</p></div>
<div class="calc"><span>Worked example</span><ol>
<li><b>Water tank:</b> 12 × 150 × 3 = 5,400 L, or 5.4 m³. We take <b>6 m³</b>.</li>
<li><b>Height to climb:</b> from the bottom of the tank (1.50 m below finished floor) to the shower head on the second floor: 1.50 + 2 × 3.06 + 2.10 = <b>9.72 m</b>.</li>
<li><b>Pressure wanted</b> at the tap: 15 m of water, or 1.5 bar.</li>
<li><b>Friction</b> in the pipes, taken as 20%: 0.20 × (9.72 + 15) = <b>4.94 m</b>.</li>
<li><b>Total:</b> 9.72 + 15 + 4.94 = <b>29.7 m</b>. This is the head the pump must supply, at 3.0 m³/h.</li>
<li><b>Power given to the water:</b> 9.81 × 0.000833 × 29.7 = 0.24 kW. With an efficiency of 0.5, we need 0.49 kW. We choose a standard <b>0.75 kW</b> motor.</li>
</ol></div>''' + FIG('ep12-colonne', 'Diagram of the buried tank, the pump and the riser serving three flats', 'We give the supplier a precise duty point: 3.0 m³/h at 30 m. Not just “a pump for three floors”.') + '''<div class="col"><p>A <b>booster set</b> is a pump with a small pressure vessel and a controller: it starts when the pressure drops. It costs more than a plain pump, and without power it stops. So it is one of the loads on the generator (episode 14). It also needs a cut-out that stops the pump when the tank is empty.</p></div>'''),
dict(id='chaude', toc='Hot water', titre='Step 3: hot water, close to the shower', html='''<div class="col"><p>Each flat has a 100 L, 1.5 kW water heater in the laundry. The bathroom is right next to it. But the shower of bedroom 1 is at the other end.</p></div>
<div class="calc"><span>Worked example</span><ol>
<li><b>Heating:</b> from 25 to 60 °C, 100 L need 100 × 4.19 × 35 ÷ 3,600 = 4.1 kWh. At 1.5 kW, that takes about <b>2 h 45 min</b>.</li>
<li><b>Waiting:</b> about 20 m of pipe with a 13 mm bore hold 20 × 0.133 = 2.7 L. At 0.20 L/s, cold water runs for <b>13 seconds</b> before hot water arrives.</li>
</ol></div>
<div class="col"><p>This is a real flaw in our plan with two wet cores. Two answers: insulate the pipe, which keeps the water hot between two showers close together, or add a small heater in the shower room. The second avoids the wait, but takes up space and adds an appliance to maintain.</p></div>{{rendu:ep12-salle-eau}}'''),
dict(id='usees', toc='Waste water', titre='Step 4: letting waste water fall', html=FIG('ep12-evacuations', 'Waste water profile: the stack rises above the roof, the collector drops 26 cm to the septic tank, then water soaks away', 'The fall does the work. No pump, no power.') + '''<div class="col"><ul class="lst">
<li><b>The fall:</b> 2%, or 26 cm over our 12.8 m collector (episode 7). Too flat, and the pipe clogs up.</li>
<li><b>The Ø 100 stack rises above the roof.</b> Falling water sucks air behind it. Without that air supply, it would empty the <b>traps</b>, the water-filled bends that block smells.</li>
<li><b>The septic tank breathes too.</b> A 100 mm pipe takes its gases up to the roof, away from windows.</li>
<li><b>An inspection chamber</b> at each change of direction: that is where blockages are cleared.</li>
<li><b>Two separate networks.</b> Rainwater never enters the septic tank: a storm would flush the sludge straight into the soakaway bed.</li>
</ul></div>'''),
dict(id='pluie', toc='Rain', titre='Step 5: the storm on the roof', html='''<div class="col"><p><b>Our assumption:</b> rainfall of 270 mm per hour. This is the French design value for the tropical overseas territories (0.075 L/s per m²). A local measurement will replace it.</p></div>
<div class="calc"><span>Worked example</span><ol>
<li><b>Area:</b> the 127.5 m² roof and the small 14.0 m² roof over the balcony, or 141.4 m².</li>
<li><b>Flow:</b> 141.4 × 270 ÷ 3,600 = <b>10.6 L/s</b>. A bucketful every second.</li>
<li><b>Area of our two Ø 100 downpipes:</b> 2 × 78.5 = <b>157 cm²</b>.</li>
<li><b>Straight outlet:</b> 1 cm² per m² in mainland France, plus 50% in the tropics. 141.4 × 1.5 = 212 cm² <span class="ko">NO</span></li>
<li><b>Tapered outlet:</b> 0.70 cm² per m², plus 50%. 141.4 × 1.05 = 149 cm² <span class="ok">OK</span></li>
</ol></div>''' + FIG('ep12-entree-pluie', 'Two rain outlets in section: the straight one is too small, the tapered one is enough', 'Together our two downpipes offer 157 cm². With tapered outlets they are enough. With straight outlets, we would need two 125 mm pipes.') + '''<div class="col"><ul class="lst">
<li><b>Two overflows</b> (openings in the roof edge). If a leaf blocks a downpipe, water leaves instead of rising. Each one offers at least the area of a downpipe.</li>
<li><b>A leaf guard</b>, the small basket on each outlet, stops leaves. It needs cleaning, so we keep access to the roof.</li>
<li><b>A roof gutter</b> has a fall of at least 1% (Furushio, p. 50 and 52). We avoid running it inside the house: there, a leak becomes a flood.</li>
<li><b>The small roof over the balcony</b> is on the other side of the raised edge. Its water cannot reach the north: so it has its own outlet on the south side, shown on the roof plan.</li>
</ul></div>
<div class="calc"><span>Worked example: down to the street</span><ol>
<li><b>The route:</b> a buried pipe along each side of the house, about 18 m to the street gutter (plan in episode 7).</li>
<li><b>Flow on each side:</b> 10.6 ÷ 2 = <b>5.3 L/s</b>.</li>
<li><b>A 125 mm pipe</b> laid at 1% carries about 9.6 L/s when full (Manning's formula, n = 0.011) <span class="ok">OK</span></li>
<li><b>Drop:</b> 18 × 0.01 = <b>18 cm</b>. The bottom of the street gutter must be lower than the end of the pipe: we measure it before digging.</li>
</ol></div>
<div class="col"><p>Sending this water to the street needs the town hall's agreement. Without a gutter, or if it overflows in every storm, we must keep the water on the plot and redraw the yard.</p></div><figure class="fig plan"><img src="/serie-r-plus-2/plans/A09-toit.svg" alt="Flat roof plan with its falls, two rainwater outlets, overflows and the hatch"><figcaption>The flat roof seen from above: falls, rainwater outlets and overflows.</figcaption></figure>'''),
dict(id='fosse', toc='The septic tank', titre='Step 6: a septic tank big enough, and heavy enough', html='''<div class="col"><p><b>The volume</b> follows the number of main rooms, meaning living rooms and bedrooms: 3 m³ up to 5 rooms, then 1 m³ per room (DTU 64.1). We have 3 per flat, so 9. We need 3 + (9 − 5) = <b>7 m³</b>.</p>
<p><b>The weight</b> is the trap people forget. In waterlogged ground, an empty tank behaves like a boat.</p></div>
<div class="calc"><span>Worked example</span><ol>
<li><b>Concrete tank:</b> 3.50 × 2.00 × 2.00 m outside, 15 cm walls, 20 cm base. Total volume: 14.0 m³. Volume of concrete: 5.02 m³.</li>
<li><b>Empty weight:</b> 5.02 × 25 = <b>126 kN</b>.</li>
<li><b>Uplift</b> if groundwater rises to the top: 14.0 × 10 = <b>140 kN</b>. Uplift wins: the empty tank floats <span class="ko">NO</span></li>
<li><b>Tank full of water:</b> 7.07 m³ of water add 71 kN. 126 + 71 = <b>196 kN</b>, more than 140 <span class="ok">OK</span></li>
<li><b>Or add ballast:</b> for a 5% margin when empty, 1.05 × 140 − 126 = 21 kN are missing. Under water, concrete weighs only 15 kN per m³: we need 1.4 m³ more.</li>
</ol></div>''' + FIG('ep12-fosse-flotte', 'On the left an empty tank that floats, on the right a tank full of water that stays in place', 'After each emptying, the tank is refilled at once with clean water.') + '''<div class="col"><ul class="lst">
<li><b>The simple rule:</b> empty it in the dry season, then refill at once. It costs nothing, but it depends on someone remembering. Ballast or anchors cost more, and cannot be forgotten.</li>
<li><b>The soakaway bed:</b> 31.6 m² receive 12 × 150 = 1,800 L per day, or 57 L per m². The soil test will tell whether our ground can drink that much.</li>
<li><b>Emptying:</b> when sludge fills half the volume, about every 4 years.</li>
</ul></div>'''),
dict(id='defauts', toc='What works less well', titre='What works less well, and other methods', html=TBL(("Finding", "What we do about it"), (
 ("The bathroom is about 14 m of pipe from the shared shaft", "One stop valve per wet core, and a pipe of the right size all the way"),
 ("The stack of the shower room landed on a floor joist", "The joist is shifted on the formwork plan, before the concrete (episode 8)"),
 ("Waste water goes to the yard, away from the street", "If a sewer comes to the street one day, a new pipe to the south will be needed. We leave an empty sleeve along the west side"),
 ("The soakaway bed sits at the minimum distances", "No extension of the house to the north"))) + '''<div class="duo"><div><h3><span class="tg">France</span> the y factor</h3><p>A short formula based on the number of appliances. Easy to do by hand. It is the one we follow.</p></div><div><h3><span class="tg">United States</span> fixture units</h3><p>Each appliance is worth points, turned into a flow by Hunter's curve (1940). For recent homes, an IAPMO calculator takes water-saving taps into account.</p></div></div>'''),
dict(id='retenir', toc='Key points', titre='Key points', html='''<ol class="steps">
<li><b>1</b><h3>Water coming in</h3><p>A 6 m³ reserve, then a pump giving 3.0 m³/h at 30 m. The rest is a question of pipe size.</p></li>
<li><b>2</b><h3>Water falling</h3><p>10.6 L/s in a storm: two Ø 100 downpipes are enough with tapered outlets and two overflows.</p></li>
<li><b>3</b><h3>Water leaving</h3><p>A 2% fall, a 7 m³ septic tank, and always water inside so that it does not float.</p></li>
</ol><div class="col"><p>Water has found its way. In episode 13, we deal with the water floating in the air.</p></div>'''),
],
sources=[
 ("DTU 60.11, basic appliance flows (table reproduced in a thesis of the École polytechnique de Thiès)", "https://beep.ird.fr/collect/thies/index/assoc/HASH478a.dir/pfe.gc.0109.pdf"),
 ("Caleffi, Hydraulique n° 7: simultaneity factor and velocities", "https://www.caleffi.com/sites/default/files/news/issue-ydraulique-7_0.pdf"),
 ("Fédération française du bâtiment, rainwater drainage (NF DTU 60.11 part 3): intensities and overflows", "https://www.ffbatiment.fr/techniques-batiment/equipements-techniques/plomberie-sanitaire/dossier/le-dimensionnement-des-evacuations-des-eaux-pluviales"),
 ("Thermexcel, drainage calculations: 1 cm² per m², 0.70 cm² with a tapered outlet, overseas increase", "https://www.thermexcel.com/french/divers/Thermexcel%20-%20Programme%20SanitEvac%20-Calcul%20evacuation%202014.pdf"),
 ("Agence qualité construction, sheet C13: flat roofs in the tropics (areas increased by 50%, overflows)", "https://qualiteconstruction.com/wp-content/uploads/2024/01/fi-pathologie-batiment-c13-toitures-terrasses-balcons-coursives-milieu-tropical-outre-mer.pdf"),
 ("Exposé du NF DTU 64.1, assainissement autonome (presentation of the French code of practice): tank volume, distances, fall, ventilation", "https://reseau-eau.educagri.fr/files/fichierRessource1_NF-DTU-64.1.pdf"),
 ("Vienne Condrieu Agglomération, septic tank sheet: ventilation, emptying, refilling", "https://www.vienne-condrieu-agglomeration.fr/fileadmin/mediatheque/documents/Cycle_de_l_eau/Fiches_techniques/la_fosse_toutes_eaux.pdf"),
 ("Office international de l'eau, septic tanks: uplift on an empty tank", "https://www.oieau.fr/ReFEA/fiches/FossesSeptiques/FSconstruction6.pdf"),
 ("Luis Furushio, Graphic Guide to Residential Design, 2024: p. 50 and 52 (gutters)", None),
 ("NIST, R. B. Hunter, Methods of Estimating Loads in Plumbing Systems (1940)", "https://www.nist.gov/node/1676496"),
 ("IAPMO, Water Demand Calculator", "https://www.iapmo.org/we-stand/water-demand-calculator/"),
 ("Frontinus, The Aqueducts of Rome, chapter 16, English translation by C. E. Bennett", "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Frontinus/De_Aquis/Bennett/1*.html"),
],
liens=[("Episode 7: services in the plan", "/serie-r-plus-2/07-reseaux-dans-le-plan/"), ("Key concept: cavitation and NPSH", "/concepts/cavitation-et-npsh/"), ("Key concept: hydraulic power", "/concepts/puissance-hydraulique/")],
rendus={'ep12-salle-eau': ("The shower room of bedroom 1, with a level-access shower at the back and a washbasin on the left", "The shower room of bedroom 1. A level-access shower needs a fall and a drain planned within the floor thickness.")},
))
