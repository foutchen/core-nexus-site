# -*- coding: utf-8 -*-
_F = "/serie-r-plus-2/figures/"; _P = "/serie-r-plus-2/plans/"

def _hero(aria, t):
    return f'''<svg viewBox="0 0 480 360" role="img" aria-label="{aria}"><defs><marker id="e1a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<path class="fw" d="M40 232L214 132L400 190L236 306Z"/><path class="ln" d="M40 232L214 132L400 190L236 306Z"/>
<path class="lc dash" d="M128 224L228 168L322 197L228 259Z"/><text x="225" y="222" class="lb big" text-anchor="middle">?</text>
<g class="lc thick"><path d="M40 232V206M214 132V106M400 190V164M236 306V280"/></g>
<circle cx="40" cy="202" r="5" class="fi"/><circle cx="214" cy="102" r="5" class="fi"/><circle cx="400" cy="160" r="5" class="fi"/><circle cx="236" cy="276" r="5" class="fi"/>
<path class="ln" d="M40 252L226 322" marker-start="url(#e1a)" marker-end="url(#e1a)"/><text x="92" y="310" class="lb s">25 m</text>
<path class="ln" d="M252 322L412 210" marker-start="url(#e1a)" marker-end="url(#e1a)"/><text x="345" y="290" class="lb s">20 m</text>
<rect x="18" y="18" width="150" height="112" rx="10" class="wbg ln"/><path class="lc" d="M34 46l6 7l11 -13M34 76l6 7l11 -13"/><rect x="34" y="98" width="15" height="15" rx="3" class="ln"/>
<text x="62" y="54" class="sk">{t[0]}</text><text x="62" y="84" class="sk">{t[1]}</text><text x="62" y="113" class="sk">{t[2]}</text>
<circle cx="372" cy="62" r="24" class="fy"/><path class="ln" d="M372 26V14M408 62H420M336 62H324M397 37L406 28M347 37L338 28M397 87L406 96M347 87L338 96"/>
</svg>'''

_RUE = {'ep01-rue': ("La maison vue de la rue, avec ses lames de bois, son cadre de pierre et son claustra de terre cuite", "La maison vue de la rue, au sud : lames de bois devant une chambre, cadre de pierre devant le séjour, claustra de terre cuite devant l'escalier.")}

