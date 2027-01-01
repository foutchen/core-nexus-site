# -*- coding: utf-8 -*-
def _hero(T):
    """un escalier éclairé par son claustra : monter, voir clair, sortir"""
    s = [f'<svg viewBox="0 0 480 360" role="img" aria-label="{T["aria"]}"><defs><marker id="ah6" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>']
    for i in range(13):
        y = 40+i*18
        s.append(f'<rect x="36" y="{y}" width="26" height="8" class="fi"/>')
    s.append('<path d="M70 50L250 120V170L70 100z" class="fy" opacity=".28"/><path d="M70 110L210 165V205L70 150z" class="fy" opacity=".2"/>')
    P = [(118, 306)]; x, y = 118, 306
    for i in range(8): y -= 25; P.append((x, y)); x += 38; P.append((x, y))
    d = 'M'+' L'.join(f'{a} {b}' for a, b in P)
    s.append(f'<path d="{d} L422 134 L156 306Z" class="fw"/><path class="ln" d="{d} H456"/><path class="ln thin" d="M156 306L422 134"/><path class="ln thick" d="M30 306H456"/>')
    s.append('<path class="ln" d="M137 222L402 48M137 222V281M213 172V231M289 122V181M365 72V131"/>')
    s.append('<circle cx="270" cy="92" r="11" class="ln"/><path class="ln" d="M268 104L262 146L278 178M262 146L246 204M266 114L290 126"/>')
    s.append('<path class="lc" d="M196 262L330 176" marker-end="url(#ah6)"/>')
    s.append(f'<text x="28" y="26" class="sk sm">{T["cl"]}</text><text x="326" y="246" class="lb">{T["f"]}</text><text x="326" y="270" class="lb s">= 61 cm</text><text x="326" y="292" class="sk sm">{T["pas"]}</text><text x="240" y="342" class="sk" text-anchor="middle">{T["bas"]}</text></svg>')
    return ''.join(s)
F = lambda f, alt, cap: f'<figure class="fig"><img src="/serie-r-plus-2/figures/{f}.svg" alt="{alt}"><figcaption>{cap}</figcaption></figure>'
OK = '<span class="ok">OK</span>'; KO = '<span class="ko">NON</span>'; KOE = '<span class="ko">NO</span>'
def T(num, *L):
    """tableau ; num = indices des colonnes de nombres"""
    c_ = lambda i: ' class="n"' if i in num else ''
    h = '<div class="tbl"><table><tr>'+''.join(f'<th{c_(i)}>{c}</th>' for i, c in enumerate(L[0]))+'</tr>'
    for r in L[1:]: h += '<tr>'+''.join(f'<td{c_(i)}>{c}</td>' for i, c in enumerate(r))+'</tr>'
    return h+'</table></div>'
U1 = "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043818881"
U2 = "https://www.ecologie.gouv.fr/sites/default/files/publications/DGALN_Annexe%206%20de%20la%20circulaire%20du%2030%20novembre%202007%20illustree.pdf"

