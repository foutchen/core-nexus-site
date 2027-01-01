# -*- coding: utf-8 -*-
def _hero(alt, t):
    return f'''<svg viewBox="0 0 480 360" role="img" aria-label="{alt}"><defs><marker id="e10f" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<path class="ln thick" d="M20 306H460"/>
<rect x="44" y="196" width="28" height="110" class="bx"/><path class="lc" d="M58 130V186" marker-end="url(#e10f)"/><text x="58" y="340" class="sk" text-anchor="middle">{t[0]}</text>
<path class="bx" d="M166 82C166 130 214 150 214 194C214 238 166 258 166 306H188C188 258 236 238 236 194C236 150 188 130 188 82Z"/><path class="lc" d="M177 20V72" marker-end="url(#e10f)"/><path class="ln dash" d="M177 82V306"/><text x="196" y="340" class="sk" text-anchor="middle">{t[1]}</text>
<rect x="316" y="82" width="120" height="120" class="bx"/><rect x="332" y="98" width="88" height="88" class="lc"/><circle cx="341" cy="107" r="7" class="fi"/><circle cx="411" cy="107" r="7" class="fi"/><circle cx="341" cy="177" r="7" class="fi"/><circle cx="411" cy="177" r="7" class="fi"/>
<text x="376" y="62" class="sk c" text-anchor="middle">{t[2]}</text><text x="376" y="232" class="sk" text-anchor="middle">25 × 25 cm</text><text x="376" y="262" class="sk sm" text-anchor="middle">{t[3]}</text>
</svg>'''
EP = dict(
num=10, slug='10-poteaux-bael-eurocode-2', pole=1,
titre="Les poteaux : BAEL 91 et Eurocode 2",
question="Pourquoi un poteau court peut-il quand même flamber ?",
chapo="Le poteau D2 doit pouvoir porter plus de 70 tonnes sur un carré de 25 cm. Il pourrait s'écraser, mais aussi plier sur le côté : c'est le flambement. On vérifie les deux dangers avec les deux règlements, puis on dessine ses quatre barres et ses cadres.",
hero_svg=_hero("Un poteau court reste droit, un poteau haut et mince plie sur le côté, et la coupe d'un poteau avec quatre barres et un cadre", ("court", "élancé", "le poteau D2", "4 barres, 1 cadre fermé")),
sections=[
dict(id='donnees', toc='Le poteau', titre='Le poteau D2, au rez-de-chaussée', html='''<div class="col def"><p>D2 est à côté de l'escalier. L'épisode 8 a montré que c'est le plus chargé de la maison. On le vérifie tout en bas, là où les trois niveaux s'additionnent.</p></div>
<div class="tbl"><table><tr><th>Donnée</th><th>Valeur</th><th>Origine</th></tr>
<tr><td>Section</td><td class="n">25 × 25 cm</td><td>choix, vérifié ici</td></tr>
<tr><td>Hauteur pour le BAEL, de plancher à plancher</td><td class="n">3,06 m</td><td>B.8.3,1</td></tr>
<tr><td>Hauteur pour l'Eurocode 2, sous la poutre</td><td class="n">3,06 − 0,40 = 2,66 m</td><td>5.8.3.2</td></tr>
<tr><td>Charge au BAEL 91</td><td class="n">723,6 kN</td><td>épisode 8</td></tr>
<tr><td>Charge à l'Eurocode 2</td><td class="n">769,7 kN</td><td>épisode 8</td></tr></table></div>
<div class="col"><p><b>Nos hypothèses :</b> béton de 25 MPa, acier de 500 MPa. Les murs en parpaings bien remplis empêchent la maison de pencher : elle est <b>contreventée</b>.</p></div>
{{rendu:ep10-poteau}}'''),
dict(id='flambement', toc='Le flambement', titre='Le flambement, avec une règle d\'écolier', html='''<div class="col"><p>Posez une règle plate debout et appuyez dessus. Elle ne s'écrase pas : elle se courbe d'un coup. C'est le <b>flambement</b>. Coupez-la en deux, elle devient bien plus difficile à faire plier. Deux choses comptent : la longueur et l'épaisseur.</p></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep10-flambement.svg" alt="Le même poteau de 25 cm : à 3,06 m il porte 795 kN, à 6,12 m il n'en porte plus que 455"><figcaption>Deux fois plus haut, le même poteau ne suffirait plus.</figcaption></figure>
<div class="calc"><span>Exemple de calcul : l'élancement</span><ol>
<li>Les poutres et les fondations retiennent les deux bouts du poteau. Il plie donc comme un poteau plus court : 0,7 fois sa hauteur (BAEL, B.8.3,31). l<sub>f</sub> = 0,7 × 3,06 = <b>2,14 m</b>.</li>
<li>L'élancement compare cette longueur à l'épaisseur : λ = l<sub>f</sub> × √12 / 0,25 = 2,142 × 3,464 / 0,25 = <b>29,7</b>.</li></ol></div>
<div class="img"><span>L'image à retenir</span><p>Un poteau court peut quand même flamber, car rien n'est parfait : il est toujours un peu de travers, et la charge jamais tout à fait au centre. Ce petit écart suffit à le faire plier un peu. On le compte, même quand il est petit.</p></div>'''),
dict(id='bael', toc='Au BAEL', titre='Au BAEL 91 : un coefficient qui résume tout', html='''<div class="col"><p>Le BAEL suppose que la charge est au centre, puis enlève une part de résistance avec un coefficient α, qui tient compte du flambement et des petits défauts (B.8.4,1).</p></div>
<div class="eq">N<sub>u,lim</sub> = α [ B<sub>r</sub> f<sub>c28</sub> / (0,9 × 1,5) + A f<sub>e</sub> / 1,15 ]</div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>α = 0,85 / (1 + 0,2 × (29,7 / 35)²) = 0,743. La charge arrive avant que le béton ait 90 jours : on divise par 1,10, soit <b>0,676</b>.</li>
<li>Béton : on retire 1 cm sur chaque face. B<sub>r</sub> = 0,23 × 0,23 = 0,0529 m². Il porte 0,0529 × 25 / 1,35 = 0,980 MN = 979,6 kN.</li>
<li>Il faudrait 723,6 / 0,676 = 1 071 kN : le béton seul n'y arrive pas tout à fait. Il manque 91 kN, soit 2,1 cm² d'acier.</li>
<li>Mais le minimum (A.8.1) est plus fort : 4 cm² par mètre de tour, et le tour fait 1,00 m, soit 4,0 cm². On met <b>4 HA12</b>, 4,52 cm².</li>
<li>Capacité : 0,676 × (979,6 + 4,52 × 43,48) = <b>794,6 kN</b>, pour 723,6 demandés <span class="ok">OK</span>. Le poteau travaille à 91 %.</li>
</ol></div>'''),
dict(id='ec2', toc="À l'Eurocode 2", titre="À l'Eurocode 2 : de combien la charge est-elle décalée ?", html='''<div class="col"><p>L'Eurocode 2 raconte l'histoire autrement. Il calcule les décalages un par un, en tire un moment, et vérifie que la section résiste à l'effort <b>et</b> au moment ensemble.</p></div>
<ol class="meth">
<li><b>Faut-il compter le flambement ?</b><p>n = 0,7697 / (0,0625 × 16,67) = 0,74. Élancement limite (5.8.3.1) : 20 × 0,7 × 1,1 × 0,7 / √0,74 = 12,5. Nous sommes à 25,8 : oui.</p></li>
<li><b>Le défaut de pose</b><p>l<sub>0</sub> / 400 = 1 862 / 400 = <b>4,7 mm</b> (5.2).</p></li>
<li><b>La courbure sous charge, ou « second ordre »</b><p>Le poteau plie un peu, donc la charge se décale, donc il plie encore. Le béton qui se tasse avec le temps ajoute sa part. Méthode de la courbure (5.8.8) : 1/r = 0,57 × 1,44 × 0,00217 / (0,45 × 0,208) = 0,0191 par mètre, puis e<sub>2</sub> = 0,0191 × 1,862² / 10 = <b>6,6 mm</b>.</p></li>
<li><b>Le minimum imposé</b><p>4,7 + 6,6 = 11,3 mm. Mais le règlement demande au moins 20 mm (6.1). M<sub>Ed</sub> = 769,7 × 0,020 = <b>15,4 kN·m</b>.</p></li>
<li><b>La résistance</b><p>Avec 4 HA12 et 769,7 kN de charge, la section tient encore M<sub>Rd</sub> = <b>38,2 kN·m</b> <span class="ok">OK</span>. Le poteau travaille à 40 % en flexion.</p></li></ol>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep10-excentricites.svg" alt="Barres comparant les décalages calculés, 11,3 mm, au minimum imposé de 20 mm, puis le moment demandé, 15,4, à la résistance, 38,2 kN·m"><figcaption>Le minimum de 20 mm l'emporte sur le décalage calculé.</figcaption></figure>
<div class="col"><p><b>À quoi sert la réserve ?</b> La poutre P2 est deux fois plus chargée à l'ouest de D2 qu'à l'est. Elle pousse un peu le poteau de travers, d'environ 6 kN·m. Même en ajoutant tout, on reste vers 15 kN·m, loin des 38.</p></div>'''),
dict(id='cadres', toc='Barres et cadres', titre='Quatre barres, et des cadres pour les tenir', html='''<figure class="fig"><img src="/serie-r-plus-2/figures/ep10-cadres.svg" alt="Élévation du poteau D2 : cadres tous les 14 cm en pied et en tête, tous les 24 cm au milieu ; sans cadre, la barre sort du béton"><figcaption>Les cadres empêchent les barres de flamber à leur tour.</figcaption></figure>
<div class="col"><p>Une barre de 12 mm est elle-même un poteau très mince. Sans cadre, elle plie vers l'extérieur et fait sauter le béton. Chaque cadre la retient.</p></div>
<div class="duo"><div><h3><span class="tg">BAEL 91</span> A.8.1,3</h3><div class="eq">min (15 × 1,2 ; 40 ; 25 + 10) = <b>18 cm</b></div><p>Et au moins 3 cadres sur la longueur où les barres se recouvrent.</p></div>
<div><h3><span class="tg">Eurocode 2</span> 9.5.3</h3><div class="eq">min (20 × 1,2 ; 25 ; 40) = <b>24 cm</b></div><p>Et 0,6 × 24 = 14 cm près des poutres et des planchers.</p></div></div>
<figure class="fig plan"><img src="/serie-r-plus-2/plans/F10-ferraillage-poteau.svg" alt="Ferraillage du poteau D2 au rez-de-chaussée, élévation et coupe"><figcaption>Le ferraillage du rez-de-chaussée, version Eurocode 2.</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/F10-ferraillage-poteau.pdf"><b>Ferraillage du poteau (PDF A3)</b><span>Sans échelle</span></a><a href="/serie-r-plus-2/calculs/r-plus-2-calculs.xlsx"><b>Classeur de calcul (Excel)</b><span>Formules actives</span></a></div>'''),
dict(id='etages', toc="D'étage en étage", titre='Des poteaux bien superposés', html='''<div class="col"><ul class="lst">
<li><b>L'un sur l'autre.</b> Le poteau du R+1 repose exactement sur celui du rez-de-chaussée. Un décalage de 20 mm seulement, c'est déjà tout le moment calculé plus haut. Après chaque étage, on vérifie l'aplomb.</li>
<li><b>Les barres se donnent la main.</b> Celles du bas dépassent du plancher de <b>60 cm</b>, soit 50 fois leur diamètre. Celles du haut se posent à côté : c'est le <b>recouvrement</b>. Le BAEL demanderait au moins 36 cm pour des barres toujours comprimées (A.6.1,24). Nous gardons une marge, car c'est l'endroit où l'on se trompe le plus.</li>
<li><b>La même section partout.</b> Au R+2, D2 ne porte plus que le toit : 25 × 25 cm est alors trop. Mais le même coffrage sert à tous les niveaux, et l'alignement est plus facile.</li></ul></div>'''),
dict(id='chantier', toc='Chantier et limites', titre='Sur le chantier, et les limites de notre poteau', html='''<div class="col"><ul class="lst">
<li><b>L'enrobage.</b> 3 cm, tenus par des cales. Pour les poteaux de façade touchés par l'air salin, 5 cm au BAEL (A.7.1).</li>
<li><b>Les cadres fermés</b>, avec les crochets repliés vers l'intérieur, et jamais « un sur deux pour aller plus vite ».</li>
<li><b>Le béton se coule par couches</b>, vibrées une à une. Un nid de cailloux au pied d'un poteau enlève bien plus de résistance qu'une barre oubliée.</li>
<li><b>Pas de saignée.</b> On ne creuse pas un poteau pour passer un tuyau ou une gaine électrique.</li></ul>
<p style="margin-top:16px"><b>Ce qui va moins bien chez nous :</b> au BAEL, D2 est utilisé à 91 %. Ajouter un étage un jour ne serait pas possible sans le renforcer. Si c'est un projet, 30 × 30 cm se décident maintenant : 5 cm de plus dans le mur, et un peu de béton.</p></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir : les deux règlements côte à côte', html='''<div class="tbl"><table><tr><th>Poteau D2</th><th>BAEL 91</th><th>Eurocode 2</th></tr>
<tr><td>Charge</td><td class="n">723,6 kN</td><td class="n">769,7 kN</td></tr>
<tr><td>Le flambement</td><td>un coefficient, 0,676</td><td>des décalages en mm</td></tr>
<tr><td>Vérification</td><td>794,6 kN possibles</td><td>38,2 kN·m possibles pour 15,4</td></tr>
<tr><td>Acier minimal</td><td class="n">4,0 cm²</td><td class="n">1,7 cm²</td></tr>
<tr><td>Barres</td><td>4 HA12</td><td>4 HA12</td></tr>
<tr><td>Cadres HA6</td><td>tous les 18 cm</td><td>24 cm, 14 cm aux bouts</td></tr></table></div>
<ol class="steps">
<li><b>1</b><h3>L'élancement d'abord</h3><p>Une longueur comparée à une épaisseur : 29,7 pour D2 au BAEL 91.</p></li>
<li><b>2</b><h3>Deux récits, un résultat</h3><p>Un coefficient ou des millimètres : les deux mènent à 4 HA12.</p></li>
<li><b>3</b><h3>Les cadres comptent autant</h3><p>Serrés en pied et en tête. À l'épisode 11, la charge arrive au sol.</p></li></ol>'''),
],
sources=[
("Règles BAEL 91 révisées 99, fascicule 62, titre I : articles A.6.1,24, A.7.1, A.8.1, B.8.2, B.8.3 et B.8.4", None),
("EN 1992-1-1:2004, Eurocode 2, partie 1-1 : sections 5.2, 5.8.3, 5.8.4, 5.8.8, 6.1, 9.5 et annexe B (fluage)", None),
("Calculs : script Core & Nexus de la série, descente de charges et vérification du poteau D2", None)],
liens=[("Concept clé : le flambement", "/concepts/flambement/"), ("Épisode 9 : les poutres", "/serie-r-plus-2/09-poutres-bael-eurocode-2/"), ("Épisode 11 : les fondations", "/serie-r-plus-2/11-fondations/")],
fichiers=['plans/F10-ferraillage-poteau.svg', 'plans/F10-ferraillage-poteau.pdf'],
rendus={'ep10-poteau': ("Poteau en chantier, coffrage ouvert d'un côté : quatre barres d'angle et des cadres", "Quatre barres, des cadres serrés en pied : le poteau avant le béton.")},
image=dict(figure='figures/ep10-flambement.svg', points=["Poteau D2 : 25 × 25 cm", "Élancement : 29,7 au BAEL 91", "4 HA12 dans les deux règlements"]),
post=dict(citation="Est-ce que les véritables conditions de la force ne sont pas toujours conformes aux conditions secrètes de l'harmonie ?", original="", auteur="Gustave Eiffel", qualite="ingénieur français, constructeur de la tour Eiffel",
 source="Réponse à la « Protestation des artistes », propos recueillis par Le Temps, 14 février 1887", url_source="https://lettresvolees.fr/queneau/documents/Dossier_Tour_Eiffel.pdf", traduit=False, langue="français",
 texte="📐 *Série · Concevoir un R+2* (épisode 10 sur 16)\n\n*Plus de 70 tonnes sur un carré de 25 cm : le poteau tient-il ?*\n\n📏 appuyez sur une règle debout : elle plie, elle ne s'écrase pas. C'est le flambement\n✅ BAEL 91 : il porte 795 kN, on lui en demande 724\n✅ Eurocode 2 : 20 mm de décalage imposés, et il reste de la marge\n🔩 dans les deux cas : 4 barres de 12 mm et des cadres\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/10-poteaux-bael-eurocode-2/"),
en=dict(
titre="Columns: BAEL 91 and Eurocode 2",
question="Why can even a short column buckle?",
chapo="Column D2 must be able to carry more than 70 tonnes on a 25 cm square. It could be crushed, but it could also bend sideways: that is buckling. We check both dangers with both codes, then draw its four bars and its links.",
hero_svg=_hero("A short column stays straight, a tall slender one bends sideways, and the section of a column with four bars and a link", ("short", "slender", "column D2", "4 bars, 1 closed link")),
sections=[
dict(id='donnees', toc='The column', titre='Column D2, on the ground floor', html='''<div class="col def"><p>D2 stands next to the staircase. Episode 8 showed that it is the most heavily loaded in the house. We check it at the very bottom, where the three levels add up.</p></div>
<div class="tbl"><table><tr><th>Item</th><th>Value</th><th>Origin</th></tr>
<tr><td>Section</td><td class="n">25 × 25 cm</td><td>choice, checked here</td></tr>
<tr><td>Height for BAEL, floor to floor</td><td class="n">3.06 m</td><td>B.8.3,1</td></tr>
<tr><td>Height for Eurocode 2, under the beam</td><td class="n">3.06 − 0.40 = 2.66 m</td><td>5.8.3.2</td></tr>
<tr><td>Load to BAEL 91</td><td class="n">723.6 kN</td><td>episode 8</td></tr>
<tr><td>Load to Eurocode 2</td><td class="n">769.7 kN</td><td>episode 8</td></tr></table></div>
<div class="col"><p><b>Our assumptions:</b> concrete at 25 MPa, steel at 500 MPa. Well-filled block walls keep the house from leaning: it is <b>braced</b>.</p></div>
{{rendu:ep10-poteau}}'''),
dict(id='flambement', toc='Buckling', titre='Buckling, with a school ruler', html='''<div class="col"><p>Stand a flat ruler on end and press on it. It is not crushed: it suddenly bows. That is <b>buckling</b>. Cut it in half and it becomes much harder to bend. Two things matter: length and thickness.</p></div>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep10-flambement.svg" alt="The same 25 cm column: at 3.06 m it carries 795 kN, at 6.12 m it carries only 455"><figcaption>Twice as tall, the same column would no longer be enough.</figcaption></figure>
<div class="calc"><span>Worked example: slenderness</span><ol>
<li>The beams and foundations hold both ends of the column. It therefore bends like a shorter one: 0.7 times its height (BAEL, B.8.3,31). l<sub>f</sub> = 0.7 × 3.06 = <b>2.14 m</b>.</li>
<li>Slenderness compares this length with the thickness: λ = l<sub>f</sub> × √12 / 0.25 = 2.142 × 3.464 / 0.25 = <b>29.7</b>.</li></ol></div>
<div class="img"><span>Picture to remember</span><p>Even a short column can buckle, because nothing is perfect: it is always slightly out of plumb, and the load is never quite central. That small offset is enough to bend it a little. We count it, even when it is small.</p></div>'''),
dict(id='bael', toc='BAEL', titre='BAEL 91: one coefficient sums it all up', html='''<div class="col"><p>BAEL assumes the load is central, then takes away part of the strength with a coefficient α, which allows for buckling and small defects (B.8.4,1).</p></div>
<div class="eq">N<sub>u,lim</sub> = α [ B<sub>r</sub> f<sub>c28</sub> / (0.9 × 1.5) + A f<sub>e</sub> / 1.15 ]</div>
<div class="calc"><span>Worked example</span><ol>
<li>α = 0.85 / (1 + 0.2 × (29.7 / 35)²) = 0.743. The load arrives before the concrete is 90 days old: divide by 1.10, giving <b>0.676</b>.</li>
<li>Concrete: take 1 cm off each face. B<sub>r</sub> = 0.23 × 0.23 = 0.0529 m². It carries 0.0529 × 25 / 1.35 = 0.980 MN = 979.6 kN.</li>
<li>We need 723.6 / 0.676 = 1,071 kN: the concrete alone does not quite manage it. It is 91 kN short, which is 2.1 cm² of steel.</li>
<li>But the minimum (A.8.1) is higher: 4 cm² per metre of perimeter, and the perimeter is 1.00 m, so 4.0 cm². We use <b>4 T12</b>, 4.52 cm².</li>
<li>Capacity: 0.676 × (979.6 + 4.52 × 43.48) = <b>794.6 kN</b>, against 723.6 required <span class="ok">OK</span>. The column works at 91%.</li>
</ol></div>'''),
dict(id='ec2', toc='Eurocode 2', titre='Eurocode 2: how far off centre is the load?', html='''<div class="col"><p>Eurocode 2 tells the story differently. It works out the offsets one by one, derives a moment from them, and checks that the section resists the load <b>and</b> the moment together.</p></div>
<ol class="meth">
<li><b>Must buckling be counted?</b><p>n = 0.7697 / (0.0625 × 16.67) = 0.74. Limiting slenderness (5.8.3.1): 20 × 0.7 × 1.1 × 0.7 / √0.74 = 12.5. We are at 25.8: yes.</p></li>
<li><b>The site imperfection</b><p>l<sub>0</sub> / 400 = 1,862 / 400 = <b>4.7 mm</b> (5.2).</p></li>
<li><b>Bending under load, or "second order"</b><p>The column bends a little, so the load shifts, so it bends a little more. Concrete that creeps over time adds its share. Curvature method (5.8.8): 1/r = 0.57 × 1.44 × 0.00217 / (0.45 × 0.208) = 0.0191 per metre, then e<sub>2</sub> = 0.0191 × 1.862² / 10 = <b>6.6 mm</b>.</p></li>
<li><b>The imposed minimum</b><p>4.7 + 6.6 = 11.3 mm. But the code asks for at least 20 mm (6.1). M<sub>Ed</sub> = 769.7 × 0.020 = <b>15.4 kN·m</b>.</p></li>
<li><b>The resistance</b><p>With 4 T12 and a 769.7 kN load, the section can still take M<sub>Rd</sub> = <b>38.2 kN·m</b> <span class="ok">OK</span>. The column works at 40% in bending.</p></li></ol>
<figure class="fig"><img src="/serie-r-plus-2/figures/ep10-excentricites.svg" alt="Bars comparing the calculated offsets, 11.3 mm, with the imposed minimum of 20 mm, then the required moment, 15.4, with the resistance, 38.2 kN·m"><figcaption>The 20 mm minimum outweighs the calculated offset.</figcaption></figure>
<div class="col"><p><b>What is the reserve for?</b> Beam P2 carries twice as much load west of D2 as east of it. It pushes the column slightly out of line, by about 6 kN·m. Even if we add everything, we stay around 15 kN·m, far from 38.</p></div>'''),
dict(id='cadres', toc='Bars and links', titre='Four bars, and links to hold them', html='''<figure class="fig"><img src="/serie-r-plus-2/figures/ep10-cadres.svg" alt="Elevation of column D2: links every 14 cm at foot and head, every 24 cm in the middle; without links, the bar breaks out of the concrete"><figcaption>Links stop the bars from buckling in their turn.</figcaption></figure>
<div class="col"><p>A 12 mm bar is itself a very slender column. Without links, it bends outwards and bursts the concrete off. Each link holds it back.</p></div>
<div class="duo"><div><h3><span class="tg">BAEL 91</span> A.8.1,3</h3><div class="eq">min (15 × 1.2; 40; 25 + 10) = <b>18 cm</b></div><p>And at least 3 links over the length where the bars overlap.</p></div>
<div><h3><span class="tg">Eurocode 2</span> 9.5.3</h3><div class="eq">min (20 × 1.2; 25; 40) = <b>24 cm</b></div><p>And 0.6 × 24 = 14 cm near the beams and floors.</p></div></div>
<figure class="fig plan"><img src="/serie-r-plus-2/plans/F10-ferraillage-poteau.svg" alt="Reinforcement of column D2 on the ground floor, elevation and section"><figcaption>Ground-floor reinforcement, Eurocode 2 version.</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/F10-ferraillage-poteau.pdf"><b>Column reinforcement (A3 PDF)</b><span>Not to scale</span></a><a href="/serie-r-plus-2/calculs/r-plus-2-calculs.xlsx"><b>Calculation workbook (Excel)</b><span>Live formulas, in French</span></a></div>'''),
dict(id='etages', toc='From floor to floor', titre='Columns properly stacked', html='''<div class="col"><ul class="lst">
<li><b>One above the other.</b> The first-floor column stands exactly on the ground-floor one. An offset of just 20 mm already uses up the whole moment calculated above. After each storey, check that it is plumb.</li>
<li><b>The bars hold hands.</b> The lower ones stick out <b>60 cm</b> above the floor, 50 times their diameter. The upper ones sit beside them: this is the <b>lap</b>. BAEL would ask for at least 36 cm for bars always in compression (A.6.1,24). We keep a margin, because this is where most mistakes are made.</li>
<li><b>The same section all the way up.</b> On the second floor, D2 carries only the roof: 25 × 25 cm is then too much. But the same formwork is used at every level, and alignment is easier.</li></ul></div>'''),
dict(id='chantier', toc='Site and limits', titre='On site, and the limits of our column', html='''<div class="col"><ul class="lst">
<li><b>Cover.</b> 3 cm, held by spacers. For façade columns reached by salty air, 5 cm in BAEL (A.7.1).</li>
<li><b>Closed links</b>, with hooks bent inwards, and never "every other one to save time".</li>
<li><b>Concrete is poured in layers</b>, each one vibrated. A pocket of bare gravel at the foot of a column costs far more strength than a missing bar.</li>
<li><b>No chasing.</b> Never cut into a column to run a pipe or an electrical conduit.</li></ul>
<p style="margin-top:16px"><b>What works less well here:</b> in BAEL, D2 is used at 91%. Adding a storey one day would not be possible without strengthening it. If that is a plan, 30 × 30 cm must be decided now: 5 cm more in the wall, and a little concrete.</p></div>'''),
dict(id='retenir', toc='Key points', titre='Key points: the two codes side by side', html='''<div class="tbl"><table><tr><th>Column D2</th><th>BAEL 91</th><th>Eurocode 2</th></tr>
<tr><td>Load</td><td class="n">723.6 kN</td><td class="n">769.7 kN</td></tr>
<tr><td>Buckling</td><td>one coefficient, 0.676</td><td>offsets in mm</td></tr>
<tr><td>Check</td><td>794.6 kN available</td><td>38.2 kN·m available for 15.4</td></tr>
<tr><td>Minimum steel</td><td class="n">4.0 cm²</td><td class="n">1.7 cm²</td></tr>
<tr><td>Bars</td><td>4 T12</td><td>4 T12</td></tr>
<tr><td>T6 links</td><td>every 18 cm</td><td>24 cm, 14 cm at the ends</td></tr></table></div>
<ol class="steps">
<li><b>1</b><h3>Slenderness first</h3><p>A length compared with a thickness: 29.7 for D2 under BAEL 91.</p></li>
<li><b>2</b><h3>Two stories, one result</h3><p>A coefficient or millimetres: both lead to 4 T12.</p></li>
<li><b>3</b><h3>Links matter just as much</h3><p>Closer together at foot and head. In episode 11, the load reaches the ground.</p></li></ol>'''),
],
sources=[
("BAEL 91 rules, revised 1999 (French concrete code, Fascicule 62, Titre I): clauses A.6.1,24, A.7.1, A.8.1, B.8.2, B.8.3 and B.8.4", None),
("EN 1992-1-1:2004, Eurocode 2, part 1-1: sections 5.2, 5.8.3, 5.8.4, 5.8.8, 6.1, 9.5 and annex B (creep)", None),
("Calculations: Core & Nexus script for the series, load take-down and check of column D2", None)],
liens=[("Key concept: buckling", "/concepts/flambement/"), ("Episode 9: beams", "/serie-r-plus-2/09-poutres-bael-eurocode-2/"), ("Episode 11: foundations", "/serie-r-plus-2/11-fondations/")],
rendus={'ep10-poteau': ("Column under construction, formwork open on one side: four corner bars and links", "Four bars, links close together at the foot: the column before the concrete.")},
))
