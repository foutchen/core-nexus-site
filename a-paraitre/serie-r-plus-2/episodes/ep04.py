# -*- coding: utf-8 -*-
def _hero(T):
    """des bulles au plan : à gauche les bulles, à droite le plan qui en sort"""
    s = [f'<svg viewBox="0 0 480 360" role="img" aria-label="{T["aria"]}"><defs><marker id="ah4" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>']
    s.append('<path class="ln" d="M92 110V134M90 222V242M122 274L156 264"/>')
    for x, y, r, c, t in ((92, 66, 44, 'wbg', T['cui']), (92, 178, 46, 'fy', T['sej']), (86, 282, 40, 'fw', T['nuit']), (188, 254, 34, 'wbg', T['eau'])):
        s.append(f'<circle cx="{x}" cy="{y}" r="{r}" class="{c}" stroke="#111418" stroke-width="2.4"/><text x="{x}" y="{y+5}" class="sk sm" text-anchor="middle" style="fill:#111418">{t}</text>')
    s.append('<path class="ln thick" d="M196 178H248" marker-end="url(#ah4)"/>')
    k, ox, oy = 12.8, 272, 229; X = lambda x: ox+x*k; Y = lambda y: oy-y*k
    for x0, y0, x1, y1, c in ((0, 0, 3.8, 4, 'fw'), (3.8, 0, 11.4, 4, 'fy'), (3.8, 4, 7.6, 8, 'wbg'), (7.6, 4, 11.4, 8, 'fw'), (0, 4, 3.8, 8, 'wbg'), (11.4, 5.3, 15.2, 8, 'wbg'), (11.4, 0, 15.2, 5.3, 'wbg')):
        s.append(f'<rect x="{X(x0):.0f}" y="{Y(y1):.0f}" width="{(x1-x0)*k:.0f}" height="{(y1-y0)*k:.0f}" class="{c}"/>')
    s.append(f'<path class="ln" d="M{X(0):.0f} {Y(0):.0f}H{X(15.2):.0f}V{Y(8):.0f}H{X(0):.0f}ZM{X(3.8):.0f} {Y(0):.0f}V{Y(3.0):.0f}M{X(3.8):.0f} {Y(4.0):.0f}V{Y(8):.0f}M{X(7.6):.0f} {Y(4):.0f}V{Y(8):.0f}M{X(0):.0f} {Y(4):.0f}H{X(2.6):.0f}M{X(7.6):.0f} {Y(4):.0f}H{X(9.8):.0f}M{X(10.9):.0f} {Y(4):.0f}H{X(11.4):.0f}M{X(11.4):.0f} {Y(0):.0f}V{Y(2.7):.0f}M{X(11.4):.0f} {Y(3.9):.0f}V{Y(8):.0f}M{X(11.4):.0f} {Y(5.3):.0f}H{X(15.2):.0f}"/>')
    for a in (0, 3.8, 7.6, 11.4, 15.2):
        for b in (0, 4, 8): s.append(f'<rect x="{X(a)-4:.0f}" y="{Y(b)-4:.0f}" width="8" height="8" fill="#111418"/>')
    for i in range(7): s.append(f'<path class="ln thin" d="M{X(12.4):.0f} {Y(1+i*.4):.0f}H{X(15.2):.0f}"/>')
    s.append(f'<text x="120" y="345" class="sk" text-anchor="middle">{T["g"]}</text><text x="368" y="272" class="sk" text-anchor="middle">{T["d"]}</text></svg>')
    return ''.join(s)
F = lambda f, alt, cap: f'<figure class="fig"><img src="/serie-r-plus-2/figures/{f}.svg" alt="{alt}"><figcaption>{cap}</figcaption></figure>'