EP = dict(
num=1, slug='01-le-projet-et-la-parcelle', pole=7,
titre="Le projet, l'équipe et le terrain",
question="Que faut-il savoir avant de dessiner le premier trait ?",
chapo="Une maison se rate souvent avant le premier plan, parce qu'une question n'a pas été posée. On voit d'abord qui travaille sur le projet, et dans quel ordre. Puis on réunit toutes les questions, et les réponses de notre maison.",
hero_svg=_hero("Un terrain de 20 par 25 mètres avec quatre bornes, un point d'interrogation à la place de la maison et une liste de questions", ("terrain", "famille", "technique")),
sections=[
dict(id='film', toc='Le film', titre='Le film de l’épisode', html='{{film:ep01-film-complet}}'),
dict(id='principes', toc='La méthode', titre='Quatre habitudes avant de dessiner', html=f'''<div class="col def">
<p>Voici « Le Claustra » : une maison de trois logements, un par niveau, sur 500 m² en ville. Nous la suivons pendant seize épisodes, du terrain au dossier final.</p></div>
{{{{rendu:ep01-rue}}}}
{{{{film:ep01-visite-de-la-maison}}}}
<div class="col">
<ul class="lst">
<li><b>Écrire ses hypothèses.</b> Quand une réponse manque, on choisit une valeur, on l'écrit, et on avance.</li>
<li><b>Séparer mesuré, calculé et supposé.</b> Ces trois sortes de chiffres n'ont pas la même force.</li>
<li><b>Adapter l'effort au client.</b> Une famille a besoin de l'essentiel : quelques plans clairs, pas des centaines de documents.</li>
<li><b>Dire l'inconvénient de chaque choix.</b> Le propriétaire décide, mais en connaissant le prix à payer (Furushio, p. 5 et 172).</li>
</ul></div>
<figure class="fig"><img src="{_F}ep01-mesure-calcule-suppose.svg" alt="Trois fiches : mesuré, relevé sur place avec un outil ; calculé, tiré d'une mesure ; supposé, choisi faute de mieux et à confirmer"><figcaption>Le même dossier contient les trois. L'important est de ne pas les mélanger.</figcaption></figure>'''),
dict(id='equipe', toc="L'équipe", titre='Qui fait quoi, et dans quel ordre ?', html=f'''<div class="col">
<p>Un bâtiment est un travail d'orchestre : chacun a sa partition, et tous ne jouent pas en même temps. Sept acteurs se partagent le nôtre.</p></div>
<div class="tbl"><table>
<tr><th>Acteur</th><th>Son rôle</th></tr>
<tr><td>Propriétaire, ou <b>maître d'ouvrage</b></td><td>commande, paie et réceptionne</td></tr>
<tr><td>Architecte, ou <b>maître d'œuvre</b></td><td>conçoit, dessine les plans et dirige le chantier</td></tr>
<tr><td>Géotechnicien</td><td>étudie le sol</td></tr>
<tr><td>Ingénieurs</td><td>calculent la structure, l'eau, l'électricité et la climatisation</td></tr>
<tr><td>Contrôleur technique</td><td>vérifie la solidité et la sécurité ; obligatoire au Congo dès qu'il y a un étage (loi n° 6-2019, article 14)</td></tr>
<tr><td>Mairie</td><td>examine le dossier et délivre le permis (épisode 2)</td></tr>
<tr><td>Entreprises</td><td>construisent</td></tr>
</table></div>
<figure class="fig"><img src="{_F}ep01-acteurs-etapes.svg" alt="Tableau des sept acteurs et des six étapes : esquisse, avant-projet, permis, projet détaillé, chantier, réception. Le propriétaire et l'architecte sont présents à chaque étape"><figcaption>Le propriétaire et l'architecte sont là du début à la fin. L'ingénieur entre tôt, l'entreprise arrive tard.</figcaption></figure>
<div class="col"><ol class="meth">
<li><b>L'esquisse</b><p>Le propriétaire explique son besoin, l'architecte visite le terrain et cherche l'idée. On obtient un croquis et un plan de masse.</p></li>
<li><b>L'avant-projet</b><p>On fixe les pièces, les façades, la trame de poteaux et une première estimation du prix.</p></li>
<li><b>Le permis</b><p>L'architecte prépare le dossier, le propriétaire le dépose. La loi prévoit trente jours.</p></li>
<li><b>Le projet détaillé</b><p>Chaque poutre, chaque tuyau, chaque câble est calculé et dessiné. Puis les entreprises donnent leur prix.</p></li>
<li><b>Le chantier</b><p>Fondations, poteaux, planchers, murs, réseaux, finitions. Les aciers se contrôlent avant le béton : après, on ne les voit plus.</p></li>
<li><b>La réception</b><p>On visite, on note les défauts, l'entreprise les corrige. Le certificat de conformité vient avant les clés.</p></li>
</ol></div>
<div class="note"><b>Plus une décision est prise tôt, moins elle coûte cher à corriger.</b> Sur le papier, déplacer un mur coûte un trait de crayon.</div>'''),
dict(id='videos', toc='En vidéo', titre="L'équipe et les étapes en cinq vidéos", html='''<div class="col"><p>Cinq vidéos courtes, commentées par Léo, le présentateur virtuel de Core &amp; Nexus. Elles se regardent dans l'ordre, ou une par une.</p></div>
{{videos}}'''),
dict(id='terrain', toc='Le terrain', titre='Le terrain : huit choses à relever', html=f'''<figure class="fig"><img src="{_F}ep01-terrain.svg" alt="Terrain en perspective avec huit repères : limites, soleil, rue, voisins, pluie, sol, réseaux et vent"><figcaption>Une visite, un carnet, un ruban : huit relevés avant le premier trait.</figcaption></figure>
<div class="col"><ul class="lst">
<li><b>Ville, position GPS et limites</b>, confirmées par un titre ou par un bornage (la pose officielle des bornes).</li>
<li><b>Relief, nord, rue et accès.</b> La rue doit laisser passer les secours (loi n° 6-2019, article 4).</li>
<li><b>Voisins, arbres et vues.</b> Ce qui gêne, et ce qu'on veut garder.</li>
<li><b>Chemin de la pluie et trace des plus hautes eaux.</b> Les voisins les plus anciens s'en souviennent.</li>
<li><b>Nature du sol et réseaux</b> : eau, électricité, égout.</li>
</ul></div>'''),
dict(id='questions', toc='Famille et technique', titre='La famille et la technique : tout demander en une fois', html='''<div class="col">
<p><b>La famille.</b> Combien de personnes, et de quel âge ? Une personne âgée ou en fauteuil ? Des visiteurs, du personnel logé, du télétravail ? Une cuisine dedans, dehors, ou les deux ? Combien de voitures ? Un agrandissement plus tard ? Des étages ou tout de plain-pied ?</p>
<p><b>La technique.</b> On la croit secondaire. Pourtant, chaque équipement prend de la place. S'il arrive après le plan, il oblige à tout déplacer.</p></div>
<div class="tbl"><table>
<tr><th>Équipement</th><th>La question à poser</th><th>Ce que cela change</th></tr>
<tr><td>Groupe électrogène</td><td>Que doit-il alimenter pendant une coupure ?</td><td>un local ventilé, loin des chambres</td></tr>
<tr><td>Bâche à eau et surpresseur</td><td>Combien de jours dure une coupure d'eau ?</td><td>le volume enterré, la pompe</td></tr>
<tr><td>Forage</td><td>Y en a-t-il un, chez nous ou chez le voisin ?</td><td>35 m entre un puits et une infiltration (épisode 2)</td></tr>
<tr><td>Chauffe-eau</td><td>Électrique, à gaz ou solaire ?</td><td>un placard, ou une place sur le toit</td></tr>
<tr><td>Climatisation</td><td>Partout, la nuit seulement, ou pas du tout ?</td><td>les unités dehors, les évacuations d'eau</td></tr>
<tr><td>Solaire</td><td>Maintenant ou plus tard ?</td><td>une surface de toit sans ombre</td></tr>
<tr><td>Fosse</td><td>Y a-t-il un égout dans la rue ?</td><td>une bonne part de la cour</td></tr>
<tr><td>Sécurité</td><td>Clôture, grilles, gardien ?</td><td>des grilles qui s'ouvrent de l'intérieur (épisode 6)</td></tr>
</table></div>'''),
dict(id='projet', toc='Le budget', titre='Le budget, le délai et le style', html='''<div class="col">
<p>On demande aussi le délai, le phasage (tout construire d'un coup, ou par étapes), le style, les matériaux disponibles sur place, les plans ou relevés qui existent déjà, et les documents attendus à la fin.</p>
<p>Pour le budget, un prix au hasard ne sert à rien. On le construit en quatre lignes :</p>
<ol class="meth">
<li><b>La surface × le coût local</b><p>Demander le coût au mètre carré à trois personnes qui ont construit récemment dans le quartier, avec le même niveau de finition.</p></li>
<li><b>Les études</b><p>Étude de sol, architecte, ingénieur, permis, contrôle technique.</p></li>
<li><b>Les réseaux et l'extérieur</b><p>Bâche, fosse, groupe, branchements, clôture, cour. Ils sont souvent oubliés dans le prix au mètre carré.</p></li>
<li><b>Les aléas</b><p>Une réserve pour ce que le sol ou les prix vont révéler. On la fixe avec le propriétaire et on la garde à part.</p></li>
</ol></div>
<div class="calc"><span>Exemple de calcul : la surface à chiffrer</span><ol>
<li>Un niveau : 15,45 × 8,25 = <b>127,5 m²</b>.</li>
<li>Trois niveaux : 3 × 127,5 = <b>382 m²</b> de plancher.</li>
<li>Deux balcons : 2 × 11,65 × 1,20 = <b>28 m²</b>, à compter à part.</li>
<li>Budget = 382 × coût local + balcons + études + réseaux et extérieur + aléas.</li>
</ol></div>'''),
dict(id='verifier', toc='À vérifier', titre='Trois vérifications le premier jour', html=f'''<figure class="fig"><img src="{_F}ep01-trois-verifications.svg" alt="Trois vérifications : l'échelle du plan avec un ruban, la limite avec la borne, et le niveau de la rue par rapport au terrain"><figcaption>Une heure sur place. Les valeurs de la première case sont un exemple.</figcaption></figure>
<div class="col"><ul class="lst">
<li><b>L'échelle.</b> Mesurer un grand côté au ruban et le comparer au plan ou au relevé 3D. Un grand côté vaut mieux qu'un petit : l'erreur y est plus facile à voir.</li>
<li><b>La limite.</b> Un mur de clôture n'est pas une preuve. On cherche les bornes et le titre.</li>
<li><b>Le niveau de la rue.</b> Si la rue est plus haute que le terrain, la pluie viendra chez nous. Le niveau du sol de la maison en dépend (épisode 3).</li>
</ul></div>'''),
dict(id='reponses', toc='Nos hypothèses', titre='Nos hypothèses pour la maison', html='''<div class="tbl"><table>
<tr><th>Sujet</th><th>Notre réponse</th><th>Origine</th></tr>
<tr><td>Terrain</td><td>20 × 25 m, plat, rue au sud, sans égout</td><td>donnée de l'exemple</td></tr>
<tr><td>Climat</td><td>chaud et humide, près de la côte, vent du sud-sud-ouest</td><td>étude de climat (sources)</td></tr>
<tr><td>Sol</td><td>il porte 0,20 MPa à 1,50 m de profondeur</td><td>supposé, l'étude de sol tranche</td></tr>
<tr><td>Usage</td><td>trois appartements à louer, un par niveau</td><td>commande du propriétaire</td></tr>
<tr><td>Occupants</td><td>4 par logement, soit 12</td><td>supposé</td></tr>
<tr><td>Eau</td><td>150 L par personne et par jour, coupures de 3 jours, pas de forage</td><td>supposé</td></tr>
<tr><td>Électricité</td><td>réseau public et groupe de secours de 12 kVA</td><td>calculé (épisode 14)</td></tr>
<tr><td>Froid</td><td>climatiseurs au séjour et dans les chambres, air naturel d'abord</td><td>méthode du projet</td></tr>
<tr><td>Eau chaude, solaire</td><td>chauffe-eau électrique de 100 L ; panneaux en option sur le toit</td><td>méthode du projet</td></tr>
<tr><td>Chantier</td><td>construit en une fois</td><td>supposé</td></tr>
<tr><td>Style</td><td>bois, pierre et terre cuite en façade</td><td>choix du projet</td></tr>
<tr><td>Livrables</td><td>plans, coupes, façades, structure, réseaux, calculs et vues 3D</td><td>méthode du projet</td></tr>
</table></div>
<div class="note"><b>Une hypothèse n'est pas un défaut :</b> elle permet d'avancer. Le défaut, c'est une hypothèse cachée.</div>'''),
dict(id='programme', toc='Le programme', titre='Le programme chiffré', html=f'''<div class="col"><p>Le <b>programme</b> est la commande, écrite avec des nombres. Il sert de contrôle jusqu'au dernier épisode.</p></div>
<div class="tbl"><table>
<tr><th>Élément</th><th class="n">Valeur</th><th>Comment on l'obtient</th></tr>
<tr><td>Logements identiques</td><td class="n">3</td><td>un par niveau, escalier commun</td></tr>
<tr><td>Un logement</td><td class="n">environ 93 m²</td><td>séjour et repas 25,9 ; cuisine 14,6 ; chambres 14,0 et 13,8 ; salle de bains ; salle d'eau ; buanderie ; dressing ; entrée et dégagement</td></tr>
<tr><td>Emprise au sol</td><td class="n">127,5 m²</td><td>127,5 / 500 = 25,5 % du terrain</td></tr>
<tr><td>Voitures</td><td class="n">2</td><td>places de 5,00 × 2,50 m, devant</td></tr>
<tr><td>Bâche à eau</td><td class="n">6 m³</td><td>12 × 150 × 3 = 5 400 L, arrondi</td></tr>
<tr><td>Fosse toutes eaux</td><td class="n">7 m³</td><td>9 pièces principales : 3 m³ pour les 5 premières, puis 1 m³ pour chacune des 4 autres (DTU 64.1)</td></tr>
</table></div>
<figure class="fig"><img src="{_P}A01-plan-de-masse.svg" alt="Plan de masse : maison de 15,45 par 8,25 mètres à 6 mètres de la rue, deux voitures et la bâche devant, fosse, infiltration et groupe dans la cour"><figcaption>Le programme posé sur le terrain (planche A01).</figcaption></figure>
<div class="btns"><a class="b i" href="/serie-r-plus-2/dossier-de-plans/">Voir les plans de la maison</a></div>

<div class="col"><h3>Ce qui va moins bien</h3><ul class="lst">
<li><b>Deux places pour trois logements.</b> Une troisième voiture prendrait la place de la bâche ou de l'allée. On le dit dès le début, et on répartit les places par écrit.</li>
<li><b>Pas d'ascenseur.</b> Une personne en fauteuil ne peut habiter que le rez-de-chaussée. On lui réserve ce logement.</li>
<li><b>15 cm à rattraper à l'entrée.</b> Le sol du logement est 15 cm plus haut que le terrain. Une rampe de 5 % (Malviya, p. 149) demande 0,15 / 0,05 = 3,00 m de long. L'allée, longue de 11,20 m, a la place.</li>
</ul></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Demander d'abord</h3><p>Terrain, famille, technique, projet : toutes les questions en une seule fois, avant le premier trait.</p></li>
<li><b>2</b><h3>Écrire l'origine</h3><p>Mesuré, calculé ou supposé. Une hypothèse écrite se corrige, une hypothèse cachée coûte cher.</p></li>
<li><b>3</b><h3>Chiffrer la commande</h3><p>Trois logements d'environ 93 m², 127,5 m² au sol, 382 m² de plancher, 12 habitants.</p></li>
</ol>
<div class="col"><p>Le programme dit ce que l'on veut. L'épisode 2 regarde ce que la loi permet sur ces 500 m².</p></div>'''),
],
films={
'ep01-film-complet': ("Épisode 1, le film complet", "<p>En un peu plus de 7 minutes, Léo, le présentateur virtuel de Core &amp; Nexus, visite la maison, présente l'équipe et suit les six étapes, du terrain vide à la remise des clés. Choisissez un chapitre pour y aller directement.</p>",
 [(0, "Le terrain vide"), (13.8, "La série"), (34, "La visite"), (85.3, "Le propriétaire"), (106.5, "L'équipe"), (141.2, "Les corps de métier"), (172.4, "1. L'esquisse"), (213.2, "2. L'avant-projet"), (234.1, "3. Le permis"), (248.9, "4. Le projet détaillé"), (266, "5. Le chantier"), (287.1, "6. La réception"), (303.4, "Le planning complet"), (316.9, "Les métiers par étape"), (345.3, "Trois erreurs"), (403.1, "À retenir")]),
'ep01-visite-de-la-maison': ("La visite de la maison", "<h3>La visite, en 55 secondes</h3><p>De la rue jusqu'au premier étage : la façade, le hall, le séjour, la cuisine et les matières. Ces images sont calculées à partir du modèle 3D de la maison.</p>", []),
},
sources=[
("Luis Furushio, Graphic Guide to Residential Design, 2024, p. 5 et 172 (informer le client des conséquences de ses choix)", None),
("Bhupeshkumar Malviya, 07Sketches, The Essential Guide to Architecture and Interior Designing, 2024, p. 149 (rampe de 5 %)", None),
("Loi n° 6-2019 du 5 mars 2019 portant code de l'urbanisme et de la construction (République du Congo), articles 4, 5, 14, 207 et 215", "https://www.unicongo.cg/wp-content/uploads/2023/03/Loi-n%C2%B06-2019-du-5-mars-2019-portant-Code-de-l_urbanisme-et-de-la-construction.pdf"),
("Exposé du NF DTU 64.1, assainissement non collectif (volume de la fosse, distances)", "https://reseau-eau.educagri.fr/files/fichierRessource1_NF-DTU-64.1.pdf"),
("F. Mayela, « Interconnexion entre confort thermique intérieur et extérieur dans la ville de Pointe-Noire », mémoire, ENSA Normandie, 2024 (climat et vent dominant)", "https://dumas.ccsd.cnrs.fr/dumas-04793492v1/file/2024487MAYELA_Ferdye.pdf"),
],
liens=[("Épisode 2 : les règles et le permis", "/serie-r-plus-2/02-regles-et-permis-de-construire/"), ("Le pôle Architecture", "/poles/architecture/")],
fichiers=[],
videos=[
('ep01-1-qui-fait-quoi', "Qui fait quoi ?", '0:59', "Le propriétaire, l'équipe de conception, puis ceux qui contrôlent et construisent."),
('ep01-2-les-corps-de-metier', "Les corps de métier", '0:36', "Plomberie, électricité, éclairage, ventilation, climatisation et architecture d'intérieur, sur les plans de la maison."),
('ep01-3-les-metiers-etape-par-etape', "Les métiers, étape par étape", '0:31', "Quand chaque métier intervient, de l'esquisse à la réception."),
('ep01-4-trois-erreurs-qui-coutent-cher', "Trois erreurs qui coûtent cher", '0:59', "Des études mal faites, un chantier sans plans, un travail confié à quelqu'un de non formé."),
('ep01-5-le-planning-complet', "Le planning complet", '0:16', "Les sept acteurs et les six étapes sur un seul tableau."),
],
rendus=_RUE,
image=dict(figure='figures/ep01-terrain.svg', points=["500 m² en ville, 3 logements", "7 acteurs, 6 étapes", "8 relevés avant le premier trait"]),
post=dict(citation="Concevez toujours une chose en la considérant dans le cadre plus large qui l'entoure : une chaise dans une pièce, une pièce dans une maison, une maison dans un environnement, un environnement dans un plan de ville.",
          original="Always design a thing by considering it in its next larger context—a chair in a room, a room in a house, a house in an environment, environment in a city plan.",
          auteur="Eliel Saarinen", qualite="architecte finlandais, cité par son fils Eero Saarinen", source="« Art: The Maturing Modern », Time, 2 juillet 1956", url_source="https://time.com/archive/6826330/art-the-maturing-modern", traduit=True, langue="anglais",
          texte="📐 *Série · Concevoir un R+2* (épisode 1 sur 16)\n\nAvant le premier trait, il y a les questions. Une seule oubliée, et tout le plan bouge.\n\n✅ *7 acteurs, 6 étapes* : qui fait quoi, et dans quel ordre\n✅ *8 relevés* sur le terrain, avant le premier trait\n✅ *3 sortes de chiffres* : mesuré, calculé, supposé\n✅ *1 maison* à suivre : 3 logements d'environ 93 m² sur 500 m²\n🎬 *5 vidéos courtes* à regarder sur la page\n\nEt vous, dans un projet, quel rôle tenez-vous : propriétaire, architecte, ingénieur, entreprise ?\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/01-le-projet-et-la-parcelle/"),
)

