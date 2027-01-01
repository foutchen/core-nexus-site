# -*- coding: utf-8 -*-
def _hero(alt, t):
    return f'''<svg viewBox="0 0 480 360" role="img" aria-label="{alt}"><defs><marker id="e8f" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<rect x="0" y="296" width="480" height="64" class="fw"/><path class="ln thick" d="M14 296H466"/>
<rect x="92" y="88" width="296" height="12" class="bx"/><rect x="92" y="156" width="296" height="12" class="bx"/><rect x="92" y="224" width="296" height="12" class="bx"/>
<rect x="92" y="100" width="13" height="196" class="bx"/><rect x="183" y="100" width="13" height="196" class="bx"/><rect x="279" y="100" width="15" height="196" class="fi"/><rect x="375" y="100" width="13" height="196" class="bx"/>
<path class="ln" d="M294 224L330 190H375M294 156L330 122H375"/>
<path class="ln" d="M84 312h30v16h-30zM174 312h32v16h-32zM367 312h30v16h-30z"/><rect x="258" y="312" width="58" height="18" class="fy"/><path class="ln" d="M258 312h58v18h-58z"/><path class="ln" d="M98 296V312M190 296V312M286 296V312M382 296V312"/>
<path class="lc" d="M125 56V82M160 56V82M220 56V82M255 56V82M318 56V82M350 56V82" marker-end="url(#e8f)"/>
<path class="ln" d="M268 112V146M268 180V214M268 248V286" marker-end="url(#e8f)"/>
<text x="120" y="40" class="sk c">{t[0]}</text><text x="302" y="268" class="sk c">D2</text><text x="20" y="130" class="sk sm">R+2</text><text x="20" y="198" class="sk sm">R+1</text><text x="20" y="266" class="sk sm">{t[1]}</text><text x="326" y="345" class="sk sm">{t[2]}</text>
</svg>'''
_L = [("Concept clé : le porte-à-faux", "/concepts/porte-a-faux/"), ("Concept clé : bras de levier et moment", "/concepts/bras-de-levier-et-moment/"), ("Épisode 7 : les réseaux dans le plan", "/serie-r-plus-2/07-reseaux-dans-le-plan/"), ("Épisode 9 : les poutres", "/serie-r-plus-2/09-poutres-bael-eurocode-2/")]
EP = dict(
num=8, slug='08-trame-et-descente-de-charges', pole=1,
titre="La trame et la descente de charges",
question="Comment le poids de la maison descend-il jusqu'au sol ?",
chapo="Une maison tient debout si chaque kilo a un chemin jusqu'au sol. On place les poteaux, on pèse les planchers, puis on suit la charge niveau par niveau jusqu'au poteau le plus chargé. Surprise : ce n'est pas celui du milieu.",
hero_svg=_hero("Coupe simple d'une maison à trois niveaux : les charges des planchers descendent par le poteau D2, à côté de l'escalier, jusqu'à sa semelle", ("le poids des planchers", "RDC", "la semelle")),
sections=[
dict(id='trame', toc='La trame', titre='Des poteaux dès la première version du plan', html='''<div class="col def"><p>La <b>trame</b> est la grille de lignes sur laquelle on pose les poteaux. Notre méthode tient en une règle : les poteaux et les poutres sont dans le plan <b>dès la première version</b>, pas ajoutés à la fin. Sinon, un poteau finit devant une porte ou au milieu du séjour.</p></div>
<div class="tbl"><table><tr><th>Élément</th><th>Notre choix</th><th>Origine</th></tr>
<tr><td>Axes A à E, d'ouest en est</td><td class="n">4 travées de 3,80 m</td><td>méthode du projet : trame simple</td></tr>
<tr><td>Files 1, 2, 3, du sud au nord</td><td class="n">2 travées de 4,00 m</td><td>méthode du projet</td></tr>
<tr><td>Poteaux</td><td class="n">15, de 25 × 25 cm</td><td>vérifié à l'épisode 10</td></tr>
<tr><td>Étage</td><td class="n">3,06 m</td><td>18 marches de 17 cm (épisode 6)</td></tr></table></div>
<div class="col"><ul class="lst">
<li><b>Des travées égales.</b> Les mêmes poutres, les mêmes coffrages, moins d'erreurs sur le chantier.</li>
<li><b>Des poteaux superposés.</b> Le poteau du R+2 tombe exactement sur celui du R+1, puis sur celui du rez-de-chaussée. Un poteau décalé obligerait une poutre à le porter : plus haute, plus chère.</li>
<li><b>Le prix à payer.</b> Un poteau de 25 cm est plus épais que nos cloisons de 10 ou 15 cm : il dépasse de 5 à 8 cm dans la pièce. Et sous les poutres, il reste 2,61 m au lieu de 2,81 m.</li></ul></div>
{{rendu:ep08-ossature}}'''),
dict(id='coffrage', toc='Le coffrage', titre='Le squelette, pièce par pièce', html='''<div class="col"><p>Le <b>plan de coffrage</b> montre le béton seul, sans les murs ni les meubles. C'est le plan du maçon et du coffreur.</p></div>
<figure class="fig plan"><img src="/serie-r-plus-2/plans/S01-coffrage.svg" alt="Plan de coffrage : 15 poteaux, poutres P1, P2 et P3 d'ouest en est, chaînages du sud au nord, trémie de l'escalier, balcon et casquettes"><figcaption>Plan de coffrage des planchers du R+1 et du R+2. Le poteau D2 est entouré.</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/S01-coffrage.pdf"><b>Plan de coffrage (PDF A3)</b><span>Échelle 1/80</span></a><a href="/serie-r-plus-2/calculs/r-plus-2-calculs.xlsx"><b>Classeur de calcul (Excel)</b><span>Formules actives</span></a></div>
<div class="col"><ul class="lst">
<li><b>Le plancher 16 + 4.</b> Des poutrelles portent du sud au nord, des blocs creux de 16 cm remplissent les vides, une dalle de 4 cm couvre le tout. C'est léger et facile à trouver. En échange, il faut des étais et un coulage soigné de la dalle.</li>
<li><b>Les poutres P1, P2, P3</b>, de 20 × 40 cm, portent les poutrelles.</li>
<li><b>Les chaînages</b>, de 20 × 30 cm, relient les poteaux du sud au nord et portent les murs.</li>
<li><b>La poutre palière PH</b>, de 20 × 40 cm, reçoit l'escalier.</li></ul></div>'''),
dict(id='chemin', toc='Le chemin', titre='Le chemin des charges', html='''<figure class="fig"><img src="/serie-r-plus-2/figures/ep08-chemin-des-charges.svg" alt="Perspective d'un plancher, d'une poutre, d'un poteau et d'une semelle, avec six flèches numérotées"><figcaption>Du plancher au sol, la charge ne saute aucune étape.</figcaption></figure>
<div class="img"><span>L'image à retenir</span><p>La charge est comme l'eau : elle suit la pente qu'on lui donne. Une pièce oubliée, et elle trouve son chemin toute seule, par une fissure.</p></div>'''),
dict(id='charges', toc='Les poids', titre='Combien pèse un mètre carré ?', html='''<div class="col"><p>On sépare deux familles. <b>G</b>, les charges permanentes : tout ce qui ne bouge pas. <b>Q</b>, les charges d'exploitation : les gens, les meubles, l'entretien. Un kN (kilonewton) pèse à peu près 100 kg.</p></div>
<div class="tbl"><table><tr><th>En kN/m²</th><th>Étage</th><th>Toit-terrasse</th></tr>
<tr><td>Plancher 16 + 4</td><td class="n">2,85</td><td class="n">2,85</td></tr>
<tr><td>Chape et carrelage</td><td class="n">1,00</td><td class="n">0</td></tr>
<tr><td>Forme de pente, étanchéité, gravillons</td><td class="n">0</td><td class="n">1,76 + 0,12 + 0,80</td></tr>
<tr><td>Enduit sous plafond</td><td class="n">0,30</td><td class="n">0,30</td></tr>
<tr><td>Cloisons légères, en moyenne</td><td class="n">1,00</td><td class="n">0</td></tr>
<tr><td><b>Total G</b></td><td class="n"><b>5,15</b></td><td class="n"><b>5,83</b></td></tr>
<tr><td><b>Total Q</b></td><td class="n"><b>1,50</b></td><td class="n"><b>1,00</b></td></tr></table></div>
<div class="col"><ul class="lst"><li><b>Autres charges d'exploitation :</b> 2,50 kN/m² dans l'escalier, 3,50 kN/m² sur le balcon, où l'on se serre les jours de fête.</li>
<li><b>Les murs lourds se comptent à part :</b> 2,70 kN par m² de mur de 20 cm enduit, 2,30 pour 15 cm.</li>
<li><b>Nos hypothèses :</b> béton armé à 25 kN/m³, toit réservé à l'entretien. Les deux règlements prennent la même combinaison à la rupture : 1,35 G + 1,5 Q.</li></ul></div>'''),
dict(id='descente', toc='Le poteau D2', titre='Le plus chargé n\'est pas celui du milieu', html='''<div class="col"><p>On s'attend à trouver le maximum en B2 ou en C2, entourés de plancher des quatre côtés. D2 n'a que trois quarts de plancher, car l'escalier prend le quatrième. Et pourtant il gagne : il porte en plus un mur de 20 cm, un mur de 15 cm, une part de l'escalier et le bord de la dalle de la gaine.</p></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep08-surface-d2.svg" alt="Plan autour du poteau D2 : 11,4 m² de plancher repris, deux murs lourds sur l'axe D, la poutre palière PH qui apporte l'escalier"><figcaption>Ce que D2 reçoit à chaque étage.</figcaption></figure>
<div class="tbl"><table><tr><th>Poteau D2, en kN</th><th>BAEL 91 : G</th><th>Q</th><th>Eurocode 2 : G</th><th>Q</th></tr>
<tr><td>Toit, par la poutre P2</td><td class="n">120,5</td><td class="n">19,2</td><td class="n">135,3</td><td class="n">23,2</td></tr>
<tr><td>Plancher du R+2, par P2</td><td class="n">94,8</td><td class="n">21,7</td><td class="n">98,7</td><td class="n">25,0</td></tr>
<tr><td>Plancher du R+1, par P2</td><td class="n">94,8</td><td class="n">21,7</td><td class="n">98,7</td><td class="n">25,0</td></tr>
<tr><td>Murs de l'axe D, 2 niveaux</td><td class="n">55,2</td><td class="n">0</td><td class="n">55,2</td><td class="n">0</td></tr>
<tr><td>Escalier et sol de la gaine, 2 niveaux</td><td class="n">51,7</td><td class="n">15,3</td><td class="n">51,7</td><td class="n">15,3</td></tr>
<tr><td>Chaînages et poteau, 3 niveaux</td><td class="n">32,3</td><td class="n">0</td><td class="n">32,3</td><td class="n">0</td></tr>
<tr><td><b>Au pied du poteau</b></td><td class="n"><b>449,4</b></td><td class="n"><b>78,0</b></td><td class="n"><b>471,9</b></td><td class="n"><b>88,4</b></td></tr></table></div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>Murs, par niveau : hauteur 3,06 − 0,30 = 2,76 m, sur 2,00 m de chaque côté. 2,70 × 2,76 × 2 + 2,30 × 2,76 × 2 = <b>27,6 kN</b>.</li>
<li>Chaînage : 0,20 × 0,30 × 25 × 4,00 = 6,0 kN. Poteau : 0,25 × 0,25 × 3,06 × 25 = 4,8 kN.</li>
<li>BAEL 91 : N<sub>u</sub> = 1,35 × 449,4 + 1,5 × 78,0 = <b>723,6 kN</b>. En service : 449,4 + 78,0 = <b>527,4 kN</b>, environ 53 tonnes.</li>
<li>Eurocode 2 : N<sub>Ed</sub> = 1,35 × 471,9 + 1,5 × 88,4 = <b>769,7 kN</b>.</li></ol></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep08-charges-par-niveau.svg" alt="Barres horizontales : le toit apporte 150 kN, le plancher du R+2 187 kN, le plancher du R+1 191 kN, soit 527 kN au pied"><figcaption>Charges de service G + Q, BAEL 91.</figcaption></figure>
<div class="tbl"><table><tr><th>À la rupture, en kN</th><th>B2</th><th>C2</th><th>D2</th></tr><tr><td>BAEL 91</td><td class="n">646,1</td><td class="n">591,3</td><td class="n"><b>723,6</b></td></tr><tr><td>Eurocode 2</td><td class="n">721,9</td><td class="n">631,5</td><td class="n"><b>769,7</b></td></tr></table></div>
<div class="col"><p><b>Pourquoi deux résultats ?</b> Une poutre continue appuie plus fort sur ses appuis intérieurs. Le BAEL le traduit par des majorations toutes faites, 15 % pour les poutrelles à deux travées et 10 % pour la poutre (B.6.2,11). Pour l'Eurocode 2, nous calculons la poutre continue et nous plaçons Q sur les travées qui font le plus de mal. L'écart sur D2 est de 6 %.</p></div>'''),
dict(id='escalier', toc='Escalier et débords', titre='L\'escalier, le balcon et les casquettes', html='''<div class="col"><p>La <b>paillasse</b> est la dalle inclinée sous les marches. Chez nous, elle fait 15 cm et porte d'un seul tenant avec le palier de repos, de la façade à la poutre PH : 3,585 m.</p></div>
<div class="calc"><span>Exemple de calcul : 1 mètre de large d'escalier</span><ol>
<li>Volée : 0,15 × 25 / 0,846 (la pente) + 0,17 / 2 × 25 (les marches) + 1,30 (revêtement, enduit) = 7,86 kN/m².</li>
<li>À la rupture : 1,35 × 7,86 + 1,5 × 2,50 = 14,36 kN/m. Palier : 1,35 × 5,05 + 3,75 = 10,57 kN/m.</li>
<li>Réaction sur PH : R = (10,57 × 1,325² / 2 + 14,36 × 2,26 × 2,455) / 3,585 = 24,8 kN.</li>
<li>Moment le plus fort : R² / (2 × 14,36) = <b>21,4 kN·m</b>.</li>
<li>Acier nécessaire : 4,16 cm² par mètre au BAEL 91, 4,12 à l'Eurocode 2. Avec un <b>HA10 tous les 18 cm</b>, on en met 4,36. Le compte est bon des deux côtés.</li></ol></div>
<div class="col"><p style="margin-top:18px">La poutre <b>PH</b>, de 20 × 40 cm, reçoit deux volées au premier étage : 51,9 kN·m, avec le bord de la dalle de la gaine. Il lui faut 3,7 cm², donc <b>2 HA16</b>, dans les deux règlements.</p>
<p>Le balcon et les casquettes sont en <b>porte-à-faux</b> : tenus d'un seul côté. Le haut est tiré, donc l'acier se met <b>en haut</b>.</p></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep08-porte-a-faux.svg" alt="Coupe du balcon avec l'acier en haut prolongé dans le plancher, et coupe de la casquette avec l'acier ancré dans la poutre"><figcaption>Une barre posée en bas ne retiendrait rien.</figcaption></figure>
<div class="tbl"><table><tr><th>Pour 1 m de large</th><th>Balcon, 1,20 m</th><th>Casquette, 0,80 m</th></tr>
<tr><td>Épaisseur</td><td class="n">18 cm</td><td class="n">10 cm</td></tr><tr><td>Moment</td><td class="n">14,2 kN·m</td><td class="n">2,5 kN·m</td></tr>
<tr><td>Acier nécessaire, BAEL 91 et Eurocode 2</td><td class="n">2,3 cm²</td><td class="n">0,9 cm²</td></tr><tr><td>Notre choix</td><td class="n">HA10 tous les 20 cm</td><td class="n">HA8 tous les 20 cm</td></tr></table></div>
<div class="note"><b>Face à l'air salin :</b> sur la côte, nous gardons 5 cm de béton autour de l'acier du balcon et des casquettes (BAEL, A.7.1). La barre descend, son bras de levier raccourcit : le balcon demande alors 2,7 cm² et la casquette 1,3 cm². C'est pour cela que nous mettons plus que le minimum.</div>'''),
dict(id='vent', toc='Le vent', titre='Attacher la maison contre le vent', html='''<div class="col"><p>Le poids descend, mais le vent pousse de côté et aspire vers le haut. Les façades et le toit doivent donc être <b>attachés</b>, pas seulement posés.</p><ul class="lst">
<li><b>Une ceinture à chaque plancher.</b> Les poutres et les chaînages font le tour de la maison sans interruption. L'Eurocode 2 demande qu'elle résiste à 70 kN au moins (9.10.2.2) : il faut 70 / 50 = 1,4 cm², soit 2 HA10 continus et bien ancrés dans les angles. Le BAEL demande 0,5 cm² d'acier par mètre de plancher relié (B.4).</li>
<li><b>Le toit en béton pèse près de 600 kg/m².</b> C'est lourd à porter, mais c'est un avantage contre le vent. L'acrotère, le muret autour du toit, se coule avec des aciers qui sortent de la dalle.</li>
<li><b>Le claustra, les lames de bois et le cadre de pierre</b> sont les pièces les plus exposées. Chacune se fixe au béton à chaque étage, avec des attaches inoxydables.</li></ul></div>'''),
dict(id='limites', toc='À améliorer', titre='Ce qui va moins bien dans notre plan', html='''<div class="col"><ul class="lst">
<li><b>La poutre PH arrive à côté du poteau.</b> Elle s'appuie sur le chaînage de l'axe D, à 41 cm de D2. Ce chaînage devient une vraie poutre : il porte un mur et l'escalier, il se calcule comme tel.</li>
<li><b>Le palier de repos est entre deux étages.</b> Il lui faut sa propre poutre derrière le claustra, de D1 à E1, à +1,53 m et à +4,59 m. Elle reçoit environ 37 kN·m : une section de 20 × 40 cm suffit, comme pour PH. Elle est en pointillé sur le plan de coffrage.</li>
<li><b>La façade sud est très ouverte :</b> 10,1 m de baies sur 15,45 m. Dans ce sens, ce sont la façade nord et les murs de la file 2 qui empêchent la maison de pencher. Ces murs ne sont donc pas des cloisons : on ne les enlève pas plus tard.</li>
<li><b>La casquette est sous le plancher.</b> Elle essaie de tordre la poutre P3. Pour la plus longue, 2,70 m, cela fait 6,7 kN·m à ajouter au calcul de cette poutre.</li></ul></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Une trame d'abord</h3><p>Des travées égales et des poteaux superposés, dès le premier plan.</p></li>
<li><b>2</b><h3>On suit la charge</h3><p>Plancher, poutre, poteau, semelle, sol : chaque étape s'ajoute à la précédente.</p></li>
<li><b>3</b><h3>On se méfie de l'escalier</h3><p>D2 porte 724 kN au BAEL 91 et 770 kN à l'Eurocode 2. Les épisodes 9, 10 et 11 partent de là.</p></li></ol>'''),
],
sources=[
("Règles BAEL 91 révisées 99, fascicule 62, titre I : articles A.7.1 (enrobage), B.4 (chaînages), B.6.2,11 (transmission des charges), B.8.2 (combinaisons)", None),
("EN 1992-1-1:2004, Eurocode 2, partie 1-1 : sections 6.1 (flexion) et 9.10 (chaînages)", None),
("Luis Furushio, Graphic Guide to Residential Design, 2024 : l'ordre de travail, des bulles aux murs et aux poteaux, p. 4 à 9", None),
("Calculs : script Core & Nexus de la série, équation des trois moments et descente de charges des 15 poteaux", None)],
liens=_L,
fichiers=['plans/S01-coffrage.svg', 'plans/S01-coffrage.pdf'],
rendus={'ep08-ossature': ("Le squelette en béton de la maison, sans murs : poteaux, poutres, planchers et escalier", "Le squelette seul : 15 poteaux, trois planchers, un escalier.")},
image=dict(figure='figures/ep08-charges-par-niveau.svg', points=["15 poteaux, trame 3,80 × 4,00 m", "D2 porte 724 kN au BAEL 91", "770 kN à l'Eurocode 2"]),
post=dict(citation="On fait la science avec des faits comme une maison avec des pierres ; mais une accumulation de faits n'est pas plus une science qu'un tas de pierres n'est une maison.", original="", auteur="Henri Poincaré", qualite="mathématicien, physicien et ingénieur des Mines français",
 source="La Science et l'Hypothèse, Flammarion, 1902, p. 168", url_source="https://fr.wikiquote.org/wiki/Henri_Poincar%C3%A9", traduit=False, langue="français",
 texte="📐 *Série · Concevoir un R+2* (épisode 8 sur 16)\n\n*Comment le poids de la maison descend-il jusqu'au sol ?*\n\n🏠 15 poteaux bien alignés, du toit aux fondations\n⚖️ un plancher pèse environ 500 kg par m², sans les habitants\n❗ le poteau le plus chargé n'est pas celui du milieu : c'est celui de l'escalier\n\nBAEL 91 : 724 kN. Eurocode 2 : 770 kN. On suit la charge, niveau par niveau.\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/08-trame-et-descente-de-charges/"),
en=dict(
titre="Structural grid and load take-down",
question="How does the weight of the house reach the ground?",
chapo="A house stands up if every kilo has a path to the ground. We set out the columns, weigh the floors, then follow the load level by level down to the most heavily loaded column. Surprise: it is not the one in the middle.",
hero_svg=_hero("Simple section of a three-storey house: the floor loads travel down column D2, next to the staircase, to its footing", ("the weight of the floors", "ground", "the footing")).replace('>R+2<', '>second<').replace('>R+1<', '>first<'),
sections=[
dict(id='trame', toc='The grid', titre='Columns from the very first version of the plan', html='''<div class="col def"><p>The <b>grid</b> is the set of lines on which the columns stand. Our method comes down to one rule: columns and beams are in the plan <b>from the first version</b>, not added at the end. Otherwise a column ends up in front of a door or in the middle of the living room.</p></div>
<div class="tbl"><table><tr><th>Item</th><th>Our choice</th><th>Origin</th></tr>
<tr><td>Gridlines A to E, west to east</td><td class="n">4 bays of 3.80 m</td><td>project method: a simple grid</td></tr>
<tr><td>Gridlines 1, 2, 3, south to north</td><td class="n">2 bays of 4.00 m</td><td>project method</td></tr>
<tr><td>Columns</td><td class="n">15, each 25 × 25 cm</td><td>checked in episode 10</td></tr>
<tr><td>Storey height</td><td class="n">3.06 m</td><td>18 risers of 17 cm (episode 6)</td></tr></table></div>
<div class="col"><ul class="lst">
<li><b>Equal bays.</b> The same beams, the same formwork, fewer mistakes on site.</li>
<li><b>Columns stacked one above the other.</b> The second-floor column stands exactly on the first-floor one, then on the ground-floor one. An offset column would need a beam to carry it: deeper and more expensive.</li>
<li><b>The price to pay.</b> A 25 cm column is thicker than our 10 or 15 cm partitions: it sticks out 5 to 8 cm into the room. And under the beams there is 2.61 m of headroom instead of 2.81 m.</li></ul></div>
{{rendu:ep08-ossature}}'''),
dict(id='coffrage', toc='The formwork plan', titre='The skeleton, part by part', html='''<div class="col"><p>The <b>formwork plan</b> shows the concrete alone, without walls or furniture. It is the drawing for the mason and the formwork carpenter.</p></div>
<figure class="fig plan"><img src="/serie-r-plus-2/plans/S01-coffrage.svg" alt="Formwork plan: 15 columns, beams P1, P2 and P3 running west to east, tie beams running south to north, stairwell, balcony and canopies"><figcaption>Formwork plan of the first and second floors. Column D2 is circled.</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/S01-coffrage.pdf"><b>Formwork plan (A3 PDF)</b><span>Scale 1/80</span></a><a href="/serie-r-plus-2/calculs/r-plus-2-calculs.xlsx"><b>Calculation workbook (Excel)</b><span>Live formulas, in French</span></a></div>
<div class="col"><ul class="lst">
<li><b>The 16 + 4 floor.</b> Ribs span south to north, 16 cm hollow blocks fill the gaps, a 4 cm topping covers everything. It is light and easy to find. In return, it needs props and a carefully cast topping.</li>
<li><b>Beams P1, P2 and P3</b>, 20 × 40 cm, carry the ribs.</li>
<li><b>Tie beams</b>, 20 × 30 cm, link the columns from south to north and carry the walls.</li>
<li><b>Landing beam PH</b>, 20 × 40 cm, receives the staircase.</li></ul></div>'''),
dict(id='chemin', toc='The load path', titre='The load path', html='''<figure class="fig"><img src="/serie-r-plus-2/figures/ep08-chemin-des-charges.svg" alt="Perspective view of a floor, a beam, a column and a footing, with six numbered arrows"><figcaption>From floor to ground, the load skips no step.</figcaption></figure>
<div class="img"><span>Picture to remember</span><p>Load is like water: it follows the slope you give it. Forget one part, and it finds its own way, through a crack.</p></div>'''),
dict(id='charges', toc='The weights', titre='How much does a square metre weigh?', html='''<div class="col"><p>Loads fall into two families. <b>G</b>, permanent loads: everything that does not move. <b>Q</b>, imposed loads: people, furniture, maintenance. One kN (kilonewton) weighs about 100 kg.</p></div>
<div class="tbl"><table><tr><th>In kN/m²</th><th>Floor</th><th>Flat roof</th></tr>
<tr><td>16 + 4 floor</td><td class="n">2.85</td><td class="n">2.85</td></tr>
<tr><td>Screed and tiles</td><td class="n">1.00</td><td class="n">0</td></tr>
<tr><td>Screed to falls, waterproofing, gravel</td><td class="n">0</td><td class="n">1.76 + 0.12 + 0.80</td></tr>
<tr><td>Ceiling render</td><td class="n">0.30</td><td class="n">0.30</td></tr>
<tr><td>Light partitions, on average</td><td class="n">1.00</td><td class="n">0</td></tr>
<tr><td><b>Total G</b></td><td class="n"><b>5.15</b></td><td class="n"><b>5.83</b></td></tr>
<tr><td><b>Total Q</b></td><td class="n"><b>1.50</b></td><td class="n"><b>1.00</b></td></tr></table></div>
<div class="col"><ul class="lst"><li><b>Other imposed loads:</b> 2.50 kN/m² on the stairs, 3.50 kN/m² on the balcony, where people crowd together on party days.</li>
<li><b>Heavy walls are counted separately:</b> 2.70 kN per m² of rendered 20 cm wall, 2.30 for 15 cm.</li>
<li><b>Our assumptions:</b> reinforced concrete at 25 kN/m³, roof used for maintenance only. Both codes use the same combination at the ultimate limit state: 1.35 G + 1.5 Q.</li></ul></div>'''),
dict(id='descente', toc='Column D2', titre='The most loaded column is not the middle one', html='''<div class="col"><p>We would expect the maximum at B2 or C2, which have floor on all four sides. D2 has only three quarters of a floor, because the staircase takes the fourth. And yet it wins: it also carries a 20 cm wall, a 15 cm wall, a share of the stairs and the edge of the shaft slab.</p></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep08-surface-d2.svg" alt="Plan around column D2: 11.4 m² of floor carried, two heavy walls on gridline D, landing beam PH bringing the staircase"><figcaption>What D2 receives at each floor.</figcaption></figure>
<div class="tbl"><table><tr><th>Column D2, in kN</th><th>BAEL 91: G</th><th>Q</th><th>Eurocode 2: G</th><th>Q</th></tr>
<tr><td>Roof, through beam P2</td><td class="n">120.5</td><td class="n">19.2</td><td class="n">135.3</td><td class="n">23.2</td></tr>
<tr><td>Second floor, through P2</td><td class="n">94.8</td><td class="n">21.7</td><td class="n">98.7</td><td class="n">25.0</td></tr>
<tr><td>First floor, through P2</td><td class="n">94.8</td><td class="n">21.7</td><td class="n">98.7</td><td class="n">25.0</td></tr>
<tr><td>Walls on gridline D, 2 levels</td><td class="n">55.2</td><td class="n">0</td><td class="n">55.2</td><td class="n">0</td></tr>
<tr><td>Staircase and shaft floor, 2 levels</td><td class="n">51.7</td><td class="n">15.3</td><td class="n">51.7</td><td class="n">15.3</td></tr>
<tr><td>Tie beams and column, 3 levels</td><td class="n">32.3</td><td class="n">0</td><td class="n">32.3</td><td class="n">0</td></tr>
<tr><td><b>At the foot of the column</b></td><td class="n"><b>449.4</b></td><td class="n"><b>78.0</b></td><td class="n"><b>471.9</b></td><td class="n"><b>88.4</b></td></tr></table></div>
<div class="calc"><span>Worked example</span><ol>
<li>Walls, per level: height 3.06 − 0.30 = 2.76 m, over 2.00 m each side. 2.70 × 2.76 × 2 + 2.30 × 2.76 × 2 = <b>27.6 kN</b>.</li>
<li>Tie beam: 0.20 × 0.30 × 25 × 4.00 = 6.0 kN. Column: 0.25 × 0.25 × 3.06 × 25 = 4.8 kN.</li>
<li>BAEL 91: N<sub>u</sub> = 1.35 × 449.4 + 1.5 × 78.0 = <b>723.6 kN</b>. In service: 449.4 + 78.0 = <b>527.4 kN</b>, about 53 tonnes.</li>
<li>Eurocode 2: N<sub>Ed</sub> = 1.35 × 471.9 + 1.5 × 88.4 = <b>769.7 kN</b>.</li></ol></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep08-charges-par-niveau.svg" alt="Horizontal bars: the roof brings 150 kN, the second floor 187 kN, the first floor 191 kN, 527 kN in total at the foot"><figcaption>Service loads G + Q, BAEL 91.</figcaption></figure>
<div class="tbl"><table><tr><th>Ultimate load, in kN</th><th>B2</th><th>C2</th><th>D2</th></tr><tr><td>BAEL 91</td><td class="n">646.1</td><td class="n">591.3</td><td class="n"><b>723.6</b></td></tr><tr><td>Eurocode 2</td><td class="n">721.9</td><td class="n">631.5</td><td class="n"><b>769.7</b></td></tr></table></div>
<div class="col"><p><b>Why two results?</b> A continuous beam presses harder on its inner supports. BAEL accounts for this with ready-made increases, 15% for two-span ribs and 10% for the beam (B.6.2,11). For Eurocode 2, we analyse the continuous beam and place Q on the spans where it does most harm. The gap on D2 is 6%.</p></div>'''),
dict(id='escalier', toc='Stairs and overhangs', titre='The staircase, the balcony and the canopies', html='''<div class="col"><p>The <b>waist slab</b> is the sloping slab under the steps. Ours is 15 cm thick and spans in one piece with the half landing, from the front wall to beam PH: 3.585 m.</p></div>
<div class="calc"><span>Worked example: a 1 metre strip of staircase</span><ol>
<li>Flight: 0.15 × 25 / 0.846 (the slope) + 0.17 / 2 × 25 (the steps) + 1.30 (finishes, render) = 7.86 kN/m².</li>
<li>Ultimate: 1.35 × 7.86 + 1.5 × 2.50 = 14.36 kN/m. Landing: 1.35 × 5.05 + 3.75 = 10.57 kN/m.</li>
<li>Reaction on PH: R = (10.57 × 1.325² / 2 + 14.36 × 2.26 × 2.455) / 3.585 = 24.8 kN.</li>
<li>Largest moment: R² / (2 × 14.36) = <b>21.4 kN·m</b>.</li>
<li>Steel required: 4.16 cm² per metre to BAEL 91, 4.12 to Eurocode 2. With one <b>T10 every 18 cm</b>, we provide 4.36. Both codes are satisfied.</li></ol></div>
<div class="col"><p style="margin-top:18px">Beam <b>PH</b>, 20 × 40 cm, receives two flights at first-floor level: 51.9 kN·m, including the edge of the shaft slab. It needs 3.7 cm², so <b>2 T16</b>, under both codes.</p>
<p>The balcony and the canopies are <b>cantilevers</b>: held on one side only. The top is in tension, so the steel goes <b>at the top</b>.</p></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep08-porte-a-faux.svg" alt="Section through the balcony with top steel running on into the floor, and section through the canopy with steel anchored in the beam"><figcaption>A bar placed at the bottom would hold nothing.</figcaption></figure>
<div class="tbl"><table><tr><th>Per metre width</th><th>Balcony, 1.20 m</th><th>Sun shade, 0.80 m</th></tr>
<tr><td>Thickness</td><td class="n">18 cm</td><td class="n">10 cm</td></tr><tr><td>Moment</td><td class="n">14.2 kN·m</td><td class="n">2.5 kN·m</td></tr>
<tr><td>Steel required, BAEL 91 and Eurocode 2</td><td class="n">2.3 cm²</td><td class="n">0.9 cm²</td></tr><tr><td>Our choice</td><td class="n">T10 every 20 cm</td><td class="n">T8 every 20 cm</td></tr></table></div>
<div class="note"><b>Facing salty air:</b> near the coast, we keep 5 cm of concrete around the steel of the balcony and the canopies (BAEL, A.7.1). The bar sits lower and its lever arm shortens: the balcony then needs 2.7 cm² and the canopy 1.3 cm². That is why we provide more than the minimum.</div>'''),
dict(id='vent', toc='The wind', titre='Tying the house down against the wind', html='''<div class="col"><p>Weight goes down, but wind pushes sideways and sucks upwards. The façades and the roof must therefore be <b>tied</b>, not just laid in place.</p><ul class="lst">
<li><b>A belt at every floor.</b> Beams and tie beams run right round the house without a break. Eurocode 2 asks this belt to resist at least 70 kN (9.10.2.2): 70 / 50 = 1.4 cm², that is 2 continuous T10 well anchored at the corners. BAEL asks for 0.5 cm² of steel per metre of floor tied (B.4).</li>
<li><b>The concrete roof weighs nearly 600 kg/m².</b> That is heavy to carry, but an advantage against the wind. The parapet around the roof is cast with bars coming out of the slab.</li>
<li><b>The terracotta screen, the timber slats and the stone frame</b> are the most exposed parts. Each is fixed to the concrete at every floor, with stainless fixings.</li></ul></div>'''),
dict(id='limites', toc='To improve', titre='What works less well in our plan', html='''<div class="col"><ul class="lst">
<li><b>Beam PH lands beside the column.</b> It rests on the tie beam of gridline D, 41 cm from D2. That tie beam becomes a real beam: it carries a wall and the stairs, and is designed as such.</li>
<li><b>The half landing sits between two floors.</b> It needs its own beam behind the terracotta screen, from D1 to E1, at +1.53 m and +4.59 m. It takes about 37 kN·m: a 20 × 40 cm section is enough, as for PH. It is dashed on the formwork plan.</li>
<li><b>The south façade is very open:</b> 10.1 m of openings out of 15.45 m. In that direction, the north façade and the walls on gridline 2 keep the house from leaning. These walls are not partitions: they must not be removed later.</li>
<li><b>The canopy sits below the floor.</b> It tries to twist beam P3. For the longest one, 2.70 m, that means 6.7 kN·m to add to the design of this beam.</li></ul></div>'''),
dict(id='retenir', toc='Key points', titre='Key points', html='''<ol class="steps">
<li><b>1</b><h3>Grid first</h3><p>Equal bays and stacked columns, from the very first plan.</p></li>
<li><b>2</b><h3>Follow the load</h3><p>Floor, beam, column, footing, ground: each step adds to the one before.</p></li>
<li><b>3</b><h3>Watch the staircase</h3><p>D2 carries 724 kN to BAEL 91 and 770 kN to Eurocode 2. Episodes 9, 10 and 11 start from there.</p></li></ol>'''),
],
sources=[
("BAEL 91 rules, revised 1999 (French concrete code, Fascicule 62, Titre I): clauses A.7.1 (cover), B.4 (ties), B.6.2,11 (load transfer), B.8.2 (combinations)", None),
("EN 1992-1-1:2004, Eurocode 2, part 1-1: sections 6.1 (bending) and 9.10 (tying systems)", None),
("Luis Furushio, Graphic Guide to Residential Design, 2024: the order of work, from bubbles to walls and columns, pp. 4 to 9", None),
("Calculations: Core & Nexus script for the series, three-moment equation and load take-down of the 15 columns", None)],
liens=[("Key concept: the cantilever", _L[0][1]), ("Key concept: lever arm and moment", _L[1][1]), ("Episode 7: services in the plan", _L[2][1]), ("Episode 9: beams", _L[3][1])],
rendus={'ep08-ossature': ("The concrete skeleton of the house, without walls: columns, beams, floors and staircase", "The skeleton alone: 15 columns, three floors, one staircase.")},
))
