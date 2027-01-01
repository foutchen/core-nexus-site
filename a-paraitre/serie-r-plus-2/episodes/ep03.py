# -*- coding: utf-8 -*-
_F = "/serie-r-plus-2/figures/"; _P = "/serie-r-plus-2/plans/"
_MAY = "https://dumas.ccsd.cnrs.fr/dumas-04793492v1/file/2024487MAYELA_Ferdye.pdf"
_CLI = "https://www.climatestotravel.com/climate/congo/pointe-noire"

def _hero(aria, t):
    return f'''<svg viewBox="0 0 480 360" role="img" aria-label="{aria}"><defs><marker id="e3a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" class="fi"/></marker></defs>
<path class="ln thick" d="M14 318L150 306H330L466 318"/>
<rect x="160" y="136" width="160" height="170" class="wbg ln"/><path class="ln" d="M160 193H320M160 250H320"/>
<path class="bx" d="M152 126H328V138H152z"/>
<rect x="118" y="186" width="42" height="8" class="bx"/><rect x="118" y="243" width="42" height="8" class="bx"/><rect x="118" y="130" width="42" height="8" class="bx"/>
<rect x="320" y="146" width="28" height="6" class="bx"/><rect x="320" y="203" width="28" height="6" class="bx"/><rect x="320" y="260" width="28" height="6" class="bx"/>
<circle cx="240" cy="50" r="24" class="fy"/><path class="ln" d="M240 14V6M204 50H192M276 50H288M214 24L206 16M266 24L274 16"/>
<path class="lc dash" d="M204 78L122 126M276 78L350 142"/>
<path class="lc thick" d="M22 232C100 216 250 234 446 208" marker-end="url(#e3a)"/>
<g class="ln"><path d="M404 60l-8 20M432 60l-8 20M418 88l-8 20M446 88l-8 20M390 88l-8 20"/></g>
<text x="18" y="212" class="sk c">{t[0]}</text><text x="388" y="48" class="sk">{t[1]}</text><text x="296" y="44" class="sk">{t[2]}</text>
<text x="18" y="346" class="sk">{t[3]}</text><text x="462" y="346" class="sk" text-anchor="end">{t[4]}</text>
</svg>'''

