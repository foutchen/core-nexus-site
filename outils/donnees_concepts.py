# -*- coding: utf-8 -*-
"""Données de la rubrique « Concepts clés » (public/concepts/).
Une entrée par concept. Champs : slug, pole (1 à 6), titre, sous (la question), chapo,
definition (paragraphes, HTML simple autorisé), image (l'image à retenir), exemples [(titre, texte)],
terrain [texte], choix {mode: 'dim' ou 'methode', titre, intro, criteres [texte] ou etapes [(titre, texte)],
calcul {titre, etapes [texte]}, normes}, histoire [(repère, texte)], sources [(texte, url ou None)],
liens [(texte, adresse)], svg (croquis).
Générer : python3 outils/concepts.py
Règle : rien d'inventé. Chaque repère historique doit venir d'une référence listée dans « sources »."""

AH = '<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>'

def S(label, body):
    return f'<svg viewBox="0 0 480 360" role="img" aria-label="{label}">{AH}{body}</svg>'

CONCEPTS = [
# ---------------------------------------------------------------- Pôle 1
dict(
 slug="contrainte-et-limite-elastique", pole=1,
 titre="La contrainte et la limite d'élasticité",
 sous="Comment savoir si une pièce va tenir ?",
 chapo="La contrainte, c'est la force répartie sur la section d'une pièce. Tant qu'elle reste sous la limite d'élasticité du matériau, la pièce reprend sa forme quand on la décharge.",
 definition=[
  "La <b>contrainte</b> (notée σ, « sigma ») est une force divisée par la surface qui la supporte : <b>σ = F / S</b>. Elle s'exprime en mégapascals (MPa), c'est-à-dire en newtons par millimètre carré (N/mm²).",
  "La <b>limite d'élasticité</b> (notée Re ou fy) est la contrainte au-delà de laquelle le métal se déforme pour de bon. En dessous, il se comporte comme un ressort : il s'allonge un peu, puis revient. Au-dessus, il garde une déformation permanente, puis finit par rompre."],
 image="Une même force de 10 kN donne 100 MPa dans une barre de 100 mm², mais seulement 10 MPa dans une barre de 1 000 mm². Ce n'est pas la force qui casse une pièce, c'est la contrainte.",
 exemples=[
  ("Le tirant d'une charpente", "Un tirant en acier retient le pied d'une ferme de toiture. Sa section est choisie pour que la traction reste loin de la limite d'élasticité de l'acier."),
  ("La tuyauterie sous pression", "La pression du fluide tend la paroi d'un tube. Les codes de tuyauterie calculent l'épaisseur pour que cette contrainte reste sous une contrainte admissible."),
  ("Le boulon d'une bride", "Serré au couple, un boulon travaille en traction. Trop serré, il dépasse sa limite d'élasticité, s'allonge pour de bon et ne retrouve plus sa tension.")],
 terrain=[
  "Au bureau d'études, chaque poutre, support ou pièce est vérifié en comparant la contrainte calculée à une contrainte admissible.",
  "Au contrôle qualité, les certificats matière (essai de traction) donnent la limite d'élasticité réelle de chaque lot d'acier.",
  "En exploitation, une déformation visible (pièce pliée, boulon allongé) signale que la limite d'élasticité a été dépassée."],
 choix=dict(mode="dim", titre="Dimensionnement et choix des composants",
  intro="Dimensionner une pièce, c'est choisir sa section et son matériau pour que la contrainte reste sous une valeur admise. On a besoin de quatre informations.",
  criteres=[
   "<b>La charge :</b> la force maximale, avec les cas les plus défavorables (poids, pression, vent, séisme, choc).",
   "<b>Le matériau :</b> sa limite d'élasticité, par exemple 235 MPa pour un acier S235 et 355 MPa pour un S355.",
   "<b>La règle du code :</b> la contrainte admissible est la limite d'élasticité divisée par un coefficient de sécurité, fixé par le code applicable.",
   "<b>Le type d'effort :</b> traction, compression (attention au flambement), flexion, cisaillement, et charges répétées (attention à la fatigue)."],
  calcul=dict(titre="Exemple : choisir le diamètre d'un tirant", etapes=[
   "Données : un tirant rond en acier S235 doit reprendre 50 kN en traction. On prend un coefficient de 1,5 sur la limite d'élasticité (valeur d'illustration ; le code applicable fixe la vraie règle).",
   "Contrainte admissible : σadm = 235 / 1,5 ≈ 157 MPa.",
   "Section minimale : S = F / σadm = 50 000 N / 157 N/mm² ≈ 319 mm².",
   "Diamètre minimal : d = √(4 × S / π) = √(4 × 319 / 3,14) ≈ 20,2 mm.",
   "Choix : une barre de 22 mm (section 380 mm²). Contrainte réelle : 50 000 / 380 ≈ 132 MPa, sous les 157 MPa admis. Si la barre est filetée, on vérifie la section au fond du filet, plus petite."]),
  normes="Charpente métallique : Eurocode 3 (EN 1993-1-1) en Europe, AISC 360 aux États-Unis. Tuyauterie de procédé : ASME B31.3. Appareils à pression : ASME Section VIII ou EN 13445."),
 histoire=[
  ("1638", "Galilée, dans ses <i>Discours concernant deux sciences nouvelles</i>, étudie la résistance des poutres et des barres : la résistance d'une barre tendue dépend de sa section."),
  ("1678", "Robert Hooke publie sa loi « ut tensio, sic vis » (telle extension, telle force) : l'allongement est proportionnel à la force. C'est le comportement élastique."),
  ("1807", "Thomas Young définit le module qui porte son nom : la raideur propre d'un matériau, qui ne dépend pas de la forme de la pièce."),
  ("1822", "Augustin Cauchy pose la notion moderne de contrainte : une force par unité de surface, en tout point de la matière."),
  ("XXe siècle", "Les essais de traction normalisés et les codes de calcul (chaudières, charpentes, tuyauteries) fixent les contraintes admissibles utilisées aujourd'hui.")],
 sources=[
  ("Galilée, <i>Discorsi e dimostrazioni matematiche intorno a due nuove scienze</i>, Leyde, 1638.", None),
  ("R. Hooke, <i>Lectures de Potentia Restitutiva, or of Spring</i>, Londres, 1678.", None),
  ("T. Young, <i>A Course of Lectures on Natural Philosophy and the Mechanical Arts</i>, Londres, 1807.", None),
  ("S. Timoshenko, <i>History of Strength of Materials</i>, McGraw-Hill, 1953 (histoire de Galilée à Cauchy).", None),
  ("EN 1993-1-1, Eurocode 3 : calcul des structures en acier.", None)],
 liens=[("Le coefficient de sécurité", "/mecanique/#p10"), ("Les passerelles du Hyatt Regency", "/mecanique/#p11"), ("La fatigue des métaux", "/mecanique/fatigue-des-metaux/"), ("Le flambement", "/concepts/flambement/")],
 svg=S("Une barre tirée par deux forces F ; la contrainte vaut F divisé par la section S ; en dessous, la courbe contrainte-allongement avec la limite d'élasticité Re",
  '<rect x="110" y="50" width="260" height="44" rx="8" class="bx"/><ellipse cx="240" cy="72" rx="11" ry="22" class="lc dash"/>'
  '<path class="ln" d="M110 72H42" marker-end="url(#ah)"/><path class="ln" d="M370 72H438" marker-end="url(#ah)"/>'
  '<text x="34" y="56" class="lb">F</text><text x="432" y="56" class="lb">F</text><text x="254" y="120" class="sk c">section S</text>'
  '<text x="150" y="160" class="lb big">σ = F / S</text>'
  '<path class="ln" d="M80 330V196" marker-end="url(#ah)"/><path class="ln" d="M80 330H440" marker-end="url(#ah)"/>'
  '<path class="lc thick" d="M80 330L170 236C188 222 206 220 236 220H320C352 220 376 230 404 252"/>'
  '<path class="ln dash" d="M80 220H200"/><text x="44" y="226" class="lb">Re</text>'
  '<text x="88" y="194" class="sk">contrainte</text><text x="138" y="318" class="sk">élastique</text><text x="262" y="206" class="sk">plastique</text><text x="336" y="352" class="sk">allongement</text>')),

dict(
 slug="flambement", pole=1,
 titre="Le flambement",
 sous="Pourquoi un poteau peut-il plier d'un coup ?",
 chapo="Une pièce longue et fine, comprimée, peut se dérober sur le côté bien avant que le métal ne soit écrasé. C'est le flambement : une ruine brutale, sans prévenir.",
 definition=[
  "Le <b>flambement</b> est une instabilité des pièces comprimées. Tant que la charge reste sous une valeur appelée <b>charge critique</b>, le poteau reste droit. Au-delà, il se courbe brusquement et s'effondre.",
  "La charge critique ne dépend presque pas de la résistance du métal : elle dépend de sa raideur (module d'Young E), de la forme de la section (moment d'inertie I) et surtout de la longueur, au carré. Une pièce deux fois plus longue supporte quatre fois moins."],
 image="Appuyez sur une règle en plastique posée debout : elle plie sur le côté bien avant de s'écraser. Doublez sa longueur, elle supporte quatre fois moins.",
 exemples=[
  ("Les poteaux d'un rack de tuyauterie", "Les poteaux et les diagonales comprimées d'un rack sont très souvent dimensionnés par le flambement, et non par l'écrasement du métal."),
  ("Les jambes d'une structure et les étais", "Une jambe de structure offshore ou un étai de chantier est une longue pièce comprimée : sa longueur libre est son point faible."),
  ("La tuyauterie qui se dilate", "Une conduite chaude bloquée entre deux points fixes est comprimée par sa dilatation et peut flamber : c'est une des raisons des lyres et des guides.")],
 terrain=[
  "On réduit la longueur de flambement en ajoutant des liernes, des contreventements ou des guides.",
  "Pour les poteaux, on choisit des sections raides dans les deux directions : tubes, profilés en H.",
  "Sur chantier, on ne retire jamais un contreventement provisoire sans l'accord du bureau d'études : il tient les pièces contre le flambement."],
 choix=dict(mode="dim", titre="Dimensionnement et choix des composants",
  intro="Pour une pièce comprimée, on vérifie à la fois l'écrasement du métal et le flambement, et c'est le plus faible des deux qui commande.",
  criteres=[
   "<b>La longueur de flambement Lf :</b> la longueur réelle multipliée par un coefficient qui dépend des appuis : 1 si les deux bouts sont articulés, 0,7 si un bout est encastré et l'autre articulé, 0,5 si les deux sont encastrés, 2 pour un mât encastré en pied et libre en tête.",
   "<b>L'inertie de la section dans sa direction la plus faible :</b> c'est de ce côté que la pièce flambe.",
   "<b>L'élancement</b> (longueur divisée par le rayon de giration) : plus il est grand, plus le flambement domine.",
   "<b>Les défauts réels :</b> pièce pas tout à fait droite, charge excentrée. Les codes en tiennent compte avec des courbes de flambement."],
  calcul=dict(titre="Exemple : un poteau HEA 100 de 3 m", etapes=[
   "Données : poteau en profilé HEA 100, acier S235, articulé en pied et en tête, hauteur 3 m. Module d'Young de l'acier E = 210 000 MPa. Inertie dans la direction faible Iz ≈ 134 cm⁴ (1,34 × 10⁶ mm⁴), section A ≈ 21,2 cm².",
   "Longueur de flambement : articulé aux deux bouts, Lf = 1 × 3 000 = 3 000 mm.",
   "Charge critique d'Euler : Pcr = π² × E × I / Lf² = 9,87 × 210 000 × 1,34 × 10⁶ / 3 000² ≈ 309 000 N, soit environ 309 kN.",
   "Charge d'écrasement du métal : A × fy = 2 120 mm² × 235 MPa ≈ 498 kN.",
   "Conclusion : le poteau flamberait vers 309 kN, bien avant l'écrasement du métal (498 kN). C'est le flambement qui commande. La formule d'Euler est une limite haute : le code réduit encore cette valeur pour tenir compte des défauts, puis applique ses coefficients de sécurité."]),
  normes="Eurocode 3 (EN 1993-1-1, § 6.3 : courbes de flambement et coefficient de réduction χ) ; AISC 360 (chapitre E) aux États-Unis."),
 histoire=[
  ("1744", "Leonhard Euler établit la charge critique d'une colonne élastique, dans l'annexe sur les courbes élastiques de son traité <i>Methodus inveniendi lineas curvas</i>."),
  ("XIXe siècle", "Les essais montrent que la formule d'Euler surestime la résistance des colonnes courtes ou imparfaites. Des formules tirées des essais (Rankine, Tetmajer) complètent la théorie."),
  ("1907", "Le pont de Québec s'effondre pendant sa construction : une membrure comprimée trop faible flambe. 75 ouvriers meurent. La catastrophe pousse à revoir le calcul des pièces comprimées."),
  ("Années 1960-1970", "De grandes campagnes d'essais européennes sur des colonnes réelles conduisent aux courbes de flambement reprises aujourd'hui dans l'Eurocode 3.")],
 sources=[
  ("L. Euler, <i>Methodus inveniendi lineas curvas maximi minimive proprietate gaudentes</i>, Lausanne et Genève, 1744 (annexe <i>De curvis elasticis</i>).", None),
  ("<i>Report of the Royal Commission: Quebec Bridge Inquiry</i>, Ottawa, 1908.", None),
  ("S. Timoshenko et J. Gere, <i>Theory of Elastic Stability</i>, McGraw-Hill, 1961.", None),
  ("EN 1993-1-1, Eurocode 3, § 6.3 : résistance des barres au flambement.", None)],
 liens=[("Génie civil et structures", "/genie-civil/"), ("Le coefficient de sécurité", "/mecanique/#p10"), ("La contrainte et la limite d'élasticité", "/concepts/contrainte-et-limite-elastique/")],
 svg=S("Un poteau articulé aux deux bouts, chargé par une force P, se courbe sur le côté : c'est le flambement",
  '<path class="ln" d="M150 8V44" marker-end="url(#ah)"/><text x="166" y="30" class="lb">P</text>'
  '<path class="ln" d="M150 70l-15-22h30z"/><path class="ln dash" d="M150 70V300"/>'
  '<path class="lc thick" d="M150 70C214 136 214 234 150 300"/>'
  '<path class="ln" d="M150 300l-16 22h32z"/><path class="ln" d="M118 330H182"/><path class="ln dash" d="M124 336l-6 8M140 336l-6 8M156 336l-6 8M172 336l-6 8"/>'
  '<path class="ln" d="M92 70V300M84 70H100M84 300H100"/><text x="58" y="192" class="lb">Lf</text>'
  '<text x="230" y="120" class="lb">Pcr = π² E I / Lf²</text>'
  '<text x="230" y="160" class="sk">E : raideur du métal</text><text x="230" y="188" class="sk">I : forme de la section</text><text x="230" y="216" class="sk">Lf : longueur de flambement</text>'
  '<text x="230" y="270" class="sk c">2 fois plus long</text><text x="230" y="296" class="sk c">= 4 fois moins de charge</text>')),

# ---------------------------------------------------------------- Pôle 2
dict(
 slug="cavitation-et-npsh", pole=2,
 titre="La cavitation et le NPSH",
 sous="Pourquoi une pompe peut-elle se ronger toute seule ?",
 chapo="Si la pression chute trop à l'entrée d'une pompe, le liquide se met à bouillir à froid. Les bulles implosent sur la roue et la rongent. Le NPSH est le chiffre qui permet de l'éviter.",
 definition=[
  "La <b>cavitation</b> est la formation de bulles de vapeur dans un liquide quand sa pression locale descend sous sa pression de vapeur. Dans une pompe, cela arrive à l'entrée de la roue, là où la pression est la plus basse. Plus loin, la pression remonte, les bulles implosent violemment et arrachent du métal.",
  "Le <b>NPSH</b> (<i>Net Positive Suction Head</i>, hauteur de charge nette à l'aspiration) mesure, en mètres de liquide, la marge de pression au-dessus de la pression de vapeur. On compare deux valeurs : le <b>NPSH disponible</b>, donné par l'installation, et le <b>NPSH requis</b>, donné par le constructeur de la pompe."],
 image="En haute montagne, l'eau bout à moins de 100 °C parce que la pression est plus basse. Dans une pompe, c'est pareil : baissez assez la pression, et l'eau froide bout.",
 exemples=[
  ("Le bruit de gravier", "Une pompe qui cavite fait un bruit de cailloux qui roulent dans le corps de pompe, avec des vibrations et une baisse de débit."),
  ("La roue en éponge", "À l'ouverture, la roue d'une pompe qui a longtemps cavité est criblée de petits trous, comme une éponge métallique."),
  ("Les liquides chauds ou volatils", "Condensats, GPL, bruts légers : proches de leur point d'ébullition, ils laissent très peu de marge à l'aspiration.")],
 terrain=[
  "On surveille la pression d'aspiration et le niveau du ballon qui alimente la pompe : un niveau bas réduit le NPSH disponible.",
  "On évite de faire tourner une pompe avec la vanne d'aspiration à moitié fermée ou un filtre d'aspiration encrassé : chaque perte de charge réduit la marge.",
  "Pour un liquide à son point d'ébullition, on surélève le ballon d'alimentation : la hauteur de liquide au-dessus de la pompe donne le NPSH."],
 choix=dict(mode="dim", titre="Dimensionnement et choix des composants",
  intro="Choisir une pompe et son installation d'aspiration, c'est s'assurer que le NPSH disponible dépasse nettement le NPSH requis, dans tous les cas de fonctionnement.",
  criteres=[
   "<b>Le NPSH disponible :</b> pression à la surface du liquide, moins sa pression de vapeur (converties en mètres de liquide), plus la hauteur de liquide au-dessus de la pompe, moins les pertes de charge de la ligne d'aspiration.",
   "<b>Le NPSH requis :</b> lu sur la courbe du constructeur, au débit maximal de fonctionnement, car il augmente avec le débit.",
   "<b>La marge :</b> le guide ANSI/HI 9.6.1 du Hydraulic Institute fixe la marge à garder selon le type d'application.",
   "<b>Les leviers si la marge manque :</b> ligne d'aspiration plus courte et de plus gros diamètre, ballon plus haut, pompe plus lente, roue conçue pour un faible NPSH."],
  calcul=dict(titre="Exemple : une pompe à eau qui aspire dans une bâche", etapes=[
   "Données : eau à 20 °C (pression de vapeur 2,34 kPa, masse volumique 998 kg/m³) dans une bâche ouverte à l'air (101,3 kPa). Niveau d'eau 2 m au-dessus de l'axe de la pompe. Pertes de charge à l'aspiration : 1,5 m. NPSH requis par la pompe au débit maximal : 4 m.",
   "Pression convertie en hauteur d'eau : (101 300 − 2 340) / (998 × 9,81) ≈ 10,1 m.",
   "NPSH disponible = 10,1 + 2 − 1,5 = 10,6 m.",
   "Comparaison : 10,6 m disponibles contre 4 m requis, soit 2,6 fois plus. La pompe ne cavite pas.",
   "Même installation avec de l'eau à 80 °C (pression de vapeur environ 47 kPa, masse volumique 972 kg/m³) : (101 300 − 47 400) / (972 × 9,81) ≈ 5,7 m, donc NPSH disponible = 5,7 + 2 − 1,5 = 6,2 m. La marge fond : il faut la comparer à celle que demande le guide."]),
  normes="ANSI/HI 9.6.1 (marge de NPSH des pompes rotodynamiques) ; API 610 / ISO 13709 (pompes centrifuges pour les industries du pétrole, de la pétrochimie et du gaz naturel)."),
 histoire=[
  ("1894-1895", "Les essais du contre-torpilleur britannique HMS Daring, construit par Thornycroft, déçoivent : ses hélices tournent trop vite et perdent leur poussée. La cavitation est alors étudiée en détail pour la première fois ; Thornycroft et Barnaby la décrivent en 1895."),
  ("1917", "Lord Rayleigh calcule l'effondrement d'une bulle de vapeur dans un liquide et explique la violence de l'implosion."),
  ("XXe siècle", "Les constructeurs de pompes mesurent le NPSH requis par essai : c'est la valeur pour laquelle la hauteur de la pompe chute de 3 % (on parle de NPSH3)."),
  ("2012-2024", "Le Hydraulic Institute publie puis révise son guide de marge de NPSH (ANSI/HI 9.6.1), qui précise la marge à garder selon l'application.")],
 sources=[
  ("J. I. Thornycroft et S. W. Barnaby, « Torpedo-boat destroyers », <i>Minutes of Proceedings of the Institution of Civil Engineers</i>, 1895.", None),
  ("Article « HMS Daring (1893) », Wikipédia en anglais (consulté en décembre 2026).", "https://en.wikipedia.org/wiki/HMS_Daring_(1893)"),
  ("Lord Rayleigh, « On the pressure developed in a liquid during the collapse of a spherical cavity », <i>Philosophical Magazine</i>, 1917.", None),
  ("Hydraulic Institute, « Understanding the 2024 Updates to ANSI/HI 9.6.1 », 2025 (définition du NPSH3, rôle de la marge).", "https://www.pumps.org/2025/03/18/understanding-the-2024-updates-to-ansi-hi-9-6-1-rotodynamic-pumps-guideline-for-npsh-margin/"),
  ("API 610 / ISO 13709, pompes centrifuges pour les industries du pétrole, de la pétrochimie et du gaz naturel.", None)],
 liens=[("La cavitation dans les pompes", "/procedes/#p00"), ("Le thème Procédés", "/procedes/"), ("La loi de Pareto (les causes de pannes des pompes)", "/concepts/loi-de-pareto/")],
 svg=S("Une bâche d'eau alimente une pompe ; à l'entrée de la roue, des bulles de vapeur se forment : c'est la cavitation",
  '<path class="ln" d="M30 60V200H150V60"/><rect x="32" y="110" width="116" height="88" class="fw"/><path class="ln" d="M30 110H150"/>'
  '<path class="ln" d="M150 176H262M150 204H262"/><circle cx="314" cy="190" r="52" class="bx"/><circle cx="314" cy="190" r="10" class="ln"/>'
  '<path class="ln" d="M314 180V150M324 190H352M314 200V230M304 190H276"/><path class="ln" d="M300 138V60H446M328 138V88H446"/>'
  '<circle cx="270" cy="184" r="5" class="lc"/><circle cx="284" cy="198" r="4" class="lc"/><circle cx="278" cy="172" r="3.5" class="lc"/><circle cx="292" cy="182" r="3" class="lc"/><circle cx="262" cy="196" r="3" class="lc"/>'
  '<path class="ln" d="M170 110V190M162 110H178M162 190H178"/><text x="180" y="156" class="lb">h</text>'
  '<text x="210" y="268" class="sk c">bulles de vapeur</text><path class="lc" d="M262 252L276 206"/>'
  '<text x="40" y="96" class="sk">bâche</text><text x="388" y="52" class="sk">refoulement</text>'
  '<text x="30" y="320" class="lb">NPSH disponible  &gt;  NPSH requis</text><text x="30" y="348" class="sk">(installation)</text><text x="206" y="348" class="sk">(pompe)</text>')),

dict(
 slug="soupape-de-securite", pole=2,
 titre="La soupape de sécurité",
 sous="Qui protège un équipement quand tout le reste a lâché ?",
 chapo="La soupape de sécurité s'ouvre toute seule quand la pression dépasse un seuil, et évacue juste ce qu'il faut pour que l'équipement n'éclate pas. C'est la dernière barrière mécanique.",
 definition=[
  "Une <b>soupape de sécurité</b> (en anglais PSV, <i>pressure safety valve</i>) est une vanne tenue fermée par un ressort. Quand la pression du procédé dépasse la <b>pression de tarage</b>, la force du fluide l'emporte sur le ressort : la soupape s'ouvre, évacue le gaz ou le liquide vers la torche ou l'atmosphère, puis se referme quand la pression redescend.",
  "Elle fonctionne sans électricité, sans automate et sans opérateur. C'est pour cela qu'elle reste la protection ultime d'un appareil à pression."],
 image="Le petit poids qui tourne et siffle sur une cocotte-minute est une soupape : il laisse partir la vapeur avant que la marmite n'éclate.",
 exemples=[
  ("Le ballon séparateur", "Si la vanne de sortie du gaz se ferme par erreur, la pression monte : la soupape évite la rupture du ballon."),
  ("Le feu extérieur", "Un incendie sous un réservoir de GPL fait bouillir le liquide : la soupape évacue la vapeur produite."),
  ("La pompe qui refoule sur vanne fermée", "Une pompe volumétrique peut monter très haut en pression si son refoulement est bloqué : une soupape la protège.")],
 terrain=[
  "Chaque soupape a sa fiche : pression de tarage, cas de dimensionnement, date du dernier tarage en atelier.",
  "Elles sont démontées et retarées périodiquement sur un banc d'essai, selon un programme d'inspection.",
  "Une vanne d'isolement sous une soupape doit être verrouillée ouverte : fermée, elle supprime la protection sans que personne ne le voie."],
 choix=dict(mode="dim", titre="Dimensionnement et choix des composants",
  intro="On dimensionne une soupape pour le pire cas de surpression, puis on la choisit dans une série normalisée.",
  criteres=[
   "<b>Les cas de surpression :</b> blocage de sortie, feu extérieur, rupture d'un tube d'échangeur, défaillance d'une régulation… On calcule le débit à évacuer pour chacun et on garde le plus grand.",
   "<b>La pression de tarage :</b> au plus égale à la pression maximale admissible de l'appareil (PMA, ou MAWP en anglais).",
   "<b>La surpression admise pendant la décharge</b> (règle de l'ASME Section VIII) : 10 % au-dessus de la PMA pour une seule soupape, 16 % avec plusieurs, 21 % en cas de feu.",
   "<b>La taille de l'orifice :</b> calculée par les formules de l'API 520, puis choisie dans la série d'orifices normalisés de l'API 526 (lettres D à T).",
   "<b>La contre-pression :</b> si le réseau de torche est chargé, on choisit une soupape équilibrée (à soufflet) ou pilotée."],
  calcul=dict(titre="Exemple : de la pression de tarage à la pression de décharge", etapes=[
   "Données : un ballon de PMA 10 barg (bar relatif). Une seule soupape, tarée à 10 barg. Cas qui commande : blocage de la sortie du gaz.",
   "Surpression admise : 10 % de la PMA, soit 1 bar.",
   "Pression de décharge relative : 10 + 1 = 11 barg.",
   "Pression de décharge absolue, celle des formules : 11 + 1,013 ≈ 12,0 bar absolus.",
   "En cas de feu, la surpression admise passe à 21 % : 12,1 barg, soit environ 13,1 bar absolus. Avec ces pressions, le débit à évacuer, la température et la masse molaire du gaz, la formule de l'API 520 donne la surface d'orifice minimale ; on retient l'orifice normalisé juste au-dessus."]),
  normes="API 520 (dimensionnement et installation), API 521 (cas de surpression et réseaux de décharge), API 526 (soupapes à brides, orifices normalisés), ASME Section VIII (protection des appareils à pression), ISO 4126 en Europe."),
 histoire=[
  ("1681", "Denis Papin décrit son « digesteur », l'ancêtre de l'autocuiseur, muni d'une soupape à levier et à poids qui laisse échapper la vapeur avant l'éclatement."),
  ("XIXe siècle", "Les chaudières à vapeur se multiplient, et leurs explosions aussi. En 1865, l'explosion des chaudières du vapeur Sultana, sur le Mississippi, fait plus d'un millier de morts."),
  ("1914", "L'ASME publie la première édition de son code des chaudières, qui impose des soupapes de sûreté : c'est l'origine de l'actuel code des chaudières et appareils à pression."),
  ("2005", "À la raffinerie de Texas City, une colonne déborde et l'évent de décharge rejette des hydrocarbures liquides à l'air libre : 15 morts. L'enquête du CSB recommande d'envoyer ces décharges vers une torche.")],
 sources=[
  ("D. Papin, <i>A New Digester or Engine for Softning Bones</i>, Londres, 1681.", None),
  ("ASME, <i>Rules for the Construction of Stationary Boilers and for Allowable Working Pressures</i>, 1914 (première édition du Boiler and Pressure Vessel Code).", None),
  ("API Standard 520, <i>Sizing, Selection, and Installation of Pressure-relieving Devices</i> ; API Standard 521 ; API Standard 526.", None),
  ("U.S. Chemical Safety Board, <i>Investigation Report: Refinery Explosion and Fire, BP Texas City</i>, 2007.", None)],
 liens=[("La soupape de sécurité", "/procedes/#p10"), ("La raffinerie de Texas City", "/procedes/#p11"), ("Les barrières de sécurité", "/concepts/barrieres-de-securite/")],
 svg=S("Un ballon sous pression surmonté d'une soupape à ressort qui s'ouvre et évacue le gaz vers la torche",
  '<rect x="50" y="190" width="240" height="120" rx="60" class="bx"/><path class="ln" d="M170 190V150"/>'
  '<rect x="148" y="104" width="44" height="46" rx="4" class="bx"/><rect x="157" y="36" width="26" height="68" rx="4" class="ln"/>'
  '<path class="lc" d="M170 42l9 6-18 6 18 6-18 6 18 6-18 6 18 6-18 6 9 6"/>'
  '<path class="ln" d="M192 126H300V90"/><path class="lc thick" d="M300 92V40" marker-end="url(#ah)"/>'
  '<path class="lc dash" d="M314 70c10-8 22-8 30 0M318 52c10-8 22-8 30 0"/>'
  '<text x="210" y="56" class="sk">ressort</text><text x="318" y="110" class="sk">vers la torche</text>'
  '<text x="96" y="256" class="lb">P monte</text><path class="ln" d="M226 268V230" marker-end="url(#ah)"/>'
  '<text x="30" y="346" class="sk c">s\'ouvre seule si P &gt; pression de tarage</text>')),

# ---------------------------------------------------------------- Pôle 3
dict(
 slug="capteur-intelligent", pole=3,
 titre="Le capteur intelligent",
 sous="Un capteur qui mesure, et qui se surveille lui-même",
 chapo="Un capteur intelligent ne se contente pas d'envoyer une mesure. Son microprocesseur la corrige, la convertit, vérifie qu'il fonctionne bien et le signale au système de contrôle.",
 definition=[
  "Un capteur classique transforme une grandeur physique (pression, température, débit, niveau) en signal électrique. Un <b>capteur intelligent</b>, ou transmetteur intelligent, y ajoute un <b>microprocesseur</b> : il compense les effets de la température, rend la mesure linéaire, garde en mémoire son repère et sa plage, et réalise des <b>autodiagnostics</b>.",
  "Il communique en numérique : par un signal superposé au 4-20 mA (protocole HART), par un bus de terrain (Foundation Fieldbus, Profibus PA) ou sans fil (WirelessHART, ISA100)."],
 image="Un manomètre à aiguille vous donne la pression. Un capteur intelligent vous la donne, vous dit s'il est fiable, et vous prévient le jour où il commence à mal mesurer.",
 exemples=[
  ("Le transmetteur de pression", "Sur un séparateur, il envoie la pression au système de contrôle et peut signaler une prise de mesure bouchée."),
  ("La mesure de niveau radar", "Elle mesure le niveau d'un bac sans contact et transmet aussi la qualité de l'écho : un écho faible annonce un problème."),
  ("Le capteur de vibration sans fil", "Posé sur une pompe, il envoie vibration et température : la maintenance repère un roulement qui s'use avant la panne.")],
 terrain=[
  "Configuration à distance : on change la plage ou le repère depuis la salle de contrôle ou une console portable, sans démonter.",
  "Maintenance prédictive : les diagnostics remontent vers un logiciel de gestion des équipements et alimentent les outils d'analyse, y compris l'IA.",
  "Sécurité : un capteur qui se sait en panne envoie un signal hors plage (sous 3,6 mA ou au-dessus de 21 mA) pour que le système le détecte."],
 choix=dict(mode="dim", titre="Dimensionnement et choix des composants",
  intro="Choisir un capteur, c'est faire correspondre sa plage, sa précision et sa construction au procédé et à la zone où il sera posé.",
  criteres=[
   "<b>La plage de mesure :</b> couvrir le maximum du procédé avec de la marge, sans être trop large, car la précision se dégrade en bas de plage.",
   "<b>La précision et la stabilité dans le temps,</b> données par le constructeur en pourcentage de la plage.",
   "<b>Les matériaux en contact avec le fluide</b> (membrane, joints) : compatibles avec le produit (H₂S, chlorures, abrasion).",
   "<b>La zone ATEX et le mode de protection</b> (sécurité intrinsèque, enveloppe antidéflagrante).",
   "<b>Le niveau de sécurité (SIL)</b> si le capteur sert à une fonction de sécurité, et <b>le protocole</b> déjà utilisé sur le site (HART, bus de terrain, sans fil)."],
  calcul=dict(titre="Exemple : choisir la plage et lire le signal 4-20 mA", etapes=[
   "Données : pression normale de service 5 bar, pression maximale 8 bar. On choisit un transmetteur réglé de 0 à 10 bar.",
   "Principe du 4-20 mA : 4 mA = bas de plage (0 bar), 20 mA = haut de plage (10 bar). L'écart utile est de 16 mA.",
   "Signal à 5 bar : I = 4 + 16 × (5 / 10) = 12 mA.",
   "Lecture inverse : un signal de 15,2 mA correspond à (15,2 − 4) / 16 × 10 = 7 bar.",
   "Si le transmetteur détecte une panne, il envoie un signal hors plage (sous 3,6 mA ou au-dessus de 21 mA, selon la recommandation NAMUR NE 43) : le système sait que la mesure n'est plus fiable."]),
  normes="IEC 61508 et IEC 61511 (sécurité fonctionnelle, niveaux SIL), IEC 60079 (atmosphères explosives), NAMUR NE 43 (signaux de défaut du 4-20 mA), IEC 62591 (WirelessHART)."),
 histoire=[
  ("Années 1950-1970", "Les instruments transmettent d'abord par air comprimé (3 à 15 psi), puis par courant électrique. Le signal 4-20 mA s'impose dans les années 1970."),
  ("Milieu des années 1980", "Les premiers transmetteurs à microprocesseur arrivent. Rosemount crée le protocole HART, qui superpose un signal numérique au 4-20 mA ; il est ouvert à tous en 1986."),
  ("1993", "Création de la HART Communication Foundation, qui gère le protocole."),
  ("Années 1990-2000", "Les bus de terrain (Foundation Fieldbus, Profibus PA) font circuler en numérique toutes les données des capteurs."),
  ("2007", "La version 7 de HART introduit WirelessHART, le capteur intelligent sans fil, normalisé ensuite par la CEI (IEC 62591).")],
 sources=[
  ("Article « Highway Addressable Remote Transducer Protocol », Wikipédia en anglais (consulté en décembre 2026).", "https://en.wikipedia.org/wiki/Hart_Protocol"),
  ("Automation World, « HART Communication Foundation Celebrates 20 Years », 2013.", "https://automationworld.com/products/networks/news/13309659/hart-communication-foundation-celebrates-20-years"),
  ("IEC 62591, réseaux industriels, communication sans fil : WirelessHART.", None),
  ("NAMUR NE 43, standardisation du niveau de signal pour les informations de défaut des transmetteurs.", None)],
 liens=[("Instrumentation et automatisme", "/instrumentation/"), ("L'automate programmable", "/concepts/automate-programmable/"), ("Des milliers d'agents IA arrivent dans les compagnies pétrolières", "/actu/agents-ia-petrole/")],
 svg=S("Un transmetteur de pression posé sur une tuyauterie envoie au système de contrôle la mesure en 4-20 mA et ses diagnostics en numérique",
  '<path class="ln" d="M20 262H460M20 302H460"/><path class="lc dash" d="M40 282H440"/>'
  '<rect x="152" y="222" width="36" height="40" class="ln"/><circle cx="170" cy="168" r="48" class="bx"/>'
  '<rect x="134" y="148" width="72" height="30" rx="4" class="ln wbg"/><text x="141" y="169" class="lb s">5,0 bar</text>'
  '<path class="ln" d="M218 168H300"/><path class="lc" d="M222 156q6-8 12 0t12 0 12 0 12 0 12 0 12 0"/>'
  '<rect x="300" y="134" width="160" height="68" rx="10" class="bx"/><text x="318" y="164" class="lb s">Système de</text><text x="318" y="186" class="lb s">contrôle</text>'
  '<text x="218" y="126" class="sk c">4-20 mA + HART</text>'
  '<path class="lc thick" d="M40 92l10 10 20-22"/><text x="80" y="98" class="sk">autodiagnostic</text><path class="ln dash" d="M100 108L140 136"/>'
  '<text x="200" y="336" class="sk">mesure + état de santé du capteur</text>')),

dict(
 slug="automate-programmable", pole=3,
 titre="L'automate programmable",
 sous="Qui prend les décisions automatiques dans une usine ?",
 chapo="L'automate programmable lit les capteurs, applique un programme et commande les moteurs et les vannes, des dizaines de fois par seconde, sans jamais se fatiguer.",
 definition=[
  "Un <b>automate programmable industriel</b> (API, ou PLC en anglais) est un ordinateur durci, fait pour l'usine : il résiste à la chaleur, aux vibrations et aux parasites électriques. Il est relié à des <b>entrées</b> (capteurs, boutons, fins de course) et à des <b>sorties</b> (moteurs, vannes, voyants).",
  "Il travaille en <b>cycle</b> : il lit toutes ses entrées, exécute son programme, écrit toutes ses sorties, puis recommence. Un cycle dure en général de quelques millisecondes à quelques dizaines de millisecondes."],
 image="Un feu de carrefour obéit à un petit automate : il regarde l'heure et les boutons des piétons, applique sa règle, et change les couleurs.",
 exemples=[
  ("Le démarrage d'une pompe", "L'automate vérifie le niveau du ballon et la position des vannes avant d'autoriser le démarrage, puis surveille la pression de refoulement."),
  ("Le skid de comptage", "Sur un skid de comptage, l'automate gère les vannes de chaque ligne et les séquences d'étalonnage."),
  ("L'arrêt d'urgence", "Un automate de sécurité, certifié pour un niveau SIL, met l'installation en position sûre si une mesure dépasse son seuil."),
  ('TurnTag, des automates réécrits à distance', "Fin juillet 2026, des scripts baptisés TurnTag ont réécrit les valeurs internes de centaines d'automates Rockwell joignables depuis Internet, sans exploiter de faille ni d'identifiant : temporisations d'alarme allongées, contournements et arrêts forcés, alarmes réduites au silence. Selon Dragos, les automates où la fonction CIP Security était active ont résisté (actu de décembre 2026).")],
 terrain=[
  "Les grandes unités sont pilotées par un système de contrôle distribué (SNCC, ou DCS en anglais) ; les automates commandent les équipements autonomes : compresseurs, skids, stations de pompage.",
  "Les programmes sont écrits dans les langages de la norme IEC 61131-3 : schéma à contacts (ladder), blocs fonctionnels, texte structuré.",
  "Toute modification de programme suit une procédure de gestion des modifications, avec sauvegarde et essais."],
 choix=dict(mode="dim", titre="Dimensionnement et choix des composants",
  intro="Dimensionner un automate, c'est compter ses entrées et sorties, puis choisir le processeur, les cartes et le niveau de sécurité qui conviennent.",
  criteres=[
   "<b>Le nombre d'entrées et de sorties</b> de chaque type (tout-ou-rien, analogiques), avec une réserve pour les évolutions, souvent de 10 à 20 %.",
   "<b>Le temps de cycle nécessaire :</b> une protection de machine rapide demande un cycle court.",
   "<b>La disponibilité :</b> processeur et alimentation doublés si l'arrêt de l'automate arrête la production.",
   "<b>La sécurité :</b> pour une fonction de sécurité, un automate certifié au niveau SIL requis (IEC 61511).",
   "<b>Les communications</b> avec le système de contrôle et les autres équipements (Modbus, Profinet, EtherNet/IP), et la cybersécurité (IEC 62443)."],
  calcul=dict(titre="Exemple : compter les entrées et sorties d'un skid", etapes=[
   "Données : le skid compte 40 entrées tout-ou-rien (TOR), 24 sorties TOR, 12 entrées analogiques (4-20 mA) et 6 sorties analogiques. On garde 20 % de réserve.",
   "Avec la réserve, en arrondissant toujours au-dessus : 40 × 1,2 = 48 entrées TOR ; 24 × 1,2 ≈ 29 sorties TOR ; 12 × 1,2 ≈ 15 entrées analogiques ; 6 × 1,2 ≈ 8 sorties analogiques.",
   "Cartes TOR à 16 voies : 48 / 16 = 3 cartes d'entrées ; 29 / 16 ≈ 1,8, donc 2 cartes de sorties.",
   "Cartes d'entrées analogiques à 8 voies : 15 / 8 ≈ 1,9, donc 2 cartes ; cartes de sorties analogiques à 4 voies : 8 / 4 = 2 cartes.",
   "Bilan : 9 cartes d'entrées et sorties, plus le processeur, l'alimentation et la communication. On vérifie ensuite la place dans le châssis et la consommation électrique."]),
  normes="IEC 61131 (automates programmables ; partie 3 : langages), IEC 61511 (sécurité fonctionnelle des procédés), IEC 62443 (cybersécurité des systèmes industriels)."),
 histoire=[
  ("1968", "La division Hydra-Matic de General Motors veut remplacer les armoires de relais de ses lignes de boîtes de vitesses, longues à recâbler à chaque nouveau modèle. Elle lance un appel d'offres pour un contrôleur électronique programmable."),
  ("1969", "Bedford Associates, où travaille Dick Morley, considéré comme le père de l'automate, construit le Modicon 084 : le premier automate programmable. Son nom vient de ce qu'il était le 84e projet de la société."),
  ("Années 1970", "L'automate se répand dans toute l'industrie. Le langage à contacts reprend le dessin des schémas de relais, pour que les électriciens s'y retrouvent."),
  ("1993", "Première édition de la norme IEC 61131-3, qui unifie les langages de programmation des automates."),
  ("2010", "L'attaque informatique Stuxnet, qui visait des automates, est révélée : la cybersécurité industrielle devient une priorité."),
  ('2026', "L'entreprise Dragos décrit TurnTag, le dixième logiciel malveillant connu visant les systèmes de contrôle industriels : il écrit dans les automates comme un logiciel légitime. La première défense reste de ne pas exposer les automates sur Internet.")],
 sources=[
  ("Article « Programmable logic controller », Wikipédia en anglais, partie History (consulté en décembre 2026).", "https://en.wikipedia.org/wiki/Programmable_logic_controller"),
  ("IEC 61131-3:1993, <i>Automates programmables – Partie 3 : langages de programmation</i> (1re édition).", None),
  ("IEC 62443, sécurité des systèmes d'automatisation et de commande industriels.", None),
  ("E. Kovacs, « 10th Known ICS Malware 'Turntag' Hit Hundreds of PLCs », SecurityWeek, 10 décembre 2026.", 'https://securityweek.com/10th-known-ics-malware-turntag-hit-hundreds-of-plcs')],
 liens=[("L'automate, le cerveau des usines", "/informatique/#p00"), ("Instrumentation et automatisme", "/instrumentation/"), ("Le capteur intelligent", "/concepts/capteur-intelligent/"), ('TurnTag : des automates réécrits à distance', '/actu/turntag-automates/')],
 svg=S("Un automate dans son châssis reçoit les signaux des capteurs, calcule et commande un moteur et une vanne, en cycle",
  '<rect x="150" y="70" width="180" height="160" rx="8" class="bx"/>'
  '<rect x="162" y="84" width="26" height="132" rx="3" class="fi"/><rect x="194" y="84" width="26" height="132" rx="3" class="ln wbg"/><rect x="226" y="84" width="26" height="132" rx="3" class="ln wbg"/><rect x="258" y="84" width="26" height="132" rx="3" class="ln wbg"/><rect x="290" y="84" width="26" height="132" rx="3" class="ln wbg"/>'
  '<text x="164" y="248" class="sk">UC</text><text x="200" y="248" class="sk">E</text><text x="232" y="248" class="sk">E</text><text x="264" y="248" class="sk">S</text><text x="296" y="248" class="sk">S</text>'
  '<circle cx="50" cy="100" r="16" class="ln"/><circle cx="50" cy="150" r="16" class="ln"/><circle cx="50" cy="200" r="16" class="ln"/>'
  '<path class="ln" d="M66 100H150M66 150H150M66 200H150"/><text x="24" y="58" class="sk">capteurs</text>'
  '<path class="ln" d="M330 120H392M330 190H392"/><circle cx="414" cy="120" r="22" class="ln"/><text x="406" y="127" class="lb s">M</text>'
  '<path class="ln" d="M392 176v28l44-28v28z"/><text x="392" y="58" class="sk">actionneurs</text>'
  '<path class="lc thick" d="M150 312a90 26 0 1 1 180 0" marker-end="url(#ah)"/>'
  '<text x="70" y="300" class="sk c">1 lire</text><text x="212" y="276" class="sk c">2 calculer</text><text x="350" y="300" class="sk c">3 écrire</text>'
  '<text x="150" y="346" class="sk">… et recommencer, sans fin</text>')),

# ---------------------------------------------------------------- Pôle 4
dict(
 slug="intelligence-artificielle", pole=4,
 titre="L'intelligence artificielle, c'est quoi ?",
 sous="Des programmes qui apprennent à partir d'exemples",
 chapo="L'intelligence artificielle regroupe les programmes capables de faire des tâches qu'on croyait réservées à l'humain : reconnaître, prévoir, résumer, décider. La plupart n'ont pas de règles écrites à la main : ils apprennent à partir de données.",
 definition=[
  "L'<b>intelligence artificielle</b> (IA) est un domaine de l'informatique qui cherche à faire réaliser par des machines des tâches demandant de l'intelligence : comprendre un texte, reconnaître une image, prévoir une panne, planifier.",
  "Aujourd'hui, l'essentiel de l'IA repose sur l'<b>apprentissage automatique</b> : au lieu d'écrire les règles, on montre au programme des milliers d'exemples et il ajuste lui-même un <b>modèle</b>. Les <b>réseaux de neurones profonds</b> sont des modèles de très grande taille, et l'<b>IA générative</b> (comme les assistants conversationnels) en est une famille qui produit du texte, des images ou du code."],
 image="Un apprenti soudeur ne lit pas un manuel de mille règles : il regarde des centaines de bonnes et de mauvaises soudures, et finit par les reconnaître d'un coup d'œil. L'apprentissage automatique fonctionne de la même façon, avec des données.",
 exemples=[
  ("Prévoir une panne", "À partir de l'historique des vibrations et des températures, un modèle repère les signes qui précèdent la casse d'un compresseur."),
  ("Lire des documents", "Un assistant d'IA générative résume un cahier des charges ou retrouve une exigence dans des centaines de pages de spécifications."),
  ("Inspecter par l'image", "Des photos prises par drone sont analysées pour repérer la corrosion sur une torche ou une structure offshore.")],
 terrain=[
  "Maintenance prédictive des machines tournantes et des capteurs.",
  "Optimisation de procédé : proposer des réglages qui économisent de l'énergie.",
  "Bureau d'études : recherche dans la documentation, aide à la rédaction, contrôle de cohérence de listes et de plans, toujours relus par un ingénieur.",
  "Limites : l'IA peut se tromper avec assurance (on parle d'« hallucinations » pour l'IA générative). Elle ne remplace ni les calculs réglementaires ni la signature de l'ingénieur."],
 choix=dict(mode="methode", titre="Méthode de choix",
  intro="En informatique, on ne « dimensionne » pas une IA comme une pompe. On suit une démarche en six étapes pour choisir la bonne solution, et pour savoir quand il n'en faut pas. La fiche « Comment choisir un modèle d'IA » la détaille sur un exemple, avec un arbre de décision illustré.",
  etapes=[
   ("Le besoin", "Une question précise et mesurable (« ce roulement va-t-il casser dans le mois ? ») plutôt qu'un vague « utiliser l'IA ». Si une règle simple ou un calcul physique suffit, pas besoin d'IA."),
   ("Les données", "Existent-elles, en quantité et en qualité ? Les bonnes réponses sont-elles connues (pannes passées notées) ? Sans données propres, pas d'apprentissage."),
   ("Le type de solution", "Selon le problème et les données : modèle classique sur des mesures, réseau de neurones pour les images, grand modèle de langage pour les textes, détection d'anomalies quand on ne connaît pas les pannes à l'avance."),
   ("Les critères", "Précision attendue, coût d'une erreur, temps de réponse, besoin d'expliquer la réponse, calcul sur place ou dans le cloud, sécurité des données, coût total."),
   ("Le pilote", "Quelques semaines sur un seul équipement, avec un indicateur mesuré et comparé à la situation de départ."),
   ("Le passage à l'échelle", "Étendre pas à pas, avec un humain qui valide les décisions qui comptent, et surveiller le modèle dans le temps, car il peut se dégrader.")],
  calcul=dict(titre="Exemple : trois questions, trois outils", etapes=[
   "« La pression du ballon dépasse-t-elle 12 bar ? » : une simple règle dans l'automate. Pas besoin d'IA.",
   "« Ce compresseur va-t-il tomber en panne ? » : un modèle d'apprentissage automatique, entraîné sur des années de mesures et de pannes passées, testé d'abord sur un seul compresseur.",
   "« Que dit la spécification sur la peinture des supports ? » : un assistant d'IA générative relié aux documents du projet, qui donne la page de référence pour que l'ingénieur vérifie."]),
  normes="Règlement européen sur l'IA (règlement (UE) 2024/1689, dit AI Act) ; ISO/IEC 42001:2023 (système de management de l'IA) ; ISO/IEC 22989 (concepts et vocabulaire de l'IA)."),
 histoire=[
  ("1950", "Alan Turing publie « Computing Machinery and Intelligence » et propose un test : une machine peut-elle converser sans qu'on la distingue d'un humain ?"),
  ("1955-1956", "Le projet de séminaire rédigé en 1955 par John McCarthy, Marvin Minsky, Nathaniel Rochester et Claude Shannon emploie l'expression « intelligence artificielle ». Le séminaire a lieu à Dartmouth à l'été 1956."),
  ("1958", "Frank Rosenblatt présente le perceptron, ancêtre des réseaux de neurones."),
  ("Années 1970-1980", "Les « systèmes experts » codent le savoir d'experts en règles « si… alors ». Ils marchent sur des cas étroits, puis déçoivent : c'est un « hiver de l'IA »."),
  ("1997", "Deep Blue, d'IBM, bat le champion du monde d'échecs Garry Kasparov."),
  ("2012", "Un réseau de neurones profond (AlexNet) domine le concours de reconnaissance d'images ImageNet : l'apprentissage profond décolle."),
  ("2017-2022", "L'architecture « Transformer » (2017) ouvre la voie aux grands modèles de langage ; ChatGPT, lancé en novembre 2022, met l'IA générative entre toutes les mains.")],
 sources=[
  ("A. M. Turing, « Computing Machinery and Intelligence », <i>Mind</i>, vol. 59, 1950.", None),
  ("J. McCarthy, M. Minsky, N. Rochester, C. Shannon, <i>A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence</i>, 1955.", None),
  ("F. Rosenblatt, « The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain », <i>Psychological Review</i>, 1958.", None),
  ("A. Krizhevsky, I. Sutskever, G. Hinton, « ImageNet Classification with Deep Convolutional Neural Networks », NeurIPS, 2012.", None),
  ("A. Vaswani et al., « Attention Is All You Need », NeurIPS, 2017.", None),
  ("Règlement (UE) 2024/1689 sur l'intelligence artificielle, <i>Journal officiel de l'Union européenne</i>, 2024.", None)],
 liens=[("Comment choisir un modèle d'IA", "/concepts/choisir-un-modele-d-ia/"), ("Intelligence artificielle pour l'ingénieur", "/intelligence-artificielle/"), ("L'agent IA", "/concepts/agent-ia/"), ("Un présentateur télé généré par l'IA", "/actu/presentateur-ia/"), ("Huawei et l'IA « agentique »", "/actu/huawei-infrastructure-ia/")],
 svg=S("Des données entrent dans un modèle fait de neurones reliés entre eux, qui donne une réponse",
  '<circle cx="40" cy="110" r="5" class="fi"/><circle cx="66" cy="140" r="5" class="fi"/><circle cx="48" cy="176" r="5" class="fi"/><circle cx="80" cy="200" r="5" class="fi"/><circle cx="56" cy="236" r="5" class="fi"/><circle cx="84" cy="100" r="5" class="fi"/>'
  '<text x="26" y="290" class="sk">données</text><path class="ln" d="M104 170H140" marker-end="url(#ah)"/>'
  '<path class="lc thin" d="M170 110L250 90M170 110L250 150M170 110L250 210M170 110L250 270M170 180L250 90M170 180L250 150M170 180L250 210M170 180L250 270M170 250L250 90M170 250L250 150M170 250L250 210M170 250L250 270M250 90L330 140M250 150L330 140M250 210L330 140M250 270L330 140M250 90L330 220M250 150L330 220M250 210L330 220M250 270L330 220"/>'
  '<circle cx="170" cy="110" r="12" class="bx"/><circle cx="170" cy="180" r="12" class="bx"/><circle cx="170" cy="250" r="12" class="bx"/>'
  '<circle cx="250" cy="90" r="12" class="bx"/><circle cx="250" cy="150" r="12" class="bx"/><circle cx="250" cy="210" r="12" class="bx"/><circle cx="250" cy="270" r="12" class="bx"/>'
  '<circle cx="330" cy="140" r="12" class="bx"/><circle cx="330" cy="220" r="12" class="bx"/>'
  '<text x="200" y="320" class="sk">modèle</text><path class="ln" d="M348 180H384" marker-end="url(#ah)"/>'
  '<rect x="390" y="150" width="78" height="60" rx="10" class="bx"/><text x="398" y="186" class="lb s">réponse</text>'
  '<text x="150" y="40" class="sk c">il apprend à partir d\'exemples</text>')),

dict(
 slug="agent-ia", pole=4,
 titre="L'agent IA",
 sous="Une IA qui ne fait pas que répondre : elle agit",
 chapo="Un assistant d'IA répond à une question. Un agent IA reçoit un objectif, décide lui-même des étapes, utilise des outils (logiciels, bases de données, capteurs) et agit, en vérifiant le résultat.",
 definition=[
  "En IA, un <b>agent</b> est un système qui <b>perçoit</b> son environnement, <b>décide</b> et <b>agit</b> pour atteindre un objectif. Aujourd'hui, le mot désigne surtout un grand modèle de langage relié à des <b>outils</b> : il peut lire des données, lancer un calcul, remplir un formulaire, envoyer une demande.",
  "L'agent travaille en boucle : il observe, planifie l'étape suivante, agit, regarde le résultat, puis recommence jusqu'à atteindre l'objectif ou demander l'avis d'un humain. Plusieurs agents peuvent se répartir le travail : on parle alors de système multi-agents."],
 image="Un assistant, c'est un collègue qui répond quand on lui pose une question. Un agent, c'est un collègue à qui on confie une mission : il va chercher les documents, fait les vérifications, et revient avec le travail fait, ou avec une question.",
 exemples=[
  ("La surveillance d'un puits", "Un agent suit les mesures d'un puits, repère une dérive, rassemble les données utiles et propose une action à l'opérateur."),
  ("La préparation d'un ordre de travail", "À partir d'une alarme, un agent retrouve l'équipement, son historique de maintenance et les pièces en stock, puis prépare l'ordre de travail à valider."),
  ("Le contrôle de documents", "Un agent compare une liste de matériel et les plans, signale les écarts et rédige le rapport de contrôle."),
  ("Le banc d'essai de 50 travaux de mécanicien", "La société Handshake AI a confié à 16 modèles d'IA 50 travaux de conception, de simulation et de fabrication. Dans une relecture humaine d'un de ces modèles, 6 résultats sur 50 étaient bons à envoyer sans retouche. Plus de la moitié des fautes tenaient au jugement d'ingénieur : charge mal appliquée, appuis mal choisis. L'IA prépare, l'ingénieur vérifie et signe.")],
 terrain=[
  "Les compagnies pétrolières déploient des agents aux côtés des opérateurs, pour la surveillance, la maintenance et la sécurité des sites.",
  "Pour chaque agent, on écrit ce qu'il a le droit de faire seul, et ce qui exige une validation humaine.",
  "Toutes ses actions sont enregistrées, pour pouvoir les vérifier après coup."],
 choix=dict(mode="methode", titre="Méthode de choix",
  intro="Un agent ne se dimensionne pas en kilowatts ni en millimètres. On le choisit et on le règle avec une démarche pas à pas, centrée sur ce qu'on lui laisse faire.",
  etapes=[
   ("Décrire la mission", "Quel travail précis l'agent doit-il faire, avec quel résultat attendu, et comment saura-t-on qu'il l'a bien fait ?"),
   ("Lister les outils et les droits", "Les logiciels et données dont il a besoin, et pas plus. Lecture seule chaque fois que c'est possible."),
   ("Fixer le niveau d'autonomie", "Proposer seulement, agir après validation, ou agir seul dans des limites précises. Plus l'action est irréversible, plus la validation humaine s'impose."),
   ("Vérifier les données", "Un agent branché sur des données fausses agit mal, et vite."),
   ("Prévoir la traçabilité", "Chaque décision et chaque action doivent pouvoir être relues et expliquées."),
   ("Faire un essai pilote", "D'abord en « observation » (l'agent propose, l'humain fait), puis on élargit pas à pas si les résultats sont bons."),
   ("Compter les coûts et la sécurité", "Licences, calcul, intégration, et respect des règles de cybersécurité du site si l'agent touche au réseau industriel.")],
  calcul=dict(titre="Exemple : régler l'autonomie d'un agent de maintenance", etapes=[
   "Lire l'historique des pannes et préparer un rapport : l'agent agit seul, car il n'y a aucun risque et tout est relu.",
   "Créer un ordre de travail dans le logiciel de maintenance : l'agent prépare, un technicien valide.",
   "Arrêter une pompe ou changer un réglage du procédé : jamais seul. L'agent alerte, l'opérateur décide et agit."]),
  normes="Règlement européen sur l'IA (règlement (UE) 2024/1689) ; ISO/IEC 42001:2023 (management de l'IA) ; IEC 62443 pour les réseaux industriels."),
 histoire=[
  ("1995", "Stuart Russell et Peter Norvig publient <i>Artificial Intelligence: A Modern Approach</i>, qui présente toute l'IA comme l'étude d'« agents » qui perçoivent et agissent."),
  ("Années 1990-2000", "Les systèmes multi-agents servent déjà à la simulation, à la logistique ou au pilotage de réseaux, avec des règles écrites à la main."),
  ("2022", "Des chercheurs (méthode ReAct, Yao et ses collègues) montrent qu'un grand modèle de langage peut alterner raisonnement et actions sur des outils."),
  ("2023-2024", "Les grands modèles de langage apprennent à appeler des logiciels et des services externes : les outils pour construire des agents se multiplient."),
  ("2026", "À la conférence annuelle de la SPE, de nombreux intervenants décrivent des milliers d'agents IA au travail dans les compagnies pétrolières ; la question devient celle de la confiance et du contrôle humain.")],
 sources=[
  ("S. Russell et P. Norvig, <i>Artificial Intelligence: A Modern Approach</i>, Prentice Hall, 1995.", None),
  ("S. Yao et al., « ReAct: Synergizing Reasoning and Acting in Language Models », 2022 (publié à ICLR 2023).", None),
  ("T. Jacobs, « As Thousands of AI Agents Enter the Ranks, Oil and Gas Producers Must Grapple With Trust, Autonomy, and 'Psychological Safety' », <i>Journal of Petroleum Technology</i>, décembre 2026.", "https://jpt.spe.org/as-thousands-of-ai-agents-enter-the-ranks-oil-and-gas-producers-must-grapple-with-trust-autonomy-and-psychological-safety-restricted"),
  ("Règlement (UE) 2024/1689 sur l'intelligence artificielle, 2024.", None),
  ('D. Edwards, « AI models still fall short of professional mechanical engineering standards, study finds », <i>Robotics & Automation News</i>, 21 décembre 2026.', 'https://roboticsandautomationnews.com/2026/12/21/ai-models-still-fall-short-of-professional-mechanical-engineering-standards-study-finds/109191/')],
 liens=[("Des milliers d'agents IA arrivent dans les compagnies pétrolières", "/actu/agents-ia-petrole/"), ("Agents IA : la méthode de mise en œuvre en 6 étapes", "/actu/agents-ia-petrole/#mise-en-oeuvre"), ("Huawei et l'IA « agentique »", "/actu/huawei-infrastructure-ia/"), ("L'intelligence artificielle, c'est quoi ?", "/concepts/intelligence-artificielle/"), ("Comment choisir un modèle d'IA", "/concepts/choisir-un-modele-d-ia/"), ("L'IA face à 50 travaux de mécanicien", '/actu/ia-genie-mecanique-atlas/')],
 svg=S("La boucle d'un agent IA : observer, planifier, agir, vérifier, autour d'un objectif, avec une validation humaine avant les actions sensibles",
  '<circle cx="210" cy="180" r="112" class="lc dash"/>'
  '<path class="lc thick" d="M286 98l10 12-15 2M302 252l-12 10-2-15M134 262l-10-12 15-2M118 108l12-10 2 15"/>'
  '<rect x="160" y="50" width="100" height="40" rx="20" class="bx"/><text x="174" y="76" class="lb s">Observer</text>'
  '<rect x="270" y="160" width="110" height="40" rx="20" class="bx"/><text x="284" y="186" class="lb s">Planifier</text>'
  '<rect x="168" y="270" width="84" height="40" rx="20" class="fi"/><text x="186" y="296" class="lb s w">Agir</text>'
  '<rect x="40" y="160" width="100" height="40" rx="20" class="bx"/><text x="52" y="186" class="lb s">Vérifier</text>'
  '<text x="172" y="186" class="sk c">objectif</text>'
  '<circle cx="410" cy="268" r="14" class="ln"/><path class="ln" d="M384 330c0-24 12-36 26-36s26 12 26 36"/><path class="ln dash" d="M256 290H380"/>'
  '<text x="350" y="252" class="sk">validation</text><text x="350" y="356" class="sk">humaine</text>'
  '<text x="300" y="40" class="sk">outils : données,</text><text x="300" y="64" class="sk">logiciels, capteurs</text>')),

# ---------------------------------------------------------------- Pôle 5
dict(
 slug="atmosphere-explosive-atex", pole=5,
 titre="L'atmosphère explosive (ATEX)",
 sous="Pourquoi une étincelle suffit-elle parfois à tout faire sauter ?",
 chapo="Un gaz, une vapeur ou une poussière mélangés à l'air peuvent exploser au contact d'une étincelle ou d'une surface chaude. La démarche ATEX consiste à repérer ces zones et à y installer du matériel qui ne peut pas les enflammer.",
 definition=[
  "Une <b>atmosphère explosive</b> est un mélange d'air et d'une substance inflammable (gaz, vapeur, brouillard ou poussière) dans des proportions telles qu'une source d'inflammation peut le faire exploser. Il faut trois éléments, le <b>triangle du feu</b> : un combustible, un comburant (l'oxygène de l'air) et une source d'inflammation.",
  "Pour les poussières, il faut en plus qu'elles soient <b>en suspension</b> et dans un volume <b>confiné</b> : on parle de pentagone de l'explosion. Une première petite explosion peut soulever la poussière déposée et en déclencher une seconde, bien plus violente."],
 image="Un tas de farine brûle mal. Le même kilo de farine soufflé en nuage devant une flamme s'enflamme d'un coup.",
 exemples=[
  ("La zone autour d'une bride", "Autour d'une bride ou d'une pompe qui transporte du gaz, une petite fuite reste possible : on y classe une zone où le matériel électrique doit être certifié."),
  ("Le silo et l'élévateur à godets", "Dans une usine de granulés de bois ou un silo à grains, la poussière en suspension rend dangereux le moindre roulement qui chauffe."),
  ("Le permis de feu", "Meuler ou souder en zone classée exige de mesurer l'absence de gaz et un permis de travail spécifique.")],
 terrain=[
  "On établit un plan de classement des zones et on signale leur entrée par le panneau triangulaire jaune « Ex ».",
  "On choisit moteurs, éclairages, capteurs et outils portatifs selon la zone, d'après leur marquage Ex.",
  "On nettoie régulièrement les dépôts de poussière : ils sont le combustible de l'explosion secondaire."],
 choix=dict(mode="dim", titre="Dimensionnement et choix des composants",
  intro="En zone ATEX, chaque matériel électrique ou mécanique est choisi d'après cinq critères, qui se lisent sur sa plaque et son certificat.",
  criteres=[
   "<b>La zone,</b> selon la fréquence de présence de l'atmosphère explosive : zones 0, 1 et 2 pour les gaz, 20, 21 et 22 pour les poussières (0 ou 20 : présente en permanence ou longtemps ; 2 ou 22 : seulement en cas d'anomalie, et brièvement).",
   "<b>La catégorie du matériel :</b> au moins la catégorie 1 en zone 0 ou 20, la catégorie 2 en zone 1 ou 21, la catégorie 3 en zone 2 ou 22.",
   "<b>Le groupe de gaz :</b> IIA (propane), IIB (éthylène), IIC (hydrogène, acétylène), du moins au plus facile à enflammer. Un matériel IIC convient à tous les gaz.",
   "<b>La classe de température :</b> la surface du matériel doit rester sous la température d'auto-inflammation du produit. T1 = 450 °C, T2 = 300 °C, T3 = 200 °C, T4 = 135 °C, T5 = 100 °C, T6 = 85 °C au maximum.",
   "<b>Le mode de protection :</b> enveloppe antidéflagrante (Ex d), sécurité augmentée (Ex e), sécurité intrinsèque (Ex i)…"],
  calcul=dict(titre="Exemple : choisir un moteur pour une zone à gaz", etapes=[
   "Données : une pompe de condensat en zone 1. Le produit est un mélange d'hydrocarbures dont la température d'auto-inflammation est d'environ 240 °C, classé dans le groupe de gaz IIA.",
   "Zone 1 : il faut au moins un matériel de catégorie 2, marqué « II 2G ».",
   "Classe de température : la surface doit rester sous 240 °C. T3 garantit au plus 200 °C : T3 convient, comme T4, T5 ou T6.",
   "Groupe : un matériel IIA, IIB ou IIC convient pour un gaz IIA.",
   "Choix : par exemple un moteur marqué « II 2G Ex db IIB T3 Gb », dont on vérifie le certificat du constructeur."]),
  normes="Directive 2014/34/UE (matériels pour atmosphères explosives) et directive 1999/92/CE (protection des travailleurs) ; IEC 60079-10-1 et 10-2 (classement des zones gaz et poussières) ; IEC 60079-14 (conception des installations électriques) ; NFPA 660 (poussières combustibles, États-Unis)."),
 histoire=[
  ("1815", "Humphry Davy invente la lampe de sûreté des mineurs : une toile métallique refroidit la flamme et l'empêche d'enflammer le grisou de la mine."),
  ("1906", "Le 10 mars, la catastrophe de Courrières, dans le Pas-de-Calais : un coup de poussier (explosion de poussière de charbon) tue officiellement 1 099 mineurs. C'est la pire catastrophe minière d'Europe."),
  ("XXe siècle", "Les modes de protection du matériel électrique (enveloppe antidéflagrante, sécurité intrinsèque) se développent, puis sont normalisés par la CEI dans la série IEC 60079."),
  ("1994 et 1999", "L'Europe adopte les directives ATEX : 94/9/CE pour les matériels, 1999/92/CE pour la sécurité des travailleurs. La première est remplacée en 2014 par la directive 2014/34/UE."),
  ("2025-2026", "Explosion de poussière de bois à Fremont (Nebraska, États-Unis) : trois morts. Dans son rapport final, l'enquêteur fédéral CSB recommande une règle nationale fondée sur la norme NFPA 660.")],
 sources=[
  ("H. Davy, « On the fire-damp of coal mines, and on methods of lighting the mines so as to prevent its explosion », <i>Philosophical Transactions of the Royal Society</i>, 1816.", None),
  ("Article « Catastrophe de Courrières », Wikipédia en français (consulté en décembre 2026).", "https://fr.wikipedia.org/wiki/Catastrophe_de_Courri%C3%A8res"),
  ("Directive 2014/34/UE du 26 février 2014 ; directive 1999/92/CE du 16 décembre 1999 ; directive 94/9/CE du 23 mars 1994.", None),
  ("IEC 60079-0 (règles générales) et IEC 60079-10-1 (classement des emplacements, gaz).", None),
  ("Notre actu : « Explosion de poussières de bois : le rapport final de l'enquêteur américain » (source : U.S. Chemical Safety Board).", "/actu/explosion-poussieres-fremont/")],
 liens=[("Explosion de poussières de bois : le rapport final du CSB", "/actu/explosion-poussieres-fremont/"), ("HSE et sécurité des procédés", "/hse/"), ("Les barrières de sécurité", "/concepts/barrieres-de-securite/")],
 svg=S("Le triangle du feu : combustible, oxygène de l'air et source d'inflammation ; pour les poussières, il faut aussi la dispersion et le confinement",
  '<path d="M240 40L410 300H70Z" class="bx thick"/>'
  '<path class="lc thick" d="M232 66l14 16-10 4 16 20"/><text x="268" y="70" class="lb s">source d\'inflammation</text>'
  '<text x="24" y="330" class="lb s">combustible</text><text x="350" y="330" class="lb s">oxygène (air)</text>'
  '<path d="M218 196l22-36 22 36z" class="fy"/><text x="230" y="190" class="lb s">Ex</text>'
  '<text x="164" y="250" class="sk">gaz, vapeur ou poussière</text>'
  '<text x="20" y="356" class="sk c">poussières : + dispersion + confinement</text>')),

dict(
 slug="barrieres-de-securite", pole=5,
 titre="Les barrières de sécurité",
 sous="Pourquoi un accident n'arrive-t-il presque jamais pour une seule raison ?",
 chapo="Entre un danger et un accident, une installation empile des barrières : conception, alarmes, automates de sécurité, soupapes, procédures. L'accident arrive quand toutes ont un trou au même moment.",
 definition=[
  "Une <b>barrière de sécurité</b> est un moyen, technique ou humain, qui empêche un événement dangereux ou en limite les conséquences. Les barrières de <b>prévention</b> agissent avant l'événement (régulation, alarme, arrêt automatique) ; celles de <b>protection</b> agissent après (soupape, détection de gaz, rideau d'eau, plan d'urgence).",
  "Le psychologue britannique James Reason a popularisé l'image du <b>fromage suisse</b> : chaque barrière est une tranche, avec des trous (pannes, erreurs, maintenance oubliée). L'accident passe quand les trous s'alignent. D'où la règle : plusieurs barrières <b>indépendantes</b>."],
 image="En voiture, la ceinture, l'airbag, les freins ABS et le code de la route sont des barrières. Aucune n'est parfaite ; ensemble, elles rendent l'accident grave rare.",
 exemples=[
  ("La montée en pression", "Régulation de pression, puis alarme haute, puis arrêt automatique par l'automate de sécurité, puis soupape : quatre barrières pour un même danger."),
  ("Le permis de travail", "Le permis et la consignation sont des barrières d'organisation : ils empêchent de redémarrer un équipement en cours d'intervention."),
  ("La fuite de gaz", "Détecteurs de gaz, fermeture automatique des vannes, coupure des sources d'inflammation, ventilation : on limite les conséquences."),
  ("La procédure d'urgence de Port Talbot", "En 2022, à l'aciérie Tata Steel de Port Talbot, une procédure d'urgence ajoutée vers 2008 sans analyse de gestion des modifications a libéré du gaz de haut fourneau là où des gens travaillaient : quinze personnes exposées. Une procédure d'urgence est aussi une barrière : modifiée sans analyse, elle peut déplacer le danger (actu de décembre 2026)."),
  ('Le caillebotis signalé, jamais réparé', "Au Royaume-Uni, dans une station d'épuration de Widnes, des attaches manquantes sur une passerelle avaient été signalées trois fois en quelques mois. La zone n'a pas été barrée et la grille a cédé en septembre 2024 : un sous-traitant est tombé d'environ quatre mètres. Une barrière dégradée que personne ne répare ni n'isole n'existe plus que sur le papier.")],
 terrain=[
  "Les études de danger (HAZOP, nœud papillon) recensent les barrières en place pour chaque scénario d'accident.",
  "Chaque barrière critique est testée périodiquement : un automate de sécurité ou une soupape jamais testés ne sont des barrières que sur le papier.",
  "Une barrière mise hors service (alarme shuntée, vanne bloquée) est enregistrée, autorisée et limitée dans le temps."],
 choix=dict(mode="dim", titre="Dimensionnement et choix des composants",
  intro="On choisit et on dimensionne les barrières pour que chaque scénario d'accident atteigne le niveau de risque que l'entreprise accepte. Chaque barrière doit remplir cinq conditions.",
  criteres=[
   "<b>Efficace :</b> elle arrête vraiment le scénario, et assez vite.",
   "<b>Indépendante :</b> elle ne dépend pas du même capteur, de la même alimentation ou de la même personne que la cause ou qu'une autre barrière.",
   "<b>Fiable :</b> sa probabilité de défaillance à la sollicitation (PFD) est estimée, puis maintenue par des tests.",
   "<b>Vérifiable :</b> on peut contrôler qu'elle fonctionne.",
   "<b>Chiffrée :</b> la méthode LOPA (analyse des couches de protection) combine les barrières pour vérifier que le scénario atteint l'objectif ; s'il manque un facteur, on ajoute une fonction instrumentée de sécurité d'un niveau SIL adapté."],
  calcul=dict(titre="Exemple : une analyse LOPA simplifiée", etapes=[
   "Scénario : la vanne de régulation de sortie d'un ballon se ferme par erreur. Fréquence de cette défaillance : environ 0,1 fois par an (valeur type).",
   "Barrière 1, alarme de pression haute et réaction de l'opérateur : on compte qu'elle échoue une fois sur 10 (PFD = 0,1).",
   "Barrière 2, soupape de sécurité bien entretenue : échec une fois sur 100 (PFD = 0,01).",
   "Fréquence de la rupture du ballon : 0,1 × 0,1 × 0,01 = 0,0001 par an, soit une fois en 10 000 ans.",
   "Si l'entreprise exige moins de 0,000 01 par an (une fois en 100 000 ans) pour un tel accident, il manque un facteur 10 : on ajoute une fonction instrumentée de sécurité de niveau SIL 1 (PFD comprise entre 0,1 et 0,01)."]),
  normes="IEC 61511 (systèmes instrumentés de sécurité) ; CCPS, <i>Layer of Protection Analysis</i> (2001) ; directive Seveso III (2012/18/UE) en Europe."),
 histoire=[
  ("1988", "Le 6 juillet, la plateforme Piper Alpha explose en mer du Nord : 167 morts. Une pompe dont la soupape avait été déposée pour maintenance est redémarrée : le permis de travail n'avait pas transmis l'information."),
  ("1990", "James Reason publie <i>Human Error</i>, où il développe l'idée de défaillances latentes qui s'alignent ; l'image du « fromage suisse » s'impose dans les années 1990. La même année, le rapport Cullen sur Piper Alpha conduit à exiger de chaque installation offshore britannique un dossier de sécurité (<i>safety case</i>)."),
  ("2001", "Le CCPS, centre de sécurité des procédés de l'AIChE, publie la méthode LOPA, qui chiffre l'apport de chaque couche de protection."),
  ("2003", "Première édition de la norme IEC 61511 sur les systèmes instrumentés de sécurité dans l'industrie des procédés."),
  ("2005", "À la raffinerie de Texas City, plusieurs barrières manquent en même temps (mesure et alarme de niveau, évent à l'air libre, bâtiments trop proches) : 15 morts.")],
 sources=[
  ("Lord Cullen, <i>The Public Inquiry into the Piper Alpha Disaster</i>, HMSO, 1990.", None),
  ("J. Reason, <i>Human Error</i>, Cambridge University Press, 1990 ; <i>Managing the Risks of Organizational Accidents</i>, Ashgate, 1997.", None),
  ("CCPS, <i>Layer of Protection Analysis: Simplified Process Risk Assessment</i>, AIChE, 2001.", None),
  ("IEC 61511-1, sécurité fonctionnelle, systèmes instrumentés de sécurité pour les industries de transformation (1re édition, 2003).", None),
  ("U.S. Chemical Safety Board, <i>Investigation Report: Refinery Explosion and Fire, BP Texas City</i>, 2007.", None),
  ('HSE, « Tata Steel UK Limited fined £750,000 after workers exposed to toxic blast furnace gas at Port Talbot », communiqué du 8 décembre 2026.', 'https://press.hse.gov.uk/2026/12/08/tata-steel-uk-limited-fined-750000-after-workers-exposed-to-toxic-blast-furnace-gas-at-port-talbot/'),
  ('HSE, « United Utilities fined £600,000 after man fell into storage tank and raised alarm with smart watch », communiqué du 23 décembre 2026.', 'https://press.hse.gov.uk/2026/12/23/united-utilities-fined-600000-after-man-fell-into-storage-tank-and-raised-alarm-with-smart-watch/')],
 liens=[("Piper Alpha", "/procedes/#p01"), ("La raffinerie de Texas City", "/procedes/#p11"), ("La redondance", "/informatique/#p10"), ("La soupape de sécurité", "/concepts/soupape-de-securite/"), ("Port Talbot : la procédure d'urgence jamais analysée", '/actu/tata-steel-gaz-haut-fourneau/'), ('Widnes : le caillebotis signalé, jamais réparé', '/actu/caillebotis-united-utilities/')],
 svg=S("Le modèle du fromage suisse : quatre barrières percées de trous ; quand les trous s'alignent, le danger traverse et devient un accident",
  '<path d="M110 74l40-30v214l-40 30z" class="bx"/><path d="M190 74l40-30v214l-40 30z" class="bx"/><path d="M270 74l40-30v214l-40 30z" class="bx"/><path d="M350 74l40-30v214l-40 30z" class="bx"/>'
  '<ellipse cx="130" cy="164" rx="8" ry="14" class="hole"/><ellipse cx="210" cy="164" rx="8" ry="14" class="hole"/><ellipse cx="290" cy="164" rx="8" ry="14" class="hole"/><ellipse cx="370" cy="164" rx="8" ry="14" class="hole"/>'
  '<ellipse cx="136" cy="100" rx="6" ry="10" class="hole"/><ellipse cx="214" cy="232" rx="7" ry="11" class="hole"/><ellipse cx="294" cy="96" rx="6" ry="10" class="hole"/><ellipse cx="372" cy="240" rx="6" ry="9" class="hole"/><ellipse cx="128" cy="236" rx="5" ry="8" class="hole"/>'
  '<path class="lc thick" d="M30 164H452" marker-end="url(#ah)"/>'
  '<text x="10" y="148" class="sk">danger</text><text x="410" y="148" class="sk c">accident</text>'
  '<text x="96" y="320" class="sk">conception</text><text x="190" y="340" class="sk">alarme</text><text x="262" y="320" class="sk">automate</text><text x="344" y="340" class="sk">soupape</text>')),

# ---------------------------------------------------------------- Pôle 6
dict(
 slug="chemin-critique", pole=6,
 titre="Le chemin critique",
 sous="Quelles tâches font vraiment la date de fin d'un projet ?",
 chapo="Dans un planning, quelques tâches s'enchaînent sans aucune marge : c'est le chemin critique. Un jour de retard sur l'une d'elles, c'est un jour de retard sur tout le projet. Les autres tâches ont de la marge.",
 definition=[
  "Un projet est découpé en <b>tâches</b>, chacune avec sa durée et ses liens : telle tâche ne peut commencer que quand telle autre est finie. Le <b>chemin critique</b> est la plus longue chaîne de tâches liées, du début à la fin. Sa durée est la durée minimale du projet.",
  "La <b>marge</b> d'une tâche est le retard qu'elle peut prendre sans décaler la fin du projet. Sur le chemin critique, la marge est nulle."],
 image="Pour un repas, la cuisson du riz prend 20 minutes et la salade 10. La salade a 10 minutes de marge ; le riz est sur le chemin critique : s'il démarre en retard, tout le monde mange en retard.",
 exemples=[
  ("L'arrêt de maintenance d'une raffinerie", "Ouvrir, nettoyer, inspecter et refermer une colonne est souvent sur le chemin critique : on y met les meilleures équipes et on prépare les pièces à l'avance."),
  ("Les équipements à long délai", "Compresseurs, gros échangeurs ou transformateurs demandent des mois de fabrication : leur commande pilote souvent tout le projet."),
  ("Le bureau d'études", "Les plans de tuyauterie attendent les plans des équipements du fournisseur : ce lien met parfois les études sur le chemin critique."),
  ('Le gaz de Mounda, au Gabon', "La première production du bloc gazier Mounda est visée fin 2028 dans un scénario accéléré, sous réserve des procédures réglementaires et environnementales et de la décision finale d'investissement, avant la pose d'un gazoduc d'environ 20 km : chaque maillon de cette chaîne est sur le chemin critique de la première production (actu de décembre 2026)."),
  ("L'usine flottante UTM, au Nigeria", "La décision finale d'investissement n'a été prise qu'une fois trois conditions réunies : un contrat de gaz sur 15 ans, un acheteur pour 80 % du gaz liquéfié et un financement mené par 11 banques. Une condition en retard aurait repoussé la décision, donc le chantier. La production est visée pour 2031.")],
 terrain=[
  "Le planning est construit dans un logiciel (Primavera P6, MS Project…) qui calcule automatiquement le chemin critique.",
  "Chaque semaine, on met à jour l'avancement et on regarde si le chemin critique a changé.",
  "Pour rattraper un retard, on agit sur les tâches critiques : renfort d'équipe, travail en parallèle, nouvelle séquence."],
 choix=dict(mode="methode", titre="Méthode pas à pas : bâtir un planning",
  intro="Un planning ne se dimensionne pas comme une pièce, mais il se construit avec méthode. Voici les étapes, dans l'ordre.",
  etapes=[
   ("Découper le projet", "Lister les livrables, puis les tâches qui y mènent, à un niveau de détail utile pour piloter : de quelques jours à quelques semaines par tâche."),
   ("Relier les tâches", "Chaque tâche a au moins un prédécesseur et un successeur ; pas de dates imposées à la main sans raison."),
   ("Estimer les durées", "Avec ceux qui feront le travail, à partir des quantités et des rendements."),
   ("Calculer le chemin critique", "Le logiciel trouve la plus longue chaîne et la marge de chaque tâche."),
   ("Affecter les ressources", "Une équipe ne peut pas être à deux endroits : le lissage des ressources peut allonger le chemin critique."),
   ("Protéger les tâches à risque", "Sur les tâches critiques incertaines, garder une réserve de temps identifiée."),
   ("Suivre chaque semaine", "Mettre à jour l'avancement, regarder si le chemin critique a changé, décider des actions.")],
  calcul=dict(titre="Exemple : trouver le chemin critique", etapes=[
   "Tâches : A, préparer le chantier (3 jours) ; B, poser les supports (5 jours, après A) ; C, livrer la tuyauterie (2 jours, après A) ; D, monter la tuyauterie (4 jours, après B et C).",
   "Chemin A → B → D : 3 + 5 + 4 = 12 jours.",
   "Chemin A → C → D : 3 + 2 + 4 = 9 jours.",
   "Le chemin le plus long fait 12 jours : A, B et D sont critiques, et le projet dure au moins 12 jours.",
   "Marge de C : D ne peut commencer qu'à la fin du jour 8 (fin de B), alors que C finit à la fin du jour 5. C peut prendre 3 jours de retard sans rien décaler."]),
  normes="Project Management Institute, <i>Guide PMBOK</i> et <i>Practice Standard for Scheduling</i> ; recommandations de planification de l'AACE International."),
 histoire=[
  ("Années 1910", "Henry Gantt popularise le diagramme à barres qui porte son nom, pour suivre le travail dans les ateliers."),
  ("1957", "James Kelley (Remington Rand) et Morgan Walker (DuPont) mettent au point la méthode du chemin critique (CPM), pour planifier la construction et l'arrêt d'usines chimiques."),
  ("1958", "La marine américaine crée la méthode PERT pour piloter le programme de missiles Polaris, avec des durées incertaines."),
  ("Années 1960-1980", "Les ordinateurs, puis les micro-ordinateurs, mettent le calcul du chemin critique à la portée de tous les projets."),
  ("Aujourd'hui", "Les grands projets pétroliers et gaziers suivent des plannings de milliers de tâches, mis à jour chaque semaine.")],
 sources=[
  ("J. E. Kelley et M. R. Walker, « Critical-Path Planning and Scheduling », <i>Proceedings of the Eastern Joint Computer Conference</i>, 1959.", None),
  ("D. G. Malcolm, J. H. Roseboom, C. E. Clark, W. Fazar, « Application of a Technique for Research and Development Program Evaluation », <i>Operations Research</i>, 1959.", None),
  ("W. Clark, <i>The Gantt Chart: A Working Tool of Management</i>, 1922.", None),
  ("Project Management Institute, <i>Practice Standard for Scheduling</i>.", None),
  ("T. Yabangoye, « Relance du bloc gazier Mounda : le Gabon signe un contrat de 15 millions de dollars d'investissement avec Frazoil », Gabonreview, 10 décembre 2026.", 'https://www.gabonreview.com/relance-du-bloc-gazier-mounda-le-gabon-signe-un-contrat-de-15-millions-de-dollars-dinvestissement-avec-oilserv/'),
  ('Oil & Gas Journal, « Partners take FID on 1.5-million tpy UTM FLNG offshore Nigeria », décembre 2026.', 'https://www.ogj.com/pipelines-transportation/lng/news/55427038/partners-take-fid-on-15-million-tpy-utm-flng-offshore-nigeria')],
 liens=[("Management de projet et d'équipe", "/management/"), ("Le défi : le retard qui ne coûte rien sur un planning", "/#defi"), ("La loi de Pareto", "/concepts/loi-de-pareto/"), ('Gabon : le gaz de Mounda pour six centrales', '/actu/gabon-gaz-mounda/'), ('Nigeria : la décision finale pour UTM FLNG', '/actu/utm-flng-decision-finale/')],
 svg=S("Un réseau de quatre tâches : le chemin A, B, D est critique (12 jours), la tâche C a 3 jours de marge",
  '<rect x="20" y="150" width="80" height="50" rx="10" class="fi"/><text x="34" y="182" class="lb s w">A · 3 j</text>'
  '<rect x="180" y="60" width="80" height="50" rx="10" class="fi"/><text x="194" y="92" class="lb s w">B · 5 j</text>'
  '<rect x="180" y="240" width="80" height="50" rx="10" class="bx"/><text x="194" y="272" class="lb s">C · 2 j</text>'
  '<rect x="340" y="150" width="80" height="50" rx="10" class="fi"/><text x="354" y="182" class="lb s w">D · 4 j</text>'
  '<path class="lc thick" d="M100 166L176 96" marker-end="url(#ah)"/><path class="lc thick" d="M260 96L336 166" marker-end="url(#ah)"/>'
  '<path class="ln" d="M100 184L176 254" marker-end="url(#ah)"/><path class="ln" d="M260 254L336 184" marker-end="url(#ah)"/>'
  '<path class="ln" d="M420 175H462" marker-end="url(#ah)"/><text x="424" y="150" class="sk">fin</text>'
  '<text x="276" y="292" class="sk">marge : 3 jours</text>'
  '<text x="40" y="40" class="sk c">chemin critique : 12 jours</text><text x="40" y="340" class="sk">A, puis C, puis D : 9 jours seulement</text>')),

dict(
 slug="loi-de-pareto", pole=6,
 titre="La loi de Pareto, ou règle des 80/20",
 sous="Par où commencer quand tout semble prioritaire ?",
 chapo="Souvent, une petite partie des causes produit l'essentiel des effets : quelques types de pannes font la plupart des arrêts. Le diagramme de Pareto les fait apparaître, pour traiter d'abord ce qui compte.",
 definition=[
  "La <b>loi de Pareto</b>, ou règle des 80/20, est une observation : dans beaucoup de situations, une minorité de causes explique la majorité des effets. Le chiffre 80/20 n'est pas une loi physique ; c'est un ordre de grandeur qui rappelle que les causes n'ont pas toutes le même poids.",
  "Le <b>diagramme de Pareto</b> classe les causes de la plus fréquente (ou la plus coûteuse) à la moins fréquente, en barres, avec une courbe du cumul en pourcentage. On voit d'un coup d'œil les quelques causes qui comptent vraiment."],
 image="Sur votre téléphone, vous utilisez sans doute une poignée d'applications la plupart du temps, et les dizaines d'autres très rarement.",
 exemples=[
  ("Les pannes des pompes", "Sur un an d'interventions, garnitures mécaniques et roulements représentent souvent l'essentiel des arrêts : on cible d'abord ces deux causes."),
  ("Les défauts en fabrication", "Quelques types de défauts (soudures, cotes, peinture) concentrent la plupart des réserves du contrôle qualité."),
  ("Les commentaires sur les plans", "Quelques erreurs qui reviennent (repères, nomenclatures, cotes) font la majorité des commentaires du client : une liste de vérification les élimine.")],
 terrain=[
  "En maintenance, pour choisir les équipements et les causes de pannes à traiter en priorité.",
  "En qualité, comme outil de base de l'amélioration continue, avant l'analyse des causes (les 5 pourquoi, le diagramme d'Ishikawa).",
  "En gestion de projet, pour concentrer les efforts sur les risques et les postes de coût les plus lourds."],
 choix=dict(mode="methode", titre="Méthode pas à pas : faire un Pareto",
  intro="Il n'y a pas de composant à dimensionner : la loi de Pareto est une méthode d'analyse. Voici comment l'appliquer.",
  etapes=[
   ("Choisir le critère", "Nombre d'événements, durée d'arrêt ou coût : le classement change selon le critère."),
   ("Choisir la période", "Assez longue pour être représentative, souvent une année."),
   ("Relever et classer les causes", "Des causes bien codées, sans fourre-tout « divers » trop gros, sinon le diagramme ment."),
   ("Trier et cumuler", "Classer de la plus grande à la plus petite et calculer le pourcentage cumulé."),
   ("Agir sur les premières causes", "Chercher la cause profonde de chacune et la traiter."),
   ("Recommencer", "Refaire le diagramme après les actions : les causes suivantes passent en tête.")],
  calcul=dict(titre="Exemple : 100 arrêts de pompes en un an", etapes=[
   "Relevé des causes : garnitures mécaniques 45 arrêts ; roulements 25 ; accouplement et alignement 10 ; cavitation 8 ; moteur électrique 6 ; instrumentation 4 ; divers 2. Total : 100.",
   "Classement et cumul : garnitures 45 % ; avec les roulements 70 % ; avec l'accouplement 80 % ; avec la cavitation 88 % ; puis 94 %, 98 % et 100 %.",
   "Lecture : 3 causes sur 7 expliquent 80 % des arrêts. Les 2 premières en expliquent déjà 70 %.",
   "Action : on traite d'abord les garnitures (choix du modèle, circuit d'arrosage, formation au montage) et les roulements (graissage, alignement), puis on refait le relevé l'année suivante."]),
  normes="ISO 9001 (amélioration continue) ; le diagramme de Pareto fait partie des « sept outils de base de la qualité »."),
 histoire=[
  ("1896-1897", "L'économiste Vilfredo Pareto, professeur à l'université de Lausanne, publie son <i>Cours d'économie politique</i> : il y étudie la répartition très inégale des revenus et des richesses."),
  ("Fin des années 1940", "Joseph Juran, spécialiste américain de la qualité, voit que les pertes de qualité se concentrent aussi sur quelques causes. Il cherche un nom court pour ce principe et choisit celui de Pareto."),
  ("1951", "Juran publie le principe dans la première édition de son <i>Quality Control Handbook</i>. En 1954, il parle des « quelques causes vitales » face aux « nombreuses causes secondaires »."),
  ("1974", "Juran reconnaît que le nom était un raccourci : Pareto avait étudié la richesse, pas ce principe général. Il dit qu'il aurait dû l'appeler « principe de Juran ». Le nom de Pareto est resté.")],
 sources=[
  ("V. Pareto, <i>Cours d'économie politique</i>, Lausanne, F. Rouge, 1896-1897.", None),
  ("J. M. Juran, « Setting the Record Straight » (« The Non-Pareto Principle; Mea Culpa »), Juran Institute, 1974.", "https://www.juran.com/wp-content/uploads/2021/03/The-Non-Pareto-Principle-1974.pdf"),
  ("J. M. Juran, <i>Quality Control Handbook</i>, 1re édition, McGraw-Hill, 1951.", None),
  ("Article « Pareto principle », Wikipédia en anglais (consulté en décembre 2026).", "https://en.wikipedia.org/wiki/Pareto_principle")],
 liens=[("Management de projet et d'équipe", "/management/"), ("La cavitation et le NPSH", "/concepts/cavitation-et-npsh/"), ("Le chemin critique", "/concepts/chemin-critique/")],
 svg=S("Un diagramme de Pareto : sept causes de pannes classées en barres décroissantes et la courbe du cumul ; trois causes font 80 % des arrêts",
  '<path class="ln" d="M60 300H440M60 300V60"/>'
  '<rect x="70" y="201" width="40" height="99" class="fi"/><rect x="122" y="245" width="40" height="55" class="fi"/><rect x="174" y="278" width="40" height="22" class="fi"/>'
  '<rect x="226" y="282" width="40" height="18" class="bx"/><rect x="278" y="287" width="40" height="13" class="bx"/><rect x="330" y="291" width="40" height="9" class="bx"/><rect x="382" y="296" width="40" height="4" class="bx"/>'
  '<path class="ln dash" d="M60 124H440"/><text x="18" y="130" class="lb s">80 %</text><text x="14" y="86" class="lb s">100 %</text>'
  '<path class="lc thick" d="M90 201L142 146L194 124L246 106L298 93L350 84L402 80"/>'
  '<circle cx="90" cy="201" r="4" class="fi"/><circle cx="142" cy="146" r="4" class="fi"/><circle cx="194" cy="124" r="4" class="fi"/>'
  '<text x="66" y="324" class="sk">garnitures</text><text x="150" y="344" class="sk">roulements</text>'
  '<text x="230" y="214" class="sk c">3 causes = 80 % des arrêts</text>')),
]

