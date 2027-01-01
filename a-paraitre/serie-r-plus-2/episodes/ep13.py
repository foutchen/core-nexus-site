# -*- coding: utf-8 -*-
def FIG(n, alt, leg): return f'<figure class="fig"><img src="/serie-r-plus-2/figures/{n}.svg" alt="{alt}"><figcaption>{leg}</figcaption></figure>'
def TBL(tete, lignes, num=()): return '<div class="tbl"><table><tr>' + ''.join(f'<th>{t}</th>' for t in tete) + '</tr>' + ''.join('<tr>' + ''.join(f'<td class="n">{c}</td>' if i in num else f'<td>{c}</td>' for i, c in enumerate(l)) + '</tr>' for l in lignes) + '</table></div>'
def HERO(alt, t): return f'''<svg viewBox="0 0 480 360" role="img" aria-label="{alt}"><defs><marker id="e13a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<rect x="90" y="74" width="300" height="214" class="ln" fill="#fff"/><path class="ln thick" d="M78 74H402M20 288H460"/>
<rect x="300" y="92" width="74" height="26" rx="6" class="bx"/><text x="337" y="111" class="lb s" text-anchor="middle">{t[0]}</text>
<path class="lc" d="M322 128L312 236" marker-end="url(#e13a)"/><path class="lc" d="M342 128L342 236" marker-end="url(#e13a)"/>
<path class="ln" d="M110 288V214H118V248H262V288"/><rect x="118" y="230" width="140" height="20" rx="8" class="fw"/><rect x="124" y="218" width="38" height="14" rx="6" class="ln" fill="#fff"/>
<path class="ln" d="M196 74V92"/><path class="ln thick" d="M140 96H252"/><circle cx="196" cy="96" r="7" class="fi"/>
<path class="ln thick dash" d="M374 106H424V270" marker-end="url(#e13a)"/><text x="412" y="308" class="sk sm" text-anchor="middle">{t[1]}</text>
<circle cx="46" cy="40" r="19" class="fy"/><path class="lc dash" d="M60 54L100 84"/><text x="108" y="52" class="sk c">{t[2]}</text><text x="186" y="206" class="sk" text-anchor="middle">{t[3]}</text></svg>'''
EP = dict(
num=13, slug='13-climatisation-et-ventilation', pole=2,
titre="Climatisation et ventilation",
question="Quelle puissance de climatiseur pour un séjour en climat tropical ?",
chapo="Un climatiseur refroidit, mais il sèche aussi l'air. On réduit d'abord le soleil, puis on fait le compte poste par poste, et on place l'appareil sans souffler sur le lit.",
hero_svg=HERO("Une chambre en coupe avec un climatiseur qui souffle au pied du lit, un ventilateur de plafond et un tuyau qui évacue l'eau", ('clim', 'eau', 'soleil : on le réduit', 'pas de jet sur le lit')),
sections=[
dict(id='avant', toc='Avant la machine', titre="D'abord, avoir moins chaud", html='''<div class="col"><p>Le meilleur climatiseur est celui qu'on n'a pas eu besoin d'acheter plus gros. Avant de calculer, on arrête la chaleur dehors.</p><ul class="lst">
<li><b>Le soleil :</b> balcon au sud, casquettes de 0,80 m au nord, peu d'ouvertures à l'est et à l'ouest (épisode 3).</li>
<li><b>Le toit :</b> au dernier étage, c'est lui le premier radiateur. On l'isole.</li>
<li><b>La cuisson :</b> la hotte rejette sa chaleur dehors avant qu'elle n'atteigne le séjour.</li></ul></div>
''' + TBL(('Nos hypothèses', 'Valeur'), (
 ('Air dehors', '32 °C, très humide (24,2 g d’eau par kg d’air)'), ('Air dedans', '26 °C, confortable (11,6 g d’eau par kg d’air)'), ('Air neuf', '25 m³/h par personne'), ('Une personne au repos', '130 W'), ('Éclairage', '6 W par m²'), ('Soleil à travers une vitre à l’ombre', '38 W par m² de vitre'), ('Conduction', 'vitre 5,8 ; mur 2,4 ; toit nu 3,3 ; toit isolé 0,6 W par m² et par degré'))),
),
dict(id='air-neuf', toc="L'air neuf", titre="L'air neuf : de l'eau plus que de la chaleur", html='''<div class="col def"><p>Une pièce fermée devient vite lourde. Il faut <b>18 à 30 m³ d'air neuf par heure et par personne</b>. Nous prenons 25. Mais cet air arrive chaud, et surtout plein de vapeur d'eau.</p><p>Pour compter les deux à la fois, on utilise l'<b>enthalpie</b> : toute l'énergie contenue dans un kilo d'air, sa chaleur et celle de sa vapeur. C'est comme peser une valise avec ce qu'il y a dedans.</p></div>
<div class="eq">froid de l'air neuf (kW) = débit (m³/h) × 1,16 ÷ 3 600 × écart d'enthalpie (kJ/kg)</div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>Enthalpie dehors : 94,2 kJ/kg. Dedans : 55,7 kJ/kg. Écart : <b>38,4 kJ/kg</b>.</li>
<li>Six personnes : 6 × 25 = 150 m³/h.</li>
<li>Froid nécessaire : 150 × 1,16 ÷ 3 600 × 38,4 = <b>1,86 kW</b>.</li>
<li>La baisse de température seule ne demande que 1,006 × 6 = 6 kJ/kg. Le reste, environ cinq sixièmes, sert à retirer l'eau.</li>
</ol></div>
<div class="img"><span>L'image à retenir</span><p>En climat humide, un climatiseur est d'abord une machine à sécher l'air.</p></div>'''),
dict(id='bilan', toc='Le bilan', titre='Le séjour et la cuisine, poste par poste', html='''<div class="col"><p>Le séjour, l'entrée et la cuisine sont ouverts l'un sur l'autre. On les compte donc ensemble : 25,9 + 2,3 + 14,6 = <b>42,8 m²</b>.</p></div>
<div class="calc"><span>Exemple de calcul, étage courant</span><ol>
<li>Air neuf : <b>1 857 W</b>.</li>
<li>Six personnes : 6 × 130 = <b>780 W</b>.</li>
<li>Éclairage : 42,8 × 6 = <b>257 W</b>. Cuisson et appareils : <b>800 W</b>.</li>
<li>Soleil : 20,16 m² de vitres × 38,4 = <b>774 W</b>.</li>
<li>Chaleur à travers les vitres : 20,16 × 5,8 × 6 °C = <b>702 W</b>.</li>
<li>Murs de façade : 11,17 m² × 2,4 × 6 °C = <b>161 W</b>.</li>
<li>Total : 5 331 W. Avec 10 % de marge : <b>5,9 kW</b>, soit environ 20 000 BTU/h.</li>
</ol></div>''' + FIG('ep13-bilan', "Barres horizontales : l'air neuf pèse 1 860 W, loin devant les autres postes ; le toit nu ajoute 2 120 W, le toit isolé 380 W", "L'air neuf est le premier poste. Sous le toit, l'isolant divise l'apport par plus de cinq.") + '''<div class="col"><p>Le <b>BTU/h</b> est l'unité des étiquettes : 1 kW vaut 3 412 BTU/h. Au dernier étage, le toit ajoute sa part. Nu, il fait monter le besoin à 8,2 kW. Isolé, il le ramène à 6,3 kW. L'isolant coûte une fois. L'électricité, tous les mois.</p></div>'''),
dict(id='appareil', toc="Choisir l'appareil", titre="Choisir l'appareil : ni trop petit, ni trop gros", html=TBL(('Taille courante', 'Froid', 'Pour notre séjour (5,9 kW)'), (
 ('9 000 BTU/h', '2,6 kW', '<span class="ko">NON</span>'), ('12 000 BTU/h', '3,5 kW', '<span class="ko">NON</span> seul, <span class="ok">OK</span> par deux'), ('18 000 BTU/h', '5,3 kW', '<span class="ko">NON</span>, un peu juste'), ('24 000 BTU/h', '7,0 kW', '<span class="ok">OK</span>')), (1,)) + '''<div class="col"><ul class="lst">
<li><b>Notre choix :</b> un appareil de 24 000 BTU/h à vitesse variable (« inverter »). Le même convient aux trois étages, si le toit est isolé. Avec un toit nu, 7,0 kW ne suffiraient plus.</li>
<li><b>L'autre solution :</b> deux appareils de 12 000. On n'en allume qu'un quand on est deux. En échange, il faut deux unités dehors, deux liaisons et deux entretiens.</li>
<li><b>Trop gros, c'est raté aussi.</b> La pièce refroidit si vite que l'appareil s'arrête avant d'avoir séché l'air. On a froid, et c'est moite. La vitesse variable réduit ce défaut, sans l'effacer.</li>
<li><b>Sa place :</b> contre le mur de la gaine commune, au-dessus du meuble de télévision. Il souffle dans la longueur de la pièce, et ses tuyaux sont tout de suite dans la gaine. Le canapé est en face : on règle les volets vers le haut.</li>
</ul></div>'''),
dict(id='chambre', toc='La chambre', titre='La chambre 1 : où souffler ?', html='''<div class="calc"><span>Exemple de calcul, chambre 1 (14,0 m²)</span><ol>
<li>Air neuf de 2 personnes : 50 m³/h, soit 619 W. Les 2 personnes : 260 W.</li>
<li>Éclairage 84 W, appareils 100 W.</li>
<li>Fenêtre de 2,61 m² : soleil 100 W, chaleur 91 W. Mur : 111 W.</li>
<li>Total : 1 365 W. Avec 10 % de marge : <b>1,5 kW</b>, soit 5 100 BTU/h.</li>
</ol></div>
<div class="col"><p>Le plus petit appareil courant fait 9 000 BTU/h, soit 1,8 fois le besoin. Il est donc un peu trop gros. On le prend à vitesse variable, et on utilise le mode « séchage » les soirs humides.</p></div>''' + FIG('ep13-chambre', "Plan de la chambre 1 : le climatiseur est au-dessus de la fenêtre nord et souffle au pied du lit, l'emplacement en face du lit est barré", "Le jet suit le passage, au pied du lit. En face des oreillers, il soufflerait sur les visages toute la nuit.") + '''<div class="col"><ul class="lst">
<li><b>La place :</b> au-dessus de la fenêtre nord, décalé vers la droite. Il reste 41 cm entre le haut de la fenêtre et le plafond, pour un appareil d'environ 30 cm.</li>
<li><b>L'inconvénient :</b> la tringle à rideau doit être plus courte ou plus basse, et le nettoyage du filtre demande un escabeau.</li>
<li><b>L'eau :</b> l'air séché laisse de l'eau, les <b>condensats</b>. Pour le séjour plein, comptez 2,2 L par heure rien qu'avec l'air neuf : un seau de 10 L en moins de 5 heures. Un petit tuyau en pente la mène aux eaux usées, à travers un siphon. Jamais le long de la façade.</li>
</ul></div>{{rendu:ep13-chambre}}'''),
dict(id='ventilateur', toc='Le ventilateur', titre='Le ventilateur de plafond : 21 cm pour tout loger', html=FIG('ep13-hauteurs', "Coupe de la chambre 1 : plafond à 2,81 m, pales du ventilateur au-dessus de 2,60 m, climatiseur au-dessus de la fenêtre", "Entre le plafond et les pales, il reste 21 cm au plus : il faut un modèle plaqué.") + '''<div class="col"><p>Un ventilateur ne refroidit pas la pièce. Il refroidit les gens, en faisant bouger l'air sur la peau. On supporte alors une consigne plus haute, et le climatiseur travaille moins.</p><ul class="lst">
<li><b>La hauteur :</b> pales à 2,60 m du sol au moins, et 3 m si elles sont en métal (Furushio, p. 248).</li>
<li><b>Chez nous :</b> 2,81 − 2,60 = 21 cm. Un modèle plaqué au plafond, à pales de bois ou de plastique, passe. Des pales en métal, non.</li>
<li><b>Jamais sous une poutre :</b> à 2,61 m, il ne reste rien. On le centre entre les poutres.</li></ul></div>'''),
dict(id='air', toc="L'air qui circule", titre="Faire sortir l'air humide, laisser entrer le vent", html=FIG('ep13-flux', "Plan du logement : le vent traverse du séjour à la cuisine, les deux chambres n'ont qu'une façade, l'air humide sort par la hotte et les deux salles d'eau", "En bleu, le vent quand on ouvre. En rouge, l'air humide que l'on extrait.") + '''<div class="col"><ul class="lst">
<li><b>L'extraction :</b> 105 m³/h en cuisine, 30 dans la salle de bains, 15 dans la salle d'eau. Ce sont les débits français pour un logement de 3 pièces principales (arrêté du 24 mars 1982). Total : 150 m³/h si tout tourne.</li>
<li><b>La hotte rejette dehors</b> (Furushio, p. 239). Une hotte à filtre rend la vapeur à la cuisine. La nôtre sort par le mur nord, à 2 m de la plaque, sous la poutre.</li>
<li><b>Une fenêtre ou une extraction</b> dans chaque salle d'eau (Furushio, p. 237). Nous avons les deux.</li>
<li><b>L'air extrait doit être remplacé.</b> On prévoit des entrées d'air dans le séjour et les chambres, et un jour de 1 cm sous les portes (usage).</li>
<li><b>Les moustiquaires</b> freinent l'air. On les met quand même, sur toute la surface ouvrante, et on les lave : pleines de poussière, elles bouchent le passage.</li>
</ul></div>
<div class="duo"><div><h3><span class="tg">France</span> par pièce</h3><p>On fixe un débit pour chaque pièce humide. Simple à vérifier, pièce par pièce.</p></div><div><h3><span class="tg">États-Unis</span> par logement</h3><p>La norme ASHRAE 62.2 part de la surface et des chambres. Pour nos 93 m² et 2 chambres : 0,15 × 93 + 3,5 × 3 = 24 L/s, soit environ 88 m³/h en continu.</p></div></div>'''),
dict(id='defauts', toc='Ce qui va moins bien', titre="Ce qui va moins bien, et ce qu'on en fait", html=TBL(('Constat', "Ce qu'on en fait"), (
 ("Le séjour est traversé par le vent, les chambres non : elles n'ont qu'une façade ouverte", "Le jour, porte ouverte, l'air du séjour passe par la chambre 1. La nuit, une grille au-dessus de la porte et le ventilateur aident. La grille laisse aussi passer les voix"),
 ("Le vent entre par 7,2 m² d'ouvrants au sud et ne trouve que 2,9 m² au nord. Furushio (p. 14) conseille l'inverse", "On ouvre en grand la baie de la cuisine, et on garde les fenêtres du nord ouvertes quand le climatiseur est arrêté"),
 ("Les unités extérieures sont sur le toit : discrètes et loin des oreilles, mais la liaison depuis le rez-de-chaussée dépasse 14 m", "On vérifie la longueur permise par la notice. Sinon, une unité sur un support au nord, à l'écart des fenêtres"),
 ("Sur le toit, elles chauffent au soleil et prennent le vent", "De l'espace autour, un auvent léger qui laisse passer l'air, et des fixations calculées"))) + '''<div class="note"><b>Fenêtre ouverte ou climatiseur, pas les deux :</b> l'air humide qui entre oblige la machine à sécher le dehors.</div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Moins de chaleur d'abord</h3><p>De l'ombre et un toit isolé : 6,3 kW au lieu de 8,2 au dernier étage.</p></li>
<li><b>2</b><h3>Compter, puis choisir</h3><p>5,9 kW pour le séjour, 1,5 kW pour la chambre. Trop gros sèche mal.</p></li>
<li><b>3</b><h3>Penser à l'eau et au lit</h3><p>Un tuyau pour les condensats, et un jet qui passe au pied du lit.</p></li>
</ol><div class="col"><p>Ces machines demandent du courant. À l'épisode 14, on dessine leurs circuits et on choisit les lampes.</p></div>'''),
],
sources=[
 ("Luis Furushio, Graphic Guide to Residential Design, 2024 : p. 14 (ouvertures et vent), p. 237 et 239 (ventilation, hotte), p. 248 (ventilateur de plafond)", None),
 ("Arrêté du 24 mars 1982 relatif à l'aération des logements (France)", "https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000862344"),
 ("ACCA, norme ASHRAE 62.2-2016 : débit de ventilation des logements", "https://hvac-blog.acca.org/2016-update-ashrae-62-2/"),
 ("Ministère de la Transition écologique, RTAA DOM 2016 : protection solaire en climat tropical", "https://rt-re-batiment.developpement-durable.gouv.fr/IMG/pdf/rtaa2016_protection_solaire_v2.0.pdf"),
 ("Ressources naturelles Canada, guide des climatiseurs individuels : effet d'un appareil trop grand", "https://ressources-naturelles.canada.ca/histoires/pleins-feux-efficacite-energitique/guide-climatiseurs-individuels"),
 ("U.S. Energy Information Administration, 1 kWh = 3 412 Btu", "https://www.eia.gov/tools/glossary/index.php?id=kilowatthour"),
 ("Sadi Carnot, Réflexions sur la puissance motrice du feu, 1824", "https://inters.org/files/carnot1872_french.pdf"),
],
liens=[("Le classeur de calcul de la maison (Excel)", "/serie-r-plus-2/calculs/r-plus-2-calculs.xlsx"), ("Épisode 3 : soleil, vent et pluie", "/serie-r-plus-2/03-soleil-vent-et-pluie/"), ("Épisode 14 : électricité et éclairage", "/serie-r-plus-2/14-electricite-et-eclairage/"), ("Concept clé : la ventilation naturelle", "/concepts/ventilation-naturelle/")],
fichiers=['calculs/r-plus-2-calculs.xlsx'],
rendus={'ep13-chambre': ("La chambre 1 avec un ventilateur de plafond, un climatiseur sur un mur de côté et la fenêtre nord", "La chambre 1. L'appareil est placé sur un côté : il rafraîchit la pièce sans souffler sur le lit.")},
image=dict(figure='figures/ep13-chambre.svg', points=["Séjour : 5,9 kW, pas au hasard", "Chambre : 1,5 kW suffisent", "Le jet passe au pied du lit"]),
post=dict(citation="Développer cette puissance, l'approprier à notre usage, tel est l'objet des machines à feu.", original="", auteur="Sadi Carnot", qualite="ingénieur et physicien français, fondateur de la thermodynamique", source="Réflexions sur la puissance motrice du feu et sur les machines propres à développer cette puissance, 1824", url_source="https://inters.org/files/carnot1872_french.pdf", traduit=False, langue="français",
 texte="📐 *Série · Concevoir un R+2* (épisode 13 sur 16)\n\n*Quelle clim pour un séjour de 43 m² ouvert sur la cuisine ?*\n\n❄️ 5,9 kW, et le premier poste est l'humidité de l'air neuf\n🏠 Sous le toit : 8,2 kW sans isolant, 6,3 kW avec\n🛏️ Le jet passe au pied du lit, jamais sur les visages\n💧 2,2 L d'eau par heure à évacuer\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/13-climatisation-et-ventilation/"),
en=dict(
titre="Air conditioning and ventilation",
question="How powerful should a living-room air conditioner be in a tropical climate?",
chapo="An air conditioner cools, but it also dries the air. We cut the sun first, then add up the load item by item, and place the unit so that it does not blow on the bed.",
hero_svg=HERO("A bedroom in section with an air conditioner blowing at the foot of the bed, a ceiling fan and a pipe that drains the water", ('AC', 'water', 'sun: cut it first', 'no jet on the bed')),
sections=[
dict(id='avant', toc='Before the machine', titre='First, gain less heat', html='''<div class="col"><p>The best air conditioner is the one you did not have to buy bigger. Before calculating, we stop the heat outside.</p><ul class="lst">
<li><b>The sun:</b> balcony on the south side, 0.80 m canopies on the north side, few openings to the east and west (episode 3).</li>
<li><b>The roof:</b> on the top floor, it is the biggest radiator. We insulate it.</li>
<li><b>Cooking:</b> the hood throws its heat outside before it reaches the living room.</li></ul></div>
''' + TBL(('Our assumptions', 'Value'), (
 ('Outdoor air', '32 °C, very humid (24.2 g of water per kg of air)'), ('Indoor air', '26 °C, comfortable (11.6 g of water per kg of air)'), ('Fresh air', '25 m³/h per person'), ('One person at rest', '130 W'), ('Lighting', '6 W per m²'), ('Sun through shaded glass', '38 W per m² of glass'), ('Conduction', 'glass 5.8; wall 2.4; bare roof 3.3; insulated roof 0.6 W per m² and per degree'))),
),
dict(id='air-neuf', toc='Fresh air', titre='Fresh air: more water than heat', html='''<div class="col def"><p>A closed room soon feels stuffy. It needs <b>18 to 30 m³ of fresh air per hour and per person</b>. We take 25. But this air comes in hot and, above all, full of water vapour.</p><p>To count both at once, we use <b>enthalpy</b>: all the energy held in one kilogram of air, its own heat and that of its vapour. It is like weighing a suitcase with everything inside.</p></div>
<div class="eq">cooling for fresh air (kW) = flow (m³/h) × 1.16 ÷ 3,600 × enthalpy difference (kJ/kg)</div>
<div class="calc"><span>Worked example</span><ol>
<li>Outdoor enthalpy: 94.2 kJ/kg. Indoor: 55.7 kJ/kg. Difference: <b>38.4 kJ/kg</b>.</li>
<li>Six people: 6 × 25 = 150 m³/h.</li>
<li>Cooling needed: 150 × 1.16 ÷ 3,600 × 38.4 = <b>1.86 kW</b>.</li>
<li>Lowering the temperature alone takes only 1.006 × 6 = 6 kJ/kg. The rest, about five sixths, goes into removing water.</li>
</ol></div>
<div class="img"><span>The image to remember</span><p>In a humid climate, an air conditioner is first of all a machine for drying air.</p></div>'''),
dict(id='bilan', toc='The load', titre='Living room and kitchen, item by item', html='''<div class="col"><p>The living room, entrance and kitchen are open to each other. So we count them together: 25.9 + 2.3 + 14.6 = <b>42.8 m²</b>.</p></div>
<div class="calc"><span>Worked example, typical floor</span><ol>
<li>Fresh air: <b>1,857 W</b>.</li>
<li>Six people: 6 × 130 = <b>780 W</b>.</li>
<li>Lighting: 42.8 × 6 = <b>257 W</b>. Cooking and appliances: <b>800 W</b>.</li>
<li>Sun: 20.16 m² of glass × 38.4 = <b>774 W</b>.</li>
<li>Heat through the glass: 20.16 × 5.8 × 6 °C = <b>702 W</b>.</li>
<li>Outside walls: 11.17 m² × 2.4 × 6 °C = <b>161 W</b>.</li>
<li>Total: 5,331 W. With a 10% margin: <b>5.9 kW</b>, or about 20,000 BTU/h.</li>
</ol></div>''' + FIG('ep13-bilan', 'Horizontal bars: fresh air weighs 1,860 W, far ahead of the other items; the bare roof adds 2,120 W, the insulated roof 380 W', 'Fresh air is the biggest item. Under the roof, insulation divides the heat gain by more than five.') + '''<div class="col"><p><b>BTU/h</b> is the unit on the labels: 1 kW equals 3,412 BTU/h. On the top floor, the roof adds its share. Bare, it raises the need to 8.2 kW. Insulated, it brings it back to 6.3 kW. Insulation is paid for once. Electricity, every month.</p></div>'''),
dict(id='appareil', toc='Choosing the unit', titre='Choosing the unit: neither too small nor too big', html=TBL(('Common size', 'Cooling', 'For our living room (5.9 kW)'), (
 ('9,000 BTU/h', '2.6 kW', '<span class="ko">NO</span>'), ('12,000 BTU/h', '3.5 kW', '<span class="ko">NO</span> alone, <span class="ok">OK</span> in pairs'), ('18,000 BTU/h', '5.3 kW', '<span class="ko">NO</span>, slightly short'), ('24,000 BTU/h', '7.0 kW', '<span class="ok">OK</span>')), (1,)) + '''<div class="col"><ul class="lst">
<li><b>Our choice:</b> one 24,000 BTU/h variable-speed (“inverter”) unit. The same one suits all three floors, provided the roof is insulated. Under a bare roof, 7.0 kW would no longer be enough.</li>
<li><b>The other option:</b> two 12,000 units. Only one runs when there are two of you. In return, there are two outdoor units, two pipe runs and two services.</li>
<li><b>Too big fails too.</b> The room cools so fast that the unit stops before it has dried the air. It feels cold and clammy. Variable speed reduces this flaw without removing it.</li>
<li><b>Its place:</b> on the wall of the shared shaft, above the TV unit. It blows along the length of the room, and its pipes go straight into the shaft. The sofa faces it: we set the louvres upwards.</li>
</ul></div>'''),
dict(id='chambre', toc='The bedroom', titre='Bedroom 1: where should it blow?', html='''<div class="calc"><span>Worked example, bedroom 1 (14.0 m²)</span><ol>
<li>Fresh air for 2 people: 50 m³/h, or 619 W. The 2 people: 260 W.</li>
<li>Lighting 84 W, appliances 100 W.</li>
<li>2.61 m² window: sun 100 W, heat 91 W. Wall: 111 W.</li>
<li>Total: 1,365 W. With a 10% margin: <b>1.5 kW</b>, or 5,100 BTU/h.</li>
</ol></div>
<div class="col"><p>The smallest common unit gives 9,000 BTU/h, or 1.8 times the need. So it is a little too big. We choose a variable-speed model, and use the “dry” mode on humid evenings.</p></div>''' + FIG('ep13-chambre', 'Plan of bedroom 1: the air conditioner is above the north window and blows along the foot of the bed; the position facing the bed is crossed out', 'The jet follows the passage at the foot of the bed. Facing the pillows, it would blow on faces all night.') + '''<div class="col"><ul class="lst">
<li><b>The position:</b> above the north window, shifted to the right. There are 41 cm between the top of the window and the ceiling, for a unit about 30 cm high.</li>
<li><b>The drawback:</b> the curtain rail must be shorter or lower, and cleaning the filter takes a stepladder.</li>
<li><b>The water:</b> dried air leaves water behind, called <b>condensate</b>. For a full living room, allow 2.2 L per hour from the fresh air alone: a 10 L bucket in under 5 hours. A small sloping pipe takes it to the waste water, through a trap. Never down the front of the house.</li>
</ul></div>{{rendu:ep13-chambre}}'''),
dict(id='ventilateur', toc='The fan', titre='The ceiling fan: 21 cm to fit everything', html=FIG('ep13-hauteurs', 'Section of bedroom 1: ceiling at 2.81 m, fan blades above 2.60 m, air conditioner above the window', 'Between the ceiling and the blades there are 21 cm at most: we need a flush-mounted model.') + '''<div class="col"><p>A fan does not cool the room. It cools people, by moving air over the skin. We can then accept a higher set temperature, and the air conditioner works less.</p><ul class="lst">
<li><b>The height:</b> blades at least 2.60 m above the floor, and 3 m if they are metal (Furushio, p. 248).</li>
<li><b>In our house:</b> 2.81 − 2.60 = 21 cm. A flush-mounted model with wooden or plastic blades fits. Metal blades do not.</li>
<li><b>Never under a beam:</b> at 2.61 m, nothing is left. We centre it between the beams.</li></ul></div>'''),
dict(id='air', toc='Moving air', titre='Sending humid air out, letting the wind in', html=FIG('ep13-flux', 'Plan of the flat: the wind crosses from the living room to the kitchen, the two bedrooms have openings on one side only, humid air leaves through the hood and the two wet rooms', 'In blue, the wind when windows are open. In red, the humid air we extract.') + '''<div class="col"><ul class="lst">
<li><b>Extraction:</b> 105 m³/h in the kitchen, 30 in the bathroom, 15 in the shower room. These are the French rates for a home with 3 main rooms (order of 24 March 1982). Total: 150 m³/h if everything runs.</li>
<li><b>The hood blows outside</b> (Furushio, p. 239). A filter hood gives the steam back to the kitchen. Ours leaves through the north wall, 2 m from the hob, under the beam.</li>
<li><b>A window or an extractor</b> in every wet room (Furushio, p. 237). We have both.</li>
<li><b>Extracted air must be replaced.</b> We plan air inlets in the living room and bedrooms, and a 1 cm gap under the doors (common practice).</li>
<li><b>Insect screens</b> slow the air down. We fit them anyway, over the whole opening, and wash them: full of dust, they block the way.</li>
</ul></div>
<div class="duo"><div><h3><span class="tg">France</span> room by room</h3><p>A flow rate is set for each wet room. Easy to check, one room at a time.</p></div><div><h3><span class="tg">United States</span> per home</h3><p>ASHRAE 62.2 starts from the floor area and the bedrooms. For our 93 m² and 2 bedrooms: 0.15 × 93 + 3.5 × 3 = 24 L/s, or about 88 m³/h continuously.</p></div></div>'''),
dict(id='defauts', toc='What works less well', titre='What works less well, and what we do about it', html=TBL(('Finding', 'What we do about it'), (
 ("The wind crosses the living room but not the bedrooms: they have openings on one side only", "By day, with the door open, air from the living room passes through bedroom 1. At night, a grille above the door and the fan help. The grille also lets voices through"),
 ("The wind enters through 7.2 m² of openings in the south and finds only 2.9 m² in the north. Furushio (p. 14) advises the opposite", "We open the kitchen window wide, and keep the north windows open when the air conditioner is off"),
 ("The outdoor units are on the roof: discreet and far from ears, but the pipe run from the ground floor exceeds 14 m", "We check the length allowed in the manual. Otherwise, one unit on a north bracket, away from windows"),
 ("On the roof, they heat up in the sun and catch the wind", "Space around them, a light canopy that lets air through, and calculated fixings"))) + '''<div class="note"><b>Open window or air conditioner, not both:</b> the humid air coming in forces the machine to dry the outdoors.</div>'''),
dict(id='retenir', toc='Key points', titre='Key points', html='''<ol class="steps">
<li><b>1</b><h3>Less heat first</h3><p>Shade and an insulated roof: 6.3 kW instead of 8.2 on the top floor.</p></li>
<li><b>2</b><h3>Count, then choose</h3><p>5.9 kW for the living room, 1.5 kW for the bedroom. Too big dries badly.</p></li>
<li><b>3</b><h3>Think of water and the bed</h3><p>A pipe for the condensate, and a jet that passes the foot of the bed.</p></li>
</ol><div class="col"><p>These machines need power. In episode 14, we draw their circuits and choose the lamps.</p></div>'''),
],
sources=[
 ("Luis Furushio, Graphic Guide to Residential Design, 2024: p. 14 (openings and wind), p. 237 and 239 (ventilation, hood), p. 248 (ceiling fan)", None),
 ("Arrêté du 24 mars 1982 relatif à l'aération des logements (French order on home ventilation)", "https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000862344"),
 ("ACCA, ASHRAE 62.2-2016: home ventilation rate", "https://hvac-blog.acca.org/2016-update-ashrae-62-2/"),
 ("French Ministry for the Ecological Transition, RTAA DOM 2016: solar protection in tropical climates", "https://rt-re-batiment.developpement-durable.gouv.fr/IMG/pdf/rtaa2016_protection_solaire_v2.0.pdf"),
 ("Natural Resources Canada, room air conditioner guide: effect of an oversized unit (in French)", "https://ressources-naturelles.canada.ca/histoires/pleins-feux-efficacite-energitique/guide-climatiseurs-individuels"),
 ("U.S. Energy Information Administration, 1 kWh = 3,412 Btu", "https://www.eia.gov/tools/glossary/index.php?id=kilowatthour"),
 ("Sadi Carnot, Réflexions sur la puissance motrice du feu, 1824", "https://inters.org/files/carnot1872_french.pdf"),
],
liens=[("Calculation workbook (Excel, in French)", "/serie-r-plus-2/calculs/r-plus-2-calculs.xlsx"), ("Episode 3: sun, wind and rain", "/serie-r-plus-2/03-soleil-vent-et-pluie/"), ("Episode 14: electricity and lighting", "/serie-r-plus-2/14-electricite-et-eclairage/"), ("Key concept: natural ventilation", "/concepts/ventilation-naturelle/")],
rendus={'ep13-chambre': ("Bedroom 1 with a ceiling fan, an air conditioner on a side wall and the north window", "Bedroom 1. The unit is placed on one side: it cools the room without blowing on the bed.")},
))
