# -*- coding: utf-8 -*-
def _hero(T):
    """une pièce meublée vue de dessus : ce qui compte, c'est le vide autour du lit"""
    s = [f'<svg viewBox="0 0 480 360" role="img" aria-label="{T["aria"]}"><defs><marker id="ah5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>']
    s.append('<path class="bx" style="fill:#fff" d="M60 36H400V322H60Z"/><path class="ln" style="stroke-width:9" d="M330 36H60V322H400V36H392"/>')
    s.append('<path class="ln" d="M330 40V102"/><path class="ln thin" d="M330 102A62 62 0 0 0 392 40"/>')
    s.append('<rect x="66" y="42" width="196" height="42" class="fw" stroke="#111418" stroke-width="2"/><path class="ln thin" d="M66 84L262 42"/>')
    s.append('<rect x="66" y="142" width="166" height="118" rx="5" class="fy" opacity=".35"/><rect x="66" y="142" width="166" height="118" rx="5" class="ln"/><rect x="74" y="150" width="34" height="46" rx="6" class="wbg" stroke="#111418" stroke-width="2"/><rect x="74" y="206" width="34" height="46" rx="6" class="wbg" stroke="#111418" stroke-width="2"/><path class="ln thin" d="M128 142V260"/>')
    s.append('<path class="lc" d="M150 90V136" marker-start="url(#ah5)" marker-end="url(#ah5)"/><path class="lc" d="M150 266V314" marker-start="url(#ah5)" marker-end="url(#ah5)"/><path class="lc" d="M240 201H390" marker-start="url(#ah5)" marker-end="url(#ah5)"/>')
    s.append(f'<text x="164" y="120" class="lb s">{T["a"]}</text><text x="164" y="297" class="lb s">{T["b"]}</text><text x="316" y="190" class="lb s" text-anchor="middle">{T["c"]}</text><text x="180" y="208" class="sk" text-anchor="middle" style="fill:#111418">{T["lit"]}</text><text x="316" y="236" class="sk sm" text-anchor="middle">{T["v"]}</text></svg>')
    return ''.join(s)
F = lambda f, alt, cap: f'<figure class="fig"><img src="/serie-r-plus-2/figures/{f}.svg" alt="{alt}"><figcaption>{cap}</figcaption></figure>'
OK = '<span class="ok">OK</span>'; OKE = OK; KO = '<span class="ko">NON</span>'; KOE = '<span class="ko">NO</span>'
def T(*L):
    """tableau : première ligne = titres ; la cote mesurée est alignée à droite"""
    h = '<div class="tbl"><table><tr>'+''.join(f'<th{" class=n" if i == 2 else ""}>{c}</th>' for i, c in enumerate(L[0]))+'</tr>'
    for r in L[1:]: h += '<tr>'+''.join(f'<td{" class=n" if i == 2 else ""}>{c}</td>' for i, c in enumerate(r))+'</tr>'
    return (h+'</table></div>').replace('class=n', 'class="n"')
URL_LOI = "https://www.unicongo.cg/wp-content/uploads/2023/03/Loi-n%C2%B06-2019-du-5-mars-2019-portant-Code-de-l_urbanisme-et-de-la-construction.pdf"

