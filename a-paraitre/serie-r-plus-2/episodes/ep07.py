# -*- coding: utf-8 -*-
def FIG(n, alt, leg): return f'<figure class="fig"><img src="/serie-r-plus-2/figures/{n}.svg" alt="{alt}"><figcaption>{leg}</figcaption></figure>'
def TBL(tete, lignes): return '<div class="tbl"><table><tr>' + ''.join(f'<th>{t}</th>' for t in tete) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in l) + '</tr>' for l in lignes) + '</table></div>'
def HERO(alt, t): return f'''<svg viewBox="0 0 480 360" role="img" aria-label="{alt}"><defs><marker id="e7a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<path class="ln thick" d="M20 268H460"/><rect x="150" y="70" width="180" height="198" class="ln" fill="#fff"/><path class="ln" d="M150 136H330M150 202H330"/>
<rect x="286" y="70" width="28" height="198" class="bx"/><path class="lc thick" d="M300 300V84"/><path class="lc" d="M300 116H230M300 182H230M300 248H230"/>
<path class="ln thick dash" d="M176 46V300H112" marker-end="url(#e7a)"/>
<rect x="30" y="282" width="80" height="50" class="bx"/><text x="70" y="313" class="lb s" text-anchor="middle">{t[0]}</text>
<rect x="352" y="282" width="90" height="50" class="bx"/><text x="397" y="313" class="lb s" text-anchor="middle">{t[1]}</text><path class="lc thick" d="M352 306H300V290"/>
<rect x="32" y="214" width="66" height="54" class="fy"/><text x="65" y="204" class="lb s" text-anchor="middle">{t[2]}</text>
<text x="338" y="110" class="sk c">{t[3]}</text><text x="100" y="40" class="sk">{t[4]}</text></svg>'''
T1, D1 = '/serie-r-plus-2/plans/A01-plan-de-masse', '/serie-r-plus-2/plans/A09-toit'
EP = dict(
num=7, slug='07-reseaux-dans-le-plan', pole=7,
titre="Les réseaux dans le plan",
question="Où placer la fosse, la bâche, le groupe et les gaines ?",
chapo="Un tuyau oublié finit toujours par traverser une chambre ou percer une poutre. On donne donc sa place à chaque réseau dès la première version du plan, dehors puis dedans.",
hero_svg=HERO("Une maison de trois niveaux avec une gaine verticale, une bâche à eau, une fosse et un groupe électrogène autour", ('fosse', 'bâche', 'groupe', 'la gaine', 'la chute')),
sections=[
dict(id='avant', toc='Avant les murs', titre='Une place pour chacun, avant les murs', html='''<div class="col"><p>Un <b>réseau</b>, c'est tout ce qui entre, circule et ressort : l'eau, le courant, les eaux usées, la pluie, l'air. Chacun a besoin d'une place, d'un chemin et d'un accès pour l'entretien. Le calcul viendra plus tard (épisodes 12 à 14). Mais la place se réserve maintenant, sur le même plan que les pièces de l'épisode 4.</p></div>''' + TBL(('Réseau', 'Sa place chez nous', "Ce qu'on évite", 'Origine'), (
 ('<b>Arrivée électrique</b>', "Par l'allée est, compteurs dans le hall, montée dans la gaine commune", "Un câble sous le stationnement", 'Méthode du projet'),
 ('<b>Tableau du logement</b>', "Dans l'entrée, sur la cloison, à un pas de la gaine", "Une pièce d'eau, un placard encombré", 'Méthode du projet'),
 ('<b>Groupe électrogène</b>', "Local au fond de la cour, deux grilles séparées, échappement dehors", "Une fenêtre de chambre, un local fermé", 'Méthode du projet'),
 ('<b>Bâche et surpresseur</b>', "Bâche enterrée devant, pompe au pied de la gaine", "Le voisinage de la fosse", 'Méthode du projet'),
 ('<b>Fosse</b>', "Cour nord, regards visibles", "Une pièce de vie au-dessus, un camion trop loin", 'Méthode du projet'),
 ('<b>Infiltration</b>', "Fond de la cour", "Moins de 5 m des fondations, 3 m des limites, 35 m d'un puits", 'DTU 64.1'),
 ('<b>Chauffe-eau</b>', "Buanderie, à côté de la salle de bains", "Un long tuyau d'eau chaude", 'Usage'),
 ('<b>Unités extérieures de clim</b>', "Sur le toit, près de la façade sud", "Un balcon étroit, une fenêtre de chambre", 'Plan A09'),
 ('<b>Gaines et chutes</b>', "Superposées du bas jusqu'au toit", "Un décalage entre deux étages", 'Usage')))),
dict(id='terrain', toc='Le terrain', titre='Dehors : devant, derrière, sur les côtés', html=FIG('ep07-terrain', "Plan du terrain avec la bâche devant, la fosse et l'infiltration derrière, le groupe au fond, et un tuyau de pluie vers la rue de chaque côté de la maison", "L'eau propre arrive devant. L'eau sale repart derrière. La fosse et la bâche ne se touchent jamais.") + '''<div class="col"><ul class="lst">
<li><b>Devant, l'eau propre.</b> La bâche (une réserve d'eau enterrée) est à deux pas de la rue et de la gaine. La conduite vers la pompe est courte.</li>
<li><b>Derrière, l'eau sale.</b> La fosse est à près de 13 m de la bâche. L'infiltration est encore plus loin.</li>
<li><b>Au fond à droite, le bruit.</b> Le groupe a son local. Une grille laisse entrer l'air neuf, une autre rejette l'air chaud. Elles sont sur deux faces différentes, sinon le moteur respire sa propre chaleur. Les fumées sortent par un tuyau, dehors et en hauteur.</li>
<li><b>La pluie part vers la rue.</b> Deux descentes au nord, un tuyau enterré de chaque côté de la maison, puis le caniveau. Elle ne va jamais dans la fosse, et elle reste loin de l'infiltration, qui a besoin d'un sol capable de boire. Il faut l'accord de la mairie.</li>
</ul></div>{{rendu:ep07-aerienne}}{{rendu:ep07-reseaux}}'''),
dict(id='fosse', toc='Le piège de la fosse', titre='La fosse décide de la taille de la cour', html='''<div class="col"><p>Une <b>fosse toutes eaux</b> reçoit toutes les eaux usées et retient les boues. L'eau qui en sort est encore sale. Le sol termine le travail dans la zone d'<b>infiltration</b>. C'est elle qui prend de la place.</p></div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>Distance aux fondations : 5 m. Distance à la limite du terrain : 3 m.</li>
<li>Largeur de notre bande : 2,75 m.</li>
<li>Profondeur de cour nécessaire : 5 + 2,75 + 3 = <b>10,75 m</b>.</li>
<li>Notre cour mesure 25 − 6 − 8,25 = <b>10,75 m</b>. Elle suffit, sans un centimètre de marge.</li>
</ol></div>
<div class="col"><p>C'est le piège des petits terrains, vu à l'épisode 2. Si la cour est trop courte, on réduit la maison, on trouve un égout, ou on passe à une cuve étanche que l'on fait vider. Mais on le décide avant de dessiner les pièces.</p>
<ul class="lst"><li><b>Le puits du voisin compte aussi.</b> Les 35 m dépassent largement notre terrain. On relève les puits alentour avant de choisir.</li>
<li><b>Le camion de vidange ne passe pas.</b> Il reste 2,28 m de chaque côté de la maison. Il se gare donc dans la rue et tire environ 19 m de tuyau par le côté ouest. Ce passage reste libre.</li></ul></div>'''),
dict(id='logement', toc='Dans le logement', titre="Dedans : deux pôles d'eau et une gaine", html=FIG('ep07-logement', "Plan d'un logement : pôle d'eau à l'ouest, pôle d'eau à l'est, gaine commune près de l'escalier, tuyaux bleus et bruns", "En bleu, l'eau qui arrive par la gaine commune. En brun, les eaux usées, qui tombent au plus court.") + '''<div class="col"><ul class="lst">
<li><b>Le pôle ouest</b> réunit la salle de bains et la buanderie. <b>Le pôle est</b> est la salle d'eau de la chambre 1.</li>
<li><b>La salle de bains et la salle d'eau ont chacune leur chute</b>, le tuyau vertical des eaux usées. Les trois logements sont identiques : les chutes restent droites sur trois niveaux.</li>
<li><b>La buanderie a la sienne</b>, contre le mur ouest. Le lave-linge se vide d'un coup, à deux pas de sa chute, et aucun tuyau ne traverse la salle de bains. <b>Le prix :</b> un tuyau enterré de plus le long de la maison, et une sortie d'air de plus au toit.</li>
<li><b>L'évier a sa petite chute</b> dans l'angle nord de la cuisine. Entre l'évier et la salle de bains, la grande baie descend jusqu'au sol : un tuyau ne peut pas passer là.</li>
<li><b>La gaine commune de 2,2 m²</b> s'ouvre sur le palier. L'eau monte d'un côté, le courant de l'autre, avec une séparation. On lit et on répare sans entrer chez les gens.</li>
</ul></div>''' + FIG('ep07-coupe-gaines', "Coupe de la maison : les quatre chutes montent droit du sol au toit, la gaine commune est près de la salle d'eau", 'Les pièces d’eau sont empilées. Un tuyau droit se bouche moins et fait moins de bruit. Tout à gauche, la chute de la buanderie.')),
dict(id='pente', toc='La pente', titre="Un tuyau d'eaux usées descend toujours", html='''<div class="col"><p>L'eau usée ne remonte pas toute seule. Il lui faut une pente de 2 % : 2 cm par mètre (DTU 64.1, entre la maison et la fosse). Sur une longue distance, cela finit par compter.</p></div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>Le collecteur (le tuyau enterré qui réunit les chutes) longe la façade nord sur 10,8 m, puis rejoint la fosse en 2,0 m : 10,8 + 2,0 = <b>12,8 m</b>.</li>
<li>Descente : 12,8 × 0,02 = 0,256 m, soit <b>26 cm</b>.</li>
<li>Au départ, il passe sous la longrine, la poutre enterrée du bord, à environ 45 cm sous le sol. Il arrive donc vers 45 + 26 = <b>71 cm</b> sous le sol.</li>
</ol></div>
<div class="col"><p>La branche de la buanderie, côté ouest, fait environ 12 m jusqu'à la fosse. Elle est plus courte, donc elle descend moins : c'est le côté est qui décide.</p>
<p>La fosse se place à cette profondeur, pas à celle qui nous arrange. Elle est un peu plus enterrée, avec une rehausse pour que son couvercle reste visible.</p></div>'''),
dict(id='plafond', toc='Le plafond', titre='Le plafond se décide avec les tuyaux', html='''<div class="col"><p>Sous la dalle, on a 2,81 m. Sous les poutres, 2,61 m. L'eau et le courant longent la poutre du milieu, dans un <b>coffre</b> étroit. Pour aller de l'autre côté, ils passent dessous, pas à travers.</p></div>''' + FIG('ep07-plafond', "Coupe du plafond : la poutre descend à 2,61 m, le coffre qui passe dessous laisse 2,50 m", "Le coffre descend à 2,50 m, sur une bande d'un peu plus d'un mètre. Le reste du séjour garde 2,81 m.") + '''<div class="col"><ul class="lst">
<li><b>L'avantage :</b> aucune poutre percée, et un coffre qui s'ouvre pour réparer. <b>L'inconvénient :</b> on le voit. On le dessine donc comme un élément du décor, avec l'éclairage.</li>
<li><b>Faux plafond</b> dans les pièces d'eau seulement : il cache les tuyaux du logement du dessus.</li>
<li><b>Les réservations</b>, ces trous laissés exprès dans le béton, se dessinent avant le coffrage. Une chute passe entre deux poutrelles du plancher. Un fourreau traverse la longrine ou passe dessous.</li>
<li><b>Une poutre ne se perce jamais au chantier.</b> Si un passage est inévitable, l'ingénieur le calcule avant (épisode 9).</li>
</ul></div>
<div class="img"><span>L'image à retenir</span><p>Monter la maquette avec les tuyaux avant de figer les plafonds. Une gaine trop basse se corrige en une minute à l'écran, et en une semaine sur le chantier.</p></div>'''),
dict(id='defauts', toc='Ce qui va moins bien', titre="Ce qui va moins bien, et ce qu'on en fait", html=TBL(('Constat', 'Conséquence', 'Notre réponse'), (
 ("La salle d'eau de la chambre 1 est à environ 7 m de tuyau de la gaine, et la salle de bains à 14 m", "Plus de tubes, et de l'eau à purger dans les tuyaux", "Un robinet d'arrêt par pôle, et des tuyaux qui suivent le chemin le plus court"),
 ("Le chauffe-eau est à l'ouest, la douche de la chambre 1 à l'est", "Près de 20 m avant l'eau chaude", "Tuyau isolé, ou un petit chauffe-eau de plus dans la salle d'eau (épisode 12)"),
 ("Le groupe est au fond de la cour, à 7 m de la fenêtre de la chambre 1", "Environ 20 m de câble, et un bruit encore audible", "Grilles et échappement tournés vers le fond, câble dans un fourreau (épisode 14)"),
 ("L'infiltration passe à 1 m du local du groupe", "Aucune place pour l'agrandir de ce côté", "Groupe sur une simple dalle, et étude de sol sur toute la cour"),
 ("La pluie part vers la rue", "Il faut l'accord de la mairie, et un caniveau plus bas que notre tuyau", "On relève le fond du caniveau avant de fixer le niveau du sol fini (calcul à l'épisode 12)"),
 ("La pompe est contre le mur du séjour du rez-de-chaussée", "Un ronronnement le soir", "Plots souples, tuyaux à raccords souples, porte de gaine pleine")))),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>La place d'abord</h3><p>Neuf réseaux, neuf places, dès le premier plan. Le calcul vient après.</p></li>
<li><b>2</b><h3>La cour se compte</h3><p>5 + 2,75 + 3 = 10,75 m : l'infiltration fixe la profondeur de la cour.</p></li>
<li><b>3</b><h3>Empiler, puis contourner</h3><p>Des pièces d'eau superposées, et des tuyaux sous les poutres plutôt qu'à travers.</p></li>
</ol><div class="col"><p>Le plan a maintenant ses pièces et ses réseaux. À l'épisode 8, on le fait tenir debout.</p></div>'''),
],
sources=[
 ("Maison « Le Claustra », dossier de plans A3 : évacuations et réseaux extérieurs (planches PL-02 et PL-03)", None),
 ("Exposé du NF DTU 64.1, assainissement autonome : distances, volume de la fosse, pente, ventilation", "https://reseau-eau.educagri.fr/files/fichierRessource1_NF-DTU-64.1.pdf"),
 ("Office international de l'eau, fiche sur les fosses septiques : accès, ventilation, eaux de pluie exclues", "https://www.oieau.fr/ReFEA/fiches/FossesSeptiques/FSconstruction6.pdf"),
 ("Alexandra Lange, Inside Louis Kahn, 2016 : citation de Louis I. Kahn, World Architecture, 1964", "https://www.alexandralange.net/articles/463/inside-louis-kahn"),
],
liens=[("Épisode 2 : les règles et le permis", "/serie-r-plus-2/02-regles-et-permis-de-construire/"), ("Épisode 12 : plomberie et assainissement", "/serie-r-plus-2/12-plomberie-et-assainissement/"), ("Concept clé : le BIM", "/concepts/bim/")],
fichiers=[],
rendus={'ep07-aerienne': ("La maison et sa cour vues du ciel, avec le local du groupe, les regards de la fosse et la pelouse", "Vue du ciel, depuis le nord-est. Presque tout est caché sous la pelouse : d'où l'intérêt d'un plan à jour."),
        'ep07-reseaux': ("Le même terrain avec la terre retirée au-dessus des réseaux : bâche bleue devant, fosse verte et tuyaux d'infiltration derrière, maison coupée au rez-de-chaussée", "Le même terrain, la terre en moins. En bleu, la bâche, côté rue. En vert, la fosse. À côté, les tuyaux de l'infiltration, dans leur lit de gravier. Les tuyaux de pluie ne sont pas montrés.")},