EP = dict(
num=3, slug='03-soleil-vent-et-pluie', pole=7,
titre="Soleil, vent et pluie",
question="Comment placer la maison pour qu'elle reste fraîche et au sec ?",
chapo="Le climat ne se négocie pas, mais il se lit. On place la maison pour arrêter le soleil, laisser passer le vent et renvoyer la pluie loin des murs.",
hero_svg=_hero("Coupe de la maison : le soleil haut, des débords sur les deux façades, le vent qui traverse du sud au nord et la pluie", ("le vent", "la pluie", "midi", "sud, la rue", "nord, la cour")),
sections=[
dict(id='soleil', toc='Le soleil', titre='Le soleil de midi passe des deux côtés', html=f'''<div class="col def">
<p>Nous sommes à 4,8° au sud de l'équateur, dans un climat chaud et humide. De début mars à début octobre, le soleil de midi passe <b>au nord</b>. Le reste de l'année, il passe <b>au sud</b>.</p>
<p>Attention donc aux schémas des livres : ils supposent surtout l'hémisphère nord, où le soleil reste au sud. Recopiés ici, ils laisseraient une façade sans protection. Chez nous, les <b>deux</b> façades longues ont besoin d'ombre.</p></div>
<div class="tbl"><table>
<tr><th>Date</th><th class="n">Hauteur à midi</th><th>Côté</th><th>Ce qu'il frappe</th></tr>
<tr><td>21 juin</td><td class="n">61,8°</td><td>nord</td><td>la façade de la cour</td></tr>
<tr><td>Équinoxes</td><td class="n">85,2°</td><td>nord, presque au-dessus</td><td>surtout le toit</td></tr>
<tr><td>21 décembre</td><td class="n">71,4°</td><td>sud</td><td>la façade de la rue</td></tr>
</table></div>
<div class="calc"><span>Exemple de calcul : la hauteur du soleil</span><ol>
<li>La <b>déclinaison</b> est l'inclinaison du soleil par rapport à l'équateur : 23,4° au nord le 21 juin, 23,4° au sud le 21 décembre.</li>
<li>21 juin : nous sommes à 4,8 + 23,4 = 28,2° du soleil. Hauteur : 90 − 28,2 = <b>61,8°</b>.</li>
<li>21 décembre : 23,4 − 4,8 = 18,6°. Hauteur : 90 − 18,6 = <b>71,4°</b>.</li>
</ol></div>
<div class="col"><ul class="lst">
<li><b>La maison est allongée d'est en ouest</b> (Furushio, p. 6 et 11) : 15,45 m contre 8,25 m.</li>
<li><b>À l'est et à l'ouest, presque pas d'ouvertures.</b> Le soleil y est bas le matin et le soir.</li>
</ul></div>'''),
dict(id='ombres', toc='Les débords', titre="Les débords : calculer l'ombre", html=f'''<div class="col"><p>Contre un soleil haut, un <b>débord horizontal</b> suffit : balcon, auvent, casquette. Contre un soleil bas, il faut des <b>lames verticales</b> ou un écran (Furushio, p. 16 ; Malviya, p. 189).</p></div>
<figure class="fig"><img src="{_F}ep03-trois-soleils.svg" alt="Coupe d'un étage : en décembre le balcon de 1,20 mètre ombre toute la baie sud, en juin la casquette de 0,80 mètre ombre 1,39 mètre de la baie nord"><figcaption>Un étage de la maison, avec les vrais angles du soleil de midi.</figcaption></figure>
<div class="eq">hauteur ombrée = saillie × tangente (hauteur du soleil)</div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li><b>Au sud, 21 décembre.</b> Balcon de 1,20 m : 1,20 × tan 71,4° = 1,20 × 2,97 = <b>3,57 m</b>. La baie fait 2,40 m : elle est toute à l'ombre.</li>
<li><b>Au nord, 21 juin.</b> Casquette de 0,80 m, 10 cm au-dessus de la fenêtre : 0,80 × tan 61,8° = 0,80 × 1,865 = 1,49 m. On retire 0,10 m : <b>1,39 m</b> de vitrage ombré.</li>
<li>Fenêtre de la chambre 1, haute de 1,45 m : 1,39 / 1,45 = <b>96 %</b> à l'ombre.</li>
<li>Baie de la cuisine, haute de 2,40 m : 1,39 / 2,40 = <b>58 %</b>. Pour tout couvrir, il faudrait (2,40 + 0,10) / 1,865 = <b>1,34 m</b> de saillie.</li>
</ol></div>
<div class="col"><p>Nous gardons 0,80 m. Une casquette de 1,34 m serait plus lourde, plus chère, plus exposée au vent, et elle assombrirait la cuisine. Le prix à payer : autour du 21 juin, à midi, le bas de la baie de la cuisine reste au soleil, et la lumière entre sur 54 cm de sol.</p></div>
{{{{rendu:ep03-nord}}}}
{{{{rendu:ep03-sud-midi}}}}'''),
dict(id='tampons', toc='Est et ouest', titre='À l’est et à l’ouest : des pièces tampons', html='''<div class="col"><p>À 16 heures, le soleil n'est plus qu'à 25 à 30° au-dessus de l'horizon. Une casquette ne sert presque plus. On place alors, du côté du soleil bas, des pièces où l'on reste peu : escalier, rangements, salles d'eau, buanderie. Ce sont des <b>pièces tampons</b> (usage).</p>
<ul class="lst">
<li><b>À l'est :</b> l'escalier et la salle d'eau privée, sans fenêtre sur ce côté.</li>
<li><b>À l'ouest :</b> la buanderie et la salle de bains. Une seule petite fenêtre, de 0,60 × 1,20 m, dans la buanderie.</li>
<li><b>La gaine, le hall et le dressing</b> séparent encore l'escalier des pièces de vie.</li>
</ul></div>'''),
dict(id='vent', toc='Le vent', titre="Le vent : ouvrir le chemin de l'air", html=f'''<div class="col"><p>L'air contient en moyenne 82 à 86 % d'humidité. La sueur y sèche mal. Ce qui rafraîchit, c'est l'air qui bouge. Le vent dominant vient du sud-sud-ouest : on lui présente la petite dimension de la maison, 8,25 m à traverser (Furushio, p. 13).</p></div>
<figure class="fig"><img src="{_F}ep03-chemin-de-l-air.svg" alt="Plan d'un logement : l'air entre par les baies sud du séjour et sort par la cuisine au nord, les deux chambres n'ont qu'une façade"><figcaption>En bleu, l'air traverse. En brun, il entre et ressort par le même côté.</figcaption></figure>
<div class="col"><ul class="lst">
<li><b>Deux façades par pièce de vie</b> (Furushio, p. 14). Le séjour et la cuisine s'ouvrent l'un sur l'autre, sans cloison : l'air va de la rue à la cour.</li>
<li><b>Des ouvertures décalées</b> plutôt que face à face : l'air balaie toute la pièce. La baie du salon est décalée, celle du repas ne l'est pas. Et aucune cloison juste devant une fenêtre.</li>
<li><b>Dans une pièce haute</b>, l'air entre en bas et sort en haut (Furushio, p. 15). C'est le rôle du claustra de l'escalier.</li>
<li><b>Des moustiquaires partout.</b> Elles freinent l'air, mais sans elles on ferme tout le soir. On compense avec de grandes ouvertures.</li>
<li><b>Dans tous les cas :</b> mesurer le vent sur place, mois par mois. Un voisin haut peut tout changer.</li>
</ul></div>'''),
dict(id='pluie', toc='La pluie', titre='La pluie : le niveau zéro et les pentes', html=f'''<div class="col"><p>Le <b>niveau ±0,00</b> est le sol fini du rez-de-chaussée. On le place au-dessus de la rue et de l'eau la plus haute possible, même si le voisin remblaie son terrain un jour. On relève donc le milieu de la rue et le point haut du terrain devant la maison.</p></div>
<figure class="fig"><img src="{_F}ep03-niveau-et-pentes.svg" alt="Coupe du sol : niveau zéro au-dessus de l'eau la plus haute et de la rue, pente de 5 % sur 3 mètres de chaque côté, et la pluie du toit conduite sous terre jusqu'au caniveau de la rue"><figcaption>Le sol éloigne l'eau des murs. La pluie du toit a son tuyau : il contourne la maison et rejoint la rue.</figcaption></figure>
<div class="calc"><span>Exemple de calcul : les pentes</span><ol>
<li>Autour de la maison, 5 % sur 3 m (Furushio, p. 59, 61 et 66) : 3,00 × 0,05 = <b>15 cm</b> de chute.</li>
<li>Sur nos côtés, il n'y a que 2,28 m : 2,28 × 0,05 = <b>11 cm</b>.</li>
<li>Sur du béton, 2 % au moins : devant la maison, 6,00 × 0,02 = <b>12 cm</b> jusqu'à la rue.</li>
<li>Toit et balcon sous une pluie de 270 mm/h : 141,4 × 270 / 3 600 = <b>10,6 litres par seconde</b> à évacuer.</li>
</ol></div>
<div class="col"><ul class="lst">
<li><b>La pluie du toit part vers la rue</b>, par un tuyau enterré de chaque côté de la maison. Là où l'on préfère l'infiltrer dans son terrain, on reste à 3 m au moins des fondations (Furushio, p. 66). Dans les deux cas, elle ne se mélange jamais aux eaux usées.</li>
<li><b>Suivre l'eau jusqu'au bout.</b> Elle part dans le sens naturel de la pente. On vérifie où elle arrive ensuite : jamais chez le voisin.</li>
<li><b>Peu de remblai.</b> Un sol rapporté se tasse toujours plus que le sol en place (Furushio, p. 73 et 74). Nos semelles descendent à 1,50 m, dans le sol en place. Si le remblai devient épais, on compare le dallage posé au sol à un plancher porté par la structure.</li>
<li><b>Terrain en forte pente ?</b> On suit le terrain avec des demi-niveaux ou des pilotis, plutôt que de créer une grande plateforme (Furushio, p. 73).</li>
</ul></div>'''),
dict(id='toit', toc='Le toit', titre='Le volume et le toit', html=f'''<div class="col"><p>Un volume simple, quelques éléments ajoutés, une entrée que l'on voit : c'est moins cher et plus facile à entretenir (Furushio, p. 17 à 22). La maison est un seul rectangle, avec un balcon et un claustra.</p></div>
<figure class="fig"><img src="{_F}ep03-trois-toits.svg" alt="Trois toits : à deux pans il évacue le mieux, à quatre pans il résiste le mieux au vent, plat il offre une terrasse mais demande un entretien"><figcaption>Aucun toit ne gagne partout (Furushio, p. 43 et 44).</figcaption></figure>
<div class="col"><p><b>Le toit plat est déconseillé sous fortes pluies</b> (Furushio, p. 44) : l'eau s'y attarde, et le moindre défaut d'étanchéité devient une fuite. Nous le gardons pourtant, pour les climatiseurs, les panneaux solaires et la même structure à tous les niveaux. Voici son prix :</p>
<ul class="lst">
<li><b>Une pente de 2 %</b> au moins (Furushio, p. 52 à 57). Ici, l'eau descend de 16 cm vers le nord.</li>
<li><b>Deux descentes et deux trop-pleins.</b> Si une feuille bouche une descente, l'eau sort par le trop-plein, bien visible, au lieu de monter.</li>
<li><b>Un accès</b>, pour nettoyer avant chaque saison des pluies.</li>
<li><b>Un isolant.</b> Sans lui, le toit ajoute environ 2 100 W de chaleur au séjour du dernier étage. Avec lui, moins de 400 W (épisode 13).</li>
</ul></div>
{{{{rendu:ep03-toit}}}}
<figure class="fig plan"><img src="/serie-r-plus-2/plans/A09-toit.svg" alt="Plan du toit-terrasse avec ses pentes, ses deux descentes de pluie, ses trop-pleins et la trappe"><figcaption>Le toit-terrasse, vu de dessus : pentes, descentes de pluie et trop-pleins.</figcaption></figure><figure class="fig plan"><img src="/serie-r-plus-2/plans/A08-facade-nord.svg" alt="Façade nord avec les casquettes au-dessus des fenêtres"><figcaption>La façade nord, côté cour, et ses casquettes de 0,80 m.</figcaption></figure>
<div class="note"><b>Débords et vent :</b> en zone cyclonique, un débord de toit ne dépasse pas 45 cm, avec une pente proche de 30° (Malviya, p. 131). Ailleurs, on calcule sa fixation : le vent pousse aussi par-dessous. Nos balcons et nos casquettes sont en béton, liés à la structure.</div>'''),
dict(id='defauts', toc='Les défauts', titre='Ce qui va moins bien dans notre plan', html='''<div class="tbl"><table>
<tr><th>Défaut</th><th>Ce qu'il provoque</th><th>Ce qu'on fait</th></tr>
<tr><td>Chambres sur une seule façade</td><td>l'air ne traverse pas, surtout porte fermée</td><td>grilles au-dessus des portes, ventilateur de plafond</td></tr>
<tr><td>Sortie d'air plus petite que l'entrée : 2,9 m² contre 7,2 m²</td><td>les livres conseillent l'inverse (Furushio, p. 14)</td><td>ouvrir la cuisine en grand, laisser ouvertes les portes du nord</td></tr>
<tr><td>Mur ouest de la chambre 2 au soleil du soir</td><td>le mur rend sa chaleur la nuit</td><td>enduit clair, arbuste dans le passage, pas de fenêtre</td></tr>
<tr><td>Sol fini à 15 cm du terrain seulement</td><td>peu de marge si la rue est rehaussée</td><td>remonter le ±0,00 si le relevé de la rue le demande</td></tr>
<tr><td>Cour déjà pleine</td><td>peu de place pour infiltrer la pluie</td><td>la pluie part vers la rue, calcul à l'épisode 12</td></tr>
<tr><td>Porte d'entrée sur le côté est</td><td>on ne la voit pas de la rue</td><td>allée directe, éclairée ; le claustra signale l'escalier</td></tr>
</table></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Deux façades à ombrer</h3><p>Balcon de 1,20 m au sud, casquette de 0,80 m au nord. Saillie × tangente donne la hauteur à l'ombre.</p></li>
<li><b>2</b><h3>Un chemin pour l'air</h3><p>Le séjour et la cuisine traversent. Les chambres, non : on les aide.</p></li>
<li><b>3</b><h3>Un chemin pour l'eau</h3><p>±0,00 au-dessus de l'eau la plus haute, 5 % sur 3 m, 2 % sur le toit, et un rejet vérifié.</p></li>
</ol>
<div class="col"><p>La maison a sa place. L'épisode 4 y organise les pièces.</p></div>'''),
],
sources=[
("Luis Furushio, Graphic Guide to Residential Design, 2024, p. 6, 11, 13 à 22, 43, 44, 52 à 57, 59, 61, 66, 73 et 74", None),
("Bhupeshkumar Malviya, 07Sketches, The Essential Guide to Architecture and Interior Designing, 2024, p. 131 et 189", None),
("F. Mayela, « Interconnexion entre confort thermique intérieur et extérieur dans la ville de Pointe-Noire », mémoire, ENSA Normandie, 2024 (vent dominant, course du soleil)", _MAY),
("Climate to Travel, « Climat de Pointe-Noire » (humidité moyenne)", _CLI),
("Hauteurs du soleil : calcul astronomique Core & Nexus (latitude 4,8° sud, déclinaison 23,44°)", None),
],
liens=[("Concept clé : la course du soleil", "/concepts/course-du-soleil/"), ("Concept clé : la ventilation naturelle", "/concepts/ventilation-naturelle/"), ("Épisode 2 : les règles et le permis", "/serie-r-plus-2/02-regles-et-permis-de-construire/"), ("Épisode 4 : organiser les pièces", "/serie-r-plus-2/04-organiser-les-pieces/")],
fichiers=[],
rendus={'ep03-sud-midi': ("La façade sud à midi en décembre, les baies à l'ombre des balcons", "La façade sud un 21 décembre à midi : les balcons gardent les baies à l'ombre."),
        'ep03-nord': ("La façade nord avec ses casquettes au-dessus des fenêtres", "La façade nord, côté cour : une casquette de 0,80 m au-dessus de chaque fenêtre."),
        'ep03-toit': ("Le toit-terrasse vu de dessus, avec sa pente vers le nord", "Le toit-terrasse : pente de 2 % vers le nord, deux descentes et deux trop-pleins.")},
image=dict(figure='figures/ep03-trois-soleils.svg', points=["Midi : au nord en juin, 61,8°", "Midi : au sud en décembre, 71,4°", "Saillie × tangente = ombre"]),
post=dict(citation="Le climat, en particulier, produit sur les formes architecturales certains effets faciles à observer.", original="Climate, in particular, produces certain easily observed effects on architectural forms.",
          auteur="Hassan Fathy", qualite="architecte égyptien", source="Natural Energy and Vernacular Architecture, University of Chicago Press, 1986, chapitre 1, « Effect of Climate on Architectural Form »", url_source="https://archive.unu.edu/unupress/unupbooks/80a01e/80A01E03.htm", traduit=True, langue="anglais",
          texte="📐 *Série · Concevoir un R+2* (épisode 3 sur 16)\n\nPrès de l'équateur, le soleil de midi passe au nord en juin et au sud en décembre. Une seule façade protégée ne suffit pas.\n\n☀️ Ombre = saillie × tangente : *1,20 m* de balcon au sud, *0,80 m* de casquette au nord\n🌬️ Le séjour et la cuisine traversent, les chambres non : on vous dit quoi faire\n🌧️ *5 %* de pente sur 3 m autour de la maison\n\nDe quel côté votre maison chauffe-t-elle le plus ?\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/03-soleil-vent-et-pluie/"),
)