EP = dict(
num=6, slug='06-escalier-portes-et-fenetres', pole=7,
titre="L'escalier, les portes et les fenêtres",
question="Comment monter sans peine, voir clair et pouvoir sortir ?",
chapo="Un escalier se calcule au centimètre, une porte se dessine ouverte, une fenêtre sert aussi à s'échapper. On vérifie les trois sur notre maison.",
hero_svg=_hero(dict(f='2h + g', aria="Une personne monte un escalier éclairé par un claustra de terre cuite ; deux hauteurs et un giron font 61 cm", cl='le claustra', pas='un pas confortable', bas='monter, voir clair, pouvoir sortir')),
sections=[
dict(id='marche', toc='La marche', titre='Tout commence par une marche', html='''<div class="col"><p>Une marche a une <b>hauteur</b>, et une profondeur que l'on appelle le <b>giron</b>. Le pied demande un équilibre entre les deux. La règle de Blondel, vieille de trois siècles, l'écrit ainsi : deux hauteurs et un giron font un pas, soit 60 à 64 cm.</p></div>
''' + F('ep06-marche', "Une marche de 17 cm et un giron de 27 cm : 2 fois 17 plus 27 font 61 cm, dans la plage de confort de 60 à 64 cm", "Notre marche, dessinée à l'échelle, et sa place dans la plage de confort.") + '''
<div class="calc"><span>Exemple de calcul</span><ol>
<li>Hauteur d'un étage : 3,06 m. Marche visée : 16 à 18 cm.</li>
<li>Nombre de marches : 3,06 / 0,17 = <b>18</b>, sans reste.</li>
<li>Giron choisi : 27 cm. Règle de Blondel : 2 × 17 + 27 = <b>61 cm</b>. C'est bon.</li>
<li>Deux volées de 9 hauteurs. Chacune a 8 girons, car la neuvième hauteur arrive sur un palier : 8 × 0,27 = <b>2,16 m</b>.</li>
<li>Longueur totale : 1,20 de palier de repos + 2,16 + 1,77 de palier d'étage = <b>5,13 m</b>.</li>
</ol></div>
<div class="col"><div class="note"><b>L'erreur à ne pas reprendre :</b> le code de Californie, suivi par l'un de nos livres, admet une marche de 19,7 cm. On gagne deux marches par étage, mais avec notre giron le pas grimpe à 2 × 19,7 + 27 = 66,4 cm. Trop raide pour un enfant, une personne âgée ou un sac de riz.</div>
<p>Notre giron est dans le bas de la plage conseillée, 27 à 30 cm. En France, l'escalier <b>commun</b> d'un immeuble demande 17 cm de hauteur au plus et 28 cm de giron au moins. Nous proposons donc 28 cm : le pas passe à 62 cm, et le palier d'étage perd 8 cm, de 1,77 à 1,69 m.</p></div>'''),
dict(id='coupe', toc='La coupe', titre='La coupe dit la vérité', html='''<div class="col"><p>Sur un plan, tout escalier semble bon. C'est en coupe que l'on voit si la tête passe. On y contrôle la <b>trémie</b>, le trou laissé dans le plancher : ici 3,36 × 2,55 m.</p></div>
''' + F('ep06-escalier', "Coupe cotée de l'escalier : palier de repos 1,20 m, volée de 8 girons, palier d'étage 1,77 m, hauteur libre 2,71 m", "Un étage, du hall au palier. En vert, la place au-dessus de la tête.") + T((2,),
 ('Point', 'Règle et origine', 'Chez nous', 'Verdict'),
 ('Largeur d’une volée', '0,91 m au moins (Malviya, p. 85)', '1,20 m', OK),
 ('Palier de repos', 'un palier en haut et en bas (Furushio, p. 202)', '1,20 m', OK),
 ('Hauteur libre', '2,03 à 2,07 m au moins (Furushio, p. 202 ; Malviya, p. 84)', '2,71 m', OK),
 ('Sous la poutre du départ', 'idem', '2,61 m', OK),
 ('Garde-corps', '1,00 à 1,07 m, vides de moins de 10 cm (Furushio, p. 201 et 207 ; Malviya, p. 84)', '1,00 m à poser', 'prévu')) + '''
<div class="calc"><span>Exemple de calcul : la hauteur libre</span><ol>
<li>On mesure du nez d'une marche au béton de la volée du dessus.</li>
<li>La volée fait 15 cm d'épaisseur. En biais, sur la verticale, cela donne 18 cm.</li>
<li>Hauteur libre : 3,06 − 0,17 − 0,18 = <b>2,71 m</b>.</li>
</ol></div>
<div class="col"><ul class="lst">
<li><b>Sous la seconde volée, au rez-de-chaussée,</b> le plafond descend jusqu'à 1,35 m. On ferme ce coin et on en fait un rangement. Sinon, quelqu'un s'y cognera.</li>
<li><b>Au dernier étage,</b> plus aucune volée ne monte : un garde-corps ferme le vide sur 1,35 m, à côté de l'arrivée.</li>
<li><b>Deux mains courantes,</b> une de chaque côté. La volée de 1,20 m laisse encore passer deux personnes.</li>
</ul></div>
<figure class="fig"><img src="/serie-r-plus-2/plans/A06-coupe-escalier.svg" alt="Coupe de la maison sur l'escalier, avec les trois niveaux et le claustra"><figcaption>La même coupe sur les trois niveaux.</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/A06-coupe-escalier.pdf"><b>Coupe sur l'escalier (PDF A3)</b><span>Échelle 1/60</span></a></div>'''),
dict(id='claustra', toc='Le claustra', titre='Le claustra : la lumière et l’air', html='''<div class="col"><p>Un <b>claustra</b> est un mur ajouré. Le nôtre, en terre cuite, couvre la façade sud de l'escalier. Derrière lui, aux étages, une baie de 2,30 × 2,41 m reste ouverte, soit 5,5 m² (un peu moins au rez-de-chaussée). La lumière entre tamisée, le vent du sud traverse, et la cage d'escalier se passe de lampe le jour.</p>
<ul class="lst">
<li><b>Le prix :</b> la pluie battante, la poussière et les insectes entrent aussi. Il faut un sol antidérapant, une légère pente vers l'extérieur et un accès pour nettoyer.</li>
<li><b>Le défaut trouvé en coupe :</b> les baies suivent les étages, pas le palier de repos. Sur ce palier, le vide part du sol. Un garde-corps de 1,00 m doit le fermer, car le claustra n'en est pas un.</li>
</ul></div>
{{rendu:ep06-escalier}}'''),
dict(id='portes', toc='Les portes', titre='Les portes se dessinent ouvertes', html='''<div class="col"><p>Une porte occupe deux places : la sienne, et le quart de cercle que balaie son battant, le <b>débattement</b>. La largeur utile, c'est le vantail moins 4 cm d'épaisseur.</p></div>''' + T((1, 2),
 ('Porte', 'Vantail', 'Largeur utile', 'Elle s’ouvre vers'),
 ('Hall, sur l’allée', '1,00 m', '0,96 m', 'le hall'),
 ('Logement', '0,95 m', '0,91 m', 'l’entrée'),
 ('Chambres, dressing, salles d’eau, cuisine', '0,90 m', '0,86 m', 'la pièce'),
 ('Buanderie', '0,80 m', '0,76 m', 'la buanderie'),
 ('Gaine technique', '0,75 m', '0,71 m', 'le palier')) + '''
<div class="col"><ul class="lst">
<li><b>Réussi :</b> dans le dégagement de 1,4 m², quatre portes se rejoignent, et aucune ne s'ouvre dans ce dégagement. Aucun battant n'en heurte un autre.</li>
<li><b>À surveiller :</b> ouverte, la porte du logement masque 35 cm du passage vers la chambre 1. C'est gênant le jour du déménagement, pas au quotidien.</li>
<li><b>À régler :</b> la porte de la gaine s'ouvre devant celle du logement. On la garde fermée à clé.</li>
</ul></div>'''),
dict(id='lumiere', toc='La lumière', titre='Assez de verre, assez d’air', html='''<div class="col"><p>Deux pourcentages suffisent pour commencer (Furushio, p. 184) : le <b>vitrage</b> fait au moins 8 % de la surface de la pièce, et la partie qui s'ouvre, l'<b>ouvrant</b>, au moins 4 %. Une baie coulissante ne s'ouvre qu'à moitié.</p></div>
<div class="calc"><span>Exemple de calcul : la cuisine</span><ol>
<li>La baie : 2,40 × 2,40 = 5,76 m². La pièce : 14,62 m².</li>
<li>Vitrage : 5,76 / 14,62 = <b>39 %</b>. Ouvrant, la moitié : <b>20 %</b>.</li>
</ol></div>''' + T((1, 2, 3),
 ('Pièce', 'Surface', 'Vitrage', 'Ouvrant', 'Verdict'),
 ('Séjour et repas', '25,9 m²', '56 %', '28 %', OK),
 ('Cuisine', '14,6 m²', '39 %', '20 %', OK),
 ('Chambre 1', '14,0 m²', '19 %', '19 %', OK),
 ('Chambre 2, rez-de-chaussée', '13,8 m²', '19 %', '19 %', OK),
 ('Chambre 2, étages', '13,8 m²', '31 %', '16 %', OK),
 ('Salle d’eau', '5,1 m²', '14 %', '14 %', OK),
 ('Buanderie', '2,8 m²', '26 %', '26 %', OK),
 ('Salle de bains', '9,2 m²', '7,9 %', '7,9 %', KO)) + '''
<div class="col"><p>La salle de bains manque la règle d'un cheveu. Une fenêtre de 0,90 × 0,90 m au lieu de 0,80 × 0,90 m donne 0,81 / 9,15 = <b>8,8 %</b>.</p>
<p>En climat chaud et humide, on vise bien plus d'air que le minimum, et l'on met le verre à l'ombre : le balcon protège le sud, les casquettes de 0,80 m protègent le nord. Nos 56 % du séjour ont un revers, la chaleur, que nous chiffrons dans l'épisode 13.</p>
<p>Les <b>jalousies</b>, ces lames de verre orientables, sont excellentes pour l'air mais ferment mal. Nous les réservons à la buanderie et aux pièces d'eau, qui ne sont pas climatisées.</p></div>'''),
dict(id='secours', toc='Sortir par la fenêtre', titre='Une fenêtre pour sortir, une grille qui s’ouvre', html='''<div class="col"><p>Si le feu prend dans le séjour, la fenêtre de la chambre devient la sortie. Il faut pouvoir y passer : 0,53 m² libres, 0,61 m de haut et 0,51 m de large au moins, avec une <b>allège</b>, le petit mur sous la fenêtre, de 1,12 m au plus (Furushio, p. 185 ; Malviya, p. 75).</p></div>
''' + F('ep06-secours', "Fenêtre de la chambre 1 vue de l'intérieur : un vantail ouvert laisse 0,90 m sur 1,45 m, allège à 0,95 m", "La fenêtre de la chambre 1. En vert, la largeur et la hauteur minimales. Ensemble, elles ne font que 0,31 m² : il faut donc plus grand, 0,53 m² au moins.") + '''
<div class="col"><ul class="lst">
<li><b>Chambre 1, et chambre 2 au rez-de-chaussée :</b> un seul vantail libère 0,90 × 1,45 = 1,31 m², et l'allège est à 0,95 m. C'est bon.</li>
<li><b>Chambre 2, aux étages :</b> la baie coulissante libère 0,90 × 2,40 = 2,16 m² et donne sur le balcon, où l'on attend les secours.</li>
<li><b>La grille antivol :</b> fixe, elle annule cette issue. On la veut <b>ouvrable de l'intérieur</b>, avec une clé accrochée à portée de main, toujours au même endroit.</li>
<li><b>Le verre de sécurité,</b> qui se brise sans couper, est prévu dans les portes, près des douches, des escaliers et du sol (Furushio, p. 186 à 188). Chez nous : toutes les baies qui descendent au sol et la fenêtre de la salle d'eau.</li>
<li><b>Le nettoyage :</b> chaque fenêtre doit rester accessible. Celle de la salle de bains est au-dessus du WC : on prévoit une poignée basse.</li>
</ul></div>'''),
dict(id='chute', toc='Ne pas tomber', titre='Ne pas tomber : allèges et garde-corps', html='''<div class="col"><p>Un repère français simple nous sert ici. Aux étages, si l'allège fait moins de 0,90 m, il faut une barre d'appui et une protection jusqu'à 1,00 m du plancher. Un balcon demande un garde-corps de 1,00 m au moins (code de la construction, article R134-59).</p></div>
''' + F('ep06-garde-corps', "Quatre cas de protection contre les chutes : chambre, cuisine aux étages, balcon, palier de repos", "Quatre endroits où l'on peut tomber. Deux demandent un ajout.") + '''
<div class="col"><p>La baie nord de la cuisine descend jusqu'au sol, et il n'y a pas de balcon de ce côté. Au rez-de-chaussée, elle ouvre sur la cour. Aux étages, nous <b>proposons</b> un garde-corps de 1,00 m, fixé dehors. Il coupe un peu la vue, mais la baie peut rester ouverte avec des enfants dans la pièce.</p></div>
{{rendu:ep06-balcon}}'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Monter</h3><p>18 marches de 17 cm, 61 cm par pas, 2,71 m au-dessus de la tête. On améliore encore avec un giron de 28 cm.</p></li>
<li><b>2</b><h3>Voir clair</h3><p>8 % de verre et 4 % d'ouvrant au moins. Ici, seule la salle de bains est à reprendre.</p></li>
<li><b>3</b><h3>Sortir, sans tomber</h3><p>Une fenêtre de secours par chambre, une grille ouvrable, 1,00 m de protection partout. Dans l'épisode 7, on fait entrer l'eau et l'électricité dans ce plan.</p></li>
</ol>'''),
],
sources=[
("Luis Furushio, Graphic Guide to Residential Design, 2024, p. 184 à 188, 201 à 207", None),
("Bhupeshkumar Malviya, 07Sketches, The Essential Guide to Architecture and Interior Designing, 2024, p. 75, 84, 85", None),
("Règle de Blondel (2h + g) : François Blondel, Cours d'architecture enseigné dans l'Académie royale d'architecture, XVIIe siècle ; plage de 60 à 64 cm : usage", None),
("Repère français, garde-corps et barres d'appui : code de la construction et de l'habitation, article R134-59", U1),
("Repère français, escalier commun (17 cm, 28 cm, deux mains courantes) : circulaire du 30 novembre 2007, annexe 6 illustrée, article 6-1", U2),
("Mesures, vitrages et coupe : calculés sur les plans de la série, établis par Core & Nexus", None),
],
liens=[("Épisode 5 : dimensionner et meubler", "/serie-r-plus-2/05-dimensionner-et-meubler/"), ("Concept clé : la ventilation naturelle", "/concepts/ventilation-naturelle/"), ("Concept clé : la course du soleil", "/concepts/course-du-soleil/"), ("Le pôle Architecture", "/poles/architecture/")],
fichiers=[],
rendus={'ep06-escalier': ("L'escalier commun, éclairé par le claustra de terre cuite", "L'escalier, éclairé et ventilé par le claustra."),
        'ep06-balcon': ("Le balcon sud d'un étage, avec son garde-corps et la baie vitrée du séjour", "Le balcon de 1,20 m, avec son garde-corps de 1,00 m.")},
image=dict(figure='figures/ep06-escalier.svg', points=["18 marches de 17 cm", "2 × 17 + 27 = 61 cm", "2,71 m au-dessus de la tête"]),
post=dict(citation="Un escalier sera digne d'éloge s'il est clair, ample et commode à monter, de sorte qu'il invite, pour ainsi dire, les gens à monter.",
          original="The stair-cases will be commendable if they are clear, ample, and commodious to ascend, inviting, as it were, people to go up.",
          auteur="Andrea Palladio", qualite="architecte italien de la Renaissance", source="Les Quatre Livres de l'architecture, 1570, livre I, chapitre 28, traduit d'après la version anglaise d'Isaac Ware, 1738", url_source="https://textbookofarchitecture.com/read/palladio/1/30", traduit=True, langue="anglais (traduction de 1738 du texte italien)",
          texte="📐 *Série · Concevoir un R+2* (épisode 6 sur 16)\n\nPourquoi certains escaliers fatiguent-ils ? Une règle répond : *deux hauteurs + un giron = 60 à 64 cm*.\n\n🪜 chez nous : 2 × 17 + 27 = 61 cm\n🪟 une fenêtre de secours par chambre, et une grille qui s'ouvre de l'intérieur\n⚠️ une fenêtre basse à l'étage : protection à 1,00 m\n\nMesurez une marche chez vous. Combien trouvez-vous ?\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/06-escalier-portes-et-fenetres/"),
en=dict(
titre="Staircase, doors and windows",
question="How do we climb easily, see clearly and get out safely?",
chapo="A staircase is worked out to the centimetre, a door is drawn open, and a window is also a way out. We check all three on our house.",
hero_svg=_hero(dict(f='2r + g', aria="A person climbs a staircase lit by a terracotta screen; two risers and one going make 61 cm", cl='the screen', pas='a comfortable stride', bas='climb, see clearly, get out')),
sections=[
dict(id='marche', toc='The step', titre='It all starts with one step', html='''<div class="col"><p>A step has a height, the <b>riser</b>, and a depth, the <b>going</b>. The foot needs a balance between the two. Blondel's rule, three centuries old, puts it this way: two risers and one going make one stride, or 60 to 64 cm.</p></div>
''' + F('ep06-marche', "A 17 cm riser and a 27 cm going: twice 17 plus 27 makes 61 cm, within the 60 to 64 cm comfort range", "Our step drawn to scale, and its place in the comfort range.") + '''
<div class="calc"><span>Worked example</span><ol>
<li>Storey height: 3.06 m. Target riser: 16 to 18 cm.</li>
<li>Number of risers: 3.06 / 0.17 = <b>18</b>, with nothing left over.</li>
<li>Chosen going: 27 cm. Blondel's rule: 2 × 17 + 27 = <b>61 cm</b>. Good.</li>
<li>Two flights of 9 risers. Each has 8 goings, because the ninth riser lands on a landing: 8 × 0.27 = <b>2.16 m</b>.</li>
<li>Total length: 1.20 half landing + 2.16 + 1.77 upper landing = <b>5.13 m</b>.</li>
</ol></div>
<div class="col"><div class="note"><b>The mistake not to copy:</b> the California code, followed by one of our books, accepts a 19.7 cm riser. It saves two steps per storey, but with our going the stride climbs to 2 × 19.7 + 27 = 66.4 cm. Too steep for a child, an elderly person or a sack of rice.</div>
<p>Our going is at the low end of the advised range, 27 to 30 cm. In France, the <b>shared</b> staircase of a block of flats needs risers of 17 cm at most and goings of 28 cm at least. So we propose 28 cm: the stride becomes 62 cm, and the upper landing loses 8 cm, from 1.77 to 1.69 m.</p></div>'''),
dict(id='coupe', toc='The section', titre='The section tells the truth', html='''<div class="col"><p>On a plan, every staircase looks fine. Only a section shows whether your head clears. It is also where we check the <b>stairwell</b>, the opening left in the floor: here 3.36 × 2.55 m.</p></div>
''' + F('ep06-escalier', "Dimensioned staircase section: 1.20 m half landing, flight of 8 goings, 1.77 m landing, 2.71 m headroom", "One storey, from the hall to the landing. In green, the room above your head.") + T((2,),
 ('Item', 'Rule and origin', 'Ours', 'Verdict'),
 ('Flight width', '0.91 m minimum (Malviya, p. 85)', '1.20 m', OK),
 ('Half landing', 'a landing at the top and bottom (Furushio, p. 202)', '1.20 m', OK),
 ('Headroom', '2.03 to 2.07 m minimum (Furushio, p. 202; Malviya, p. 84)', '2.71 m', OK),
 ('Under the beam at the start', 'same', '2.61 m', OK),
 ('Guard-rail', '1.00 to 1.07 m, gaps under 10 cm (Furushio, pp. 201 and 207; Malviya, p. 84)', '1.00 m to fit', 'planned')) + '''
<div class="calc"><span>Worked example: headroom</span><ol>
<li>Measure from the nose of a step to the concrete of the flight above.</li>
<li>The flight is 15 cm thick. Measured vertically on the slope, that makes 18 cm.</li>
<li>Headroom: 3.06 − 0.17 − 0.18 = <b>2.71 m</b>.</li>
</ol></div>
<div class="col"><ul class="lst">
<li><b>Under the second flight, on the ground floor,</b> the soffit comes down to 1.35 m. We close this corner off and make it a store. Otherwise somebody will bump their head.</li>
<li><b>On the top floor,</b> no flight goes any higher: a guard-rail closes the gap over 1.35 m, next to the arrival.</li>
<li><b>Two handrails,</b> one on each side. The 1.20 m flight still lets two people pass.</li>
</ul></div>
<figure class="fig"><img src="/serie-r-plus-2/plans/A06-coupe-escalier.svg" alt="Section of the house through the staircase, with its three levels and the screen"><figcaption>The same section over all three levels.</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/A06-coupe-escalier.pdf"><b>Section through the staircase (A3 PDF)</b><span>Scale 1/60</span></a></div>'''),
dict(id='claustra', toc='The screen', titre='The terracotta screen: light and air', html='''<div class="col"><p>A <b>claustra</b> is a perforated wall. Ours, in terracotta, covers the south side of the staircase. Behind it, on the upper floors, an opening of 2.30 × 2.41 m stays open to the air, or 5.5 m² (slightly less on the ground floor). Light comes in softened, the south breeze passes through, and the staircase needs no lamp by day.</p>
<ul class="lst">
<li><b>The price:</b> driving rain, dust and insects come in too. It needs a non-slip floor, a slight fall to the outside and access for cleaning.</li>
<li><b>The flaw found on the section:</b> the openings follow the storeys, not the half landing. On that landing, the gap starts at floor level. A 1.00 m guard-rail must close it, because the screen is not one.</li>
</ul></div>
{{rendu:ep06-escalier}}'''),
dict(id='portes', toc='Doors', titre='Doors are drawn open', html='''<div class="col"><p>A door takes up two spaces: its own, and the quarter circle swept by its leaf, the <b>door swing</b>. The clear width is the leaf minus 4 cm of thickness.</p></div>''' + T((1, 2),
 ('Door', 'Leaf', 'Clear width', 'It opens into'),
 ('Hall, from the path', '1.00 m', '0.96 m', 'the hall'),
 ('Flat', '0.95 m', '0.91 m', 'the entrance'),
 ('Bedrooms, wardrobe, wet rooms, kitchen', '0.90 m', '0.86 m', 'the room'),
 ('Laundry', '0.80 m', '0.76 m', 'the laundry'),
 ('Service shaft', '0.75 m', '0.71 m', 'the landing')) + '''
<div class="col"><ul class="lst">
<li><b>Well done:</b> four doors meet in the 1.4 m² lobby, and none of them opens into it. No leaf hits another.</li>
<li><b>To watch:</b> when open, the door of the flat hides 35 cm of the way into bedroom 1. A nuisance on moving day, not in daily life.</li>
<li><b>To settle:</b> the shaft door opens in front of the door of the flat. We keep it locked.</li>
</ul></div>'''),
dict(id='lumiere', toc='Daylight', titre='Enough glass, enough air', html='''<div class="col"><p>Two percentages are enough to start with (Furushio, p. 184): the <b>glazing</b> should be at least 8% of the room's area, and the part that opens at least 4%. A sliding door only opens halfway.</p></div>
<div class="calc"><span>Worked example: the kitchen</span><ol>
<li>The sliding door: 2.40 × 2.40 = 5.76 m². The room: 14.62 m².</li>
<li>Glazing: 5.76 / 14.62 = <b>39%</b>. Opening part, half of it: <b>20%</b>.</li>
</ol></div>''' + T((1, 2, 3),
 ('Room', 'Area', 'Glazing', 'Opening', 'Verdict'),
 ('Living and dining', '25.9 m²', '56%', '28%', OK),
 ('Kitchen', '14.6 m²', '39%', '20%', OK),
 ('Bedroom 1', '14.0 m²', '19%', '19%', OK),
 ('Bedroom 2, ground floor', '13.8 m²', '19%', '19%', OK),
 ('Bedroom 2, upper floors', '13.8 m²', '31%', '16%', OK),
 ('Shower room', '5.1 m²', '14%', '14%', OK),
 ('Laundry', '2.8 m²', '26%', '26%', OK),
 ('Bathroom', '9.2 m²', '7.9%', '7.9%', KOE)) + '''
<div class="col"><p>The bathroom misses the rule by a hair. A 0.90 × 0.90 m window instead of 0.80 × 0.90 m gives 0.81 / 9.15 = <b>8.8%</b>.</p>
<p>In a hot and humid climate we aim for far more air than the minimum, and we keep the glass in the shade: the balcony protects the south, the 0.80 m canopies protect the north. The 56% of the living room has a downside, heat, which we put into figures in episode 13.</p>
<p><b>Louvre windows</b>, with their tilting glass blades, are excellent for air but do not seal well. We keep them for the laundry and the wet rooms, which are not air-conditioned.</p></div>'''),
dict(id='secours', toc='Out through the window', titre='A window to get out, a grille that opens', html='''<div class="col"><p>If a fire starts in the living room, the bedroom window becomes the exit. You must be able to get through it: 0.53 m² clear, at least 0.61 m high and 0.51 m wide, with a <b>sill</b> no higher than 1.12 m (Furushio, p. 185; Malviya, p. 75).</p></div>
''' + F('ep06-secours', "Bedroom 1 window seen from inside: one open casement leaves 0.90 m by 1.45 m, sill at 0.95 m", "The window of bedroom 1. In green, the minimum width and height. Together they make only 0.31 m², so the opening must be larger, at least 0.53 m².") + '''
<div class="col"><ul class="lst">
<li><b>Bedroom 1, and bedroom 2 on the ground floor:</b> a single casement clears 0.90 × 1.45 = 1.31 m², and the sill is at 0.95 m. Good.</li>
<li><b>Bedroom 2, upper floors:</b> the sliding door clears 0.90 × 2.40 = 2.16 m² and leads to the balcony, where you can wait for rescue.</li>
<li><b>The burglar grille:</b> a fixed one cancels this exit. It must <b>open from the inside</b>, with a key hung within reach, always in the same place.</li>
<li><b>Safety glass,</b> which breaks without cutting, goes into doors and near showers, staircases and the floor (Furushio, pp. 186 to 188). Here: every opening that reaches the floor, and the shower room window.</li>
<li><b>Cleaning:</b> every window must stay within reach. The bathroom one is above the WC: we plan a low handle.</li>
</ul></div>'''),
dict(id='chute', toc='Not falling', titre='Not falling: sills and guard-rails', html='''<div class="col"><p>A simple French benchmark helps here. On upper floors, if the sill is lower than 0.90 m, a rail and a guard up to 1.00 m above the floor are needed. A balcony needs a guard-rail at least 1.00 m high (French building code, article R134-59).</p></div>
''' + F('ep06-garde-corps', "Four cases of protection against falls: bedroom, kitchen on the upper floors, balcony, half landing", "Four places where someone could fall. Two of them need an addition.") + '''
<div class="col"><p>The north sliding door of the kitchen goes down to the floor, and there is no balcony on that side. On the ground floor it opens onto the yard. On the upper floors we <b>propose</b> a 1.00 m guard-rail fixed outside. It cuts the view a little, but the door can stay open with children in the room.</p></div>
{{rendu:ep06-balcon}}'''),
dict(id='retenir', toc='Key points', titre='Key points', html='''<ol class="steps">
<li><b>1</b><h3>Climb</h3><p>18 risers of 17 cm, 61 cm per stride, 2.71 m of headroom. A 28 cm going would make it better still.</p></li>
<li><b>2</b><h3>See clearly</h3><p>At least 8% glass and 4% opening. Here, only the bathroom needs another look.</p></li>
<li><b>3</b><h3>Get out without falling</h3><p>One escape window per bedroom, a grille that opens, 1.00 m of protection everywhere. In episode 7, water and electricity enter this plan.</p></li>
</ol>'''),
],
sources=[
("Luis Furushio, Graphic Guide to Residential Design, 2024, pp. 184 to 188, 201 to 207", None),
("Bhupeshkumar Malviya, 07Sketches, The Essential Guide to Architecture and Interior Designing, 2024, pp. 75, 84, 85", None),
("Blondel's rule (2r + g): François Blondel, Cours d'architecture enseigné dans l'Académie royale d'architecture, 17th century; 60 to 64 cm range: common practice", None),
("French benchmark, guard-rails: Code de la construction et de l'habitation, article R134-59", U1),
("French benchmark, shared staircase (17 cm, 28 cm, two handrails): circulaire du 30 novembre 2007, annexe 6, article 6-1", U2),
("Dimensions, glazing and section: calculated on the drawings of the series, made by Core & Nexus", None),
],
liens=[("Episode 5: sizing and furnishing", "/serie-r-plus-2/05-dimensionner-et-meubler/"), ("Key concept: natural ventilation", "/concepts/ventilation-naturelle/"), ("Key concept: the path of the sun", "/concepts/course-du-soleil/"), ("The Architecture division", "/poles/architecture/")],
rendus={'ep06-escalier': ("The shared staircase, lit by the terracotta screen", "The staircase, lit and ventilated by the screen."),
        'ep06-balcon': ("The south balcony of an upper floor, with its guard-rail and the living room sliding door", "The 1.20 m balcony, with its 1.00 m guard-rail.")},
),
)
