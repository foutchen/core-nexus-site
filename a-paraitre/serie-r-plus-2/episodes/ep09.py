# -*- coding: utf-8 -*-
_BIELLES = '''<svg viewBox="0 0 480 300" role="img" aria-label="Coupe d'une semelle isolée sous un poteau : l'effort du poteau descend par deux bielles de béton inclinées vers les aciers du bas, qui sont tendus et retiennent l'écartement"><defs><marker id="ah9" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<rect x="215" y="40" width="50" height="120" class="ln" fill="#fff"/>
<rect x="80" y="160" width="320" height="70" class="bx"/>
<path class="lc thick" d="M240 165L120 215M240 165L360 215"/>
<path class="ln thick" d="M95 218H385"/>
<path class="ln" d="M60 245V262M100 245V262M140 245V262M180 245V262M220 245V262M260 245V262M300 245V262M340 245V262M380 245V262M420 245V262" marker-start="url(#ah9)"/>
<path class="lc thick" d="M240 8V34" marker-end="url(#ah9)"/><text x="252" y="26" class="sk c">N</text>
<text x="300" y="190" class="sk c sm">bielles de béton</text>
<text x="120" y="210" class="sk sm">aciers tendus</text>
<text x="160" y="290" class="sk">réaction du sol q</text>
<path class="ln dash" d="M30 160H80M400 160H450"/><text x="20" y="150" class="sk sm">dessus semelle</text>
</svg>'''