image=dict(figure='figures/ep07-terrain.svg', points=["Eau propre devant, sale derrière", "Cour : 5 + 2,75 + 3 = 10,75 m", "26 cm de pente jusqu'à la fosse"]),
post=dict(citation="Je n'aime pas les gaines, je n'aime pas les tuyaux. Je les déteste vraiment, mais c'est parce que je les déteste si fort que je sens qu'il faut leur donner leur place.", original="I do not like ducts, I do not like pipes. I hate them really thoroughly, but because I hate them so thoroughly, I feel that they have to be given their place.", auteur="Louis I. Kahn", qualite="architecte américain", source="World Architecture, 1964, cité par Alexandra Lange, Inside Louis Kahn, 2016", url_source="https://www.alexandralange.net/articles/463/inside-louis-kahn", traduit=True, langue="anglais",
 texte="📐 *Série · Concevoir un R+2* (épisode 7 sur 16)\n\n*Les réseaux ont leur place dès le premier plan.*\n\n💧 Eau propre devant, eau sale derrière\n🚛 Le camion de vidange passe-t-il ? Chez nous, non : 19 m de tuyau\n📏 La fosse fixe la cour : 5 + 2,75 + 3 = 10,75 m\n🔩 Les tuyaux passent sous les poutres, jamais à travers\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/07-reseaux-dans-le-plan/"),