EP['en'] = dict(
titre="Sun, wind and rain",
question="How should the house be placed to stay cool and dry?",
chapo="You cannot negotiate with the climate, but you can read it. We place the house to stop the sun, let the wind through and send the rain away from the walls.",
hero_svg=_hero("Section of the house: high sun, overhangs on both long sides, wind crossing from south to north, and rain", ("the wind", "the rain", "noon", "south, street", "north, yard")),
sections=[
dict(id='soleil', toc='The sun', titre='The noon sun visits both sides', html=f'''<div class="col def">
<p>We are 4.8° south of the equator, in a hot and humid climate. From early March to early October, the noon sun passes <b>to the north</b>. For the rest of the year, it passes <b>to the south</b>.</p>
<p>So beware of the diagrams in books: most assume the northern hemisphere, where the sun stays to the south. Copied here, they would leave one side unprotected. Our <b>two</b> long sides both need shade.</p></div>
<div class="tbl"><table>
<tr><th>Date</th><th class="n">Noon altitude</th><th>Side</th><th>What it strikes</th></tr>
<tr><td>21 June</td><td class="n">61.8°</td><td>north</td><td>the yard elevation</td></tr>
<tr><td>Equinoxes</td><td class="n">85.2°</td><td>north, almost overhead</td><td>mostly the roof</td></tr>
<tr><td>21 December</td><td class="n">71.4°</td><td>south</td><td>the street elevation</td></tr>
</table></div>
<div class="calc"><span>Worked example: the altitude of the sun</span><ol>
<li>The <b>declination</b> is the angle of the sun from the equator: 23.4° north on 21 June, 23.4° south on 21 December.</li>
<li>21 June: we are 4.8 + 23.4 = 28.2° from the sun. Altitude: 90 − 28.2 = <b>61.8°</b>.</li>
<li>21 December: 23.4 − 4.8 = 18.6°. Altitude: 90 − 18.6 = <b>71.4°</b>.</li>
</ol></div>
<div class="col"><ul class="lst">
<li><b>The house is stretched from east to west</b> (Furushio, pp. 6 and 11): 15.45 m against 8.25 m.</li>
<li><b>Almost no openings to the east and west.</b> The sun is low there in the morning and evening.</li>
</ul></div>'''),
dict(id='ombres', toc='Overhangs', titre='Overhangs: calculating the shade', html=f'''<div class="col"><p>Against a high sun, a <b>horizontal overhang</b> is enough: balcony, awning, canopy. Against a low sun, we need <b>vertical fins</b> or a screen (Furushio, p. 16; Malviya, p. 189).</p></div>
<figure class="fig"><img src="{_F}ep03-trois-soleils.svg" alt="Section of one floor: in December the 1.20 metre balcony shades the whole south window, in June the 0.80 metre canopy shades 1.39 metres of the north window"><figcaption>One floor of the house, with the true angles of the noon sun.</figcaption></figure>
<div class="eq">shaded height = overhang × tangent (sun altitude)</div>
<div class="calc"><span>Worked example</span><ol>
<li><b>South, 21 December.</b> 1.20 m balcony: 1.20 × tan 71.4° = 1.20 × 2.97 = <b>3.57 m</b>. The window is 2.40 m high: it is entirely in the shade.</li>
<li><b>North, 21 June.</b> 0.80 m canopy, 10 cm above the window: 0.80 × tan 61.8° = 0.80 × 1.865 = 1.49 m. Take off 0.10 m: <b>1.39 m</b> of glass is shaded.</li>
<li>Bedroom 1 window, 1.45 m high: 1.39 / 1.45 = <b>96%</b> in the shade.</li>
<li>Kitchen window, 2.40 m high: 1.39 / 2.40 = <b>58%</b>. To cover it all, we would need an overhang of (2.40 + 0.10) / 1.865 = <b>1.34 m</b>.</li>
</ol></div>
<div class="col"><p>We keep 0.80 m. A 1.34 m canopy would be heavier, dearer and more exposed to the wind, and it would darken the kitchen. The price to pay: around 21 June, at noon, the bottom of the kitchen window stays in the sun, and the light reaches 54 cm into the room.</p></div>
{{{{rendu:ep03-nord}}}}
{{{{rendu:ep03-sud-midi}}}}'''),
dict(id='tampons', toc='East and west', titre='East and west: buffer rooms', html='''<div class="col"><p>At 4 pm, the sun is only 25 to 30° above the horizon. A canopy is almost useless. So on the low-sun sides we place the rooms where people spend little time: staircase, storage, bathrooms, laundry. These are <b>buffer rooms</b> (common practice).</p>
<ul class="lst">
<li><b>To the east:</b> the staircase and the private shower room, with no window on that side.</li>
<li><b>To the west:</b> the laundry and the bathroom. A single small window, 0.60 × 1.20 m, in the laundry.</li>
<li><b>The shaft, the hall and the wardrobe</b> add another layer between the staircase and the living rooms.</li>
</ul></div>'''),
dict(id='vent', toc='The wind', titre='The wind: opening a path for the air', html=f'''<div class="col"><p>Average humidity is 82 to 86%. Sweat dries poorly. What cools us is moving air. The prevailing wind comes from the south-south-west: we turn the short dimension of the house to it, only 8.25 m to cross (Furushio, p. 13).</p></div>
<figure class="fig"><img src="{_F}ep03-chemin-de-l-air.svg" alt="Plan of a flat: air enters through the south windows of the living room and leaves through the kitchen to the north, the two bedrooms have only one outside wall"><figcaption>In blue, the air flows through. In brown, it enters and leaves on the same side.</figcaption></figure>
<div class="col"><ul class="lst">
<li><b>Two outside walls for each living space</b> (Furushio, p. 14). The living room and kitchen open onto each other, with no partition: air goes from the street to the yard.</li>
<li><b>Staggered openings</b> rather than facing ones: the air sweeps the whole room. The window by the sofa is offset; the one by the dining table is not. And no partition right in front of a window.</li>
<li><b>In a tall space</b>, air enters low and leaves high (Furushio, p. 15). That is the job of the staircase screen.</li>
<li><b>Mosquito nets everywhere.</b> They slow the air, but without them everything is shut in the evening. Large openings make up for it.</li>
<li><b>In every case:</b> measure the wind on site, month by month. A tall neighbour can change everything.</li>
</ul></div>'''),
dict(id='pluie', toc='The rain', titre='The rain: level zero and the falls', html=f'''<div class="col"><p><b>Level ±0.00</b> is the finished floor of the ground storey. We set it above the street and above the highest possible water, even if the neighbour raises their land one day. So we record the level of the middle of the street and the high point of the plot in front of the house.</p></div>
<figure class="fig"><img src="{_F}ep03-niveau-et-pentes.svg" alt="Section of the ground: level zero above the highest water and the street, a 5% fall over 3 metres on each side, and roof water piped underground to the street gutter"><figcaption>The ground takes water away from the walls. Roof water has its own pipe: it goes round the house to the street.</figcaption></figure>
<div class="calc"><span>Worked example: the falls</span><ol>
<li>Around the house, 5% over 3 m (Furushio, pp. 59, 61 and 66): 3.00 × 0.05 = a <b>15 cm</b> drop.</li>
<li>On our sides there is only 2.28 m: 2.28 × 0.05 = <b>11 cm</b>.</li>
<li>On concrete, at least 2%: in front of the house, 6.00 × 0.02 = <b>12 cm</b> down to the street.</li>
<li>Roof and balcony under rain of 270 mm/h: 141.4 × 270 / 3,600 = <b>10.6 litres per second</b> to drain.</li>
</ol></div>
<div class="col"><ul class="lst">
<li><b>Roof water goes to the street</b>, through a buried pipe along each side of the house. Where people prefer to let it soak into their plot, they stay at least 3 m from the foundations (Furushio, p. 66). Either way, it never mixes with waste water.</li>
<li><b>Follow the water to the end.</b> It leaves in the natural direction of the slope. We check where it goes next: never onto the neighbour's land.</li>
<li><b>Little fill.</b> Imported soil always settles more than natural ground (Furushio, pp. 73 and 74). Our footings go down to 1.50 m, into natural ground. If the fill becomes thick, we compare a slab resting on the ground with a floor carried by the structure.</li>
<li><b>A steep plot?</b> Follow the ground with split levels or stilts, rather than creating a large platform (Furushio, p. 73).</li>
</ul></div>'''),
dict(id='toit', toc='The roof', titre='The volume and the roof', html=f'''<div class="col"><p>A simple volume, a few added elements, an entrance that can be seen: it costs less and is easier to maintain (Furushio, pp. 17 to 22). The house is a single rectangle, with a balcony and a terracotta screen.</p></div>
<figure class="fig"><img src="{_F}ep03-trois-toits.svg" alt="Three roofs: the gable roof sheds water best, the hip roof resists wind best, the flat roof gives a terrace but needs maintenance"><figcaption>No roof wins everywhere (Furushio, pp. 43 and 44).</figcaption></figure>
<div class="col"><p><b>A flat roof is not advised under heavy rain</b> (Furushio, p. 44): water lingers on it, and the slightest fault in the waterproofing becomes a leak. We keep it all the same, for the air conditioners, the solar panels and the same structure on every floor. Here is its price:</p>
<ul class="lst">
<li><b>A fall of 2%</b> at least (Furushio, pp. 52 to 57). Here, the water drops 16 cm towards the north.</li>
<li><b>Two rainwater pipes and two overflows.</b> If a leaf blocks a pipe, water comes out of the overflow, in plain sight, instead of rising.</li>
<li><b>Access</b>, for cleaning before each rainy season.</li>
<li><b>Insulation.</b> Without it, the roof adds about 2,100 W of heat to the top-floor living room. With it, less than 400 W (episode 13).</li>
</ul></div>
{{{{rendu:ep03-toit}}}}
<figure class="fig plan"><img src="/serie-r-plus-2/plans/A09-toit.svg" alt="Flat roof plan with its falls, two rainwater outlets, overflows and the hatch"><figcaption>The flat roof seen from above: falls, rainwater outlets and overflows.</figcaption></figure><figure class="fig plan"><img src="/serie-r-plus-2/plans/A08-facade-nord.svg" alt="North elevation with the canopies above the windows"><figcaption>The north elevation, on the yard side, with its 0.80 m canopies.</figcaption></figure>
<div class="note"><b>Overhangs and wind:</b> in a cyclone zone, a roof overhang should not exceed 45 cm, with a pitch close to 30° (Malviya, p. 131). Elsewhere, its fixing is calculated: the wind also pushes from below. Our balconies and canopies are in concrete, tied to the structure.</div>'''),
dict(id='defauts', toc='Weak points', titre='What works less well in our plan', html='''<div class="tbl"><table>
<tr><th>Weak point</th><th>What it causes</th><th>What we do</th></tr>
<tr><td>Bedrooms with a single outside wall</td><td>air does not flow through, especially with the door shut</td><td>grilles above the doors, ceiling fan</td></tr>
<tr><td>Air outlet smaller than the inlet: 2.9 m² against 7.2 m²</td><td>the books advise the opposite (Furushio, p. 14)</td><td>open the kitchen wide, leave the north doors open</td></tr>
<tr><td>West wall of bedroom 2 in the evening sun</td><td>the wall gives its heat back at night</td><td>light render, a shrub in the side passage, no window</td></tr>
<tr><td>Finished floor only 15 cm above the ground</td><td>little margin if the street is raised</td><td>raise ±0.00 if the street survey calls for it</td></tr>
<tr><td>Yard already full</td><td>little room for rainwater to soak in</td><td>rain goes to the street, calculated in episode 12</td></tr>
<tr><td>Front door on the east side</td><td>it cannot be seen from the street</td><td>a direct, lit path; the screen marks the staircase</td></tr>
</table></div>'''),
dict(id='retenir', toc='Key points', titre='Key points', html='''<ol class="steps">
<li><b>1</b><h3>Two sides to shade</h3><p>A 1.20 m balcony to the south, a 0.80 m canopy to the north. Overhang × tangent gives the shaded height.</p></li>
<li><b>2</b><h3>A path for the air</h3><p>The living room and kitchen let it through. The bedrooms do not: we help them.</p></li>
<li><b>3</b><h3>A path for the water</h3><p>±0.00 above the highest water, 5% over 3 m, 2% on the roof, and a discharge point we have checked.</p></li>
</ol>
<div class="col"><p>The house has its place. Episode 4 organises the rooms inside it.</p></div>'''),
],
sources=[
("Luis Furushio, Graphic Guide to Residential Design, 2024, pp. 6, 11, 13 to 22, 43, 44, 52 to 57, 59, 61, 66, 73 and 74", None),
("Bhupeshkumar Malviya, 07Sketches, The Essential Guide to Architecture and Interior Designing, 2024, pp. 131 and 189", None),
("F. Mayela, « Interconnexion entre confort thermique intérieur et extérieur dans la ville de Pointe-Noire », master's thesis, ENSA Normandie, 2024 (prevailing wind, path of the sun; in French)", _MAY),
("Climate to Travel, \"Climate of Pointe-Noire\" (average humidity)", _CLI),
("Sun altitudes: Core & Nexus astronomical calculation (latitude 4.8° south, declination 23.44°)", None),
],
liens=[("Key concept: the path of the sun", "/concepts/course-du-soleil/"), ("Key concept: natural ventilation", "/concepts/ventilation-naturelle/"), ("Episode 2: the rules and the permit", "/serie-r-plus-2/02-regles-et-permis-de-construire/"), ("Episode 4: organising the rooms", "/serie-r-plus-2/04-organiser-les-pieces/")],
rendus={'ep03-sud-midi': ("The south elevation at noon in December, windows in the shade of the balconies", "The south elevation at noon on 21 December: the balconies keep the windows in the shade."),
        'ep03-nord': ("The north elevation with its canopies above the windows", "The north elevation, on the yard side: a 0.80 m canopy above each window."),
        'ep03-toit': ("The flat roof seen from above, with its fall to the north", "The flat roof: a 2% fall to the north, two rainwater pipes and two overflows.")},
)
