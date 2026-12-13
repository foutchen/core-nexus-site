# -*- coding: utf-8 -*-
def _flux():
    k, ox, oy = 28.0, 27, 40
    X = lambda x: ox + x*k
    Y = lambda y: oy + (8 - y)*k      # nord en haut
    P = [('Cuisine', 0, 0, 3.8, 4, 'h'), ('Séjour', 3.8, 0, 11.4, 4, 'j'), ('buanderie', 0, 4, 1.4, 8, 'h'),
         ('SdB', 1.4, 4, 3.8, 8, 'h'), ('couloir', 3.8, 4, 4.9, 8, 'c'), ('Ch. 2', 4.9, 4, 7.6, 8, 'n'),
         ('Ch. 1', 7.6, 4, 11.4, 8, 'n'), ("S. d'eau", 11.4, 4, 15.2, 8, 'h'), ('Escalier', 11.4, 0, 15.2, 4, 'c')]
    cls = {'j': 'fy', 'n': 'fw', 'h': 'wbg', 'c': 'wbg'}
    s = ['<svg viewBox="0 0 480 360" role="img" aria-label="Schéma d\'un logement : zone de jour au sud (cuisine et séjour), zone de nuit au nord (chambres), pièces d\'eau regroupées aux deux bouts, et le chemin depuis le palier jusqu\'aux chambres"><defs><marker id="ah3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>']
    for n, x1, y1, x2, y2, z in P:
        s.append(f'<rect x="{X(x1):.0f}" y="{Y(y2):.0f}" width="{(x2-x1)*k:.0f}" height="{(y2-y1)*k:.0f}" class="{cls[z]}" stroke="#111418" stroke-width="2"/>')
        if z == 'h':
            s.append(f'<rect x="{X(x1)+4:.0f}" y="{Y(y2)+4:.0f}" width="{(x2-x1)*k-8:.0f}" height="{(y2-y1)*k-8:.0f}" class="ln thin dash"/>')
        cx, cy = (X(x1)+X(x2))/2, (Y(y1)+Y(y2))/2
        if x2 - x1 < 2:
            s.append(f'<text x="{cx+5:.0f}" y="{cy:.0f}" class="sk sm" text-anchor="middle" transform="rotate(-90 {cx+5:.0f} {cy:.0f})">{n}</text>')
        else:
            s.append(f'<text x="{cx:.0f}" y="{cy+5:.0f}" class="lb s" text-anchor="middle">{n}</text>')
    pts = [(13.3, 2.0), (11.0, 2.9), (7.6, 2.4), (4.35, 3.2), (4.35, 4.6), (5.6, 4.8)]
    s.append('<path class="lc thick" d="M' + ' L'.join(f'{X(x):.0f} {Y(y):.0f}' for x, y in pts) + '" marker-end="url(#ah3)"/>')
    s.append(f'<path class="lc" d="M{X(9.6):.0f} {Y(2.4):.0f} L{X(10.0):.0f} {Y(5.6):.0f}" marker-end="url(#ah3)"/>')
    s.append(f'<text x="{X(0):.0f}" y="{Y(-0.7):.0f}" class="sk sm">sud : rue, balcon, vent</text>')
    s.append(f'<text x="{X(0):.0f}" y="{Y(8.35):.0f}" class="sk sm">nord : cour, calme</text>')
    s.append('<rect x="30" y="320" width="16" height="12" class="fy"/><text x="52" y="331" class="sk sm">jour</text>')
    s.append('<rect x="100" y="320" width="16" height="12" class="fw"/><text x="122" y="331" class="sk sm">nuit</text>')
    s.append('<rect x="170" y="320" width="16" height="12" class="ln thin dash"/><text x="192" y="331" class="sk sm">pièces d\'eau</text>')
    s.append('<path class="lc thick" d="M290 326H330" marker-end="url(#ah3)"/><text x="338" y="331" class="sk sm">parcours</text>')
    s.append('</svg>')
    return ''.join(s)

_FLUX = _flux()