# ---------------------------------------------------------------- Pôle 7
CONCEPTS += [
dict(
 slug="ventilation-naturelle", pole=7,
 titre="La ventilation naturelle",
 sous="Comment rafraîchir un bâtiment sans climatiseur ?",
 chapo="Le vent et la différence de température suffisent à renouveler l'air d'un bâtiment. Bien orientées et bien placées, les ouvertures ventilent et rafraîchissent, sans moteur ni électricité.",
 definition=[
  "La <b>ventilation naturelle</b> fait circuler l'air dans un bâtiment grâce à deux moteurs gratuits : le <b>vent</b>, qui pousse l'air d'une façade à l'autre (ventilation traversante), et le <b>tirage thermique</b>, ou effet cheminée : l'air chaud, plus léger, monte et sort par le haut, tandis que de l'air plus frais entre par le bas.",
  "Elle sert à deux choses : apporter l'<b>air neuf</b> nécessaire à la santé des occupants, et <b>rafraîchir</b> les personnes et le bâtiment. En climat chaud et humide, c'est surtout la vitesse de l'air sur la peau qui donne une sensation de fraîcheur."],
 image="Ouvrez deux fenêtres opposées : le courant d'air s'installe. Ouvrez une lucarne en haut d'une cage d'escalier : l'air chaud s'échappe par le haut, comme la fumée d'une cheminée.",
 exemples=[
  ("La base vie d'un chantier", "Des bungalows orientés face au vent dominant, avec des ouvertures sur deux façades opposées et une toiture ventilée, restent vivables avec moins de climatisation."),
  ("Le local technique ou l'atelier", "Des grilles basses et des aérateurs en toiture évacuent la chaleur des machines et des armoires électriques."),
  ("L'architecture traditionnelle", "Toits hauts et débordants, murs ajourés, maisons sur pilotis : les constructions traditionnelles des pays chauds utilisent ces principes depuis longtemps."),
  ('Le campus Baobab, à Dakar', "Neuf niveaux enveloppés d'écrans en terre cuite perforée, des coursives ouvertes et une stratégie qui utilise les vents dominants de Dakar : le campus de l'ISM, achevé en 2025, fonctionne sans système central de climatisation. Selon l'équipe de conception, les écrans et les terrasses profondes réduisent d'environ 60 % les apports solaires directs annuels (actu de décembre 2026).")],
 terrain=[
  "On oriente les façades principales face au vent dominant et on perce des ouvertures sur deux façades opposées : c'est la ventilation traversante.",
  "On prévoit des ouvertures hautes (lanterneau, faîtage ventilé) pour l'effet cheminée, et on protège les ouvertures du soleil et de la pluie (débords de toiture, brise-soleil).",
  "Dans l'industrie, la ventilation naturelle d'un abri ou d'un local de compresseurs sert aussi à diluer une petite fuite de gaz : la norme IEC 60079-10-1 en tient compte pour classer les zones ATEX.",
  "Quand l'air extérieur est trop chaud ou trop humide, la ventilation naturelle ne suffit plus : on la complète par des ventilateurs de plafond, ou une climatisation limitée aux heures les plus chaudes."],
 choix=dict(mode="dim", titre="Dimensionnement et choix des composants",
  intro="Dimensionner la ventilation naturelle, c'est choisir la place et la surface des ouvertures pour obtenir le débit d'air voulu, avec le vent et sans vent.",
  criteres=[
   "<b>Le besoin d'air neuf :</b> le débit minimal pour la santé, fixé par la réglementation. En France, par exemple, le Code du travail demande 25 m³/h par occupant dans un bureau.",
   "<b>Le besoin de rafraîchissement :</b> évacuer la chaleur du soleil, des personnes et des équipements demande en général bien plus d'air que le seul besoin d'air neuf.",
   "<b>Les moteurs disponibles :</b> la vitesse et la direction du vent dominant du site, et la hauteur entre les ouvertures basses et hautes pour le tirage thermique.",
   "<b>La surface et la place des ouvertures :</b> calculées avec les formules des guides de conception. Règle courante : la ventilation traversante est efficace jusqu'à une profondeur d'environ cinq fois la hauteur sous plafond, celle d'un seul côté jusqu'à environ deux fois et demie.",
   "<b>Les contraintes :</b> bruit, poussière, pluie battante, insectes, sécurité des ouvertures la nuit."],
  calcul=dict(titre="Exemple : le débit d'un effet cheminée", etapes=[
   "Données : un bureau de 10 m × 6 m × 3 m (180 m³), quatre occupants. Une ouverture basse et une ouverture haute, séparées de 3 m en hauteur ; surface efficace équivalente des deux ouvertures A = 1 m², coefficient de décharge Cd = 0,6. Air intérieur à 31 °C, air extérieur à 28 °C : écart ΔT = 3 K. Température moyenne absolue T ≈ 303 K.",
   "Formule du tirage thermique (guides du CIBSE) : Q = Cd × A × √(2 × g × h × ΔT / T).",
   "Calcul : 2 × 9,81 × 3 × 3 / 303 ≈ 0,58 ; √0,58 ≈ 0,76 m/s ; Q = 0,6 × 1 × 0,76 ≈ 0,46 m³/s, soit environ 1 650 m³/h.",
   "Renouvellement d'air : 1 650 / 180 ≈ 9 volumes par heure, bien plus que le besoin d'air neuf des quatre occupants (4 × 25 = 100 m³/h).",
   "Limite : en climat tropical, l'écart de température entre dedans et dehors est faible, et le débit baisse avec lui (il varie comme la racine carrée de ΔT). Le vent, quand il souffle, apporte souvent bien plus : on dimensionne les ouvertures pour les deux effets, et on vérifie le cas sans vent."]),
  normes="CIBSE AM10 (ventilation naturelle des bâtiments non résidentiels) ; EN 16798-1 (critères d'ambiance intérieure) ; ANSI/ASHRAE 55 (confort thermique, modèle adaptatif) ; IEC 60079-10-1 (ventilation et classement des zones ATEX) ; Code du travail français, articles R4222-1 et suivants (aération des locaux de travail)."),
 histoire=[
  ("Ier siècle av. J.-C.", "Dans son traité <i>De architectura</i>, l'architecte romain Vitruve recommande d'adapter les maisons au climat de chaque région et de tracer les rues en tenant compte des vents."),
  ("1963", "Victor Olgyay publie <i>Design with Climate</i>, qui pose les bases de l'architecture bioclimatique : partir du climat pour concevoir le bâtiment."),
  ("1986", "L'architecte égyptien Hassan Fathy publie <i>Natural Energy and Vernacular Architecture</i>, sur les capteurs de vent, les cours et les autres procédés de l'architecture traditionnelle des pays chauds."),
  ("1996", "À Harare, au Zimbabwe, ouvre l'Eastgate Centre de l'architecte Mick Pearce. Inspiré des termitières, il stocke la fraîcheur de la nuit dans ses murs massifs et fait monter l'air chaud par des cheminées, ce qui réduit fortement le besoin de climatisation."),
  ("2004", "La norme américaine ASHRAE 55 adopte un modèle de confort « adaptatif », issu notamment des travaux de Richard de Dear et Gail Brager : dans un bâtiment ventilé naturellement, les occupants acceptent des températures plus élevées.")],
 sources=[
  ("Vitruve, <i>De architectura</i>, livre I, chap. 6, et livre VI, chap. 1 ; traduction anglaise de M. H. Morgan, <i>The Ten Books on Architecture</i>, Harvard University Press, 1914.", None),
  ("V. Olgyay, <i>Design with Climate: Bioclimatic Approach to Architectural Regionalism</i>, Princeton University Press, 1963.", None),
  ("H. Fathy, <i>Natural Energy and Vernacular Architecture</i>, University of Chicago Press, 1986.", None),
  ("Article « Eastgate Centre, Harare », Wikipédia en anglais (consulté en décembre 2026).", "https://en.wikipedia.org/wiki/Eastgate_Centre,_Harare"),
  ("R. de Dear et G. Brager, « Thermal comfort in naturally ventilated buildings: revisions to ASHRAE Standard 55 », <i>Energy and Buildings</i>, 2002 ; ANSI/ASHRAE Standard 55-2004.", None),
  ("CIBSE, <i>AM10: Natural ventilation in non-domestic buildings</i> (guide de conception, formules du tirage thermique et de la ventilation par le vent).", None),
  ("Code du travail (France), article R4222-6 : débits minimaux d'air neuf par occupant.", None),
  ("K. Barandy, « perforated terracotta wraps bechu & associés' vertical university campus in senegal », designboom, 11 décembre 2026.", 'https://www.designboom.com/architecture/perforated-terracotta-bechu-associes-university-campus-senegal-dakar-baobab/')],
 liens=[("Architecture bioclimatique et confort tropical", "/architecture-bioclimatique/"), ("L'atmosphère explosive (ATEX)", "/concepts/atmosphere-explosive-atex/"), ("Le BIM, ou maquette numérique du bâtiment", "/concepts/bim/"), ('Dakar : le campus Baobab sans climatisation centrale', '/actu/campus-baobab-dakar/')],
 svg=S("Coupe d'un bâtiment : le vent entre par une ouverture basse, traverse la pièce, et l'air chaud monte et sort par une ouverture haute",
  '<circle cx="62" cy="54" r="20" class="fy"/><path class="ln" d="M62 20v-8M62 96v-8M28 54h-8M104 54h-8M38 30l-6-6M86 78l6 6M38 78l-6 6M86 30l6-6"/>'
  '<path d="M150 300V150L270 80L390 150V300Z" class="bx"/><path class="ln" d="M120 300H440"/>'
  '<rect x="146" y="236" width="8" height="40" class="wbg"/><path class="ln" d="M146 236h8M146 276h8"/>'
  '<rect x="252" y="80" width="36" height="14" class="wbg"/><path class="ln" d="M246 92h48M270 80v-8"/>'
  '<path class="lc" style="stroke-width:3" d="M60 256H170" marker-end="url(#ah)"/><path class="lc" style="stroke-width:3" d="M184 256C250 256 260 220 266 120" marker-end="url(#ah)"/><path class="lc" style="stroke-width:3" d="M270 74V30" marker-end="url(#ah)"/>'
  '<path class="ln dash" d="M330 270V170M350 270V190M310 270V190"/><path class="ln" d="M324 178l6-10 6 10M344 198l6-10 6 10M304 198l6-10 6 10"/>'
  '<path class="ln" d="M420 160V280M412 160H428M412 280H428"/><text x="428" y="226" class="lb s">h</text>'
  '<text x="18" y="236" class="sk c">vent dominant</text><text x="296" y="156" class="sk">air chaud</text><text x="286" y="40" class="sk c">sortie haute</text>'
  '<text x="40" y="346" class="sk">entrée basse + sortie haute = air renouvelé</text>')),

dict(
 slug="bim", pole=7,
 titre="Le BIM, ou maquette numérique du bâtiment",
 sous="Pourquoi tout le monde travaille-t-il sur la même maquette 3D ?",
 chapo="Le BIM remplace la pile de plans séparés par une maquette numérique partagée : chaque mur, poutre ou tuyau y est un objet avec ses informations. Architecte, ingénieurs et entreprises travaillent sur la même base et repèrent les conflits avant le chantier.",
 definition=[
  "Le <b>BIM</b> (<i>Building Information Modelling</i>, modélisation des informations du bâtiment) est une façon de travailler autour d'une <b>maquette numérique</b> en 3D. Chaque élément n'y est pas un simple trait : c'est un <b>objet</b> qui porte ses informations (dimensions, matériau, fabricant, prix, date de pose…).",
  "Chaque métier produit sa maquette (architecture, structure, réseaux de fluides, électricité), et on les assemble régulièrement pour la <b>coordination</b> : on détecte les conflits, comme une gaine qui traverse une poutre, et on en tire les plans, les métrés et les nomenclatures. Le format ouvert <b>IFC</b> permet d'échanger les maquettes entre logiciels différents."],
 image="Avant, chaque musicien répétait sa partition seul, et l'on découvrait les fausses notes le jour du concert, c'est-à-dire sur le chantier. Avec le BIM, tout l'orchestre répète sur la même partition.",
 exemples=[
  ("La détection de conflits", "Avant de lancer la fabrication, on superpose la maquette de structure et celle des tuyauteries : chaque collision trouvée à l'écran est une reprise évitée sur le chantier."),
  ("Du modèle au plan d'exécution", "Plans d'exécution, plans d'atelier et nomenclatures sont extraits de la maquette : quand elle change, les plans suivent."),
  ("Les usines et les plateformes", "Dans l'Oil & Gas, les maquettes 3D d'usine (Plant 3D, Smart 3D, PDMS…) suivent la même logique depuis longtemps : le BIM l'a apportée au bâtiment.")],
 terrain=[
  "Le maître d'ouvrage fixe ses exigences dans un cahier des charges BIM ; l'équipe y répond par une convention BIM (ou plan d'exécution BIM) : qui modélise quoi, avec quel niveau de détail, dans quel format, à quel moment.",
  "Des réunions de coordination régulières passent en revue les conflits détectés et décident qui modifie quoi.",
  "À la livraison, la maquette « telle que construite » sert à l'exploitation et à la maintenance du bâtiment."],
 choix=dict(mode="methode", titre="Méthode de choix : mettre en place le BIM sur un projet",
  intro="Le BIM ne se dimensionne pas comme une poutre : c'est une organisation et des outils numériques. On le met en place pas à pas, en partant des usages attendus.",
  etapes=[
   ("Définir les usages", "Pour quoi faire ? Coordination entre métiers, extraction des plans et des métrés, planning en 4D, exploitation du bâtiment… Chaque usage a un coût."),
   ("Fixer le niveau de détail par phase", "Une maquette d'esquisse n'a pas besoin des boulons. On définit, phase par phase, le niveau de détail géométrique et d'information attendu de chaque objet."),
   ("Choisir les formats d'échange", "Le format ouvert IFC pour échanger entre logiciels différents, et le format BCF pour signaler et suivre les problèmes de coordination."),
   ("Choisir les logiciels", "Selon les métiers et les habitudes de l'équipe (Revit, ArchiCAD, Tekla, Advance Steel, Plant 3D…), en vérifiant qu'ils échangent proprement en IFC."),
   ("Organiser le partage", "Un espace de travail commun, des règles de nommage et de versions, un responsable par maquette, selon la norme ISO 19650."),
   ("Faire un essai et former", "Tester les échanges sur une petite partie du projet avant de généraliser, et former chacun à son rôle."),
   ("Contrôler avant chaque remise", "Vérifier les maquettes (conflits, informations manquantes) avant de sortir chaque série de plans.")],
  calcul=dict(titre="Exemple : le niveau de détail d'un escalier métallique selon la phase", etapes=[
   "Esquisse : un simple volume qui montre l'emplacement et l'encombrement de l'escalier.",
   "Avant-projet : les marches, le garde-corps et les dimensions principales, pour vérifier le passage et la hauteur libre.",
   "Exécution : chaque limon, platine et boulon, avec les profilés et les nuances d'acier, pour sortir les plans d'atelier et la nomenclature.",
   "Exploitation : l'objet garde les informations utiles (fabricant, protection anticorrosion, date de pose) pour la maintenance."]),
  normes="ISO 19650 (organisation de l'information des projets en BIM) ; ISO 16739 (format IFC) ; BIMForum, <i>Level of Development Specification</i> (niveaux de développement des objets)."),
 histoire=[
  ("1974-1975", "Charles Eastman, chercheur américain, décrit le <i>Building Description System</i> : une base de données qui décrit un bâtiment par ses éléments, et d'où l'on tire les plans. C'est l'idée du BIM avant le mot."),
  ("1987", "Lancement d'ArchiCAD, de la société hongroise Graphisoft, l'un des premiers logiciels de maquette 3D du bâtiment sur ordinateur personnel."),
  ("Années 1990", "Des industriels du logiciel et de la construction s'associent dans ce qui deviendra buildingSMART, pour créer un format d'échange ouvert : l'IFC."),
  ("2011", "Le gouvernement britannique annonce qu'il exigera le BIM collaboratif en 3D sur ses projets à partir de 2016."),
  ("2013", "Le format IFC devient une norme internationale : ISO 16739."),
  ("2018", "Publication de la norme internationale ISO 19650, qui organise le travail collaboratif en BIM.")],
 sources=[
  ("C. Eastman, « An Outline of the Building Description System », Carnegie-Mellon University, 1974 ; « The use of computers instead of drawings in building design », <i>AIA Journal</i>, 1975.", None),
  ("Article « Building information modeling », Wikipédia en anglais, partie History (consulté en décembre 2026).", "https://en.wikipedia.org/wiki/Building_information_modeling"),
  ("ISO 16739:2013, <i>Industry Foundation Classes (IFC) for data sharing in the construction and facility management industries</i>.", None),
  ("ISO 19650-1, <i>Organization and digitization of information about buildings and civil engineering works, including building information modelling (BIM)</i>, 2018.", None)],
 liens=[("Du plan d'architecte au plan d'exécution (BIM)", "/bim-et-plans/"), ("Comment choisir un modèle d'IA", "/concepts/choisir-un-modele-d-ia/"), ("La ventilation naturelle", "/concepts/ventilation-naturelle/")],
 svg=S("Trois maquettes de métiers (architecture, structure, réseaux) assemblées en une maquette commune où un conflit entre une poutre et un tuyau est repéré",
  '<rect x="14" y="40" width="120" height="44" rx="10" class="bx"/><text x="26" y="68" class="lb s">architecture</text>'
  '<rect x="14" y="104" width="120" height="44" rx="10" class="bx"/><text x="34" y="132" class="lb s">structure</text>'
  '<rect x="14" y="168" width="120" height="44" rx="10" class="bx"/><text x="40" y="196" class="lb s">réseaux</text>'
  '<path class="ln" d="M134 62L190 120M134 126H190M134 190L190 140" /><path class="ln" d="M190 130H210" marker-end="url(#ah)"/>'
  '<path d="M300 60L440 120V280L300 340L220 300V140Z" class="bx"/><path class="ln" d="M220 140L360 200V340M360 200L440 120"/>'
  '<path class="ln" d="M230 220L350 272M230 236L350 288"/><path class="lc thick" d="M300 180V330"/>'
  '<circle cx="300" cy="254" r="22" class="lc"/><text x="300" y="40" class="sk c">conflit repéré</text><path class="lc dash" d="M340 50L318 236"/>'
  '<text x="14" y="256" class="sk">maquette commune</text><text x="14" y="282" class="sk">d\'où plans et métrés</text>')),
]