EP = dict(
num=5, slug='05-dimensionner-et-meubler', pole=7,
titre="Dimensionner et meubler",
question="Comment savoir si une pièce est assez grande ?",
chapo="Une surface ne prouve rien. On pose les meubles à l'échelle, puis on mesure les vides : c'est là que l'on marche, que l'on ouvre un four et que l'on fait un lit.",
hero_svg=_hero(dict(aria="Une chambre vue de dessus : un lit, un placard, et trois flèches qui mesurent les vides", a='0,78 m', b='0,83 m', c='1,63 m', lit='le lit', v='on mesure le vide')),
sections=[
dict(id='methode', toc='La méthode', titre='On mesure les vides, pas les meubles', html='''<div class="col"><p>Notre logement fait environ 93 m². Est-ce assez ? Trois gestes par pièce : meubler, mesurer, juger. <b>F</b> désigne le livre de Furushio, <b>M</b> celui de Malviya.</p></div>'''
+ T(('Passage', 'Règle et origine', 'Chez nous', 'Verdict'),
 ('Principal, de l’entrée à la cuisine', '0,91 m au moins, 1,00 m conseillé (F, p. 88)', '1,58 m', OK),
 ('Secondaire, autour de la table', '0,56 m au moins, 0,76 m conseillé (F, p. 88)', '0,85 m', OK),
 ('Dégagement de la chambre 2', '0,91 m au moins, 1,12 m conseillé (F, p. 106)', '1,15 m', OK),
 ('Porte de chambre', 'porte de 0,91 m, 0,82 m libres pour un fauteuil (M, p. 66 et 151)', '0,90 m', 'juste')) + '''
<div class="col"><div class="note"><b>Nos hypothèses :</b> des lits de 1,60 × 2,00 m, des cotes prises entre murs finis, des meubles bas de 0,60 m de profondeur. La largeur libre d'une porte, c'est son vantail moins 4 cm d'épaisseur : 0,90 m de vantail donnent 0,86 m.</div>
<p>Un minimum de livre est un confort minimal. La loi locale passe avant.</p></div>'''),
dict(id='sejour', toc='Séjour et repas', titre='Le séjour et le repas', html='''<div class="col"><p>La pièce fait 7,45 × 3,80 m. Un rectangle se meuble mieux qu'un carré (M, p. 143). L'exemple du livre a la même longueur, et 77 cm de plus en largeur (M, p. 10).</p></div>
''' + F('ep05-sejour', "Plan du séjour et du repas avec les passages autour de la table et du canapé", "La table près de la cuisine, le canapé près de l'entrée, et un passage dégagé au nord.") + T(
 ('Endroit', 'Règle et origine', 'Chez nous', 'Verdict'),
 ('Table de 6', '0,91 × 1,83 m au moins, 1,02 × 1,98 m conseillé (F, p. 97)', '0,95 × 1,85 m', OK),
 ('Table au mur sud', '0,91 m pour s’asseoir, 1,07 m pour servir derrière (M, p. 144)', '0,93 m', 'on s’assoit, on ne sert pas'),
 ('Canapé à table basse', '0,30 à 0,46 m (F, p. 88)', '0,40 m', OK),
 ('Canapé à télévision', '1,5 à 2,5 fois la diagonale (F, p. 90)', '2,65 m', 'écran de 43 à 65 pouces')) + '''
<div class="col"><p>Pour se parler, deux sièges face à face veulent 2,10 à 2,70 m (F, p. 89). Nous n'avons qu'un canapé : deux chaises légères complètent le cercle. On sert la table par le nord, où il reste 1,58 m.</p></div>
{{rendu:ep05-sejour}}{{rendu:ep05-repas}}'''),
dict(id='cuisine', toc='La cuisine', titre='La cuisine : le triangle et l’allée', html='''<div class="col"><p>On cuisine entre le réfrigérateur, le feu et l'évier. Trop près, on se cogne. Trop loin, on marche.</p></div>
''' + F('ep05-cuisine', "Plan de la cuisine : triangle réfrigérateur, feu, évier de 1,38, 1,38 et 2,76 m, allée de 1,15 m et passages autour de l'îlot", "En terre cuite, le triangle, presque aplati sur une ligne. En vert, ce qui passe. En rouge, ce qui est court.") + '''
<div class="calc"><span>Exemple de calcul</span><ol>
<li>Du réfrigérateur au feu : 1,38 m. Du feu à l'évier : 1,38 m.</li>
<li>De l'évier au réfrigérateur : <b>2,76 m</b>. La règle va de 1,20 à 2,70 m par côté (F, p. 136 ; M, p. 22). Dépassement : 6 cm.</li>
<li>Total : 1,38 + 1,38 + 2,76 = <b>5,52 m</b>, entre 3,70 et 7,90 m.</li>
</ol></div>''' + T(
 ('Endroit', 'Règle et origine', 'Chez nous', 'Verdict'),
 ('Allée, un cuisinier', '1,07 m (F, p. 146)', '1,15 m', OK),
 ('Allée, deux cuisiniers', '1,22 m (F, p. 146 ; M, p. 21)', '1,15 m', KO),
 ('Pose d’un côté de l’évier', '0,91 m (F, p. 160)', '0,84 m', KO),
 ('Pose de l’autre côté', '0,46 m (F, p. 160)', '0,48 m', OK),
 ('De chaque côté du feu', '0,38 et 0,30 m (F, p. 160)', '0,84 et 0,78 m', OK),
 ('Entre feu et évier', '0,61 m (F, p. 160)', '0,84 m', OK)) + '''
<div class="col"><p><b>Trois corrections gratuites.</b> On pousse l'îlot de 7 cm vers l'ouest : l'allée passe à 1,22 m, et il reste 1,18 m derrière. On descend la plaque de 7 cm vers le sud : la pose près de l'évier atteint 0,91 m. Et on remonte le réfrigérateur de 5 cm, car son angle touche le poteau.</p>
<ul class="lst">
<li><b>Le plan de travail :</b> 0,86 à 0,99 m de haut, 0,60 m de profondeur (F, p. 144 ; M, p. 20). Meubles hauts 0,60 à 0,70 m au-dessus (M, p. 22).</li>
<li><b>Le feu :</b> jamais contre un mur, dans un angle, près d'une porte ou sous une fenêtre (F, p. 168 à 172). Le nôtre est au milieu du plan.</li>
<li><b>La hotte</b> rejette l'air dehors (F, p. 239) : sa gaine suit le plafond sur environ 2 m, jusqu'à la façade nord.</li>
<li><b>L'évier</b> aime une fenêtre (M, p. 27 ; F, p. 171). Le nôtre est juste à côté de la baie, éclairé de profil.</li>
<li><b>Le gaz :</b> bouteille dehors, dans un abri ventilé (usage). C'est simple au rez-de-chaussée. Aux étages, mieux vaut une plaque électrique.</li>
<li><b>Le cellier</b> doit toucher la cuisine, au frais (M, p. 34). Le plan 2 n'en a pas : un placard de 0,35 m de profondeur sur le mur ouest laisse encore 0,90 m de passage.</li>
</ul></div>
{{rendu:ep05-cuisine}}'''),
dict(id='chambres', toc='Les chambres', titre='Les chambres et le linge', html='''<div class="col"><p>Une chambre double avec placard commence à 3,35 × 3,60 m (M, p. 67). Les 6,5 m² du code de Californie (F, p. 113) sont une limite, pas un but. Les nôtres font 3,63 × 3,80 m et 3,68 × 3,80 m.</p></div>
''' + F('ep05-chambre2', "Plan de la chambre 2 et de la buanderie avec les passages autour du lit et devant la machine", "La chambre 2 respire. La buanderie, au-dessus, manque de recul.") + T(
 ('Endroit', 'Règle et origine', 'Chez nous', 'Verdict'),
 ('Chambre 2, côtés du lit', '0,61 m au moins, 0,76 à 0,91 m conseillé (F, p. 115)', '0,83 et 0,78 m', OK),
 ('Chambre 2, pied du lit', 'idem', '1,63 m', OK),
 ('Chambre 1, côtés du lit', 'idem', '1,13 et 1,08 m', OK),
 ('Placards, profondeur', '0,60 m (M, p. 60)', '0,60 m', OK),
 ('Devant la machine à laver', '1,06 m (M, p. 39)', '0,53 m', KO)) + '''
<div class="col"><ul class="lst">
<li><b>Le dressing</b> de la chambre 1 est près de la porte, comme il faut (M, p. 66 et 69). Un dressing en U demande 2,44 × 2,13 m (M, p. 62). Le nôtre n'a que 1,48 m de penderie, peu pour deux. Un second placard tient sur le mur est de la chambre. Partage conseillé : moitié penderie, un quart d'étagères, un quart de tiroirs (F, p. 122).</li>
<li><b>La buanderie</b> mesure 2,38 × 1,18 m, pour 2,43 × 1,82 m conseillés (M, p. 39). La solution : tourner la machine vers la porte, contre la façade, avec un bac de 0,50 m à côté. Le recul passe à 1,78 m. Le prix : un bac plus petit.</li>
</ul></div>
{{rendu:ep05-chambre2}}'''),
dict(id='eau', toc="Salles d'eau", titre='Les salles d’eau', html=T(
 ('Endroit', 'Règle et origine', 'Chez nous', 'Verdict'),
 ('Salle d’eau, devant le lavabo', '0,61 m au moins, 0,76 m conseillé (F, p. 123 et 124)', '0,60 m', KO),
 ('Axe du WC au mur', '0,38 m au moins, 0,43 à 0,51 m conseillé (F, p. 123 ; M, p. 45)', '0,45 m', OK),
 ('Douche', '0,76 m au moins, 0,91 × 0,91 m conseillé (F, p. 123 ; M, p. 45)', '0,98 × 0,98 m', OK),
 ('Douche, WC, lavabo', '1,30 × 2,50 m au moins (M, p. 46 et 50)', '2,03 × 2,53 m', OK),
 ('La porte et le WC', 'pas face à face (M, p. 47)', 'face à face', KO),
 ('Salle de bains', '1,52 × 2,13 m au moins (M, p. 51)', '3,63 × 2,53 m', OK)) + '''
<div class="col"><p>Il manque <b>1 cm</b> devant le lavabo. On le corrige sur le papier : un lavabo de 42 cm de profondeur au lieu de 45 donne 0,63 m. La porte face au WC demande plus : on déplace le WC. Chaque pièce d'eau a sa fenêtre (F, p. 237). Une seule cloison technique par pièce coûte moins cher (F, p. 129) : la salle d'eau, avec ses trois murs, fait moins bien.</p></div>'''),
dict(id='acces', toc='Pour tous', titre='Une maison pour tous, au rez-de-chaussée', html='''<div class="col"><p>Un grand-parent, une jambe cassée : on prévoit une chambre et une salle d'eau de plain-pied, même sans demande (M, p. 139 à 152). L'article 212 de la loi n° 6-2019 demande que les projets d'habitation tiennent compte de l'accès des personnes handicapées.</p>
<ul class="lst">
<li><b>Ce qui marche :</b> tout est au même niveau, le séjour se traverse sur 1,58 m, et au pied du lit de la chambre 1 il reste 1,68 m. Un fauteuil y fait demi-tour : il lui faut un cercle de 1,52 m (M, p. 66).</li>
<li><b>Ce qui manque :</b> le dégagement de 1,15 m interdit ce demi-tour, donc la chambre 2 et la salle de bains sont exclues. Devant la porte du logement, le passage se serre à 1,03 m. La salle d'eau privée n'a ni cercle libre, ni barres, ni douche sans ressaut.</li>
<li><b>La marche de l'entrée :</b> le sol fini est 15 cm au-dessus du terrain.</li>
</ul>
<div class="calc"><span>Exemple de calcul : la rampe</span><ol>
<li>Pente de 5 % au plus (M, p. 149). Longueur : 0,15 / 0,05 = <b>3,00 m</b>.</li>
<li>L'allée en fait 11,20 : la rampe tient, sans palier intermédiaire, puisqu'il en faut un tous les 6 à 10 m.</li>
</ol></div></div>
''' + F('ep05-salle-eau', "Salle d'eau d'aujourd'hui et variante accessible avec cercle de rotation de 1,52 m, douche de plain-pied et barres d'appui", "À droite, notre variante : mêmes murs, mais une porte coulissante, un WC tourné et une douche au niveau du sol.") + '''
<div class="col"><p>La variante garde les quatre murs. Le lavabo est suspendu, les barres sont au WC et à la douche, les poignées sont à levier. La porte coulissante libère la pièce et ne regarde plus le WC. L'inconvénient : elle isole moins du bruit, et l'eau de la douche court plus loin. Il faut un sol antidérapant et une bonne pente.</p></div>
{{rendu:ep05-salle-eau-pmr}}'''),
dict(id='ranger', toc='Voitures et réserve', titre='Les voitures et la réserve', html='''<div class="col"><ul class="lst">
<li><b>Pas de garage ici.</b> Deux voitures restent devant, sur 5,00 × 2,50 m chacune. Un garage fermé prendrait 3,05 × 6,10 m pour une voiture, 6,10 × 6,10 m pour deux, avec une porte de 4,88 m (F, p. 177).</li>
<li><b>Une rampe de garage</b> ne dépasse pas 15 %, avec 2,44 m à demi-pente en haut et en bas (F, p. 180), pour ne pas racler. Pour monter 0,60 m, il faudrait ainsi 6,44 m, plus que nos 6,00 m devant la maison. Gardons les voitures de plain-pied.</li>
<li><b>La réserve</b> est la pièce la plus souvent oubliée, et nous l'avons oubliée aussi. Sous le palier de repos, au rez-de-chaussée, on ferme un coin de 1,35 m de haut.</li>
</ul></div>'''),
dict(id='livres', toc='Erreurs des livres', titre='Même les livres se trompent', html='''<div class="col"><p>Dans ces pages, cinq cotes se contredisent :</p>
<ul class="lst">
<li><b>F, p. 106 :</b> 44 pouces font 1,12 m, et non 1,22 m.</li>
<li><b>F, p. 146 :</b> 42 pouces font 1,07 m, et non 1,02 m.</li>
<li><b>M, p. 10 :</b> le texte annonce un séjour de 7,17 × 5,57 m, le dessin cote 7,46 × 4,57 m.</li>
<li><b>M, p. 45 :</b> l'assise de douche est écrite 881 mm et dessinée 381 mm.</li>
<li><b>M, p. 149 :</b> la rampe est limitée à 5 % dans le texte, et à 1 pour 12, soit 8,3 %, sur le dessin.</li>
</ul>
<p>On refait donc la conversion (1 pouce = 2,54 cm) et on compare le texte au dessin. Pour la rampe, nous gardons la pente la plus douce.</p></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Meubler d'abord</h3><p>Une surface ne dit rien. Un lit dessiné et 0,76 m autour disent tout.</p></li>
<li><b>2</b><h3>Corriger sur le papier</h3><p>Îlot poussé de 7 cm, machine tournée, lavabo réduit : ici, c'est gratuit. Après le carrelage, non.</p></li>
<li><b>3</b><h3>Penser à tous</h3><p>Une chambre et une salle d'eau accessibles au rez-de-chaussée. Pour monter plus haut, il faut un bon escalier : épisode 6.</p></li>
</ol>'''),
],
sources=[
("Luis Furushio, Graphic Guide to Residential Design, 2024, p. 88 à 97, 106, 113 à 124, 129, 136 à 146, 160 à 180, 237 à 239", None),
("Bhupeshkumar Malviya, 07Sketches, The Essential Guide to Architecture and Interior Designing, 2024, p. 10, 20 à 27, 34, 39, 45 à 51, 60 à 69, 139 à 152", None),
("Loi n° 6-2019 du 5 mars 2019 portant code de l'urbanisme et de la construction (République du Congo), article 212 (accès des personnes handicapées)", URL_LOI),
("Mesures du logement : relevées sur les plans de la série, établis par Core & Nexus", None),
],
liens=[("Épisode 4 : organiser les pièces", "/serie-r-plus-2/04-organiser-les-pieces/"), ("Concept clé : le BIM", "/concepts/bim/"), ("Le pôle Architecture", "/poles/architecture/")],
fichiers=[],
rendus={'ep05-sejour': ("Le séjour vu depuis le côté télévision : canapé bleu pétrole et table basse devant, table de repas et îlot de cuisine au fond", "Le séjour : 40 cm entre le canapé et la table basse, 2,65 m jusqu'à la télévision, qui est derrière nous."),
        'ep05-repas': ("La table de six personnes près de la baie vitrée, derrière le canapé", "Le repas : on s'assoit côté baie, on sert côté cuisine."),
        'ep05-cuisine': ("La cuisine avec son plan de travail, son îlot et la baie vitrée côté cour", "La cuisine : tout le travail sur un même côté, et l'îlot en face."),
        'ep05-chambre2': ("La chambre 2 avec un lit de 1,60 m, un placard en bois jusqu'au plafond et la porte", "La chambre 2 : 0,83 m d'un côté du lit, 0,78 m de l'autre."),
        'ep05-salle-eau-pmr': ("La variante accessible de la salle d'eau : douche au niveau du sol, lavabo suspendu, siège de douche et barres d'appui", "La variante accessible : mêmes murs, autre organisation.")},
image=dict(figure='figures/ep05-cuisine.svg', points=["On mesure les vides", "Allée de 1,15 m, triangle 5,52 m", "Trois corrections gratuites"]),
post=dict(citation="La maison est une machine à habiter.",
          original="", auteur="Le Corbusier", qualite="architecte franco-suisse", source="Vers une architecture, 1923, argument du chapitre « Des yeux qui ne voient pas… Les avions »", url_source="https://fondationlecorbusier.fr/en/work-book/vers-une-architecture-le-corbusier-1923", traduit=False, langue="français",
          texte="📐 *Série · Concevoir un R+2* (épisode 5 sur 16)\n\nUne chambre de 14 m², c'est grand ? On ne sait pas, tant qu'on n'a pas posé le lit.\n\n📏 autour du lit : 0,76 m, c'est confortable\n🍳 en cuisine : 1,07 m d'allée pour un cuisinier, 1,22 m pour deux\n♿ pour un fauteuil : un cercle de 1,52 m\n\nNous avons tout mesuré dans notre plan, et trouvé *des défauts* : une buanderie trop étroite, 1 cm qui manque devant un lavabo. Les corrections sont dans l'épisode.\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/05-dimensionner-et-meubler/"),
en=dict(
titre="Sizing and furnishing",
question="How do we know whether a room is big enough?",
chapo="An area proves nothing. We place the furniture to scale, then measure the gaps: that is where people walk, open an oven and make a bed.",
hero_svg=_hero(dict(aria="A bedroom seen from above: a bed, a wardrobe, and three arrows measuring the gaps", a='0.78 m', b='0.83 m', c='1.63 m', lit='the bed', v='measure the gap')),
sections=[
dict(id='methode', toc='The method', titre='Measure the gaps, not the furniture', html='''<div class="col"><p>Our flat covers about 93 m². Is that enough? To find out, three moves per room: furnish, measure, judge. In the tables, every rule states its origin. <b>F</b> stands for Furushio's book, <b>M</b> for Malviya's.</p></div>'''
+ T(('Route', 'Rule and origin', 'Ours', 'Verdict'),
 ('Main route, entrance to kitchen', '0.91 m minimum, 1.00 m advised (F, p. 88)', '1.58 m', OKE),
 ('Secondary, around the table', '0.56 m minimum, 0.76 m advised (F, p. 88)', '0.85 m', OKE),
 ('Lobby of bedroom 2', '0.91 m minimum, 1.12 m advised (F, p. 106)', '1.15 m', OKE),
 ('Bedroom door', '0.91 m door, 0.82 m clear for a wheelchair (M, pp. 66 and 151)', '0.90 m', 'just enough')) + '''
<div class="col"><div class="note"><b>Our assumptions:</b> 1.60 × 2.00 m beds, dimensions between finished walls, base units 0.60 m deep. The clear width of a door is its leaf minus 4 cm of thickness: a 0.90 m leaf gives 0.86 m.</div>
<p>A minimum in a book is a minimum of comfort. It never replaces local law.</p></div>'''),
dict(id='sejour', toc='Living and dining', titre='Living and dining', html='''<div class="col"><p>The room measures 7.45 × 3.80 m. A rectangle is easier to furnish than a square (M, p. 143). The example in the book has the same length and is 77 cm wider (M, p. 10).</p></div>
''' + F('ep05-sejour', "Plan of the living and dining area with the clearances around the table and sofa", "The table near the kitchen, the sofa near the entrance, and a clear route on the north side.") + T(
 ('Place', 'Rule and origin', 'Ours', 'Verdict'),
 ('Table for 6', '0.91 × 1.83 m minimum, 1.02 × 1.98 m advised (F, p. 97)', '0.95 × 1.85 m', OKE),
 ('Table to south wall', '0.91 m to sit, 1.07 m to serve behind (M, p. 144)', '0.93 m', 'room to sit, not to serve'),
 ('Sofa to coffee table', '0.30 to 0.46 m (F, p. 88)', '0.40 m', OKE),
 ('Sofa to television', '1.5 to 2.5 times the diagonal (F, p. 90)', '2.65 m', '43 to 65 inch screen')) + '''
<div class="col"><p>For conversation, seats facing each other should be 2.10 to 2.70 m apart (F, p. 89). We only have one sofa: two light chairs at 2.10 m complete the circle. The table is served from the north, where 1.58 m remains.</p></div>
{{rendu:ep05-sejour}}{{rendu:ep05-repas}}'''),
dict(id='cuisine', toc='The kitchen', titre='The kitchen: triangle and aisle', html='''<div class="col"><p>Cooking happens between three points: the fridge, the hob and the sink. Too close and you bump into things. Too far and you walk all day.</p></div>
''' + F('ep05-cuisine', "Kitchen plan: fridge, hob and sink triangle of 1.38, 1.38 and 2.76 m, 1.15 m aisle and clearances around the island", "In terracotta, the triangle, almost flattened into a line. In green, what works. In red, what falls short.") + '''
<div class="calc"><span>Worked example</span><ol>
<li>Fridge to hob: 1.38 m. Hob to sink: 1.38 m.</li>
<li>Sink to fridge: <b>2.76 m</b>. The rule is 1.20 to 2.70 m per side (F, p. 136; M, p. 22). Excess: 6 cm.</li>
<li>Total: 1.38 + 1.38 + 2.76 = <b>5.52 m</b>, between 3.70 and 7.90 m.</li>
</ol></div>''' + T(
 ('Place', 'Rule and origin', 'Ours', 'Verdict'),
 ('Aisle, one cook', '1.07 m (F, p. 146)', '1.15 m', OKE),
 ('Aisle, two cooks', '1.22 m (F, p. 146; M, p. 21)', '1.15 m', KOE),
 ('Worktop on one side of the sink', '0.91 m (F, p. 160)', '0.84 m', KOE),
 ('Worktop on the other side', '0.46 m (F, p. 160)', '0.48 m', OKE),
 ('Each side of the hob', '0.38 and 0.30 m (F, p. 160)', '0.84 and 0.78 m', OKE),
 ('Between hob and sink', '0.61 m (F, p. 160)', '0.84 m', OKE)) + '''
<div class="col"><p><b>Three free corrections.</b> Push the island 7 cm west: the aisle becomes 1.22 m, and 1.18 m remains behind it. Move the hob 7 cm south: the worktop beside the sink reaches 0.91 m. And shift the fridge 5 cm north, because its corner touches the column.</p>
<ul class="lst">
<li><b>Worktop:</b> 0.86 to 0.99 m high, 0.60 m deep (F, p. 144; M, p. 20). Wall units 0.60 to 0.70 m above it (M, p. 22).</li>
<li><b>The hob:</b> never against a wall, in a corner, near a door or under a window (F, pp. 168 to 172). Ours sits in the middle of the worktop.</li>
<li><b>The hood</b> discharges outside (F, p. 239): its duct follows the ceiling for about 2 m, to the north wall.</li>
<li><b>The sink</b> likes a window (M, p. 27; F, p. 171). Ours is right beside the sliding door, lit from the side.</li>
<li><b>Gas:</b> keep the cylinder outside, in a ventilated shelter (common practice). Easy on the ground floor. Upstairs, an electric hob is a better choice.</li>
<li><b>The larder</b> should adjoin the kitchen and stay cool (M, p. 34). Plan 2 has none: a cupboard 0.35 m deep on the west wall still leaves a 0.90 m passage.</li>
</ul></div>
{{rendu:ep05-cuisine}}'''),
dict(id='chambres', toc='Bedrooms', titre='Bedrooms and laundry', html='''<div class="col"><p>A double bedroom with a wardrobe starts at 3.35 × 3.60 m (M, p. 67). The 6.5 m² floor of the California code (F, p. 113) is a limit, not a goal. Ours measure 3.63 × 3.80 m and 3.68 × 3.80 m.</p></div>
''' + F('ep05-chambre2', "Plan of bedroom 2 and the laundry with the clearances around the bed and in front of the machine", "Bedroom 2 has room to breathe. The laundry, above it, lacks depth.") + T(
 ('Place', 'Rule and origin', 'Ours', 'Verdict'),
 ('Bedroom 2, sides of the bed', '0.61 m minimum, 0.76 to 0.91 m advised (F, p. 115)', '0.83 and 0.78 m', OKE),
 ('Bedroom 2, foot of the bed', 'same', '1.63 m', OKE),
 ('Bedroom 1, sides of the bed', 'same', '1.13 and 1.08 m', OKE),
 ('Wardrobe depth', '0.60 m (M, p. 60)', '0.60 m', OKE),
 ('In front of the washing machine', '1.06 m (M, p. 39)', '0.53 m', KOE)) + '''
<div class="col"><ul class="lst">
<li><b>The walk-in wardrobe</b> of bedroom 1 is close to the door, as it should be (M, pp. 66 and 69). A U-shaped one needs 2.44 × 2.13 m (M, p. 62). Ours offers only 1.48 m of hanging space, tight for two. A second wardrobe fits on the east wall of the bedroom, leaving 1.08 m at the foot of the bed. Divide it up: half hanging, a quarter shelves, a quarter drawers (F, p. 122).</li>
<li><b>The laundry</b> measures 2.38 × 1.18 m, against 2.43 × 1.82 m advised (M, p. 39). The fix: turn the machine to face the door and set it against the outside wall, with a 0.50 m tub beside it. The clear depth becomes 1.78 m without moving a wall. The price: a smaller tub.</li>
</ul></div>
{{rendu:ep05-chambre2}}'''),
dict(id='eau', toc='Wet rooms', titre='Bathroom and shower room', html=T(
 ('Place', 'Rule and origin', 'Ours', 'Verdict'),
 ('Shower room, in front of the basin', '0.61 m minimum, 0.76 m advised (F, pp. 123 and 124)', '0.60 m', KOE),
 ('WC centre line to wall', '0.38 m minimum, 0.43 to 0.51 m advised (F, p. 123; M, p. 45)', '0.45 m', OKE),
 ('Shower', '0.76 m minimum, 0.91 × 0.91 m advised (F, p. 123; M, p. 45)', '0.98 × 0.98 m', OKE),
 ('Shower, WC, basin', '1.30 × 2.50 m minimum (M, pp. 46 and 50)', '2.03 × 2.53 m', OKE),
 ('Door and WC', 'not face to face (M, p. 47)', 'face to face', KOE),
 ('Bathroom', '1.52 × 2.13 m minimum (M, p. 51)', '3.63 × 2.53 m', OKE)) + '''
<div class="col"><p>We are <b>1 cm</b> short in front of the basin. It is little, but it should be fixed on paper: a basin 42 cm deep instead of 45 gives 0.63 m. The door facing the WC takes more work: the WC has to move. Each wet room has its own window (F, p. 237). A single service wall per room costs less (F, p. 129): our bathroom puts almost everything on the north side, while the shower room spreads over three walls.</p></div>'''),
dict(id='acces', toc='For everyone', titre='A home for everyone, on the ground floor', html='''<div class="col"><p>A grandparent, a broken leg, a wheelchair: plan one bedroom and one shower room without steps, even if nobody asks (M, pp. 139 to 152). Article 212 of Congo's law no. 6-2019 requires housing projects to take access for disabled people into account.</p>
<ul class="lst">
<li><b>What works:</b> everything is on one level, the living room has a 1.58 m route, and 1.68 m remains at the foot of the bed in bedroom 1. A wheelchair can turn there: it needs a 1.52 m circle (M, p. 66).</li>
<li><b>What is missing:</b> the 1.15 m lobby does not allow that turn, so bedroom 2 and the bathroom are out of reach. In front of the flat's door, the passage narrows to 1.03 m. The private shower room has no turning circle, no grab rails and a shower with a step.</li>
<li><b>The step at the entrance:</b> the finished floor is 15 cm above the ground.</li>
</ul>
<div class="calc"><span>Worked example: the ramp</span><ol>
<li>Slope of 5% at most (M, p. 149). Length: 0.15 / 0.05 = <b>3.00 m</b>.</li>
<li>The path is 11.20 m long: the ramp fits, with no intermediate landing, since one is needed every 6 to 10 m.</li>
</ol></div></div>
''' + F('ep05-salle-eau', "Shower room today and accessible version with a 1.52 m turning circle, level shower and grab rails", "On the right, our version: same walls, but a sliding door, a turned WC and a shower level with the floor.") + '''
<div class="col"><p>The accessible version keeps the four walls. The basin is wall-hung, there are rails at the WC and in the shower, and the handles are levers. The sliding door no longer sweeps the room or faces the WC. The drawback: it blocks less noise, and the shower water runs further. It needs a non-slip floor and a good fall to the drain.</p></div>
{{rendu:ep05-salle-eau-pmr}}'''),
dict(id='ranger', toc='Cars and storage', titre='Cars and storage', html='''<div class="col"><ul class="lst">
<li><b>No garage here.</b> Two cars stay in front, 5.00 × 2.50 m each. A closed garage would take 3.05 × 6.10 m for one car, 6.10 × 6.10 m for two, with a 4.88 m door (F, p. 177).</li>
<li><b>A garage ramp</b> should not exceed 15%, with 2.44 m at half slope at the top and bottom (F, p. 180), so that the car does not scrape. A 0.60 m rise would take 6.44 m, more than our 6.00 m in front of the house. Let us keep the cars at ground level.</li>
<li><b>The store room</b> is the one most often forgotten, and we forgot it too. Under the half landing, on the ground floor, we close off a space 1.35 m high.</li>
</ul></div>'''),
dict(id='livres', toc='Errors in books', titre='Even books get it wrong', html='''<div class="col"><p>In these pages, five dimensions contradict themselves:</p>
<ul class="lst">
<li><b>F, p. 106:</b> 44 inches is 1.12 m, not 1.22 m.</li>
<li><b>F, p. 146:</b> 42 inches is 1.07 m, not 1.02 m.</li>
<li><b>M, p. 10:</b> the text gives a living room of 7.17 × 5.57 m, the drawing shows 7.46 × 4.57 m.</li>
<li><b>M, p. 45:</b> the shower seat is written as 881 mm and drawn as 381 mm.</li>
<li><b>M, p. 149:</b> the ramp is limited to 5% in the text, and to 1 in 12, or 8.3%, on the drawing.</li>
</ul>
<p>So we redo the conversion (1 inch = 2.54 cm) and compare text with drawing. For the ramp, we keep the gentler slope.</p></div>'''),
dict(id='retenir', toc='Key points', titre='Key points', html='''<ol class="steps">
<li><b>1</b><h3>Furnish first</h3><p>An area tells you nothing. A bed drawn to scale with 0.76 m around it tells you everything.</p></li>
<li><b>2</b><h3>Correct on paper</h3><p>Island pushed 7 cm, machine turned, smaller basin: here it is free. After the tiling, it is not.</p></li>
<li><b>3</b><h3>Think of everyone</h3><p>One accessible bedroom and shower room on the ground floor. To go higher, we need a good staircase: episode 6.</p></li>
</ol>'''),
],
sources=[
("Luis Furushio, Graphic Guide to Residential Design, 2024, pp. 88 to 97, 106, 113 to 124, 129, 136 to 146, 160 to 180, 237 to 239", None),
("Bhupeshkumar Malviya, 07Sketches, The Essential Guide to Architecture and Interior Designing, 2024, pp. 10, 20 to 27, 34, 39, 45 to 51, 60 to 69, 139 to 152", None),
("Loi n° 6-2019 du 5 mars 2019 portant code de l'urbanisme et de la construction (Republic of the Congo), article 212 (access for disabled people)", URL_LOI),
("Dimensions of the flat: taken from the drawings of the series, made by Core & Nexus", None),
],
liens=[("Episode 4: organising the rooms", "/serie-r-plus-2/04-organiser-les-pieces/"), ("Key concept: BIM", "/concepts/bim/"), ("The Architecture division", "/poles/architecture/")],
rendus={'ep05-sejour': ("The living room seen from the television side: petrol blue sofa and coffee table in front, dining table and kitchen island behind", "The living room: 40 cm between sofa and coffee table, 2.65 m to the television, which is behind us."),
        'ep05-repas': ("The table for six near the sliding door, behind the sofa", "Dining: sit on the window side, serve from the kitchen side."),
        'ep05-cuisine': ("The kitchen with its worktop, island and sliding door to the yard", "The kitchen: all the work on one side, with the island opposite."),
        'ep05-chambre2': ("Bedroom 2 with a 1.60 m bed, a full-height timber wardrobe and the door", "Bedroom 2: 0.83 m on one side of the bed, 0.78 m on the other."),
        'ep05-salle-eau-pmr': ("The accessible version of the shower room: level shower, wall-hung basin, shower seat and grab rails", "The accessible version: same walls, different layout.")},
),
)
