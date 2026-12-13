# -*- coding: utf-8 -*-
EP = dict(
num=6, slug='06-trame-coffrage-descente-de-charges', pole=1,
titre="Trame, coffrage et descente de charges",
question="Comment les charges d'un R+2 descendent-elles jusqu'au sol, et combien pèse le poteau le plus chargé ?",
chapo="Premier épisode de structure. L'ingénieur reprend les plans de l'architecte, choisit le système porteur, fixe les matériaux et les charges, puis suit le chemin des charges du toit jusqu'à la fondation du poteau B2, au BAEL 91 et à l'Eurocode 2.",
hero_svg='''<svg viewBox="0 0 480 360" role="img" aria-label="Coupe d'un immeuble de trois niveaux avec des flèches qui montrent les charges qui descendent des planchers vers les poutres, puis dans un poteau jusqu'à la semelle"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<path class="ln thick" d="M30 300H450"/>
<path class="ln" d="M80 90H400M80 160H400M80 230H400"/>
<rect x="80" y="84" width="320" height="10" class="bx"/><rect x="80" y="154" width="320" height="10" class="bx"/><rect x="80" y="224" width="320" height="10" class="bx"/>
<path class="ln thick" d="M90 94V300M240 94V300M390 94V300"/>
<rect x="210" y="300" width="60" height="22" class="fy"/>
<path class="lc" d="M150 50V80M190 50V80M290 50V80M330 50V80" marker-end="url(#ah)"/>
<path class="lc thick" d="M255 110V290" marker-end="url(#ah)"/>
<text x="150" y="40" class="sk c">G + Q sur chaque plancher</text>
<text x="268" y="200" class="sk c">N cumulé</text>
<text x="280" y="340" class="sk">semelle du poteau B2</text>
<text x="20" y="120" class="sk sm">terrasse</text><text x="20" y="190" class="sk sm">R+1</text><text x="20" y="260" class="sk sm">RDC</text>
</svg>''',
sections=[
dict(id='systeme', toc='Le système porteur', titre='Le système porteur : poteaux, poutres, planchers', html='''<div class="col def">
<p>Le bâtiment de l'architecte (épisodes 1 à 5) a une trame régulière : 4 travées de 3,80 m d'est en ouest (axes A à E) et 2 travées de 4,00 m du sud au nord (files 1, 2, 3). L'ingénieur y place une <b>ossature en béton armé</b> classique en Afrique centrale :</p>
<ol class="meth">
<li><b>Des planchers à corps creux 16+4</b><p>Des poutrelles préfabriquées, des entrevous (hourdis) de 16 cm et une dalle de compression de 4 cm. Les poutrelles portent du sud au nord, de file en file, sur 4,00 m, et sont continues sur deux travées.</p></li>
<li><b>Des poutres principales P1, P2, P3 de 20 × 40 cm</b><p>Sur les files 1, 2 et 3, elles reçoivent les poutrelles et portent sur 4 travées de 3,80 m. La poutre P2, au milieu, reçoit les deux moitiés de plancher : c'est la plus chargée.</p></li>
<li><b>Des chaînages de 20 × 30 cm</b><p>Sur les axes A à E, ils relient les poutres principales et tiennent les murs, sans porter de plancher.</p></li>
<li><b>Des poteaux de 25 × 25 cm</b><p>Aux croisements des axes, superposés sur les trois niveaux, jusqu'aux semelles isolées reliées par des longrines (épisode 9).</p></li>
<li><b>Le balcon en dalle pleine</b><p>En porte-à-faux de 1,20 m, encastré dans la poutre P1.</p></li>
</ol>
<div class="img"><span>L'image à retenir</span><p>Le plancher porte sur les poutres, les poutres sur les poteaux, les poteaux sur les semelles, les semelles sur le sol. La descente de charges suit ce chemin.</p></div>
</div>
<figure class="fig"><img src="/serie-r-plus-2/plans/S01-plan-de-coffrage.svg" alt="Plan de coffrage d'un plancher courant : poteaux 25 par 25 aux croisements des axes, poutres P1 à P3 de 20 par 40 sur les files 1 à 3, chaînages de 20 par 30, sens de portée des poutrelles, trémie d'escalier"><figcaption>Plan de coffrage du plancher haut du RDC (planche S01).</figcaption></figure>
<div class="dl"><a href="/serie-r-plus-2/plans/S01-plan-de-coffrage.pdf"><b>Plan de coffrage (PDF A3)</b><span>Planche S01 · échelle 1/100</span></a></div>'''),
dict(id='materiaux', toc='Les matériaux', titre='Les matériaux et leurs résistances de calcul', html='''<div class="duo"><div><h3><span class="tg">BAEL 91</span> révisé 99</h3>
<div class="eq">f<sub>bu</sub> = 0,85 f<sub>c28</sub> / (θ γ<sub>b</sub>) = 0,85 × 25 / 1,5 = 14,17 MPa</div>
<div class="eq">f<sub>t28</sub> = 0,6 + 0,06 f<sub>c28</sub> = 2,10 MPa</div>
<div class="eq">f<sub>su</sub> = f<sub>e</sub> / γ<sub>s</sub> = 500 / 1,15 = 434,8 MPa</div>
<p>Béton de résistance f<sub>c28</sub> = 25 MPa à 28 jours ; acier FeE500.</p></div>
<div><h3><span class="tg">Eurocode 2</span> EN 1992-1-1</h3>
<div class="eq">f<sub>cd</sub> = α<sub>cc</sub> f<sub>ck</sub> / γ<sub>c</sub> = 25 / 1,5 = 16,67 MPa</div>
<div class="eq">f<sub>ctm</sub> = 0,30 f<sub>ck</sub><sup>2/3</sup> = 2,56 MPa</div>
<div class="eq">f<sub>yd</sub> = f<sub>yk</sub> / γ<sub>s</sub> = 500 / 1,15 = 434,8 MPa</div>
<p>Béton C25/30, acier B500 ; α<sub>cc</sub> = 1 (valeur recommandée, annexe nationale française).</p></div></div>
<div class="col"><p><b>Enrobage :</b> 30 mm en élévation, 50 mm en fondation (hypothèse de l'exemple ; ambiance humide et proche de la mer à Pointe-Noire, à justifier selon l'exposition dans un projet réel).</p></div>'''),
dict(id='charges', toc='Les charges', titre='Les charges par mètre carré', html='''<div class="tbl"><table>
<tr><th>Charges permanentes G</th><th>Plancher d'étage (kN/m²)</th><th>Terrasse non accessible (kN/m²)</th></tr>
<tr><td>Plancher corps creux 16+4</td><td class="n">2,85</td><td class="n">2,85</td></tr>
<tr><td>Carrelage et mortier de pose</td><td class="n">1,00</td><td>-</td></tr>
<tr><td>Forme de pente</td><td>-</td><td class="n">1,76</td></tr>
<tr><td>Étanchéité</td><td>-</td><td class="n">0,12</td></tr>
<tr><td>Protection en gravillons</td><td>-</td><td class="n">0,80</td></tr>
<tr><td>Enduit sous plafond</td><td class="n">0,30</td><td class="n">0,30</td></tr>
<tr><td>Cloisons (forfait)</td><td class="n">1,00</td><td>-</td></tr>
<tr><td><b>Total G</b></td><td class="n"><b>5,15</b></td><td class="n"><b>5,83</b></td></tr>
<tr><td><b>Charge d'exploitation Q</b></td><td class="n"><b>1,50</b> (logement)</td><td class="n"><b>1,00</b> (entretien)</td></tr>
</table></div>
<div class="col"><p>Le béton armé pèse 25 kN/m³ ; un mur de façade en parpaing de 20 enduit, 2,70 kN/m² de mur. Les cloisons intérieures, y compris le mur de la file 2, sont couvertes par le forfait de 1,00 kN/m² : sur la poutre P2 il représente 5,0 kN/m, du même ordre que le poids d'un mur en parpaing de 15. Un calcul réel le compterait à part.</p></div>'''),
dict(id='combinaisons', toc='Les combinaisons', titre='Combiner les charges', html='''<div class="duo"><div><h3><span class="tg">BAEL 91</span> deux états</h3>
<div class="eq">ELU : 1,35 G + 1,5 Q</div><div class="eq">ELS : G + Q</div>
<p>L'ELU vérifie la résistance, l'ELS les contraintes de service et la fissuration.</p></div>
<div><h3><span class="tg">Eurocode 2</span> trois combinaisons</h3>
<div class="eq">ELU : 1,35 G + 1,5 Q</div><div class="eq">ELS caractéristique : G + Q</div><div class="eq">ELS quasi permanente : G + ψ<sub>2</sub> Q</div>
<p>ψ<sub>2</sub> = 0,3 pour un logement, 0 pour une toiture non accessible (EN 1990). La combinaison quasi permanente sert au fluage, à la fissuration et à la flèche.</p></div></div>'''),
dict(id='poutre', toc='Charge sur la poutre P2', titre='Du plancher à la poutre P2', html='''<div class="col"><p>Chaque poutrelle porte 4,00 m et s'appuie sur trois files. Comme elle est <b>continue</b> sur deux travées, elle appuie plus fort sur la file du milieu que sur les files de rive. Les deux règlements traduisent ce fait différemment.</p></div>
<div class="duo"><div><h3><span class="tg">BAEL 91</span> majoration forfaitaire</h3>
<p>Pour une poutre continue à deux travées, la réaction de l'appui central est la réaction isostatique majorée de <b>15 %</b> (article B.6.2,11). Largeur de plancher reprise : 1,15 × 4,00 = <b>4,60 m</b>.</p>
<div class="eq">g = 5,15 × 4,60 + 2,0 = 25,7 kN/m ; q = 1,5 × 4,60 = 6,9 kN/m</div></div>
<div><h3><span class="tg">Eurocode 2</span> calcul élastique</h3>
<p>Pour une poutre continue à deux travées égales, la réaction élastique de l'appui central vaut 1,25 qL (deux demi-travées majorées de 25 %). Largeur reprise : 1,25 × 4,00 = <b>5,00 m</b>.</p>
<div class="eq">g = 5,15 × 5,00 + 2,0 = 27,75 kN/m ; q = 1,5 × 5,00 = 7,5 kN/m</div></div></div>
<div class="tbl"><table><tr><th>Charge linéique sur P2 (kN/m)</th><th>BAEL g</th><th>BAEL q</th><th>EC2 g</th><th>EC2 q</th></tr>
<tr><td>Plancher d'étage</td><td class="n">25,69</td><td class="n">6,90</td><td class="n">27,75</td><td class="n">7,50</td></tr>
<tr><td>Terrasse</td><td class="n">28,82</td><td class="n">4,60</td><td class="n">31,15</td><td class="n">5,00</td></tr></table></div>
<div class="col"><p>Le poids propre de la poutre (0,20 × 0,40 × 25 = 2,0 kN/m) est inclus dans g.</p></div>'''),
dict(id='descente', toc='La descente de charges', titre='La descente de charges sur le poteau B2', html='''<div class="col"><p>Le poteau B2 (axe B, file 2) est le plus chargé : il reçoit la poutre P2 sur son premier appui intermédiaire. On cumule, du haut vers le bas, ce que chaque niveau lui apporte.</p>
<ol class="meth">
<li><b>La réaction de la poutre P2 en B</b><p>BAEL : majoration forfaitaire de <b>10 %</b> pour un appui voisin de rive d'une poutre de plus de deux travées (B.6.2,11) : R = 1,10 × p × 3,80. Eurocode 2 : réaction élastique d'une poutre à 4 travées égales, R<sub>G</sub> = 1,143 g L et, en plaçant Q sur les travées défavorables, R<sub>Q</sub> = 1,223 q L.</p></li>
<li><b>Le chaînage de l'axe B</b><p>0,20 × 0,30 × 25 × 4,00 = 6,0 kN par niveau.</p></li>
<li><b>Le poteau</b><p>0,25 × 0,25 × 3,06 × 25 = 4,78 kN par niveau, plus l'amorce sous le RDC (1,10 m) : 1,72 kN.</p></li>
</ol></div>
<div class="tbl"><table><tr><th>Niveau</th><th>BAEL G (kN)</th><th>BAEL Q (kN)</th><th>EC2 G (kN)</th><th>EC2 Q (kN)</th></tr>
<tr><td>Terrasse : poutre P2</td><td class="n">120,5</td><td class="n">19,2</td><td class="n">135,3</td><td class="n">23,2</td></tr>
<tr><td>Haut R+1 : poutre P2</td><td class="n">107,4</td><td class="n">28,8</td><td class="n">120,5</td><td class="n">34,9</td></tr>
<tr><td>Haut RDC : poutre P2</td><td class="n">107,4</td><td class="n">28,8</td><td class="n">120,5</td><td class="n">34,9</td></tr>
<tr><td>Chaînages (3 × 6,0)</td><td class="n">18,0</td><td>-</td><td class="n">18,0</td><td>-</td></tr>
<tr><td>Poteaux (3 × 4,78) et amorce</td><td class="n">16,1</td><td>-</td><td class="n">16,1</td><td>-</td></tr>
<tr><td><b>Total au pied du poteau</b></td><td class="n"><b>369,3</b></td><td class="n"><b>76,9</b></td><td class="n"><b>410,4</b></td><td class="n"><b>93,0</b></td></tr>
</table></div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>BAEL, ELU : N<sub>u</sub> = 1,35 × 369,3 + 1,5 × 76,9 = <b>613,9 kN</b> ; ELS : N<sub>ser</sub> = 369,3 + 76,9 = <b>446,2 kN</b>.</li>
<li>Eurocode 2, ELU : N<sub>Ed</sub> = 1,35 × 410,4 + 1,5 × 93,0 = <b>693,4 kN</b> ; ELS caractéristique : 503,3 kN ; quasi permanente : 410,4 + 0,3 × 69,7 = <b>431,3 kN</b> (ψ<sub>2</sub> = 0 pour la terrasse).</li>
</ol></div>'''),
dict(id='ecarts', toc='Les écarts', titre='Les écarts entre les deux règlements', html='''<div class="tbl"><table><tr><th>Grandeur</th><th>BAEL 91</th><th>Eurocode 2</th><th>Écart</th></tr>
<tr><td>Largeur de plancher reprise par P2</td><td class="n">4,60 m</td><td class="n">5,00 m</td><td class="n">+ 9 %</td></tr>
<tr><td>Coefficient de réaction en B (G)</td><td class="n">1,10</td><td class="n">1,143</td><td class="n">+ 4 %</td></tr>
<tr><td>Coefficient de réaction en B (Q)</td><td class="n">1,10</td><td class="n">1,223</td><td class="n">+ 11 %</td></tr>
<tr><td>Effort ELU au pied de B2</td><td class="n">613,9 kN</td><td class="n">693,4 kN</td><td class="n">+ 13 %</td></tr>
<tr><td>Effort ELS au pied de B2</td><td class="n">446,2 kN</td><td class="n">503,3 kN</td><td class="n">+ 13 %</td></tr></table></div>
<div class="col"><p>Les deux règlements utilisent les <b>mêmes coefficients de sécurité</b> (1,35 et 1,5). L'écart vient de la façon de transmettre les charges : le BAEL applique des majorations forfaitaires simples, l'Eurocode 2 part d'un calcul élastique de la poutre continue et du chargement le plus défavorable. Dans notre exemple, l'Eurocode 2 donne un poteau plus chargé de 13 %.</p></div>'''),
dict(id='classeur', toc='Le classeur', titre='Le classeur de calcul', html='''<div class="col"><p>Toutes les valeurs de la série sont recalculées dans un <b>classeur Excel à formules actives</b> : changez une hypothèse (charges, portées, béton), tout se met à jour. Un onglet par élément : hypothèses, coefficients des poutres continues, descente de charges, poutre, poteau, semelle, longrine, synthèse des écarts, plus les lots techniques.</p></div>
<div class="dl"><a href="/serie-r-plus-2/calculs/r-plus-2-calculs.xlsx"><b>Classeur de calcul R+2 (Excel)</b><span>BAEL 91 et Eurocode 2 côte à côte, formules visibles</span></a></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Un chemin</h3><p>Plancher, poutre, poteau, semelle, sol : on suit les charges dans cet ordre.</p></li>
<li><b>2</b><h3>Les mêmes coefficients</h3><p>1,35 G + 1,5 Q dans les deux règlements ; l'Eurocode 2 ajoute la combinaison quasi permanente.</p></li>
<li><b>3</b><h3>Un écart de 13 %</h3><p>N<sub>u</sub> = 614 kN au BAEL, 693 kN à l'Eurocode 2, à cause de la continuité des poutres.</p></li>
</ol>
<div class="note"><b>Document pédagogique.</b> Un projet réel est calculé et signé par un ingénieur habilité, avec une étude de sol, et vérifié par le contrôle technique.</div>'''),
],
sources=[
("Règles BAEL 91 révisées 99, fascicule 62 titre I section I du cahier des clauses techniques générales (Bulletin officiel du ministère de l'Équipement, des Transports et du Logement) : articles A.4.3 et B.6.2,11", None),
("EN 1992-1-1:2004, Eurocode 2 : calcul des structures en béton, partie 1-1, sections 3.1 et 5", None),
("EN 1990, Eurocode 0 : bases de calcul des structures, annexe A1, tableau A1.1 (coefficients ψ)", None),
("Calculs : script de vérification et classeur Core & Nexus publiés avec la série", None),
],
liens=[("Concept clé : contrainte et limite élastique", "/concepts/contrainte-et-limite-elastique/"), ("Épisode 3 : les plans de l'architecte", "/serie-r-plus-2/03-organiser-l-espace-et-les-plans/"), ("Le pôle Mécanique et structures", "/poles/mecanique-et-structures/")],
fichiers=['plans/S01-plan-de-coffrage.svg', 'plans/S01-plan-de-coffrage.pdf', 'calculs/r-plus-2-calculs.xlsx'],
post=dict(citation="On fait la science avec des faits comme une maison avec des pierres ; mais une accumulation de faits n'est pas plus une science qu'un tas de pierres n'est une maison.", original="", auteur="Henri Poincaré", qualite="mathématicien, physicien et ingénieur des Mines français",
          source="La Science et l'Hypothèse, Flammarion, 1902, p. 168", url_source="https://fr.wikiquote.org/wiki/Henri_Poincar%C3%A9", traduit=False, langue="français",
          texte="🧱 *Série · Concevoir un R+2 à Pointe-Noire* (épisode 6 sur 13)\n\nOn passe à la structure. Comment les charges descendent-elles du toit jusqu'au sol, et combien pèse le poteau le plus chargé ?\n\n✅ plancher 16+4, poutres 20×40, poteaux 25×25\n✅ BAEL 91 : Nu = 614 kN\n✅ Eurocode 2 : NEd = 693 kN (+13 %), et pourquoi\n📊 classeur Excel à formules actives\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/06-trame-coffrage-descente-de-charges/"),
)
