# -*- coding: utf-8 -*-
def _ferr():
    # élévation de deux travées (A-B-C) et coupe en travée, schéma non à l'échelle exacte
    s = ['<svg viewBox="0 0 480 300" role="img" aria-label="Schéma de ferraillage de la poutre P2 sur deux travées : 4 barres HA12 en bas, chapeaux sur l\'appui B, cadres HA6 tous les 17 cm, et coupe transversale de 20 par 40 centimètres">']
    s.append('<rect x="20" y="60" width="320" height="64" class="ln" fill="#fff"/>')
    for x in (20, 180, 340):
        s.append(f'<rect x="{x-8}" y="124" width="16" height="60" class="bx"/>')
    s.append('<path class="lc thick" d="M26 114H334"/>')                           # aciers inférieurs
    s.append('<path class="lc thick" d="M120 70H240"/>')                           # chapeaux sur B
    s.append('<path class="ln" d="M26 70H60"/><path class="ln" d="M300 70H334"/>')  # aciers de montage
    for i in range(30):
        x = 30 + i*10.4
        s.append(f'<path class="ln thin" d="M{x:.0f} 66V118"/>')
    s.append('<text x="22" y="48" class="sk sm">A</text><text x="176" y="48" class="sk sm">B</text><text x="336" y="48" class="sk sm">C</text>')
    s.append('<text x="130" y="96" class="sk c sm">chapeaux sur appui B</text>')
    s.append('<text x="40" y="142" class="sk c sm">aciers de travée</text>')
    s.append('<text x="60" y="210" class="sk sm">cadres HA6, espacement 17 cm</text>')
    # coupe
    s.append('<rect x="390" y="60" width="56" height="112" class="ln" fill="#fff"/>')
    s.append('<rect x="398" y="68" width="40" height="96" class="ln thin"/>')
    for x in (402, 413, 423, 434):
        s.append(f'<circle cx="{x}" cy="158" r="4" class="fi"/>')
    for x in (402, 434):
        s.append(f'<circle cx="{x}" cy="74" r="3" class="mk"/>')
    s.append('<text x="418" y="196" class="sk sm" text-anchor="middle">coupe</text><text x="418" y="214" class="sk sm" text-anchor="middle">20 × 40</text>')
    s.append('<text x="20" y="250" class="sk sm">Eurocode 2 : 4 HA12 en travée, 3 HA16 sur appui B</text>')
    s.append('<text x="20" y="274" class="sk sm">BAEL 91 : 4 HA12 en travée, 2 HA14 sur appui B</text>')
    s.append('</svg>')
    return ''.join(s)
_F = _ferr()