en=dict(
titre="Services in the plan",
question="Where do the septic tank, water tank, generator and shafts go?",
chapo="A forgotten pipe always ends up crossing a bedroom or cutting through a beam. So every service gets its place in the very first version of the plan, outside first, then inside.",
hero_svg=HERO("A three-storey house with a vertical shaft, and a water tank, a septic tank and a generator around it", ('septic', 'tank', 'genset', 'the shaft', 'the stack')),
sections=[
dict(id='avant', toc='Before the walls', titre='A place for each one, before the walls', html='''<div class="col"><p><b>Services</b> are everything that enters, circulates and leaves: water, power, waste water, rain, air. Each one needs a place, a route and access for maintenance. The calculations come later (episodes 12 to 14). But the space is reserved now, on the same plan as the rooms of episode 4.</p></div>''' + TBL(('Service', 'Its place in our house', 'What we avoid', 'Origin'), (
 ('<b>Power supply</b>', 'Along the east path, meters in the hall, rising in the shared shaft', 'A cable under the parking area', 'Project method'),
 ('<b>Fuse board of the flat</b>', 'In the entrance, on the partition, one step from the shaft', 'A wet room, a full cupboard', 'Project method'),
 ('<b>Generator</b>', 'Shed at the back of the yard, two separate grilles, exhaust outside', 'A bedroom window, a closed room', 'Project method'),
 ('<b>Water tank and booster pump</b>', 'Buried tank at the front, pump at the foot of the shaft', 'Being close to the septic tank', 'Project method'),
 ('<b>Septic tank</b>', 'North yard, visible covers', 'A living space above it, a truck too far away', 'Project method'),
 ('<b>Soakaway bed</b>', 'Back of the yard', 'Less than 5 m from foundations, 3 m from boundaries, 35 m from a well', 'DTU 64.1'),
 ('<b>Water heater</b>', 'Laundry, next to the bathroom', 'A long hot water pipe', 'Common practice'),
 ('<b>Outdoor AC units</b>', 'On the roof, near the south front', 'A narrow balcony, a bedroom window', 'Drawing A09'),
 ('<b>Shafts and stacks</b>', 'In line from the ground to the roof', 'An offset between two floors', 'Common practice')))),
dict(id='terrain', toc='The plot', titre='Outside: front, back and sides', html=FIG('ep07-terrain', 'Site plan with the water tank at the front, the septic tank and soakaway bed at the back, the generator in the corner, and a rain pipe to the street along each side of the house', 'Clean water arrives at the front. Dirty water leaves at the back. The two tanks never meet.') + '''<div class="col"><ul class="lst">
<li><b>At the front, clean water.</b> The buried water tank is close to the street and to the shaft. The pipe to the pump is short.</li>
<li><b>At the back, dirty water.</b> The septic tank is almost 13 m from the water tank. The soakaway bed is further still.</li>
<li><b>In the far corner, noise.</b> The generator has its own shed. One grille lets fresh air in, another throws hot air out. They sit on two different faces, otherwise the engine breathes its own heat. The fumes leave through a pipe, outside and high up.</li>
<li><b>Rain goes to the street.</b> Two downpipes on the north side, a buried pipe along each side of the house, then the street gutter. It never enters the septic tank, and it stays away from the soakaway bed, which needs ground that can still drink. The town hall must agree.</li>
</ul></div>{{rendu:ep07-aerienne}}{{rendu:ep07-reseaux}}'''),
dict(id='fosse', toc='The septic trap', titre='The septic system sets the size of the yard', html='''<div class="col"><p>A <b>septic tank</b> receives all the waste water and holds back the sludge. The water that leaves it is still dirty. The soil finishes the job in the <b>soakaway bed</b>. That is what takes up the space.</p></div>
<div class="calc"><span>Worked example</span><ol>
<li>Distance to the foundations: 5 m. Distance to the boundary: 3 m.</li>
<li>Width of our bed: 2.75 m.</li>
<li>Yard depth needed: 5 + 2.75 + 3 = <b>10.75 m</b>.</li>
<li>Our yard measures 25 − 6 − 8.25 = <b>10.75 m</b>. It is enough, without a centimetre to spare.</li>
</ol></div>
<div class="col"><p>This is the small-plot trap of episode 2. If the yard is too short, we make the house smaller, find a sewer, or use a sealed tank that is emptied regularly. But we decide this before drawing the rooms.</p>
<ul class="lst"><li><b>The neighbour's well counts too.</b> The 35 m reach far beyond our plot. We locate the wells around us before choosing.</li>
<li><b>The emptying truck cannot get through.</b> There is 2.28 m on each side of the house. It parks in the street and pulls about 19 m of hose along the west side. That passage stays clear.</li></ul></div>'''),
dict(id='logement', toc='Inside the flat', titre='Inside: two wet cores and one shaft', html=FIG('ep07-logement', 'Plan of a flat: wet core in the west, wet core in the east, shared shaft near the staircase, blue and brown pipes', 'In blue, water arriving from the shared shaft. In brown, waste water, which drops by the shortest way.') + '''<div class="col"><ul class="lst">
<li><b>The west core</b> groups the bathroom and the laundry. <b>The east core</b> is the shower room of bedroom 1.</li>
<li><b>The bathroom and the shower room each have their own stack</b>, the vertical waste pipe. The three flats are identical, so the stacks stay straight over three levels.</li>
<li><b>The laundry has its own too</b>, against the west wall. The washing machine empties all at once, right next to its stack, and no pipe crosses the bathroom. <b>The price:</b> one more buried pipe along the house, and one more air outlet on the roof.</li>
<li><b>The sink has its own small stack</b> in the north corner of the kitchen. Between the sink and the bathroom, the large window goes down to the floor: no pipe can pass there.</li>
<li><b>The 2.2 m² shared shaft</b> opens onto the landing. Water rises on one side, power on the other, with a divider. Meters are read and repairs made without entering anyone's home.</li>
</ul></div>''' + FIG('ep07-coupe-gaines', 'Section of the house: four stacks rise straight from the ground to the roof, and the shared shaft is near the shower room', 'The wet rooms are stacked. A straight pipe blocks less often and makes less noise. On the far left, the laundry stack.')),
dict(id='pente', toc='The fall', titre='A waste pipe always goes down', html='''<div class="col"><p>Waste water does not climb by itself. It needs a 2% fall: 2 cm per metre (DTU 64.1, between house and tank). Over a long distance, it adds up.</p></div>
<div class="calc"><span>Worked example</span><ol>
<li>The collector (the buried pipe that joins the stacks) follows the north front for 10.8 m, then reaches the tank in 2.0 m: 10.8 + 2.0 = <b>12.8 m</b>.</li>
<li>Drop: 12.8 × 0.02 = 0.256 m, or <b>26 cm</b>.</li>
<li>At the start it passes under the ground beam, about 45 cm below ground. So it arrives about 45 + 26 = <b>71 cm</b> below ground.</li>
</ol></div>
<div class="col"><p>The laundry branch, on the west side, runs about 12 m to the tank. It is shorter, so it drops less: the east side decides.</p>
<p>The septic tank sits at that depth, not at the depth we would like. It is buried a little deeper, with a riser so that its cover stays visible.</p></div>'''),
dict(id='plafond', toc='The ceiling', titre='The ceiling is decided with the pipes', html='''<div class="col"><p>Under the slab we have 2.81 m. Under the beams, 2.61 m. Water and power follow the middle beam inside a narrow <b>service box</b>. To reach the other side, they pass under the beam, not through it.</p></div>''' + FIG('ep07-plafond', 'Ceiling section: the beam comes down to 2.61 m, and the box passing under it leaves 2.50 m', 'The box comes down to 2.50 m over a strip just over one metre wide. The rest of the living room keeps 2.81 m.') + '''<div class="col"><ul class="lst">
<li><b>The advantage:</b> no beam is cut, and the box opens for repairs. <b>The drawback:</b> it can be seen. So we design it as part of the decor, with the lighting.</li>
<li><b>False ceilings</b> in the wet rooms only: they hide the pipes of the flat above.</li>
<li><b>Openings</b> left on purpose in the concrete are drawn before the formwork is built. A stack passes between two floor joists. A sleeve goes through the ground beam, or the pipe passes under it.</li>
<li><b>A beam is never drilled on site.</b> If a passage cannot be avoided, the engineer calculates it first (episode 9).</li>
</ul></div>
<div class="img"><span>The image to remember</span><p>Build the 3D model with the pipes before fixing the ceilings. A duct that hangs too low takes a minute to move on screen, and a week on site.</p></div>'''),
dict(id='defauts', toc='What works less well', titre='What works less well, and what we do about it', html=TBL(('Finding', 'Consequence', 'Our answer'), (
 ('The shower room of bedroom 1 is about 7 m of pipe from the shaft, and the bathroom 14 m', 'More pipe, and more water to run off', 'One stop valve per core, and pipes that follow the shortest way'),
 ('The water heater is in the west, the shower of bedroom 1 in the east', 'Almost 20 m before hot water arrives', 'Insulated pipe, or a second small heater in the shower room (episode 12)'),
 ('The generator is at the back of the yard, 7 m from the window of bedroom 1', 'About 20 m of cable, and noise that can still be heard', 'Grilles and exhaust facing the back, cable in a duct (episode 14)'),
 ('The soakaway bed passes 1 m from the generator shed', 'No room to extend it on that side', 'Generator on a plain slab, and a soil test over the whole yard'),
 ('Rain goes to the street', 'The town hall must agree, and the street gutter must be lower than our pipe', 'We survey the bottom of the gutter before setting the finished floor level (calculated in episode 12)'),
 ('The pump stands against the living room wall on the ground floor', 'A hum in the evening', 'Soft mounts, flexible pipe connections, solid shaft door')))),
dict(id='retenir', toc='Key points', titre='Key points', html='''<ol class="steps">
<li><b>1</b><h3>Space first</h3><p>Nine services, nine places, from the first plan. Calculations come later.</p></li>
<li><b>2</b><h3>The yard is counted</h3><p>5 + 2.75 + 3 = 10.75 m: the soakaway bed sets the depth of the yard.</p></li>
<li><b>3</b><h3>Stack, then go round</h3><p>Wet rooms in line, and pipes under the beams rather than through them.</p></li>
</ol><div class="col"><p>The plan now has its rooms and its services. In episode 8, we make it stand up.</p></div>'''),
],
sources=[
 ("Le Claustra house, A3 drawing set: drainage and outdoor services (sheets PL-02 and PL-03, in French)", None),
 ("Exposé du NF DTU 64.1, assainissement autonome (presentation of the French code of practice): distances, tank volume, fall, ventilation", "https://reseau-eau.educagri.fr/files/fichierRessource1_NF-DTU-64.1.pdf"),
 ("Office international de l'eau, septic tank sheet: access, ventilation, no rainwater", "https://www.oieau.fr/ReFEA/fiches/FossesSeptiques/FSconstruction6.pdf"),
 ("Alexandra Lange, Inside Louis Kahn, 2016: quotation from Louis I. Kahn, World Architecture, 1964", "https://www.alexandralange.net/articles/463/inside-louis-kahn"),
],
liens=[("Episode 2: rules and building permit", "/serie-r-plus-2/02-regles-et-permis-de-construire/"), ("Episode 12: plumbing and drainage", "/serie-r-plus-2/12-plomberie-et-assainissement/"), ("Key concept: BIM", "/concepts/bim/")],
rendus={'ep07-aerienne': ("The house and its yard seen from the sky, with the generator shed, the septic tank covers and the lawn", "Seen from the sky, from the north-east. Almost everything is hidden under the lawn, which is why an up-to-date plan matters."),
        'ep07-reseaux': ("The same plot with the soil removed above the services: blue water tank at the front, green septic tank and soakaway pipes at the back, house cut at ground floor level", "The same plot without the soil. In blue, the water tank, on the street side. In green, the septic tank. Next to it, the soakaway pipes in their gravel bed. The rain pipes are not shown.")},
))
