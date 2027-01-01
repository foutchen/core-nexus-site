# -*- coding: utf-8 -*-
F = lambda nom, alt, leg: f'<figure class="fig"><img src="/serie-r-plus-2/figures/{nom}.svg" alt="{alt}"><figcaption>{leg}</figcaption></figure>'
OK = '<span class="ok">{}</span>'.format; KO = '<span class="ko">{}</span>'.format
def HERO(t, al): return f'''<svg viewBox="0 0 480 360" role="img" aria-label="{al}"><defs><marker id="ah16" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<rect x="70" y="52" width="196" height="138" rx="4" class="wbg ln"/><rect x="54" y="72" width="196" height="138" rx="4" class="wbg ln"/><rect x="38" y="92" width="196" height="138" rx="4" class="bx"/>
<path class="ln" d="M62 116H210V188H62ZM122 116V158M122 158H62M166 116V188"/><path class="ln thin" d="M38 204H234M158 204V230M200 204V230"/><text x="217" y="222" class="lb" style="font-size:13px" text-anchor="middle">A02</text><text x="136" y="260" class="sk sm" text-anchor="middle">{t[0]}</text>
<path class="lc" d="M248 168H292" marker-end="url(#ah16)"/>
<rect x="304" y="70" width="142" height="204" rx="12" class="ln" fill="#fff"/><rect x="346" y="58" width="58" height="22" rx="8" class="fy"/>
<path class="lc thick" d="M322 112l7 8 13-15M322 152l7 8 13-15M322 232l7 8 13-15"/><path class="ln" d="M324 186l14 14M338 186l-14 14"/><path class="ln thin" d="M356 114H428M356 154H418M356 194H424M356 234H410"/>
<text x="375" y="302" class="sk sm" text-anchor="middle">{t[1]}</text><text x="240" y="336" class="sk" text-anchor="middle">{t[2]}</text></svg>'''
EP = dict(
num=16, slug='16-dossier-final', pole=7,
titre="Le dossier final : ranger, contrôler, livrer",
question="Que contient un dossier de plans prêt à construire, et comment être sûr qu'il est juste ?",
chapo="Seize épisodes, une seule maison. Il reste à tout ranger dans un dossier clair, puis à le contrôler ligne par ligne. Nous l'avons fait sur notre propre plan : six lignes sont bonnes, cinq demandent une réserve et quatre sont à corriger. Voici lesquelles.",
hero_svg=HERO(('les planches', 'la liste de contrôle', 'on vérifie avant de livrer'), "Une pile de planches A3 reliée par une flèche à une liste de contrôle où une ligne est refusée"),
sections=[
dict(id='dossier', toc='Le dossier', titre='Un dossier en cinq parties', html='''<div class="col"><p>Un bon dossier se lit sans son auteur. Le maçon, la mairie et la banque y trouvent chacun leur page. L'ordre est toujours le même : on part du terrain, on finit par les calculs.</p></div>'''
+F('ep16-arbre', "L'arbre du dossier : couverture et sommaire, puis A situation, B architecture, C lots techniques, D perspectives, E notes de calcul", "L'ordre du dossier, de la couverture aux calculs.")+
'''<div class="tbl"><table><tr><th>Dossier de base d'une maison</th><th>Chez nous</th><th>Reste à faire</th></tr>
<tr><td>Situation, plan de masse</td><td>A01, et le terrain de l'épisode 1</td><td>une planche au 1/100 pour le permis</td></tr>
<tr><td>Niveaux cotés et meublés, toiture</td><td>A02, A03, A04, A09</td><td>'''+OK('complet')+'''</td></tr>
<tr><td>Deux coupes, quatre façades</td><td>A05 à A08, A10</td><td>'''+OK('complet')+'''</td></tr>
<tr><td>Structure de principe</td><td>S01, S02, F09 à F11</td><td>'''+OK('complet')+'''</td></tr>
<tr><td>Eau, pluie, électricité, éclairage, air</td><td>dessins des épisodes 7, 12, 13 et 14</td><td>un plan par réseau, en A3</td></tr>
<tr><td>Tableaux des surfaces et des ouvertures</td><td>épisodes 5 et 6</td><td>une page commune</td></tr>
<tr><td>Vues 3D</td><td>images de la série</td><td>'''+OK('complet')+'''</td></tr></table></div>
<div class="col"><p><b>Adapter l'effort.</b> Une famille n'a pas besoin de cent documents. Elle a besoin de ceux-là, justes et lisibles. Pour le permis au Congo, un R+2 demande aussi le titre de propriété, l'extrait cadastral, des plans signés par un architecte inscrit à l'ordre et une étude de sol, en trois exemplaires (décret n° 2024-209, articles 2 et 4).</p></div>'''),
dict(id='planches', toc='Les planches', titre='Une planche, une échelle, un cartouche', html='''<div class="col"><p>Le <b>cartouche</b> est le cadre en bas de la planche. Il donne le titre, le numéro, l'échelle, la date et l'<b>indice</b>. L'indice est la lettre de la version : A, puis B après une correction. Sans lui, deux ouvriers peuvent travailler sur deux plans différents.</p>
<ul class="lst"><li><b>Format A3</b> : il s'imprime partout et se lit sur une table de chantier.</li><li><b>Une seule échelle par planche</b>, pour pouvoir mesurer avec une règle.</li><li><b>Un plan par réseau</b> : l'eau d'un côté, le courant de l'autre. C'est plus lisible, et chaque entreprise reçoit le sien.</li></ul></div>
<div class="calc"><span>Exemple de calcul : quelle échelle choisir ?</span><ol><li>Le plan et ses cotes occupent 20,6 m de large. Une planche A3 offre 39,6 cm utiles.</li><li>Au 1/50 : 20,6 ÷ 50 = 41,2 cm. '''+KO('NON')+''', ça dépasse.</li><li>Au 1/80 : 20,6 ÷ 80 = <b>25,8 cm</b>. '''+OK('OK')+''', c'est notre choix.</li></ol></div>
<figure class="fig plan"><img src="/serie-r-plus-2/plans/A02-planche-complete.svg" alt="Planche du rez-de-chaussée avec son cadre et son cartouche"><figcaption>Une planche complète : le plan, ses cotes, son échelle et son cartouche.</figcaption></figure><figure class="fig plan"><img src="/serie-r-plus-2/plans/A05-coupe-sejour.svg" alt="Coupe de la maison sur le séjour et la cuisine, avec les trois niveaux"><figcaption>La coupe sur le séjour : elle donne les hauteurs que le plan ne montre pas.</figcaption></figure>'''),
dict(id='donnees', toc='Un seul fichier', titre='Un seul fichier pour tout dessiner et tout calculer', html='''<div class="col"><p>Le piège d'un projet, c'est la même cote écrite à dix endroits. On la change neuf fois et on oublie la dixième. Nous avons donc écrit la maison une seule fois : axes, murs, portes, fenêtres, poteaux, niveaux, meubles. Des scripts en tirent le reste.</p></div>'''
+F('ep16-donnees', "Un fichier de données en haut, relié aux plans, aux calculs, aux tableaux de surfaces et à la maquette 3D", "C'est ce que nous avons fait pour cette série. Déplacer une porte change une ligne, et tout suit.")+
'''<div class="col"><p><b>L'inconvénient :</b> une erreur dans le fichier se retrouve partout. C'est pourquoi le contrôle vient après, et qu'il se fait sur les planches, pas dans le fichier.</p>
<ul class="lst"><li><b>Essayer en petit</b> : une image de 400 × 250 points a 16 fois moins de points qu'une image de 1 600 × 1 000. On règle la lumière en petit, puis on lance la grande une seule fois.</li>
<li><b>Travailler sur une copie</b> du modèle Revit, jamais sur l'original, et vérifier l'espace libre du disque avant de lancer.</li>
<li><b>Modéliser les réseaux avant de figer les plafonds</b> : c'est la maquette qui montre la gaine trop basse ou la porte posée sur un poteau.</li></ul>
<h3 style="margin-top:22px">Le BIM et l'IFC en deux mots</h3><p>Le <b>BIM</b> est une façon de travailler à plusieurs sur une seule maquette, où chaque mur sait qu'il est un mur. L'<b>IFC</b> est le format ouvert qui permet de l'échanger entre logiciels différents (norme ISO 16739-1). L'architecte, l'ingénieur et l'électricien gardent chacun leur outil. Le <b>BCF</b> transporte leurs remarques, avec la vue et l'objet concernés.</p></div>'''),
dict(id='calcul', toc='Calculs et signatures', titre='La note de calcul, et qui signe', html='''<div class="col"><p>La <b>note de calcul</b> explique pourquoi la maison tient. Un autre ingénieur doit pouvoir la refaire. Elle contient les hypothèses, un seul règlement (BAEL 91 ou Eurocode 2, jamais un mélange), la descente de charges, puis chaque élément : poutres, poteaux, semelles, escalier, balcon. Les plans de ferraillage et la liste des aciers suivent.</p>
<p>Dans chaque document, on distingue trois sortes de valeurs :</p></div>
<div class="tbl"><table><tr><th>Sorte</th><th>Exemple chez nous</th><th>Ce qu'on en fait</th></tr><tr><td><b>Mesuré</b></td><td>1,15 m entre l'îlot et le plan de travail</td><td>on l'écrit avec la cote</td></tr><tr><td><b>Calculé</b></td><td>49,6 A pour un logement</td><td>on montre l'opération</td></tr><tr><td><b>Supposé</b></td><td>un sol qui porte 0,20 MPa</td><td>on le confirme avant le chantier</td></tr></table></div>
<div class="col"><p><b>Au Congo</b>, pour une maison à étages : l'architecte inscrit établit le projet (loi n° 6-2019, article 203). Un ingénieur ou un bureau agréé signe les calculs à partir de 50 millions de FCFA de travaux (décret n° 2024-209, article 4). Un contrôle technique est obligatoire dès qu'il y a un étage (article 14 de la loi). À la fin, le certificat de conformité vient avant l'emménagement (articles 215 et 217).</p></div>'''),
dict(id='controle', toc='Le contrôle', titre='La liste de contrôle, passée pour de vrai', html=F('ep16-controle', "Les quinze lignes de la liste de contrôle : six bonnes, cinq avec réserve, quatre à corriger", "Quinze questions, quinze réponses honnêtes.")+
'''<div class="tbl"><table><tr><th>Ligne</th><th>Ce qu'on a trouvé</th><th>Verdict</th></tr>
<tr><td>1. Reculs, emprise</td><td>6,00 m de la rue, 4,80 m au balcon, pour 4 m ; 2,28 m sur les côtés, pour 2 m ; emprise 25,5 %</td><td>'''+OK('bon')+'''</td></tr>
<tr><td>2. Surfaces</td><td>92,6 m² partout. La somme des surfaces arrondies donne 92,8 m² : c'est l'arrondi</td><td>'''+OK('bon')+'''</td></tr>
<tr><td>3. Passages</td><td>0,60 m devant le lavabo de la salle d'eau, pour 0,61 m ; 0,53 m devant le lave-linge, pour 1,06 m</td><td>'''+KO('à corriger')+'''</td></tr>
<tr><td>4. Portes</td><td>celle de la salle d'eau ouvre face au WC ; la porte d'entrée ouverte ne laisse que 0,55 m devant celle de la chambre 1</td><td>'''+KO('à corriger')+'''</td></tr>
<tr><td>5. Poteaux</td><td>l'angle du réfrigérateur entre de 5 cm dans le poteau C2</td><td>'''+KO('à corriger')+'''</td></tr>
<tr><td>6. Hauteur libre</td><td>2,81 m au plafond, 2,61 m sous les poutres, pour 2,03 m (Furushio, p. 202)</td><td>'''+OK('bon')+'''</td></tr>
<tr><td>7. Fenêtres et air</td><td>salle de bains : 7,9 % de vitrage, pour 8 % ; chambres ouvertes sur une seule façade</td><td><b>réserve</b></td></tr>
<tr><td>8. Soleil</td><td>au sud, le balcon ombre toute la baie. Au nord, la casquette ombre 1,39 m des 2,40 m de la baie de la cuisine, le 21 juin à midi</td><td><b>réserve</b></td></tr>
<tr><td>9. Sol fini, pluie</td><td>toit, descentes et tuyaux vers la rue sont dessinés ; restent le niveau du caniveau et l'accord de la mairie</td><td><b>réserve</b></td></tr>
<tr><td>10. Fosse, bâche, groupe</td><td>tous placés et accessibles ; la fosse vide pèse 126 kN et l'eau du sol peut pousser 140 kN</td><td><b>réserve</b></td></tr>
<tr><td>11. Secours</td><td>chaque chambre a une fenêtre assez grande, les détecteurs sont dessinés (épisode 14)</td><td>'''+OK('bon')+'''</td></tr>
<tr><td>12. Vue de l'entrée</td><td>pas de WC visible, mais le pied du lit de la chambre 1, porte ouverte</td><td>'''+KO('à corriger')+'''</td></tr>
<tr><td>13. Ancienne version</td><td>aucune pièce de l'ancien plan sur les planches</td><td>'''+OK('bon')+'''</td></tr>
<tr><td>14. Cartouche</td><td>titre, numéro et échelle ; il manque le client, l'indice et la date, car la série n'est pas un chantier</td><td><b>réserve</b></td></tr>
<tr><td>15. Hypothèses</td><td>écrites dans chaque épisode</td><td>'''+OK('bon')+'''</td></tr></table></div>
<div class="col"><p>Un script aide à ne rien rater : il compare chaque meuble à chaque poteau, et chaque porte ouverte à ses voisines. C'est lui qui confirme les lignes 4 et 5.</p></div>'''),
dict(id='corriger', toc='Corriger', titre='Corriger sans casser le plan', html=F('ep16-defauts', "Plan d'un logement avec onze points numérotés : six à corriger en rouge et cinq réserves en ocre", "Les points du logement, à leur place. En rouge, à corriger. En ocre, à connaître et à accepter ou à améliorer.")+
'''<div class="tbl"><table><tr><th>Point</th><th>Correction proposée</th><th>Ce qu'elle coûte</th></tr>
<tr><td>Lavabo de la salle d'eau</td><td>une vasque de 42 cm au lieu de 45 : 0,63 m</td><td>3 cm de vasque</td></tr>
<tr><td>Lave-linge</td><td>le tourner vers la porte, contre la façade : 1,78 m</td><td>un bac réduit à 0,50 m</td></tr>
<tr><td>Réfrigérateur</td><td>le pousser de 5 cm vers le nord</td><td>5 cm de plan de travail</td></tr>
<tr><td>WC face à la porte</td><td>déplacer le WC</td><td>revoir l'évacuation</td></tr>
<tr><td>Entrée et chambre 1</td><td>un ferme-porte à la chambre, un arrêt de porte à l'entrée</td><td>une porte moins libre</td></tr>
<tr><td>Salle de bains</td><td>une fenêtre de 0,90 × 0,90 m : 8,8 %</td><td>10 cm de mur</td></tr></table></div>
<div class="col"><ul class="lst"><li><b>Garder l'esprit du plan.</b> On ne retourne pas la maison pour un lavabo. Les deux pôles, la cuisine ouverte et l'escalier derrière le claustra restent.</li>
<li><b>Une question par version.</b> Si on change trois choses à la fois, on ne sait plus laquelle plaît et laquelle gêne. On corrige, on montre, on valide, puis on passe à la suivante.</li>
<li><b>Accepter sans cacher.</b> Le triangle de la cuisine a un côté de 2,76 m pour 2,70 m, et il n'y a pas de WC pour les invités. On le dit au propriétaire : c'est lui qui décide.</li></ul></div>'''),
dict(id='critiquer', toc='Critiquer un plan', titre="Critiquer le plan de quelqu'un d'autre", html='''<ol class="meth">
<li><b>Mesurer</b><p>Vérifier l'échelle avec une cote connue : une porte, une façade relevée sur place.</p></li>
<li><b>Suivre les gens</b><p>Un trajet par personne : la famille, les visiteurs, le personnel, les courses, les poubelles, les secours.</p></li>
<li><b>Passer la liste de contrôle</b><p>Les quinze lignes ci-dessus, sans en sauter.</p></li>
<li><b>Rendre un tableau</b><p>Constat mesuré, règle et source, conséquence, correction. On classe en trois niveaux : sécurité et eau, usage, confort.</p></li>
<li><b>Dire ce qui est réussi</b><p>Sinon, la correction risque de le supprimer. Chez nous : le séjour traversé par l'air, les pièces d'eau superposées, le balcon qui fait de l'ombre.</p></li></ol>
<div class="tbl"><table><tr><th>Niveau</th><th>Constat mesuré</th><th>Règle et source</th><th>Conséquence et correction</th></tr>
<tr><td><b>Sécurité, eau</b></td><td>fosse vide : 126 kN contre 140</td><td>flottaison, épisode 12</td><td>elle remonte : la remplir aussitôt vidée, ou la lester</td></tr>
<tr><td><b>Usage</b></td><td>0,53 m devant le lave-linge</td><td>1,06 m, Malviya, p. 39</td><td>on se baisse mal : tourner la machine vers la porte</td></tr>
<tr><td><b>Confort</b></td><td>vitrage de 7,9 %</td><td>8 %, Furushio, p. 184</td><td>un peu sombre : fenêtre de 0,90 m</td></tr></table></div>
<div class="col"><h3>Les livres aussi se trompent</h3><ul class="lst">
<li>Furushio, p. 106 : 44 pouces font 1,12 m, pas 1,22 m. P. 146 : 42 pouces font 1,07 m, pas 1,02 m.</li>
<li>Malviya, p. 10 : 7,17 × 5,57 m dans le texte, 7,46 × 4,57 m sur le dessin. P. 45 : une assise de douche de 881 mm écrite, 381 mm dessinée. P. 149 : une rampe de 5 % dans le texte, 8,3 % sur le dessin.</li>
<li>Les deux décrivent des maisons en bois et des appareils américains. Nos murs sont en parpaings de 15 ou 20 cm, plus l'enduit : les pièces se recalculent.</li></ul></div>'''),
dict(id='livrer', toc='Livrer', titre='Le message de livraison', html='''<div class="col"><p>On n'envoie pas un dossier sans un mot. Le message tient en quatre parties : le résultat en une phrase, le lien, trois à cinq points fragiles classés par gravité, puis la décision attendue. Et on demande l'accord avant de le montrer hors du projet.</p></div>
<div class="note"><b>Notre message :</b> « Le dossier de la maison est prêt : trois logements de 93 m² sur trois niveaux, plans, calculs et images. »</div>
<ol class="meth">
<li><b>Le risque de chute</b><p>Aux étages, la baie nord de la cuisine descend jusqu'au sol. Nous proposons un garde-corps de 1,00 m.</p></li>
<li><b>Le sol</b><p>Les semelles sont calculées pour 0,20 MPa. Seule l'étude de sol peut le confirmer, avec le niveau de l'eau.</p></li>
<li><b>La fosse</b><p>Elle peut remonter si on la vide quand l'eau du sol est haute.</p></li>
<li><b>La rue</b><p>Son niveau fixe celui du sol fini et la sortie de l'eau de pluie.</p></li>
<li><b>Le confort</b><p>Les corrections de plan et la casquette de la cuisine.</p></li></ol>
<div class="col" style="margin-top:18px"><p><b>La décision attendue, une seule :</b> « Acceptez-vous le garde-corps devant la baie nord de la cuisine ? » Les autres viendront une par une.</p></div>
{{rendu:ep16-finale}}'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Un ordre, une source</h3><p>Cinq parties, de la situation aux calculs, tirées d'un seul fichier de données.</p></li>
<li><b>2</b><h3>Un contrôle honnête</h3><p>Quinze lignes : 6 bonnes, 5 réserves, 4 à corriger. Un dossier sans défaut est souvent un dossier non vérifié.</p></li>
<li><b>3</b><h3>Une décision à la fois</h3><p>Le plus grave d'abord, une question par version, et le propriétaire choisit en sachant tout.</p></li></ol>
<div class="col" style="margin-top:18px"><p><b>Fin de la série.</b> D'un terrain vide (épisode 1) à un dossier contrôlé, vous avez suivi une seule maison. Reprenez la méthode sur la vôtre, et commencez par le premier épisode.</p></div>'''),
],
sources=[
("Luis Furushio, Graphic Guide to Residential Design (2024), p. 106, 136, 146, 184 et 202", None),
("Bhupeshkumar Malviya, 07Sketches, The Essential Guide to Architecture and Interior Designing (2024), p. 10, 39, 45, 47 et 149", None),
("Loi n° 6-2019 du 5 mars 2019 (Congo), articles 6, 14, 203, 215 et 217", "https://www.unicongo.cg/wp-content/uploads/2023/03/Loi-n%C2%B06-2019-du-5-mars-2019-portant-Code-de-l_urbanisme-et-de-la-construction.pdf"),
("Décret n° 2024-209 du 23 mai 2024 (Congo), dossier de permis, articles 2 et 4", "https://liziba.cg/wp-content/uploads/2024/09/Decret-n%C2%B02024-209-du-23-mai-2024-determinant-le-contenu-du-dossier-technique-de-demande-de-permis-de-construireainsi-que-les-procedures-dinstruction-pour-chaque-categorie.pdf"),
("buildingSMART, Industry Foundation Classes (IFC), norme ISO 16739-1:2024", "https://www.buildingsmart.org/standards/bsi-standards/industry-foundation-classes/"),
("buildingSMART, BIM Collaboration Format (BCF)", "https://www.buildingsmart.org/standards/bsi-standards/bim-collaboration-format-bcf"),
],
liens=[("Épisode 15 : matériaux et ambiance", "/serie-r-plus-2/15-materiaux-et-ambiance/"), ("Épisode 1 : le projet, l'équipe et le terrain", "/serie-r-plus-2/01-le-projet-et-la-parcelle/"), ("Concept clé : le BIM", "/concepts/bim/")],
fichiers=[],
rendus={'ep16-finale': ("La maison terminée vue de la rue, avec ses lames de bois, son cadre de pierre et son claustra", "La maison de la série, du premier trait au dossier final.")},
image=dict(figure='figures/ep16-controle.svg', points=["15 lignes de contrôle", "6 bonnes, 5 réserves, 4 à corriger", "Une seule décision à la fois"]),
post=dict(citation="Si le concepteur d'un réacteur réel se trompe, il porte son erreur autour du cou : elle ne peut pas être effacée. Tout le monde peut la voir.", original="If the practical-reactor designer errs, he wears the mistake around his neck; it cannot be erased. Everyone can see it.", auteur="Hyman G. Rickover", qualite="amiral et ingénieur, père de la propulsion nucléaire navale américaine",
 source="Mémorandum « Paper Reactors, Real Reactors », 5 juin 1953, The Journal of Reactor Science and Technology, vol. 3, n° 3", url_source="https://whatisnuclear.com/rickover.html", traduit=True, langue="anglais",
 texte="📐 *Série · Concevoir un R+2* (épisode 16 sur 16, le dernier)\n\n🔎 *Nous avons contrôlé notre propre plan, ligne par ligne.* Résultat : 6 bonnes, 5 réserves, 4 à corriger.\n\n✅ l'ordre d'un dossier prêt à construire\n✅ la liste de contrôle en 15 lignes, à reprendre chez vous\n✅ les erreurs trouvées, même dans les livres\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/16-dossier-final/"),
)
EP['en'] = dict(
titre="The final set of documents: file, check, deliver",
question="What goes into a set of drawings ready to build, and how can we be sure it is right?",
chapo="Sixteen episodes, one house. What remains is to gather everything in a clear file, then check it line by line. We did this on our own plan: six lines are good, five call for caution and four need fixing. Here they are.",
hero_svg=HERO(('the sheets', 'the checklist', 'check before you deliver'), "A stack of A3 sheets linked by an arrow to a checklist where one line is rejected"),
sections=[
dict(id='dossier', toc='The file', titre='A file in five parts', html='''<div class="col"><p>A good file can be read without its author. The mason, the town hall and the bank each find their page. The order never changes: start from the plot, finish with the calculations.</p></div>'''
+F('ep16-arbre', "The tree of the file: cover and contents, then A location, B architecture, C technical trades, D 3D views, E calculation notes", "The order of the file, from the cover to the calculations.")+
'''<div class="tbl"><table><tr><th>Basic file for a house</th><th>Ours</th><th>Still to do</th></tr>
<tr><td>Location, site plan</td><td>A01, and the plot in episode 1</td><td>a 1/100 sheet for the permit</td></tr>
<tr><td>Dimensioned and furnished floors, roof</td><td>A02, A03, A04, A09</td><td>'''+OK('complete')+'''</td></tr>
<tr><td>Two sections, four elevations</td><td>A05 to A08, A10</td><td>'''+OK('complete')+'''</td></tr>
<tr><td>Outline structure</td><td>S01, S02, F09 to F11</td><td>'''+OK('complete')+'''</td></tr>
<tr><td>Water, rain, power, lighting, air</td><td>drawings in episodes 7, 12, 13 and 14</td><td>one A3 plan per service</td></tr>
<tr><td>Area and opening schedules</td><td>episodes 5 and 6</td><td>a single shared page</td></tr>
<tr><td>3D views</td><td>the images of the series</td><td>'''+OK('complete')+'''</td></tr></table></div>
<div class="col"><p><b>Match the effort to the client.</b> A family does not need a hundred documents. It needs these ones, correct and readable. For a permit in Congo, a three-storey house also requires the title deed, the land registry extract, plans signed by a registered architect and a soil investigation, in three copies (decree no. 2024-209, articles 2 and 4).</p></div>'''),
dict(id='planches', toc='The sheets', titre='One sheet, one scale, one title block', html='''<div class="col"><p>The <b>title block</b> is the frame at the bottom of the sheet. It says what you are looking at: title, number, scale, date and <b>revision</b>. The revision is the letter of the version: A, then B after a correction. Without it, two workers may be using two different drawings.</p>
<ul class="lst"><li><b>A3 format</b>: it prints anywhere and can be read on a site table.</li><li><b>A single scale per sheet</b>, so that you can measure with a ruler.</li><li><b>One plan per service</b>: water on one, power on another. It is clearer, and each contractor receives the right one.</li></ul></div>
<div class="calc"><span>Worked example: which scale?</span><ol><li>The plan and its dimensions take up 20.6 m in width. An A3 sheet offers 39.6 cm of usable width.</li><li>At 1/50: 20.6 ÷ 50 = 41.2 cm. '''+KO('NO')+''', it does not fit.</li><li>At 1/80: 20.6 ÷ 80 = <b>25.8 cm</b>. '''+OK('OK')+''', that is our choice.</li></ol></div>
<figure class="fig plan"><img src="/serie-r-plus-2/plans/A02-planche-complete.svg" alt="Ground floor sheet with its border and title block"><figcaption>A complete sheet: the plan, its dimensions, its scale and its title block.</figcaption></figure><figure class="fig plan"><img src="/serie-r-plus-2/plans/A05-coupe-sejour.svg" alt="Section of the house through the living room and kitchen, with the three levels"><figcaption>The section through the living room: it gives the heights that the plan cannot show.</figcaption></figure>'''),
dict(id='donnees', toc='A single file', titre='A single file to draw and calculate everything', html='''<div class="col"><p>The trap in any project is the same dimension written in ten places. You change it nine times and forget the tenth. So we wrote the house down only once: grid lines, walls, doors, windows, columns, levels, furniture. Scripts produce the rest.</p></div>'''
+F('ep16-donnees', "A data file at the top, linked to drawings, calculations, area schedules and the 3D model", "This is what we did for the series. Moving a door changes one line, and everything follows.")+
'''<div class="col"><p><b>The drawback:</b> an error in the file turns up everywhere. That is why the check comes afterwards, and is done on the sheets, not in the file.</p>
<ul class="lst"><li><b>Test small</b>: a 400 × 250 pixel image has 16 times fewer pixels than a 1,600 × 1,000 one. Set the light on the small one, then run the large one once.</li>
<li><b>Work on a copy</b> of the Revit model, never on the original, and check the free disk space before starting.</li>
<li><b>Model the services before fixing the ceilings</b>: the model is what reveals a duct that is too low or a door sitting on a column.</li></ul>
<h3 style="margin-top:22px">BIM and IFC in a few words</h3><p><b>BIM</b> is a way for several people to work on a single model, where each wall knows that it is a wall. <b>IFC</b> is the open format used to exchange it between different programs (standard ISO 16739-1). The architect, the engineer and the electrician each keep their own tool. <b>BCF</b> carries their comments, with the view and the object concerned.</p></div>'''),
dict(id='calcul', toc='Calculations and signatures', titre='The calculation note, and who signs', html='''<div class="col"><p>The <b>calculation note</b> explains why the house stands up. Another engineer must be able to redo it. It holds the assumptions, a single code (BAEL 91 or Eurocode 2, never a mixture), the load take-down, then each element: beams, columns, footings, staircase, balcony. Reinforcement drawings and the bar schedule follow.</p>
<p>In every document, we separate three kinds of values:</p></div>
<div class="tbl"><table><tr><th>Kind</th><th>Example in our house</th><th>What we do with it</th></tr><tr><td><b>Measured</b></td><td>1.15 m between the island and the worktop</td><td>we write the dimension</td></tr><tr><td><b>Calculated</b></td><td>49.6 A for one flat</td><td>we show the working</td></tr><tr><td><b>Assumed</b></td><td>soil that carries 0.20 MPa</td><td>we confirm it before work starts</td></tr></table></div>
<div class="col"><p><b>In Congo</b>, for a house with upper floors: a registered architect prepares the design (law no. 6-2019, article 203). An approved engineer or firm signs the calculations once the works reach 50 million CFA francs (decree no. 2024-209, article 4). Independent technical inspection is compulsory as soon as there is an upper floor (article 14 of the law). At the end, the certificate of conformity comes before moving in (articles 215 and 217).</p></div>'''),
dict(id='controle', toc='The check', titre='The checklist, applied for real', html=F('ep16-controle', "The fifteen lines of the checklist: six good, five with caution, four to fix", "Fifteen questions, fifteen honest answers.")+
'''<div class="tbl"><table><tr><th>Line</th><th>What we found</th><th>Verdict</th></tr>
<tr><td>1. Setbacks, footprint</td><td>6.00 m from the street, 4.80 m at the balcony, for 4 m; 2.28 m at the sides, for 2 m; 25.5% footprint</td><td>'''+OK('good')+'''</td></tr>
<tr><td>2. Areas</td><td>92.6 m² everywhere. Adding the rounded areas gives 92.8 m²: that is rounding</td><td>'''+OK('good')+'''</td></tr>
<tr><td>3. Clearances</td><td>0.60 m in front of the shower room washbasin, for 0.61 m; 0.53 m in front of the washing machine, for 1.06 m</td><td>'''+KO('to fix')+'''</td></tr>
<tr><td>4. Doors</td><td>the shower room door opens facing the WC; the open front door leaves only 0.55 m at the bedroom 1 door</td><td>'''+KO('to fix')+'''</td></tr>
<tr><td>5. Columns</td><td>the corner of the fridge runs 5 cm into column C2</td><td>'''+KO('to fix')+'''</td></tr>
<tr><td>6. Headroom</td><td>2.81 m to the ceiling, 2.61 m under the beams, for 2.03 m (Furushio, p. 202)</td><td>'''+OK('good')+'''</td></tr>
<tr><td>7. Windows and air</td><td>bathroom: 7.9% glazing, for 8%; bedrooms open on one side only</td><td><b>caution</b></td></tr>
<tr><td>8. Sun</td><td>to the south, the balcony shades the whole window. To the north, the canopy covers 1.39 m of the 2.40 m kitchen window at noon on 21 June</td><td><b>caution</b></td></tr>
<tr><td>9. Floor level, rain</td><td>roof, downpipes and pipes to the street are drawn; the gutter level and the town hall's agreement are still to come</td><td><b>caution</b></td></tr>
<tr><td>10. Tanks, generator</td><td>all placed and accessible; the empty septic tank weighs 126 kN and groundwater can push up with 140 kN</td><td><b>caution</b></td></tr>
<tr><td>11. Escape</td><td>each bedroom has a large enough window, and the detectors are drawn (episode 14)</td><td>'''+OK('good')+'''</td></tr>
<tr><td>12. View from the entrance</td><td>no WC in sight, but the foot of the bed in bedroom 1, with its door open</td><td>'''+KO('to fix')+'''</td></tr>
<tr><td>13. Old version</td><td>no room from the old plan on the sheets</td><td>'''+OK('good')+'''</td></tr>
<tr><td>14. Title block</td><td>title, number and scale; client, revision and date are missing, as the series is not a real site</td><td><b>caution</b></td></tr>
<tr><td>15. Assumptions</td><td>written down in every episode</td><td>'''+OK('good')+'''</td></tr></table></div>
<div class="col"><p>A script helps to miss nothing: it compares each piece of furniture with each column, and each open door with its neighbours. It is what confirms lines 4 and 5.</p></div>'''),
dict(id='corriger', toc='Fixing', titre='Fixing without breaking the plan', html=F('ep16-defauts', "Plan of a flat with eleven numbered points: six to fix in red and five cautions in ochre", "The points in the flat, where they occur. Red: to fix. Ochre: to know about, then accept or improve.")+
'''<div class="tbl"><table><tr><th>Point</th><th>Proposed fix</th><th>What it costs</th></tr>
<tr><td>Shower room washbasin</td><td>a 42 cm deep basin instead of 45: 0.63 m</td><td>3 cm of basin</td></tr>
<tr><td>Washing machine</td><td>turn it towards the door, against the outside wall: 1.78 m</td><td>a sink reduced to 0.50 m</td></tr>
<tr><td>Fridge</td><td>move it 5 cm to the north</td><td>5 cm of worktop</td></tr>
<tr><td>WC facing the door</td><td>move the WC</td><td>the drainage has to be revised</td></tr>
<tr><td>Entrance and bedroom 1</td><td>a door closer on the bedroom, a stop on the front door</td><td>a door that swings less freely</td></tr>
<tr><td>Bathroom</td><td>a 0.90 × 0.90 m window: 8.8%</td><td>10 cm of wall</td></tr></table></div>
<div class="col"><ul class="lst"><li><b>Keep the spirit of the plan.</b> Nobody turns a house around for a washbasin. The two wings, the open kitchen and the staircase behind the screen stay.</li>
<li><b>One question per version.</b> If three things change at once, you no longer know which one pleases and which one annoys. Fix, show, approve, then move to the next.</li>
<li><b>Accept without hiding.</b> One side of the kitchen triangle is 2.76 m for 2.70 m, and there is no guest WC. Tell the owner: the decision is theirs.</li></ul></div>'''),
dict(id='critiquer', toc='Reviewing a plan', titre="Reviewing somebody else's plan", html='''<ol class="meth">
<li><b>Measure</b><p>Check the scale against a known dimension: a door, a wall measured on site.</p></li>
<li><b>Follow the people</b><p>One route per person: family, visitors, staff, shopping, rubbish, rescue services.</p></li>
<li><b>Go through the checklist</b><p>The fifteen lines above, without skipping any.</p></li>
<li><b>Deliver a table</b><p>Measured finding, rule and source, consequence, fix. Sort into three levels: safety and water, use, comfort.</p></li>
<li><b>Say what works</b><p>Otherwise the fix may remove it. In our house: air flowing through the living room, stacked wet rooms, the balcony that gives shade.</p></li></ol>
<div class="tbl"><table><tr><th>Level</th><th>Measured finding</th><th>Rule and source</th><th>Consequence and fix</th></tr>
<tr><td><b>Safety, water</b></td><td>empty septic tank: 126 kN against 140</td><td>flotation, episode 12</td><td>it rises: refill it as soon as it is emptied, or add ballast</td></tr>
<tr><td><b>Use</b></td><td>0.53 m in front of the washing machine</td><td>1.06 m, Malviya, p. 39</td><td>hard to bend down: turn the machine towards the door</td></tr>
<tr><td><b>Comfort</b></td><td>7.9% glazing</td><td>8%, Furushio, p. 184</td><td>slightly dark: 0.90 m window</td></tr></table></div>
<div class="col"><h3>Books make mistakes too</h3><ul class="lst">
<li>Furushio, p. 106: 44 inches is 1.12 m, not 1.22 m. P. 146: 42 inches is 1.07 m, not 1.02 m.</li>
<li>Malviya, p. 10: 7.17 × 5.57 m in the text, 7.46 × 4.57 m on the drawing. P. 45: a shower seat written as 881 mm and drawn as 381 mm. P. 149: a 5% ramp in the text, 8.3% on the drawing.</li>
<li>Both describe timber-framed houses and American appliances. Our walls are 15 or 20 cm blockwork plus render: room sizes have to be worked out again.</li></ul></div>'''),
dict(id='livrer', toc='Delivery', titre='The delivery message', html='''<div class="col"><p>A file is never sent without a word. The message has four parts: the result in one sentence, the link, three to five weak points ranked by seriousness, then the decision expected. And we ask for approval before showing it outside the project.</p></div>
<div class="note"><b>Our message:</b> “The house file is ready: three flats of 93 m² on three levels, with drawings, calculations and images.”</div>
<ol class="meth">
<li><b>The risk of falling</b><p>On the upper floors, the north kitchen window goes down to the floor. We propose a 1.00 m guard-rail.</p></li>
<li><b>The soil</b><p>The footings are designed for 0.20 MPa. Only the soil investigation can confirm it, along with the groundwater level.</p></li>
<li><b>The septic tank</b><p>It may rise if emptied while the groundwater is high.</p></li>
<li><b>The street</b><p>Its level sets the finished floor level and the rainwater outlet.</p></li>
<li><b>Comfort</b><p>The plan corrections and the kitchen canopy.</p></li></ol>
<div class="col" style="margin-top:18px"><p><b>The decision expected, just one:</b> “Do you accept the guard-rail in front of the north kitchen window?” The others will follow one at a time.</p></div>
{{rendu:ep16-finale}}'''),
dict(id='retenir', toc='Key points', titre='Key points', html='''<ol class="steps">
<li><b>1</b><h3>One order, one source</h3><p>Five parts, from location to calculations, all drawn from a single data file.</p></li>
<li><b>2</b><h3>An honest check</h3><p>Fifteen lines: 6 good, 5 cautions, 4 to fix. A file with no defects is often a file nobody checked.</p></li>
<li><b>3</b><h3>One decision at a time</h3><p>The most serious first, one question per version, and an owner who chooses knowing everything.</p></li></ol>
<div class="col" style="margin-top:18px"><p><b>End of the series.</b> From an empty plot (episode 1) to a checked file, you have followed a single house. Take the method to your own, and start with the first episode.</p></div>'''),
],
sources=[
("Luis Furushio, Graphic Guide to Residential Design (2024), pp. 106, 136, 146, 184 and 202", None),
("Bhupeshkumar Malviya, 07Sketches, The Essential Guide to Architecture and Interior Designing (2024), pp. 10, 39, 45, 47 and 149", None),
("Loi n° 6-2019 du 5 mars 2019 (Congo), articles 6, 14, 203, 215 and 217 (in French)", "https://www.unicongo.cg/wp-content/uploads/2023/03/Loi-n%C2%B06-2019-du-5-mars-2019-portant-Code-de-l_urbanisme-et-de-la-construction.pdf"),
("Décret n° 2024-209 du 23 mai 2024 (Congo), building permit file, articles 2 and 4 (in French)", "https://liziba.cg/wp-content/uploads/2024/09/Decret-n%C2%B02024-209-du-23-mai-2024-determinant-le-contenu-du-dossier-technique-de-demande-de-permis-de-construireainsi-que-les-procedures-dinstruction-pour-chaque-categorie.pdf"),
("buildingSMART, Industry Foundation Classes (IFC), standard ISO 16739-1:2024", "https://www.buildingsmart.org/standards/bsi-standards/industry-foundation-classes/"),
("buildingSMART, BIM Collaboration Format (BCF)", "https://www.buildingsmart.org/standards/bsi-standards/bim-collaboration-format-bcf"),
],
liens=[("Episode 15: materials and atmosphere", "/serie-r-plus-2/15-materiaux-et-ambiance/"), ("Episode 1: the project, the team and the plot", "/serie-r-plus-2/01-le-projet-et-la-parcelle/"), ("Key concept: BIM", "/concepts/bim/")],
rendus={'ep16-finale': ("The finished house seen from the street, with its timber slats, stone frame and terracotta screen", "The house of the series, from the first line to the final file.")},
)
