# -*- coding: utf-8 -*-
_F = "/serie-r-plus-2/figures/"; _P = "/serie-r-plus-2/plans/"
_L19 = "https://www.unicongo.cg/wp-content/uploads/2023/03/Loi-n%C2%B06-2019-du-5-mars-2019-portant-Code-de-l_urbanisme-et-de-la-construction.pdf"
_D209 = "https://liziba.cg/wp-content/uploads/2024/09/Decret-n%C2%B02024-209-du-23-mai-2024-determinant-le-contenu-du-dossier-technique-de-demande-de-permis-de-construireainsi-que-les-procedures-dinstruction-pour-chaque-categorie.pdf"
_D197 = "https://liziba.cg/wp-content/uploads/2024/09/Decret-n%C2%B02024-197-du-30-avril-2024-determinant-la-procedure-dobtention-du-certificat-de-conformite-en-matiere-de-construction.pdf"
_L25 = "https://www.sgg.cg/textes-officiels/lois/2025/congo-loi-2025-10.pdf"
_ACC = "https://www.gers.gouv.fr/index.php/contenu/telechargement/16832/129369/file/Arr%C3%AAt%C3%A9%20du%2027%20d%C3%A9cembre%202015%20BHC%20et%20MI%20neufs.pdf"
_GC = "https://www.service-public.gouv.fr/particuliers/vosdroits/F481?lang=fr"
_VUE = "https://www.justice.fr/fiche/creation-ouverture-amenagement-vue-voisin-regles"
_DTU = "https://reseau-eau.educagri.fr/files/fichierRessource1_NF-DTU-64.1.pdf"
_ARC = "https://www.pas-de-calais.gouv.fr/content/download/29746/198768/file/note%20MA%20%20recours%20%C3%A0%20un%20architecte.pdf"
_IBC = "https://codes.iccsafe.org/content/IBC2021P2/index"

def _hero(aria, t):
    return f'''<svg viewBox="0 0 480 360" role="img" aria-label="{aria}">
<rect x="40" y="30" width="190" height="250" class="wbg ln"/><rect x="62" y="52" width="146" height="186" class="fw"/><rect x="62" y="52" width="146" height="186" class="lc dash"/>
<rect x="67" y="146" width="136" height="74" class="bx"/><text x="135" y="191" class="lb s" text-anchor="middle">{t[0]}</text>
<path class="ln thick" d="M20 306H250"/><text x="135" y="334" class="sk" text-anchor="middle">{t[1]}</text>
<path class="ln" d="M135 239V279M127 239H143M127 279H143"/><text x="145" y="266" class="lb s">4 m</text>
<path class="ln" d="M41 110H61M209 110H229M41 103V117M61 103V117M209 103V117M229 103V117"/><text x="72" y="116" class="lb s">2 m</text><text x="198" y="116" class="lb s" text-anchor="end">2 m</text>
<rect x="300" y="52" width="140" height="176" rx="8" class="wbg ln" transform="rotate(5 370 140)"/><rect x="288" y="46" width="140" height="176" rx="8" class="wbg ln"/>
<path class="ln thin" d="M306 102H410M306 122H410M306 142H384"/><text x="358" y="82" class="lb s" text-anchor="middle">{t[2]}</text>
<g transform="rotate(-12 384 214)"><circle cx="384" cy="214" r="46" class="wbg"/><circle cx="384" cy="214" r="45" class="lc thick"/><circle cx="384" cy="214" r="36" class="lc"/><path class="lc thick" d="M366 214l12 13l24 -27"/></g>
<text x="360" y="300" class="sk c" text-anchor="middle">{t[3]}</text>
</svg>'''