def _pl(code, nom, alt, cap, ech):
    return (f'<figure class="fig"><img src="/serie-r-plus-2/plans/{code}.svg" alt="{alt}"><figcaption>{cap}</figcaption></figure>'
            f'<div class="dl"><a href="/serie-r-plus-2/plans/{code}.pdf"><b>{nom} (PDF A3)</b><span>Planche {code[:3]} · échelle {ech}</span></a></div>')

EP = dict(
num=3, slug='03-organiser-l-espace-et-les-plans', pole=7,
titre="Organiser l'espace et dessiner les plans",
question="Comment l'architecte range les pièces d'un logement et les dessine ?",
chapo="Un bon plan, c'est d'abord un parcours : on entre, on vit, on dort, on se lave, sans traverser une chambre ni la cuisine. L'architecte range les pièces par zones, groupe les pièces d'eau, puis dessine les plans, la coupe et la façade.",
hero_svg=_FLUX,
sections=[
dict(id='zones', toc='Les zones', titre='Ranger les pièces par zones', html='''<div class="col def">
<p>Avant les murs, l'architecte dessine des <b>bulles</b> : les pièces et leurs liens. Puis il les regroupe en zones, selon l'usage et selon le climat de l'épisode 2.</p>
<ol class="meth">
<li><b>La zone de jour au sud</b><p>Séjour (28,6 m²) et cuisine (14,0 m²) donnent sur le balcon, côté rue et côté vent. C'est là qu'on reçoit.</p></li>
<li><b>La zone de nuit au nord</b><p>Les deux chambres (14,1 et 9,9 m²) donnent sur la cour arrière : plus calme, loin du bruit de la rue.</p></li>
<li><b>Les pièces d'eau regroupées</b><p>Cuisine, buanderie et salle de bains d'un côté (ouest) ; salle d'eau de la chambre parentale de l'autre (est). Deux groupes seulement, donc deux gaines verticales qui traversent les trois niveaux au même endroit (épisode 11).</p></li>
<li><b>Le service à part</b><p>La buanderie s'ouvre sur la cuisine : le linge et les courses ne passent pas par le séjour.</p></li>
</ol>
</div>
<figure class="fig">''' + _FLUX + '''<figcaption>Schéma d'un logement (axes à 3,80 m et 4,00 m) : zones de jour et de nuit, pièces d'eau groupées, parcours depuis le palier.</figcaption></figure>'''),
dict(id='parcours', toc='Le parcours', titre="Le parcours : de l'escalier jusqu'au lit", html='''<div class="col">
<p>On suit la <b>séquence</b> d'une personne qui rentre chez elle. À chaque étape, le plan doit répondre à une question simple.</p>
<ol class="meth">
<li><b>La rue et le hall</b><p>Le piéton passe par le côté est, séparé des voitures. Au RDC, le hall de l'escalier regroupe les compteurs et les boîtes aux lettres.</p></li>
<li><b>Le palier et la porte du logement</b><p>La porte palière ouvre sur le séjour, pas sur une chambre. Un visiteur voit la pièce de réception, pas l'intimité.</p></li>
<li><b>Le séjour</b><p>Il distribue tout sans couloir inutile : la cuisine à l'ouest, le couloir des chambres au nord, la chambre parentale au fond, la plus éloignée de l'entrée.</p></li>
<li><b>Le couloir de nuit</b><p>Court (1,10 × 4,00 m), il dessert la chambre 2 et la salle de bains avec WC, que les visiteurs utilisent sans entrer dans une chambre.</p></li>
<li><b>La suite parentale</b><p>La chambre 1 a sa salle d'eau et son dressing en suite, sans passer par le couloir.</p></li>
</ol>
<div class="img"><span>L'image à retenir</span><p>Un plan se lit comme un trajet : public, puis semi-public, puis privé. On ne traverse jamais une pièce privée pour aller dans une autre.</p></div>
</div>'''),
dict(id='dimensions', toc='Les dimensions', titre='Les bonnes dimensions', html='''<div class="tbl"><table>
<tr><th>Pièce</th><th>Surface (m²)</th><th>Ce qui la dimensionne</th></tr>
<tr><td>Séjour</td><td class="n">28,6</td><td>un canapé, une table de 6, la circulation vers 3 portes</td></tr>
<tr><td>Cuisine</td><td class="n">14,0</td><td>plan de travail en L, table de repas, fenêtre ouest protégée</td></tr>
<tr><td>Chambre 1 (parentale)</td><td class="n">14,1</td><td>lit de 1,60 m, passage d'au moins 0,60 m sur trois côtés</td></tr>
<tr><td>Chambre 2</td><td class="n">9,9</td><td>deux lits simples ou un lit double et un bureau</td></tr>
<tr><td>Salle d'eau et dressing</td><td class="n">13,9</td><td>douche, lavabo, WC, rangements</td></tr>
<tr><td>Salle de bains (avec WC)</td><td class="n">8,8</td><td>baignoire ou douche, lavabo, WC</td></tr>
<tr><td>Buanderie</td><td class="n">4,8</td><td>bac à laver, machine, étendage</td></tr>
<tr><td>Couloir</td><td class="n">3,8</td><td>largeur 1,10 m</td></tr>
<tr><td><b>Total habitable</b></td><td class="n"><b>≈ 98</b></td><td>un F3 confortable</td></tr>
</table></div>
<div class="calc"><span>Exemple de calcul : l'escalier commun</span><ol>
<li>Hauteur d'étage : 3,06 m. Avec 18 marches : h = 3,06 / 18 = <b>0,17 m</b> par marche.</li>
<li>Giron (profondeur de marche) choisi : g = 0,27 m.</li>
<li>Règle de Blondel, règle de l'art du confort : 2h + g = 2 × 0,17 + 0,27 = <b>0,61 m</b>, dans la plage de 0,60 à 0,64 m.</li>
<li>Deux volées de 9 marches avec un palier de repos : longueur de volée 8 × 0,27 = 2,16 m, qui tient dans la travée de 3,80 m avec les paliers.</li>
</ol></div>
<div class="note"><b>Hauteur sous plafond :</b> 3,06 m d'étage moins 0,20 m de plancher et environ 0,05 m de revêtements donnent près de 2,81 m. Un plafond haut laisse l'air chaud monter au-dessus des personnes.</div>'''),
dict(id='plans', toc='Les plans', titre='Les plans de niveaux', html='''<div class="col"><p>Un <b>plan</b> est une coupe horizontale du bâtiment à environ 1 m du sol, vue de dessus. On y lit les murs, les portes et fenêtres, les cotes et les noms des pièces. Les trois niveaux sont presque identiques : c'est ce qui rend la structure simple et économique (épisode 6).</p></div>
''' + _pl('A02-plan-rdc', 'Plan du RDC', "Plan du rez-de-chaussée : un logement F3, le hall de l'escalier à l'est avec compteurs et boîtes aux lettres", "Plan du rez-de-chaussée (planche A02).", '1/100')
 + _pl('A03-plan-r1', 'Plan du R+1', "Plan du premier étage : le même logement, avec le balcon sud devant la cuisine et le séjour", "Plan du R+1 (planche A03) : balcon de 1,20 m au sud.", '1/100')
 + _pl('A04-plan-r2', 'Plan du R+2', "Plan du deuxième étage, identique au R+1, avec la trappe d'accès à la terrasse", "Plan du R+2 (planche A04).", '1/100')),
dict(id='coupe', toc='Coupe, façade, toiture', titre='La coupe, la façade et la toiture', html='''<div class="col"><p>La <b>coupe</b> est une tranche verticale : elle montre les hauteurs, les planchers, l'escalier et les fondations. La <b>façade</b> montre ce que voit le passant. Le <b>plan de toiture</b> montre les pentes vers les descentes d'eau pluviale.</p></div>
''' + _pl('A05-coupe-aa', 'Coupe AA', "Coupe verticale du bâtiment : trois niveaux de 3,06 m, terrasse à 9,18 m, acrotère à 9,78 m, fondations à moins 1,50 m", "Coupe AA (planche A05) : niveaux +3,06, +6,12, +9,18 m.", '1/100')
 + _pl('A06-facade-sud', 'Façade sud', "Façade sud sur la rue, avec les balcons des étages et les baies du séjour", "Façade sud (planche A06).", '1/100')
 + _pl('A07-toiture', 'Plan de toiture', "Plan de la toiture-terrasse avec les pentes et deux descentes d'eau pluviale", "Plan de toiture (planche A07).", '1/100')),
dict(id='coordination', toc='La coordination', titre='Penser tout de suite à la structure et aux réseaux', html='''<div class="col">
<p>L'architecte ne calcule pas la structure, mais il dessine un plan qu'on peut construire simplement :</p>
<ul class="lst">
<li><b>Une trame régulière</b> : 4 travées de 3,80 m et 2 travées de 4,00 m. Les poteaux tombent aux croisements des axes, sur les trois niveaux, sans décalage.</li>
<li><b>Des murs porteurs qui se superposent</b> : le refend de la file 2 est au même endroit à chaque étage.</li>
<li><b>Des pièces d'eau superposées</b> : les gaines descendent droit jusqu'au réseau ou à la fosse.</li>
<li><b>Des trémies prévues</b> : escalier, gaines, trappe de terrasse. Elles sont reportées sur le plan de coffrage de l'ingénieur (épisode 6).</li>
</ul>
</div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Des zones</h3><p>Jour au sud, nuit au nord, pièces d'eau groupées en deux blocs superposés.</p></li>
<li><b>2</b><h3>Un parcours</h3><p>Palier, séjour, couloir, chambres : du public au privé, sans traverser une pièce intime.</p></li>
<li><b>3</b><h3>Des dessins</h3><p>Plans de niveaux, coupe, façade, toiture : sept planches au 1/100 qui serviront à tous les autres métiers.</p></li>
</ol>
<div class="note"><b>Document pédagogique.</b> Ces plans illustrent une démarche. Un projet réel est conçu par un architecte inscrit à l'Ordre, qui adapte les plans au terrain, au client et aux règles locales.</div>'''),
],
sources=[
("Loi n° 6-2019 du 5 mars 2019 portant code de l'urbanisme et de la construction (République du Congo), articles 5 et 212 (salubrité, accès)", "https://www.unicongo.cg/wp-content/uploads/2023/03/Loi-n%C2%B06-2019-du-5-mars-2019-portant-Code-de-l_urbanisme-et-de-la-construction.pdf"),
("Règle de Blondel (2h + g de 60 à 64 cm) : règle de l'art de la conception des escaliers, J.-F. Blondel, Cours d'architecture, XVIIIe siècle", None),
("Plans A02 à A07 : dessins pédagogiques Core & Nexus, établis pour cette série", None),
],
liens=[("Épisode 2 : soleil, vent et orientation", "/serie-r-plus-2/02-soleil-vent-et-orientation/"), ("Concept clé : le BIM", "/concepts/bim/"), ("Le pôle Architecture", "/poles/architecture/")],
fichiers=[f'plans/{c}.{e}' for c in ('A02-plan-rdc', 'A03-plan-r1', 'A04-plan-r2', 'A05-coupe-aa', 'A06-facade-sud', 'A07-toiture') for e in ('svg', 'pdf')],
post=dict(citation="La forme suit toujours la fonction. C'est la loi.", original="Form ever follows function. This is the law.", auteur="Louis Sullivan", qualite="architecte américain, pionnier des gratte-ciel à Chicago",
          source="« The Tall Office Building Artistically Considered », Lippincott's Magazine, mars 1896", url_source="https://en.wikiquote.org/wiki/Louis_Sullivan", traduit=True, langue="anglais",
          texte="📐 *Série · Concevoir un R+2 à Pointe-Noire* (épisode 3 sur 13)\n\nOn entre, on vit, on dort, on se lave : un bon plan est d'abord un parcours.\n\n✅ jour au sud, nuit au nord\n✅ pièces d'eau groupées et superposées\n✅ un escalier confortable : 2h + g = 61 cm\n✅ 6 planches à télécharger : plans, coupe, façade, toiture\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/03-organiser-l-espace-et-les-plans/"),
)
