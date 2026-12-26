# -*- coding: utf-8 -*-
import math as _m

def _diag():
    lat = -4.78
    def pos(d, H):
        phi, dd, h = map(_m.radians, (lat, d, H))
        alt = _m.asin(_m.sin(phi)*_m.sin(dd) + _m.cos(phi)*_m.cos(dd)*_m.cos(h))
        az = _m.atan2(-_m.sin(h), _m.tan(dd)*_m.cos(phi) - _m.sin(phi)*_m.cos(h))
        return _m.degrees(alt), _m.degrees(az) % 360
    cx, cy, R = 240, 180, 140
    def xy(a, z):
        r = R*(90-a)/90; t = _m.radians(z)
        return cx + r*_m.sin(t), cy - r*_m.cos(t)
    s = ['<svg viewBox="0 0 480 370" role="img" aria-label="Diagramme solaire de Pointe-Noire, latitude 4,8 degrés sud : le 21 juin le soleil passe au nord, à 62 degrés à midi ; aux équinoxes presque au zénith ; le 21 décembre au sud, à 71 degrés à midi">']
    for a in (0, 30, 60):
        r = R*(90-a)/90
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" class="ln thin"/>')
        if a: s.append(f'<text x="{cx+4}" y="{cy-r-4:.1f}" class="sk sm">{a}°</text>')
    s.append(f'<path class="ln thin" d="M{cx-R} {cy}H{cx+R}M{cx} {cy-R}V{cy+R}"/>')
    for lab, z in (('N', 0), ('E', 90), ('S', 180), ('O', 270)):
        x, y = xy(-14, z); s.append(f'<text x="{x:.1f}" y="{y+6:.1f}" class="lb s" text-anchor="middle">{lab}</text>')
    for nom, d, cl in (('21 juin', 23.44, 'lc thick'), ('équinoxes', 0.0, 'ln thick'), ('21 décembre', -23.44, 'lc thick dash')):
        H0 = _m.degrees(_m.acos(-_m.tan(_m.radians(lat))*_m.tan(_m.radians(d))))
        pts = [xy(*pos(d, -H0 + 2*H0*i/40)) for i in range(41)]
        s.append(f'<path class="{cl}" d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + '"/>')
        x, y = xy(*pos(d, 0)); s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" class="fy"/>')
    s.append('<text x="300" y="60" class="sk sm">21 juin : midi à 62° au nord</text>')
    s.append('<text x="292" y="196" class="sk sm">équinoxes : 85°</text>')
    s.append('<text x="292" y="318" class="sk sm">21 décembre : 71° au sud</text>')
    s.append('<text x="12" y="362" class="sk sm">Centre = zénith ; bord = horizon. Calcul Core &amp; Nexus, latitude 4,8° S.</text>')
    s.append('</svg>')
    return ''.join(s)

_DIAG = _diag()

EP = dict(
num=2, slug='02-soleil-vent-et-orientation', pole=7,
titre="Soleil, vent et orientation",
question="Comment placer un bâtiment pour qu'il reste frais sans climatiseur ?",
chapo="À Pointe-Noire, le soleil passe presque au-dessus de la tête et l'air est humide toute l'année. L'architecte oriente donc le bâtiment, choisit où ouvrir et où protéger, avant même de dessiner les pièces.",
hero_svg='''<svg viewBox="0 0 480 360" role="img" aria-label="Coupe d'un petit immeuble avec le soleil haut dans le ciel, un balcon qui fait de l'ombre sur la façade sud et le vent qui traverse les logements du sud vers le nord"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<path class="ln thick" d="M30 310H450"/>
<rect x="150" y="120" width="190" height="190" class="ln" fill="#fff"/>
<path class="ln" d="M150 183H340M150 246H340M146 120H344"/>
<rect x="110" y="179" width="40" height="7" class="fy"/><rect x="110" y="242" width="40" height="7" class="fy"/>
<path class="ln thin" d="M110 179V152M110 242V215"/>
<circle cx="70" cy="50" r="20" class="fy"/>
<path class="lc dash" d="M84 64L150 190M90 58L180 120"/>
<path class="lc" d="M30 218C90 210 200 214 330 208C370 206 400 200 440 190" marker-end="url(#ah)"/>
<text x="20" y="206" class="sk c">vent SSO</text>
<text x="350" y="150" class="sk sm">toiture :</text><text x="350" y="168" class="sk sm">la plus exposée</text>
<text x="60" y="300" class="sk sm">sud (rue)</text><text x="360" y="300" class="sk sm">nord</text>
<text x="40" y="140" class="sk sm">balcon = casquette</text>
</svg>''',
sections=[
dict(id='climat', toc='Le climat', titre='Le climat de Pointe-Noire en quelques chiffres', html='''<div class="col def">
<p>Pointe-Noire est sur la côte atlantique, à environ <b>4,8° au sud de l'équateur</b>. Trois données commandent la conception :</p>
<ul class="lst">
<li><b>Un air humide toute l'année</b> : l'humidité relative moyenne mensuelle tourne autour de 82 à 86 %. La sueur s'évapore mal ; ce qui rafraîchit le corps, c'est <b>l'air qui bouge</b>.</li>
<li><b>Un soleil haut</b> : à midi, il n'est jamais à moins de 60° au-dessus de l'horizon. C'est la <b>toiture</b> qui reçoit le plus de rayonnement, puis les façades <b>est et ouest</b> le matin et le soir, quand le soleil est bas.</li>
<li><b>Un vent dominant du sud-sud-ouest</b>, venu de l'océan, d'après la rose des vents citée dans le mémoire de F. Mayela (2024).</li>
</ul>
<div class="img"><span>L'image à retenir</span><p>Près de l'équateur, on se protège d'un soleil qui tombe d'en haut et qui frappe de côté le matin et le soir. On se rafraîchit en laissant passer le vent.</p></div>
</div>'''),
dict(id='soleil', toc='La course du soleil', titre='La course du soleil au-dessus de la parcelle', html='''<div class="col">
<p>Dans l'hémisphère sud, près de l'équateur, le soleil ne reste pas toujours au nord. De mars à septembre environ, il passe <b>au nord</b> ; de fin octobre à février, il passe <b>au sud</b>. Aux équinoxes, il est presque à la verticale à midi.</p>
</div>
<figure class="fig">''' + _DIAG + '''<figcaption>Course du soleil à Pointe-Noire aux dates clés (calcul astronomique Core &amp; Nexus pour la latitude 4,8° S, déclinaison ± 23,44°).</figcaption></figure>
<div class="tbl"><table>
<tr><th>Date</th><th>Hauteur à midi</th><th>Côté</th><th>Direction du lever</th><th>Durée du jour</th></tr>
<tr><td>21 juin</td><td class="n">61,8°</td><td>nord</td><td class="n">66° (est-nord-est)</td><td class="n">11 h 43</td></tr>
<tr><td>21 mars et 23 septembre</td><td class="n">85,2°</td><td>nord (presque zénith)</td><td class="n">90° (plein est)</td><td class="n">12 h 00</td></tr>
<tr><td>21 décembre</td><td class="n">71,3°</td><td>sud</td><td class="n">114° (est-sud-est)</td><td class="n">12 h 17</td></tr>
</table></div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>Hauteur du soleil à midi : h = 90° − |φ − δ|, avec φ la latitude (−4,8°) et δ la déclinaison du soleil.</li>
<li>Le 21 juin, δ = +23,44° : h = 90 − |−4,78 − 23,44| = 90 − 28,22 = <b>61,8°</b>, soleil au nord.</li>
<li>Le 21 décembre, δ = −23,44° : h = 90 − |−4,78 + 23,44| = 90 − 18,66 = <b>71,3°</b>, soleil au sud.</li>
<li>La durée du jour varie très peu (de 11 h 43 à 12 h 17) : il fait jour à peu près de 6 h à 18 h toute l'année.</li>
</ol></div>'''),
dict(id='orientation', toc="L'orientation", titre="L'orientation : grandes façades au nord et au sud", html='''<div class="col">
<p>Puisque le soleil est haut à midi, une façade nord ou sud se protège facilement avec un simple débord horizontal (balcon, casquette, débord de toiture). En revanche, le soleil du matin et du soir arrive presque à l'horizontale sur les façades <b>est et ouest</b> : un débord horizontal n'y sert presque à rien.</p>
<ol class="meth">
<li><b>Allonger le bâtiment d'est en ouest</b><p>Notre immeuble fait 15,45 m d'est en ouest et 8,25 m du nord au sud. Les longues façades regardent la rue (sud) et la cour (nord) ; les pignons est et ouest, courts, reçoivent le soleil bas.</p></li>
<li><b>Ouvrir peu à l'est et à l'ouest</b><p>Sur les pignons, seulement la fenêtre de la cuisine à l'ouest, protégée par un <b>brise-soleil vertical</b>, et la claustra de la cage d'escalier à l'est.</p></li>
<li><b>Ombrer le sud par le balcon</b><p>Le balcon de 1,20 m en porte-à-faux devant la cuisine et le séjour fait de l'ombre sur les baies de l'étage du dessous, de fin octobre à février, quand le soleil passe au sud.</p></li>
<li><b>Ombrer le nord par un débord</b><p>Le soleil passe au nord une bonne partie de l'année. Un débord de dalle de 0,50 m au-dessus des fenêtres des chambres ombre au moins la moitié haute du vitrage à midi, et toute la fenêtre avec 0,80 m (voir le calcul). C'est un ajout recommandé au projet, peu coûteux s'il est prévu dès le plan de coffrage.</p></li>
<li><b>Protéger la toiture</b><p>La terrasse reçoit le soleil le plus fort. Le dernier étage est le plus chaud : on y soigne la protection (gravillons clairs, et si le budget le permet un isolant sous l'étanchéité).</p></li>
</ol>
</div>
<div class="calc"><span>Exemple de calcul : jusqu'où descend l'ombre d'un débord ?</span><ol>
<li>Un débord de profondeur p, éclairé par un soleil de face à la hauteur h, ombre la façade sur une hauteur d = p × tan h, mesurée sous le débord.</li>
<li>Balcon sud (p = 1,20 m), le 21 décembre à midi (h = 71,3°) : d = 1,20 × tan 71,3° = 1,20 × 2,95 ≈ <b>3,5 m</b>. Toute la baie de l'étage du dessous (2,20 m de haut) est à l'ombre.</li>
<li>Débord nord (p = 0,50 m), le 21 juin à midi (h = 61,8°) : d = 0,50 × tan 61,8° = 0,50 × 1,87 ≈ <b>0,93 m</b>. Avec une fenêtre de chambre de 1,20 m de haut dont le haut est 0,30 m sous le débord, l'ombre couvre 0,63 m de vitrage, soit un peu plus de la moitié haute. Un débord de 0,80 m ombrerait toute la fenêtre (0,80 × 1,87 ≈ 1,50 m).</li>
<li>Le matin ou le soir, le soleil est plus bas et plus de côté : ce calcul simple ne vaut qu'autour de midi. Un logiciel (épisode 5) trace l'ombre heure par heure.</li>
</ol></div>'''),
dict(id='vent', toc='Le vent', titre="Le vent : faire traverser l'air", html='''<div class="col">
<p>Avec un air aussi humide, le premier rafraîchissement est la <b>ventilation traversante</b> : une ouverture du côté où arrive le vent, une autre du côté opposé, et un chemin dégagé entre les deux.</p>
<ul class="lst">
<li><b>Entrée au sud, sortie au nord</b> : le vent du sud-sud-ouest arrive sur la façade sud. Le séjour (au sud) et les chambres (au nord) se répondent à travers le logement par le couloir.</li>
<li><b>Des portes intérieures qu'on peut laisser ouvertes</b>, avec des impostes ou des grilles au-dessus, pour garder l'air en mouvement même porte fermée.</li>
<li><b>L'effet de cheminée dans l'escalier</b> : la claustra de la cage d'escalier laisse sortir en haut l'air chaud qui monte.</li>
<li><b>Des moustiquaires</b> sur toutes les fenêtres, sinon les habitants les ferment la nuit et toute la stratégie tombe.</li>
<li><b>Des pièces humides ventilées</b> : salle de bains, salle d'eau et cuisine ont une fenêtre ou une bouche d'extraction (épisode 12).</li>
</ul>
<div class="note"><b>À vérifier sur place :</b> la direction et la force du vent dépendent du quartier (bâtiments voisins, arbres, relief). L'architecte observe le terrain avant de figer les ouvertures.</div>
</div>'''),
dict(id='materiaux', toc='Les matériaux', titre='Les murs, les couleurs et la végétation', html='''<div class="col">
<p>Les logements de Pointe-Noire sont souvent en parpaings de ciment non isolés. Le mémoire de F. Mayela (2024) relève que la chaleur met environ cinq heures à traverser ces murs : la chaleur de l'après-midi ressort le soir à l'intérieur. On limite donc la chaleur qui entre :</p>
<ul class="lst">
<li><b>Des enduits et peintures de couleur claire</b> sur les façades exposées et sur la terrasse, qui renvoient une partie du rayonnement.</li>
<li><b>De l'ombre sur les murs</b> eux-mêmes : débords, arbres d'ombrage dans la cour arrière et le long des pignons.</li>
<li><b>Une cour plantée plutôt que bétonnée</b> : le sol en terre et la végétation chauffent moins l'air qui entre par les fenêtres nord.</li>
</ul>
</div>'''),
dict(id='ecarts', toc='Les écarts', titre='Ce qui change sous d’autres latitudes', html='''<div class="tbl"><table>
<tr><th></th><th>Pointe-Noire (4,8° S)</th><th>Paris (48,9° N)</th><th>Houston (29,8° N)</th></tr>
<tr><td>Hauteur du soleil à midi en été</td><td class="n">62 à 85°</td><td class="n">≈ 65°</td><td class="n">≈ 84°</td></tr>
<tr><td>Hauteur du soleil à midi en hiver</td><td class="n">≈ 71° (au sud)</td><td class="n">≈ 18°</td><td class="n">≈ 37°</td></tr>
<tr><td>Façade à privilégier pour les vitrages</td><td>nord et sud, protégées par des débords</td><td>sud, pour capter le soleil d'hiver</td><td>nord et sud, protégées</td></tr>
<tr><td>Priorité</td><td>ombre et ventilation</td><td>isolation et soleil d'hiver</td><td>ombre et climatisation</td></tr>
</table></div>
<div class="col"><p>Les hauteurs de Paris et Houston sont calculées avec la même formule (90° − |φ − δ|). En Europe, on cherche à faire entrer le soleil d'hiver ; à Pointe-Noire, on cherche à l'arrêter toute l'année.</p></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Un soleil qui tombe d'en haut</h3><p>La toiture d'abord, puis l'est et l'ouest le matin et le soir. Grandes façades au nord et au sud, pignons courts à l'est et à l'ouest.</p></li>
<li><b>2</b><h3>Des débords bien dimensionnés</h3><p>Balcon de 1,20 m au sud, débord de 0,50 m au nord, brise-soleil vertical à l'ouest : d = p × tan h donne la hauteur ombrée.</p></li>
<li><b>3</b><h3>De l'air qui traverse</h3><p>Ouvertures face au vent du sud-sud-ouest et sorties au nord, portes avec impostes, cheminée dans l'escalier, moustiquaires.</p></li>
</ol>
<div class="note"><b>Document pédagogique.</b> Les données de vent et de climat sont des ordres de grandeur. Un projet réel s'appuie sur les données météorologiques locales et sur une simulation thermique quand l'enjeu le justifie.</div>'''),
],
sources=[
("F. Mayela, « Interconnexion entre confort thermique intérieur et extérieur dans la ville de Pointe-Noire », mémoire, ENSA Normandie, 2024 (vents dominants du sud-sud-ouest, soleil au nord, murs en parpaing, déphasage)", "https://dumas.ccsd.cnrs.fr/dumas-04793492v1/file/2024487MAYELA_Ferdye.pdf"),
("Climate to Travel, « Climat de Pointe-Noire » (humidité relative et pluviométrie moyennes)", "https://www.climatestotravel.com/climate/congo/pointe-noire"),
("Hauteurs du soleil, directions du lever et durées du jour : calcul astronomique Core & Nexus (latitude 4,78° S, déclinaison ± 23,44°, sans réfraction)", None),
],
liens=[("Concept clé : la ventilation naturelle", "/concepts/ventilation-naturelle/"), ("Épisode 1 : le projet et la parcelle", "/serie-r-plus-2/01-le-projet-et-la-parcelle/"), ("Le pôle Architecture", "/poles/architecture/")],
fichiers=[],
post=dict(citation="L'architecture est le jeu savant, correct et magnifique des volumes assemblés sous la lumière.", auteur="Le Corbusier", qualite="architecte",
          source="Vers une architecture, Paris, Crès, 1923, chapitre « Trois rappels à MM. les architectes : le volume »", url_source=None, traduit=False, langue="français",
          texte="☀️ *Série · Concevoir un R+2* (épisode 2 sur 13)\n\nÀ 4,8° de l'équateur, le soleil passe au nord une partie de l'année et au sud l'autre partie. Comment garder un immeuble frais sans climatiser partout ?\n\n✅ grandes façades au nord et au sud, pignons courts à l'est et à l'ouest\n✅ un balcon de 1,20 m qui fait de l'ombre : d = p × tan h\n✅ l'air qui traverse, du sud vers le nord\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/02-soleil-vent-et-orientation/"),
)

# ------------------------------------------------------------------ version anglaise
EP['liens'].insert(0, ("Concept clé : la course du soleil", "/concepts/course-du-soleil/"))

def _tr(s, *r):
    for a, b in r:
        assert a in s, a
        s = s.replace(a, b)
    return s

_DIAG_EN = _tr(_DIAG,
 ("Diagramme solaire de Pointe-Noire, latitude 4,8 degrés sud : le 21 juin le soleil passe au nord, à 62 degrés à midi ; aux équinoxes presque au zénith ; le 21 décembre au sud, à 71 degrés à midi",
  "Sun path diagram for Pointe-Noire, latitude 4.8 degrees south: on 21 June the sun passes to the north, at 62 degrees at noon; at the equinoxes almost at the zenith; on 21 December to the south, at 71 degrees at noon"),
 ('text-anchor="middle">O</text>', 'text-anchor="middle">W</text>'),
 ('21 juin : midi à 62° au nord', '21 June: noon at 62°, north'), ('équinoxes : 85°', 'equinoxes: 85°'), ('21 décembre : 71° au sud', '21 December: 71°, south'),
 ('Centre = zénith ; bord = horizon. Calcul Core &amp; Nexus, latitude 4,8° S.', 'Centre = zenith; edge = horizon. Core &amp; Nexus calculation, latitude 4.8° S.'))

EP['en'] = dict(
titre="Sun, wind and orientation",
question="How should a building be placed so that it stays cool without air conditioning?",
chapo="In Pointe-Noire, the sun passes almost overhead and the air is humid all year round. So the architect orients the building, and chooses where to open and where to protect, before even drawing the rooms.",
hero_svg=_tr(EP['hero_svg'],
 ("Coupe d'un petit immeuble avec le soleil haut dans le ciel, un balcon qui fait de l'ombre sur la façade sud et le vent qui traverse les logements du sud vers le nord", "Section through a small building with the sun high in the sky, a balcony shading the south facade and the wind crossing the flats from south to north"),
 ('>vent SSO<', '>SSW wind<'), ('>toiture :<', '>roof:<'), ('>la plus exposée<', '>most exposed<'), ('>sud (rue)<', '>south (street)<'), ('>nord<', '>north<'), ('>balcon = casquette<', '>balcony = sunshade<')),
sections=[
dict(id='climat', toc='The climate', titre='The climate of Pointe-Noire in a few figures', html='''<div class="col def">
<p>Pointe-Noire lies on the Atlantic coast, about <b>4.8° south of the equator</b>. Three facts drive the design:</p>
<ul class="lst">
<li><b>Humid air all year round</b>: the monthly average relative humidity is around 82 to 86%. Sweat evaporates poorly; what cools the body is <b>moving air</b>.</li>
<li><b>A high sun</b>: at noon it is never less than 60° above the horizon. The <b>roof</b> receives the most radiation, followed by the <b>east and west</b> facades in the morning and evening, when the sun is low.</li>
<li><b>A prevailing south-south-westerly wind</b> from the ocean, according to the wind rose quoted in F. Mayela's thesis (2024).</li>
</ul>
<div class="img"><span>The picture to remember</span><p>Near the equator, you protect yourself from a sun that beats down from above and strikes from the side in the morning and evening. You cool down by letting the wind through.</p></div>
</div>'''),
dict(id='soleil', toc='The path of the sun', titre='The path of the sun above the plot', html='''<div class="col">
<p>In the southern hemisphere, near the equator, the sun does not always stay to the north. From about March to September it passes <b>to the north</b>; from late October to February it passes <b>to the south</b>. At the equinoxes it is almost overhead at noon.</p>
</div>
<figure class="fig">''' + _DIAG_EN + '''<figcaption>Path of the sun in Pointe-Noire on the key dates (Core &amp; Nexus astronomical calculation for latitude 4.8° S, declination ± 23.44°).</figcaption></figure>
<div class="tbl"><table>
<tr><th>Date</th><th>Noon altitude</th><th>Side</th><th>Sunrise direction</th><th>Day length</th></tr>
<tr><td>21 June</td><td class="n">61.8°</td><td>north</td><td class="n">66° (east-north-east)</td><td class="n">11 h 43</td></tr>
<tr><td>21 March and 23 September</td><td class="n">85.2°</td><td>north (almost zenith)</td><td class="n">90° (due east)</td><td class="n">12 h 00</td></tr>
<tr><td>21 December</td><td class="n">71.3°</td><td>south</td><td class="n">114° (east-south-east)</td><td class="n">12 h 17</td></tr>
</table></div>
<div class="calc"><span>Worked example</span><ol>
<li>Altitude of the sun at noon: h = 90° − |φ − δ|, where φ is the latitude (−4.8°) and δ the declination of the sun.</li>
<li>On 21 June, δ = +23.44°: h = 90 − |−4.78 − 23.44| = 90 − 28.22 = <b>61.8°</b>, sun to the north.</li>
<li>On 21 December, δ = −23.44°: h = 90 − |−4.78 + 23.44| = 90 − 18.66 = <b>71.3°</b>, sun to the south.</li>
<li>Day length varies very little (from 11 h 43 to 12 h 17): it is light from about 6 am to 6 pm all year round.</li>
</ol></div>'''),
dict(id='orientation', toc='Orientation', titre='Orientation: long facades facing north and south', html='''<div class="col">
<p>Because the sun is high at noon, a north or south facade is easily protected by a simple horizontal overhang (balcony, canopy, roof overhang). The morning and evening sun, however, strikes the <b>east and west</b> facades almost horizontally: a horizontal overhang is of almost no use there.</p>
<ol class="meth">
<li><b>Stretch the building from east to west</b><p>Our building measures 15.45 m from east to west and 8.25 m from north to south. The long facades face the street (south) and the yard (north); the short east and west end walls take the low sun.</p></li>
<li><b>Open little to the east and west</b><p>On the end walls there is only the kitchen window to the west, protected by a <b>vertical sunshade</b>, and the openwork screen of the staircase to the east.</p></li>
<li><b>Shade the south with the balcony</b><p>The 1.20 m cantilevered balcony in front of the kitchen and living room shades the openings of the floor below from late October to February, when the sun passes to the south.</p></li>
<li><b>Shade the north with an overhang</b><p>The sun passes to the north for a good part of the year. A 0.50 m slab overhang above the bedroom windows shades at least the upper half of the glazing at noon, and the whole window with 0.80 m (see the calculation). It is a recommended addition to the project, inexpensive if planned from the formwork drawing onwards.</p></li>
<li><b>Protect the roof</b><p>The flat roof takes the strongest sun. The top floor is the hottest: its protection needs care (light-coloured gravel and, if the budget allows, insulation under the waterproofing).</p></li>
</ol>
</div>
<div class="calc"><span>Worked example: how far down does the shade of an overhang reach?</span><ol>
<li>An overhang of depth p, lit by the sun straight ahead at altitude h, shades the facade over a height d = p × tan h, measured below the overhang.</li>
<li>South balcony (p = 1.20 m), on 21 December at noon (h = 71.3°): d = 1.20 × tan 71.3° = 1.20 × 2.95 ≈ <b>3.5 m</b>. The whole opening of the floor below (2.20 m high) is in the shade.</li>
<li>North overhang (p = 0.50 m), on 21 June at noon (h = 61.8°): d = 0.50 × tan 61.8° = 0.50 × 1.87 ≈ <b>0.93 m</b>. With a bedroom window 1.20 m high whose top is 0.30 m below the overhang, the shade covers 0.63 m of glazing, just over the upper half. A 0.80 m overhang would shade the whole window (0.80 × 1.87 ≈ 1.50 m).</li>
<li>In the morning or evening the sun is lower and more to the side: this simple calculation is only valid around noon. Software (episode 5) plots the shade hour by hour.</li>
</ol></div>'''),
dict(id='vent', toc='The wind', titre='The wind: letting air cross the building', html='''<div class="col">
<p>With air this humid, the first way to cool down is <b>cross ventilation</b>: an opening on the side the wind comes from, another on the opposite side, and a clear path between the two.</p>
<ul class="lst">
<li><b>In from the south, out to the north</b>: the south-south-westerly wind reaches the south facade. The living room (south) and the bedrooms (north) face each other across the flat through the corridor.</li>
<li><b>Internal doors that can be left open</b>, with transoms or grilles above them, to keep the air moving even when the door is closed.</li>
<li><b>The stack effect in the staircase</b>: the openwork screen of the stairwell lets the rising hot air escape at the top.</li>
<li><b>Mosquito nets</b> on every window, otherwise the residents close them at night and the whole strategy collapses.</li>
<li><b>Ventilated wet rooms</b>: bathroom, shower room and kitchen have a window or an extract vent (episode 12).</li>
</ul>
<div class="note"><b>To check on site:</b> the direction and strength of the wind depend on the neighbourhood (nearby buildings, trees, terrain). The architect observes the plot before fixing the openings.</div>
</div>'''),
dict(id='materiaux', toc='Materials', titre='Walls, colours and planting', html='''<div class="col">
<p>Homes in Pointe-Noire are often built of uninsulated cement blocks. F. Mayela's thesis (2024) notes that heat takes about five hours to cross these walls: the afternoon heat comes out indoors in the evening. So we limit the heat that gets in:</p>
<ul class="lst">
<li><b>Light-coloured renders and paints</b> on the exposed facades and on the flat roof, which reflect part of the radiation.</li>
<li><b>Shade on the walls</b> themselves: overhangs, shade trees in the back yard and along the end walls.</li>
<li><b>A planted yard rather than a concrete one</b>: bare earth and vegetation heat the air entering through the north windows less.</li>
</ul>
</div>'''),
dict(id='ecarts', toc='Differences', titre='What changes at other latitudes', html='''<div class="tbl"><table>
<tr><th></th><th>Pointe-Noire (4.8° S)</th><th>Paris (48.9° N)</th><th>Houston (29.8° N)</th></tr>
<tr><td>Noon altitude of the sun in summer</td><td class="n">62 to 85°</td><td class="n">≈ 65°</td><td class="n">≈ 84°</td></tr>
<tr><td>Noon altitude of the sun in winter</td><td class="n">≈ 71° (to the south)</td><td class="n">≈ 18°</td><td class="n">≈ 37°</td></tr>
<tr><td>Best facade for glazing</td><td>north and south, protected by overhangs</td><td>south, to capture the winter sun</td><td>north and south, protected</td></tr>
<tr><td>Priority</td><td>shade and ventilation</td><td>insulation and winter sun</td><td>shade and air conditioning</td></tr>
</table></div>
<div class="col"><p>The altitudes for Paris and Houston are calculated with the same formula (90° − |φ − δ|). In Europe, the aim is to let the winter sun in; in Pointe-Noire, it is to keep it out all year round.</p></div>'''),
dict(id='retenir', toc='Key points', titre='Key points', html='''<ol class="steps">
<li><b>1</b><h3>A sun that beats down from above</h3><p>The roof first, then the east and west in the morning and evening. Long facades to the north and south, short end walls to the east and west.</p></li>
<li><b>2</b><h3>Well-sized overhangs</h3><p>A 1.20 m balcony to the south, a 0.50 m overhang to the north, a vertical sunshade to the west: d = p × tan h gives the shaded height.</p></li>
<li><b>3</b><h3>Air that crosses the building</h3><p>Openings facing the south-south-westerly wind and outlets to the north, doors with transoms, a stack effect in the staircase, mosquito nets.</p></li>
</ol>
<div class="note"><b>Teaching material.</b> The wind and climate data are orders of magnitude. A real project relies on local weather data and, when the stakes justify it, on a thermal simulation.</div>'''),
],
sources=[
("F. Mayela, « Interconnexion entre confort thermique intérieur et extérieur dans la ville de Pointe-Noire », master's thesis, ENSA Normandie, 2024 (prevailing south-south-westerly winds, sun to the north, block walls, thermal lag; in French)", "https://dumas.ccsd.cnrs.fr/dumas-04793492v1/file/2024487MAYELA_Ferdye.pdf"),
("Climate to Travel, \"Climate of Pointe-Noire\" (average relative humidity and rainfall)", "https://www.climatestotravel.com/climate/congo/pointe-noire"),
("Sun altitudes, sunrise directions and day lengths: Core & Nexus astronomical calculation (latitude 4.78° S, declination ± 23.44°, without refraction)", None),
],
liens=[("Key concept: the path of the sun", "/concepts/course-du-soleil/"), ("Key concept: natural ventilation", "/concepts/ventilation-naturelle/"), ("Episode 1: the project and the plot", "/serie-r-plus-2/01-le-projet-et-la-parcelle/"), ("Division 07 · Architecture", "/poles/architecture/")],
)