EP = dict(
num=4, slug='04-organiser-les-pieces', pole=7,
titre="Organiser les pièces",
question="Comment passe-t-on d'une liste de pièces à un plan ?",
chapo="On ne commence pas par les murs. On dessine des bulles, on les pose sur le terrain, on compare deux plans, puis on choisit en sachant ce que l'on perd.",
hero_svg=_hero(dict(aria="À gauche, des bulles reliées : cuisine, séjour, nuit, eau. À droite, le plan de logement qui en sort, avec ses poteaux", cui='cuisine', sej='séjour', nuit='nuit', eau='eau', g='des bulles', d='au plan')),
sections=[
dict(id='etapes', toc='Cinq étapes', titre='Cinq étapes, toujours dans le même ordre', html='''<div class="col">
<p>La liste est courte : un séjour avec repas, une cuisine, deux chambres, de quoi se laver et laver le linge. Trois logements identiques, un par niveau. Il faut maintenant leur trouver une place.</p>
<ol class="meth">
<li><b>Les bulles</b><p>Un rond par pièce, un trait quand on passe souvent de l'une à l'autre. Pas encore de mètres.</p></li>
<li><b>Les bulles sur le terrain</b><p>On tourne le dessin selon la rue, le soleil et le vent de l'épisode 3.</p></li>
<li><b>Le plan au trait</b><p>Les ronds deviennent des rectangles, à l'échelle.</p></li>
<li><b>Les murs et les poteaux</b><p>On donne leur vraie épaisseur aux murs, et on pose la structure.</p></li>
<li><b>Les meubles</b><p>Lit, table, évier, à l'échelle. C'est l'examen de passage (épisode 5).</p></li>
</ol>
<p>Cet ordre vient de Furushio (p. 4 à 9). Son avantage : une bulle se déplace en dix secondes, un mur dessiné beaucoup moins vite. Son inconvénient : il faut résister à l'envie de dessiner tout de suite une belle façade.</p>
<div class="note"><b>Nos hypothèses :</b> une famille de quatre personnes par logement, qui cuisine chaque jour, reçoit souvent et lave son linge à la machine.</div>
</div>'''),
dict(id='bulles', toc='Les bulles', titre='Trois zones, du public au privé', html='''<div class="col"><p>On range les bulles en trois zones : la <b>vie</b>, la <b>cuisine</b> et la <b>nuit</b>, plus le service. Puis on suit le chemin du public au privé : rue, entrée, séjour, et seulement après, les chambres (Malviya, p. 79).</p></div>
''' + F('ep04-bulles', "Schéma de bulles du logement posé sur le terrain : au sud le séjour et la chambre 2, au nord la cuisine, la chambre 1 et les pièces d'eau, à l'est l'escalier commun", "Un trait noir : on passe souvent de l'une à l'autre. Le zigzag rouge : deux bulles qui se gênent.") + '''
<div class="col"><ul class="lst">
<li><b>La cuisine touche le repas.</b> On porte les plats sur quelques pas (Furushio, p. 4).</li>
<li><b>Aucune chambre n'ouvre droit sur le séjour ou la cuisine</b> (Malviya, p. 70). La chambre 1 ouvre sur l'entrée, la chambre 2 sur un petit dégagement.</li>
<li><b>De la chambre à l'eau sans passer par le séjour</b> (Malviya, p. 153). C'est vrai pour les deux.</li>
<li><b>Le linge et les bains à l'ouest.</b> Ces pièces prennent le soleil de fin de journée à la place du séjour.</li>
</ul></div>'''),
dict(id='deux-plans', toc='Deux plans', titre='Deux plans comparés avant d’en dessiner un', html='''<div class="col"><p>Un plan seul paraît toujours bon. On en produit donc deux ou trois, et on les compare (Malviya, p. 126). Les nôtres ont la même boîte de 15,45 × 8,25 m, les mêmes poteaux et le même escalier. Seules les pièces changent.</p></div>
''' + F('ep04-deux-plans', "Les deux plans comparés, en zones de couleur : plan 1, la nuit à l'ouest, et plan 2, deux pôles", "En haut, les deux chambres côte à côte. En bas, une chambre à chaque bout : c'est le plan retenu.") + '''
<div class="tbl"><table>
<tr><th>Ce qu'on compare</th><th>Plan 1, nuit à l'ouest</th><th>Plan 2, deux pôles</th></tr>
<tr><td>Séjour et repas</td><td>26,5 m²</td><td>25,9 m²</td></tr>
<tr><td>Cuisine</td><td>13,1 m²</td><td>14,6 m², avec un îlot</td></tr>
<tr><td>Chambres</td><td>13,8 et 13,8 m²</td><td>14,0 et 13,8 m²</td></tr>
<tr><td>Se laver</td><td>une salle de bains, un WC séparé</td><td>une salle de bains, une salle d'eau privée</td></tr>
<tr><td>Le linge</td><td>9,1 m², avec un cellier</td><td>2,8 m²</td></tr>
<tr><td>La nuit</td><td>deux chambres sur le même couloir</td><td>deux chambres éloignées</td></tr>
<tr><td>Point faible</td><td>un poteau visible, pas de salle d'eau privée</td><td>le lit de la chambre 1 contre le mur de la cuisine</td></tr>
<tr><td>Surface, gaine comprise</td><td>environ 95 m²</td><td>environ 95 m²</td></tr>
</table></div>'''),
dict(id='choix', toc='Le choix', titre='Le choix, et ce qu’il coûte', html='''<div class="col"><p>Nous gardons le <b>plan 2</b>. Les deux pièces d'eau évitent la file du matin, les parents et les enfants dorment loin les uns des autres, et aucun poteau ne reste au milieu du séjour. Mais ce choix a un prix.</p>
<ul class="lst">
<li><b>6,3 m² de buanderie et de cellier en moins.</b> Il faudra des placards (épisode 5).</li>
<li><b>Plus de WC séparé.</b> Un visiteur traverse la cuisine pour aller à la salle de bains.</li>
<li><b>Un lit contre la cuisine.</b> La cloison ne fait que 10 cm, et la plaque de cuisson est juste derrière. On la double d'un isolant et d'une plaque : la chambre perd quelques centimètres, elle gagne des nuits.</li>
</ul>
<p>Le plan 1 n'était pas mauvais. Pour une famille qui stocke beaucoup, ou qui reçoit chaque jour, il pourrait même gagner.</p>
<div class="note"><b>Une question par version :</b> où dort-on ? Puis : salle d'eau privée ou grand cellier ? Puis : où passent les visiteurs ? Si l'on change trois choses à la fois, on ne sait plus laquelle a amélioré le plan. Et on corrige sans renverser : l'escalier reste à l'est et le séjour au sud, du premier croquis au dernier.</div>
</div>
{{rendu:ep04-ecorche}}'''),
dict(id='trajets', toc='Les trajets', titre='Suivre les gens, du matin au soir', html='''<div class="col"><p>On pose le doigt sur la porte et on refait la journée. Chaque trajet doit être court et ne déranger personne.</p></div>
''' + F('ep04-trajets', "Plan 2 avec les trajets : le visiteur vers le séjour, les courses vers la cuisine, chaque chambre vers sa salle d'eau sans passer par le séjour, et le visiteur qui traverse la cuisine pour aller aux toilettes", "Les trajets pleins marchent bien. Celui en pointillé est le point faible : pas de WC pour les invités.") + '''
<div class="col"><ul class="lst">
<li><b>Le visiteur</b> arrive au séjour en quelques pas. Une petite cloison cache le coin télévision.</li>
<li><b>Les courses</b> longent le séjour jusqu'à la cuisine. Une <b>entrée de service</b> serait mieux (Malviya, p. 79). Un logement d'étage n'en a pas. Au rez-de-chaussée, la baie de la cuisine ouvre sur la cour et joue ce rôle.</li>
<li><b>Le bruit</b> reste côté rue, dans le séjour. Entre deux chambres voisines, on glisse des placards ou une salle d'eau (Furushio, p. 118) : ici, elles ne se touchent pas.</li>
</ul></div>'''),
dict(id='vues', toc='Les vues', titre='Que voit-on en ouvrant la porte ?', html='''<div class="col"><p>Depuis l'entrée, on ne devrait voir ni lit ni WC (Furushio, p. 84 et 104). On le vérifie en tirant des lignes depuis l'œil du visiteur, <b>portes ouvertes</b>.</p></div>
''' + F('ep04-vues', "Plan 2 : en jaune, ce que voit une personne qui entre quand la porte de la chambre 1 est ouverte", "En jaune, ce que voit la personne qui entre si la porte de la chambre 1 reste ouverte.") + '''
<div class="col"><p>Aucun WC dans le champ : c'est bien. En revanche, le pied du <b>lit de la chambre 1</b> se voit si sa porte reste ouverte. Porte fermée, le problème disparaît, et un ferme-porte y aide. Retourner la porte n'aiderait pas : le battant cache déjà la plus grande partie du lit, et de l'autre côté il ne cacherait presque rien.</p></div>'''),
dict(id='structure', toc='Eau et poteaux', titre='L’eau et les poteaux, dès la première version', html='''<div class="col"><ul class="lst">
<li><b>Deux pôles d'eau superposés.</b> À l'ouest, la salle de bains et la buanderie, avec la cuisine tout près. À l'est, la salle d'eau. Chaque étage reprend la même place : les tuyaux descendent droit (épisode 7).</li>
<li><b>Une trame simple.</b> Les poteaux sont tous les 3,80 m d'ouest en est, et tous les 4,00 m du sud au nord. Dans le plan 1, le poteau du centre restait seul dans le séjour. Dans le plan 2, il se loge à l'angle de la cuisine et de la chambre.</li>
<li><b>Les poutres aussi.</b> Le plafond est à 2,81 m, mais il ne reste que 2,61 m sous une poutre. On le sait avant de placer une porte ou un placard haut.</li>
<li><b>Un rectangle plutôt qu'un L.</b> Un plan en L ou en T sépare mieux la nuit et abrite une terrasse (Furushio, p. 4). Le nôtre est plus simple à construire, et le balcon remplace la terrasse.</li>
</ul></div>
<figure class="fig"><img src="/serie-r-plus-2/plans/A02-plan-rdc.svg" alt="Plan du rez-de-chaussée retenu, avec les murs, les poteaux et les meubles"><figcaption>Le plan retenu, avec ses murs, ses poteaux et ses meubles.</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/A02-plan-rdc.pdf"><b>Plan du rez-de-chaussée (PDF A3)</b><span>Échelle 1/80</span></a></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Des bulles d'abord</h3><p>Trois zones, du public au privé, tournées selon la rue, le soleil et le vent.</p></li>
<li><b>2</b><h3>Deux plans, puis un choix</h3><p>On compare pièce par pièce, et on écrit ce que le plan retenu fait perdre.</p></li>
<li><b>3</b><h3>Trois vérifications</h3><p>Les trajets, les vues depuis l'entrée, et les poteaux dès la première version. Ensuite, on meuble : c'est l'épisode 5.</p></li>
</ol>'''),
],
sources=[
("Luis Furushio, Graphic Guide to Residential Design, 2024, p. 4 à 9, 84, 104, 118", None),
("Bhupeshkumar Malviya, 07Sketches, The Essential Guide to Architecture and Interior Designing, 2024, p. 70, 79, 126, 153", None),
("Les deux plans, les surfaces et les lignes de vue : dessins et mesures Core & Nexus, établis pour cette série", None),
],
liens=[("Épisode 3 : soleil, vent et pluie", "/serie-r-plus-2/03-soleil-vent-et-pluie/"), ("Concept clé : la ventilation naturelle", "/concepts/ventilation-naturelle/"), ("Le pôle Architecture", "/poles/architecture/")],
fichiers=[],
rendus={'ep04-ecorche': ("Vue de dessus d'un logement dont on a retiré le plafond : séjour et repas au sud, cuisine avec îlot, une chambre à chaque bout", "Le plan 2 vu sans son plafond : la vie au centre, une chambre à chaque bout.")},
image=dict(figure='figures/ep04-deux-plans.svg', points=["Trois zones, du public au privé", "Deux plans dans la même boîte", "Un choix, et ce qu'il coûte"]),
post=dict(citation="La forme suit toujours la fonction. C'est la loi.", original="form ever follows function. This is the law.", auteur="Louis Sullivan", qualite="architecte américain, pionnier des gratte-ciel à Chicago",
          source="« The Tall Office Building Artistically Considered », Lippincott's Magazine, mars 1896", url_source="https://en.wikiquote.org/wiki/Louis_Sullivan", traduit=True, langue="anglais",
          texte="📐 *Série · Concevoir un R+2* (épisode 4 sur 16)\n\nAvant les murs, il y a des bulles. On range la maison en trois zones, puis on compare *deux plans* de même surface.\n\n✅ plan 1 : les deux chambres côte à côte, grand cellier\n✅ plan 2 : une chambre à chaque bout, une salle d'eau privée\n👀 le test de la porte : que voit-on en entrant ?\n\nNous avons choisi le plan 2. Et vous, lequel prendriez-vous ?\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/04-organiser-les-pieces/"),
en=dict(
titre="Organising the rooms",
question="How do we go from a list of rooms to a floor plan?",
chapo="We do not start with walls. We draw bubbles, place them on the plot, compare two plans, then choose knowing what we give up.",
hero_svg=_hero(dict(aria="On the left, linked bubbles: kitchen, living, night, water. On the right, the floor plan that grows out of them, with its columns", cui='kitchen', sej='living', nuit='night', eau='water', g='from bubbles', d='to a plan')),
sections=[
dict(id='etapes', toc='Five steps', titre='Five steps, always in the same order', html='''<div class="col">
<p>The list is short: a living room with a dining area, a kitchen, two bedrooms, somewhere to wash and somewhere to do the laundry. Three identical flats, one per level. Now each room needs its place.</p>
<ol class="meth">
<li><b>Bubbles</b><p>One circle per room, one line where people often walk from one to the other. No metres yet.</p></li>
<li><b>Bubbles on the plot</b><p>We turn the sketch to suit the street, the sun and the wind of episode 3.</p></li>
<li><b>Single-line plan</b><p>The circles become rectangles, drawn to scale.</p></li>
<li><b>Walls and columns</b><p>Walls get their true thickness, and the structure goes in.</p></li>
<li><b>Furniture</b><p>Bed, table, sink, all to scale. This is the real exam (episode 5).</p></li>
</ol>
<p>This order comes from Furushio (pp. 4 to 9). Its advantage: a bubble moves in ten seconds, a drawn wall takes far longer. Its drawback: you have to resist drawing a handsome front too early.</p>
<div class="note"><b>Our assumptions:</b> a family of four in each flat, who cook every day, often have guests and use a washing machine.</div>
</div>'''),
dict(id='bulles', toc='Bubbles', titre='Three zones, from public to private', html='''<div class="col"><p>The bubbles fall into three zones: <b>living</b>, <b>kitchen</b> and <b>night</b>, plus service. Then we follow the path from public to private: street, entrance, living room and, only after that, the bedrooms (Malviya, p. 79).</p></div>
''' + F('ep04-bulles', "Bubble diagram of the flat placed on the plot: living room and bedroom 2 to the south, kitchen, bedroom 1 and wet rooms to the north, shared staircase to the east", "A black line: people often walk from one to the other. The red zigzag: two bubbles that disturb each other.") + '''
<div class="col"><ul class="lst">
<li><b>The kitchen touches the dining area.</b> Dishes travel only a few steps (Furushio, p. 4).</li>
<li><b>No bedroom opens straight onto the living room or kitchen</b> (Malviya, p. 70). Bedroom 1 opens onto the entrance, bedroom 2 onto a small lobby.</li>
<li><b>From bedroom to water without crossing the living room</b> (Malviya, p. 153). Both bedrooms pass.</li>
<li><b>Laundry and bathroom on the west.</b> They take the late afternoon sun instead of the living room.</li>
</ul></div>'''),
dict(id='deux-plans', toc='Two plans', titre='Two plans compared before drawing one', html='''<div class="col"><p>A single plan always looks good. So we produce two or three and compare them (Malviya, p. 126). Ours share the same 15.45 × 8.25 m box, the same columns and the same staircase. Only the rooms change.</p></div>
''' + F('ep04-deux-plans', "The two plans compared in coloured zones: plan 1, bedrooms on the west, and plan 2, two poles", "Top: the two bedrooms side by side. Bottom: one bedroom at each end, the plan we kept.") + '''
<div class="tbl"><table>
<tr><th>What we compare</th><th>Plan 1, bedrooms on the west</th><th>Plan 2, two poles</th></tr>
<tr><td>Living and dining</td><td>26.5 m²</td><td>25.9 m²</td></tr>
<tr><td>Kitchen</td><td>13.1 m²</td><td>14.6 m², with an island</td></tr>
<tr><td>Bedrooms</td><td>13.8 and 13.8 m²</td><td>14.0 and 13.8 m²</td></tr>
<tr><td>Washing</td><td>one bathroom, one separate WC</td><td>one bathroom, one private shower room</td></tr>
<tr><td>Laundry</td><td>9.1 m², with a larder</td><td>2.8 m²</td></tr>
<tr><td>Night</td><td>both bedrooms on one corridor</td><td>bedrooms far apart</td></tr>
<tr><td>Weak point</td><td>a visible column, no private shower room</td><td>the bed of bedroom 1 against the kitchen wall</td></tr>
<tr><td>Area, shaft included</td><td>about 95 m²</td><td>about 95 m²</td></tr>
</table></div>'''),
dict(id='choix', toc='The choice', titre='The choice, and what it costs', html='''<div class="col"><p>We keep <b>plan 2</b>. Two wet rooms mean no morning queue, parents and children sleep far apart, and no column stands in the middle of the living room. But the choice has a price.</p>
<ul class="lst">
<li><b>6.3 m² less laundry and larder.</b> Cupboards will have to make up for it (episode 5).</li>
<li><b>No separate WC.</b> A visitor crosses the kitchen to reach the bathroom.</li>
<li><b>A bed against the kitchen.</b> The partition is only 10 cm thick, and the hob sits right behind it. We line it with insulation and a board: the bedroom loses a few centimetres and gains quiet nights.</li>
</ul>
<p>Plan 1 was not a bad plan. For a family that stores a lot, or has guests every day, it might even win.</p>
<div class="note"><b>One question per version:</b> where do people sleep? Then: private shower room or large larder? Then: which way do visitors go? Change three things at once and you no longer know which one improved the plan. And we correct without turning everything round: the staircase stays on the east and the living room on the south, from the first sketch to the last.</div>
</div>
{{rendu:ep04-ecorche}}'''),
dict(id='trajets', toc='Routes', titre='Following people from morning to night', html='''<div class="col"><p>Put a finger on the front door and replay the day. Every route should be short and disturb nobody.</p></div>
''' + F('ep04-trajets', "Plan 2 with the routes: the visitor to the living room, the shopping to the kitchen, each bedroom to its bathroom without crossing the living room, and the visitor crossing the kitchen to reach the toilet", "The solid routes work well. The dashed one is the weak point: there is no guest WC.") + '''
<div class="col"><ul class="lst">
<li><b>The visitor</b> reaches the living room in a few steps. A short partition hides the television corner.</li>
<li><b>The shopping</b> goes along the living room to the kitchen. A <b>service entrance</b> would be better (Malviya, p. 79). An upstairs flat has none. On the ground floor, the kitchen sliding door opens onto the yard and does the job.</li>
<li><b>Noise</b> stays on the street side, in the living room. Between two adjoining bedrooms we would slip wardrobes or a shower room (Furushio, p. 118): here they do not touch.</li>
</ul></div>'''),
dict(id='vues', toc='Views', titre='What do you see when the door opens?', html='''<div class="col"><p>From the entrance, neither a bed nor a WC should be visible (Furushio, pp. 84 and 104). We check by drawing lines from the visitor's eye, <b>with the doors open</b>.</p></div>
''' + F('ep04-vues', "Plan 2: in yellow, what a person sees on entering when the door of bedroom 1 is open", "In yellow, what a person sees on entering if the door of bedroom 1 is left open.") + '''
<div class="col"><p>No WC in sight: good. But the foot of the <b>bed in bedroom 1</b> shows if its door is left open. With the door closed, the problem is gone, and a door closer helps. Hanging the door on the other side would not: the leaf already hides most of the bed, and on that side it would hide almost none of it.</p></div>'''),
dict(id='structure', toc='Water and columns', titre='Water and columns, from the very first version', html='''<div class="col"><ul class="lst">
<li><b>Two stacked wet poles.</b> On the west, the bathroom and laundry, with the kitchen close by. On the east, the shower room. Every floor repeats the same positions, so the pipes drop straight down (episode 7).</li>
<li><b>A simple grid.</b> Columns stand every 3.80 m from west to east and every 4.00 m from south to north. In plan 1 the central column stood alone in the living room. In plan 2 it hides at the corner of the kitchen and the bedroom.</li>
<li><b>Beams too.</b> The ceiling is at 2.81 m, but only 2.61 m remains under a beam. We know it before placing a door or a tall cupboard.</li>
<li><b>A rectangle rather than an L.</b> An L or T plan separates the night zone better and shelters a terrace (Furushio, p. 4). Ours is simpler to build, and the balcony stands in for the terrace.</li>
</ul></div>
<figure class="fig"><img src="/serie-r-plus-2/plans/A02-plan-rdc.svg" alt="The chosen ground floor plan, with walls, columns and furniture"><figcaption>The chosen plan, with its walls, columns and furniture.</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/A02-plan-rdc.pdf"><b>Ground floor plan (A3 PDF)</b><span>Scale 1/80</span></a></div>'''),
dict(id='retenir', toc='Key points', titre='Key points', html='''<ol class="steps">
<li><b>1</b><h3>Bubbles first</h3><p>Three zones, from public to private, turned to suit the street, the sun and the wind.</p></li>
<li><b>2</b><h3>Two plans, then a choice</h3><p>Compare room by room, and write down what the chosen plan makes you lose.</p></li>
<li><b>3</b><h3>Three checks</h3><p>Routes, views from the entrance, and columns from the very first version. Then we furnish: that is episode 5.</p></li>
</ol>'''),
],
sources=[
("Luis Furushio, Graphic Guide to Residential Design, 2024, pp. 4 to 9, 84, 104, 118", None),
("Bhupeshkumar Malviya, 07Sketches, The Essential Guide to Architecture and Interior Designing, 2024, pp. 70, 79, 126, 153", None),
("Both plans, the areas and the sight lines: Core & Nexus drawings and measurements made for this series", None),
],
liens=[("Episode 3: sun, wind and rain", "/serie-r-plus-2/03-soleil-vent-et-pluie/"), ("Key concept: natural ventilation", "/concepts/ventilation-naturelle/"), ("The Architecture division", "/poles/architecture/")],
rendus={'ep04-ecorche': ("View from above of a flat with its ceiling removed: living and dining to the south, kitchen with an island, one bedroom at each end", "Plan 2 without its ceiling: living in the centre, one bedroom at each end.")},
),
)
