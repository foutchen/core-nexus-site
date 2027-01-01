# -*- coding: utf-8 -*-
F = lambda nom, alt, leg: f'<figure class="fig"><img src="/serie-r-plus-2/figures/{nom}.svg" alt="{alt}"><figcaption>{leg}</figcaption></figure>'
def HERO(t, al):
    C = [('#f2ebdc', -36), ('#a86f3c', -18), ('#4f6d84', 0), ('#cda65c', 18), ('#a94f2b', 36)]
    cartes = ''.join(f'<g transform="rotate({a} 170 300)"><rect x="140" y="92" width="60" height="196" rx="9" fill="{c}" class="ct15"/><rect x="140" y="244" width="60" height="44" rx="6" fill="#fff" class="ct15"/></g>' for c, a in C)
    return f'''<svg viewBox="0 0 480 360" role="img" aria-label="{al}"><style>.ct15{{stroke:#1b1f22;stroke-width:2.4}}</style>{cartes}<circle cx="170" cy="300" r="8" class="mk"/>
<rect x="322" y="176" width="112" height="76" rx="16" fill="#4f6d84" class="ct15"/><rect x="306" y="226" width="144" height="42" rx="12" fill="#4f6d84" class="ct15"/><rect x="350" y="196" width="44" height="38" rx="7" fill="#a94f2b" class="ct15"/><path class="ln" d="M322 268v26M434 268v26"/><path class="ln" d="M288 312H468"/><rect x="284" y="298" width="188" height="12" rx="5" fill="#cda65c" class="ct15"/>
<circle cx="378" cy="76" r="26" class="fy"/><path class="lc" d="M378 36V24M378 128V116M338 76H326M430 76H418M350 48l-8-8M414 112l-8-8M350 104l-8 8M414 40l-8 8"/>
<text x="378" y="156" class="sk sm" text-anchor="middle">{t[0]}</text><text x="170" y="346" class="sk sm" text-anchor="middle">{t[1]}</text><text x="378" y="338" class="sk sm" text-anchor="middle">{t[2]}</text></svg>'''
EP = dict(
num=15, slug='15-materiaux-et-ambiance', pole=7,
titre="Matériaux et ambiance : des couleurs qui vont ensemble",
question="Comment choisir des matières qui durent près de la mer et des couleurs variées qui s'accordent ?",
chapo="On peut avoir des meubles de couleurs différentes sans fatiguer l'œil. Il suffit d'une méthode : partir des matières de la façade, limiter le nombre de teintes, puis essayer sur place. Ensuite, on choisit des matériaux que l'air humide et salé n'abîme pas trop vite.",
hero_svg=HERO(('à la lumière du jour', 'cinq couleurs au plus', 'un objet fort'), "Un nuancier de cinq couleurs à côté d'un fauteuil bleu avec un coussin terre cuite, sous la lumière du jour"),
sections=[
dict(id='palette', toc='La méthode', titre='Construire une palette en cinq étapes', html='''<div class="col"><p>Une <b>palette</b> est la petite liste des couleurs qu'on s'autorise. Les deux livres de la série disent la même chose : une seule ambiance, <b>quatre ou cinq couleurs au plus</b>, et un mur ou un objet fort par pièce (Furushio, p. 81 ; Malviya, p. 12 et 76).</p></div>'''
+F('ep15-methode', "Cinq étapes : partir des matières bois, pierre et terre cuite, choisir une base claire, deux couleurs qui se répondent, une touche, puis essayer le jour et le soir", "La méthode, montrée avec un exemple de teintes.")+
'''<ol class="meth">
<li><b>Partir des matières</b><p>Notre façade a déjà trois couleurs : le bois, la pierre et la terre cuite. L'intérieur les reprend, et la maison se lit d'un seul tenant.</p></li>
<li><b>Poser une base claire</b><p>Murs, plafond et sol en sable, lin ou écru. Une base claire renvoie la lumière jusqu'au fond de la pièce.</p></li>
<li><b>Choisir deux couleurs qui se répondent</b><p>La première pour le grand meuble, le canapé ou le lit. La seconde pour le fauteuil, et en plus clair pour les rideaux et le tapis.</p></li>
<li><b>Ajouter une touche</b><p>Une teinte plus vive, en petite quantité : deux coussins, un tableau, une lampe. C'est elle que l'œil retient.</p></li>
<li><b>Essayer sur place</b><p>Peindre un carton de 50 cm de côté. Le regarder contre le mur à midi, puis le soir sous la lampe. Le même bleu devient gris sous une lumière chaude de 2 700 K (épisode 14).</p></li></ol>
<div class="note"><b>Le dosage, en gros :</b> 60 % de base, 30 % pour les deux couleurs, 10 % pour la touche. C'est un repère d'usage chez les décorateurs, pas une règle de calcul.</div>'''),
dict(id='accord', toc='Accorder', titre='Pourquoi deux couleurs vont ensemble', html='''<div class="col"><p>Au XIXe siècle, le chimiste Michel-Eugène Chevreul dirige les teintures des Gobelins. On se plaint de ses noirs. Il découvre que la teinture est bonne : c'est la couleur voisine qui change ce que l'œil voit. Côte à côte, deux couleurs se poussent l'une l'autre.</p>
<ul class="lst">
<li><b>Deux couleurs éloignées</b>, comme le bleu et l'ocre, se renforcent. L'effet est vif : on adoucit donc les teintes.</li>
<li><b>Deux couleurs voisines</b>, comme le vert sauge et le bleu gris, se calment. L'effet est reposant, mais peut devenir fade sans une touche.</li>
<li><b>Le même degré de douceur</b> pour toutes : des teintes un peu grisées vont presque toujours ensemble. Une seule teinte criarde au milieu casse l'accord.</li></ul></div>'''
+F('ep15-palettes', "Le même séjour dessiné avec trois palettes d'exemple : terre et ardoise, jardin, bord de mer, chacune avec ses cinq couleurs", "Trois exemples pour le même séjour. Ils montrent la méthode. Le choix de la maison vient juste après.")+
'''<div class="col"><p>Dans les trois dessins, les meubles ont des couleurs différentes. Ils s'accordent parce que chaque couleur revient au moins deux fois : le canapé et le tableau, le fauteuil et un coussin, le tapis et les rideaux.</p></div>
<div class="img"><span>L'image à retenir</span><p>Une couleur seule a l'air d'une erreur. La même couleur répétée deux ou trois fois a l'air d'un choix.</p></div>'''),
dict(id='maison', toc='Notre choix', titre='La palette de la maison', html='''<div class="col"><p>Le Claustra a retenu cinq couleurs, posées sur du bois : <b>sable, terre cuite, bleu pétrole, vert sauge et moutarde</b>. Le sable est partout, sur les murs et les rideaux. Les quatre autres vont aux meubles.</p></div>'''
+F('ep15-choix', "Le séjour et la cuisine de la maison : canapé bleu pétrole, fauteuil moutarde, coussins terre cuite, meubles bas vert sauge, tabourets et suspensions terre cuite, sur fond sable", "La même palette dans deux pièces ouvertes l'une sur l'autre.")+
'''<div class="tbl"><table><tr><th>Pièce</th><th>L'objet fort</th><th>Ce qui lui répond</th></tr>
<tr><td>Séjour</td><td>le canapé bleu pétrole</td><td>fauteuil moutarde, coussins terre cuite et moutarde, tapis clair à motifs</td></tr>
<tr><td>Repas</td><td>les trois suspensions terre cuite</td><td>table de bois, chaises vert sauge et bleu pétrole</td></tr>
<tr><td>Cuisine</td><td>les meubles bas vert sauge</td><td>plan et îlot de pierre claire, tabourets et suspensions terre cuite</td></tr></table></div>
<div class="col"><ul class="lst">
<li><b>La terre cuite fait le lien.</b> Elle est dehors sur le claustra, au-dessus de la table, puis dans la cuisine. L'œil passe d'une pièce à l'autre sans rupture.</li>
<li><b>Le tapis réunit tout.</b> Son motif reprend le bleu, la terre cuite et la moutarde sur un fond clair.</li>
<li><b>L'inconvénient :</b> cinq couleurs, c'est le maximum. Un achat de plus dans une sixième teinte, et l'accord se perd. Et près de la baie, le tissu bleu foncé passera plus vite au soleil : des housses que l'on peut changer.</li></ul></div>'''),
dict(id='pieces', toc='Dans les pièces', titre='Un point fort par pièce, et un grand tapis', html='''<div class="tbl"><table><tr><th>Pièce</th><th>Le point fort</th><th>Le reste</th><th>Origine</th></tr>
<tr><td>Séjour</td><td>le canapé, face à la baie</td><td>murs clairs, un seul tapis</td><td>Furushio, p. 81</td></tr>
<tr><td>Repas</td><td>la suspension sur la table</td><td>table et chaises en bois</td><td>usage</td></tr>
<tr><td>Cuisine</td><td>les meubles bas, ou l'îlot</td><td>l'autre reste calme</td><td>usage</td></tr>
<tr><td>Chambres</td><td>le mur derrière le lit</td><td>linge clair, lumière chaude</td><td>Malviya, p. 12 et 76</td></tr>
<tr><td>Salles d'eau</td><td>un pan de carrelage</td><td>deux teintes, pas plus</td><td>usage</td></tr></table></div>
<div class="col"><p><b>Le tapis.</b> Un petit tapis sous la table basse fait flotter les meubles. Un grand tapis, qui passe sous tous les sièges, les réunit (Malviya, p. 9). Le nôtre fait <b>3,10 × 1,95 m</b> et passe sous l'avant du canapé. Si on ajoute un fauteuil, il doit tenir dessus lui aussi. Sous notre climat, on le prend fin et lavable, en coton ou en fibre synthétique : un tapis épais garde l'humidité.</p></div>
<div class="calc"><span>Exemple de calcul : la peinture de la chambre 2</span><ol>
<li>Tour de la pièce : 2 × (3,63 + 3,80) = 14,85 m. Hauteur : 2,81 m. Murs : 41,7 m².</li>
<li>On retire la baie (1,80 × 2,40 = 4,3 m²) et la porte (0,90 × 2,10 = 1,9 m²) : il reste <b>35,5 m²</b>.</li>
<li>Deux couches, avec un litre pour 10 m² : 35,5 × 2 ÷ 10 = <b>7,1 litres</b>.</li>
<li>Si seul le mur derrière le lit change de couleur : 3,80 × 2,81 = 10,7 m², soit 2,1 litres. Changer d'avis coûte alors un petit pot, pas une chambre entière.</li></ol></div>
<div class="col"><p class="small">Un litre pour 10 m² est notre hypothèse : le vrai rendement est écrit sur le pot.</p></div>'''),
dict(id='facade', toc='La façade', titre='La façade : trois matières à vivre et à entretenir', html=F('ep15-facade', "Façade sud avec ses lames de bois, son enduit clair, son cadre de pierre et son claustra de terre cuite, avec une qualité et un défaut pour chacun", "Chaque matière a sa qualité et son défaut.")+
'''<div class="col"><ul class="lst">
<li><b>Les lames de bois</b> ombrent la chambre 2. Elles prennent la pluie et le soleil : il faut un bois du cœur, naturellement durable, comme le doussié, le padouk ou le moabi. L'aubier, la partie claire du bord, n'est jamais durable. <b>L'inconvénient :</b> sans soin, le bois grise. Avec une huile ou un saturateur, il garde sa couleur, mais il faut recommencer régulièrement.</li>
<li><b>Le claustra de terre cuite</b> ne rouille pas, ne pourrit pas et laisse passer l'air. <b>L'inconvénient :</b> il retient la poussière, les toiles d'araignée et le sel. On le lave à l'eau douce, sans jet trop fort sur les joints, et on garde des pièces de rechange dès le départ.</li>
<li><b>Le cadre de pierre</b> demande peu de soin. <b>L'inconvénient :</b> il est lourd. Chaque pierre se colle ou s'accroche selon son poids, avec des attaches en inox.</li>
<li><b>L'enduit clair</b> renvoie le soleil. <b>L'inconvénient :</b> sous la pluie et l'humidité, les mousses et les salissures viennent vite.</li></ul></div>
<div class="calc"><span>Exemple de calcul : combien de bois à entretenir ?</span><ol>
<li>La façade compte 21 lames de 5 × 12 cm, sur 6,86 m de haut.</li>
<li>Tour d'une lame : 2 × (0,05 + 0,12) = 0,34 m. Surface : 21 × 6,86 × 0,34 = <b>49 m²</b>.</li>
<li>C'est plus que les murs d'une chambre. On le sait avant de choisir, pas après.</li></ol></div>
{{rendu:ep15-matieres}}'''),
dict(id='humidite', toc='Humidité et sel', titre="Des matériaux pour l'air humide et salé", html='''<div class="col"><p>L'air de la côte dépose du sel sur tout. Le sel attire l'eau, et l'eau salée ronge l'acier. En Nouvelle-Zélande, le code classe en zone exposée tous les terrains à moins de 500 m de la mer. Plus loin, l'humidité reste : elle gonfle les bois reconstitués et nourrit les moisissures.</p></div>
<div class="tbl"><table><tr><th>Où</th><th>On choisit</th><th>L'inconvénient</th><th>On évite</th></tr>
<tr><td>Sols</td><td>grès cérame, un carrelage très dense</td><td>dur, froid au pied, bruyant</td><td>moquette, stratifié</td></tr>
<tr><td>Fenêtres</td><td>aluminium laqué ou anodisé, ou bois dur</td><td>l'aluminium se lave, le bois se repeint</td><td>acier nu</td></tr>
<tr><td>Garde-corps, grilles</td><td>acier galvanisé puis peint, ou inox de bord de mer</td><td>l'inox coûte cher et se tache sans lavage</td><td>acier seulement peint</td></tr>
<tr><td>Murs intérieurs</td><td>peinture respirante et lessivable</td><td>se marque plus qu'une peinture brillante</td><td>papier peint, film plastique</td></tr>
<tr><td>Meubles de cuisine et de salle de bains</td><td>bois massif, contreplaqué marine, pieds réglables</td><td>plus lourds et plus chers</td><td>panneaux de particules</td></tr>
<tr><td>Vis et charnières</td><td>inox</td><td>plus cher à l'achat</td><td>acier zingué léger</td></tr></table></div>
<div class="col"><p class="small">Choix d'usage en climat chaud et humide.</p>
<p><b>Une peinture qui respire</b> laisse sortir la vapeur d'eau du mur. Sinon, l'eau reste derrière et la peinture cloque. En façade, l'agence française Qualité Construction conseille, pour les régions tropicales, une peinture d'imperméabilité souple, qui suit les petites fissures. Elle déconseille de l'appliquer là où l'eau peut entrer par l'arrière : on traite d'abord l'appui, l'acrotère et le joint.</p>
<p><b>Deux métaux différents ne se touchent pas.</b> En présence d'eau salée, l'un des deux se ronge. On glisse une bague en plastique entre une vis en inox et un cadre en aluminium.</p></div>'''),
dict(id='sols', toc='Les sols', titre='Quel sol dans quelle pièce', html=F('ep15-sols', "Plan d'un logement avec trois types de sol : grès cérame mat dans les pièces sèches, carrelage antidérapant dans les pièces d'eau, carrelage R11 au balcon et dans l'escalier", "Un sol mat partout, de plus en plus accrocheur quand l'eau approche.")+
'''<div class="col"><p>Un carrelage se teste sur un plan qu'on incline, jusqu'à ce qu'une personne glisse. Plus l'angle est grand, mieux le sol accroche.</p></div>
<div class="tbl"><table><tr><th>Classe</th><th>Glisse à partir de</th><th>Chez nous</th></tr>
<tr><td><b>B</b>, pieds nus mouillés</td><td class="n">18 à 24°</td><td>douche, salle de bains, buanderie</td></tr>
<tr><td><b>R11</b>, chaussures</td><td class="n">19 à 27°</td><td>balcon, palier, escalier, allée</td></tr></table></div>
<div class="col"><ul class="lst"><li><b>L'inconvénient</b> d'un sol rugueux : il se lave moins bien. On réserve donc le R11 aux endroits où il pleut.</li>
<li><b>L'escalier est derrière un claustra ouvert</b> : quand le vent pousse la pluie, les marches se mouillent. Chaque nez de marche est antidérapant et d'une teinte différente, pour qu'on le voie.</li>
<li><b>Garder deux mètres carrés de carreaux</b> de chaque modèle. Dans dix ans, le même n'existera plus.</li></ul></div>'''),
dict(id='local', toc='Sur place', titre='Ce qui se trouve et se répare sur place', html='''<div class="col"><p>Un beau matériau qu'on ne peut pas réparer devient une ruine. Avant de signer, on pose quatre questions au fournisseur :</p>
<ol class="meth"><li><b>Est-ce en stock ici ?</b><p>Un carreau commandé par bateau peut arrêter le chantier pendant des semaines.</p></li>
<li><b>Qui sait le poser ?</b><p>On demande à voir un chantier fait il y a cinq ans, pas une photo du catalogue.</p></li>
<li><b>Que fait-on si une pièce casse ?</b><p>La terre cuite, la brique, le bois local et le béton se remplacent sans commande lointaine.</p></li>
<li><b>Comment ça vieillit près de la mer ?</b><p>On regarde les maisons voisines : elles ont déjà fait l'essai.</p></li></ol></div>
{{rendu:ep15-planche}}'''),
dict(id='limites', toc='Les limites', titre='Ce qui va moins bien dans notre projet', html='''<div class="col"><ul class="lst">
<li><b>Trois matières en façade</b>, c'est le maximum. Le bois demande le plus de soin : 49 m² à reprendre, en partie depuis les balcons, en partie depuis une échelle ou un échafaudage.</li>
<li><b>Le claustra fait 3,70 m de large sur toute la hauteur</b> : l'extérieur se lave depuis le sol ou un échafaudage. Il faut le prévoir dans le budget d'entretien.</li>
<li><b>La baie du séjour est grande</b> : le soleil décolore les tissus foncés. Les couleurs fortes vont sur des housses qu'on peut laver et changer.</li>
<li><b>La buanderie est petite</b> (2,8 m²) et humide : pas de meuble en panneaux de particules, même gratuit.</li></ul></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Cinq couleurs au plus</h3><p>Une base claire, le bois, deux couleurs qui se répondent, une touche. Chacune revient au moins deux fois.</p></li>
<li><b>2</b><h3>Des matières pour la côte</h3><p>Grès cérame, aluminium ou bois dur, acier galvanisé puis peint, peinture qui respire.</p></li>
<li><b>3</b><h3>L'entretien se choisit</h3><p>Chaque matière a son défaut. On le connaît, on le chiffre, puis on décide.</p></li></ol>
<div class="col" style="margin-top:18px"><p>Il reste à rassembler tous ces choix dans un dossier clair et à le vérifier ligne par ligne : c'est l'épisode 16.</p></div>'''),
],
sources=[
("Luis Furushio, Graphic Guide to Residential Design (2024), p. 81", None),
("Bhupeshkumar Malviya, 07Sketches, The Essential Guide to Architecture and Interior Designing (2024), p. 9, 12 et 76", None),
("M. E. Chevreul, De la loi du contraste simultané des couleurs et de l'assortiment des objets colorés, édition de 1889", "https://archive.org/download/gri_c00033125008481547/gri_c00033125008481547_djvu.txt"),
("ATIBT, durabilité des bois tropicaux et classes d'emploi", "https://www.atibt.org/files/upload/technical-publications/ATIBT-Fiche-Durabilite.pdf"),
("Pôle Excellence Bois, guide des bonnes pratiques du bardage bois", "https://www.poleexcellencebois.fr/uploads/contents/Guide_Bonnes_Pratiques_Bardage_Bois_A4_VF.pdf"),
("Agence Qualité Construction, revêtements extérieurs des ouvrages neufs outre-mer, fiche D.05", "https://qualiteconstruction.com/wp-content/uploads/2024/01/fi-pathologie-batiment-d05-revetements-exterieurs-ouvrages-neufs-outre-mer.pdf"),
("Villeroy & Boch, classes de résistance au glissement des carrelages (en anglais)", "https://villeroy-boch-tiles.com/wp-content/uploads/2026/05/VuB_Technische-Informationen_01_Trittsicherheit-Rutschhemmung_2026-01-01_EN.pdf"),
("BRANZ, corrosion des métaux et zones exposées (en anglais)", "https://www.branz.co.nz/documents/1211/FS_Metal_Corrosion_5_v2.pdf"),
],
liens=[("Épisode 14 : électricité et éclairage", "/serie-r-plus-2/14-electricite-et-eclairage/"), ("Épisode 16 : le dossier final", "/serie-r-plus-2/16-dossier-final/"), ("Concept clé : corrosion et revêtements", "/concepts/corrosion-et-revetements/")],
fichiers=[],
rendus={'ep15-matieres': ("Gros plan sur la façade à la rencontre du cadre de pierre, du claustra de terre cuite et du bois", "Le bois, la pierre et la terre cuite, côte à côte sur la façade."), 'ep15-planche': ("Échantillons posés à plat : grès cérame, lames de bois, parement de pierre, terre cuite, aluminium noir et nuancier de tissus", "Poser les vrais échantillons côte à côte, avant de commander.")},
image=dict(figure='figures/ep15-choix.svg', points=["4 ou 5 couleurs au plus", "60 % base, 30 % couleurs, 10 % touche", "Essayer le jour, puis le soir"]),
post=dict(citation="Dans le cas où l'œil voit en même temps deux couleurs contiguës, il les voit les plus dissemblables possible.", auteur="Michel-Eugène Chevreul", qualite="chimiste, directeur des teintures à la manufacture des Gobelins",
 source="De la loi du contraste simultané des couleurs, § 16, 1839, lu dans l'édition de l'Imprimerie nationale de 1889", url_source="https://archive.org/download/gri_c00033125008481547/gri_c00033125008481547_djvu.txt", traduit=False, langue="français",
 texte="📐 *Série · Concevoir un R+2* (épisode 15 sur 16)\n\n🎨 *Des meubles de toutes les couleurs, et qui vont ensemble ?* Oui, avec une méthode en cinq étapes.\n\n✅ partir du bois, de la pierre et de la terre cuite de la façade\n✅ la palette de la maison : sable, terre cuite, bleu pétrole, vert sauge, moutarde\n✅ les matériaux qui tiennent près de la mer, et leurs défauts\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/15-materiaux-et-ambiance/"),
)
EP['en'] = dict(
titre="Materials and atmosphere: colours that go together",
question="How do we choose materials that last near the sea, and varied colours that match?",
chapo="Furniture can come in different colours without tiring the eye. All it takes is a method: start from the materials of the front, limit the number of shades, then try them in the room. After that, we choose materials that damp, salty air will not ruin too quickly.",
hero_svg=HERO(('in daylight', 'five colours at most', 'one strong object'), "A fan of five colour samples beside a blue armchair with a terracotta cushion, in daylight"),
sections=[
dict(id='palette', toc='The method', titre='Building a palette in five steps', html='''<div class="col"><p>A <b>palette</b> is the short list of colours you allow yourself. The two books behind this series say the same thing: a single mood, <b>four or five colours at most</b>, and one strong wall or object per room (Furushio, p. 81; Malviya, pp. 12 and 76).</p></div>'''
+F('ep15-methode', "Five steps: start from timber, stone and terracotta, choose a light base, two colours that answer each other, one accent, then try them by day and at night", "The method, shown with example shades.")+
'''<ol class="meth">
<li><b>Start from the materials</b><p>Our front already has three colours: timber, stone and terracotta. The interior picks them up, and the house reads as one piece.</p></li>
<li><b>Lay down a light base</b><p>Walls, ceiling and floor in sand, linen or ecru. A light base carries daylight to the back of the room.</p></li>
<li><b>Choose two colours that answer each other</b><p>The first for the large piece, the sofa or the bed. The second for the armchair and, in a lighter tint, for the curtains and the rug.</p></li>
<li><b>Add one accent</b><p>A livelier shade in a small amount: two cushions, a picture, a lamp. This is what the eye remembers.</p></li>
<li><b>Try it in the room</b><p>Paint a 50 cm square of card. Look at it against the wall at noon, then in the evening under the lamp. The same blue turns grey under warm 2,700 K light (episode 14).</p></li></ol>
<div class="note"><b>Rough proportions:</b> 60% base, 30% for the two colours, 10% for the accent. This is a decorators' rule of thumb, not a calculation rule.</div>'''),
dict(id='accord', toc='Matching', titre='Why two colours go together', html='''<div class="col"><p>In the nineteenth century, the chemist Michel-Eugène Chevreul ran the dye works at the Gobelins tapestry factory. People complained about his blacks. He found that the dye was fine: it was the neighbouring colour that changed what the eye saw. Side by side, two colours push each other apart.</p>
<ul class="lst">
<li><b>Two distant colours</b>, such as blue and ochre, strengthen each other. The effect is lively, so we soften the shades.</li>
<li><b>Two neighbouring colours</b>, such as sage green and grey blue, calm each other. The effect is restful, but can turn dull without an accent.</li>
<li><b>The same degree of softness</b> for all: slightly greyed shades almost always agree. A single garish one in the middle breaks the harmony.</li></ul></div>'''
+F('ep15-palettes', "The same living room drawn with three example palettes: earth and slate, garden, seaside, each with its five colours", "Three examples for the same living room. They show the method. The choice for the house comes next.")+
'''<div class="col"><p>In all three drawings, the furniture comes in different colours. It works because each colour appears at least twice: the sofa and the picture, the armchair and a cushion, the rug and the curtains.</p></div>
<div class="img"><span>The image to remember</span><p>A colour on its own looks like a mistake. The same colour repeated two or three times looks like a choice.</p></div>'''),
dict(id='maison', toc='Our choice', titre='The palette of the house', html='''<div class="col"><p>Le Claustra uses five colours, set on timber: <b>sand, terracotta, petrol blue, sage green and mustard</b>. Sand is everywhere, on the walls and the curtains. The other four go to the furniture.</p></div>'''
+F('ep15-choix', "The living room and kitchen of the house: petrol blue sofa, mustard armchair, terracotta cushions, sage green base units, terracotta stools and pendants, on a sand background", "The same palette in two rooms open to each other.")+
'''<div class="tbl"><table><tr><th>Room</th><th>The strong object</th><th>What answers it</th></tr>
<tr><td>Living room</td><td>the petrol blue sofa</td><td>mustard armchair, terracotta and mustard cushions, light patterned rug</td></tr>
<tr><td>Dining</td><td>the three terracotta pendants</td><td>timber table, sage green and petrol blue chairs</td></tr>
<tr><td>Kitchen</td><td>the sage green base units</td><td>pale stone worktop and island, terracotta stools and pendants</td></tr></table></div>
<div class="col"><ul class="lst">
<li><b>Terracotta makes the link.</b> It is outside on the screen, above the table, then in the kitchen. The eye moves from one room to the next without a break.</li>
<li><b>The rug brings everything together.</b> Its pattern repeats the blue, the terracotta and the mustard on a light ground.</li>
<li><b>The drawback:</b> five colours is the limit. One more purchase in a sixth shade, and the harmony is lost. And near the large window, the dark blue fabric will fade faster in the sun: choose covers that can be changed.</li></ul></div>'''),
dict(id='pieces', toc='In the rooms', titre='One strong point per room, and a large rug', html='''<div class="tbl"><table><tr><th>Room</th><th>The strong point</th><th>Everything else</th><th>Source</th></tr>
<tr><td>Living room</td><td>the sofa, facing the window</td><td>light walls, a single rug</td><td>Furushio, p. 81</td></tr>
<tr><td>Dining</td><td>the pendant over the table</td><td>timber table and chairs</td><td>common practice</td></tr>
<tr><td>Kitchen</td><td>the base units, or the island</td><td>the other stays quiet</td><td>common practice</td></tr>
<tr><td>Bedrooms</td><td>the wall behind the bed</td><td>light linen, warm light</td><td>Malviya, pp. 12 and 76</td></tr>
<tr><td>Bath and shower rooms</td><td>one tiled panel</td><td>two shades, no more</td><td>common practice</td></tr></table></div>
<div class="col"><p><b>The rug.</b> A small rug under the coffee table leaves the furniture adrift. A large rug that runs under all the seats brings it together (Malviya, p. 9). Ours measures <b>3.10 × 1.95 m</b> and runs under the front of the sofa. If an armchair is added, it must sit on the rug too. In our climate, choose a thin, washable one, in cotton or synthetic fibre: a thick rug holds moisture.</p></div>
<div class="calc"><span>Worked example: paint for bedroom 2</span><ol>
<li>Around the room: 2 × (3.63 + 3.80) = 14.85 m. Height: 2.81 m. Walls: 41.7 m².</li>
<li>Take away the window (1.80 × 2.40 = 4.3 m²) and the door (0.90 × 2.10 = 1.9 m²): <b>35.5 m²</b> remain.</li>
<li>Two coats, at one litre per 10 m²: 35.5 × 2 ÷ 10 = <b>7.1 litres</b>.</li>
<li>If only the wall behind the bed changes colour: 3.80 × 2.81 = 10.7 m², or 2.1 litres. Changing your mind then costs one small tin, not a whole bedroom.</li></ol></div>
<div class="col"><p class="small">One litre per 10 m² is our assumption: the real coverage is printed on the tin.</p></div>'''),
dict(id='facade', toc='The front', titre='The front: three materials to live with and look after', html=F('ep15-facade', "South front with its timber slats, light render, stone frame and terracotta screen, with one quality and one drawback for each", "Every material has its quality and its drawback.")+
'''<div class="col"><ul class="lst">
<li><b>The timber slats</b> shade bedroom 2. They take rain and sun, so they need naturally durable heartwood such as doussié, padouk or moabi. Sapwood, the pale outer part of the log, is never durable. <b>The drawback:</b> left alone, timber turns grey. Oil or a penetrating finish keeps its colour, but has to be renewed regularly.</li>
<li><b>The terracotta screen</b> does not rust or rot, and lets air through. <b>The drawback:</b> it collects dust, cobwebs and salt. Wash it with fresh water, without a strong jet on the joints, and keep spare units from the start.</li>
<li><b>The stone frame</b> needs little care. <b>The drawback:</b> it is heavy. Each stone is bonded or anchored according to its weight, with stainless steel fixings.</li>
<li><b>The light render</b> reflects the sun. <b>The drawback:</b> with rain and humidity, moss and stains come quickly.</li></ul></div>
<div class="calc"><span>Worked example: how much timber to maintain?</span><ol>
<li>The front has 21 slats of 5 × 12 cm, 6.86 m tall.</li>
<li>Around one slat: 2 × (0.05 + 0.12) = 0.34 m. Area: 21 × 6.86 × 0.34 = <b>49 m²</b>.</li>
<li>That is more than the walls of a bedroom. Better to know before choosing than after.</li></ol></div>
{{rendu:ep15-matieres}}'''),
dict(id='humidite', toc='Damp and salt', titre='Materials for damp, salty air', html='''<div class="col"><p>Coastal air leaves salt on everything. Salt attracts water, and salty water eats into steel. In New Zealand, the code treats every site within 500 m of the sea as exposed. Further inland the damp remains: it swells wood-based boards and feeds mould.</p></div>
<div class="tbl"><table><tr><th>Where</th><th>We choose</th><th>The drawback</th><th>We avoid</th></tr>
<tr><td>Floors</td><td>porcelain tile, a very dense tile</td><td>hard, cold underfoot, noisy</td><td>carpet, laminate</td></tr>
<tr><td>Windows</td><td>coated or anodised aluminium, or hardwood</td><td>aluminium needs washing, timber repainting</td><td>bare steel</td></tr>
<tr><td>Guard-rails, grilles</td><td>galvanised then painted steel, or marine-grade stainless</td><td>stainless is expensive and stains if not washed</td><td>steel with paint alone</td></tr>
<tr><td>Inside walls</td><td>breathable, washable paint</td><td>marks more than gloss paint</td><td>wallpaper, plastic film</td></tr>
<tr><td>Kitchen and bathroom units</td><td>solid timber, marine plywood, adjustable feet</td><td>heavier and dearer</td><td>particleboard</td></tr>
<tr><td>Screws and hinges</td><td>stainless steel</td><td>costs more to buy</td><td>lightly zinc-plated steel</td></tr></table></div>
<div class="col"><p class="small">Common practice in hot, humid climates.</p>
<p><b>A breathable paint</b> lets water vapour out of the wall. Otherwise water stays behind it and the paint blisters. For outside walls in tropical regions, the French building quality agency advises a flexible waterproofing paint that follows small cracks. It advises against using it where water can enter from behind: treat the sill, the parapet and the joint first.</p>
<p><b>Two different metals should not touch.</b> In salty water, one of them corrodes. Slip a plastic washer between a stainless screw and an aluminium frame.</p></div>'''),
dict(id='sols', toc='The floors', titre='Which floor in which room', html=F('ep15-sols', "Plan of a flat with three floor types: matt porcelain tile in dry rooms, slip-resistant tile in wet rooms, R11 tile on the balcony and staircase", "A matt floor everywhere, with more grip as water gets closer.")+
'''<div class="col"><p>A tile is tested on a tilting ramp until a person slips. The larger the angle, the better the grip.</p></div>
<div class="tbl"><table><tr><th>Class</th><th>Slips from</th><th>In our house</th></tr>
<tr><td><b>B</b>, wet bare feet</td><td class="n">18 to 24°</td><td>shower, bathroom, laundry</td></tr>
<tr><td><b>R11</b>, shoes</td><td class="n">19 to 27°</td><td>balcony, landing, staircase, path</td></tr></table></div>
<div class="col"><ul class="lst"><li><b>The drawback</b> of a rough floor: it is harder to clean. So we keep R11 for places where it rains.</li>
<li><b>The staircase sits behind an open screen</b>: when wind drives the rain, the steps get wet. Each nosing is slip-resistant and in a different shade, so that it can be seen.</li>
<li><b>Keep two square metres of tiles</b> of each model. In ten years the same one will no longer exist.</li></ul></div>'''),
dict(id='local', toc='Local supply', titre='What can be found and repaired locally', html='''<div class="col"><p>A fine material that cannot be repaired becomes a ruin. Before signing, ask the supplier four questions:</p>
<ol class="meth"><li><b>Is it in stock here?</b><p>A tile ordered by ship can stop the site for weeks.</p></li>
<li><b>Who knows how to lay it?</b><p>Ask to see a job finished five years ago, not a catalogue photograph.</p></li>
<li><b>What happens if a piece breaks?</b><p>Terracotta, brick, local timber and concrete can be replaced without a distant order.</p></li>
<li><b>How does it age near the sea?</b><p>Look at the neighbouring houses: they have already run the test.</p></li></ol></div>
{{rendu:ep15-planche}}'''),
dict(id='limites', toc='The limits', titre='What works less well in our project', html='''<div class="col"><ul class="lst">
<li><b>Three materials on the front</b> is the maximum. Timber needs the most care: 49 m² to renew, partly from the balconies, partly from a ladder or scaffold.</li>
<li><b>The screen is 3.70 m wide over the full height</b>: its outer face is washed from the ground or from a scaffold. That belongs in the maintenance budget.</li>
<li><b>The living room window is large</b>: sunlight fades dark fabrics. Strong colours go on covers that can be washed and changed.</li>
<li><b>The laundry is small</b> (2.8 m²) and damp: no particleboard units, even free ones.</li></ul></div>'''),
dict(id='retenir', toc='Key points', titre='Key points', html='''<ol class="steps">
<li><b>1</b><h3>Five colours at most</h3><p>A light base, timber, two colours that answer each other, one accent. Each one appears at least twice.</p></li>
<li><b>2</b><h3>Materials for the coast</h3><p>Porcelain tile, aluminium or hardwood, galvanised then painted steel, paint that breathes.</p></li>
<li><b>3</b><h3>Maintenance is a choice</h3><p>Every material has its drawback. Know it, put a figure on it, then decide.</p></li></ol>
<div class="col" style="margin-top:18px"><p>What remains is to gather all these choices in one clear file and check it line by line: that is episode 16.</p></div>'''),
],
sources=[
("Luis Furushio, Graphic Guide to Residential Design (2024), p. 81", None),
("Bhupeshkumar Malviya, 07Sketches, The Essential Guide to Architecture and Interior Designing (2024), pp. 9, 12 and 76", None),
("M. E. Chevreul, De la loi du contraste simultané des couleurs et de l'assortiment des objets colorés, 1889 edition (in French)", "https://archive.org/download/gri_c00033125008481547/gri_c00033125008481547_djvu.txt"),
("ATIBT, durability of tropical timbers and use classes (in French)", "https://www.atibt.org/files/upload/technical-publications/ATIBT-Fiche-Durabilite.pdf"),
("Pôle Excellence Bois, guide to good practice for timber cladding (in French)", "https://www.poleexcellencebois.fr/uploads/contents/Guide_Bonnes_Pratiques_Bardage_Bois_A4_VF.pdf"),
("Agence Qualité Construction, external finishes for new buildings in overseas regions, sheet D.05 (in French)", "https://qualiteconstruction.com/wp-content/uploads/2024/01/fi-pathologie-batiment-d05-revetements-exterieurs-ouvrages-neufs-outre-mer.pdf"),
("Villeroy & Boch, slip resistance classes for tiles", "https://villeroy-boch-tiles.com/wp-content/uploads/2026/05/VuB_Technische-Informationen_01_Trittsicherheit-Rutschhemmung_2026-01-01_EN.pdf"),
("BRANZ, metal corrosion and exposed zones", "https://www.branz.co.nz/documents/1211/FS_Metal_Corrosion_5_v2.pdf"),
],
liens=[("Episode 14: electricity and lighting", "/serie-r-plus-2/14-electricite-et-eclairage/"), ("Episode 16: the final set of documents", "/serie-r-plus-2/16-dossier-final/"), ("Key concept: corrosion and coatings", "/concepts/corrosion-et-revetements/")],
rendus={'ep15-matieres': ("Close-up of the front where the stone frame, the terracotta screen and the timber meet", "Timber, stone and terracotta, side by side on the front."), 'ep15-planche': ("Samples laid flat: porcelain tile, timber slats, stone facing, terracotta, black aluminium and fabric swatches", "Lay the real samples side by side before ordering.")},
)
