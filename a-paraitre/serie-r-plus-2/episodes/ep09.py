# -*- coding: utf-8 -*-
def _hero(alt, t):
    return f'''<svg viewBox="0 0 480 360" role="img" aria-label="{alt}"><defs><marker id="e9f" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<path class="bx" d="M30 150C90 182 140 182 200 156C226 145 254 145 280 156C340 182 390 182 450 150V196C390 228 340 228 280 202C254 191 226 191 200 202C140 228 90 228 30 196Z"/>
<path class="lc thick" d="M44 200C96 222 140 220 190 198M436 200C384 222 340 220 290 198"/><path class="lc thick" d="M176 171C214 153 266 153 304 171"/>
<path class="ln" d="M104 222V200M120 223V196M136 220V200M344 220V200M360 223V196M376 222V200"/><path class="ln" d="M226 149V168M240 148V174M254 149V168"/>
<path class="ln" d="M30 200l-14 26h28zM240 197l-14 26h28zM450 200l-14 26h28z"/>
<path class="lc" d="M70 96V150M110 96V160M150 96V156M330 96V156M370 96V160M410 96V150" marker-end="url(#e9f)"/>
<text x="240" y="110" class="sk c" text-anchor="middle">{t[0]}</text><path class="ln" d="M240 118V140" marker-end="url(#e9f)"/>
<text x="120" y="268" class="sk" text-anchor="middle">{t[1]}</text><text x="360" y="268" class="sk" text-anchor="middle">{t[1]}</text><text x="240" y="312" class="sk c" text-anchor="middle">{t[2]}</text>
</svg>'''
EP = dict(
num=9, slug='09-poutres-bael-eurocode-2', pole=1,
titre="Les poutres : BAEL 91 et Eurocode 2",
question="Combien d'acier faut-il dans une poutre, selon les deux règlements ?",
chapo="La poutre P2 traverse la maison d'ouest en est et porte la moitié des planchers. On la calcule deux fois, côte à côte. En travée, les deux règlements tombent d'accord. Sur les poteaux, l'un demande deux fois plus d'acier que l'autre. Voici pourquoi.",
hero_svg=_hero("Une poutre continue déformée par sa charge : elle s'ouvre en bas au milieu des travées et en haut sur le poteau, là où sont placées les barres d'acier", ("tiré en haut", "tiré en bas", "l'acier va là où le béton s'ouvre")),
sections=[
dict(id='idee', toc="L'idée", titre="Où la poutre a-t-elle besoin d'acier ?", html='''<div class="col def"><p>Le béton résiste bien quand on l'écrase, mal quand on le tire. Une poutre chargée se creuse au milieu : elle est tirée <b>en bas</b>. Au passage d'un poteau, elle se bombe : elle est tirée <b>en haut</b>. L'acier se met du côté tiré. Les barres du haut, sur les poteaux, s'appellent des <b>chapeaux</b>.</p></div>
<div class="col"><p>La force qui fait plier s'appelle le <b>moment</b>, en kN·m : une force multipliée par une distance. Tout le calcul tient en trois questions : quel moment, quel acier pour lui résister, et la poutre reste-t-elle confortable en service ?</p></div>
{{rendu:ep09-poutre}}'''),
dict(id='charges', toc='Les charges', titre='Étape 1 : la charge sur la poutre', html='''<div class="col"><p><b>Nos hypothèses :</b> poutre de 20 × 40 cm, 4 travées de 3,80 m, poteaux de 25 cm. Béton de 25 MPa, acier de 500 MPa, enrobage de 3 cm, hauteur utile d = 35 cm (du haut de la poutre au milieu de l'acier). Nous regardons la première travée, A-B : elle porte aussi un mur de 15 cm, soit 6,12 kN par mètre.</p></div>
<div class="duo"><div><h3><span class="tg">BAEL 91</span> largeur portée : 4,60 m</h3><p>4,00 m majorés de 15 %, car les poutrelles ont deux travées (B.6.2,11).</p>
<div class="eq">g = 5,15 × 4,60 + 2,0 + 6,12 = 31,8 kN/m</div><div class="eq">q = 1,5 × 4,60 = 6,9 kN/m</div><div class="eq">p<sub>u</sub> = 1,35 g + 1,5 q = 53,3 kN/m</div></div>
<div><h3><span class="tg">Eurocode 2</span> largeur portée : 5,00 m</h3><p>4,00 m × 1,25 : c'est l'appui central d'une poutrelle continue à deux travées égales.</p>
<div class="eq">g = 5,15 × 5,00 + 2,0 + 6,12 = 33,9 kN/m</div><div class="eq">q = 1,5 × 5,00 = 7,5 kN/m</div><div class="eq">p = 1,35 g + 1,5 q = 57,0 kN/m</div></div></div>'''),
dict(id='moments', toc='Les moments', titre='Étape 2 : les moments', html='''<div class="duo"><div><h3><span class="tg">BAEL 91</span> méthode forfaitaire (E.1)</h3><p>On part d'une travée seule, entre les faces des poteaux : 3,80 − 0,25 = 3,55 m. Puis on répartit son moment avec des fractions fixées par le règlement.</p>
<div class="eq">M<sub>0</sub> = 53,3 × 3,55² / 8 = 83,9 kN·m</div>
<div class="eq">α = q / (g + q) = 6,9 / 38,7 = 0,178</div>
<div class="eq">appui B : M<sub>a</sub> = 0,5 M<sub>0</sub> = <b>42,0 kN·m</b></div>
<div class="eq">travée : M<sub>t</sub> = (1 + 0,3 α) M<sub>0</sub> − M<sub>a</sub> / 2 = 1,053 × 83,9 − 21,0 = <b>67,5 kN·m</b></div>
<div class="eq">V<sub>u</sub> = 1,10 × 53,3 × 3,55 / 2 = <b>104,1 kN</b></div></div>
<div><h3><span class="tg">Eurocode 2</span> calcul élastique (5.4)</h3><p>La poutre est calculée comme un ensemble, d'axe en axe : 3,80 m. On met q sur les travées qui font le plus de mal.</p>
<div class="eq">équation des trois moments : 4 M<sub>B</sub> + M<sub>C</sub> = (p<sub>AB</sub> + p<sub>BC</sub>) L² / 4</div>
<div class="eq">4 × 82,3 + 52,3 = (57,0 + 48,7) × 3,80² / 4</div>
<div class="eq">appui B : M<sub>a</sub> = <b>82,3 kN·m</b></div>
<div class="eq">travée, avec M<sub>B</sub> = 71,8 : R<sub>A</sub> = 57,0 × 1,90 − 71,8 / 3,80 = 89,4 kN ; M<sub>t</sub> = R<sub>A</sub>² / (2 × 57,0) = <b>70,1 kN·m</b></div>
<div class="eq">V<sub>Ed</sub> = 57,0 × 1,90 + 82,3 / 3,80 = <b>129,9 kN</b></div></div></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep09-moments.svg" alt="Courbes des moments sur les quatre travées : 82,3 et 42,0 kN·m sur l'appui B, 70,1 et 67,5 kN·m dans la première travée"><figcaption>En travée, les courbes se touchent. Sur les appuis, elles s'écartent.</figcaption></figure>
<div class="col"><h3>Pourquoi l'appui passe du simple au double</h3><p>Ce n'est pas une affaire de sécurité : les coefficients 1,35 et 1,5 sont les mêmes. Trois choix s'additionnent :</p>
<ol class="meth"><li><b>La redistribution</b><p>Quand l'acier d'un appui commence à s'étirer, la poutre ne casse pas : elle reporte une partie du moment vers la travée. La méthode forfaitaire compte d'avance sur ce report. Elle donne peu à l'appui, 0,5 M<sub>0</sub>, et impose plus à la travée.</p></li>
<li><b>La portée</b><p>3,55 m entre faces au BAEL, 3,80 m entre axes dans notre calcul à l'Eurocode 2. Comme la portée est au carré, cela fait déjà 15 %.</p></li>
<li><b>La charge</b><p>4,60 m de plancher d'un côté, 5,00 m de l'autre.</p></li></ol>
<p style="margin-top:16px">L'Eurocode 2 permet aussi de redistribuer, jusqu'à 30 % avec notre acier de classe B (5.5). L'appui descendrait à 57,6 kN·m et la travée monterait à 76,0. Nous ne le faisons pas : des chapeaux plus forts limitent les fissures au-dessus du poteau. L'inconvénient est un peu plus d'acier à cet endroit.</p></div>'''),
dict(id='aciers', toc='Les aciers', titre="Étape 3 : l'acier pour plier sans casser", html='''<div class="col"><p>Trois formules, les mêmes des deux côtés. Seule la résistance du béton change : 0,85 × 25 / 1,5 = 14,17 MPa au BAEL, 25 / 1,5 = 16,67 MPa à l'Eurocode 2. L'acier travaille à 500 / 1,15 = 434,8 MPa.</p></div>
<div class="eq">μ = M / (b d² f) ; α = 1,25 (1 − √(1 − 2μ)) ; z = d (1 − 0,4 α) ; A = M / (z × 434,8)</div>
<div class="tbl"><table><tr><th>Poutre P2</th><th>BAEL, travée</th><th>BAEL, appui</th><th>EC2, travée</th><th>EC2, appui</th></tr>
<tr><td>M (kN·m)</td><td class="n">67,5</td><td class="n">42,0</td><td class="n">70,1</td><td class="n">82,3</td></tr>
<tr><td>μ</td><td class="n">0,194</td><td class="n">0,121</td><td class="n">0,172</td><td class="n">0,202</td></tr>
<tr><td>μ à ne pas dépasser</td><td class="n">0,372</td><td class="n">0,372</td><td class="n">0,295</td><td class="n">0,295</td></tr>
<tr><td>z (m)</td><td class="n">0,312</td><td class="n">0,327</td><td class="n">0,317</td><td class="n">0,310</td></tr>
<tr><td><b>Acier nécessaire (cm²)</b></td><td class="n"><b>4,98</b></td><td class="n"><b>2,95</b></td><td class="n"><b>5,09</b></td><td class="n"><b>6,10</b></td></tr>
<tr><td>Acier minimal (cm²)</td><td class="n">0,68</td><td class="n">0,68</td><td class="n">0,93</td><td class="n">0,93</td></tr>
<tr><td>Barres</td><td>2 HA16 + 1 HA14</td><td>2 HA12 + 1 HA10</td><td>2 HA16 + 1 HA14</td><td>2 HA20</td></tr>
<tr><td>Section posée (cm²)</td><td class="n">5,56</td><td class="n">3,05</td><td class="n">5,56</td><td class="n">6,28</td></tr></table></div>
<div class="calc"><span>Exemple de calcul : l'appui B à l'Eurocode 2</span><ol>
<li>μ = 0,0823 / (0,20 × 0,35² × 16,67) = 0,202. C'est moins que 0,295 : pas besoin d'acier comprimé.</li>
<li>α = 1,25 × (1 − √(1 − 0,403)) = 0,284, puis z = 0,35 × (1 − 0,114) = 0,310 m.</li>
<li>A = 0,0823 / (0,310 × 434,8) = 0,000610 m² = <b>6,10 cm²</b>. Deux HA20 donnent 6,28 cm² <span class="ok">OK</span>.</li></ol></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep09-sections.svg" alt="Quatre coupes de la poutre : travée et appui pour chaque règlement, avec les barres et les cadres"><figcaption>Mêmes barres en travée, 3,05 contre 6,28 cm² sur l'appui.</figcaption></figure>'''),
dict(id='verifier', toc='Vérifier', titre="Étape 4 : l'effort tranchant, les fissures et la flèche", html='''<div class="col"><p>Près des poteaux, la poutre risque de se fendre en biais : c'est l'<b>effort tranchant</b>. Les <b>cadres</b>, ces boucles d'acier verticales, cousent la fissure.</p></div>
<div class="duo"><div><h3><span class="tg">BAEL 91</span> A.5.1</h3>
<div class="eq">τ<sub>u</sub> = 0,1041 / (0,20 × 0,35) = 1,49 MPa ≤ 3,33 MPa</div>
<div class="eq">A<sub>t</sub> / s = 0,20 × 1,15 × (1,49 − 0,3 × 2,1) / (0,9 × 500) = 4,38 cm²/m</div>
<p>Un cadre HA6 a deux brins : 0,566 cm². 0,566 / 4,38 = 12,9 cm : <b>un tous les 12 cm</b>.</p>
<ul class="lst"><li>Béton en service : 12,0 MPa, limite 15.</li><li>Flèche (B.6.5,1) : hauteur / portée = 0,113, plus que 1/16 et que 0,080 ; acier 0,79 %, moins que 0,84 %. Pas de calcul de flèche à faire.</li></ul></div>
<div><h3><span class="tg">Eurocode 2</span> 6.2, 7.3, 7.4</h3>
<div class="eq">sans cadres, le béton tient 41,6 kN : trop peu</div>
<div class="eq">A<sub>sw</sub> / s = 0,1299 / (0,9 × 0,35 × 434,8 × 2,5) = 3,79 cm²/m</div>
<p>0,566 / 3,79 = 14,9 cm : <b>un tous les 14 cm</b>. Les bielles de béton tiennent 195,5 kN pour 129,9.</p>
<ul class="lst"><li>Fissures : l'acier travaille à 255 MPa en travée et 266 sur l'appui. Le tableau 7.3N demande alors des barres à moins de 15 cm l'une de l'autre : c'est le cas.</li><li>Flèche (7.4.2) : portée / d = 10,9, limite 23,0.</li></ul></div></div>
<div class="col"><p>Au milieu de la travée, l'effort tranchant tombe : nos cadres passent à 20 cm, ce qui reste sous les deux maximums, 31,5 cm au BAEL et 26 cm à l'Eurocode 2.</p></div>'''),
dict(id='arret', toc='Arrêter les barres', titre='Étape 5 : où arrêter les chapeaux', html='''<div class="col"><p>Un chapeau ne s'arrête pas là où le moment s'annule. Deux longueurs s'ajoutent : le <b>décalage</b>, car une fissure en biais tire l'acier plus loin que prévu, et l'<b>ancrage</b>, la longueur qu'il faut au béton pour bien tenir la barre.</p></div>
<div class="calc"><span>Exemple de calcul, Eurocode 2</span><ol>
<li>Décalage (9.2.1.3) : z × cot θ / 2 = 0,315 × 2,5 / 2 = <b>0,39 m</b>.</li>
<li>Ancrage d'un HA20 placé en haut (8.4) : 20 / 4 × 434,8 / 1,89 = 1 150 mm, soit <b>1,15 m</b>.</li>
<li>Nous arrêtons les 2 HA20 à <b>1,60 m</b> de chaque côté de l'axe : 3,20 m de long.</li>
<li>À cet endroit, le moment décalé vaut 7,5 kN·m. Les 2 HA10 qui continuent en reprennent 22,7 <span class="ok">OK</span>.</li></ol></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep09-arret-des-barres.svg" alt="Le moment demandé décalé de 0,39 m reste partout sous la résistance des barres, et l'ancrage de 1,15 m est montré au-dessus de la poutre"><figcaption>La ligne rouge doit rester partout au-dessus de la bleue.</figcaption></figure>
<div class="col"><p><b>Et au BAEL ?</b> La méthode forfaitaire donne une règle directe (E.1.3) : près d'un appui de rive, le chapeau dépasse la face du poteau d'un quart de la portée, soit 3,55 / 4 = 0,89 m, donc 1,01 m depuis l'axe.</p></div>
<figure class="fig plan"><img src="/serie-r-plus-2/plans/F09-ferraillage-poutre.svg" alt="Ferraillage complet de la poutre P2 sur le poteau B2, et coupes des deux règlements"><figcaption>Le ferraillage complet sur le poteau B2, version Eurocode 2.</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/F09-ferraillage-poutre.pdf"><b>Ferraillage de la poutre (PDF A3)</b><span>Sans échelle</span></a><a href="/serie-r-plus-2/calculs/r-plus-2-calculs.xlsx"><b>Classeur de calcul (Excel)</b><span>Formules actives</span></a></div>'''),
dict(id='chantier', toc='Chantier et limites', titre='Les erreurs à éviter, et les limites de notre poutre', html='''<div class="col"><ul class="lst">
<li><b>Chapeaux oubliés ou piétinés.</b> C'est l'erreur la plus grave : sans eux, la poutre s'ouvre au-dessus du poteau. On les pose sur des cales, et on marche sur des planches.</li>
<li><b>Enrobage trop mince.</b> 3 cm de béton autour de l'acier pour P2, qui est à l'intérieur. Sur la côte, les poutres de façade touchées par l'air salin demandent 5 cm au BAEL (A.7.1) ; l'Eurocode 2 arrive à 4,5 cm (4.4.1).</li>
<li><b>Cadres espacés à l'œil.</b> Le premier à 5 cm du poteau, puis tous les 14 cm sur 1,20 m.</li>
<li><b>Un seul règlement par chantier.</b> Prendre la travée de l'un et l'appui de l'autre donne une poutre que personne n'a calculée.</li></ul>
<p style="margin-top:16px"><b>Ce qui va moins bien chez nous :</b> avec 40 cm de haut, la poutre laisse 2,61 m de passage dans le séjour et la cuisine. Une poutre plus haute prendrait moins d'acier, mais on la verrait davantage. Et la travée D-E, à côté de l'escalier, est deux fois moins chargée que sa voisine : les chapeaux de D doivent y entrer aussi loin qu'en B.</p></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir : les deux règlements côte à côte', html='''<div class="tbl"><table><tr><th>Poutre P2</th><th>BAEL 91</th><th>Eurocode 2</th></tr>
<tr><td>Moment en travée A-B</td><td class="n">67,5 kN·m</td><td class="n">70,1 kN·m</td></tr>
<tr><td>Moment sur l'appui B</td><td class="n">42,0 kN·m</td><td class="n">82,3 kN·m</td></tr>
<tr><td>Effort tranchant</td><td class="n">104,1 kN</td><td class="n">129,9 kN</td></tr>
<tr><td>Barres du bas</td><td>2 HA16 + 1 HA14</td><td>2 HA16 + 1 HA14</td></tr>
<tr><td>Chapeaux</td><td>2 HA12 + 1 HA10</td><td>2 HA20</td></tr>
<tr><td>Cadres HA6 près du poteau</td><td class="n">tous les 12 cm</td><td class="n">tous les 14 cm</td></tr></table></div>
<div class="col"><p>Le BAEL met moins d'acier en haut, mais plus de cadres. L'Eurocode 2 profite de bielles plus couchées pour les espacer. Aucun n'est « meilleur » : chacun est cohérent avec ses propres règles.</p></div>
<ol class="steps">
<li><b>1</b><h3>L'acier du côté tiré</h3><p>En bas au milieu de la travée, en haut sur les poteaux.</p></li>
<li><b>2</b><h3>Un écart qui s'explique</h3><p>42 ou 82 kN·m sur l'appui : tout dépend du moment que l'on confie à la travée.</p></li>
<li><b>3</b><h3>Des barres assez longues</h3><p>Décalage plus ancrage : 1,60 m de chaque côté. À l'épisode 10, on descend dans le poteau.</p></li></ol>'''),
],
sources=[
("Règles BAEL 91 révisées 99, fascicule 62, titre I : articles A.4.2, A.5.1, A.7.1, B.6.2, B.6.5 et annexe E.1 (méthode forfaitaire)", None),
("EN 1992-1-1:2004, Eurocode 2, partie 1-1 : sections 4.4.1, 5.4, 5.5, 6.1, 6.2, 7.3, 7.4.2, 8.4 et 9.2.1.3", None),
("Calculs : script Core & Nexus de la série, équation des trois moments, contrôlée par éléments finis", None)],
liens=[("Concept clé : bras de levier et moment", "/concepts/bras-de-levier-et-moment/"), ("Concept clé : contrainte et limite élastique", "/concepts/contrainte-et-limite-elastique/"), ("Épisode 8 : la descente de charges", "/serie-r-plus-2/08-trame-et-descente-de-charges/"), ("Épisode 10 : les poteaux", "/serie-r-plus-2/10-poteaux-bael-eurocode-2/")],
fichiers=['plans/F09-ferraillage-poutre.svg', 'plans/F09-ferraillage-poutre.pdf'],
rendus={'ep09-poutre': ("Poutre en chantier au passage d'un poteau : coffrage en bois, chapeaux en haut, barres en bas et cadres", "Avant le coulage : deux grosses barres en haut sur le poteau, trois en bas dans la travée.")},
image=dict(figure='figures/ep09-moments.svg', points=["En travée : 67,5 ou 70,1 kN.m", "Sur appui : 42,0 ou 82,3 kN.m", "Chapeaux : 1,60 m de chaque côté"]),
post=dict(citation="Dans les sciences, l'autorité de l'opinion de mille personnes ne vaut pas une étincelle de raison chez un seul.", original="l'autorità dell'opinione di mille nelle scienze non val per una scintilla di ragione di un solo", auteur="Galilée (Galileo Galilei)", qualite="savant italien, fondateur de la mécanique et de la résistance des matériaux",
 source="Troisième lettre sur les taches solaires, à Marcus Welser, décembre 1612", url_source="https://en.wikiquote.org/wiki/Galileo_Galilei", traduit=True, langue="italien",
 texte="📐 *Série · Concevoir un R+2* (épisode 9 sur 16)\n\n*Une même poutre, deux règlements : combien d'acier ?*\n\nPoutre P2, 20 × 40 cm, 4 travées de 3,80 m.\n✅ au milieu de la travée : les mêmes barres, 2 HA16 + 1 HA14\n❗ sur le poteau : 3 cm² au BAEL 91, 6,3 cm² à l'Eurocode 2\n\nPourquoi le double ? On refait le calcul, ligne par ligne.\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/09-poutres-bael-eurocode-2/"),
en=dict(
titre="Beams: BAEL 91 and Eurocode 2",
question="How much steel does a beam need under each code?",
chapo="Beam P2 crosses the house from west to east and carries half of the floors. We design it twice, side by side. In the spans, the two codes agree. Over the columns, one asks for twice as much steel as the other. Here is why.",
hero_svg=_hero("A continuous beam bent by its load: it opens at the bottom at midspan and at the top over the column, where the steel bars are placed", ("pulled at the top", "pulled at the bottom", "steel goes where concrete opens")),
sections=[
dict(id='idee', toc='The idea', titre='Where does the beam need steel?', html='''<div class="col def"><p>Concrete is strong when squeezed and weak when pulled. A loaded beam sags in the middle: it is pulled <b>at the bottom</b>. Over a column, it humps: it is pulled <b>at the top</b>. Steel goes on the side in tension. The top bars over the columns are called <b>support bars</b>.</p></div>
<div class="col"><p>What makes the beam bend is the <b>moment</b>, in kN·m: a force multiplied by a distance. The whole design comes down to three questions: what moment, what steel to resist it, and does the beam stay comfortable in service?</p></div>
{{rendu:ep09-poutre}}'''),
dict(id='charges', toc='The loads', titre='Step 1: the load on the beam', html='''<div class="col"><p><b>Our assumptions:</b> 20 × 40 cm beam, 4 spans of 3.80 m, 25 cm columns. Concrete at 25 MPa, steel at 500 MPa, 3 cm cover, effective depth d = 35 cm (from the top of the beam to the middle of the steel). We look at the first span, A-B: it also carries a 15 cm wall, 6.12 kN per metre.</p></div>
<div class="duo"><div><h3><span class="tg">BAEL 91</span> width carried: 4.60 m</h3><p>4.00 m increased by 15%, because the ribs have two spans (B.6.2,11).</p>
<div class="eq">g = 5.15 × 4.60 + 2.0 + 6.12 = 31.8 kN/m</div><div class="eq">q = 1.5 × 4.60 = 6.9 kN/m</div><div class="eq">p<sub>u</sub> = 1.35 g + 1.5 q = 53.3 kN/m</div></div>
<div><h3><span class="tg">Eurocode 2</span> width carried: 5.00 m</h3><p>4.00 m × 1.25: this is the middle support of a continuous rib with two equal spans.</p>
<div class="eq">g = 5.15 × 5.00 + 2.0 + 6.12 = 33.9 kN/m</div><div class="eq">q = 1.5 × 5.00 = 7.5 kN/m</div><div class="eq">p = 1.35 g + 1.5 q = 57.0 kN/m</div></div></div>'''),
dict(id='moments', toc='The moments', titre='Step 2: the moments', html='''<div class="duo"><div><h3><span class="tg">BAEL 91</span> coefficient method (E.1)</h3><p>Start from a single span between column faces: 3.80 − 0.25 = 3.55 m. Then share out its moment using fractions set by the code.</p>
<div class="eq">M<sub>0</sub> = 53.3 × 3.55² / 8 = 83.9 kN·m</div>
<div class="eq">α = q / (g + q) = 6.9 / 38.7 = 0.178</div>
<div class="eq">support B: M<sub>a</sub> = 0.5 M<sub>0</sub> = <b>42.0 kN·m</b></div>
<div class="eq">span: M<sub>t</sub> = (1 + 0.3 α) M<sub>0</sub> − M<sub>a</sub> / 2 = 1.053 × 83.9 − 21.0 = <b>67.5 kN·m</b></div>
<div class="eq">V<sub>u</sub> = 1.10 × 53.3 × 3.55 / 2 = <b>104.1 kN</b></div></div>
<div><h3><span class="tg">Eurocode 2</span> elastic analysis (5.4)</h3><p>The beam is analysed as a whole, centre to centre: 3.80 m. Load q is placed on the spans where it does most harm.</p>
<div class="eq">three-moment equation: 4 M<sub>B</sub> + M<sub>C</sub> = (p<sub>AB</sub> + p<sub>BC</sub>) L² / 4</div>
<div class="eq">4 × 82.3 + 52.3 = (57.0 + 48.7) × 3.80² / 4</div>
<div class="eq">support B: M<sub>a</sub> = <b>82.3 kN·m</b></div>
<div class="eq">span, with M<sub>B</sub> = 71.8: R<sub>A</sub> = 57.0 × 1.90 − 71.8 / 3.80 = 89.4 kN; M<sub>t</sub> = R<sub>A</sub>² / (2 × 57.0) = <b>70.1 kN·m</b></div>
<div class="eq">V<sub>Ed</sub> = 57.0 × 1.90 + 82.3 / 3.80 = <b>129.9 kN</b></div></div></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep09-moments.svg" alt="Moment curves over the four spans: 82.3 and 42.0 kN·m at support B, 70.1 and 67.5 kN·m in the first span"><figcaption>In the spans the curves touch. Over the supports they part.</figcaption></figure>
<div class="col"><h3>Why the support moment doubles</h3><p>It is not a question of safety: the factors 1.35 and 1.5 are the same. Three choices add up:</p>
<ol class="meth"><li><b>Redistribution</b><p>When the steel over a support starts to stretch, the beam does not break: it passes part of the moment on to the span. The coefficient method counts on this in advance. It gives little to the support, 0.5 M<sub>0</sub>, and demands more from the span.</p></li>
<li><b>The span length</b><p>3.55 m between faces in BAEL, 3.80 m between centres in our Eurocode 2 analysis. Since the span is squared, that alone makes 15%.</p></li>
<li><b>The load</b><p>4.60 m of floor on one side, 5.00 m on the other.</p></li></ol>
<p style="margin-top:16px">Eurocode 2 also allows redistribution, up to 30% with our class B steel (5.5). The support would drop to 57.6 kN·m and the span would rise to 76.0. We do not use it: stronger support bars limit cracking above the column. The drawback is a little more steel there.</p></div>'''),
dict(id='aciers', toc='The steel', titre='Step 3: steel to bend without breaking', html='''<div class="col"><p>Three formulas, the same on both sides. Only the concrete strength changes: 0.85 × 25 / 1.5 = 14.17 MPa in BAEL, 25 / 1.5 = 16.67 MPa in Eurocode 2. The steel works at 500 / 1.15 = 434.8 MPa.</p></div>
<div class="eq">μ = M / (b d² f); α = 1.25 (1 − √(1 − 2μ)); z = d (1 − 0.4 α); A = M / (z × 434.8)</div>
<div class="tbl"><table><tr><th>Beam P2</th><th>BAEL, span</th><th>BAEL, support</th><th>EC2, span</th><th>EC2, support</th></tr>
<tr><td>M (kN·m)</td><td class="n">67.5</td><td class="n">42.0</td><td class="n">70.1</td><td class="n">82.3</td></tr>
<tr><td>μ</td><td class="n">0.194</td><td class="n">0.121</td><td class="n">0.172</td><td class="n">0.202</td></tr>
<tr><td>μ not to exceed</td><td class="n">0.372</td><td class="n">0.372</td><td class="n">0.295</td><td class="n">0.295</td></tr>
<tr><td>z (m)</td><td class="n">0.312</td><td class="n">0.327</td><td class="n">0.317</td><td class="n">0.310</td></tr>
<tr><td><b>Steel required (cm²)</b></td><td class="n"><b>4.98</b></td><td class="n"><b>2.95</b></td><td class="n"><b>5.09</b></td><td class="n"><b>6.10</b></td></tr>
<tr><td>Minimum steel (cm²)</td><td class="n">0.68</td><td class="n">0.68</td><td class="n">0.93</td><td class="n">0.93</td></tr>
<tr><td>Bars</td><td>2 T16 + 1 T14</td><td>2 T12 + 1 T10</td><td>2 T16 + 1 T14</td><td>2 T20</td></tr>
<tr><td>Area provided (cm²)</td><td class="n">5.56</td><td class="n">3.05</td><td class="n">5.56</td><td class="n">6.28</td></tr></table></div>
<div class="calc"><span>Worked example: support B to Eurocode 2</span><ol>
<li>μ = 0.0823 / (0.20 × 0.35² × 16.67) = 0.202. This is below 0.295: no compression steel needed.</li>
<li>α = 1.25 × (1 − √(1 − 0.403)) = 0.284, then z = 0.35 × (1 − 0.114) = 0.310 m.</li>
<li>A = 0.0823 / (0.310 × 434.8) = 0.000610 m² = <b>6.10 cm²</b>. Two T20 give 6.28 cm² <span class="ok">OK</span>.</li></ol></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep09-sections.svg" alt="Four sections of the beam: span and support for each code, with bars and links"><figcaption>Same bars in the span, 3.05 against 6.28 cm² over the support.</figcaption></figure>'''),
dict(id='verifier', toc='Checks', titre='Step 4: shear, cracks and deflection', html='''<div class="col"><p>Near the columns, the beam may split along a slant: this is <b>shear</b>. The <b>links</b>, vertical loops of steel, stitch the crack together.</p></div>
<div class="duo"><div><h3><span class="tg">BAEL 91</span> A.5.1</h3>
<div class="eq">τ<sub>u</sub> = 0.1041 / (0.20 × 0.35) = 1.49 MPa ≤ 3.33 MPa</div>
<div class="eq">A<sub>t</sub> / s = 0.20 × 1.15 × (1.49 − 0.3 × 2.1) / (0.9 × 500) = 4.38 cm²/m</div>
<p>One T6 link has two legs: 0.566 cm². 0.566 / 4.38 = 12.9 cm: <b>one every 12 cm</b>.</p>
<ul class="lst"><li>Concrete in service: 12.0 MPa, limit 15.</li><li>Deflection (B.6.5,1): depth / span = 0.113, more than 1/16 and than 0.080; steel 0.79%, less than 0.84%. No deflection calculation needed.</li></ul></div>
<div><h3><span class="tg">Eurocode 2</span> 6.2, 7.3, 7.4</h3>
<div class="eq">without links, the concrete takes 41.6 kN: too little</div>
<div class="eq">A<sub>sw</sub> / s = 0.1299 / (0.9 × 0.35 × 434.8 × 2.5) = 3.79 cm²/m</div>
<p>0.566 / 3.79 = 14.9 cm: <b>one every 14 cm</b>. The concrete struts can take 195.5 kN, against 129.9.</p>
<ul class="lst"><li>Cracks: the steel works at 255 MPa in the span and 266 over the support. Table 7.3N then asks for bars less than 15 cm apart: they are.</li><li>Deflection (7.4.2): span / d = 10.9, limit 23.0.</li></ul></div></div>
<div class="col"><p>At midspan the shear drops: our links open up to 20 cm, still below both maximum spacings, 31.5 cm in BAEL and 26 cm in Eurocode 2.</p></div>'''),
dict(id='arret', toc='Stopping the bars', titre='Step 5: where to stop the support bars', html='''<div class="col"><p>A support bar does not stop where the moment reaches zero. Two lengths are added: the <b>shift</b>, because a slanting crack pulls on the steel further than expected, and the <b>anchorage</b>, the length the concrete needs to grip the bar.</p></div>
<div class="calc"><span>Worked example, Eurocode 2</span><ol>
<li>Shift (9.2.1.3): z × cot θ / 2 = 0.315 × 2.5 / 2 = <b>0.39 m</b>.</li>
<li>Anchorage of a T20 placed at the top (8.4): 20 / 4 × 434.8 / 1.89 = 1,150 mm, that is <b>1.15 m</b>.</li>
<li>We stop the 2 T20 at <b>1.60 m</b> each side of the centreline: 3.20 m long.</li>
<li>At that point, the shifted moment is 7.5 kN·m. The 2 T10 that carry on can take 22.7 <span class="ok">OK</span>.</li></ol></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep09-arret-des-barres.svg" alt="The required moment shifted by 0.39 m stays below the resistance of the bars everywhere, and the 1.15 m anchorage is shown above the beam"><figcaption>The red line must stay above the blue one everywhere.</figcaption></figure>
<div class="col"><p><b>And in BAEL?</b> The coefficient method gives a direct rule (E.1.3): next to an end support, the bar runs past the column face by a quarter of the span, 3.55 / 4 = 0.89 m, so 1.01 m from the centreline.</p></div>
<figure class="fig plan"><img src="/serie-r-plus-2/plans/F09-ferraillage-poutre.svg" alt="Full reinforcement of beam P2 over column B2, and sections for both codes"><figcaption>The full reinforcement over column B2, Eurocode 2 version.</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/F09-ferraillage-poutre.pdf"><b>Beam reinforcement (A3 PDF)</b><span>Not to scale</span></a><a href="/serie-r-plus-2/calculs/r-plus-2-calculs.xlsx"><b>Calculation workbook (Excel)</b><span>Live formulas, in French</span></a></div>'''),
dict(id='chantier', toc='Site and limits', titre='Mistakes to avoid, and the limits of our beam', html='''<div class="col"><ul class="lst">
<li><b>Support bars forgotten or trodden down.</b> The most serious mistake: without them, the beam opens above the column. They are set on spacers, and people walk on boards.</li>
<li><b>Too little cover.</b> 3 cm of concrete around the steel for P2, which is indoors. Near the coast, façade beams reached by salty air need 5 cm in BAEL (A.7.1); Eurocode 2 comes to 4.5 cm (4.4.1).</li>
<li><b>Links spaced by eye.</b> The first 5 cm from the column, then one every 14 cm over 1.20 m.</li>
<li><b>One code per site.</b> Taking the span from one and the support from the other gives a beam that nobody has designed.</li></ul>
<p style="margin-top:16px"><b>What works less well here:</b> at 40 cm deep, the beam leaves 2.61 m of headroom between the living room and the kitchen. A deeper beam would need less steel, but it would show more. And span D-E, next to the staircase, carries half the load of its neighbour: the support bars at D must reach as far into it as at B.</p></div>'''),
dict(id='retenir', toc='Key points', titre='Key points: the two codes side by side', html='''<div class="tbl"><table><tr><th>Beam P2</th><th>BAEL 91</th><th>Eurocode 2</th></tr>
<tr><td>Moment in span A-B</td><td class="n">67.5 kN·m</td><td class="n">70.1 kN·m</td></tr>
<tr><td>Moment at support B</td><td class="n">42.0 kN·m</td><td class="n">82.3 kN·m</td></tr>
<tr><td>Shear force</td><td class="n">104.1 kN</td><td class="n">129.9 kN</td></tr>
<tr><td>Bottom bars</td><td>2 T16 + 1 T14</td><td>2 T16 + 1 T14</td></tr>
<tr><td>Support bars</td><td>2 T12 + 1 T10</td><td>2 T20</td></tr>
<tr><td>T6 links near the column</td><td class="n">every 12 cm</td><td class="n">every 14 cm</td></tr></table></div>
<div class="col"><p>BAEL puts less steel at the top but more links. Eurocode 2 uses flatter concrete struts to space them out. Neither is "better": each is consistent with its own rules.</p></div>
<ol class="steps">
<li><b>1</b><h3>Steel on the side in tension</h3><p>At the bottom at midspan, at the top over the columns.</p></li>
<li><b>2</b><h3>A gap that can be explained</h3><p>42 or 82 kN·m at the support: it all depends on how much moment is entrusted to the span.</p></li>
<li><b>3</b><h3>Bars that are long enough</h3><p>Shift plus anchorage: 1.60 m each side. In episode 10, we go down into the column.</p></li></ol>'''),
],
sources=[
("BAEL 91 rules, revised 1999 (French concrete code, Fascicule 62, Titre I): clauses A.4.2, A.5.1, A.7.1, B.6.2, B.6.5 and annex E.1 (coefficient method)", None),
("EN 1992-1-1:2004, Eurocode 2, part 1-1: sections 4.4.1, 5.4, 5.5, 6.1, 6.2, 7.3, 7.4.2, 8.4 and 9.2.1.3", None),
("Calculations: Core & Nexus script for the series, three-moment equation, checked by finite elements", None)],
liens=[("Key concept: lever arm and moment", "/concepts/bras-de-levier-et-moment/"), ("Key concept: stress and yield strength", "/concepts/contrainte-et-limite-elastique/"), ("Episode 8: load take-down", "/serie-r-plus-2/08-trame-et-descente-de-charges/"), ("Episode 10: columns", "/serie-r-plus-2/10-poteaux-bael-eurocode-2/")],
rendus={'ep09-poutre': ("Beam under construction passing over a column: timber formwork, support bars at the top, bars at the bottom and links", "Before pouring: two large bars at the top over the column, three at the bottom in the span.")},
))
