# -*- coding: utf-8 -*-
EP = dict(
num=1, slug='01-le-projet-et-la-parcelle', pole=7,
titre="Le projet et la parcelle",
question="Que peut-on construire sur une parcelle de 500 m² en ville ?",
chapo="Premier épisode de la série : un propriétaire de Pointe-Noire veut un petit immeuble de trois logements. Avant de dessiner une seule pièce, l'architecte lit la parcelle, les règles de la ville et le programme.",
hero_svg='''<svg viewBox="0 0 480 360" role="img" aria-label="Une parcelle de 20 par 25 mètres vue du dessus, avec la rue au sud, le bâtiment en retrait de 6 mètres et les reculs de 2 mètres sur les côtés"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<rect x="110" y="20" width="200" height="250" class="ln" fill="#fff"/>
<rect x="133" y="113" width="154" height="83" class="bx"/>
<rect x="133" y="196" width="114" height="12" class="fy" opacity=".55"/>
<path class="ln dash" d="M110 210H310M128 20V270M292 20V270"/>
<path class="ln thick" d="M60 300H420"/><text x="240" y="325" class="sk" text-anchor="middle">la rue, au sud</text>
<path class="ln" d="M330 270V20" marker-start="url(#ah)" marker-end="url(#ah)"/><text x="340" y="150" class="lb s">25 m</text>
<path class="ln" d="M110 285H310" marker-start="url(#ah)" marker-end="url(#ah)"/><text x="196" y="282" class="lb s">20 m</text>
<text x="210" y="160" class="lb s" text-anchor="middle">R+2</text>
<text x="210" y="180" class="sk sm" text-anchor="middle">3 logements</text>
<text x="40" y="232" class="sk c">recul 6 m</text><text x="40" y="256" class="sk sm">(4 m minimum)</text>
<path class="lc" d="M296 246C330 238 360 230 395 205" marker-end="url(#ah)"/><text x="355" y="252" class="sk c">vent SSO</text>
<path class="ln" d="M430 70V30" marker-end="url(#ah)"/><text x="425" y="88" class="lb s">N</text>
</svg>''',
sections=[
dict(id='programme', toc='Le programme', titre='Le programme : ce que veut le propriétaire', html='''<div class="col def">
<p>Tout projet commence par un <b>programme</b> : la liste de ce que le maître d'ouvrage (le client) attend. Ici, un propriétaire de Pointe-Noire veut construire un petit <b>immeuble de rapport</b> : trois appartements à louer, un par niveau, sur une parcelle qu'il possède en ville.</p>
<ul class="lst">
<li><b>Trois logements F3</b> : un séjour, une cuisine, deux chambres, une salle de bains, une salle d'eau, une buanderie, environ 100 m² chacun.</li>
<li><b>Un escalier commun</b> pour desservir les étages, sans ascenseur (bâtiment bas).</li>
<li><b>Du confort sans climatiser partout</b> : des pièces fraîches et ventilées, parce que l'électricité coûte cher et que le réseau a des coupures.</li>
<li><b>Une réserve d'eau</b> pour les coupures du réseau, et un assainissement autonome (fosse septique) s'il n'y a pas d'égout.</li>
<li><b>Du stationnement</b> pour les locataires.</li>
<li><b>Un budget maîtrisé</b> : une structure simple en béton armé, que les entreprises locales savent bien construire.</li>
</ul>
<div class="img"><span>L'image à retenir</span><p>Le programme, c'est la commande. Le terrain et les règles de la ville disent ensuite ce qu'il est possible de faire de cette commande.</p></div>
</div>'''),
dict(id='parcelle', toc='La parcelle', titre='La parcelle : 20 × 25 m en ville', html='''<div class="col">
<p>Les parcelles urbaines vendues à Pointe-Noire font souvent 400 à 600 m², et l'on rencontre fréquemment le format « 20 sur 25 » (500 m²), d'après les annonces publiques. Nous prenons donc une parcelle de <b>20 m de façade sur 25 m de profondeur</b>, plate, desservie par une rue au <b>sud</b>.</p>
<p>Avant tout dessin, l'architecte relève ce que la parcelle impose :</p>
<ol class="meth">
<li><b>Les accès</b><p>Une parcelle à bâtir doit être desservie par une voie qui permet l'intervention des secours (loi congolaise n° 6-2019, article 4).</p></li>
<li><b>Les réseaux</b><p>Un logement doit avoir l'eau potable et l'électricité, et un assainissement qui évite de rejeter les eaux usées en surface (article 5). On repère donc le compteur d'eau, la ligne électrique et l'existence ou non d'un égout.</p></li>
<li><b>Le sol</b><p>À Pointe-Noire, de nombreux terrains sont sableux. La nature exacte du sol, sa portance et la présence d'eau ne se devinent pas : il faut une étude géotechnique. Elle conditionne les fondations (épisode 9).</p></li>
<li><b>Le soleil et le vent</b><p>Le vent dominant vient du sud-sud-ouest et le soleil passe au nord une partie de l'année, car la ville est dans l'hémisphère sud, près de l'équateur. Ces deux données orientent tout le projet (épisode 2).</p></li>
<li><b>Le voisinage</b><p>Hauteur des maisons voisines, vues, bruit de la rue, arbres à garder : ils guident l'implantation et la place des fenêtres.</p></li>
</ol>
</div>'''),
dict(id='regles', toc='Les règles', titre="Les règles d'urbanisme qui s'appliquent", html='''<div class="col">
<p>Au Congo, le cadre général est le <b>code de l'urbanisme et de la construction</b> (loi n° 6-2019 du 5 mars 2019). Les documents d'urbanisme de chaque ville (plan local d'urbanisme, cahier des charges d'un lotissement) peuvent ajouter des règles, par exemple sur la densité ou l'aspect des façades (article 9). Il faut donc toujours les demander à la mairie : les règles changent d'une commune et d'un quartier à l'autre.</p>
</div>
<div class="tbl"><table>
<tr><th>Règle (loi n° 6-2019)</th><th>Ce qu'elle impose</th><th>Notre projet</th><th>Vérification</th></tr>
<tr><td>Art. 6 : recul sur la voie publique</td><td class="n">≥ 4,00 m</td><td class="n">6,00 m (balcon à 4,80 m)</td><td><span class="ok">OK</span></td></tr>
<tr><td>Art. 6 : recul sur les limites séparatives</td><td class="n">≥ 2,00 m</td><td class="n">2,28 m à l'est et à l'ouest ; 10,75 m au fond</td><td><span class="ok">OK</span></td></tr>
<tr><td>Art. 8 : vues sur le voisin</td><td>règles du code civil</td><td>fenêtres latérales réduites, ouvertures principales au sud et au nord</td><td><span class="ok">OK</span></td></tr>
<tr><td>Art. 20 : bande littorale</td><td>inconstructible sur 100 m</td><td>parcelle en ville, hors littoral (à vérifier pour chaque terrain)</td><td><span class="ok">OK</span></td></tr>
<tr><td>Art. 212 : stationnement et accès des personnes handicapées</td><td>à prendre en compte pour obtenir le permis</td><td>3 places devant le bâtiment, accès de plain-pied au RDC</td><td><span class="ok">OK</span></td></tr>
<tr><td>Art. 9 : densité</td><td>fixée par les documents d'urbanisme locaux</td><td>emprise 26 % de la parcelle</td><td>à vérifier en mairie</td></tr>
</table></div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>Largeur disponible entre les reculs latéraux : 20,00 − 2 × 2,00 = <b>16,00 m</b>. Le bâtiment fait 15,45 m hors tout : il tient, avec 2,28 m de chaque côté.</li>
<li>Profondeur disponible : 25,00 − 4,00 (recul sur rue) − 2,00 (recul au fond) = <b>19,00 m</b>. Le bâtiment fait 8,25 m, plus un balcon de 1,20 m.</li>
<li>Emprise au sol : 15,45 × 8,25 ≈ <b>127 m²</b>, soit 127 / 500 ≈ <b>26 %</b> de la parcelle.</li>
<li>Surface de plancher sur trois niveaux : 3 × 127 ≈ <b>382 m²</b>, dont environ 3 × 98 = 294 m² habitables (le reste : murs, escalier, gaines).</li>
</ol></div>'''),
dict(id='implantation', toc="L'implantation", titre="L'implantation : le plan de masse", html='''<div class="col">
<p>Le <b>plan de masse</b> place le bâtiment sur la parcelle. Ici, le volume est posé en long, parallèle à la rue, avec ses grandes façades au sud et au nord : ce sont les façades les plus faciles à protéger du soleil, et la façade sud reçoit le vent dominant (épisode 2).</p>
<ul class="lst">
<li><b>Devant (sud) :</b> une bande de 6 m pour trois places de stationnement et l'entrée ; les balcons des étages font de l'ombre sur le rez-de-chaussée.</li>
<li><b>Sur le côté est :</b> un passage de 2,28 m pour l'accès piéton à l'escalier commun, séparé des voitures.</li>
<li><b>Derrière (nord) :</b> une cour de 10,75 m avec la réserve d'eau (bâche), la fosse septique loin des logements, et des arbres d'ombrage.</li>
</ul>
</div>
<figure class="fig"><img src="/serie-r-plus-2/plans/A01-plan-de-masse.svg" alt="Plan de masse : parcelle de 20 par 25 mètres, bâtiment de 15,45 par 8,25 mètres à 6 mètres de la rue, stationnement devant, bâche à eau et fosse septique dans la cour arrière"><figcaption>Plan de masse de la parcelle (planche A01). Les reculs respectent l'article 6 de la loi n° 6-2019.</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/A01-plan-de-masse.pdf"><b>Plan de masse (PDF A3)</b><span>Planche A01 · échelle 1/200</span></a></div>'''),
dict(id='permis', toc='Le permis', titre='Ce que le projet devra obtenir', html='''<div class="col">
<p>Un immeuble à étages relève, au Congo, du <b>permis de construire de catégorie II</b> (article 202 : constructions à plus d'un niveau). Trois conséquences dès le départ :</p>
<ul class="lst">
<li><b>Un architecte inscrit à l'Ordre</b> doit établir le projet architectural (articles 11 et 203 de la loi n° 6-2019, et loi n° 10-2025 sur la profession d'architecte, article 40). Seules les constructions en rez-de-chaussée de moins de 100 m², simples, en sont dispensées.</li>
<li><b>Un contrôle technique</b> est obligatoire pour tout bâtiment qui comporte au moins un étage (article 14).</li>
<li><b>Un certificat de conformité</b> est nécessaire avant d'occuper le bâtiment, avec l'attestation du bureau d'études qui a suivi les travaux (articles 215 et 217).</li>
</ul>
<p>Les pièces du dossier, les phases de la mission de l'architecte et la comparaison avec le Cameroun, la France et les États-Unis font l'objet de l'épisode 4.</p>
</div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Le programme d'abord</h3><p>Trois F3 à louer, un escalier commun, de la fraîcheur sans climatiser partout, de l'eau en réserve.</p></li>
<li><b>2</b><h3>La parcelle et les règles ensuite</h3><p>Reculs de 4 m sur la rue et 2 m sur les côtés (loi n° 6-2019), accès des secours, réseaux, sol, soleil et vent.</p></li>
<li><b>3</b><h3>Le plan de masse en résultat</h3><p>Un volume de 15,45 × 8,25 m posé parallèle à la rue, 26 % d'emprise, stationnement devant, cour derrière.</p></li>
</ol>
<div class="note"><b>Document pédagogique.</b> Les règles locales (plan d'urbanisme, lotissement) peuvent ajouter des contraintes : elles se demandent à la mairie. Un projet réel est conçu par un architecte inscrit et calculé par un ingénieur, avec une étude de sol.</div>'''),
],
sources=[
("Loi n° 6-2019 du 5 mars 2019 portant code de l'urbanisme et de la construction (République du Congo), articles 4 à 9, 11, 14, 20, 202, 203, 212, 215, 217", "https://www.unicongo.cg/wp-content/uploads/2023/03/Loi-n%C2%B06-2019-du-5-mars-2019-portant-Code-de-l_urbanisme-et-de-la-construction.pdf"),
("Loi n° 10-2025 du 28 mai 2025 relative au titre, à l'exercice de la profession d'architecte et à l'architecture en République du Congo, articles 40 et 41", "https://www.sgg.cg/textes-officiels/lois/2025/congo-loi-2025-10.pdf"),
("F. Mayela, « Interconnexion entre confort thermique intérieur et extérieur dans la ville de Pointe-Noire », mémoire, ENSA Normandie, 2024 (vents dominants, course du soleil)", "https://dumas.ccsd.cnrs.fr/dumas-04793492v1/file/2024487MAYELA_Ferdye.pdf"),
("Taille des parcelles : annonces publiques de vente de parcelles à Pointe-Noire (400, 500 et 625 m², format « 20/25 »), consultées le 13 décembre 2026 ; ce n'est pas une règle", None),
],
liens=[("Concept clé : la ventilation naturelle", "/concepts/ventilation-naturelle/"), ("Le pôle Architecture", "/poles/architecture/")],
fichiers=['plans/A01-plan-de-masse.svg', 'plans/A01-plan-de-masse.pdf'],
post=dict(citation="Le plan est le générateur. Sans plan, il y a désordre, arbitraire.", auteur="Le Corbusier", qualite="architecte",
          source="Vers une architecture, Paris, Crès, 1923, chapitre « Trois rappels à MM. les architectes : le plan »", url_source=None, traduit=False, langue="français",
          texte="🏗️ *Nouvelle série · Concevoir un R+2 à Pointe-Noire* (épisode 1 sur 13)\n\nUn propriétaire veut 3 appartements sur une parcelle de 20 × 25 m. Avant de dessiner une pièce, que doit regarder l'architecte ?\n\n✅ le programme\n✅ les règles de la ville (reculs de 4 m et 2 m, loi n° 6-2019)\n✅ le soleil, le vent, le sol et les réseaux\n\nChaque semaine, un épisode : architecture, structure béton armé (BAEL et Eurocode 2), plomberie, clim, électricité.\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/01-le-projet-et-la-parcelle/"),
)