EP = dict(
num=2, slug='02-regles-et-permis-de-construire', pole=7,
titre="Les règles et le permis de construire",
question="Que peut-on construire sur 500 m² en ville, et qui doit signer ?",
chapo="Un beau plan qui dépasse d'un mètre ne se construit pas. Avant de placer les pièces, on trace ce que la loi laisse libre, puis on prépare le dossier de permis.",
hero_svg=_hero("Un terrain avec ses reculs de 4 mètres sur la rue et 2 mètres ailleurs, et un dossier de permis tamponné", ("la maison", "la rue", "PERMIS", "qui signe quoi ?")),
sections=[
dict(id='loi', toc="La loi d'abord", titre='La loi locale passe avant les livres', html='''<div class="col def">
<p>Un livre d'architecture donne un confort minimal. Il ne prouve jamais qu'un plan est conforme. On lit donc les textes dans cet ordre :</p>
<ol class="meth">
<li><b>La loi du pays</b><p>Ici, le code congolais de l'urbanisme et de la construction (loi n° 6-2019).</p></li>
<li><b>Les décrets</b><p>Ils disent comment on l'applique : pièces du dossier, délais, procédure (décret n° 2024-209).</p></li>
<li><b>Le plan d'urbanisme et le règlement du lotissement</b><p>Ils peuvent ajouter une densité ou un aspect à respecter (article 9), et se montrer plus stricts que la loi. On les demande à la mairie et au lotisseur.</p></li>
<li><b>Les repères et les livres</b><p>Ils servent quand aucun texte local ne tranche.</p></li>
</ol>
<div class="img"><span>L'image à retenir</span><p>La loi trace le cadre. Le livre aide à bien vivre dedans.</p></div></div>'''),
dict(id='reculs', toc='Les reculs', titre='Les reculs et la zone constructible', html=f'''<div class="col"><p>Un <b>recul</b> est la distance à laisser libre entre la maison et la limite du terrain.</p></div>
<figure class="fig"><img src="{_F}ep02-zone-constructible.svg" alt="Terrain de 20 par 25 mètres : reculs de 4 mètres sur la rue et 2 mètres ailleurs, zone constructible de 16 par 19 mètres, maison de 15,45 par 8,25 mètres"><figcaption>La zone hachurée est tout ce que les reculs laissent libre.</figcaption></figure>
<div class="calc"><span>Exemple de calcul : le contrôle d'emprise</span><ol>
<li>Largeur constructible : 20 − 2 × 2 = <b>16 m</b>.</li>
<li>Profondeur constructible : 25 − 4 − 2 = <b>19 m</b>.</li>
<li>Surface constructible au sol : 16 × 19 = <b>304 m²</b>.</li>
<li>Notre maison : 15,45 × 8,25 = <b>127,5 m²</b>. Elle tient, et elle laisse une cour.</li>
</ol></div>
<div class="tbl"><table>
<tr><th>Règle (loi n° 6-2019)</th><th>Demandé</th><th>Notre maison</th><th></th></tr>
<tr><td>Recul sur la rue, article 6</td><td class="n">4,00 m</td><td class="n">6,00 m ; balcon à 4,80 m</td><td><span class="ok">OK</span></td></tr>
<tr><td>Recul sur les voisins, article 6</td><td class="n">2,00 m</td><td class="n">2,28 m ; cour de 10,75 m</td><td><span class="ok">OK</span></td></tr>
<tr><td>Vues sur le voisin, article 8</td><td>code civil</td><td>une seule petite fenêtre à l'ouest</td><td><span class="ok">OK</span></td></tr>
<tr><td>Eau, courant, eaux usées, article 5</td><td>pas de rejet en surface</td><td>réseaux, fosse et infiltration</td><td><span class="ok">OK</span></td></tr>
<tr><td>Voitures et accès handicapé, article 212</td><td>prévus au projet</td><td>2 places, rez-de-chaussée accessible par une rampe</td><td><span class="ok">OK</span></td></tr>
</table></div>'''),
dict(id='infiltration', toc='Le piège', titre='Le piège des petits terrains', html=f'''<div class="col"><p>Sans égout, l'eau qui sort de la fosse doit s'infiltrer dans le sol. La <b>bande d'infiltration</b> se place à plus de 5 m de la maison et à plus de 3 m des limites (exposé du DTU 64.1). Il faut donc, derrière la maison : 5 m + la largeur de la bande + 3 m.</p></div>
<figure class="fig"><img src="{_F}ep02-bande-infiltration.svg" alt="Coupe de deux terrains : sur 20 mètres de profondeur la bande d'infiltration ne tient pas, sur 25 mètres elle tient sans marge"><figcaption>La même maison sur deux profondeurs de terrain.</figcaption></figure>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>Terrain de 15 × 20 m. Les reculs laissent 11 × 14 = 154 m² : on croit que tout va bien.</li>
<li>Derrière une maison de 8,25 m de profondeur, il reste 20 − 4 − 8,25 = 7,75 m.</li>
<li>Il faut 5 + 3 = 8 m avant même de compter la bande. <b>Elle ne tient pas.</b></li>
<li>Chez nous : 5 + 2,75 + 3 = <b>10,75 m</b>, exactement la profondeur de la cour.</li>
</ol></div>
<div class="col"><p>Sur un petit terrain, trois sorties existent : réduire la maison, se raccorder à un égout, ou poser une cuve étanche que l'on fait vider. La dernière prend peu de place, mais la vidange revient sans cesse. On choisit <b>avant</b> de dessiner les pièces.</p>
<p>Même règle pour un forage d'eau potable : il demande 35 m jusqu'à l'infiltration. La diagonale de notre terrain ne fait que 32 m. Un forage et une infiltration ne peuvent donc pas vivre ensemble ici. Il faut aussi demander aux voisins s'ils en ont un.</p></div>'''),
dict(id='permis', toc='Le permis', titre='Le permis : trois catégories, un dossier', html='''<div class="tbl"><table>
<tr><th>Catégorie (article 202)</th><th>Pour quoi</th><th>Architecte inscrit</th></tr>
<tr><td>I</td><td>rez-de-chaussée simple, 100 m² au sol au plus</td><td>pas obligatoire (article 204)</td></tr>
<tr><td><b>II : notre maison</b></td><td>rez-de-chaussée de plus de 100 m², ou plus d'un niveau</td><td>obligatoire (article 203)</td></tr>
<tr><td>III</td><td>ouvrages d'intérêt national ou international</td><td>obligatoire, avec étude environnementale</td></tr>
</table></div>
<div class="col"><p>Le décret n° 2024-209 du 23 mai 2024 a remplacé celui de 2014. Pour la catégorie II, le dossier se dépose au guichet unique, en <b>trois exemplaires</b> (articles 2 à 4) :</p>
<ul class="lst">
<li><b>Papiers :</b> demande manuscrite, titre de propriété certifié, extrait cadastral, fiche de renseignements, numéro d'identification unique, attestation de mitoyenneté, frais de dépôt.</li>
<li><b>Plans d'un architecte inscrit</b>, avec son attestation d'inscription : situation, masse au 1/500 et au 1/100 au moins, plans du projet. La destination de chaque pièce est écrite.</li>
<li><b>Réseaux :</b> eau potable, électricité, eaux de pluie, eaux usées. C'est pourquoi on les place dès l'esquisse (épisode 7).</li>
<li><b>Étude de sol</b>, obligatoire en catégorie II.</li>
<li><b>Calculs</b> par un ingénieur ou un bureau agréé, dès que les travaux atteignent 50 millions de francs CFA.</li>
</ul></div>
<div class="calc"><span>Exemple de calcul : sommes-nous concernés par le seuil ?</span><ol>
<li>Surface de plancher : 3 × 127,5 = 382 m².</li>
<li>50 000 000 / 382 = <b>131 000 francs CFA par m²</b> environ.</li>
<li>Si le coût local dépasse ce montant, les calculs d'un agréé sont obligatoires. Pour trois niveaux en béton armé, nous les faisons de toute façon.</li>
</ol></div>
<div class="col"><p><b>Les délais.</b> La commission donne son avis en 20 jours, puis le permis sort en 10 jours (articles 7 et 8), soit les 30 jours de la loi (article 207). Un dossier incomplet laisse 10 jours pour répondre, sinon tout recommence (article 9). Le permis vaut 5 ans ; il est perdu si rien ne démarre en 2 ans (articles 208 et 209).</p></div>'''),
dict(id='signatures', toc='Qui signe', titre='Qui signe quoi', html=f'''<figure class="fig"><img src="{_F}ep02-parcours-du-permis.svg" alt="Parcours du permis en six étapes : propriétaire, architecte inscrit, ingénieur agréé, guichet unique de la mairie, contrôle technique, certificat de conformité"><figcaption>Du titre de propriété à la remise des clés.</figcaption></figure>
<div class="col"><ul class="lst">
<li><b>Le propriétaire</b> demande le permis et affiche l'autorisation sur le chantier pendant tous les travaux (décret n° 2024-209, article 10).</li>
<li><b>L'architecte</b> établit le projet. La loi n° 10-2025 confirme l'obligation et garde la même dispense de 100 m² en rez-de-chaussée (articles 40 et 41). Il doit être assuré (article 23). Aucun plan ne change sans son accord (article 45).</li>
<li><b>L'ingénieur</b> signe les calculs de structure et de réseaux.</li>
<li><b>Le contrôle technique</b> est obligatoire dès qu'il y a un étage (loi n° 6-2019, article 14).</li>
<li><b>Le certificat de conformité</b> vient avant l'emménagement (article 215). On joint la déclaration de fin de travaux, les plans de ce qui a été vraiment construit et l'attestation de celui qui a suivi le chantier. L'avis prend 20 jours, la délivrance 10 (décret n° 2024-197, articles 2, 4 et 5).</li>
</ul></div>'''),
dict(id='reperes', toc='Repères français', titre='Quand le texte local se tait : des repères français', html='''<div class="tbl"><table>
<tr><th>Sujet</th><th>Repère</th><th>Notre maison</th><th>Origine</th></tr>
<tr><td>Garde-corps à l'étage</td><td>1,00 m au moins</td><td>1,00 m aux balcons</td><td>code de la construction, R.134-59</td></tr>
<tr><td>Bas de fenêtre sous 0,90 m</td><td>protection à 1,00 m</td><td>chambre 1 : 0,95 m, rien à ajouter</td><td>même article</td></tr>
<tr><td>Escalier dans un logement</td><td>marche 18 cm au plus, giron 24 cm au moins, largeur 0,80 m</td><td>sans objet</td><td>arrêté du 24 décembre 2015, article 12</td></tr>
<tr><td>Escalier commun</td><td>marche 17 cm au plus, giron 28 cm au moins, largeur 1,00 m</td><td>17 cm ; <b>27 cm</b> ; 1,20 m</td><td>même arrêté, article 6.1</td></tr>
<tr><td>Infiltration</td><td>plus de 5 m de la maison, 3 m des limites, 35 m d'un puits</td><td>5 m ; 3 m ; pas de puits</td><td>exposé du DTU 64.1</td></tr>
<tr><td>Vue droite sur le voisin</td><td>1,90 m</td><td>2,28 m</td><td>code civil français, articles 675 à 680</td></tr>
</table></div>
<div class="col"><p>Le <b>giron</b> est la profondeur de marche où l'on pose le pied. L'<b>allège</b> est le bas de mur sous une fenêtre.</p>
<h3>Ce qui va moins bien</h3><ul class="lst">
<li><b>La cuisine, aux étages.</b> Sa grande baie descend jusqu'au sol, au nord, sans balcon. Nous proposons un garde-corps de 1,00 m devant elle. Il coupe un peu la vue, mais il évite une chute.</li>
<li><b>L'escalier.</b> Le giron a 1 cm de moins que le repère français d'un escalier commun. L'épisode 6 reprend ce point.</li>
<li><b>La cour est pleine.</b> La bande d'infiltration occupe toute la profondeur disponible, sans un centimètre de marge. Si l'étude de sol demande plus large, il faudra changer de solution, pas seulement de dessin.</li>
<li><b>Le local du groupe</b> n'est qu'à 1 m de la bande. On le pose sur une simple dalle, sans fondation profonde, ou on le déplace.</li>
</ul></div>'''),
dict(id='ailleurs', toc='Ailleurs', titre='Et ailleurs : Congo, France, États-Unis', html='''<div class="tbl"><table>
<tr><th>Pour notre maison</th><th>Congo</th><th>France</th><th>États-Unis</th></tr>
<tr><td>Qui dessine</td><td>architecte inscrit</td><td>architecte, au-delà de 150 m² de plancher</td><td>professionnel habilité, si la loi de l'État l'exige</td></tr>
<tr><td>Contrôle</td><td>technique, dès un étage</td><td>pas obligatoire pour ce cas courant</td><td>inspections spéciales du béton et des aciers</td></tr>
<tr><td>Délai du permis</td><td class="n">30 jours</td><td class="n">3 mois</td><td>selon la ville</td></tr>
<tr><td>Avant d'habiter</td><td>certificat de conformité</td><td>déclaration d'achèvement</td><td>certificat d'occupation</td></tr>
</table></div>
<div class="col"><p>Les mots changent, l'idée reste : un professionnel répond du dessin, un autre des calculs, et quelqu'un vérifie avant que la famille entre.</p></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Tracer le cadre</h3><p>4 m sur la rue, 2 m ailleurs : 304 m² libres, 127,5 m² utilisés.</p></li>
<li><b>2</b><h3>Compter la cour</h3><p>5 m + la bande + 3 m. Sur 20 m de profondeur, notre maison ne laisse pas assez de place.</p></li>
<li><b>3</b><h3>Préparer les signatures</h3><p>Catégorie II : architecte inscrit, étude de sol, calculs, contrôle technique, puis certificat de conformité.</p></li>
</ol>
{{rendu:ep02-dessus}}
<div class="col"><p>Le cadre est tracé. L'épisode 3 y place la maison selon le soleil, le vent et la pluie.</p></div>'''),
],
sources=[
("Loi n° 6-2019 du 5 mars 2019 portant code de l'urbanisme et de la construction (République du Congo), articles 5, 6, 8, 9, 14, 202 à 209, 212, 215", _L19),
("Décret n° 2024-209 du 23 mai 2024 déterminant le contenu du dossier technique de demande de permis de construire (République du Congo), articles 2 à 4, 7 à 10 et 15", _D209),
("Décret n° 2024-197 du 30 avril 2024 déterminant la procédure d'obtention du certificat de conformité (République du Congo), articles 2, 4 et 5", _D197),
("Loi n° 10-2025 du 28 mai 2025 sur la profession d'architecte (République du Congo), articles 23, 40, 41 et 45", _L25),
("France : arrêté du 24 décembre 2015, accessibilité des logements neufs, articles 6.1 et 12 (escaliers)", _ACC),
("France : hauteur d'un garde-corps ou d'une barre d'appui, code de la construction et de l'habitation, article R.134-59", _GC),
("France : vues sur le voisin, distances", _VUE),
("Exposé du NF DTU 64.1, assainissement non collectif (distances)", _DTU),
("France : recours obligatoire à l'architecte, note de la préfecture du Pas-de-Calais", _ARC),
("France : code de l'urbanisme, article R.423-23 (délai du permis)", None),
("France : code de la construction et de l'habitation, article R.125-17 (bâtiments soumis au contrôle technique)", "https://www.doctrine.fr/l/texts/codes/LEGITEXT000006074096/sections/LEGISCTA000043818537"),
("International Building Code 2021, sections 107.1 et 111.1, chapitre 17", _IBC),
],
liens=[("Épisode 1 : le projet, l'équipe et le terrain", "/serie-r-plus-2/01-le-projet-et-la-parcelle/"), ("Épisode 3 : soleil, vent et pluie", "/serie-r-plus-2/03-soleil-vent-et-pluie/"), ("Le pôle Architecture", "/poles/architecture/")],
fichiers=[],
rendus={'ep02-dessus': ("La maison et son terrain vus de dessus, avec la cour au nord et les voitures au sud", "La maison vue de dessus : 2,28 m de chaque côté, les voitures devant, la cour derrière.")},
image=dict(figure='figures/ep02-zone-constructible.svg', points=["Reculs : 4 m sur rue, 2 m ailleurs", "304 m² libres, 127,5 m² utilisés", "Permis de catégorie II"]),
post=dict(citation="Il faut aussi connaître les règles de droit nécessaires aux bâtiments à murs communs : l'écoulement des toits et des égouts, les jours, les conduites d'eau.",
          original="Iura quoque nota habeat oportet ea quae necessaria sunt aedificiis communicum parietum ad ambitum stillicidiorum et cloacarum, luminum, item aquarum ductiones.",
          auteur="Vitruve", qualite="architecte et ingénieur romain", source="De architectura, livre I, chapitre 1, § 10, premier siècle av. J.-C.", url_source="https://penelope.uchicago.edu/Thayer/L/Roman/Texts/Vitruvius/1*.html", traduit=True, langue="latin",
          texte="📐 *Série · Concevoir un R+2* (épisode 2 sur 16)\n\nSur 500 m², que peut-on vraiment construire ?\n\n✅ Reculs au Congo : *4 m* sur la rue, *2 m* ailleurs (loi n° 6-2019)\n✅ Zone libre : 16 × 19 = *304 m²*\n⚠️ Le piège : sans égout, il faut 5 m + la bande d'infiltration + 3 m derrière la maison\n✅ Étage = permis de *catégorie II* : architecte inscrit, étude de sol, contrôle technique\n\nVotre terrain passerait-il ?\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/02-regles-et-permis-de-construire/"),
)