EP = dict(
num=7, slug='07-poutres-bael-eurocode-2', pole=1,
titre="Calculer une poutre : BAEL 91 et Eurocode 2",
question="Quels aciers mettre dans la poutre P2, et pourquoi les deux règlements ne donnent-ils pas les mêmes moments ?",
chapo="La poutre P2, au milieu du bâtiment, porte la moitié des planchers sur quatre travées de 3,80 m. On la calcule pas à pas avec les deux règlements : moments, aciers longitudinaux, effort tranchant, fissuration et flèche.",
hero_svg='''<svg viewBox="0 0 480 360" role="img" aria-label="Une poutre continue sur cinq appuis et son diagramme des moments : positifs en travée, négatifs sur les appuis"><path class="ln thick" d="M30 110H450"/>
<path class="ln" d="M30 110l-12 22h24zM135 110l-12 22h24zM240 110l-12 22h24zM345 110l-12 22h24zM450 110l-12 22h24z"/>
<path class="ln dash" d="M30 230H450"/>
<path class="lc thick" d="M30 230C60 290 105 300 135 200C165 270 210 270 240 210C270 270 315 270 345 200C375 300 420 290 450 230"/>
<text x="60" y="320" class="sk c">travée : M &gt; 0</text><text x="110" y="185" class="sk c">appui B : M &lt; 0</text>
<path class="ln" d="M60 40v55M100 40v55M150 40v55M190 40v55M290 40v55M330 40v55M380 40v55M420 40v55"/>
<text x="180" y="30" class="sk">g + q sur la poutre P2</text>
<text x="20" y="150" class="sk sm">A</text><text x="130" y="150" class="sk sm">B</text><text x="235" y="150" class="sk sm">C</text><text x="340" y="150" class="sk sm">D</text><text x="445" y="150" class="sk sm">E</text>
</svg>''',
sections=[
dict(id='modele', toc='Le modèle', titre='Le modèle de calcul', html='''<div class="col def">
<ul class="lst">
<li><b>Poutre P2</b>, file 2, continue sur 5 appuis (poteaux A à E), 4 travées de 3,80 m entre axes, 3,55 m entre nus de poteaux.</li>
<li><b>Section</b> 20 × 40 cm, hauteur utile d = 0,35 m (enrobage 30 mm, cadre et demi-barre).</li>
<li><b>Charges</b> (épisode 6), plancher d'étage : BAEL g = 25,69 et q = 6,90 kN/m ; Eurocode 2 g = 27,75 et q = 7,50 kN/m.</li>
<li><b>Charges de calcul à l'ELU</b> : BAEL p<sub>u</sub> = 1,35 × 25,69 + 1,5 × 6,90 = 45,03 kN/m ; Eurocode 2 g<sub>Ed</sub> = 37,46 et q<sub>Ed</sub> = 11,25 kN/m.</li>
</ul>
</div>'''),
dict(id='moments', toc='Les moments', titre='Étape 1 : les moments et l’effort tranchant', html='''<div class="duo"><div><h3><span class="tg">BAEL 91</span> méthode forfaitaire</h3>
<p>Elle s'applique aux planchers à charge d'exploitation modérée (Q ≤ 2G et Q ≤ 5 kN/m², portées voisines, inertie constante) : c'est notre cas (annexe E.1).</p>
<div class="eq">M<sub>0</sub> = p<sub>u</sub> L<sup>2</sup> / 8 = 45,03 × 3,55² / 8 = 70,9 kN·m</div>
<div class="eq">α = Q / (G + Q) = 6,90 / 32,59 = 0,212</div>
<ul class="lst"><li>Appui B (voisin de rive, plus de 2 travées) : M<sub>B</sub> = 0,5 M<sub>0</sub> = <b>35,5 kN·m</b> ; appui C : 0,4 M<sub>0</sub> = 28,4 kN·m.</li>
<li>Travée de rive : M<sub>t</sub> ≥ max(1 + 0,3α ; 1,05) M<sub>0</sub> − (M<sub>w</sub> + M<sub>e</sub>)/2 = 1,064 × 70,9 − 17,7 = <b>57,7 kN·m</b>, et M<sub>t</sub> ≥ (1,2 + 0,3α)/2 × M<sub>0</sub>.</li>
<li>Effort tranchant sur B, majoré de 10 % : V<sub>u</sub> = 1,10 × 45,03 × 3,55 / 2 = <b>87,9 kN</b>.</li></ul></div>
<div><h3><span class="tg">Eurocode 2</span> analyse élastique</h3>
<p>Poutre continue à 4 travées égales, calcul élastique sans redistribution, charges variables placées sur les travées les plus défavorables. Coefficients (moment = coefficient × charge × L², L = 3,80 m) :</p>
<div class="tbl"><table><tr><th></th><th>G partout</th><th>Q défavorable</th></tr>
<tr><td>Travée de rive</td><td class="n">0,0772</td><td class="n">0,0996</td></tr>
<tr><td>Appui B</td><td class="n">−0,1071</td><td class="n">−0,1205</td></tr></table></div>
<ul class="lst"><li>Travée de rive : M<sub>Ed</sub> = (0,0772 × 37,46 + 0,0996 × 11,25) × 3,80² = <b>57,9 kN·m</b>.</li>
<li>Appui B : M<sub>Ed</sub> = (0,1071 × 37,46 + 0,1205 × 11,25) × 3,80² = <b>77,5 kN·m</b>.</li>
<li>Effort tranchant maximal (à gauche de B) : V<sub>Ed</sub> = <b>113,0 kN</b>.</li></ul></div></div>
<div class="note"><b>Pourquoi M<sub>B</sub> passe du simple au double ?</b> La méthode forfaitaire suppose que le béton armé redistribue les moments entre appuis et travées : elle fixe des moments d'appui modestes et compense en travée. L'Eurocode 2 autorise aussi une redistribution (section 5.5), mais nous ne l'avons pas appliquée : nous gardons les moments élastiques, plus forts sur appui. Le BAEL calcule aussi sur la portée entre nus (3,55 m), l'Eurocode 2 ici sur la portée entre axes (3,80 m).</div>'''),
dict(id='flexion', toc='Les aciers', titre='Étape 2 : les aciers longitudinaux (flexion)', html='''<div class="duo"><div><h3><span class="tg">BAEL 91</span> f<sub>bu</sub> = 14,17 MPa</h3>
<div class="eq">μ<sub>bu</sub> = M<sub>u</sub> / (b d² f<sub>bu</sub>)</div>
<div class="eq">α = 1,25 (1 − √(1 − 2μ)) ; z = d (1 − 0,4 α) ; A = M<sub>u</sub> / (z f<sub>su</sub>)</div>
<ul class="lst"><li>Travée : μ = 0,0577 / (0,20 × 0,35² × 14,17) = 0,166 &lt; μ<sub>l</sub> = 0,372 : pas d'acier comprimé. z = 0,318 m ; A = <b>4,17 cm²</b> → <b>4 HA12</b> (4,52 cm²).</li>
<li>Appui B : μ = 0,102 ; A = <b>2,46 cm²</b> → <b>2 HA14</b> (3,08 cm²).</li>
<li>Non-fragilité : A ≥ 0,23 b d f<sub>t28</sub> / f<sub>e</sub> = 0,68 cm² : vérifié.</li></ul></div>
<div><h3><span class="tg">Eurocode 2</span> f<sub>cd</sub> = 16,67 MPa</h3>
<div class="eq">μ = M<sub>Ed</sub> / (b d² f<sub>cd</sub>)</div>
<div class="eq">mêmes formules de α, z et A, avec f<sub>yd</sub> = 434,8 MPa</div>
<ul class="lst"><li>Travée : μ = 0,0579 / (0,20 × 0,35² × 16,67) = 0,142 &lt; μ<sub>lim</sub> = 0,295 ; z = 0,323 m ; A = <b>4,12 cm²</b> → <b>4 HA12</b>.</li>
<li>Appui B : μ = 0,190 ; A = <b>5,70 cm²</b> → <b>3 HA16</b> (6,03 cm²).</li>
<li>Minimum : A<sub>s,min</sub> = max(0,26 f<sub>ctm</sub>/f<sub>yk</sub> ; 0,0013) b d = 0,93 cm² : vérifié.</li></ul></div></div>'''),
dict(id='tranchant', toc="L'effort tranchant", titre="Étape 3 : l'effort tranchant et les cadres", html='''<div class="duo"><div><h3><span class="tg">BAEL 91</span> article A.5.1</h3>
<div class="eq">τ<sub>u</sub> = V<sub>u</sub> / (b d) = 0,0879 / (0,20 × 0,35) = 1,26 MPa ≤ min(0,2 f<sub>c28</sub>/γ<sub>b</sub> ; 5) = 3,33 MPa</div>
<div class="eq">A<sub>t</sub> / s<sub>t</sub> ≥ b γ<sub>s</sub> (τ<sub>u</sub> − 0,3 f<sub>t28</sub>) / (0,9 f<sub>e</sub>) = 3,20 cm²/m</div>
<p>Minimum : A<sub>t</sub> f<sub>e</sub> / (b s<sub>t</sub>) ≥ 0,4 MPa, soit 1,60 cm²/m. Avec un cadre HA6 (2 brins, 0,57 cm²) : s<sub>t</sub> = 17,7 cm, retenu <b>17 cm</b> ≤ min(0,9 d ; 40 cm) = 31,5 cm.</p></div>
<div><h3><span class="tg">Eurocode 2</span> section 6.2</h3>
<div class="eq">V<sub>Rd,c</sub> = [0,12 k (100 ρ f<sub>ck</sub>)<sup>1/3</sup>] b d = 41,0 kN &lt; V<sub>Ed</sub> = 113,0 kN : cadres nécessaires</div>
<div class="eq">A<sub>sw</sub> / s = V<sub>Ed</sub> / (0,9 d f<sub>ywd</sub> cot θ), cot θ = 2,5 : 3,30 cm²/m</div>
<p>Contrôle des bielles : V<sub>Rd,max</sub> = 195,5 kN ≥ 113,0 kN. Cadre HA6 : s = 17,2 cm, retenu <b>17 cm</b> ≤ 0,75 d = 26 cm ; minimum ρ<sub>w,min</sub> = 0,08 √f<sub>ck</sub> / f<sub>yk</sub> respecté.</p></div></div>'''),
dict(id='service', toc='Fissures et flèche', titre='Étape 4 : fissuration et flèche (service)', html='''<div class="duo"><div><h3><span class="tg">BAEL 91</span></h3>
<ul class="lst"><li>Fissuration peu préjudiciable (poutre intérieure, à l'abri) : on vérifie seulement le béton. σ<sub>bc</sub> = 10,9 MPa ≤ 0,6 f<sub>c28</sub> = 15 MPa <span class="ok">OK</span>.</li>
<li>Dispense de calcul de flèche (B.6.5,1) si : h/l = 0,113 ≥ 1/16 <span class="ok">OK</span> ; h/l ≥ M<sub>t</sub>/(10 M<sub>0</sub>) = 0,081 <span class="ok">OK</span> ; A/(b d) = 0,0065 ≤ 4,2/f<sub>e</sub> = 0,0084 <span class="ok">OK</span>.</li></ul></div>
<div><h3><span class="tg">Eurocode 2</span></h3>
<ul class="lst"><li>Combinaison quasi permanente : M = 34,2 kN·m en travée, contrainte de l'acier σ<sub>s</sub> = 245 MPa. Tableaux 7.2N et 7.3N (ouverture w<sub>k</sub> = 0,3 mm), lus par sécurité à la ligne 280 MPa : diamètre ≤ 12 mm ou espacement ≤ 150 mm. 4 HA12 <span class="ok">OK</span>.</li>
<li>Flèche par l'élancement (7.4.2) : l/d = 10,9 ≤ limite 24,8 (travée de rive, K = 1,3, ρ = 0,59 %) <span class="ok">OK</span>.</li></ul></div></div>'''),
dict(id='ferraillage', toc='Le ferraillage', titre='Le ferraillage retenu', html='''<figure class="fig">''' + _F + '''<figcaption>Principe de ferraillage de la poutre P2 (schéma non coté ; longueurs des chapeaux et ancrages à définir sur le plan d'exécution).</figcaption></figure>
<div class="col"><p>Sur le chantier, on met le ferraillage le plus fort des deux calculs si l'on hésite ; mais un projet suit <b>un seul règlement</b>, celui du marché. On ne mélange jamais les deux dans un même calcul. La poutre de terrasse donne des résultats très proches (Eurocode 2 : M<sub>B</sub> = 78,1 kN·m, cadres à 16 cm).</p></div>'''),
dict(id='ecarts', toc='Les écarts', titre='Les écarts', html='''<div class="tbl"><table><tr><th>Poutre P2, plancher d'étage</th><th>BAEL 91</th><th>Eurocode 2</th></tr>
<tr><td>Moment en travée de rive</td><td class="n">57,7 kN·m</td><td class="n">57,9 kN·m</td></tr>
<tr><td>Moment sur appui B</td><td class="n">35,5 kN·m</td><td class="n">77,5 kN·m</td></tr>
<tr><td>Effort tranchant maximal</td><td class="n">87,9 kN</td><td class="n">113,0 kN</td></tr>
<tr><td>Aciers en travée</td><td class="n">4 HA12</td><td class="n">4 HA12</td></tr>
<tr><td>Aciers sur appui B</td><td class="n">2 HA14 (3,08 cm²)</td><td class="n">3 HA16 (6,03 cm²)</td></tr>
<tr><td>Cadres</td><td class="n">HA6 tous les 17 cm</td><td class="n">HA6 tous les 17 cm</td></tr>
<tr><td>Vérification de service</td><td>contrainte du béton, dispense de flèche</td><td>contrainte de l'acier (fissures), élancement</td></tr></table></div>
<div class="col"><p>En travée, les deux règlements se rejoignent. Sur appui, l'écart vient du choix de méthode (redistribution forfaitaire contre calcul élastique), pas d'une différence de sécurité. Avec la redistribution maximale permise (30 % avec un acier de classe B, section 5.5), le moment sur appui descendrait vers 54 kN·m, avec une hausse correspondante en travée ; il faut alors vérifier la ductilité de la section.</p></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Les moments d'abord</h3><p>Méthode forfaitaire au BAEL, analyse élastique (avec ou sans redistribution) à l'Eurocode 2.</p></li>
<li><b>2</b><h3>Puis les aciers</h3><p>μ, α, z, A : la même mécanique, avec f<sub>bu</sub> = 14,17 MPa ou f<sub>cd</sub> = 16,67 MPa.</p></li>
<li><b>3</b><h3>Et le service</h3><p>Cadres pour l'effort tranchant, fissures et flèche pour le confort et la durabilité.</p></li>
</ol>
<div class="note"><b>Document pédagogique.</b> Les calculs sont refaits dans le classeur de l'épisode 6. Un projet réel est calculé et signé par un ingénieur habilité et vérifié par le contrôle technique.</div>'''),
],
sources=[
("Règles BAEL 91 révisées 99 : articles A.4.2 (non-fragilité), A.5.1 (effort tranchant), B.6.5,1 (flèche), annexe E.1 (méthode forfaitaire)", None),
("EN 1992-1-1:2004, sections 5.4 et 5.5 (analyse), 6.1 (flexion), 6.2 (effort tranchant), 7.3 (fissuration, tableaux 7.2N et 7.3N), 7.4.2 (élancement), 9.2 (dispositions constructives)", None),
("Coefficients des poutres continues à 4 travées égales : calcul élastique Core & Nexus (équation des trois moments), vérifiable dans le classeur", None),
],
liens=[("Épisode 6 : trame et descente de charges", "/serie-r-plus-2/06-trame-coffrage-descente-de-charges/"), ("Concept clé : contrainte et limite élastique", "/concepts/contrainte-et-limite-elastique/"), ("Le pôle Mécanique et structures", "/poles/mecanique-et-structures/")],
fichiers=[],
post=dict(citation="Dans les sciences, l'autorité de l'opinion de mille personnes ne vaut pas une étincelle de raison chez un seul.", original="l'autorità dell'opinione di mille nelle scienze non val per una scintilla di ragione di un solo", auteur="Galilée (Galileo Galilei)", qualite="savant italien, fondateur de la mécanique et de la résistance des matériaux",
          source="Troisième lettre sur les taches solaires, à Marcus Welser, décembre 1612", url_source="https://en.wikiquote.org/wiki/Galileo_Galilei", traduit=True, langue="italien",
          texte="📏 *Série · Concevoir un R+2 à Pointe-Noire* (épisode 7 sur 13)\n\nLa poutre P2 : 4 travées de 3,80 m, section 20×40. Même poutre, deux règlements :\n\n✅ en travée : 57,7 kN·m (BAEL) contre 57,9 kN·m (EC2), 4 HA12 dans les deux cas\n✅ sur appui : 35,5 contre 77,5 kN·m. Pourquoi ?\n✅ cadres, fissures, flèche, pas à pas\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/07-poutres-bael-eurocode-2/"),
)
