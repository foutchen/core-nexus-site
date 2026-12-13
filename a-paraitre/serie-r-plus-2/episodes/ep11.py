# -*- coding: utf-8 -*-
EP = dict(
num=11, slug='11-plomberie', pole=2,
titre="La plomberie du R+2 : eau froide, évacuations, eaux pluviales",
question="Quels diamètres, quelle réserve d'eau, quelle pompe et combien de descentes pour un petit immeuble à Pointe-Noire ?",
chapo="Trois logements, des coupures d'eau fréquentes, un orage tropical sur la terrasse : on dimensionne pas à pas l'alimentation en eau, la réserve et le surpresseur, les évacuations et les eaux pluviales, puis on coordonne les gaines avec la structure.",
hero_svg='''<svg viewBox="0 0 480 360" role="img" aria-label="Coupe d'un immeuble de trois niveaux avec une bâche à eau enterrée, un surpresseur, une colonne montante qui alimente chaque étage, et une descente d'eaux pluviales depuis la terrasse"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<path class="ln thick" d="M20 280H460"/>
<rect x="160" y="60" width="240" height="220" class="ln" fill="#fff"/><path class="ln" d="M160 133H400M160 206H400"/>
<rect x="30" y="290" width="90" height="50" class="bx"/><text x="75" y="320" class="sk sm" text-anchor="middle">bâche 3 m³</text>
<circle cx="140" cy="272" r="10" class="fy"/><text x="105" y="258" class="sk sm">pompe</text>
<path class="lc thick" d="M120 300H140V272M150 272H190V80" marker-end="url(#ah)"/>
<path class="lc" d="M190 180H240M190 107H240M190 253H240"/>
<path class="ln thick dash" d="M380 60V280"/><path class="ln" d="M380 280V300H440" marker-end="url(#ah)"/>
<text x="300" y="40" class="sk">eaux pluviales</text><text x="200" y="40" class="sk c">eau froide</text>
<circle cx="260" cy="180" r="6" class="fi"/><circle cx="260" cy="107" r="6" class="fi"/><circle cx="260" cy="253" r="6" class="fi"/>
</svg>''',
sections=[
dict(id='demarche', toc='La démarche', titre='La démarche du plombier-concepteur', html='''<ol class="steps">
<li><b>1</b><h3>Compter les appareils</h3><p>Éviers, lavabos, douches, WC, lave-linge : leur nombre et leur débit de base.</p></li>
<li><b>2</b><h3>Dimensionner l'eau froide</h3><p>Débit probable avec un coefficient de simultanéité, puis diamètres à vitesse limitée ; réserve et surpresseur.</p></li>
<li><b>3</b><h3>Évacuer</h3><p>Eaux usées, eaux vannes et eaux pluviales : pentes, diamètres, ventilation des chutes, fosse ou réseau.</p></li>
</ol>
<div class="col"><p><b>Référence utilisée :</b> nous n'avons pas trouvé de texte congolais qui fixe ces règles. Nous suivons donc le DTU 60.11 français (règles de calcul des installations de plomberie), connu en Afrique francophone, et nous signalons chaque hypothèse.</p></div>'''),
dict(id='eaufroide', toc="L'eau froide", titre="Étape 1 : le débit et le diamètre de l'eau froide", html='''<div class="tbl"><table><tr><th>Appareil (un logement)</th><th>Nombre</th><th>Débit de base (L/s)</th><th>Total (L/s)</th></tr>
<tr><td>Évier de cuisine</td><td class="n">1</td><td class="n">0,20</td><td class="n">0,20</td></tr>
<tr><td>Lave-linge</td><td class="n">1</td><td class="n">0,20</td><td class="n">0,20</td></tr>
<tr><td>Lavabo</td><td class="n">2</td><td class="n">0,20</td><td class="n">0,40</td></tr>
<tr><td>Douche</td><td class="n">2</td><td class="n">0,20</td><td class="n">0,40</td></tr>
<tr><td>WC à réservoir</td><td class="n">2</td><td class="n">0,12</td><td class="n">0,24</td></tr>
<tr><td><b>Total</b></td><td class="n"><b>8</b></td><td></td><td class="n"><b>1,44</b></td></tr></table></div>
<div class="eq">y = 0,8 / √(x − 1) ; Q<sub>p</sub> = y × Σ q ; D = √(4 Q / (π v))</div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>Un logement : x = 8 appareils, y = 0,8/√7 = 0,302 ; Q<sub>p</sub> = 0,302 × 1,44 = <b>0,44 L/s</b>.</li>
<li>Branchement d'étage à 1,0 m/s au plus : D = √(4 × 0,00044 / (π × 1,0)) = 23,5 mm intérieur.</li>
<li>Colonne montante des trois logements : x = 24, y = 0,8/√23 = 0,167 ; Q = 0,167 × 4,32 = <b>0,72 L/s</b> (2,6 m³/h).</li>
<li>Colonne à 1,5 m/s au plus : D = 24,7 mm intérieur. On choisit un tube dont le diamètre <b>intérieur</b> dépasse 25 mm (à lire dans le catalogue du fabricant : il dépend du matériau et de la série).</li>
</ol></div>
<div class="note"><b>Vitesses :</b> 0,5 à 1,5 m/s dans les logements. Plus vite, l'eau fait du bruit et des coups de bélier ; plus lentement, les tubes deviennent inutilement gros.</div>'''),
dict(id='reserve', toc='Réserve et surpresseur', titre="Étape 2 : la réserve d'eau et le surpresseur", html='''<div class="col"><p>Les coupures du réseau sont fréquentes : l'ingénieur prévoit une <b>bâche enterrée</b> dans la cour arrière et un <b>surpresseur</b> qui alimente la colonne. C'est un choix de conception pour la continuité du service, pas une obligation réglementaire.</p></div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>Besoin : l'OMS situe entre 50 et 100 litres par personne et par jour l'eau nécessaire aux besoins essentiels. On prend 100 L, 5 personnes par logement, 3 logements, 2 jours d'autonomie (hypothèses) : V = 100 × 5 × 3 × 2 = <b>3 000 L</b>, soit une bâche de 3 m³.</li>
<li>Hauteur à vaincre : du fond de la bâche (−1,00 m) à la douche la plus haute (R+2, 1,20 m au-dessus du plancher à +6,12 m) : H<sub>géo</sub> = 2 × 3,06 + 1,20 + 1,00 = 8,32 m.</li>
<li>Pression voulue au robinet : 15 m (1,5 bar) ; pertes de charge estimées à 20 % : 4,66 m (hypothèses).</li>
<li>Hauteur manométrique totale : HMT = 8,32 + 15 + 4,66 ≈ <b>28 m</b>, pour un débit de <b>2,6 m³/h</b> : c'est le point de fonctionnement à demander au fournisseur de surpresseur.</li>
</ol></div>'''),
dict(id='evacuation', toc='Les évacuations', titre='Étape 3 : eaux usées et eaux vannes', html='''<div class="col"><ul class="lst">
<li><b>Deux chutes verticales</b>, une par bloc de pièces d'eau (épisode 3), droites du R+2 jusqu'au RDC, prolongées en <b>ventilation</b> au-dessus de la terrasse pour éviter les mauvaises odeurs et le désamorçage des siphons.</li>
<li><b>Pentes des collecteurs</b> : 1 à 3 cm par mètre pour les branchements d'appareils, au moins 1 % pour les collecteurs (DTU 60.11).</li>
<li><b>Diamètres des vidanges</b> : ils dépendent de l'appareil et de la norme ; les valeurs courantes de chantier (32 à 40 mm pour un lavabo, une douche ou un évier, 100 mm pour un WC) n'ont pas été vérifiées dans le texte normatif ici : à confirmer dans le DTU ou le code local.</li>
<li><b>Fosse septique</b> dans la cour arrière, loin de la bâche et des logements, si le quartier n'a pas d'égout : son volume et son épandage se dimensionnent selon les règles locales et la nature du sol (non détaillé ici).</li>
</ul></div>'''),
dict(id='pluviales', toc='Les eaux pluviales', titre='Étape 4 : les eaux pluviales de la terrasse', html='''<div class="calc"><span>Exemple de calcul</span><ol>
<li>Surface de la terrasse en plan : 15,45 × 8,25 = <b>127,5 m²</b>.</li>
<li>Intensité de pluie : le DTU 60.11 donne 0,05 L/s/m² en France métropolitaine et 0,075 L/s/m² dans les départements d'outre-mer tropicaux. Faute de donnée de calcul pour Pointe-Noire, on prend <b>0,075 L/s/m²</b> par analogie (hypothèse).</li>
<li>Débit à évacuer : 127,5 × 0,075 = <b>9,6 L/s</b>.</li>
<li>Règle simple du DTU : 1 cm² de section de descente par m² de toiture, soit 127,5 cm². Deux descentes de 100 mm donnent 2 × 78,5 = <b>157 cm²</b> <span class="ok">OK</span> (diamètre minimal d'une descente : 80 mm).</li>
<li>Plus un <b>trop-plein</b> dans l'acrotère, au cas où une descente se bouche.</li>
</ol></div>'''),
dict(id='coordination', toc='La coordination', titre='Coordination avec la structure : réservations et trémies', html='''<div class="col"><ul class="lst">
<li><b>Gaines verticales</b> à l'ouest (cuisine, buanderie, salle de bains) et au nord-est (salle d'eau), superposées sur trois niveaux : chaque traversée de plancher est une <b>trémie</b> dessinée sur le plan de coffrage, entre les poutrelles.</li>
<li><b>Aucune traversée de poutre</b> P1 à P3 sans accord de l'ingénieur : percer une poutre au chantier coupe des aciers et réduit sa résistance à l'effort tranchant.</li>
<li><b>Les traversées de longrines et de semelles</b> (collecteurs vers la fosse) sont prévues avant le bétonnage avec des fourreaux.</li>
<li>La <b>bâche</b> et la fosse sont placées hors de la zone d'influence des semelles.</li>
</ul></div>'''),
dict(id='ecarts', toc='Les trois zones', titre='Ce qui change selon le pays', html='''<div class="tbl"><table><tr><th></th><th>Congo et Cameroun</th><th>France</th><th>États-Unis</th></tr>
<tr><td>Référence</td><td>pas de texte national trouvé pour ce calcul ; DTU 60.11 pris comme référence</td><td>NF DTU 60.11 (parties 1 à 3)</td><td>International Plumbing Code (ICC) ou Uniform Plumbing Code (IAPMO), selon l'État</td></tr>
<tr><td>Simultanéité</td><td>y = 0,8 / √(x − 1)</td><td>y = 0,8 / √(x − 1)</td><td>unités d'appareils de Hunter (1940) ; calculateur de demande en eau de l'UPC pour les logements</td></tr>
<tr><td>Coupures d'eau</td><td>bâche et surpresseur fréquents (choix de conception)</td><td>rare</td><td>rare</td></tr></table></div>'''),
dict(id='outils', toc='Les outils', titre='Livrables et logiciels', html='''<div class="col"><ul class="lst">
<li><b>Livrables</b> : note de calcul (débits, diamètres, réserve, pompe, pluviales), plans des réseaux par niveau, schéma de colonnes (vue verticale), carnet des réservations remis à l'ingénieur structure, puis plans conformes à l'exécution.</li>
<li><b>Logiciels</b> : Revit pour modéliser les réseaux et détecter les conflits avec la structure ; CYPEPLUMBING (suite CYPE MEP) ; le calculateur de demande en eau de l'IAPMO aux États-Unis ; et un tableur comme le classeur de la série.</li>
</ul></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>La simultanéité</h3><p>Tous les robinets ne coulent pas en même temps : y = 0,8/√(x − 1) réduit le débit de calcul.</p></li>
<li><b>2</b><h3>De l'autonomie</h3><p>Bâche de 3 m³ et surpresseur de 28 m à 2,6 m³/h pour vivre les coupures.</p></li>
<li><b>3</b><h3>Des gaines prévues</h3><p>Chutes superposées, trémies au plan de coffrage, aucune poutre percée.</p></li>
</ol>
<div class="note"><b>Document pédagogique.</b> Les hypothèses (consommation, autonomie, intensité de pluie, pression) sont à confirmer pour chaque projet. Un projet réel est conçu par un bureau d'études fluides.</div>'''),
],
sources=[
("DTU 60.11, débits de base des appareils (tableau reproduit dans un mémoire de l'École polytechnique de Thiès)", "https://beep.ird.fr/collect/thies/index/assoc/HASH478a.dir/pfe.gc.0109.pdf"),
("Caleffi, Hydraulique n° 7 : coefficient de simultanéité et vitesses", "https://www.caleffi.com/sites/default/files/news/issue-ydraulique-7_0.pdf"),
("Delabie, calcul des tuyauteries d'alimentation", "https://delabie.com/ftp/documents/fre-FR/nos-services/aide-a-la-prescription/calcul-tuyauteries-alimentation.pdf"),
("Fédération française du bâtiment, dimensionnement des évacuations des eaux pluviales (NF DTU 60.11 partie 3)", "https://www.ffbatiment.fr/techniques-batiment/equipements-techniques/plomberie-sanitaire/dossier/le-dimensionnement-des-evacuations-des-eaux-pluviales"),
("Thermexcel, pentes des évacuations (NF DTU 60.11 partie 2)", "https://www.thermexcel.com/french/divers/Thermexcel%20-%20Programme%20SanitEvac%20-Calcul%20evacuation%202014.pdf"),
("Nations unies, le droit à l'eau et à l'assainissement (50 à 100 L par personne et par jour)", "https://static.un.org/waterforlifedecade/pdf/human_right_to_water_and_sanitation_media_brief.pdf"),
("NIST, R. B. Hunter, Methods of Estimating Loads in Plumbing Systems (1940)", "https://www.nist.gov/node/1676496"),
("IAPMO, Water Demand Calculator", "https://www.iapmo.org/we-stand/water-demand-calculator/"),
("CYPE, logiciels MEP", "https://info.cype.com/en/category/mep/"),
],
liens=[("Épisode 3 : organiser l'espace", "/serie-r-plus-2/03-organiser-l-espace-et-les-plans/"), ("Concept clé : cavitation et NPSH", "/concepts/cavitation-et-npsh/"), ("Le pôle Énergie et procédés", "/poles/energie-et-procedes/")],
fichiers=[],
post=dict(citation="Quand vous pouvez mesurer ce dont vous parlez et l'exprimer par des nombres, vous savez quelque chose de votre sujet.", original="when you can measure what you are speaking about, and express it in numbers, you know something about it", auteur="William Thomson, Lord Kelvin", qualite="physicien et ingénieur britannique, pionnier de la thermodynamique",
          source="Conférence « Electrical Units of Measurement », 3 mai 1883, Popular Lectures and Addresses, vol. I, p. 73", url_source="https://en.wikiquote.org/wiki/William_Thomson", traduit=True, langue="anglais",
          texte="🚰 *Série · Concevoir un R+2 à Pointe-Noire* (épisode 11 sur 13)\n\nTrois logements, des coupures d'eau, des orages tropicaux. Comment dimensionner la plomberie ?\n\n✅ débit probable : y = 0,8/√(x − 1)\n✅ bâche de 3 m³ et surpresseur (28 m, 2,6 m³/h)\n✅ 2 descentes de 100 mm pour 127 m² de terrasse\n✅ gaines et trémies prévues avec la structure\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/11-plomberie/"),
)