EP = dict(
num=9, slug='09-semelles-et-longrines', pole=1,
titre="Semelles et longrines : BAEL 91 et Eurocode 2",
question="Quelle taille de semelle sous le poteau B2, combien d'aciers, et à quoi servent les longrines ?",
chapo="Le poteau B2 descend jusqu'à une semelle isolée posée à 1,50 m de profondeur sur un sol supposé admettre 0,20 MPa. On dimensionne la semelle et la longrine de façade avec les deux règlements, en rappelant ce que seule l'étude de sol peut dire.",
hero_svg=_BIELLES.replace('ah9', 'ahh'),
sections=[
dict(id='sol', toc="D'abord le sol", titre="D'abord le sol : l'étude géotechnique", html='''<div class="col def">
<p>Une fondation se dimensionne avec la <b>contrainte que le sol peut supporter</b> sans tassement excessif. Ce chiffre ne se devine pas : il vient d'une étude géotechnique (sondages, essais), qui donne aussi la profondeur d'ancrage et signale l'eau ou les sols gonflants.</p>
<ul class="lst">
<li><b>Hypothèse de l'exemple</b> : contrainte admise à l'ELS q = <b>0,20 MPa</b> (200 kPa), fond de fouille à −1,50 m, remblai de 18 kN/m³.</li>
<li>Les sols sableux de Pointe-Noire peuvent être meilleurs ou moins bons : seule l'étude le dit. En France, la norme NF P94-500 distingue les missions G1 (préalable), G2 (conception), G3 et G4 (exécution).</li>
</ul>
<div class="note"><b>Attention :</b> nous gardons ici, pour les deux règlements, l'approche par contrainte admissible à l'ELS fournie par le géotechnicien. Avec les Eurocodes, la portance se justifie selon l'Eurocode 7, avec ses propres coefficients.</div>
</div>
<figure class="fig"><img src="/serie-r-plus-2/plans/S02-plan-de-fondations.svg" alt="Plan des fondations : semelles isolées sous chaque poteau, reliées par des longrines de 20 par 40 sur les files et les axes"><figcaption>Plan des fondations (planche S02).</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/S02-plan-de-fondations.pdf"><b>Plan des fondations (PDF A3)</b><span>Planche S02 · échelle 1/100</span></a></div>'''),
dict(id='coffrage', toc='La taille', titre='Étape 1 : la taille de la semelle', html='''<div class="col"><p>On cherche le côté A d'une semelle carrée telle que la pression sur le sol, poids de la semelle et des terres compris, reste sous 0,20 MPa à l'ELS. On augmente A par pas de 5 cm.</p></div>
<div class="eq">q<sub>ser</sub> = (N<sub>ser</sub> + poids semelle et terres) / A² ≤ 0,20 MPa</div>
<div class="duo"><div><h3><span class="tg">BAEL 91</span> N<sub>ser</sub> = 446,2 kN</h3>
<ul class="lst"><li>A = <b>1,65 m</b>, hauteur h = 0,40 m, d = 0,35 m.</li>
<li>Semelle et terres : 79,9 kN. q = (446,2 + 79,9) / 1,65² = <b>0,193 MPa</b> <span class="ok">OK</span>.</li>
<li>Méthode des bielles : (A − a)/4 = 0,35 ≤ d ≤ A − a = 1,40 m <span class="ok">OK</span>.</li></ul></div>
<div><h3><span class="tg">Eurocode 2</span> N<sub>ser</sub> = 503,3 kN</h3>
<ul class="lst"><li>A = <b>1,75 m</b>, h = 0,45 m, d = 0,40 m.</li>
<li>Semelle et terres : 91,2 kN. q = (503,3 + 91,2) / 1,75² = <b>0,194 MPa</b> <span class="ok">OK</span>.</li></ul></div></div>'''),
dict(id='aciers', toc='Les aciers', titre='Étape 2 : les aciers du fond (bielles et tirants)', html='''<figure class="fig">''' + _BIELLES + '''<figcaption>La semelle travaille comme deux bielles de béton comprimé retenues par un tirant d'acier en bas.</figcaption></figure>
<div class="duo"><div><h3><span class="tg">BAEL 91</span> méthode des bielles</h3>
<div class="eq">A<sub>s</sub> = N (A − a) / (8 d σ)</div>
<ul class="lst"><li>ELU : A<sub>s</sub> = 0,6139 × (1,65 − 0,25) / (8 × 0,35 × 434,8) = 7,06 cm².</li>
<li>ELS, fissuration préjudiciable (au contact du sol), σ = 250 MPa (A.4.5,33) : A<sub>s</sub> = 0,4462 × 1,40 / (8 × 0,35 × 250) = <b>8,92 cm²</b>, qui commande.</li>
<li>Choix : <b>8 HA12</b> (9,05 cm²) dans chaque sens, espacement 22 cm.</li></ul></div>
<div><h3><span class="tg">Eurocode 2</span> section 9.8.2.2</h3>
<div class="eq">F<sub>s</sub> = R z<sub>e</sub> / z<sub>i</sub>, avec z<sub>e</sub> = A/4 − 0,35 a et z<sub>i</sub> = 0,9 d</div>
<ul class="lst"><li>R = N<sub>Ed</sub>/2 = 346,7 kN ; z<sub>e</sub> = 1,75/4 − 0,35 × 0,25 = 0,35 m ; z<sub>i</sub> = 0,36 m.</li>
<li>F<sub>s</sub> = 346,7 × 0,35 / 0,36 = 337,1 kN, soit A<sub>s</sub> = 337,1 / 434,8 = 7,75 cm².</li>
<li>Minimum des éléments fléchis (9.2.1.1), choix prudent : 0,26 f<sub>ctm</sub>/f<sub>yk</sub> × b × d = <b>9,34 cm²</b>, qui commande.</li>
<li>Choix : <b>9 HA12</b> (10,18 cm²) dans chaque sens, espacement 20 cm.</li></ul></div></div>'''),
dict(id='poinconnement', toc='Le poinçonnement', titre='Étape 3 : le poinçonnement', html='''<div class="col"><p>Le poteau peut « percer » la semelle en découpant un cône de béton. L'Eurocode 2 le vérifie explicitement (6.4.4) ; avec la méthode des bielles et une hauteur suffisante, le BAEL ne demande pas ce calcul pour une semelle courante.</p></div>
<div class="calc"><span>Exemple de calcul (Eurocode 2)</span><ol>
<li>Contour de contrôle à a = 0,30 m du poteau : u = 4 × 0,25 + 2π × 0,30 = 2,88 m.</li>
<li>Effort réduit de la réaction du sol à l'intérieur du contour : V<sub>Ed,red</sub> = 547 kN, soit v<sub>Ed</sub> = V / (u d) = 0,547 / (2,88 × 0,40) = 0,47 MPa.</li>
<li>Résistance sans armatures : v<sub>Rd</sub> = C<sub>Rd,c</sub> k (100 ρ f<sub>ck</sub>)<sup>1/3</sup> × 2d/a = 1,04 MPa.</li>
<li>Taux 0,46 : <span class="ok">OK</span>, pas d'armature de poinçonnement.</li>
</ol></div>'''),
dict(id='longrines', toc='Les longrines', titre='Étape 4 : les longrines', html='''<div class="col"><p>Les <b>longrines</b> sont des poutres enterrées qui relient les semelles. Elles empêchent les semelles de s'écarter, reprennent les petites excentricités et portent les murs du rez-de-chaussée. On calcule la longrine de façade L1 (20 × 40, d = 0,33 m), sur 4 travées de 3,80 m, qui porte le mur de parpaing.</p></div>
<div class="eq">g = 2,70 × (3,06 − 0,40) + 0,20 × 0,40 × 25 = 7,18 + 2,0 = 9,18 kN/m ; p<sub>u</sub> = 1,35 g = 12,40 kN/m</div>
<div class="duo"><div><h3><span class="tg">BAEL 91</span></h3>
<ul class="lst"><li>M<sub>0</sub> = 12,40 × 3,55²/8 = 19,5 kN·m ; M<sub>B</sub> = 0,5 M<sub>0</sub> = 9,8 kN·m ; M<sub>t</sub> = 1,05 M<sub>0</sub> − M<sub>B</sub>/2 = 15,6 kN·m.</li>
<li>Fissuration préjudiciable (σ = 250 MPa) : 1,52 cm² en travée → 2 HA10 suffiraient.</li>
<li>τ<sub>u</sub> = 0,37 MPa, très faible.</li></ul></div>
<div><h3><span class="tg">Eurocode 2</span></h3>
<ul class="lst"><li>M<sub>B</sub> = 0,1071 × 12,40 × 3,80² = 19,2 kN·m ; M<sub>t</sub> = 13,8 kN·m ; 1,37 cm² sur appui → 2 HA10 suffiraient.</li>
<li>V<sub>Ed</sub> = 28,6 kN &gt; V<sub>Rd,c</sub> = 27,4 kN : cadres à prévoir (s ≤ 0,75 d = 24 cm).</li>
<li>Diamètre minimal des longrines : 8 mm (9.8.3) ; prévoir aussi 10 kN/m vers le bas si des engins de compactage peuvent rouler dessus.</li></ul></div></div>
<div class="col"><p><b>Choix de l'ingénieur :</b> <b>2 HA12 en haut et 2 HA12 en bas</b>, cadres HA6 tous les 20 cm, pour la robustesse (tassements différentiels, chocs du chantier). Le calcul ne demande pas plus de 2 HA10.</p></div>'''),
dict(id='ecarts', toc='Les écarts', titre='Les écarts', html='''<div class="tbl"><table><tr><th>Semelle sous B2</th><th>BAEL 91</th><th>Eurocode 2</th></tr>
<tr><td>Effort de service</td><td class="n">446,2 kN</td><td class="n">503,3 kN</td></tr>
<tr><td>Dimensions</td><td class="n">1,65 × 1,65 × 0,40 m</td><td class="n">1,75 × 1,75 × 0,45 m</td></tr>
<tr><td>Pression sur le sol (ELS)</td><td class="n">0,193 MPa</td><td class="n">0,194 MPa</td></tr>
<tr><td>Ce qui commande les aciers</td><td>ELS, fissuration préjudiciable</td><td>pourcentage minimal</td></tr>
<tr><td>Aciers par sens</td><td class="n">8 HA12 / 22 cm</td><td class="n">9 HA12 / 20 cm</td></tr>
<tr><td>Poinçonnement</td><td>non calculé (bielles)</td><td>vérifié, taux 0,46</td></tr>
<tr><td>Volume de béton</td><td class="n">1,09 m³</td><td class="n">1,38 m³</td></tr></table></div>
<div class="col"><p>L'écart de 13 % sur l'effort se retrouve sur la surface de la semelle (+ 12 %). Sur les 15 semelles du bâtiment, ce choix de règlement pèse sur la quantité de béton et d'acier : c'est un argument économique, pas seulement technique.</p></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Le sol décide</h3><p>La contrainte admise vient de l'étude géotechnique ; 0,20 MPa n'est qu'une hypothèse d'exemple.</p></li>
<li><b>2</b><h3>Bielles et tirant</h3><p>A<sub>s</sub> = N (A − a) / (8 d σ) au BAEL ; F<sub>s</sub> = R z<sub>e</sub>/z<sub>i</sub> à l'Eurocode 2.</p></li>
<li><b>3</b><h3>Des longrines robustes</h3><p>Elles tiennent les semelles ensemble et portent les murs du RDC.</p></li>
</ol>
<div class="note"><b>Document pédagogique.</b> Aucune fondation ne se construit sans étude de sol. Un projet réel est calculé et signé par un ingénieur habilité et vérifié par le contrôle technique.</div>'''),
],
sources=[
("Règles BAEL 91 révisées 99 : A.4.5,33 (fissuration préjudiciable), B.9.3 (méthode des bielles pour les semelles sous poteau ; formule As = N (A − a) / (8 d σ) de la méthode des bielles)", None),
("EN 1992-1-1:2004 : 6.4.4 (poinçonnement des semelles), 9.2.1.1 (pourcentage minimal), 9.8.2.2 (ancrage et effort dans les aciers des semelles), 9.8.3 (longrines)", None),
("Syntec Ingénierie, guide d'application de la norme NF P94-500 (missions géotechniques)", "https://www.syntec-ingenierie.fr/app/uploads/2015/01/2015-05-07.Guide-eco-application-norme-nfp94-500-missions-geotechniques.pdf"),
],
liens=[("Épisode 8 : le poteau B2", "/serie-r-plus-2/08-poteaux-bael-eurocode-2/"), ("Concept clé : contrainte et limite élastique", "/concepts/contrainte-et-limite-elastique/"), ("Le pôle Mécanique et structures", "/poles/mecanique-et-structures/")],
fichiers=['plans/S02-plan-de-fondations.svg', 'plans/S02-plan-de-fondations.pdf'],
post=dict(citation="Personne ne veut apprendre de ses erreurs, mais les succès seuls ne nous apprennent pas assez pour dépasser l'état de l'art.", original="No one wants to learn by mistakes, but we cannot learn enough from successes to go beyond the state of the art.", auteur="Henry Petroski", qualite="ingénieur civil, professeur à l'université Duke",
          source="To Engineer Is Human: The Role of Failure in Successful Design (1985 ; édition 1992, p. 62)", url_source="https://todayinsci.com/P/Petroski_Henry/PetroskiHenry-Quotations.htm", traduit=True, langue="anglais",
          texte="🪨 *Série · Concevoir un R+2 à Pointe-Noire* (épisode 9 sur 13)\n\nSous le poteau B2 : quelle semelle, combien d'aciers, et à quoi servent les longrines ?\n\n✅ BAEL : 1,65 × 1,65 m, 8 HA12 par sens\n✅ Eurocode 2 : 1,75 × 1,75 m, 9 HA12 par sens, poinçonnement vérifié\n⚠️ tout part de l'étude de sol : 0,20 MPa n'est qu'une hypothèse\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/09-semelles-et-longrines/"),
)
