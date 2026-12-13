# -*- coding: utf-8 -*-
EP = dict(
num=10, slug='10-livrables-et-outils-structure', pole=1,
titre="Les livrables et les outils de l'ingénieur structure",
question="Que remet l'ingénieur structure, qui le vérifie, et avec quels logiciels, au Congo, au Cameroun, en France et aux États-Unis ?",
chapo="Les calculs des épisodes 6 à 9 ne servent à rien s'ils ne deviennent pas des documents clairs pour le chantier : note de calcul, plans de coffrage et de ferraillage, nomenclatures. Voici ce que produit l'ingénieur, qui le contrôle, et les outils du métier.",
hero_svg='''<svg viewBox="0 0 480 360" role="img" aria-label="Une note de calcul, un plan de ferraillage avec ses barres numérotées et un tableau de nomenclature des aciers, reliés à un casque de chantier"><rect x="40" y="50" width="120" height="160" class="wbg ln"/><path class="ln thin" d="M55 80H145M55 100H145M55 120H130M55 140H145M55 160H120"/><text x="100" y="235" class="sk sm" text-anchor="middle">note de calcul</text>
<rect x="180" y="50" width="150" height="160" class="bx"/><path class="lc thick" d="M200 170H310M200 90H310"/><path class="ln thin" d="M205 85V175M225 85V175M245 85V175M265 85V175M285 85V175M305 85V175"/><circle cx="215" cy="190" r="10" class="ln"/><text x="215" y="195" class="sk sm" text-anchor="middle">1</text><text x="255" y="235" class="sk sm" text-anchor="middle">plan de ferraillage</text>
<rect x="350" y="50" width="100" height="160" class="wbg ln"/><path class="ln thin" d="M350 80H450M350 110H450M350 140H450M350 170H450M385 50V210"/><text x="400" y="235" class="sk sm" text-anchor="middle">nomenclature</text>
<path class="ln" d="M180 300C180 270 200 255 240 255C280 255 300 270 300 300ZM170 300H310"/><text x="240" y="335" class="sk" text-anchor="middle">pour le chantier</text>
</svg>''',
sections=[
dict(id='livrables', toc='Les livrables', titre="Ce que produit l'ingénieur structure, phase par phase", html='''<div class="tbl"><table><tr><th>Phase</th><th>Document</th><th>Contenu pour notre R+2</th></tr>
<tr><td>Avant-projet</td><td>Note d'hypothèses</td><td>règlement retenu (un seul), matériaux, charges, sol (étude G2), enrobages, combinaisons</td></tr>
<tr><td>Avant-projet</td><td>Prédimensionnement</td><td>trame, sections 20 × 40, 25 × 25, plancher 16+4, type de fondation</td></tr>
<tr><td>Projet</td><td>Note de calcul</td><td>descente de charges, poutres, poteaux, semelles, longrines, escalier, balcon, avec toutes les vérifications</td></tr>
<tr><td>Projet</td><td>Plans de coffrage</td><td>dimensions du béton, niveaux, trémies, réservations (planche S01)</td></tr>
<tr><td>Projet</td><td>Plan des fondations</td><td>semelles, longrines, niveaux de fond de fouille (planche S02)</td></tr>
<tr><td>Exécution</td><td>Plans de ferraillage</td><td>barres repérées, diamètres, formes, espacements, recouvrements, enrobages</td></tr>
<tr><td>Exécution</td><td>Nomenclatures des aciers</td><td>liste des barres par élément, longueurs, masses : la commande et le façonnage</td></tr>
<tr><td>Chantier</td><td>Visites et procès-verbaux</td><td>réception des fonds de fouille et des ferraillages avant bétonnage, suivi des essais sur le béton</td></tr>
<tr><td>Fin</td><td>Plans conformes à l'exécution</td><td>le bâtiment tel que construit, remis avec le dossier final</td></tr></table></div>'''),
dict(id='nomenclature', toc='Une nomenclature', titre='Exemple : nomenclature du poteau B2 (RDC, BAEL)', html='''<div class="tbl"><table><tr><th>Repère</th><th>Désignation</th><th>Nombre</th><th>Longueur unitaire</th><th>Longueur totale</th><th>Masse</th></tr>
<tr><td class="n">1</td><td>HA12 droites</td><td class="n">4</td><td class="n">3,66 m</td><td class="n">14,64 m</td><td class="n">13,0 kg</td></tr>
<tr><td class="n">2</td><td>Cadres HA6, 19 × 19 cm intérieur</td><td class="n">16</td><td class="n">0,92 m</td><td class="n">14,72 m</td><td class="n">3,3 kg</td></tr>
<tr><td></td><td><b>Total</b></td><td></td><td></td><td></td><td class="n"><b>16,3 kg</b></td></tr></table></div>
<div class="calc"><span>Comment on l'établit</span><ol>
<li>Longueur des barres : hauteur libre 2,66 m + traversée de la poutre 0,40 m + recouvrement avec le poteau du dessus. À défaut de calcul, le BAEL admet un scellement droit de 50 φ pour un acier FeE500 (A.6.1,221), soit 0,60 m pour du HA12 : 3,66 m.</li>
<li>Cadres : 2,66 m / 18 cm + 1 ≈ 16 cadres ; développé 4 × 0,19 m + crochets (longueur approchée).</li>
<li>Masse : 0,888 kg/m pour le HA12, 0,222 kg/m pour le HA6 (section × 7 850 kg/m³).</li>
<li>Pour tout le bâtiment, on additionne les nomenclatures de chaque élément : c'est la base de la commande d'acier.</li>
</ol></div>'''),
dict(id='controle', toc='Qui contrôle', titre='Qui vérifie, qui signe', html='''<div class="duo"><div><h3><span class="tg">Congo</span></h3><ul class="lst">
<li><b>Contrôle technique obligatoire</b> pour tout bâtiment d'au moins un étage (loi n° 6-2019, article 14).</li>
<li>Les calculs de structure sont établis par un ingénieur ou un bureau d'études agréé quand les travaux coûtent au moins 50 millions FCFA (décret n° 2014-246).</li>
<li>Fin de chantier : attestation du bureau d'études qui a suivi les travaux, puis certificat de conformité (articles 215 et 217).</li>
<li>Règlement de calcul : nous n'avons trouvé aucun texte officiel qui impose le BAEL ou les Eurocodes. En pratique, les deux se rencontrent ; le marché doit fixer lequel s'applique.</li></ul></div>
<div><h3><span class="tg">Cameroun</span></h3><ul class="lst">
<li>Notes de calcul visées par des ingénieurs inscrits à l'Ordre pour les établissements recevant du public ; notes de calcul, rapport géotechnique et projet d'exécution pour les bâtiments de 10 m de haut ou plus, ou en zone à risques (décret n° 2013/0042/PM, article 25). Notre R+2 atteint 9,78 m à l'acrotère.</li>
<li>Ordre national des ingénieurs de génie civil (loi n° 2000/09).</li>
<li>Contrôle technique général obligatoire : non trouvé dans les textes consultés.</li></ul></div></div>
<div class="duo"><div><h3><span class="tg">France</span></h3><ul class="lst">
<li>Eurocodes, règles de base depuis 2010 (NF EN 1992-1-1 et son annexe nationale).</li>
<li>Contrôle technique non obligatoire pour ce petit immeuble d'habitation (cas listés à l'article R.125-17 du code de la construction).</li>
<li>Garantie décennale des constructeurs et assurance dommages-ouvrage du propriétaire.</li>
<li>Étude géotechnique de conception (mission G2) selon la norme NF P94-500.</li></ul></div>
<div><h3><span class="tg">États-Unis</span></h3><ul class="lst">
<li>Béton armé selon l'ACI 318-19, appelée par l'International Building Code 2021.</li>
<li>Documents scellés par un ingénieur enregistré (Professional Engineer) quand la loi de l'État l'exige.</li>
<li><b>Special inspections</b> (chapitre 17 de l'IBC) : un inspecteur qualifié contrôle les armatures et le béton pendant le chantier.</li></ul></div></div>'''),
dict(id='outils', toc='Les logiciels', titre='Les logiciels de calcul et de dessin', html='''<div class="tbl"><table><tr><th>Logiciel (éditeur)</th><th>À quoi il sert</th><th>Accès (d'après l'éditeur)</th></tr>
<tr><td>Robot Structural Analysis (Autodesk)</td><td>éléments finis, vérification béton et acier selon de nombreux codes, lien avec Revit</td><td>dans la collection AEC d'Autodesk ; essai 30 jours</td></tr>
<tr><td>Advance Design (GRAITEC)</td><td>éléments finis, Eurocodes et codes nord-américains, liens Revit et IFC</td><td>sur devis ; offre étudiants</td></tr>
<tr><td>Arche (GRAITEC)</td><td>modèle 3D, descente de charges, modules béton armé (poutre, poteau, semelle, longrine) avec plans de ferraillage ; la page de l'éditeur cite l'Eurocode 2</td><td>sur devis ; offre étudiants</td></tr>
<tr><td>SCIA Engineer (Nemetschek)</td><td>analyse et dimensionnement multi-matériaux, liens BIM et IFC</td><td>licence étudiant et enseignant gratuite un an, avec filigrane</td></tr>
<tr><td>ETABS et SAP2000 (CSI)</td><td>bâtiments à étages, structures générales</td><td>licences en ligne ; essai gratuit</td></tr>
<tr><td>CYPECAD (CYPE)</td><td>bâtiments en béton armé, notes et plans, IFC</td><td>licences par modules ; licence « Campus » par les écoles</td></tr>
<tr><td>Tekla Structures (Trimble)</td><td>maquette de détail, armatures numérotées, nomenclatures automatiques</td><td>abonnement ; gratuit un an pour étudiants d'établissements accrédités</td></tr>
<tr><td>Mathcad Prime (PTC)</td><td>notes de calcul lisibles, formules visibles</td><td>commercial ; version Express limitée</td></tr>
<tr><td>Excel</td><td>feuilles de calcul, comme le classeur de cette série</td><td>suite bureautique</td></tr></table></div>
<div class="note"><b>Un logiciel ne remplace pas l'ingénieur.</b> Il faut savoir refaire à la main l'ordre de grandeur de chaque résultat : la descente de charges et le moment d'une travée se vérifient en cinq minutes. C'est le but des épisodes 6 à 9.</div>'''),
dict(id='coordination', toc='La coordination', titre='La coordination avec les autres métiers', html='''<div class="col"><ul class="lst">
<li><b>Avec l'architecte</b> : la trame, les retombées de poutres, les débords et le balcon (épisodes 2 et 3).</li>
<li><b>Avec la plomberie, la climatisation et l'électricité</b> : chaque traversée de poutre, de plancher ou de voile est une <b>réservation</b> dessinée sur le plan de coffrage. Une gaine qui coupe une poutre se règle au bureau, jamais au perforateur sur le chantier (épisodes 11 à 13).</li>
<li><b>Avec l'entreprise</b> : les plans d'exécution, le phasage du coffrage, la réception des armatures avant chaque bétonnage.</li>
</ul></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Des documents</h3><p>Note d'hypothèses, note de calcul, coffrage, ferraillage, nomenclatures : le calcul doit devenir lisible pour le chantier.</p></li>
<li><b>2</b><h3>Un contrôle</h3><p>Au Congo, contrôle technique obligatoire dès un étage ; aux États-Unis, inspections spéciales du béton et des aciers.</p></li>
<li><b>3</b><h3>Des outils</h3><p>Logiciels d'éléments finis et de ferraillage, mais toujours une vérification à la main.</p></li>
</ol>
<div class="note"><b>Document pédagogique.</b> Les logiciels cités le sont à titre d'exemple, sans lien commercial. Un projet réel est calculé et signé par un ingénieur habilité.</div>'''),
],
sources=[
("Loi n° 6-2019 du 5 mars 2019 (Congo), articles 14, 215 et 217", "https://www.unicongo.cg/wp-content/uploads/2023/03/Loi-n%C2%B06-2019-du-5-mars-2019-portant-Code-de-l_urbanisme-et-de-la-construction.pdf"),
("Décret n° 2014-246 du 28 mai 2014 relatif au permis de construire (Congo)", "https://www.unicongo.cg/wp-content/uploads/2023/03/Decret-n%C2%B02014-246_2014_Construction-Habitat-_Permis-de-construire.pdf"),
("Décret n° 2013/0042/PM (Cameroun), article 25 nouveau", "https://garoua.eregulations.org/media/decret_regles-utilisation-sol-construction.pdf"),
("Ordre national des ingénieurs de génie civil du Cameroun", "https://www.onigc.cm/index.php/fr/"),
("France : code de la construction et de l'habitation, article R.125-17 (contrôle technique obligatoire)", "https://www.doctrine.fr/l/texts/codes/LEGITEXT000006074096/sections/LEGISCTA000043818537"),
("Cerema, application des Eurocodes, recommandations à la maîtrise d'ouvrage (2010)", "https://piles.cerema.fr/IMG/pdf/ni_oa_31_2010_application_des_eurocodes_recommandations_a_la_moa_cle56fb2c.pdf"),
("International Code Council, présentation de l'ACI 318-19", "https://www.iccsafe.org/building-safety-journal/bsj-technical/introducing-aci-318-19-building-code-requirements-for-structural-concrete/"),
("City of Rockville, Special Inspections Program (IBC chapitre 17)", "https://www.rockvillemd.gov/wp-content/uploads/2025/10/Special-Inspections-Program.pdf"),
("Règles BAEL 91 révisées 99, article A.6.1,221 (longueur de scellement droit)", None),
("Pages des éditeurs : Autodesk Robot, GRAITEC Advance Design et Arche, SCIA, CSI, CYPE, Tekla, PTC Mathcad", "https://graitec.com/fr/products/arche/"),
],
liens=[("Épisode 9 : semelles et longrines", "/serie-r-plus-2/09-semelles-et-longrines/"), ("Épisode 4 : les livrables de l'architecte", "/serie-r-plus-2/04-livrables-de-l-architecte/"), ("Concept clé : le BIM", "/concepts/bim/")],
fichiers=[],
post=dict(citation="Si le concepteur d'un réacteur réel se trompe, il porte son erreur autour du cou : elle ne peut pas être effacée.", original="If the practical-reactor designer errs, he wears the mistake around his neck; it cannot be erased.", auteur="Hyman G. Rickover", qualite="amiral et ingénieur, père de la propulsion nucléaire navale américaine",
          source="Mémorandum « Paper Reactors, Real Reactors », 5 juin 1953 (reproduit dans les auditions du Joint Committee on Atomic Energy du Congrès américain, 1970, p. 1702)", url_source=None, traduit=True, langue="anglais",
          texte="📂 *Série · Concevoir un R+2 à Pointe-Noire* (épisode 10 sur 13)\n\nUn calcul juste ne suffit pas : il doit devenir des plans clairs pour le chantier.\n\n✅ note de calcul, coffrage, ferraillage, nomenclatures (exemple du poteau B2)\n✅ qui contrôle : Congo, Cameroun, France, États-Unis\n✅ les logiciels du métier : Robot, Arche, SCIA, ETABS, CYPECAD, Tekla…\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/10-livrables-et-outils-structure/"),
)
