# -*- coding: utf-8 -*-
EP = dict(
num=5, slug='05-outils-de-l-architecte', pole=7,
titre="Les outils numériques de l'architecte",
question="Quels logiciels pour dessiner, étudier le soleil et partager la maquette avec les ingénieurs ?",
chapo="Le crayon reste utile pour l'esquisse, mais le projet se dessine aujourd'hui sur ordinateur, souvent sous forme de maquette numérique partagée. Voici les outils, à quoi ils servent et comment s'y former sans se ruiner.",
hero_svg='''<svg viewBox="0 0 480 360" role="img" aria-label="Un écran avec la maquette 3D d'un petit immeuble, reliée par des flèches à un plan 2D, à une étude d'ombre et à un fichier d'échange IFC"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<rect x="150" y="70" width="180" height="130" rx="10" class="ln" fill="#fff"/><path class="ln" d="M220 200L210 240H270L260 200M190 240H290"/>
<path class="ln" d="M185 170L235 150L295 165L245 185Z M185 170V125L235 105L295 120V165 M235 105V150 M245 185V140L185 125 M245 140L295 120"/>
<rect x="30" y="60" width="90" height="70" class="bx"/><path class="ln thin" d="M40 75H110M40 95H110M60 65V125M90 65V125"/><text x="75" y="150" class="sk sm" text-anchor="middle">plans 2D</text>
<circle cx="80" cy="250" r="22" class="fy"/><path class="lc dash" d="M95 262L130 300"/><text x="80" y="300" class="sk sm" text-anchor="middle">soleil</text>
<rect x="360" y="60" width="90" height="70" class="wbg ln"/><text x="405" y="102" class="lb" text-anchor="middle">IFC</text><text x="405" y="150" class="sk sm" text-anchor="middle">échange</text>
<rect x="360" y="220" width="90" height="70" class="bx"/><text x="405" y="262" class="lb s" text-anchor="middle">rendu</text>
<path class="lc" d="M150 110H125" marker-end="url(#ah)"/><path class="lc" d="M330 100H355" marker-end="url(#ah)"/><path class="lc" d="M330 180L360 230" marker-end="url(#ah)"/><path class="lc" d="M160 190L105 240" marker-end="url(#ah)"/>
</svg>''',
sections=[
dict(id='familles', toc='Les familles', titre="Quatre familles d'outils", html='''<div class="col def">
<ol class="meth">
<li><b>Le dessin assisté par ordinateur (DAO)</b><p>On trace des lignes, des hachures et des cotes, comme sur une planche à dessin. Chaque vue (plan, coupe, façade) est un dessin séparé : si l'on déplace une fenêtre, il faut la corriger partout.</p></li>
<li><b>La maquette numérique (BIM)</b><p>On construit le bâtiment en 3D avec de vrais objets : murs, dalles, portes, fenêtres. Plans, coupes, façades et métrés sont <b>extraits</b> de la maquette : une modification se reporte partout.</p></li>
<li><b>L'analyse environnementale</b><p>Course du soleil, ombres portées, rayonnement reçu, ventilation : on vérifie les choix de l'épisode 2.</p></li>
<li><b>Le rendu et la présentation</b><p>Images et visites virtuelles pour le client, les banques et la mairie.</p></li>
</ol>
</div>'''),
dict(id='outils', toc='Les logiciels', titre='Les principaux logiciels et leur accès', html='''<div class="tbl"><table>
<tr><th>Logiciel (éditeur)</th><th>À quoi il sert</th><th>Accès (d'après l'éditeur)</th></tr>
<tr><td>AutoCAD (Autodesk)</td><td>dessin 2D et 3D, plans de détail</td><td>abonnement ; accès éducation gratuit un an, renouvelable, pour étudiants et enseignants éligibles</td></tr>
<tr><td>Revit (Autodesk)</td><td>maquette BIM architecture, structure et réseaux ; études solaires (course du soleil, ombres, animation)</td><td>abonnement ; accès éducation</td></tr>
<tr><td>Archicad (Graphisoft)</td><td>maquette BIM architecturale ; étude solaire par latitude, date et heure</td><td>licence éducative gratuite ; offre commerciale non détaillée ici</td></tr>
<tr><td>SketchUp (Trimble)</td><td>3D rapide pour l'esquisse et les volumes</td><td>version gratuite dans le navigateur, mais pas pour un usage commercial ; formules payantes</td></tr>
<tr><td>SunCalc (suncalc.org)</td><td>course du soleil sur une carte, azimut, hauteur, ombres</td><td>accès libre en ligne</td></tr>
<tr><td>Ladybug Tools</td><td>rayonnement, ensoleillement, confort, énergie (avec Honeybee), dans Grasshopper et Rhino</td><td>gratuit et open source ; Rhino est payant</td></tr>
<tr><td>Twinmotion (Epic Games)</td><td>rendu et visite en temps réel</td><td>gratuit pour l'enseignement et pour les structures de moins de 1 million USD de chiffre d'affaires ; sinon licence</td></tr>
<tr><td>Lumion</td><td>rendu</td><td>licence étudiant gratuite un an, non commerciale, avec filigrane</td></tr>
</table></div>
<div class="col"><p>Les conditions d'accès changent souvent : vérifiez-les sur le site de l'éditeur au moment de choisir. Utilisez des licences légales : une licence éducative ou gratuite suffit pour apprendre, et un bureau d'études sérieux ne peut pas livrer un dossier fait avec un logiciel piraté.</p></div>'''),
dict(id='soleil', toc="L'étude solaire", titre="Vérifier l'étude solaire de l'épisode 2", html='''<div class="col">
<p>Dans un logiciel BIM, l'étude solaire se fait en quatre réglages :</p>
<ol class="meth">
<li><b>Le lieu</b><p>Latitude et longitude de la parcelle (Pointe-Noire : environ 4,8° S et 11,9° E).</p></li>
<li><b>Le nord du projet</b><p>L'angle entre le nord du dessin et le vrai nord, relevé sur le plan de masse.</p></li>
<li><b>La date et l'heure</b><p>Les dates clés : 21 juin, équinoxes, 21 décembre ; les heures où le soleil est bas (8 h et 16 h) sur les façades est et ouest.</p></li>
<li><b>Le résultat</b><p>Ombres sur les façades, images ou animation. On vérifie que le balcon sud ombre les baies du dessous et que le brise-soleil ouest protège la cuisine l'après-midi.</p></li>
</ol>
<div class="calc"><span>Contrôle rapide à la main</span><ol>
<li>Le logiciel doit retrouver les valeurs de l'épisode 2 : hauteur du soleil à midi 61,8° le 21 juin (au nord), 71,3° le 21 décembre (au sud).</li>
<li>Si l'on trouve des ombres « à l'envers », c'est souvent le nord du projet ou l'hémisphère (latitude négative au sud) qui est mal saisi.</li>
</ol></div>
</div>'''),
dict(id='openbim', toc='Le partage', titre='Partager la maquette : IFC et BCF', html='''<div class="col">
<p>L'architecte, l'ingénieur structure et les bureaux d'études des réseaux n'utilisent pas forcément le même logiciel. Pour travailler ensemble :</p>
<ul class="lst">
<li><b>IFC</b> (Industry Foundation Classes) est le format ouvert d'échange de maquettes, publié par buildingSMART et normalisé (ISO 16739-1). Chaque métier modélise dans son outil et exporte un IFC de référence pour les autres.</li>
<li><b>BCF</b> (BIM Collaboration Format) transporte les remarques de coordination : « cette poutre traverse la gaine », avec la vue et l'objet concernés.</li>
<li>La <b>détection de conflits</b> compare les maquettes : une gaine qui coupe une poutre se voit au bureau, pas sur le chantier (épisodes 11 à 13).</li>
</ul>
<div class="img"><span>L'image à retenir</span><p>Le BIM n'est pas un logiciel : c'est une façon de travailler à plusieurs sur une seule description du bâtiment.</p></div>
</div>'''),
dict(id='r2', toc='Pour notre R+2', titre='Un enchaînement réaliste pour notre R+2', html='''<ol class="steps">
<li><b>1</b><h3>Esquisse</h3><p>Croquis à main levée et volumes dans SketchUp ; étude du soleil avec SunCalc sur la parcelle.</p></li>
<li><b>2</b><h3>Avant-projet et permis</h3><p>Maquette BIM (Revit ou Archicad), plans, coupes, façades, surfaces ; étude solaire ; images de rendu.</p></li>
<li><b>3</b><h3>Projet et chantier</h3><p>Export IFC vers l'ingénieur structure et les bureaux d'études réseaux ; coordination en BCF ; plans de détail en DAO si besoin.</p></li>
</ol>
<div class="note"><b>Sans BIM aussi :</b> un petit projet peut être mené en DAO 2D. Il faut alors une discipline stricte : un seul jeu de plans à jour, des indices de révision, et une vérification croisée des plans des différents métiers.</div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>DAO ou BIM</h3><p>Le DAO dessine des vues ; le BIM décrit le bâtiment et en tire les vues.</p></li>
<li><b>2</b><h3>Le soleil se vérifie</h3><p>Lieu, nord, date, heure : quatre réglages pour contrôler les protections solaires.</p></li>
<li><b>3</b><h3>Un format ouvert</h3><p>IFC pour échanger les maquettes, BCF pour les remarques : chacun garde son logiciel.</p></li>
</ol>
<div class="note"><b>Document pédagogique.</b> Les logiciels cités le sont à titre d'exemple, sans lien commercial ; les conditions d'accès sont celles affichées par les éditeurs lors de la rédaction.</div>'''),
],
sources=[
("Autodesk, AutoCAD et accès éducation", "https://www.autodesk.com/support/account/education/onboarding/available-products"),
("Autodesk, aide Revit : études solaires", "https://help.autodesk.com/cloudhelp/2025/ENU/Revit-Analyze/files/GUID-413A0469-C3BD-4524-8C5F-B80B900A84C7.htm"),
("Graphisoft, Archicad : créer une étude solaire", "https://support.graphisoft.com/hc/en-us/articles/29049208060049-How-do-I-create-a-Sun-Study-in-Archicad"),
("Graphisoft, licence éducative", "https://support.graphisoft.com/hc/en-us/articles/22243201044241-How-to-apply-for-an-Educational-License"),
("Trimble, SketchUp Free", "https://sketchup.trimble.com/en/plans-and-pricing/sketchup-free"),
("SunCalc", "https://suncalc.org"),
("Ladybug Tools", "https://www.ladybug.tools/about.html"),
("Twinmotion, licence", "https://www.twinmotion.com/license"),
("Lumion, licences éducatives", "https://lumion.com/educational-licenses.html"),
("buildingSMART, BIM Collaboration Format (BCF)", "https://www.buildingsmart.org/standards/bsi-standards/bim-collaboration-format-bcf"),
("ISO 16739-1:2024, Industry Foundation Classes (IFC)", "https://www.iso.org/standard/84123.html"),
],
liens=[("Concept clé : le BIM", "/concepts/bim/"), ("Épisode 2 : soleil, vent et orientation", "/serie-r-plus-2/02-soleil-vent-et-orientation/"), ("Le pôle Architecture", "/poles/architecture/")],
fichiers=[],
post=dict(citation="C'est à l'humain de transformer l'information en intelligence ou en connaissance. Nous avons tendance à oublier qu'aucun ordinateur ne posera jamais une question nouvelle.", original="A human must turn information into intelligence or knowledge. We've tended to forget that no computer will ever ask a new question.", auteur="Grace Hopper", qualite="informaticienne et officière de marine, conceptrice du premier compilateur",
          source="Entretien « The Wit and Wisdom of Grace Hopper » (Philip Schieber), OCLC Newsletter n° 167, mars-avril 1987", url_source=None, traduit=True, langue="anglais",
          texte="💻 *Série · Concevoir un R+2 à Pointe-Noire* (épisode 5 sur 13)\n\nAutoCAD, Revit, Archicad, SketchUp, SunCalc, Twinmotion… à quoi sert chaque outil de l'architecte, et comment s'y former légalement ?\n\n✅ DAO ou maquette BIM\n✅ vérifier l'étude solaire en 4 réglages\n✅ partager avec les ingénieurs : IFC et BCF\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/05-outils-de-l-architecte/"),
)
