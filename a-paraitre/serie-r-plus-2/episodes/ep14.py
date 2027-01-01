# -*- coding: utf-8 -*-
F = lambda nom, alt, leg: f'<figure class="fig"><img src="/serie-r-plus-2/figures/{nom}.svg" alt="{alt}"><figcaption>{leg}</figcaption></figure>'
def HERO(t, al): return f'''<svg viewBox="0 0 480 360" role="img" aria-label="{al}"><defs><marker id="ah14" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<rect x="176" y="70" width="128" height="172" rx="12" class="ln" fill="#fff"/><rect x="208" y="86" width="64" height="38" rx="5" class="bx"/><text x="240" y="112" class="lb" text-anchor="middle">60 A</text>
<rect x="190" y="140" width="46" height="34" rx="4" class="fy"/><rect x="244" y="140" width="46" height="34" rx="4" class="fy"/><text x="213" y="162" class="lb" style="font-size:13px" text-anchor="middle">30 mA</text><text x="267" y="162" class="lb" style="font-size:13px" text-anchor="middle">30 mA</text>
<path class="ln" d="M196 188v34M213 188v34M230 188v34M250 188v34M267 188v34M284 188v34"/>
<path class="lc thick" d="M240 18v48" marker-end="url(#ah14)"/><text x="254" y="40" class="sk sm">{t[0]}</text>
<path class="lc" d="M176 120H100V98"/><circle cx="100" cy="72" r="25" class="fy"/><path class="ln" d="M88 72a12 12 0 0 1 24 0M92 84h16M95 92h10"/><path class="lc" d="M62 72H52M70 44l-7-7M100 36V26M130 44l7-7M138 72h10"/><text x="100" y="146" class="sk sm" text-anchor="middle">{t[1]}</text>
<path class="lc" d="M304 120h52" marker-end="url(#ah14)"/><rect x="362" y="92" width="56" height="56" rx="10" class="ln" fill="#fff"/><circle cx="390" cy="120" r="19" class="ln"/><circle cx="383" cy="120" r="3" class="mk"/><circle cx="397" cy="120" r="3" class="mk"/><text x="390" y="176" class="sk sm" text-anchor="middle">{t[2]}</text>
<path class="lc" d="M304 212h34v28" marker-end="url(#ah14)"/><rect x="312" y="246" width="130" height="38" rx="8" class="ln" fill="#fff"/><path class="ln thin" d="M324 272h106"/><path class="lc" d="M340 292v16M376 292v16M412 292v16"/><text x="376" y="336" class="sk sm" text-anchor="middle">{t[3]}</text>
<path class="ln" d="M208 242v56M172 298h72M184 308h48M196 318h24"/><text x="92" y="312" class="sk sm" text-anchor="middle">{t[4]}</text></svg>'''
EP = dict(
num=14, slug='14-electricite-et-eclairage', pole=3,
titre="Électricité et éclairage de la maison",
question="Quels circuits, quelles protections et combien de lampes dans un logement de 93 m² ?",
chapo="On additionne les appareils, on choisit le câble et les protections, on place les prises et les détecteurs, puis on compte les lampes pièce par pièce. Le groupe électrogène vient en dernier, avec son air et ses gaz.",
hero_svg=HERO(('230 V', 'lampes', 'prises', 'climatiseurs', 'terre mesurée'), "Un tableau électrique relié à une lampe, une prise, un climatiseur et une prise de terre"),
sections=[
dict(id='bilan', toc='La puissance', titre="Étape 1 : combien de puissance pour un logement ?", html='''<div class="col"><p>On liste les appareils, puis on applique un <b>coefficient de simultanéité</b> : tout ne marche pas en même temps.</p>
<div class="note"><b>Nos hypothèses :</b> courant monophasé 230 V, 50 Hz. Les puissances sont celles d'appareils courants. Les coefficients sont ceux de la méthode du projet. Pour la lumière, 470 W correspondent aux 59 lampes du logement, 8 W chacune, toutes allumées.</div></div>
<div class="tbl"><table><tr><th>Appareils d'un logement</th><th class="n">Installé (W)</th><th class="n">Coefficient</th><th class="n">Utilisé (W)</th></tr>
<tr><td>Éclairage LED</td><td class="n">470</td><td class="n">1</td><td class="n">470</td></tr>
<tr><td>Prises, 3 circuits</td><td class="n">4 500</td><td class="n">0,2</td><td class="n">900</td></tr>
<tr><td>Climatiseur du séjour</td><td class="n">2 000</td><td class="n">1</td><td class="n">2 000</td></tr>
<tr><td>Climatiseurs des 2 chambres</td><td class="n">1 700</td><td class="n">1</td><td class="n">1 700</td></tr>
<tr><td>Chauffe-eau de 100 L</td><td class="n">1 500</td><td class="n">1</td><td class="n">1 500</td></tr>
<tr><td>Réfrigérateur</td><td class="n">200</td><td class="n">1</td><td class="n">200</td></tr>
<tr><td>Lave-linge</td><td class="n">2 200</td><td class="n">0,5</td><td class="n">1 100</td></tr>
<tr><td>Plaque et four</td><td class="n">6 000</td><td class="n">0,4</td><td class="n">2 400</td></tr>
<tr><td><b>Total</b></td><td class="n"><b>18 570</b></td><td></td><td class="n"><b>10 270</b></td></tr></table></div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>Courant utile, avec un facteur de puissance de 0,9 : 10 270 ÷ (230 × 0,9) = <b>49,6 A</b>.</li>
<li>Disjoncteur de tête : <b>60 A</b>. Un 50 A passerait de justesse ; 60 A laissent une marge de 11 A.</li>
<li>Les trois climatiseurs prennent 3 700 W sur 10 270 W, soit <b>36 %</b>. C'est le premier poste à réduire, par l'ombre et l'isolation du toit (épisodes 3 et 13).</li>
</ol></div>'''),
dict(id='cable', toc='Le câble', titre='Étape 2 : un câble assez gros', html='''<div class="col"><p>Un câble trop fin chauffe. Il fait aussi baisser la tension au bout de la ligne : c'est la <b>chute de tension</b>. Les moteurs des climatiseurs démarrent alors mal. Entre le compteur du hall et le tableau du logement le plus haut, on compte 20 m.</p></div>
<div class="eq">chute = 2 × I × (R × cos φ + X × sin φ) × L, avec R = 0,0237 ÷ section et X = 0,08 mΩ par mètre</div>
<div class="tbl"><table><tr><th>Câble en cuivre</th><th class="n">Chute sur 20 m</th><th class="n">Courant admis</th><th>Verdict avec 60 A</th></tr>
<tr><td>10 mm²</td><td class="n">1,87 %</td><td class="n">54 A</td><td><span class="ko">NON</span>, il chaufferait</td></tr>
<tr><td><b>16 mm²</b></td><td class="n"><b>1,18 %</b></td><td class="n"><b>73 A</b></td><td><span class="ok">OK</span>, choisi</td></tr>
<tr><td>25 mm²</td><td class="n">0,77 %</td><td class="n">plus de 73 A</td><td><span class="ok">OK</span>, mais plus cher</td></tr></table></div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>Câble de 16 mm² : R = 0,0237 ÷ 16 = 0,00148 Ω par mètre.</li>
<li>Chute = 2 × 49,6 × (0,00148 × 0,9 + 0,00008 × 0,436) × 20 = <b>2,71 V</b>, soit 2,71 ÷ 230 = <b>1,18 %</b>.</li>
<li>Climatiseur du séjour, 9,7 A, à 15 m du tableau en 2,5 mm² : encore 1,08 %. Total <b>2,26 %</b>.</li>
<li>Limites conseillées (CEI 60364-5-52, réseau public) : 3 % pour la lumière, 5 % pour le reste. <span class="ok">OK</span></li>
</ol></div>
<div class="col"><p>Les courants admis viennent du guide Schneider Electric, pour des fils sous conduit. Ils baissent par forte chaleur : on ne choisit jamais trop juste.</p></div>'''),
dict(id='tableau', toc='Le tableau', titre='Étape 3 : treize circuits et trois différentiels', html='''<div class="col"><p>Chaque gros appareil a son circuit. Si le lave-linge a un défaut, le réfrigérateur continue. Le <b>différentiel 30 mA</b> surveille les fuites : si 30 milliampères passent par une personne ou par un appareil mouillé, il coupe.</p></div>'''
+F('ep14-tableau', "Tableau électrique d'un logement : disjoncteur général 60 A, trois différentiels 30 mA et treize circuits avec leur calibre et leur section", "Le tableau d'un logement, simplifié. Calibres et sections : NF C 15-100, guide Legrand.")+
'''<div class="col"><ul class="lst">
<li><b>Trois différentiels</b> : la norme française en demande deux au moins, dont un de type A, avec 8 circuits au plus chacun. Le troisième garde de la lumière et du froid quand un autre coupe.</li>
<li><b>Type F pour les climatiseurs</b> : leurs moteurs à vitesse variable produisent des fuites particulières, que ce type sait lire.</li>
<li><b>Deux circuits de lumière</b> : une panne ne met jamais tout le logement dans le noir. Deux places restent libres pour plus tard.</li></ul>
<h3 style="margin-top:22px">La terre, et on la mesure</h3><p>La terre donne un chemin au courant de fuite. Sans elle, le différentiel attend que quelqu'un touche l'appareil. La meilleure solution est une boucle de cuivre posée au fond des fouilles, avant le béton des semelles (épisode 11). L'électricien mesure ensuite sa résistance et l'écrit dans le dossier.</p></div>
<div class="calc"><span>Exemple de calcul</span><ol><li>Avec des différentiels de 30 mA, la terre doit rester sous 50 V ÷ 0,030 A = <b>1 667 Ω</b>. C'est une limite très large.</li><li>Si le disjoncteur de tête est un différentiel de 500 mA : 50 ÷ 0,5 = <b>100 Ω</b>. C'est notre objectif.</li></ol></div>'''),
dict(id='eau', toc="La salle d'eau", titre="Étape 4 : l'eau et le courant gardent leurs distances", html='''<div class="col"><p>Une peau mouillée laisse mieux passer le courant. La norme NF C 15-100 découpe donc la pièce en <b>volumes</b>. Plus on est près de l'eau, moins on a le droit d'installer.</p></div>'''
+F('ep14-volumes', "Plan et coupe de la salle d'eau avec les volumes 0, 1 et 2 autour de la douche de 0,97 m et la prise placée hors volume", "Notre salle d'eau privée. Le volume 2 s'arrête juste au bord du lavabo : la prise se pose du côté de la porte.")+
'''<div class="col"><ul class="lst">
<li><b>Hauteur</b> : les volumes 1 et 2 montent à 2,25 m au-dessus du sol.</li>
<li><b>Prise ordinaire</b> : seulement hors volume. Le lave-linge aussi, c'est pourquoi il est dans la buanderie.</li>
<li><b>Douche sans receveur</b> : le volume 1 devient un cylindre de <b>1,20 m</b> de rayon autour de la pomme. Chez nous, le volume 2 mordrait alors sur le lavabo. Un receveur posé à fleur du sol garde l'entrée sans marche et simplifie l'électricité.</li>
<li><b>Liaison équipotentielle</b> : un fil relie entre elles les parties métalliques de la pièce, pour qu'aucune ne soit à une autre tension que sa voisine.</li></ul></div>'''),
dict(id='prises', toc='Les prises', titre='Étape 5 : des prises là où on vit', html='''<div class="col"><p>Le livre de Furushio donne une règle simple : aucun point d'un mur à plus de <b>1,80 m</b> d'une prise, donc une prise tous les 3,70 m environ. Sur le plan de travail, une tous les 1,20 m. Le plan meublé (épisode 5) dit ensuite où les mettre : près du lit, du canapé, de la télévision.</p></div>
<div class="tbl"><table><tr><th>Pièce</th><th class="n">Minimum français</th><th class="n">Notre choix</th><th>Origine</th></tr>
<tr><td>Séjour et repas, 25,9 m²</td><td class="n">7</td><td class="n">7</td><td>une par 4 m², NF C 15-100</td></tr>
<tr><td>Cuisine, 14,6 m²</td><td class="n">6</td><td class="n">6</td><td>dont 4 au-dessus du plan de travail</td></tr>
<tr><td>Chambre 1, chambre 2</td><td class="n">3</td><td class="n">5</td><td>1,80 m, Furushio, p. 237 à 239</td></tr>
<tr><td>Autres pièces de plus de 4 m²</td><td class="n">1</td><td class="n">1</td><td>hors volume dans les salles d'eau</td></tr></table></div>'''
+F('ep14-eclairage', "Plan du séjour et de la cuisine avec dix-sept spots, trois suspensions, un lampadaire, un bandeau lumineux, treize prises et le tableau", "Les lumières et les prises du séjour et de la cuisine. Au séjour, un spot tous les 1,35 m, à 1,00 m du mur.")),
dict(id='lumiere', toc="L'éclairage", titre='Étape 6 : compter les lampes, pièce par pièce', html='''<div class="col"><p>Le <b>lumen</b> mesure la lumière qui sort d'une lampe. Le <b>lux</b> mesure celle qui arrive sur le sol ou la table : un lux vaut un lumen par mètre carré. La teinte se lit en kelvins (K) : 2 700 K est une lumière chaude, 4 000 K une lumière blanche.</p></div>
<div class="eq">nombre de lampes = lux × surface ÷ (utilance × 0,8 × lumens d'une lampe)</div>
<div class="calc"><span>Exemple de calcul</span><ol><li>Séjour de 25,9 m², 150 lux, lampes de 800 lumens. L'utilance de 0,5 dit que la moitié de la lumière arrive au sol ; 0,8 tient compte de la poussière et de l'âge.</li><li>150 × 25,87 ÷ (0,5 × 0,8 × 800) = <b>12,1</b>, donc 12 lampes, et 148 lux obtenus.</li></ol></div>
<div class="tbl"><table><tr><th>Pièce</th><th class="n">Général (lux)</th><th class="n">Tâche (lux)</th><th class="n">Teinte</th><th class="n">Lampes de 800 lm</th></tr>
<tr><td>Séjour</td><td>110 à 215</td><td>320 à 540</td><td class="n">2 700 à 3 000 K</td><td class="n"><b>12</b></td></tr>
<tr><td>Repas</td><td>320 à 430, sur la table</td><td></td><td class="n">2 700 à 3 000 K</td><td>dans les 12</td></tr>
<tr><td>Cuisine</td><td>320 à 540</td><td>540 à 1 080</td><td class="n">3 500 à 4 000 K</td><td class="n"><b>16</b></td></tr>
<tr><td>Chambre 1, chambre 2</td><td>110 à 215</td><td>320 à 540</td><td class="n">2 700 à 3 000 K</td><td class="n"><b>7</b> chacune</td></tr>
<tr><td>Salle de bains</td><td>215 à 320</td><td>750 à 860, au miroir</td><td class="n">3 500 à 4 000 K</td><td class="n"><b>7</b></td></tr>
<tr><td>Salle d'eau</td><td>215 à 320</td><td>750 à 860, au miroir</td><td class="n">3 500 à 4 000 K</td><td class="n"><b>4</b></td></tr>
<tr><td>Entrée, dégagement</td><td>55 à 110</td><td></td><td class="n">2 700 à 3 000 K</td><td class="n"><b>1</b> chacun</td></tr>
<tr><td>Buanderie (200 lux), dressing (150 lux)</td><td>usage</td><td></td><td>usage</td><td class="n"><b>2</b> chacun</td></tr></table></div>
<div class="col"><p class="small">Valeurs de Furushio, p. 250 et 251, converties en lux. Dans le dégagement de 1,4 m², une lampe de 400 lumens suffit : 118 lux.</p>
<ul class="lst"><li><b>Mélanger les sources</b> : au séjour, 9 spots, une suspension de 1 600 lumens sur la table et un lampadaire de 800 lumens font le même total que 12 spots. C'est plus doux, et on n'allume que le nécessaire.</li>
<li><b>Écarter les spots</b> de la moitié de la hauteur sous plafond : 2,81 ÷ 2 = <b>1,40 m</b> au plus, et à 0,91 à 1,22 m du mur (Furushio, p. 249).</li>
<li><b>Le ventilateur de plafond</b> a besoin de pales à 2,60 m du sol, et 3 m si elles sont en métal (Furushio, p. 248). Sous nos 2,81 m, il reste 21 cm : un modèle plaqué, à pales de bois ou de plastique, et jamais sous une poutre (épisode 13).</li></ul></div>
{{rendu:ep14-sejour-soir}}'''),
dict(id='groupe', toc='Groupe et détecteurs', titre='Étape 7 : le groupe électrogène, ses gaz et les détecteurs', html='''<div class="col"><p>Quand le réseau coupe, on ne relance pas tout. On choisit l'essentiel pour les trois logements : la lumière, le froid des aliments, l'eau, et une chambre fraîche par famille. Un inverseur sépare le groupe du réseau public : jamais les deux ensemble.</p></div>
<div class="tbl"><table><tr><th>À garder pendant une coupure</th><th class="n">Puissance (W)</th></tr>
<tr><td>Lumière des 3 logements et des parties communes</td><td class="n">1 510</td></tr><tr><td>3 réfrigérateurs</td><td class="n">600</td></tr><tr><td>Prises, en usage réduit</td><td class="n">1 350</td></tr><tr><td>Un climatiseur de chambre par logement</td><td class="n">2 550</td></tr><tr><td>Pompe à eau</td><td class="n">1 000</td></tr><tr><td><b>Total</b></td><td class="n"><b>7 010</b></td></tr></table></div>
<div class="calc"><span>Exemple de calcul</span><ol><li>En marche normale : 7,01 kW ÷ 0,8 = <b>8,8 kVA</b>.</li><li>Au démarrage, la pompe appelle environ 3 fois son courant : 6,01 ÷ 0,8 + 3 × 1,0 ÷ 0,8 = <b>11,3 kVA</b>.</li><li>Choix : <b>12 kVA</b>. Pour tout alimenter, il faudrait 3 × 10,27 ÷ 0,9 = <b>34,2 kVA</b>, presque trois fois plus gros, plus bruyant et plus gourmand.</li></ol></div>'''
+F('ep14-groupe', "Coupe de la cour : local du groupe à 6,65 m de la maison, air neuf au sud, air chaud et gaz d'échappement au nord ; plan du logement avec trois détecteurs de fumée et deux détecteurs de monoxyde", "En haut, le groupe et le chemin de l'air. En bas, les détecteurs d'un logement.")+
'''<div class="col"><ul class="lst"><li><b>Deux grilles séparées</b> : l'air neuf entre côté maison, l'air chaud sort côté cour. Si la même grille sert aux deux, le moteur respire son air chaud et s'arrête.</li>
<li><b>L'échappement</b> contient du monoxyde de carbone, un gaz mortel, sans odeur ni couleur. Les autorités sanitaires américaines demandent plus de 7 m entre un groupe portable et les ouvertures. Notre local est à 6,65 m de la façade : on fait donc sortir les gaz du côté nord, à plus de 8,50 m, et le vent dominant les éloigne.</li>
<li><b>L'inconvénient</b> : ces gaz et ce bruit vont vers le voisin du fond, à 2,10 m. Un silencieux, une sortie haute et des heures raisonnables font partie du projet.</li>
<li><b>Détecteurs de fumée</b> : un dans chaque chambre et un dans le dégagement (Furushio, p. 237). La règle française en demande au moins un par logement, au plafond, près des chambres.</li>
<li><b>Détecteurs de monoxyde</b> : un dans la chambre 1, dont la fenêtre regarde le groupe, et un dans la cuisine si elle utilise le gaz.</li></ul></div>
{{rendu:ep14-nuit}}'''),
dict(id='limites', toc='Les limites', titre='Ce qui va moins bien dans notre plan', html='''<div class="col"><ul class="lst">
<li><b>La cuisine est gourmande en lumière</b> : 16 lampes, parce qu'on veut 350 lux partout. On s'en sort avec un bandeau sous les meubles hauts, qui éclaire d'abord le plan de travail.</li>
<li><b>Le volume 2 touche le lavabo</b> de la salle d'eau privée. La lampe du miroir se pose au-dessus du lavabo, jamais du côté de la douche.</li>
<li><b>Le groupe est un peu près</b> de la maison : la sortie des gaz compte autant que sa puissance.</li></ul></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Compter, puis protéger</h3><p>18,57 kW installés, 10,27 kW utilisés : 49,6 A, un câble de 16 mm², 60 A en tête et trois différentiels 30 mA.</p></li>
<li><b>2</b><h3>Éclairer juste</h3><p>Des lux par pièce, une teinte chaude où l'on se repose, plus blanche où l'on travaille, et plusieurs petites sources.</p></li>
<li><b>3</b><h3>Respirer sans danger</h3><p>Un groupe de 12 kVA dehors, ses gaz loin des fenêtres, et des détecteurs dans le logement.</p></li></ol>
<div class="col" style="margin-top:18px"><p>La lumière révèle les matières et change les couleurs. C'est le sujet de l'épisode 15.</p></div>'''),
],
sources=[
("Luis Furushio, Graphic Guide to Residential Design (2024), p. 237 à 239 et 248 à 251", None),
("Schneider Electric, guide de l'installation électrique : calcul de la chute de tension", "https://www.electrical-installation.org/enwiki/Calculation_of_voltage_drop_in_steady_load_conditions"),
("Schneider Electric : limites de chute de tension (CEI 60364-5-52)", "https://www.electrical-installation.org/enwiki/Maximum_voltage_drop_limit"),
("Schneider Electric : courants admissibles des câbles", "https://www.electrical-installation.org/enwiki/Recommended_simplified_approach_for_cable_sizing"),
("Schneider Electric, la norme NF C 15-100 dans la salle de bain : volumes et matériel admis", "https://www.se.com/fr/fr/work/support/local/reglementation/norme-nfc15-100/salle-de-bain/"),
("Legrand, guide de la norme NF C 15-100 : prises, circuits, différentiels", "https://assets.legrand.com/editorial/legrandfr/outils/documentations-et-guides/legrand-guide-norme-nf-c-15-100.pdf"),
("Éduscol STI, résistance de la prise de terre selon la NF C 15-100", "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/9930/9930-resistance-de-terre-nfc-15100-2018-05-13.pdf"),
("Service-Public (France), détecteur de fumée dans le logement", "https://www.service-public.gouv.fr/particuliers/vosdroits/F19950?lang=fr"),
("CDC (États-Unis), groupe électrogène et monoxyde de carbone, fiche en français", "https://www.cdc.gov/carbon-monoxide/media/pdfs/CO_Generator_Safety_French_1.pdf"),
],
liens=[("Le classeur de calcul de la maison (Excel)", "/serie-r-plus-2/calculs/r-plus-2-calculs.xlsx"), ("Épisode 13 : climatisation et ventilation", "/serie-r-plus-2/13-climatisation-et-ventilation/"), ("Épisode 15 : matériaux et ambiance", "/serie-r-plus-2/15-materiaux-et-ambiance/"), ("Concept clé : la fréquence du réseau", "/concepts/frequence-du-reseau/")],
fichiers=['calculs/r-plus-2-calculs.xlsx'],
rendus={'ep14-nuit': ("La maison à la tombée de la nuit, le claustra de terre cuite éclairé de l'intérieur", "Le soir, l'escalier éclaire la rue à travers le claustra."), 'ep14-sejour-soir': ("Le séjour le soir avec ses spots, sa suspension au-dessus de la table et son lampadaire", "Le séjour le soir : plusieurs petites sources plutôt qu'une seule forte.")},
image=dict(figure='figures/ep14-eclairage.svg', points=["10,27 kW utilisés sur 18,57", "Câble de 16 mm², 60 A en tête", "12 lampes de 800 lm au séjour"]),
post=dict(citation="Rien n'est trop merveilleux pour être vrai, si cela est conforme aux lois de la nature.", original="Nothing is too wonderful to be true, if it be consistent with the laws of nature.", auteur="Michael Faraday", qualite="physicien et chimiste, pionnier de l'électromagnétisme",
 source="Journal de laboratoire, entrée n° 10 040 (19 mars 1849) ; publié dans The Life and Letters of Faraday, vol. II, 1870, p. 248", url_source="https://en.wikiquote.org/wiki/Michael_Faraday", traduit=True, langue="anglais",
 texte="📐 *Série · Concevoir un R+2* (épisode 14 sur 16)\n\n💡 *Combien de lampes dans un séjour de 26 m² ?* Douze de 800 lumens, et voici le calcul.\n\n✅ 18,57 kW installés, 10,27 kW utilisés : câble de 16 mm²\n✅ prise et douche : les distances à respecter\n✅ groupe de 12 kVA : où faire sortir les gaz\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/14-electricite-et-eclairage/"),
)
EP['en'] = dict(
titre="Electricity and lighting in the house",
question="Which circuits, which protective devices and how many lamps for a 93 m² flat?",
chapo="We add up the appliances, choose the cable and the protective devices, place the sockets and detectors, then count the lamps room by room. The generator comes last, with its air supply and its exhaust.",
hero_svg=HERO(('230 V', 'lights', 'sockets', 'AC units', 'tested earth'), "A distribution board connected to a lamp, a socket, an air conditioner and an earth electrode"),
sections=[
dict(id='bilan', toc='The power', titre='Step 1: how much power does a flat need?', html='''<div class="col"><p>List the appliances, then apply a <b>diversity factor</b>: they never all run together.</p>
<div class="note"><b>Our assumptions:</b> 230 V single-phase supply, 50 Hz. Ratings are those of common appliances. The factors are those of the project method. For lighting, 470 W means all 59 lamps in the flat, 8 W each, switched on.</div></div>
<div class="tbl"><table><tr><th>Appliances in one flat</th><th class="n">Installed (W)</th><th class="n">Factor</th><th class="n">In use (W)</th></tr>
<tr><td>LED lighting</td><td class="n">470</td><td class="n">1</td><td class="n">470</td></tr>
<tr><td>Sockets, 3 circuits</td><td class="n">4,500</td><td class="n">0.2</td><td class="n">900</td></tr>
<tr><td>Living room air conditioner</td><td class="n">2,000</td><td class="n">1</td><td class="n">2,000</td></tr>
<tr><td>Air conditioners, 2 bedrooms</td><td class="n">1,700</td><td class="n">1</td><td class="n">1,700</td></tr>
<tr><td>100 L water heater</td><td class="n">1,500</td><td class="n">1</td><td class="n">1,500</td></tr>
<tr><td>Fridge</td><td class="n">200</td><td class="n">1</td><td class="n">200</td></tr>
<tr><td>Washing machine</td><td class="n">2,200</td><td class="n">0.5</td><td class="n">1,100</td></tr>
<tr><td>Hob and oven</td><td class="n">6,000</td><td class="n">0.4</td><td class="n">2,400</td></tr>
<tr><td><b>Total</b></td><td class="n"><b>18,570</b></td><td></td><td class="n"><b>10,270</b></td></tr></table></div>
<div class="calc"><span>Worked example</span><ol>
<li>Design current, with a power factor of 0.9: 10,270 ÷ (230 × 0.9) = <b>49.6 A</b>.</li>
<li>Main circuit breaker: <b>60 A</b>. A 50 A device would only just do; 60 A leaves an 11 A margin.</li>
<li>The three air conditioners take 3,700 W out of 10,270 W, or <b>36%</b>. They are the first item to reduce, with shade and roof insulation (episodes 3 and 13).</li>
</ol></div>'''),
dict(id='cable', toc='The cable', titre='Step 2: a cable that is thick enough', html='''<div class="col"><p>A cable that is too thin heats up. It also lowers the voltage at the far end of the line: this is the <b>voltage drop</b>. Air conditioner motors then struggle to start. From the meter in the hall to the board of the top flat, we allow 20 m.</p></div>
<div class="eq">drop = 2 × I × (R × cos φ + X × sin φ) × L, with R = 0.0237 ÷ cross-section and X = 0.08 mΩ per metre</div>
<div class="tbl"><table><tr><th>Copper cable</th><th class="n">Drop over 20 m</th><th class="n">Current rating</th><th>Verdict with 60 A</th></tr>
<tr><td>10 mm²</td><td class="n">1.87%</td><td class="n">54 A</td><td><span class="ko">NO</span>, it would overheat</td></tr>
<tr><td><b>16 mm²</b></td><td class="n"><b>1.18%</b></td><td class="n"><b>73 A</b></td><td><span class="ok">OK</span>, selected</td></tr>
<tr><td>25 mm²</td><td class="n">0.77%</td><td class="n">over 73 A</td><td><span class="ok">OK</span>, but dearer</td></tr></table></div>
<div class="calc"><span>Worked example</span><ol>
<li>16 mm² cable: R = 0.0237 ÷ 16 = 0.00148 Ω per metre.</li>
<li>Drop = 2 × 49.6 × (0.00148 × 0.9 + 0.00008 × 0.436) × 20 = <b>2.71 V</b>, i.e. 2.71 ÷ 230 = <b>1.18%</b>.</li>
<li>Living room air conditioner, 9.7 A, 15 m from the board in 2.5 mm²: another 1.08%. Total <b>2.26%</b>.</li>
<li>Recommended limits (IEC 60364-5-52, public supply): 3% for lighting, 5% for other uses. <span class="ok">OK</span></li>
</ol></div>
<div class="col"><p>Current ratings come from the Schneider Electric guide, for wires in conduit. They fall in hot weather: never cut it too fine.</p></div>'''),
dict(id='tableau', toc='The board', titre='Step 3: thirteen circuits and three RCDs', html='''<div class="col"><p>Every large appliance has its own circuit. If the washing machine develops a fault, the fridge keeps running. The <b>30 mA residual current device (RCD)</b> watches for leakage: if 30 milliamps escape through a person or a wet appliance, it trips.</p></div>'''
+F('ep14-tableau', "Distribution board of a flat: 60 A main breaker, three 30 mA RCDs and thirteen circuits with their ratings and cable sizes", "The board of one flat, simplified. Ratings and sizes: French standard NF C 15-100, Legrand guide.")+
'''<div class="col"><ul class="lst">
<li><b>Three RCDs</b>: the French standard asks for at least two, one of them type A, with no more than 8 circuits each. The third keeps some light and cooling when another one trips.</li>
<li><b>Type F for the air conditioners</b>: their variable-speed motors produce unusual leakage currents that this type can detect.</li>
<li><b>Two lighting circuits</b>: one fault never leaves the whole flat in the dark. Two ways stay spare for later.</li></ul>
<h3 style="margin-top:22px">Earthing, and testing it</h3><p>The earth gives leakage current somewhere to go. Without it, the RCD waits until somebody touches the appliance. The best solution is a copper loop laid at the bottom of the trenches before the footings are poured (episode 11). The electrician then measures its resistance and records it in the file.</p></div>
<div class="calc"><span>Worked example</span><ol><li>With 30 mA RCDs, the earth must stay below 50 V ÷ 0.030 A = <b>1,667 Ω</b>. That is a very generous limit.</li><li>If the main breaker includes a 500 mA residual current function: 50 ÷ 0.5 = <b>100 Ω</b>. That is our target.</li></ol></div>'''),
dict(id='eau', toc='The shower room', titre='Step 4: water and electricity keep their distance', html='''<div class="col"><p>Wet skin lets current through more easily. The French standard NF C 15-100 therefore divides the room into <b>zones</b>. The closer to the water, the less you may install.</p></div>'''
+F('ep14-volumes', "Plan and section of the shower room with zones 0, 1 and 2 around the 0.97 m shower and the socket placed outside the zones", "Our private shower room. Zone 2 stops right at the edge of the washbasin: the socket goes on the door side.")+
'''<div class="col"><ul class="lst">
<li><b>Height</b>: zones 1 and 2 rise to 2.25 m above the floor.</li>
<li><b>Ordinary sockets</b>: only outside the zones. The same goes for the washing machine, which is why it lives in the laundry.</li>
<li><b>Shower without a tray</b>: zone 1 becomes a cylinder of <b>1.20 m</b> radius around the shower head. Here, zone 2 would then reach over the washbasin. A tray set flush with the floor keeps step-free access and makes the wiring simpler.</li>
<li><b>Equipotential bonding</b>: a wire links the metal parts of the room together, so that none sits at a different voltage from its neighbour.</li></ul></div>'''),
dict(id='prises', toc='The sockets', titre='Step 5: sockets where people live', html='''<div class="col"><p>Furushio's book gives a simple rule: no point along a wall more than <b>1.80 m</b> from a socket, so roughly one every 3.70 m. On the worktop, one every 1.20 m. The furnished plan (episode 5) then tells us where: by the bed, the sofa, the television.</p></div>
<div class="tbl"><table><tr><th>Room</th><th class="n">French minimum</th><th class="n">Our choice</th><th>Source</th></tr>
<tr><td>Living and dining, 25.9 m²</td><td class="n">7</td><td class="n">7</td><td>one per 4 m², NF C 15-100</td></tr>
<tr><td>Kitchen, 14.6 m²</td><td class="n">6</td><td class="n">6</td><td>4 of them above the worktop</td></tr>
<tr><td>Bedroom 1, bedroom 2</td><td class="n">3</td><td class="n">5</td><td>1.80 m, Furushio, pp. 237 to 239</td></tr>
<tr><td>Other rooms over 4 m²</td><td class="n">1</td><td class="n">1</td><td>outside the zones in shower rooms</td></tr></table></div>'''
+F('ep14-eclairage', "Plan of the living room and kitchen with seventeen downlights, three pendants, a floor lamp, a light strip, thirteen sockets and the board", "Lights and sockets in the living room and kitchen. Living room downlights every 1.35 m, 1.00 m from the wall.")),
dict(id='lumiere', toc='The lighting', titre='Step 6: counting the lamps, room by room', html='''<div class="col"><p>A <b>lumen</b> measures the light leaving a lamp. A <b>lux</b> measures the light reaching the floor or the table: one lux is one lumen per square metre. Colour is given in kelvins (K): 2,700 K is warm light, 4,000 K is white light.</p></div>
<div class="eq">number of lamps = lux × area ÷ (utilance × 0.8 × lumens per lamp)</div>
<div class="calc"><span>Worked example</span><ol><li>Living room of 25.9 m², 150 lux, 800 lumen lamps. A utilance of 0.5 means that half the light reaches the floor; 0.8 allows for dust and ageing.</li><li>150 × 25.87 ÷ (0.5 × 0.8 × 800) = <b>12.1</b>, so 12 lamps, giving 148 lux.</li></ol></div>
<div class="tbl"><table><tr><th>Room</th><th class="n">General (lux)</th><th class="n">Task (lux)</th><th class="n">Colour</th><th class="n">800 lm lamps</th></tr>
<tr><td>Living room</td><td>110 to 215</td><td>320 to 540</td><td class="n">2,700 to 3,000 K</td><td class="n"><b>12</b></td></tr>
<tr><td>Dining</td><td>320 to 430, on the table</td><td></td><td class="n">2,700 to 3,000 K</td><td>within the 12</td></tr>
<tr><td>Kitchen</td><td>320 to 540</td><td>540 to 1,080</td><td class="n">3,500 to 4,000 K</td><td class="n"><b>16</b></td></tr>
<tr><td>Bedroom 1, bedroom 2</td><td>110 to 215</td><td>320 to 540</td><td class="n">2,700 to 3,000 K</td><td class="n"><b>7</b> each</td></tr>
<tr><td>Bathroom</td><td>215 to 320</td><td>750 to 860, at the mirror</td><td class="n">3,500 to 4,000 K</td><td class="n"><b>7</b></td></tr>
<tr><td>Shower room</td><td>215 to 320</td><td>750 to 860, at the mirror</td><td class="n">3,500 to 4,000 K</td><td class="n"><b>4</b></td></tr>
<tr><td>Entrance, lobby</td><td>55 to 110</td><td></td><td class="n">2,700 to 3,000 K</td><td class="n"><b>1</b> each</td></tr>
<tr><td>Laundry (200 lux), wardrobe (150 lux)</td><td>common practice</td><td></td><td>common practice</td><td class="n"><b>2</b> each</td></tr></table></div>
<div class="col"><p class="small">Values from Furushio, pp. 250 and 251, converted to lux. In the 1.4 m² lobby, one 400 lumen lamp is enough: 118 lux.</p>
<ul class="lst"><li><b>Mix the sources</b>: in the living room, 9 downlights, a 1,600 lumen pendant over the table and an 800 lumen floor lamp add up to the same total as 12 downlights. It is gentler, and you only switch on what you need.</li>
<li><b>Space the downlights</b> at half the ceiling height: 2.81 ÷ 2 = <b>1.40 m</b> at most, and 0.91 to 1.22 m from the wall (Furushio, p. 249).</li>
<li><b>A ceiling fan</b> needs its blades 2.60 m above the floor, and 3 m if they are metal (Furushio, p. 248). Under our 2.81 m ceiling, 21 cm remain: a flush-mounted model with timber or plastic blades, never under a beam (episode 13).</li></ul></div>
{{rendu:ep14-sejour-soir}}'''),
dict(id='groupe', toc='Generator and detectors', titre='Step 7: the generator, its exhaust and the detectors', html='''<div class="col"><p>When the mains fails, we do not restart everything. We choose the essentials for the three flats: light, cold food, water, and one cool bedroom per family. A changeover switch keeps the generator apart from the public supply: never both at once.</p></div>
<div class="tbl"><table><tr><th>What stays on during a power cut</th><th class="n">Power (W)</th></tr>
<tr><td>Lighting, 3 flats and common areas</td><td class="n">1,510</td></tr><tr><td>3 fridges</td><td class="n">600</td></tr><tr><td>Sockets, reduced use</td><td class="n">1,350</td></tr><tr><td>One bedroom air conditioner per flat</td><td class="n">2,550</td></tr><tr><td>Water pump</td><td class="n">1,000</td></tr><tr><td><b>Total</b></td><td class="n"><b>7,010</b></td></tr></table></div>
<div class="calc"><span>Worked example</span><ol><li>Normal running: 7.01 kW ÷ 0.8 = <b>8.8 kVA</b>.</li><li>When starting, the pump draws about 3 times its current: 6.01 ÷ 0.8 + 3 × 1.0 ÷ 0.8 = <b>11.3 kVA</b>.</li><li>Choice: <b>12 kVA</b>. To run everything would take 3 × 10.27 ÷ 0.9 = <b>34.2 kVA</b>, almost three times bigger, noisier and thirstier.</li></ol></div>'''
+F('ep14-groupe', "Section through the yard: generator room 6.65 m from the house, fresh air from the south, hot air and exhaust to the north; flat plan with three smoke detectors and two carbon monoxide detectors", "Top: the generator and the path of the air. Bottom: the detectors in one flat.")+
'''<div class="col"><ul class="lst"><li><b>Two separate grilles</b>: fresh air enters on the house side, hot air leaves on the yard side. If one grille does both, the engine breathes its own hot air and stops.</li>
<li><b>The exhaust</b> contains carbon monoxide, a deadly gas with no smell or colour. US health authorities ask for more than 7 m between a portable generator and any opening. Our generator room is 6.65 m from the wall of the house: so the exhaust leaves on the north side, more than 8.50 m away, and the prevailing wind carries it off.</li>
<li><b>The drawback</b>: the fumes and noise go towards the neighbour at the back, 2.10 m away. A silencer, a high outlet and reasonable hours are part of the design.</li>
<li><b>Smoke detectors</b>: one in each bedroom and one in the lobby (Furushio, p. 237). The French rule asks for at least one per dwelling, on the ceiling, near the bedrooms.</li>
<li><b>Carbon monoxide detectors</b>: one in bedroom 1, whose window faces the generator, and one in the kitchen if it uses gas.</li></ul></div>
{{rendu:ep14-nuit}}'''),
dict(id='limites', toc='The limits', titre='What works less well in our plan', html='''<div class="col"><ul class="lst">
<li><b>The kitchen is hungry for light</b>: 16 lamps, because we want 350 lux everywhere. A strip under the wall units helps, as it lights the worktop first.</li>
<li><b>Zone 2 touches the washbasin</b> in the private shower room. The mirror light goes above the basin, never on the shower side.</li>
<li><b>The generator is rather close</b> to the house: where the exhaust goes matters as much as its rating.</li></ul></div>'''),
dict(id='retenir', toc='Key points', titre='Key points', html='''<ol class="steps">
<li><b>1</b><h3>Count, then protect</h3><p>18.57 kW installed, 10.27 kW in use: 49.6 A, a 16 mm² cable, a 60 A main breaker and three 30 mA RCDs.</p></li>
<li><b>2</b><h3>Light it right</h3><p>A lux target per room, warm light where you rest, whiter light where you work, and several small sources.</p></li>
<li><b>3</b><h3>Breathe safely</h3><p>A 12 kVA generator outdoors, its exhaust far from the windows, and detectors in the flat.</p></li></ol>
<div class="col" style="margin-top:18px"><p>Light reveals materials and changes colours. That is the subject of episode 15.</p></div>'''),
],
sources=[
("Luis Furushio, Graphic Guide to Residential Design (2024), pp. 237 to 239 and 248 to 251", None),
("Schneider Electric, Electrical Installation Guide: voltage drop calculation", "https://www.electrical-installation.org/enwiki/Calculation_of_voltage_drop_in_steady_load_conditions"),
("Schneider Electric: voltage drop limits (IEC 60364-5-52)", "https://www.electrical-installation.org/enwiki/Maximum_voltage_drop_limit"),
("Schneider Electric: current-carrying capacity of cables", "https://www.electrical-installation.org/enwiki/Recommended_simplified_approach_for_cable_sizing"),
("Schneider Electric, la norme NF C 15-100 dans la salle de bain: zones and permitted equipment (in French)", "https://www.se.com/fr/fr/work/support/local/reglementation/norme-nfc15-100/salle-de-bain/"),
("Legrand, guide de la norme NF C 15-100: sockets, circuits, RCDs (in French)", "https://assets.legrand.com/editorial/legrandfr/outils/documentations-et-guides/legrand-guide-norme-nf-c-15-100.pdf"),
("Éduscol STI, earth electrode resistance to NF C 15-100 (in French)", "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/9930/9930-resistance-de-terre-nfc-15100-2018-05-13.pdf"),
("Service-Public (France), smoke detectors in the home (in French)", "https://www.service-public.gouv.fr/particuliers/vosdroits/F19950?lang=fr"),
("CDC (United States), generators and carbon monoxide, French-language leaflet", "https://www.cdc.gov/carbon-monoxide/media/pdfs/CO_Generator_Safety_French_1.pdf"),
],
liens=[("Calculation workbook (Excel, in French)", "/serie-r-plus-2/calculs/r-plus-2-calculs.xlsx"), ("Episode 13: air conditioning and ventilation", "/serie-r-plus-2/13-climatisation-et-ventilation/"), ("Episode 15: materials and atmosphere", "/serie-r-plus-2/15-materiaux-et-ambiance/"), ("Key concept: grid frequency", "/concepts/frequence-du-reseau/")],
rendus={'ep14-nuit': ("The house at nightfall, the terracotta screen lit from inside", "In the evening, the staircase lights the street through the screen."), 'ep14-sejour-soir': ("The living room in the evening with its downlights, the pendant above the table and the floor lamp", "The living room in the evening: several small sources rather than one strong one.")},
)