EP['en'] = dict(
titre="The project, the team and the plot",
question="What must we know before drawing the first line?",
chapo="Many houses go wrong before the first drawing, because one question was never asked. First we see who works on the project, and in what order. Then come all the questions, followed by the answers for our house.",
hero_svg=_hero("A 20 by 25 metre plot with four boundary pegs, a question mark in place of the house and a list of questions", ("plot", "family", "services")),
sections=[
dict(id='film', toc='The film', titre='The film of the episode', html='{{film:ep01-film-complet}}'),
dict(id='principes', toc='The method', titre='Four habits before drawing', html=f'''<div class="col def">
<p>Meet "Le Claustra": a house with three flats, one per floor, on 500 m² in town. We follow it through sixteen episodes, from the plot to the final set of documents.</p></div>
{{{{rendu:ep01-rue}}}}
{{{{film:ep01-visite-de-la-maison}}}}
<div class="col">
<ul class="lst">
<li><b>Write down your assumptions.</b> When an answer is missing, choose a value, write it down and move on.</li>
<li><b>Separate measured, calculated and assumed.</b> These three kinds of figures do not carry the same weight.</li>
<li><b>Match the effort to the client.</b> A family needs the essentials: a few clear drawings, not hundreds of documents.</li>
<li><b>State the drawback of every choice.</b> The owner decides, but knowing the price to pay (Furushio, pp. 5 and 172).</li>
</ul></div>
<figure class="fig"><img src="{_F}ep01-mesure-calcule-suppose.svg" alt="Three cards: measured, taken on site with a tool; calculated, derived from a measurement; assumed, chosen for now and to be confirmed"><figcaption>The same file contains all three. What matters is not mixing them up.</figcaption></figure>'''),
dict(id='equipe', toc='The team', titre='Who does what, and in what order?', html=f'''<div class="col">
<p>A building is like an orchestra: everyone has their own part, and they do not all play at once. Seven players share ours.</p></div>
<div class="tbl"><table>
<tr><th>Player</th><th>Their role</th></tr>
<tr><td>Owner, or <b>client</b></td><td>orders, pays and takes delivery</td></tr>
<tr><td>Architect</td><td>designs, draws the plans and directs the works</td></tr>
<tr><td>Geotechnical engineer</td><td>investigates the soil</td></tr>
<tr><td>Engineers</td><td>calculate the structure, water, electricity and air conditioning</td></tr>
<tr><td>Technical inspector</td><td>checks strength and safety; compulsory in Congo as soon as there is an upper floor (Law No. 6-2019, article 14)</td></tr>
<tr><td>Town hall</td><td>examines the file and issues the permit (episode 2)</td></tr>
<tr><td>Contractors</td><td>build</td></tr>
</table></div>
<figure class="fig"><img src="{_F}ep01-acteurs-etapes.svg" alt="Chart of the seven players and the six stages: sketch design, scheme design, permit, detailed design, construction, handover. The owner and the architect are present at every stage"><figcaption>The owner and the architect are there from start to finish. The engineer comes in early, the contractor arrives late.</figcaption></figure>
<div class="col"><ol class="meth">
<li><b>Sketch design</b><p>The owner explains what they need; the architect visits the plot and looks for the idea. The result is a sketch and a site plan.</p></li>
<li><b>Scheme design</b><p>The rooms, the elevations, the column grid and a first price estimate are settled.</p></li>
<li><b>The permit</b><p>The architect prepares the file, the owner submits it. The law allows thirty days.</p></li>
<li><b>Detailed design</b><p>Every beam, pipe and cable is calculated and drawn. Then the contractors give their prices.</p></li>
<li><b>Construction</b><p>Foundations, columns, floors, walls, services, finishes. Reinforcement is checked before the concrete is poured: afterwards, nobody can see it.</p></li>
<li><b>Handover</b><p>We walk round, list the defects, and the contractor puts them right. The certificate of conformity comes before the keys.</p></li>
</ol></div>
<div class="note"><b>The earlier a decision is made, the cheaper it is to correct.</b> On paper, moving a wall costs one pencil line.</div>'''),
dict(id='videos', toc='Videos', titre='The team and the stages in five videos', html='''<div class="col"><p>Five short videos presented by Léo, the virtual presenter of Core &amp; Nexus. The voice and the on-screen text are in French.</p></div>
{{videos}}'''),
dict(id='terrain', toc='The plot', titre='The plot: eight things to record', html=f'''<figure class="fig"><img src="{_F}ep01-terrain.svg" alt="Plot in perspective with eight markers: boundaries, sun, street, neighbours, rain, soil, services and wind"><figcaption>One visit, a notebook, a tape: eight records before the first line.</figcaption></figure>
<div class="col"><ul class="lst">
<li><b>Town, GPS position and boundaries</b>, confirmed by a title deed or by an official survey that sets the boundary pegs.</li>
<li><b>Relief, north, street and access.</b> Emergency services must be able to use the street (Law No. 6-2019, article 4).</li>
<li><b>Neighbours, trees and views.</b> What gets in the way, and what we want to keep.</li>
<li><b>The path of the rain and the highest water mark.</b> The oldest neighbours remember it.</li>
<li><b>Soil type and services</b>: water, electricity, sewer.</li>
</ul></div>'''),
dict(id='questions', toc='Family and services', titre='Family and services: ask everything at once', html='''<div class="col">
<p><b>The family.</b> How many people, and how old? Anyone elderly or in a wheelchair? Visitors, live-in staff, people working from home? A kitchen indoors, outdoors, or both? How many cars? An extension later? Upper floors, or everything on one level?</p>
<p><b>The services.</b> They seem secondary. Yet every piece of equipment takes up space. If it arrives after the plan, everything has to move.</p></div>
<div class="tbl"><table>
<tr><th>Equipment</th><th>The question to ask</th><th>What it changes</th></tr>
<tr><td>Standby generator</td><td>What must it supply during a power cut?</td><td>a ventilated room, far from the bedrooms</td></tr>
<tr><td>Water tank and booster pump</td><td>How many days does a water cut last?</td><td>the buried volume, the pump</td></tr>
<tr><td>Borehole</td><td>Is there one, on our plot or next door?</td><td>35 m between a well and a soakaway (episode 2)</td></tr>
<tr><td>Water heater</td><td>Electric, gas or solar?</td><td>a cupboard, or a place on the roof</td></tr>
<tr><td>Air conditioning</td><td>Everywhere, at night only, or not at all?</td><td>outdoor units, condensate drains</td></tr>
<tr><td>Solar panels</td><td>Now or later?</td><td>an unshaded area of roof</td></tr>
<tr><td>Septic tank</td><td>Is there a sewer in the street?</td><td>a good part of the yard</td></tr>
<tr><td>Security</td><td>Fence, grilles, caretaker?</td><td>grilles that open from the inside (episode 6)</td></tr>
</table></div>'''),
dict(id='projet', toc='The budget', titre='Budget, programme of works and style', html='''<div class="col">
<p>We also ask about the deadline, the phasing (build everything in one go, or in stages), the style, the materials available locally, any existing drawings or surveys, and the documents expected at the end.</p>
<p>For the budget, a guessed price is useless. We build it up in four lines:</p>
<ol class="meth">
<li><b>Floor area × local cost</b><p>Ask three people who have recently built in the area, with the same level of finish, what they paid per square metre.</p></li>
<li><b>Professional fees and permits</b><p>Soil investigation, architect, engineer, permit, technical inspection.</p></li>
<li><b>Services and external works</b><p>Water tank, septic tank, generator, connections, fence, yard. They are often left out of the price per square metre.</p></li>
<li><b>Contingency</b><p>A reserve for what the soil or the prices will reveal. Agree it with the owner and keep it separate.</p></li>
</ol></div>
<div class="calc"><span>Worked example: the area to be priced</span><ol>
<li>One floor: 15.45 × 8.25 = <b>127.5 m²</b>.</li>
<li>Three floors: 3 × 127.5 = <b>382 m²</b> of floor area.</li>
<li>Two balconies: 2 × 11.65 × 1.20 = <b>28 m²</b>, counted separately.</li>
<li>Budget = 382 × local cost + balconies + fees + services and external works + contingency.</li>
</ol></div>'''),
dict(id='verifier', toc='To check', titre='Three checks on the first day', html=f'''<figure class="fig"><img src="{_F}ep01-trois-verifications.svg" alt="Three checks: the scale of the plan with a tape, the boundary with the peg, and the level of the street compared with the plot"><figcaption>One hour on site. The figures in the first box are an example.</figcaption></figure>
<div class="col"><ul class="lst">
<li><b>The scale.</b> Measure one long side with a tape and compare it with the plan or the 3D survey. A long side is better than a short one: the error is easier to see.</li>
<li><b>The boundary.</b> A fence wall proves nothing. Look for the pegs and the title deed.</li>
<li><b>The level of the street.</b> If the street is higher than the plot, the rain will come to us. The floor level of the house depends on it (episode 3).</li>
</ul></div>'''),
dict(id='reponses', toc='Our assumptions', titre='Our assumptions for the house', html='''<div class="tbl"><table>
<tr><th>Subject</th><th>Our answer</th><th>Origin</th></tr>
<tr><td>Plot</td><td>20 × 25 m, flat, street to the south, no sewer</td><td>given for the example</td></tr>
<tr><td>Climate</td><td>hot and humid, near the coast, south-south-west wind</td><td>climate study (sources)</td></tr>
<tr><td>Soil</td><td>bears 0.20 MPa at a depth of 1.50 m</td><td>assumed, the soil investigation decides</td></tr>
<tr><td>Use</td><td>three flats to let, one per floor</td><td>the owner's brief</td></tr>
<tr><td>Occupants</td><td>4 per flat, 12 in all</td><td>assumed</td></tr>
<tr><td>Water</td><td>150 L per person per day, cuts of 3 days, no borehole</td><td>assumed</td></tr>
<tr><td>Electricity</td><td>public grid and a 12 kVA standby generator</td><td>calculated (episode 14)</td></tr>
<tr><td>Cooling</td><td>air conditioners in the living room and bedrooms, natural air first</td><td>project method</td></tr>
<tr><td>Hot water, solar</td><td>100 L electric water heater; optional panels on the roof</td><td>project method</td></tr>
<tr><td>Construction</td><td>built in one go</td><td>assumed</td></tr>
<tr><td>Style</td><td>timber, stone and terracotta on the front</td><td>design choice</td></tr>
<tr><td>Deliverables</td><td>plans, sections, elevations, structure, services, calculations and 3D views</td><td>project method</td></tr>
</table></div>
<div class="note"><b>An assumption is not a fault:</b> it lets us move forward. The fault is a hidden assumption.</div>'''),
dict(id='programme', toc='The brief', titre='The brief in figures', html=f'''<div class="col"><p>The <b>brief</b> is the order, written with numbers. It serves as a check right up to the last episode.</p></div>
<div class="tbl"><table>
<tr><th>Item</th><th class="n">Value</th><th>How we get it</th></tr>
<tr><td>Identical flats</td><td class="n">3</td><td>one per floor, shared staircase</td></tr>
<tr><td>One flat</td><td class="n">about 93 m²</td><td>living and dining 25.9; kitchen 14.6; bedrooms 14.0 and 13.8; bathroom and shower room; laundry; wardrobe; entrance and lobby</td></tr>
<tr><td>Footprint</td><td class="n">127.5 m²</td><td>127.5 / 500 = 25.5% of the plot</td></tr>
<tr><td>Cars</td><td class="n">2</td><td>bays of 5.00 × 2.50 m, at the front</td></tr>
<tr><td>Water tank</td><td class="n">6 m³</td><td>12 × 150 × 3 = 5,400 L, rounded up</td></tr>
<tr><td>Septic tank</td><td class="n">7 m³</td><td>9 main rooms: 3 m³ for the first 5, then 1 m³ for each of the other 4 (DTU 64.1)</td></tr>
</table></div>
<figure class="fig"><img src="{_P}A01-plan-de-masse.svg" alt="Site plan: 15.45 by 8.25 metre house 6 metres from the street, two cars and the water tank in front, septic tank, soakaway and generator in the yard"><figcaption>The brief laid out on the plot (sheet A01).</figcaption></figure>
<div class="btns"><a class="b i" href="/serie-r-plus-2/dossier-de-plans/">See the drawings of the house</a></div>

<div class="col"><h3>What works less well</h3><ul class="lst">
<li><b>Two parking bays for three flats.</b> A third car would take the place of the water tank or the path. We say so from the start, and allocate the bays in writing.</li>
<li><b>No lift.</b> Someone in a wheelchair can only live on the ground floor. We reserve that flat for them.</li>
<li><b>15 cm to make up at the entrance.</b> The floor of the flat is 15 cm above the ground. A 5% ramp (Malviya, p. 149) needs 0.15 / 0.05 = 3.00 m. The path, 11.20 m long, has room for it.</li>
</ul></div>'''),
dict(id='retenir', toc='Key points', titre='Key points', html='''<ol class="steps">
<li><b>1</b><h3>Ask first</h3><p>Plot, family, services, project: all the questions at once, before the first line.</p></li>
<li><b>2</b><h3>Write where it comes from</h3><p>Measured, calculated or assumed. A written assumption can be corrected; a hidden one is expensive.</p></li>
<li><b>3</b><h3>Put figures on the order</h3><p>Three flats of about 93 m², a 127.5 m² footprint, 382 m² of floor area, 12 residents.</p></li>
</ol>
<div class="col"><p>The brief says what we want. Episode 2 looks at what the law allows on these 500 m².</p></div>'''),
],
films={
'ep01-film-complet': ("Episode 1, the full film", "<p>In just over 7 minutes, Léo, the virtual presenter of Core &amp; Nexus, tours the house, introduces the team and follows the six stages, from the empty plot to the keys. The voice, the captions and the on-screen text are in French. Pick a chapter to go straight to it.</p>",
 [(0, "The empty plot"), (13.8, "The series"), (34, "The tour"), (85.3, "The owner"), (106.5, "The team"), (141.2, "The trades"), (172.4, "1. Sketch design"), (213.2, "2. Scheme design"), (234.1, "3. The permit"), (248.9, "4. Detailed design"), (266, "5. Construction"), (287.1, "6. Handover"), (303.4, "The full schedule"), (316.9, "The trades by stage"), (345.3, "Three mistakes"), (403.1, "Key points")]),
'ep01-visite-de-la-maison': ("The tour of the house", "<h3>The tour, in 55 seconds</h3><p>From the street to the first floor: the front, the hall, the living room, the kitchen and the materials. These images are computed from the 3D model of the house. The voice is in French.</p>", []),
},
sources=[
("Luis Furushio, Graphic Guide to Residential Design, 2024, pp. 5 and 172 (informing the client of the consequences of their choices)", None),
("Bhupeshkumar Malviya, 07Sketches, The Essential Guide to Architecture and Interior Designing, 2024, p. 149 (5% ramp)", None),
("Law No. 6-2019 of 5 March 2019 on the urban planning and building code (Republic of Congo), articles 4, 5, 14, 207 and 215 (in French)", "https://www.unicongo.cg/wp-content/uploads/2023/03/Loi-n%C2%B06-2019-du-5-mars-2019-portant-Code-de-l_urbanisme-et-de-la-construction.pdf"),
("Explanatory text of NF DTU 64.1, on-site sanitation (septic tank volume, distances; in French)", "https://reseau-eau.educagri.fr/files/fichierRessource1_NF-DTU-64.1.pdf"),
("F. Mayela, « Interconnexion entre confort thermique intérieur et extérieur dans la ville de Pointe-Noire », master's thesis, ENSA Normandie, 2024 (climate and prevailing wind; in French)", "https://dumas.ccsd.cnrs.fr/dumas-04793492v1/file/2024487MAYELA_Ferdye.pdf"),
],
liens=[("Episode 2: the rules and the permit", "/serie-r-plus-2/02-regles-et-permis-de-construire/"), ("Division 07 · Architecture", "/poles/architecture/")],
videos=[
('ep01-1-qui-fait-quoi', "Who does what?", '0:59', "The owner, the design team, then those who check and build."),
('ep01-2-les-corps-de-metier', "The trades", '0:36', "Plumbing, electricity, lighting, ventilation, air conditioning and interior design, on the plans of the house."),
('ep01-3-les-metiers-etape-par-etape', "The trades, stage by stage", '0:31', "When each trade steps in, from sketch design to handover."),
('ep01-4-trois-erreurs-qui-coutent-cher', "Three costly mistakes", '0:59', "Poor design studies, building without drawings, work given to someone untrained."),
('ep01-5-le-planning-complet', "The full programme", '0:16', "The seven players and the six stages on a single chart."),
],
rendus={'ep01-rue': ("The house seen from the street, with its timber slats, stone frame and terracotta screen", "The house seen from the street, to the south: timber slats in front of a bedroom, a stone frame in front of the living room, a terracotta screen in front of the staircase.")},
)
