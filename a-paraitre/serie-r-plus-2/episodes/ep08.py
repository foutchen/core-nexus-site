# -*- coding: utf-8 -*-
EP = dict(
num=8, slug='08-poteaux-bael-eurocode-2', pole=1,
titre="Calculer un poteau : BAEL 91 et Eurocode 2",
question="Le poteau B2 de 25 × 25 cm tient-il 614 ou 693 kN, et avec quels aciers ?",
chapo="Le poteau B2 reçoit toute la descente de charges de l'épisode 6. On vérifie sa section et son flambement avec les deux règlements : le BAEL par une formule forfaitaire en compression centrée, l'Eurocode 2 avec les imperfections et les effets du second ordre.",
hero_svg='''<svg viewBox="0 0 480 360" role="img" aria-label="Un poteau comprimé entre deux planchers, sa déformée de flambement en pointillé, et sa section carrée de 25 centimètres avec quatre barres d'acier aux angles et un cadre"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<rect x="60" y="40" width="200" height="16" class="bx"/><rect x="60" y="300" width="200" height="16" class="bx"/>
<rect x="145" y="56" width="30" height="244" class="ln" fill="#fff"/>
<path class="lc dash" d="M160 56C190 130 190 226 160 300"/>
<path class="lc thick" d="M160 8V36" marker-end="url(#ah)"/><text x="172" y="26" class="sk c">N</text>
<text x="200" y="185" class="sk c sm">flambement</text>
<path class="ln" d="M120 56V300" /><text x="12" y="182" class="sk sm">l0 = 2,66 m</text>
<rect x="320" y="120" width="110" height="110" class="ln" fill="#fff"/><rect x="332" y="132" width="86" height="86" class="ln thin"/>
<circle cx="340" cy="140" r="6" class="fi"/><circle cx="410" cy="140" r="6" class="fi"/><circle cx="340" cy="210" r="6" class="fi"/><circle cx="410" cy="210" r="6" class="fi"/>
<text x="375" y="260" class="sk sm" text-anchor="middle">25 × 25 · 4 HA12</text>
</svg>''',
sections=[
dict(id='donnees', toc='Les données', titre='Les données du poteau B2 (RDC)', html='''<div class="col def">
<ul class="lst">
<li><b>Section</b> 25 × 25 cm (aire 0,0625 m²), béton C25/30, acier B500 / FeE500.</li>
<li><b>Hauteur libre</b> l<sub>0</sub> = 3,06 − 0,40 = 2,66 m entre le dallage et le dessous de la poutre.</li>
<li><b>Longueur de flambement</b> l<sub>f</sub> = 0,7 l<sub>0</sub> = 1,86 m : bâtiment contreventé, poteau encastré dans des planchers et poutres plus raides que lui (BAEL B.8.3,31 ; la même valeur est retenue à l'Eurocode 2).</li>
<li><b>Élancement</b> λ = l<sub>f</sub> √12 / a = 1,862 × 3,464 / 0,25 = <b>25,8</b>.</li>
<li><b>Efforts</b> (épisode 6) : BAEL N<sub>u</sub> = 613,9 kN ; Eurocode 2 N<sub>Ed</sub> = 693,4 kN.</li>
</ul>
</div>'''),
dict(id='bael', toc='Au BAEL', titre='Au BAEL 91 : la compression centrée', html='''<div class="col"><p>Le BAEL traite le poteau d'un bâtiment courant comme <b>centré</b>, et tient compte des petites excentricités et du flambement par un coefficient réducteur α (article B.8.4,1).</p></div>
<div class="eq">N<sub>u</sub> ≤ α [ B<sub>r</sub> f<sub>c28</sub> / (0,9 γ<sub>b</sub>) + A f<sub>e</sub> / γ<sub>s</sub> ]</div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>λ = 25,8 ≤ 50 : α = 0,85 / (1 + 0,2 (λ/35)²) = 0,85 / 1,109 = 0,767.</li>
<li>Plus de la moitié des charges est appliquée avant 90 jours : α est divisé par 1,10, soit <b>α = 0,697</b>.</li>
<li>Section réduite (1 cm retiré sur chaque face) : B<sub>r</sub> = (0,25 − 0,02)² = 0,0529 m².</li>
<li>Part du béton : B<sub>r</sub> f<sub>c28</sub> / (0,9 γ<sub>b</sub>) = 0,0529 × 25 / 1,35 = 0,980 MN = 979,6 kN.</li>
<li>Acier nécessaire : A ≥ (N<sub>u</sub>/α − 979,6) × γ<sub>s</sub>/f<sub>e</sub> = (880,8 − 979,6) / 434,8 &lt; 0 : le béton seul suffit.</li>
<li>Minimum (A.8.1) : 4 cm² par mètre de périmètre, soit 4 × 1,00 = 4,0 cm², et 0,2 % de la section, soit 1,25 cm² : on retient <b>4 HA12</b> (4,52 cm²) ; maximum 5 % = 31,3 cm².</li>
<li>Effort résistant : N<sub>u,lim</sub> = 0,697 × (979,6 + 4,52 × 43,48) = <b>819,9 kN</b> ≥ 613,9 kN <span class="ok">OK</span> (taux 75 %).</li>
<li>Cadres : diamètre ≥ φ<sub>l</sub>/3 = 4 mm, soit HA6 ; espacement ≤ min(15 φ<sub>l</sub> ; 40 cm ; a + 10 cm) = <b>18 cm</b>.</li>
</ol></div>'''),
dict(id='ec2', toc="À l'Eurocode 2", titre="À l'Eurocode 2 : imperfections et second ordre", html='''<div class="col"><p>L'Eurocode 2 suppose toujours une petite excentricité, puis vérifie si le flambement ajoute un moment (effet du second ordre). Le poteau se vérifie en <b>flexion composée</b> : effort N avec un moment M.</p></div>
<ol class="meth">
<li><b>Faut-il tenir compte du second ordre ?</b><p>Effort normal relatif : n = N<sub>Ed</sub> / (A<sub>c</sub> f<sub>cd</sub>) = 0,693 / (0,0625 × 16,67) = 0,666. Élancement limite (5.8.3.1) : λ<sub>lim</sub> = 20 A B C / √n = 20 × 0,7 × 1,1 × 0,7 / √0,666 = <b>13,2</b>. Comme λ = 25,8 &gt; 13,2 : oui.</p></li>
<li><b>Imperfection</b><p>e<sub>i</sub> = l<sub>0</sub>/400 = 1,862/400 = 4,7 mm, soit M<sub>0Ed</sub> = 693,4 × 0,0047 = 3,2 kN·m (pas de moment du premier ordre important dans ce poteau intérieur).</p></li>
<li><b>Fluage</b><p>Coefficient de fluage φ(∞, t<sub>0</sub>) = 2,29 (annexe B, humidité relative 70 %, h<sub>0</sub> = 125 mm, hypothèses), effectif φ<sub>ef</sub> = 2,29 × 0,62 = 1,42 ; K<sub>φ</sub> = 1 + β φ<sub>ef</sub> = 1,43 avec β = 0,35 + f<sub>ck</sub>/200 − λ/150 = 0,30.</p></li>
<li><b>Courbure nominale (5.8.8)</b><p>K<sub>r</sub> = (n<sub>u</sub> − n)/(n<sub>u</sub> − n<sub>bal</sub>) = 0,66 ; 1/r = K<sub>r</sub> K<sub>φ</sub> ε<sub>yd</sub>/(0,45 d) = 0,0220 m<sup>−1</sup> ; e<sub>2</sub> = (1/r) l<sub>0</sub>²/10 = 7,6 mm ; M<sub>2</sub> = N<sub>Ed</sub> e<sub>2</sub> = 5,3 kN·m.</p></li>
<li><b>Moment de calcul</b><p>M<sub>Ed</sub> = max(M<sub>0Ed</sub> + M<sub>2</sub> = 8,5 ; N<sub>Ed</sub> e<sub>0</sub>) avec e<sub>0</sub> = max(h/30 ; 20 mm) = 20 mm, soit <b>M<sub>Ed</sub> = 13,9 kN·m</b> : c'est l'excentricité minimale qui gouverne.</p></li>
<li><b>Résistance</b><p>Avec 4 HA12, la section 25 × 25 résiste à M<sub>Rd</sub> = <b>41,3 kN·m</b> sous N<sub>Ed</sub> = 693,4 kN (diagramme rectangulaire du béton, aciers plastifiés ou non selon le pivot) <span class="ok">OK</span>.</p></li>
<li><b>Minimums et cadres</b><p>A<sub>s,min</sub> = max(0,10 N<sub>Ed</sub>/f<sub>yd</sub> ; 0,002 A<sub>c</sub>) = 1,59 cm² ; A<sub>s,max</sub> = 4 % = 25 cm². Cadres HA6 espacés de min(20 φ<sub>l</sub> ; b ; 400 mm) = <b>24 cm</b>, réduits à 0,6 × 24 ≈ 14 cm près des planchers et des recouvrements (9.5.3).</p></li>
</ol>'''),
dict(id='ecarts', toc='Les écarts', titre='Les écarts', html='''<div class="tbl"><table><tr><th>Poteau B2 (RDC)</th><th>BAEL 91</th><th>Eurocode 2</th></tr>
<tr><td>Effort de calcul</td><td class="n">613,9 kN</td><td class="n">693,4 kN</td></tr>
<tr><td>Prise en compte du flambement</td><td>coefficient α forfaitaire (0,697)</td><td>imperfection + second ordre (courbure nominale)</td></tr>
<tr><td>Moment de calcul</td><td>aucun (compression centrée)</td><td class="n">13,9 kN·m</td></tr>
<tr><td>Acier minimal</td><td class="n">4,0 cm²</td><td class="n">1,59 cm²</td></tr>
<tr><td>Acier retenu</td><td class="n">4 HA12</td><td class="n">4 HA12</td></tr>
<tr><td>Marge</td><td>N<sub>u,lim</sub> = 820 kN (taux 75 %)</td><td>M<sub>Rd</sub> = 41,3 kN·m pour 13,9 (taux 34 %)</td></tr>
<tr><td>Espacement des cadres</td><td class="n">18 cm</td><td class="n">24 cm (14 cm aux extrémités)</td></tr></table></div>
<div class="col"><p>Le résultat est le même : 4 HA12 et des cadres HA6. Le BAEL est plus exigeant sur l'acier minimal (4 cm² par mètre de périmètre), l'Eurocode 2 sur la description du phénomène (moment minimal et second ordre). Dans ce petit bâtiment, la section 25 × 25 est largement suffisante ; c'est souvent le minimum constructif et la durabilité qui décident.</p></div>'''),
dict(id='chantier', toc='Sur le chantier', titre='Ce qui compte sur le chantier', html='''<div class="col"><ul class="lst">
<li><b>L'enrobage</b> de 30 mm, tenu par des cales : un poteau mal enrobé rouille vite en ambiance marine.</li>
<li><b>Les cadres fermés</b>, crochets bien repliés, espacement respecté près des nœuds.</li>
<li><b>Le recouvrement</b> des barres à chaque niveau, au-dessus du plancher, sur la longueur prévue au plan.</li>
<li><b>Le bétonnage</b> par couches, bien vibré, sans chute libre de grande hauteur qui sépare les graviers du mortier.</li>
</ul></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>L'élancement d'abord</h3><p>λ = l<sub>f</sub> √12 / a = 25,8 : il dit si le flambement compte.</p></li>
<li><b>2</b><h3>Deux philosophies</h3><p>Coefficient α au BAEL ; imperfection, second ordre et flexion composée à l'Eurocode 2.</p></li>
<li><b>3</b><h3>Le même ferraillage</h3><p>4 HA12 et cadres HA6 : la section 25 × 25 travaille à 75 % au BAEL.</p></li>
</ol>
<div class="note"><b>Document pédagogique.</b> Le coefficient de fluage dépend de l'âge du béton au chargement et de l'humidité : il est ici une hypothèse. Un projet réel est calculé et signé par un ingénieur habilité.</div>'''),
],
sources=[
("Règles BAEL 91 révisées 99 : articles A.8.1 (dispositions des poteaux), B.8.3,31 (longueur de flambement), B.8.4,1 (effort normal résistant)", None),
("EN 1992-1-1:2004 : sections 5.2 (imperfections), 5.8.3.1 (élancement limite), 5.8.4 (fluage effectif), 5.8.8 (courbure nominale), 6.1(4) (excentricité minimale), 9.5 (poteaux), annexe B (fluage)", None),
],
liens=[("Concept clé : le flambement", "/concepts/flambement/"), ("Épisode 7 : la poutre P2", "/serie-r-plus-2/07-poutres-bael-eurocode-2/"), ("Le pôle Mécanique et structures", "/poles/mecanique-et-structures/")],
fichiers=[],
post=dict(citation="Est-ce que les véritables conditions de la force ne sont pas toujours conformes aux conditions secrètes de l'harmonie ?", original="", auteur="Gustave Eiffel", qualite="ingénieur français, constructeur de la tour Eiffel",
          source="Réponse à la « Protestation des artistes », propos recueillis par Le Temps, 14 février 1887", url_source="https://lettresvolees.fr/queneau/documents/Dossier_Tour_Eiffel.pdf", traduit=False, langue="français",
          texte="🏛️ *Série · Concevoir un R+2 à Pointe-Noire* (épisode 8 sur 13)\n\nLe poteau B2 de 25×25 porte tout le bâtiment au-dessus de lui. Tient-il ?\n\n✅ BAEL : coefficient α = 0,697, Nu,lim = 820 kN pour 614 kN\n✅ Eurocode 2 : élancement 25,8 > 13,2, second ordre, M = 13,9 kN·m\n✅ même résultat : 4 HA12 et cadres HA6\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/08-poteaux-bael-eurocode-2/"),
)