EP['en'] = dict(
titre="The project and the plot",
question="What can be built on a 500 m² urban plot?",
chapo="First episode of the series: a landowner in Pointe-Noire wants a small building with three flats. Before drawing a single room, the architect reads the plot, the town's rules and the brief.",
hero_svg=EP['hero_svg'].replace("Une parcelle de 20 par 25 mètres vue du dessus, avec la rue au sud, le bâtiment en retrait de 6 mètres et les reculs de 2 mètres sur les côtés", "A 20 by 25 metre plot seen from above, with the street to the south, the building set back 6 metres and 2 metre side setbacks").replace('>la rue, au sud<', '>the street, to the south<').replace('>3 logements<', '>3 flats<').replace('>recul 6 m<', '>setback 6 m<').replace('>(4 m minimum)<', '>(4 m minimum)<').replace('>vent SSO<', '>SSW wind<').replace('>R+2<', '>G+2<'),
sections=[
dict(id='programme', toc='The brief', titre='The brief: what the owner wants', html='''<div class="col def">
<p>Every project starts with a <b>brief</b> (in French, the <i>programme</i>): the list of what the client expects. Here, a landowner in Pointe-Noire wants to build a small <b>rental building</b>: three flats to let, one per level, on a plot he owns in town.</p>
<ul class="lst">
<li><b>Three two-bedroom flats</b>: a living room, a kitchen, two bedrooms, a bathroom, a shower room, a laundry room, about 100 m² each.</li>
<li><b>A shared staircase</b> to serve the upper floors, with no lift (low-rise building).</li>
<li><b>Comfort without air-conditioning everywhere</b>: cool, ventilated rooms, because electricity is expensive and the grid has outages.</li>
<li><b>A water reserve</b> for mains interruptions, and on-site sanitation (septic tank) where there is no sewer.</li>
<li><b>Parking</b> for the tenants.</li>
<li><b>A controlled budget</b>: a simple reinforced concrete structure that local contractors know how to build well.</li>
</ul>
<div class="img"><span>The picture to remember</span><p>The brief is the order. The plot and the town's rules then say what can actually be done with that order.</p></div>
</div>'''),
dict(id='parcelle', toc='The plot', titre='The plot: 20 × 25 m in town', html='''<div class="col">
<p>Urban plots sold in Pointe-Noire are often 400 to 600 m², and the "20 by 25" format (500 m²) is common, according to public listings. We therefore take a flat plot <b>20 m wide and 25 m deep</b>, served by a street on the <b>south</b> side.</p>
<p>Before any drawing, the architect records what the plot imposes:</p>
<ol class="meth">
<li><b>Access</b><p>A building plot must be served by a road that allows emergency services to reach it (Congolese Law No. 6-2019, article 4).</p></li>
<li><b>Utilities</b><p>A dwelling must have drinking water and electricity, and sanitation that avoids discharging waste water at the surface (article 5). So we locate the water meter, the power line and whether there is a sewer.</p></li>
<li><b>The soil</b><p>In Pointe-Noire, many plots are sandy. The exact soil type, its bearing capacity and the groundwater cannot be guessed: a geotechnical investigation is needed. It governs the foundations (episode 9).</p></li>
<li><b>Sun and wind</b><p>The prevailing wind blows from the south-south-west, and the sun passes to the north for part of the year, because the city lies in the southern hemisphere, close to the equator. These two facts shape the whole design (episode 2).</p></li>
<li><b>The neighbours</b><p>Height of the surrounding houses, overlooking, street noise, trees worth keeping: they guide where the building and its windows go.</p></li>
</ol>
</div>'''),
dict(id='regles', toc='The rules', titre='The planning rules that apply', html='''<div class="col">
<p>In the Republic of Congo, the general framework is the <b>urban planning and building code</b> (Law No. 6-2019 of 5 March 2019). Each town's planning documents (local plan, specifications of a housing estate) may add rules, for instance on density or façade appearance (article 9). They must always be requested from the town hall: rules change from one municipality, and one district, to another.</p>
</div>
<div class="tbl"><table>
<tr><th>Rule (Law No. 6-2019)</th><th>Requirement</th><th>Our project</th><th>Check</th></tr>
<tr><td>Art. 6: setback from the public road</td><td class="n">≥ 4.00 m</td><td class="n">6.00 m (balcony at 4.80 m)</td><td><span class="ok">OK</span></td></tr>
<tr><td>Art. 6: setback from the side and rear boundaries</td><td class="n">≥ 2.00 m</td><td class="n">2.28 m east and west; 10.75 m at the rear</td><td><span class="ok">OK</span></td></tr>
<tr><td>Art. 8: overlooking the neighbour</td><td>civil code rules</td><td>small side windows, main openings to the south and north</td><td><span class="ok">OK</span></td></tr>
<tr><td>Art. 20: coastal strip</td><td>no building within 100 m</td><td>urban plot away from the coast (to be checked for every plot)</td><td><span class="ok">OK</span></td></tr>
<tr><td>Art. 212: parking and access for disabled people</td><td>must be addressed to obtain the permit</td><td>3 parking spaces in front, level access to the ground floor</td><td><span class="ok">OK</span></td></tr>
<tr><td>Art. 9: density</td><td>set by local planning documents</td><td>footprint 26% of the plot</td><td>to be checked at the town hall</td></tr>
</table></div>
<div class="calc"><span>Worked example</span><ol>
<li>Width available between the side setbacks: 20.00 − 2 × 2.00 = <b>16.00 m</b>. The building is 15.45 m wide overall: it fits, with 2.28 m on each side.</li>
<li>Depth available: 25.00 − 4.00 (street setback) − 2.00 (rear setback) = <b>19.00 m</b>. The building is 8.25 m deep, plus a 1.20 m balcony.</li>
<li>Footprint: 15.45 × 8.25 ≈ <b>127 m²</b>, i.e. 127 / 500 ≈ <b>26%</b> of the plot.</li>
<li>Floor area over three levels: 3 × 127 ≈ <b>382 m²</b>, of which about 3 × 98 = 294 m² of living area (the rest: walls, stairs, shafts).</li>
</ol></div>'''),
dict(id='implantation', toc='The siting', titre='Siting the building: the site plan', html='''<div class="col">
<p>The <b>site plan</b> places the building on the plot. Here, the block is laid lengthwise, parallel to the street, with its long façades facing south and north: these are the easiest façades to shade from the sun, and the south façade faces the prevailing wind (episode 2).</p>
<ul class="lst">
<li><b>In front (south):</b> a 6 m strip for three parking spaces and the entrance; the balconies of the upper floors shade the ground floor.</li>
<li><b>On the east side:</b> a 2.28 m passage for pedestrian access to the shared staircase, separate from the cars.</li>
<li><b>At the back (north):</b> a 10.75 m yard with the water tank, the septic tank away from the flats, and shade trees.</li>
</ul>
</div>
<figure class="fig"><img src="/serie-r-plus-2/plans/A01-plan-de-masse.svg" alt="Site plan: 20 by 25 metre plot, 15.45 by 8.25 metre building 6 metres from the street, parking in front, water tank and septic tank in the rear yard"><figcaption>Site plan of the plot (sheet A01, labels in French). The setbacks comply with article 6 of Law No. 6-2019.</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/A01-plan-de-masse.pdf"><b>Site plan (A3 PDF, in French)</b><span>Sheet A01 · scale 1:200</span></a></div>'''),
dict(id='permis', toc='The permit', titre='What the project will need to obtain', html='''<div class="col">
<p>In the Republic of Congo, a building with upper floors needs a <b>category II building permit</b> (article 202: buildings with more than one level). Three consequences from the outset:</p>
<ul class="lst">
<li><b>An architect registered with the Order</b> must prepare the architectural design (articles 11 and 203 of Law No. 6-2019, and Law No. 10-2025 on the architectural profession, article 40). Only simple single-storey buildings under 100 m² are exempt.</li>
<li><b>A technical inspection</b> (contrôle technique) is mandatory for any building with at least one upper floor (article 14).</li>
<li><b>A certificate of conformity</b> is needed before the building is occupied, with a statement from the design office that supervised the works (articles 215 and 217).</li>
</ul>
<p>The documents of the application, the phases of the architect's work and the comparison with Cameroon, France and the United States are covered in episode 4.</p>
</div>'''),
dict(id='retenir', toc='Key points', titre='Key points', html='''<ol class="steps">
<li><b>1</b><h3>The brief first</h3><p>Three two-bedroom flats to let, a shared staircase, coolness without air-conditioning everywhere, stored water.</p></li>
<li><b>2</b><h3>Then the plot and the rules</h3><p>Setbacks of 4 m from the street and 2 m from the sides (Law No. 6-2019), emergency access, utilities, soil, sun and wind.</p></li>
<li><b>3</b><h3>The site plan as the result</h3><p>A 15.45 × 8.25 m block parallel to the street, 26% footprint, parking in front, yard at the back.</p></li>
</ol>
<div class="note"><b>Teaching material.</b> Local rules (town plan, housing estate) may add constraints: ask the town hall. A real project is designed by a registered architect and calculated by an engineer, with a soil investigation.</div>'''),
],
sources=[
("Law No. 6-2019 of 5 March 2019 on the urban planning and building code (Republic of Congo), articles 4 to 9, 11, 14, 20, 202, 203, 212, 215, 217 (in French)", "https://www.unicongo.cg/wp-content/uploads/2023/03/Loi-n%C2%B06-2019-du-5-mars-2019-portant-Code-de-l_urbanisme-et-de-la-construction.pdf"),
("Law No. 10-2025 of 28 May 2025 on the title and practice of the architectural profession in the Republic of Congo, articles 40 and 41 (in French)", "https://www.sgg.cg/textes-officiels/lois/2025/congo-loi-2025-10.pdf"),
("F. Mayela, « Interconnexion entre confort thermique intérieur et extérieur dans la ville de Pointe-Noire », master's thesis, ENSA Normandie, 2024 (prevailing winds, sun path)", "https://dumas.ccsd.cnrs.fr/dumas-04793492v1/file/2024487MAYELA_Ferdye.pdf"),
("Plot sizes: public listings of plots for sale in Pointe-Noire (400, 500 and 625 m², \"20/25\" format), consulted on 13 December 2026; this is not a rule", None),
],
liens=[("Key concept: natural ventilation", "/concepts/ventilation-naturelle/"), ("Division 07 · Architecture", "/poles/architecture/")],
)