EP['en'] = dict(
titre="Rules and building permit",
question="What can be built on a 500 m² urban plot, and who must sign?",
chapo="A fine plan that oversteps by one metre cannot be built. Before placing the rooms, we draw what the law leaves free, then prepare the permit application.",
hero_svg=_hero("A plot with its setbacks of 4 metres on the street and 2 metres elsewhere, and a stamped permit file", ("the house", "the street", "PERMIT", "who signs what?")),
sections=[
dict(id='loi', toc='Law first', titre='Local law comes before the books', html='''<div class="col def">
<p>An architecture book gives a minimum level of comfort. It never proves that a plan complies. So we read the texts in this order:</p>
<ol class="meth">
<li><b>National law</b><p>Here, the Congolese urban planning and building code (Law No. 6-2019).</p></li>
<li><b>Decrees</b><p>They say how the law is applied: documents, time limits, procedure (Decree No. 2024-209).</p></li>
<li><b>The town plan and the housing estate rules</b><p>They may add a density or an appearance to comply with (article 9), and may be stricter than the law. Ask the town hall and the developer of the estate.</p></li>
<li><b>Benchmarks and books</b><p>They help when no local text settles the matter.</p></li>
</ol>
<div class="img"><span>The picture to remember</span><p>The law draws the frame. The book helps us live well inside it.</p></div></div>'''),
dict(id='reculs', toc='Setbacks', titre='Setbacks and the buildable area', html=f'''<div class="col"><p>A <b>setback</b> is the distance to be left free between the house and the plot boundary.</p></div>
<figure class="fig"><img src="{_F}ep02-zone-constructible.svg" alt="20 by 25 metre plot: setbacks of 4 metres on the street and 2 metres elsewhere, buildable area of 16 by 19 metres, house of 15.45 by 8.25 metres"><figcaption>The hatched area is all that the setbacks leave free.</figcaption></figure>
<div class="calc"><span>Worked example: the footprint check</span><ol>
<li>Buildable width: 20 − 2 × 2 = <b>16 m</b>.</li>
<li>Buildable depth: 25 − 4 − 2 = <b>19 m</b>.</li>
<li>Buildable area on the ground: 16 × 19 = <b>304 m²</b>.</li>
<li>Our house: 15.45 × 8.25 = <b>127.5 m²</b>. It fits, and leaves a yard.</li>
</ol></div>
<div class="tbl"><table>
<tr><th>Rule (Law No. 6-2019)</th><th>Required</th><th>Our house</th><th></th></tr>
<tr><td>Setback from the street, article 6</td><td class="n">4.00 m</td><td class="n">6.00 m; balcony at 4.80 m</td><td><span class="ok">OK</span></td></tr>
<tr><td>Setback from the neighbours, article 6</td><td class="n">2.00 m</td><td class="n">2.28 m; 10.75 m yard</td><td><span class="ok">OK</span></td></tr>
<tr><td>Overlooking the neighbour, article 8</td><td>civil code</td><td>only one small west window</td><td><span class="ok">OK</span></td></tr>
<tr><td>Water, power, waste water, article 5</td><td>no discharge at the surface</td><td>mains, septic tank and soakaway</td><td><span class="ok">OK</span></td></tr>
<tr><td>Parking and disabled access, article 212</td><td>included in the design</td><td>2 bays, ground floor reached by a ramp</td><td><span class="ok">OK</span></td></tr>
</table></div>'''),
dict(id='infiltration', toc='The trap', titre='The trap of small plots', html=f'''<div class="col"><p>Without a sewer, the water leaving the septic tank must soak into the ground. The <b>soakaway strip</b> sits more than 5 m from the house and more than 3 m from the boundaries (explanatory text of DTU 64.1). So behind the house we need: 5 m + the width of the strip + 3 m.</p></div>
<figure class="fig"><img src="{_F}ep02-bande-infiltration.svg" alt="Section of two plots: in a depth of 20 metres the soakaway strip does not fit, in 25 metres it fits with no margin"><figcaption>The same house on two plot depths.</figcaption></figure>
<div class="calc"><span>Worked example</span><ol>
<li>A 15 × 20 m plot. The setbacks leave 11 × 14 = 154 m²: everything seems fine.</li>
<li>Behind a house 8.25 m deep, there is 20 − 4 − 8.25 = 7.75 m left.</li>
<li>We need 5 + 3 = 8 m before even counting the strip. <b>It does not fit.</b></li>
<li>On our plot: 5 + 2.75 + 3 = <b>10.75 m</b>, exactly the depth of the yard.</li>
</ol></div>
<div class="col"><p>On a small plot there are three ways out: make the house smaller, connect to a sewer, or install a sealed tank that is emptied by lorry. The last one takes little room, but the emptying never stops. We choose <b>before</b> drawing the rooms.</p>
<p>The same goes for a drinking-water borehole: it must be 35 m from the soakaway. The diagonal of our plot is only 32 m. So a borehole and a soakaway cannot live together here. Ask the neighbours whether they have one, too.</p></div>'''),
dict(id='permis', toc='The permit', titre='The permit: three categories, one application', html='''<div class="tbl"><table>
<tr><th>Category (article 202)</th><th>For what</th><th>Registered architect</th></tr>
<tr><td>I</td><td>simple single-storey building, footprint of 100 m² or less</td><td>not compulsory (article 204)</td></tr>
<tr><td><b>II: our house</b></td><td>single storey over 100 m², or more than one level</td><td>compulsory (article 203)</td></tr>
<tr><td>III</td><td>works of national or international interest</td><td>compulsory, with an environmental assessment</td></tr>
</table></div>
<div class="col"><p>Decree No. 2024-209 of 23 May 2024 replaced the 2014 one. For category II, the application is lodged at the one-stop desk (guichet unique), in <b>three copies</b> (articles 2 to 4):</p>
<ul class="lst">
<li><b>Paperwork:</b> handwritten application, certified title deed, cadastral extract, information sheet, unique identification number, party-boundary certificate, filing fee.</li>
<li><b>Drawings by a registered architect</b>, with proof of registration: location plan, site plans at 1:500 and 1:100 or larger, project drawings. The use of every room is written on them.</li>
<li><b>Services:</b> drinking water, electricity, rainwater, waste water. That is why we place them from the first sketch (episode 7).</li>
<li><b>Soil investigation</b>, compulsory in category II.</li>
<li><b>Calculations</b> by an approved engineer or design office, as soon as the works reach 50 million CFA francs.</li>
</ul></div>
<div class="calc"><span>Worked example: does the threshold concern us?</span><ol>
<li>Floor area: 3 × 127.5 = 382 m².</li>
<li>50,000,000 / 382 = about <b>131,000 CFA francs per m²</b>.</li>
<li>If the local cost is above that figure, calculations by an approved engineer are compulsory. For three storeys in reinforced concrete, we do them in any case.</li>
</ol></div>
<div class="col"><p><b>Time limits.</b> The committee gives its opinion within 20 days, then the permit is issued within 10 days (articles 7 and 8), which makes the 30 days set by the law (article 207). An incomplete application leaves 10 days to reply, otherwise everything starts again (article 9). The permit is valid for 5 years; it lapses if nothing starts within 2 years (articles 208 and 209).</p></div>'''),
dict(id='signatures', toc='Who signs', titre='Who signs what', html=f'''<figure class="fig"><img src="{_F}ep02-parcours-du-permis.svg" alt="The path of the permit in six steps: owner, registered architect, approved engineer, one-stop desk at the town hall, technical inspection, certificate of conformity"><figcaption>From the title deed to the handing over of the keys.</figcaption></figure>
<div class="col"><ul class="lst">
<li><b>The owner</b> applies for the permit and displays it on site throughout the works (Decree No. 2024-209, article 10).</li>
<li><b>The architect</b> prepares the design. Law No. 10-2025 confirms the obligation and keeps the same 100 m² single-storey exemption (articles 40 and 41). The architect must be insured (article 23). No drawing changes without the architect's agreement (article 45).</li>
<li><b>The engineer</b> signs the structural and services calculations.</li>
<li><b>Technical inspection</b> is compulsory as soon as there is an upper floor (Law No. 6-2019, article 14).</li>
<li><b>The certificate of conformity</b> comes before moving in (article 215). The file includes the completion declaration, the as-built drawings and a statement from whoever supervised the site. The opinion takes 20 days, the certificate 10 (Decree No. 2024-197, articles 2, 4 and 5).</li>
</ul></div>'''),
dict(id='reperes', toc='French benchmarks', titre='When local texts are silent: French benchmarks', html='''<div class="tbl"><table>
<tr><th>Subject</th><th>Benchmark</th><th>Our house</th><th>Origin</th></tr>
<tr><td>Guard-rail on an upper floor</td><td>at least 1.00 m</td><td>1.00 m on the balconies</td><td>French building code, R.134-59</td></tr>
<tr><td>Window sill below 0.90 m</td><td>protection at 1.00 m</td><td>bedroom 1: 0.95 m, nothing to add</td><td>same article</td></tr>
<tr><td>Staircase inside a dwelling</td><td>riser 18 cm at most, going 24 cm at least, width 0.80 m</td><td>not applicable</td><td>order of 24 December 2015, article 12</td></tr>
<tr><td>Shared staircase</td><td>riser 17 cm at most, going 28 cm at least, width 1.00 m</td><td>17 cm; <b>27 cm</b>; 1.20 m</td><td>same order, article 6.1</td></tr>
<tr><td>Soakaway</td><td>over 5 m from the house, 3 m from boundaries, 35 m from a well</td><td>5 m; 3 m; no well</td><td>explanatory text of DTU 64.1</td></tr>
<tr><td>Direct view of the neighbour</td><td>1.90 m</td><td>2.28 m</td><td>French civil code, articles 675 to 680</td></tr>
</table></div>
<div class="col"><p>The <b>going</b> is the depth of the step where the foot lands. The <b>sill height</b> is the height of wall below a window.</p>
<h3>What works less well</h3><ul class="lst">
<li><b>The kitchen, on the upper floors.</b> Its wide north window goes down to the floor, with no balcony. We propose a 1.00 m guard-rail in front of it. It cuts the view a little, but it prevents a fall.</li>
<li><b>The staircase.</b> The going is 1 cm less than the French benchmark for a shared staircase. Episode 6 comes back to this.</li>
<li><b>The yard is full.</b> The soakaway strip uses all the available depth, without a centimetre to spare. If the soil investigation calls for a wider one, we will need another solution, not just another drawing.</li>
<li><b>The generator room</b> is only 1 m from the strip. We set it on a plain slab, without deep foundations, or we move it.</li>
</ul></div>'''),
dict(id='ailleurs', toc='Elsewhere', titre='Elsewhere: Congo, France, United States', html='''<div class="tbl"><table>
<tr><th>For our house</th><th>Congo</th><th>France</th><th>United States</th></tr>
<tr><td>Who designs</td><td>registered architect</td><td>architect, above 150 m² of floor area</td><td>registered design professional, if state law requires it</td></tr>
<tr><td>Inspection</td><td>technical inspection from one upper floor</td><td>not compulsory for this ordinary case</td><td>special inspections of concrete and reinforcement</td></tr>
<tr><td>Permit time limit</td><td class="n">30 days</td><td class="n">3 months</td><td>depends on the city</td></tr>
<tr><td>Before moving in</td><td>certificate of conformity</td><td>completion declaration</td><td>certificate of occupancy</td></tr>
</table></div>
<div class="col"><p>The words change, the idea stays: one professional answers for the design, another for the calculations, and someone checks before the family moves in.</p></div>'''),
dict(id='retenir', toc='Key points', titre='Key points', html='''<ol class="steps">
<li><b>1</b><h3>Draw the frame</h3><p>4 m on the street, 2 m elsewhere: 304 m² free, 127.5 m² used.</p></li>
<li><b>2</b><h3>Count the yard</h3><p>5 m + the strip + 3 m. On a plot 20 m deep, our house does not leave enough room.</p></li>
<li><b>3</b><h3>Prepare the signatures</h3><p>Category II: registered architect, soil investigation, calculations, technical inspection, then the certificate of conformity.</p></li>
</ol>
{{rendu:ep02-dessus}}
<div class="col"><p>The frame is drawn. Episode 3 places the house in it according to sun, wind and rain.</p></div>'''),
],
sources=[
("Law No. 6-2019 of 5 March 2019 on the urban planning and building code (Republic of Congo), articles 5, 6, 8, 9, 14, 202 to 209, 212, 215 (in French)", _L19),
("Decree No. 2024-209 of 23 May 2024 on the content of the building permit application (Republic of Congo), articles 2 to 4, 7 to 10 and 15 (in French)", _D209),
("Decree No. 2024-197 of 30 April 2024 on the certificate of conformity (Republic of Congo), articles 2, 4 and 5 (in French)", _D197),
("Law No. 10-2025 of 28 May 2025 on the architectural profession (Republic of Congo), articles 23, 40, 41 and 45 (in French)", _L25),
("France: order of 24 December 2015, accessibility of new dwellings, articles 6.1 and 12 (staircases; in French)", _ACC),
("France: height of guard-rails and window rails, building and housing code, article R.134-59 (in French)", _GC),
("France: views over the neighbour, distances (in French)", _VUE),
("Explanatory text of NF DTU 64.1, on-site sanitation (distances; in French)", _DTU),
("France: when an architect is compulsory, note from the Pas-de-Calais prefecture (in French)", _ARC),
("France: planning code, article R.423-23 (permit time limit)", None),
("France: building and housing code, article R.125-17 (buildings subject to technical inspection; in French)", "https://www.doctrine.fr/l/texts/codes/LEGITEXT000006074096/sections/LEGISCTA000043818537"),
("International Building Code 2021, sections 107.1 and 111.1, chapter 17", _IBC),
],
liens=[("Episode 1: the project, the team and the plot", "/serie-r-plus-2/01-le-projet-et-la-parcelle/"), ("Episode 3: sun, wind and rain", "/serie-r-plus-2/03-soleil-vent-et-pluie/"), ("Division 07 · Architecture", "/poles/architecture/")],
rendus={'ep02-dessus': ("The house and its plot seen from above, with the yard to the north and the cars to the south", "The house seen from above: 2.28 m on each side, cars in front, yard behind.")},
)
