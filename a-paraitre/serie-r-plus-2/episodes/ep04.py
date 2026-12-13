# -*- coding: utf-8 -*-
EP = dict(
num=4, slug='04-livrables-de-l-architecte', pole=7,
titre="Les livrables de l'architecte",
question="Quels documents l'architecte doit-il produire, et qui les valide, au Congo, au Cameroun, en France et aux États-Unis ?",
chapo="De l'esquisse au certificat de conformité, l'architecte produit une suite de documents fixés par la loi et par l'usage. On les suit phase par phase pour notre R+2, puis on compare quatre pays.",
hero_svg='''<svg viewBox="0 0 480 360" role="img" aria-label="Une pile de documents d'architecte : esquisse, avant-projet, dossier de permis, plans d'exécution, avec un tampon de validation"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<rect x="40" y="200" width="110" height="80" class="bx" transform="rotate(-6 95 240)"/>
<rect x="135" y="160" width="110" height="80" class="wbg ln"/>
<rect x="230" y="120" width="110" height="80" class="bx"/>
<rect x="325" y="80" width="110" height="80" class="wbg ln"/>
<text x="95" y="245" class="lb s" text-anchor="middle">Esquisse</text>
<text x="190" y="205" class="lb s" text-anchor="middle">APS · APD</text>
<text x="285" y="165" class="lb s" text-anchor="middle">Permis</text>
<text x="380" y="125" class="lb s" text-anchor="middle">Exécution</text>
<path class="lc" d="M95 290C150 310 330 300 380 170" marker-end="url(#ah)"/>
<circle cx="400" cy="250" r="34" class="ln"/><circle cx="400" cy="250" r="26" class="lc"/>
<text x="400" y="256" class="sk c" text-anchor="middle">visa</text>
<text x="40" y="60" class="sk">du croquis au dossier signé</text>
</svg>''',
sections=[
dict(id='qui', toc='Qui fait quoi', titre='Qui fait quoi dans un projet', html='''<div class="col def">
<ul class="lst">
<li><b>Le maître d'ouvrage</b> : le propriétaire qui commande et paie. Il demande le permis et réceptionne le bâtiment.</li>
<li><b>L'architecte, maître d'œuvre</b> : il conçoit le projet, établit les plans, aide à choisir les entreprises et dirige les travaux. Au Congo, la loi n° 10-2025 (article 30) lui confie le programme, la conception, les plans, les devis et marchés, la direction des travaux et la vérification des décomptes.</li>
<li><b>L'ingénieur et le bureau d'études</b> : ils calculent la structure et les réseaux (épisodes 6 à 13).</li>
<li><b>Le contrôle technique</b> : un organisme indépendant qui vérifie la solidité et la sécurité. Au Congo, il est obligatoire pour tout bâtiment qui comporte au moins un étage (loi n° 6-2019, article 14) : c'est notre cas.</li>
<li><b>La mairie</b> : elle instruit et délivre le permis, puis le certificat de conformité.</li>
<li><b>Les entreprises</b> : elles construisent, et produisent leurs propres plans d'atelier et de chantier.</li>
</ul>
</div>'''),
dict(id='phases', toc='Les phases', titre='Les phases de la mission, du croquis au chantier', html='''<div class="col"><p>Les mots changent d'un pays à l'autre, mais la progression est la même : on part du général pour aller au détail. La France a codifié ces phases pour les marchés publics (loi MOP, reprise au code de la commande publique) ; elles servent de référence dans les contrats privés de tout l'espace francophone. Les États-Unis suivent les phases de l'AIA, l'ordre des architectes américains.</p></div>
<div class="tbl"><table>
<tr><th>Phase (France, MOP)</th><th>Ce que produit l'architecte pour notre R+2</th><th>Équivalent AIA (États-Unis)</th></tr>
<tr><td>ESQ · Esquisse</td><td>schémas de zones, plan de masse de principe, faisabilité sur la parcelle (épisode 1)</td><td>Schematic Design</td></tr>
<tr><td>APS · Avant-projet sommaire</td><td>plans au 1/200, volumes, orientation (épisode 2), estimation provisoire</td><td>Schematic Design</td></tr>
<tr><td>APD · Avant-projet définitif</td><td>plans, coupes et façades cotés au 1/100 (épisode 3), surfaces, principes constructifs, estimation par lot</td><td>Design Development</td></tr>
<tr><td>Dossier de permis</td><td>pièces graphiques et écrites demandées par la mairie (voir plus bas)</td><td>Permit set</td></tr>
<tr><td>PRO · Projet</td><td>plans détaillés au 1/50, carnets de détails, implantation de la structure et des réseaux avec les bureaux d'études, descriptif par lot</td><td>Construction Documents</td></tr>
<tr><td>ACT · Contrats de travaux</td><td>dossier de consultation des entreprises, analyse des offres, marchés</td><td>Bidding / Negotiation</td></tr>
<tr><td>VISA et EXE · Exécution</td><td>contrôle des plans d'exécution des entreprises et du bureau d'études</td><td>Construction Administration</td></tr>
<tr><td>DET · Direction des travaux</td><td>réunions de chantier, comptes rendus, vérification des situations de paiement</td><td>Construction Administration</td></tr>
<tr><td>AOR · Réception</td><td>procès-verbal de réception, levée des réserves, dossier des ouvrages exécutés (DOE)</td><td>Closeout</td></tr>
</table></div>'''),
dict(id='permis', toc='Le dossier de permis', titre='Le dossier de permis de construire', html='''<div class="col"><p>C'est la pièce maîtresse : sans permis, pas de chantier. Le contenu exact du dossier est fixé par chaque pays.</p></div>
<div class="duo"><div><h3><span class="tg">Congo</span> Permis de catégorie II</h3>
<ul class="lst">
<li>Un R+2 est un permis de <b>catégorie II</b> (plus d'un niveau), délivré par le maire après avis d'une commission technique (loi n° 6-2019, articles 202, 205 et 206), dans un délai de <b>30 jours</b> (article 207), valable 5 ans (article 208).</li>
<li>Le dossier n'est instruit que si le projet est établi par un <b>architecte inscrit à l'Ordre</b> (article 203).</li>
<li>Le décret n° 2014-246 (article 16) liste un dossier en 4 exemplaires : demande, titre d'occupation du terrain, extrait cadastral, plans établis par un architecte ou un dessinateur agréé, plan de masse au 1/100 au moins. Les <b>calculs de structure</b> sont exigés d'un ingénieur ou d'un bureau d'études agréé quand les travaux coûtent au moins 50 millions FCFA.</li>
<li>Le projet architectural comprend l'insertion dans le site et l'adaptation au climat, l'implantation (alignement, reculs, niveaux), le plan de masse, les plans et coupes, les matériaux et couleurs, les volumes et élévations (loi n° 10-2025, article 46).</li>
</ul></div>
<div><h3><span class="tg">Cameroun</span> Permis de bâtir</h3>
<ul class="lst">
<li>Permis délivré par le maire (loi n° 2004/003, article 107), sur des plans établis sous la responsabilité d'un architecte inscrit à l'Ordre (article 109).</li>
<li>Le décret n° 2008/0739/PM demande un dossier en 5 exemplaires : certificat d'urbanisme, certificat de propriété, devis descriptif, quantitatif et estimatif, plans de masse et de situation, plans de fondations, de distribution, de toiture, façades, coupes, structure s'il y a lieu, assainissement.</li>
<li>Un procès-verbal d'implantation contradictoire est dressé avant les travaux (article 33).</li>
</ul></div></div>
<div class="duo"><div><h3><span class="tg">France</span> Permis de construire</h3>
<ul class="lst">
<li>Architecte obligatoire pour notre immeuble (loi n° 77-2 de 1977 ; dispense seulement pour une personne qui construit pour elle-même 150 m² au plus).</li>
<li>Pièces numérotées du formulaire : PC1 plan de situation, PC2 plan de masse, PC3 coupe, PC4 notice, PC5 façades et toitures, PC6 insertion dans l'environnement, PC7 et PC8 photographies, plus l'attestation énergétique (RE2020).</li>
</ul></div>
<div><h3><span class="tg">États-Unis</span> Building permit</h3>
<ul class="lst">
<li>Trois logements : groupe <b>R-2</b> de l'International Building Code (IBC), adopté et modifié par chaque État ou ville.</li>
<li>Les documents sont préparés et scellés par un <b>registered design professional</b> quand la loi de l'État l'exige (IBC 107.1) ; le dossier joint un programme d'inspections spéciales (chapitre 17).</li>
</ul></div></div>'''),
dict(id='apres', toc='Après le chantier', titre='Après le chantier : la conformité et les archives', html='''<div class="col">
<ul class="lst">
<li><b>Congo</b> : un <b>certificat de conformité</b> est obligatoire avant d'occuper le bâtiment (loi n° 6-2019, article 215), avec l'attestation du bureau d'études d'architecture ou d'ingénierie agréé qui a suivi les travaux (article 217). L'architecte assiste à la réception et vise les procès-verbaux (loi n° 10-2025, articles 32 et 38).</li>
<li><b>Cameroun</b> : déclaration d'achèvement et <b>plan de récolement</b> (le bâtiment tel qu'il a été construit), puis certificat de conformité (loi n° 2004/003, articles 121 et 122).</li>
<li><b>France</b> : déclaration d'achèvement, <b>dossier des ouvrages exécutés</b> (DOE) remis au propriétaire.</li>
<li><b>États-Unis</b> : <b>certificate of occupancy</b> délivré après les inspections (IBC 111.1).</li>
</ul>
<div class="note"><b>Une règle de bon sens :</b> aucune modification des plans ne doit être faite sans l'accord de l'architecte qui les a conçus (loi n° 10-2025, article 45). Les changements de dernière minute sur le chantier sont la première source de désordres.</div>
</div>'''),
dict(id='ecarts', toc='Les écarts', titre='Les écarts entre les quatre pays', html='''<div class="tbl"><table>
<tr><th></th><th>Congo</th><th>Cameroun</th><th>France</th><th>États-Unis</th></tr>
<tr><td>Architecte obligatoire pour notre R+2</td><td>oui (sauf RDC ≤ 100 m² simple)</td><td>oui (seuils fixés localement)</td><td>oui (au-delà de 150 m²)</td><td>selon l'État</td></tr>
<tr><td>Contrôle technique</td><td>obligatoire dès un étage</td><td>exigé pour certains bâtiments (≥ 10 m, ERP) ; cas général non vérifié</td><td>pas obligatoire pour ce cas</td><td>inspections spéciales (béton, armatures)</td></tr>
<tr><td>Délai d'instruction</td><td class="n">30 jours</td><td class="n">30 jours (ERP et ≥ 10 m)</td><td class="n">3 mois (cas général, hors maison individuelle)</td><td>variable</td></tr>
<tr><td>Assurance</td><td>responsabilité civile obligatoire (art. 17)</td><td>non vérifié</td><td>décennale et dommages-ouvrage</td><td>pas de décennale légale</td></tr>
<tr><td>Fin de chantier</td><td>certificat de conformité</td><td>récolement et conformité</td><td>DOE, déclaration d'achèvement</td><td>certificate of occupancy</td></tr>
</table></div>
<div class="col"><p>La zone CEMAC n'a pas de texte commun sur le permis de construire ni sur les professions du bâtiment : chaque pays applique son propre droit.</p></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Du général au détail</h3><p>Esquisse, avant-projets, permis, projet, marchés, exécution, réception : chaque phase précise la précédente.</p></li>
<li><b>2</b><h3>Un architecte inscrit</h3><p>Au Congo comme au Cameroun et en France, un R+2 passe par un architecte inscrit à l'Ordre et par un ingénieur pour les calculs.</p></li>
<li><b>3</b><h3>Une conformité à la fin</h3><p>Le bâtiment s'occupe après le certificat de conformité, avec les plans tels que construits.</p></li>
</ol>
<div class="note"><b>Document pédagogique.</b> Les textes évoluent : vérifiez toujours la version en vigueur et les règles de votre commune auprès de la mairie et de l'Ordre des architectes.</div>'''),
],
sources=[
("Loi n° 6-2019 du 5 mars 2019 portant code de l'urbanisme et de la construction (Congo), articles 14, 17, 202 à 208, 214 à 217", "https://www.unicongo.cg/wp-content/uploads/2023/03/Loi-n%C2%B06-2019-du-5-mars-2019-portant-Code-de-l_urbanisme-et-de-la-construction.pdf"),
("Loi n° 10-2025 du 28 mai 2025 sur la profession d'architecte (Congo), articles 30, 32, 38, 40, 41, 45, 46", "https://www.sgg.cg/textes-officiels/lois/2025/congo-loi-2025-10.pdf"),
("Décret n° 2014-246 du 28 mai 2014 relatif au permis de construire (Congo), article 16", "https://www.unicongo.cg/wp-content/uploads/2023/03/Decret-n%C2%B02014-246_2014_Construction-Habitat-_Permis-de-construire.pdf"),
("Loi n° 2004/003 du 21 avril 2004 régissant l'urbanisme au Cameroun", "https://faolex.fao.org/docs/pdf/cmr50066.pdf"),
("Décret n° 2008/0739/PM du 23 avril 2008 (Cameroun), règles d'utilisation du sol et de la construction", "https://faolex.fao.org/docs/pdf/cmr151431.pdf"),
("Décret n° 2013/0042/PM (Cameroun), article 25 nouveau", "https://garoua.eregulations.org/media/decret_regles-utilisation-sol-construction.pdf"),
("France : code de l'urbanisme, article R.423-23 (délais d'instruction)", None),
("France : notice du permis de construire (cerfa 51434)", "https://www.formulaires.service-public.gouv.fr/cerfas/16700/notice/51434"),
("France : code de la commande publique, articles R.2431-8 à R.2431-18 (éléments de mission de maîtrise d'œuvre)", "https://www.code-commande-publique.com/articles-r2431-8-a-r2431-18/"),
("France : recours obligatoire à l'architecte, note de la préfecture du Pas-de-Calais", "https://www.pas-de-calais.gouv.fr/content/download/29746/198768/file/note%20MA%20%20recours%20%C3%A0%20un%20architecte.pdf"),
("International Building Code 2021, sections 107.1 et 111.1, chapitre 17", "https://codes.iccsafe.org/content/IBC2021P2/index"),
("American Institute of Architects, « Defining the architect's basic services »", "https://www.aia.org/resource-center/defining-the-architects-basic-services"),
],
liens=[("Épisode 3 : organiser l'espace et les plans", "/serie-r-plus-2/03-organiser-l-espace-et-les-plans/"), ("Le pôle Architecture", "/poles/architecture/")],
fichiers=[],
post=dict(citation="Tout cela doit être fait en tenant compte de la solidité, de l'utilité et de la beauté.", original="Haec autem ita fieri debent, ut habeatur ratio firmitatis, utilitatis, venustatis.", auteur="Vitruve", qualite="architecte et ingénieur romain",
          source="De architectura, livre I, chapitre 3, § 2 (vers 15 av. J.-C.)", url_source="https://en.wikiquote.org/wiki/Vitruvius", traduit=True, langue="latin",
          texte="📑 *Série · Concevoir un R+2 à Pointe-Noire* (épisode 4 sur 13)\n\nEsquisse, APS, APD, permis, exécution, réception : quels documents l'architecte doit-il produire, et qui les valide ?\n\n✅ le permis de catégorie II au Congo (loi n° 6-2019)\n✅ le contrôle technique obligatoire dès un étage\n✅ comparaison Congo, Cameroun, France, États-Unis\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/04-livrables-de-l-architecte/"),
)
