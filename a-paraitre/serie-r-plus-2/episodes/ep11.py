# -*- coding: utf-8 -*-
def _hero(alt, t):
    return f'''<svg viewBox="0 0 480 360" role="img" aria-label="{alt}"><defs><marker id="e11f" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<rect x="0" y="120" width="480" height="240" class="fw"/><path class="ln thick" d="M14 120H210M270 120H466"/>
<path class="ln dash" d="M14 158H136M344 158H466"/>
<path class="wbg" d="M128 120L150 232H330L352 120Z"/><path class="ln dash" d="M128 120L150 232M330 232L352 120"/>
<rect x="222" y="44" width="36" height="140" class="bx"/><rect x="164" y="184" width="152" height="48" class="fy"/><path class="ln" d="M164 184h152v48h-152z"/>
<path class="ln thick" d="M176 222H304"/>
<path class="lc" d="M240 6V38" marker-end="url(#e11f)"/><path class="lc" d="M178 240L160 292M209 240L200 300M240 240V304M271 240L280 300M302 240L320 292" marker-end="url(#e11f)"/>
<text x="22" y="146" class="sk sm">{t[0]}</text><text x="12" y="200" class="sk">{t[1]}</text><text x="270" y="74" class="sk c">{t[2]}</text><text x="352" y="214" class="sk">{t[3]}</text><text x="240" y="340" class="sk c" text-anchor="middle">{t[4]}</text>
</svg>'''
EP = dict(
num=11, slug='11-fondations', pole=1,
titre="Les fondations",
question="Comment poser la maison sur le sol ?",
chapo="Le béton est le même partout, le sol jamais. On traverse le remblai, on s'appuie sur le sol en place, puis on donne à chaque semelle la taille que le sol réclame. Et on regarde ce qui change quand le sol est moins bon.",
hero_svg=_hero("Une semelle posée au fond d'une fouille, sous le remblai : la charge du poteau s'étale dans le sol en place", ("remblai", "sol en place", "poteau", "semelle", "la charge s'étale")),
sections=[
dict(id='sol', toc="D'abord le sol", titre="D'abord le sol, ensuite le béton", html='''<div class="col def"><p>Une <b>semelle</b> est un bloc de béton plus large que le poteau. Elle fait comme une chaussure de neige : la même charge, sur plus de surface. Mais quelle surface ? C'est le sol qui répond.</p></div>
<div class="col"><ul class="lst">
<li><b>L'étude de sol passe en premier.</b> Un géotechnicien fore, mesure, et donne quatre réponses : ce que le sol peut porter, de combien il va tasser, où est l'eau, et si cette eau attaque le béton.</li>
<li><b>Le sol en place, pas le remblai.</b> Un <b>remblai</b> est de la terre rapportée. Même compacté, il tasse toujours plus que le sol en place (Furushio, p. 73 et 74). On en met le moins possible, et on fonde dessous.</li>
<li><b>Si le remblai est épais,</b> même le dallage du rez-de-chaussée descend avec lui. On compare alors avec un plancher porté par les longrines.</li>
<li><b>Sur une pente forte,</b> mieux vaut suivre le terrain par demi-niveaux ou pilotis que créer une grande plateforme de remblai (Furushio, p. 73).</li></ul>
<p style="margin-top:16px"><b>Nos hypothèses :</b> terrain plat, sol capable de porter <b>0,20 MPa</b> en service, soit environ 20 tonnes par m². Nous gardons cette même valeur dans les deux calculs pour pouvoir les comparer.</p></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep11-diffusion.svg" alt="Bulbe de pression sous une semelle de 1,95 m : 80 %, 50 %, 20 % et 10 % de la pression à mesure que l'on descend"><figcaption>À 1,40 m sous la semelle, il reste la moitié de la pression. À 3,90 m, un dixième. Théorie de l'élasticité (Boussinesq), sol homogène.</figcaption></figure>
<div class="col"><p>La charge descend donc bien plus bas que la fouille. Une couche molle à 4 m de profondeur compte encore : voilà pourquoi on ne juge pas un sol en regardant seulement le fond du trou.</p></div>'''),
dict(id='niveau', toc='À quel niveau', titre='À quel niveau poser la semelle ?', html='''<figure class="fig"><img src="/serie-r-plus-2/figures/ep11-sol-en-place.svg" alt="Coupe : le poteau D2 traverse le dallage et le remblai, la semelle repose sur le béton de propreté dans le sol en place, à 1,50 m"><figcaption>La semelle du poteau D2, du sol fini au fond de fouille.</figcaption></figure>
<div class="tbl"><table><tr><th>Élément</th><th>Niveau ou épaisseur</th><th>Pourquoi</th></tr>
<tr><td>Fond des semelles</td><td class="n">−1,50 m</td><td>sous le remblai, dans le sol en place</td></tr>
<tr><td>Béton de propreté</td><td class="n">10 cm</td><td>un fond propre et plat pour poser l'acier</td></tr>
<tr><td>Enrobage de l'acier</td><td class="n">5 cm</td><td>l'Eurocode 2 demande 4 cm sur béton de propreté, 7,5 cm à même la terre (4.4.1.3)</td></tr>
<tr><td>Longrines</td><td class="n">−0,45 à −0,05 m</td><td>sous les murs, au-dessus des semelles</td></tr></table></div>
<div class="col"><ul class="lst">
<li><b>L'eau dans le sol, la nappe.</b> Si elle monte au-dessus de −1,50 m, la fouille se remplit et ses bords s'effondrent. Il faut alors pomper, ou fonder moins profond sur des semelles plus larges. Le sol mouillé porte aussi moins bien. On la mesure à la fin de la saison des pluies, quand elle est au plus haut.</li>
<li><b>L'eau de pluie.</b> Le terrain descend de 5 % sur 3 m autour de la maison (Furushio, p. 59 à 66).</li>
<li><b>L'infiltration.</b> Au moins 3 m entre l'endroit où l'eau s'infiltre et les fondations (Furushio, p. 66). Chez nous, la zone d'infiltration de la cour commence à 5,00 m de la façade nord.</li></ul></div>'''),
dict(id='taille', toc='La taille', titre='Étape 1 : la taille de la semelle D2', html='''<div class="col"><p>On divise tout ce qui pèse par ce que le sol accepte. Tout, c'est le poteau, les murs du rez-de-chaussée apportés par les longrines, la semelle et la terre posée dessus.</p></div>
<div class="duo"><div><h3><span class="tg">BAEL 91</span> 1,90 × 1,90 × 0,50 m</h3>
<div class="eq">charge = 527,4 + 54,8 + 1,7 = 583,9 kN</div>
<div class="eq">semelle et terre : 109,0 kN</div>
<div class="eq">(583,9 + 109,0) / 1,90² = 192 kPa = <b>0,192 MPa</b></div></div>
<div><h3><span class="tg">Eurocode 2</span> 1,95 × 1,95 × 0,50 m</h3>
<div class="eq">charge = 560,3 + 54,8 + 1,7 = 616,8 kN</div>
<div class="eq">semelle et terre : 114,9 kN</div>
<div class="eq">(616,8 + 114,9) / 1,95² = 192 kPa = <b>0,192 MPa</b></div></div></div>
<div class="col"><p>Les deux restent sous 0,20 MPa. Avec un côté plus court de 5 cm, on dépasserait. La hauteur doit être assez grande pour que la charge s'étale : nous prenons au moins un quart de la différence entre la semelle et le poteau, soit (1,95 − 0,25) / 4 = 0,43 m, plus 5 cm d'enrobage.</p></div>'''),
dict(id='aciers', toc='Les aciers', titre='Étape 2 : les barres du bas, et le risque de percer', html='''<figure class="fig"><img src="/serie-r-plus-2/figures/ep11-bielles-et-poinconnement.svg" alt="En haut, la semelle comprimée en biais et retenue par l'acier tendu en bas. En bas, le cône de béton que le poteau pourrait percer"><figcaption>Deux façons de casser une semelle, deux vérifications.</figcaption></figure>
<div class="duo"><div><h3><span class="tg">BAEL 91</span> méthode des bielles</h3><p>L'acier ne travaille qu'à 250 MPa en service, pour garder des fissures fines dans la terre (A.4.5,33).</p>
<div class="eq">A<sub>s</sub> = N (A − a) / (8 d σ) = 0,5839 × 1,65 / (8 × 0,45 × 250) = <b>10,7 cm²</b></div>
<p><b>10 HA12</b> dans chaque sens (11,3 cm²).</p></div>
<div><h3><span class="tg">Eurocode 2</span> 9.8.2.2 et 9.2.1.1</h3>
<div class="eq">F = 423,0 × 0,4000 / 0,405 = 418 kN ; A = 418 / 43,48 = 9,6 cm²</div>
<div class="eq">minimum : 0,00133 × 195 × 45 = <b>11,7 cm²</b></div>
<p>C'est le minimum qui commande : <b>11 HA12</b> dans chaque sens (12,4 cm²), un tous les 18,5 cm.</p></div></div>
<div class="calc"><span>Exemple de calcul : le poinçonnement, Eurocode 2 (6.4.4)</span><ol>
<li>Le poteau pourrait percer la semelle comme un talon dans la terre molle. On vérifie plusieurs contours autour de lui. Le plus défavorable est à 33,8 cm : il mesure 4 × 0,25 + 2π × 0,338 = 3,12 m.</li>
<li>Une partie de la charge, 846 kN, va droit dans le sol sous ce contour. Il reste 677 kN à retenir.</li>
<li>Contrainte : 0,677 / (3,12 × 0,45) = <b>0,48 MPa</b>.</li>
<li>Résistance du béton seul : 0,377 × 2 × 0,45 / 0,338 = <b>1,00 MPa</b> <span class="ok">OK</span>. Taux : 0,48. Aucun acier de plus.</li></ol></div>
{{rendu:ep11-fondations}}
<figure class="fig plan"><img src="/serie-r-plus-2/plans/F11-ferraillage-semelle.svg" alt="Coupe et vue de dessus du ferraillage de la semelle D2"><figcaption>Le ferraillage de la semelle D2, version Eurocode 2.</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/F11-ferraillage-semelle.pdf"><b>Ferraillage de la semelle (PDF A3)</b><span>Sans échelle</span></a><a href="/serie-r-plus-2/calculs/r-plus-2-calculs.xlsx"><b>Classeur de calcul (Excel)</b><span>Formules actives</span></a></div>'''),
dict(id='plan', toc='Le plan', titre='Quinze semelles, quatre tailles, et des longrines', html='''<div class="col"><p>Calculer quinze semelles donnerait quinze tailles. Sur le chantier, c'est quinze occasions de se tromper. On les range en quatre types. On perd un peu de béton, on gagne beaucoup de tranquillité.</p></div>
<div class="tbl"><table><tr><th>Type</th><th>Poteaux</th><th>Taille (m)</th><th>Barres, chaque sens</th></tr>
<tr><td>S1</td><td>B2, C2, D2</td><td class="n">1,95 × 1,95 × 0,50</td><td>11 HA12</td></tr>
<tr><td>S2</td><td>B1, C1, D1</td><td class="n">1,70 × 1,70 × 0,45</td><td>9 HA12</td></tr>
<tr><td>S3</td><td>A2, E2, B3, C3, D3</td><td class="n">1,50 × 1,50 × 0,40</td><td>7 HA12</td></tr>
<tr><td>S4</td><td>A1, A3, E1, E3</td><td class="n">1,30 × 1,30 × 0,35</td><td>6 HA12</td></tr></table></div>
<figure class="fig plan"><img src="/serie-r-plus-2/plans/S02-fondations.svg" alt="Plan de fondations : quinze semelles isolées de quatre types, reliées par des longrines sur toutes les files"><figcaption>Plan de fondations. En tout, 16,5 m³ de béton pour les semelles.</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/S02-fondations.pdf"><b>Plan de fondations (PDF A3)</b><span>Échelle 1/80</span></a></div>
<div class="col"><p>Les <b>longrines</b>, de 20 × 40 cm, sont des poutres au ras du sol. Elles portent les murs du rez-de-chaussée et tiennent les semelles ensemble. Elles ne rattrapent pas un mauvais sol : si une semelle descend beaucoup, la longrine casse aussi.</p></div>
<div class="tbl"><table><tr><th>Longrine sous un mur de 20 cm, Eurocode 2</th><th>Façades, 4 travées de 3,80 m</th><th>Axes A et E, 2 travées de 4,00 m</th></tr>
<tr><td>Charge</td><td class="n">9,2 kN/m</td><td class="n">9,5 kN/m</td></tr>
<tr><td>Moment sur appui</td><td class="n">19,2 kN·m</td><td class="n">25,5 kN·m</td></tr>
<tr><td>Acier nécessaire</td><td class="n">1,37 cm²</td><td class="n">1,85 cm²</td></tr>
<tr><td>Barres, en haut et en bas</td><td>2 HA10 (1,57 cm²)</td><td>2 HA12 (2,26 cm²)</td></tr></table></div>
<div class="col"><p>Cadres HA6 tous les 24 cm. Avec deux travées seulement, l'appui du milieu travaille davantage : c'est pour cela que les axes A, D et E reçoivent des barres plus grosses. Le BAEL 91 donne le même choix : 1,53 cm² en façade, 1,68 cm² sur les axes.</p></div>'''),
dict(id='autresol', toc='Un sol moins bon', titre='Et si le sol est moins bon ?', html='''<div class="col"><p>Refaisons le même calcul pour D2, à l'Eurocode 2, avec un sol plus faible.</p></div>
<div class="tbl"><table><tr><th>Le sol porte</th><th>Semelle D2</th><th>Béton pour D2</th><th>Sol occupé par les 15 semelles</th></tr>
<tr><td>0,20 MPa</td><td class="n">1,95 × 1,95 × 0,50 m</td><td class="n">1,9 m³</td><td class="n">27 %</td></tr>
<tr><td>0,15 MPa</td><td class="n">2,30 × 2,30 × 0,60 m</td><td class="n">3,2 m³</td><td class="n">38 %</td></tr>
<tr><td>0,10 MPa</td><td class="n">3,05 × 3,05 × 0,75 m</td><td class="n">7,0 m³</td><td class="n">66 %</td></tr></table></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep11-semelles-selon-le-sol.svg" alt="Trois plans de la maison : les semelles occupent 27 %, 38 % puis 66 % de l'emprise quand le sol faiblit"><figcaption>Chaque semelle à sa taille calculée, avant de les ranger par types. Emprise : 127,5 m².</figcaption></figure>
<div class="col"><ul class="lst">
<li><b>Jusqu'à 0,15 MPa,</b> les semelles isolées restent raisonnables. On creuse un peu plus large, c'est tout.</li>
<li><b>Vers 0,12 MPa,</b> elles couvrent la moitié de la maison. C'est le repère donné dans les cours de construction pour passer au <b>radier</b> : une seule grande dalle sous toute la maison. Elle étale la charge et lie toute la base de la maison, mais elle demande beaucoup de béton et d'acier, et un sol assez régulier.</li>
<li><b>Vers 0,07 MPa,</b> les semelles voisines se touchent : des semelles isolées n'ont plus de sens.</li>
<li><b>Si la bonne couche est plus bas,</b> on va la chercher avec des puits ou des pieux. C'est l'étude de sol qui le dit, car il faut connaître la profondeur et le tassement, pas seulement la portance.</li></ul></div>'''),
dict(id='limites', toc='À surveiller', titre='Ce qui va moins bien dans notre plan', html='''<div class="col"><ul class="lst">
<li><b>La fosse est trop près de la façade nord.</b> Son bord est à 1,35 m du mur, donc à 0,73 m de la semelle B3, et elle descend 50 cm plus bas. La creuser après la maison pourrait déchausser la semelle. On la creuse donc <b>avant</b>, ou on la recule dans la cour.</li>
<li><b>La pression n'est pas la même partout.</b> Quatre types pour quinze poteaux, cela donne 0,14 MPa sous E1 et 0,20 MPa sous B1. Les semelles ne descendront donc pas toutes autant. L'étude de sol doit vérifier cette différence, car une semelle qui descend plus que sa voisine fissure les murs en escalier.</li>
<li><b>La bâche à eau</b> est à 2,5 m des semelles de la façade sud. C'est suffisant pour creuser, mais une fuite mouillerait le sol : il faut pouvoir la contrôler.</li></ul>
<p style="margin-top:16px"><b>Sur le chantier :</b> on fait voir le fond de fouille au géotechnicien avant de couler. On ne laisse pas la pluie remplir la fouille : un fond détrempé se refait. Et on coule le béton de propreté le jour même.</p></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir : les deux règlements côte à côte', html='''<div class="tbl"><table><tr><th>Semelle D2</th><th>BAEL 91</th><th>Eurocode 2</th></tr>
<tr><td>Taille (m)</td><td class="n">1,90 × 1,90 × 0,50</td><td class="n">1,95 × 1,95 × 0,50</td></tr>
<tr><td>Pression sur le sol</td><td class="n">0,192 MPa</td><td class="n">0,192 MPa</td></tr>
<tr><td>Ce qui fixe l'acier</td><td>les fissures en service</td><td>le minimum</td></tr>
<tr><td>Barres, chaque sens</td><td>10 HA12</td><td>11 HA12</td></tr></table></div>
<ol class="steps">
<li><b>1</b><h3>Le sol décide</h3><p>0,20 MPa ou 0,10 MPa : la semelle passe de 1,95 m à 3,05 m.</p></li>
<li><b>2</b><h3>Sous le remblai</h3><p>On pose la maison sur le sol en place, et on tient l'eau à distance.</p></li>
<li><b>3</b><h3>Peu de types, bien faits</h3><p>Quatre semelles différentes suffisent. La structure est finie : à l'épisode 12, on fait entrer l'eau.</p></li></ol>'''),
],
sources=[
("Règles BAEL 91 révisées 99, fascicule 62, titre I : articles A.4.5,33 et B.9 (fondations, méthode des bielles)", None),
("EN 1992-1-1:2004, Eurocode 2, partie 1-1 : sections 4.4.1.3, 6.4.4, 9.2.1.1, 9.8.2 et 9.8.3", None),
("Luis Furushio, Graphic Guide to Residential Design, 2024 : pentes et eau autour de la maison, p. 59 à 66 ; remblai et pente forte, p. 73 et 74", None),
("Technologie du bâtiment, gros œuvre : les radiers, critères de choix (radier justifié à partir de 50 % de l'emprise)", "https://mcours.net/cours/pdf/geniecivil/Technologie_dubatiment_fgtrd.pdf"),
("Syntec Ingénierie, guide d'application de la norme NF P94-500 : les missions du géotechnicien", "https://www.syntec-ingenierie.fr/app/uploads/2015/01/2015-05-07.Guide-eco-application-norme-nfp94-500-missions-geotechniques.pdf"),
("Calculs : script Core & Nexus de la série, 15 semelles et longrines ; diffusion des pressions selon Boussinesq", None)],
liens=[("Concept clé : affouillement et fondations", "/concepts/affouillement-et-fondations/"), ("Concept clé : contrainte et limite élastique", "/concepts/contrainte-et-limite-elastique/"), ("Épisode 10 : les poteaux", "/serie-r-plus-2/10-poteaux-bael-eurocode-2/"), ("Épisode 12 : plomberie et assainissement", "/serie-r-plus-2/12-plomberie-et-assainissement/")],
fichiers=['plans/S02-fondations.svg', 'plans/S02-fondations.pdf', 'plans/F11-ferraillage-semelle.svg', 'plans/F11-ferraillage-semelle.pdf'],
rendus={'ep11-fondations': ("Semelles carrées et longrines dans la fouille, vues d'en haut", "Les semelles au fond de la fouille, reliées par les longrines.")},
image=dict(figure='figures/ep11-semelles-selon-le-sol.svg', points=["Sol à 0,20 MPa : 1,95 m de côté", "Sol à 0,10 MPa : 3,05 m de côté", "Fond des semelles à -1,50 m"]),
post=dict(citation="Malheureusement, les sols sont faits par la nature et non par l'homme, et les produits de la nature sont toujours complexes.", original="Unfortunately, soils are made by nature and not by man, and the products of nature are always complex.", auteur="Karl von Terzaghi", qualite="ingénieur, fondateur de la mécanique des sols",
 source="Discours d'ouverture, « Relation between Soil Mechanics and Foundation Engineering », première conférence internationale de mécanique des sols, université Harvard, 1936, volume 3", url_source="https://htc.issmge.org/uploads/contributions/1936_03_0001-14-19.pdf", traduit=True, langue="anglais",
 texte="📐 *Série · Concevoir un R+2* (épisode 11 sur 16)\n\n*Comment poser la maison sur le sol ?*\n\n🪨 on traverse le remblai : il tasse toujours plus que le sol en place\n📏 sol à 0,20 MPa : une semelle de 1,95 m de côté sous le poteau D2\n❗ sol deux fois plus faible : 3,05 m, et il faut penser au radier\n💧 l'eau qui s'infiltre reste à 3 m au moins des fondations\n\nAucune semelle sans étude de sol.\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/11-fondations/"),
en=dict(
titre="Foundations",
question="How do we set the house on the ground?",
chapo="Concrete is the same everywhere, the ground never is. We go through the fill, rest on natural ground, then give each footing the size the ground asks for. And we see what changes when the ground is weaker.",
hero_svg=_hero("A footing at the bottom of an excavation, below the fill: the column load spreads into the natural ground", ("fill", "natural ground", "column", "footing", "the load spreads out")),
sections=[
dict(id='sol', toc='Ground first', titre='The ground first, the concrete second', html='''<div class="col def"><p>A <b>pad footing</b> is a block of concrete wider than the column. It works like a snowshoe: the same load over a larger area. But how large? The ground gives the answer.</p></div>
<div class="col"><ul class="lst">
<li><b>The ground investigation comes first.</b> A geotechnical engineer drills, measures and gives four answers: what the ground can carry, how much it will settle, where the water is, and whether that water attacks concrete.</li>
<li><b>Natural ground, not fill.</b> <b>Fill</b> is earth brought in from elsewhere. Even compacted, it always settles more than natural ground (Furushio, pp. 73 and 74). Use as little as possible, and found below it.</li>
<li><b>If the fill is thick,</b> even the ground-floor slab goes down with it. Compare it with a floor carried by the ground beams.</li>
<li><b>On a steep slope,</b> it is better to follow the land with split levels or stilts than to build a large platform of fill (Furushio, p. 73).</li></ul>
<p style="margin-top:16px"><b>Our assumptions:</b> flat plot, ground able to carry <b>0.20 MPa</b> in service, about 20 tonnes per m². We keep the same value in both calculations so that they can be compared.</p></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep11-diffusion.svg" alt="Pressure bulb under a 1.95 m footing: 80%, 50%, 20% and 10% of the pressure with increasing depth"><figcaption>1.40 m below the footing, half of the pressure is left. At 3.90 m, one tenth. Elastic theory (Boussinesq), uniform ground.</figcaption></figure>
<div class="col"><p>So the load goes much deeper than the excavation. A soft layer 4 m down still matters: that is why we never judge ground just by looking at the bottom of the hole.</p></div>'''),
dict(id='niveau', toc='At what level', titre='At what level should the footing sit?', html='''<figure class="fig"><img src="/serie-r-plus-2/figures/ep11-sol-en-place.svg" alt="Section: column D2 passes through the slab and the fill, the footing rests on blinding concrete in natural ground, 1.50 m down"><figcaption>The footing of column D2, from finished floor to bottom of excavation.</figcaption></figure>
<div class="tbl"><table><tr><th>Item</th><th>Level or thickness</th><th>Why</th></tr>
<tr><td>Underside of footings</td><td class="n">−1.50 m</td><td>below the fill, in natural ground</td></tr>
<tr><td>Blinding concrete</td><td class="n">10 cm</td><td>a clean, flat base to place the steel</td></tr>
<tr><td>Cover to the steel</td><td class="n">5 cm</td><td>Eurocode 2 asks for 4 cm on blinding, 7.5 cm directly against earth (4.4.1.3)</td></tr>
<tr><td>Ground beams</td><td class="n">−0.45 to −0.05 m</td><td>under the walls, above the footings</td></tr></table></div>
<div class="col"><ul class="lst">
<li><b>Water in the ground, the water table.</b> If it rises above −1.50 m, the excavation fills and its sides collapse. We then have to pump, or found less deep on wider footings. Wet ground also carries less. Measure it at the end of the rainy season, when it is at its highest.</li>
<li><b>Rainwater.</b> The ground falls by 5% over 3 m around the house (Furushio, pp. 59 to 66).</li>
<li><b>Soakaway.</b> At least 3 m between the place where water soaks in and the foundations (Furushio, p. 66). Ours, in the yard, starts 5.00 m from the north façade.</li></ul></div>'''),
dict(id='taille', toc='The size', titre='Step 1: the size of footing D2', html='''<div class="col"><p>Divide everything that weighs by what the ground accepts. Everything means the column, the ground-floor walls brought by the ground beams, the footing and the earth on top of it.</p></div>
<div class="duo"><div><h3><span class="tg">BAEL 91</span> 1.90 × 1.90 × 0.50 m</h3>
<div class="eq">load = 527.4 + 54.8 + 1.7 = 583.9 kN</div>
<div class="eq">footing and earth: 109.0 kN</div>
<div class="eq">(583.9 + 109.0) / 1.90² = 192 kPa = <b>0.192 MPa</b></div></div>
<div><h3><span class="tg">Eurocode 2</span> 1.95 × 1.95 × 0.50 m</h3>
<div class="eq">load = 560.3 + 54.8 + 1.7 = 616.8 kN</div>
<div class="eq">footing and earth: 114.9 kN</div>
<div class="eq">(616.8 + 114.9) / 1.95² = 192 kPa = <b>0.192 MPa</b></div></div></div>
<div class="col"><p>Both stay below 0.20 MPa. With sides 5 cm shorter, we would exceed it. The depth must be large enough for the load to spread: we take at least a quarter of the difference between footing and column, (1.95 − 0.25) / 4 = 0.43 m, plus 5 cm of cover.</p></div>'''),
dict(id='aciers', toc='The steel', titre='Step 2: the bottom bars, and the risk of punching', html='''<figure class="fig"><img src="/serie-r-plus-2/figures/ep11-bielles-et-poinconnement.svg" alt="Top: the footing compressed along slanting lines and held by steel in tension at the bottom. Bottom: the cone of concrete the column could punch out"><figcaption>Two ways to break a footing, two checks.</figcaption></figure>
<div class="duo"><div><h3><span class="tg">BAEL 91</span> strut method</h3><p>The steel works at only 250 MPa in service, to keep cracks fine in the ground (A.4.5,33).</p>
<div class="eq">A<sub>s</sub> = N (A − a) / (8 d σ) = 0.5839 × 1.65 / (8 × 0.45 × 250) = <b>10.7 cm²</b></div>
<p><b>10 T12</b> each way (11.3 cm²).</p></div>
<div><h3><span class="tg">Eurocode 2</span> 9.8.2.2 and 9.2.1.1</h3>
<div class="eq">F = 423.0 × 0.4000 / 0.405 = 418 kN; A = 418 / 43.48 = 9.6 cm²</div>
<div class="eq">minimum: 0.00133 × 195 × 45 = <b>11.7 cm²</b></div>
<p>The minimum governs: <b>11 T12</b> each way (12.4 cm²), one every 18.5 cm.</p></div></div>
<div class="calc"><span>Worked example: punching, Eurocode 2 (6.4.4)</span><ol>
<li>The column could punch through the footing like a heel into soft earth. We check several perimeters around it. The worst is 33.8 cm away: it measures 4 × 0.25 + 2π × 0.338 = 3.12 m.</li>
<li>Part of the load, 846 kN, goes straight into the ground inside this perimeter. That leaves 677 kN to hold.</li>
<li>Stress: 0.677 / (3.12 × 0.45) = <b>0.48 MPa</b>.</li>
<li>Resistance of the concrete alone: 0.377 × 2 × 0.45 / 0.338 = <b>1.00 MPa</b> <span class="ok">OK</span>. Ratio: 0.48. No extra steel.</li></ol></div>
{{rendu:ep11-fondations}}
<figure class="fig plan"><img src="/serie-r-plus-2/plans/F11-ferraillage-semelle.svg" alt="Section and top view of the reinforcement of footing D2"><figcaption>Reinforcement of footing D2, Eurocode 2 version.</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/F11-ferraillage-semelle.pdf"><b>Footing reinforcement (A3 PDF)</b><span>Not to scale</span></a><a href="/serie-r-plus-2/calculs/r-plus-2-calculs.xlsx"><b>Calculation workbook (Excel)</b><span>Live formulas, in French</span></a></div>'''),
dict(id='plan', toc='The plan', titre='Fifteen footings, four sizes, and ground beams', html='''<div class="col"><p>Designing fifteen footings would give fifteen sizes. On site, that means fifteen chances to get it wrong. We group them into four types. We lose a little concrete and gain a lot of peace of mind.</p></div>
<div class="tbl"><table><tr><th>Type</th><th>Columns</th><th>Size (m)</th><th>Bars, each way</th></tr>
<tr><td>S1</td><td>B2, C2, D2</td><td class="n">1.95 × 1.95 × 0.50</td><td>11 T12</td></tr>
<tr><td>S2</td><td>B1, C1, D1</td><td class="n">1.70 × 1.70 × 0.45</td><td>9 T12</td></tr>
<tr><td>S3</td><td>A2, E2, B3, C3, D3</td><td class="n">1.50 × 1.50 × 0.40</td><td>7 T12</td></tr>
<tr><td>S4</td><td>A1, A3, E1, E3</td><td class="n">1.30 × 1.30 × 0.35</td><td>6 T12</td></tr></table></div>
<figure class="fig plan"><img src="/serie-r-plus-2/plans/S02-fondations.svg" alt="Foundation plan: fifteen pad footings of four types, linked by ground beams on every gridline"><figcaption>Foundation plan. In all, 16.5 m³ of concrete for the footings.</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/S02-fondations.pdf"><b>Foundation plan (A3 PDF)</b><span>Scale 1/80</span></a></div>
<div class="col"><p><b>Ground beams</b>, 20 × 40 cm, are beams at ground level. They carry the ground-floor walls and hold the footings together. They do not make up for bad ground: if one footing goes down a lot, the ground beam breaks too.</p></div>
<div class="tbl"><table><tr><th>Ground beam under a 20 cm wall, Eurocode 2</th><th>Façades, 4 spans of 3.80 m</th><th>Gridlines A and E, 2 spans of 4.00 m</th></tr>
<tr><td>Load</td><td class="n">9.2 kN/m</td><td class="n">9.5 kN/m</td></tr>
<tr><td>Support moment</td><td class="n">19.2 kN·m</td><td class="n">25.5 kN·m</td></tr>
<tr><td>Steel required</td><td class="n">1.37 cm²</td><td class="n">1.85 cm²</td></tr>
<tr><td>Bars, top and bottom</td><td>2 T10 (1.57 cm²)</td><td>2 T12 (2.26 cm²)</td></tr></table></div>
<div class="col"><p>T6 links every 24 cm. With only two spans, the middle support works harder: that is why gridlines A, D and E get larger bars. BAEL 91 leads to the same choice: 1.53 cm² on the façades, 1.68 cm² on the gridlines.</p></div>'''),
dict(id='autresol', toc='Weaker ground', titre='What if the ground is weaker?', html='''<div class="col"><p>Let us redo the same calculation for D2, to Eurocode 2, with weaker ground.</p></div>
<div class="tbl"><table><tr><th>The ground carries</th><th>Footing D2</th><th>Concrete for D2</th><th>Area taken by the 15 footings</th></tr>
<tr><td>0.20 MPa</td><td class="n">1.95 × 1.95 × 0.50 m</td><td class="n">1.9 m³</td><td class="n">27%</td></tr>
<tr><td>0.15 MPa</td><td class="n">2.30 × 2.30 × 0.60 m</td><td class="n">3.2 m³</td><td class="n">38%</td></tr>
<tr><td>0.10 MPa</td><td class="n">3.05 × 3.05 × 0.75 m</td><td class="n">7.0 m³</td><td class="n">66%</td></tr></table></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep11-semelles-selon-le-sol.svg" alt="Three plans of the house: the footings take up 27%, 38% then 66% of the footprint as the ground gets weaker"><figcaption>Each footing at its calculated size, before grouping into types. Footprint: 127.5 m².</figcaption></figure>
<div class="col"><ul class="lst">
<li><b>Down to 0.15 MPa,</b> pad footings remain reasonable. We dig a little wider, that is all.</li>
<li><b>Around 0.12 MPa,</b> they cover half of the house. This is the mark given in construction courses for switching to a <b>raft</b>: one large slab under the whole house. It spreads the load and ties the whole base of the house together, but it takes a lot of concrete and steel, and fairly even ground.</li>
<li><b>Around 0.07 MPa,</b> neighbouring footings touch: separate footings no longer make sense.</li>
<li><b>If the good layer is deeper,</b> we go and find it with piers or piles. The ground investigation decides, because we need to know the depth and the settlement, not just the bearing capacity.</li></ul></div>'''),
dict(id='limites', toc='To watch', titre='What works less well in our plan', html='''<div class="col"><ul class="lst">
<li><b>The septic tank is too close to the north façade.</b> Its edge is 1.35 m from the wall, so 0.73 m from footing B3, and it goes 50 cm deeper. Digging it after the house could undermine the footing. So we dig it <b>first</b>, or move it further into the yard.</li>
<li><b>The pressure is not the same everywhere.</b> Four types for fifteen columns give 0.14 MPa under E1 and 0.20 MPa under B1. So the footings will not all settle by the same amount. The ground investigation must check this difference, because a footing that settles more than its neighbour causes stepped cracks in the walls.</li>
<li><b>The water tank</b> is 2.5 m from the south façade footings. That is enough to dig, but a leak would wet the ground: it must be easy to inspect.</li></ul>
<p style="margin-top:16px"><b>On site:</b> have the geotechnical engineer see the bottom of the excavation before pouring. Do not let rain fill the excavation: a soaked base must be redone. And pour the blinding concrete the same day.</p></div>'''),
dict(id='retenir', toc='Key points', titre='Key points: the two codes side by side', html='''<div class="tbl"><table><tr><th>Footing D2</th><th>BAEL 91</th><th>Eurocode 2</th></tr>
<tr><td>Size (m)</td><td class="n">1.90 × 1.90 × 0.50</td><td class="n">1.95 × 1.95 × 0.50</td></tr>
<tr><td>Pressure on the ground</td><td class="n">0.192 MPa</td><td class="n">0.192 MPa</td></tr>
<tr><td>What sets the steel</td><td>cracking in service</td><td>the minimum</td></tr>
<tr><td>Bars, each way</td><td>10 T12</td><td>11 T12</td></tr></table></div>
<ol class="steps">
<li><b>1</b><h3>The ground decides</h3><p>0.20 MPa or 0.10 MPa: the footing goes from 1.95 m to 3.05 m.</p></li>
<li><b>2</b><h3>Below the fill</h3><p>The house rests on natural ground, and water is kept at a distance.</p></li>
<li><b>3</b><h3>Few types, well made</h3><p>Four different footings are enough. The structure is complete: in episode 12, we bring in the water.</p></li></ol>'''),
],
sources=[
("BAEL 91 rules, revised 1999 (French concrete code, Fascicule 62, Titre I): clauses A.4.5,33 and B.9 (foundations, strut method)", None),
("EN 1992-1-1:2004, Eurocode 2, part 1-1: sections 4.4.1.3, 6.4.4, 9.2.1.1, 9.8.2 and 9.8.3", None),
("Luis Furushio, Graphic Guide to Residential Design, 2024: slopes and water around the house, pp. 59 to 66; fill and steep slopes, pp. 73 and 74", None),
("Technologie du bâtiment, gros œuvre : les radiers (French course on rafts: a raft is justified from 50% of the footprint)", "https://mcours.net/cours/pdf/geniecivil/Technologie_dubatiment_fgtrd.pdf"),
("Syntec Ingénierie, guide to French standard NF P94-500: the tasks of the geotechnical engineer", "https://www.syntec-ingenierie.fr/app/uploads/2015/01/2015-05-07.Guide-eco-application-norme-nfp94-500-missions-geotechniques.pdf"),
("Calculations: Core & Nexus script for the series, 15 footings and ground beams; pressure spread after Boussinesq", None)],
liens=[("Key concept: scour and foundations", "/concepts/affouillement-et-fondations/"), ("Key concept: stress and yield strength", "/concepts/contrainte-et-limite-elastique/"), ("Episode 10: columns", "/serie-r-plus-2/10-poteaux-bael-eurocode-2/"), ("Episode 12: plumbing and drainage", "/serie-r-plus-2/12-plomberie-et-assainissement/")],
rendus={'ep11-fondations': ("Square footings and ground beams in the excavation, seen from above", "The footings at the bottom of the excavation, linked by the ground beams.")},
))
