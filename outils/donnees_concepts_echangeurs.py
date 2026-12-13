# -*- coding: utf-8 -*-
"""Fiches Concepts clés liées au dossier « Dimensionner un échangeur de chaleur » (pôle 02).
Même format que outils/donnees_concepts.py. CONCEPTS = version française ; CONCEPTS_EN = version anglaise (mêmes slugs).
Les chiffres des exemples viennent du script public/procedes/echangeurs-de-chaleur/calcul_echangeurs_E101_E102.py.
Règle : rien d'inventé ; chaque repère historique vient d'une référence listée dans « sources »."""
from donnees_concepts import S

ART = "/procedes/echangeurs-de-chaleur/"

SVG_ECH = S("Un échangeur tubes-calandre : le fluide froid traverse les tubes, le fluide chaud circule autour en zigzag entre les chicanes",
  '<rect x="90" y="110" width="300" height="130" rx="10" class="bx"/>'
  '<path class="ln" d="M90 120H50V230H90M390 120H430V230H390"/>'
  + ''.join(f'<path class="ln thin" d="M96 {y}H384"/>' for y in (132, 152, 172, 192, 212, 228)) +
  '<path class="ln" d="M150 110V200M210 150V240M270 110V200M330 150V240"/>'
  '<path class="lc thick" d="M120 70V130Q140 215 180 160Q210 110 240 160Q270 215 300 160Q330 110 360 220V285" marker-end="url(#ah)"/>'
  '<path class="ln" d="M60 230V290M60 120V60" marker-end="url(#ah)"/>'
  '<text x="112" y="58" class="lb">chaud</text><text x="330" y="312" class="lb">chaud</text>'
  '<text x="24" y="318" class="sk">froid (tubes)</text><text x="64" y="50" class="sk">froid</text>'
  '<text x="200" y="98" class="sk c">calandre</text><text x="196" y="270" class="sk">chicanes</text>')

SVG_DTLM = S("Profil de température à contre-courant : le fluide chaud baisse de 220 à 110 °C, le fluide froid monte de 40 à 90 °C ; écarts de 130 K et 70 K aux deux bouts",
  '<path class="ln" d="M60 320V50M60 320H440" marker-end="url(#ah)"/>'
  '<path class="lc thick" d="M60 76C160 120 300 170 420 208"/>'
  '<path class="ln thick" d="M60 232C170 254 300 280 420 292"/>'
  '<path class="ln dash" d="M70 80V228M410 206V290"/>'
  '<text x="78" y="160" class="lb">ΔT1</text><text x="340" y="254" class="lb">ΔT2</text>'
  '<text x="74" y="64" class="sk c">220 °C</text><text x="372" y="196" class="sk c">110 °C</text>'
  '<text x="74" y="252" class="sk">90 °C</text><text x="380" y="312" class="sk">40 °C</text>'
  '<text x="140" y="352" class="sk">longueur de l\'échangeur</text>')

SVG_U = S("La chaleur traverse cinq couches en série : film chaud, encrassement, paroi, encrassement, film froid ; U regroupe toutes ces résistances",
  '<rect x="40" y="60" width="110" height="200" class="bx"/><rect x="150" y="60" width="40" height="200" class="fy"/>'
  '<rect x="190" y="60" width="40" height="200" class="fi"/><rect x="230" y="60" width="40" height="200" class="fy"/><rect x="270" y="60" width="110" height="200" class="fw"/>'
  '<path class="lc thick" d="M50 100C110 100 140 110 150 120L190 140L230 180L270 196C320 210 360 214 372 214"/>'
  '<text x="70" y="50" class="lb">1/ho</text><text x="156" y="290" class="sk">Rfo</text><text x="198" y="290" class="sk">Rw</text><text x="238" y="290" class="sk">Rfi</text><text x="300" y="50" class="lb">1/hi</text>'
  '<text x="404" y="150" class="lb big">U</text><text x="60" y="330" class="sk">1/U = somme des résistances</text>')

CONCEPTS = [
dict(
 slug="echangeur-de-chaleur", pole=2,
 titre="L'échangeur de chaleur",
 sous="Comment chauffer un fluide avec un autre sans les mélanger ?",
 chapo="Un échangeur fait passer la chaleur d'un fluide chaud à un fluide froid à travers une paroi. En raffinerie, il récupère la chaleur des produits pour réchauffer le brut, et le four brûle moins de combustible.",
 definition=[
  "Un <b>échangeur de chaleur</b> met deux fluides de part et d'autre d'une paroi métallique. Le plus chaud cède de la chaleur, le plus froid la reçoit, sans jamais se mélanger.",
  "Sa taille se résume à une équation : <b>Q = U · A · F · DTLM</b>. La puissance Q dépend de la facilité d'échange U, de la surface A et de l'écart moyen de température (DTLM corrigée par F). Dimensionner, c'est trouver A, puis l'organiser en tubes, passes et chicanes."],
 image="Une bouilloire posée sur une plaque chauffe l'eau à travers son fond, sans que la flamme touche l'eau. Un échangeur fait la même chose, en continu, sur des milliers de mètres carrés de tubes.",
 exemples=[
  ("La préchauffe du brut", "Avant le four de distillation, le brut traverse une série d'échangeurs chauffés par le gazole et le résidu qui sortent chauds de la colonne : c'est de la chaleur récupérée au lieu d'être perdue."),
  ("Le refroidisseur à eau de mer", "Sur une plateforme, le gaz comprimé ou le pétrole sont refroidis par l'eau de mer, souvent dans des échangeurs à plaques ou des tubes-calandre à tubes en titane."),
  ("L'aéroréfrigérant", "Là où l'eau manque, des ventilateurs soufflent l'air sur des tubes à ailettes : c'est le grand toit de ventilateurs au-dessus des racks de tuyauterie.")],
 terrain=[
  "Le procédé fixe la puissance et les températures ; le bureau d'études dimensionne l'appareil ; le fabricant le calcule mécaniquement et le construit.",
  "En exploitation, on suit les températures et les pertes de charge : quand l'échange baisse, l'appareil s'encrasse et un nettoyage est prévu à l'arrêt suivant.",
  "Le tuyauteur garde la place pour extraire le faisceau et prévoit des manchettes démontables sur les tubulures."],
 choix=dict(mode="dim", titre="Dimensionnement et choix des composants",
  intro="On choisit d'abord la famille d'échangeur, puis on dimensionne la surface et la géométrie.",
  criteres=[
   "<b>La famille :</b> tubes-calandre pour les fortes pressions et températures et les fluides sales ; plaques pour la compacité à pression modérée ; aéroréfrigérant quand l'eau manque ; double tube pour les petites puissances.",
   "<b>Qui passe où :</b> le fluide qui encrasse, qui corrode ou qui a la plus forte pression va dans les tubes.",
   "<b>La surface :</b> A = Q / (U · F · DTLM), avec une marge de 10 à 25 %.",
   "<b>La géométrie :</b> diamètre et longueur des tubes, nombre de passes, pas, chicanes, pour garder de bonnes vitesses et des pertes de charge dans le budget.",
   "<b>La mécanique :</b> pressions et températures de calcul, matériaux, surépaisseur de corrosion, plaques tubulaires (TEMA, ASME VIII)."],
  calcul=dict(titre="Exemple : E-101, préchauffe du brut par le gazole", etapes=[
   "Brut 56 t/h chauffé de 40 à 90 °C, cp ≈ 2 000 J/kg.K : Q = 15,56 × 2 000 × 50 ≈ 1 556 kW.",
   "Gazole de 220 à 110 °C : DTLM = 96,9 K ; facteur F = 0,891 (1 passe calandre, 4 passes tubes).",
   "Coefficient global calculé par la méthode de Kern, encrassement compris : U ≈ 313 W/m².K.",
   "Surface nécessaire : A = 1 555 556 / (313 × 0,891 × 96,9) ≈ 57,6 m².",
   "Choix : 136 tubes de 25,4 mm × 6,1 m, soit 66,2 m² installés (marge 15 %). Le détail est dans le dossier complet."]),
  normes="TEMA ; API 660 (tubes-calandre), API 661 (aéroréfrigérants), API 662 (plaques) ; ASME Section VIII Division 1."),
 histoire=[
  ("1923", "Richard Seligman invente le premier échangeur à plaques commercialement viable."),
  ("1939", "Création de TEMA, l'association américaine des fabricants d'échangeurs tubulaires, dont la norme fixe encore la construction des tubes-calandre (10e édition en 2019)."),
  ("1950", "Donald Q. Kern publie <i>Process Heat Transfer</i>, qui devient le manuel de référence du dimensionnement."),
  ("1962", "Douze entreprises fondent HTRI aux États-Unis pour mener ensemble des recherches sur les échangeurs.")],
 sources=[
  ("Wikipedia, Plate heat exchanger (Richard Seligman, 1923).", "https://en.wikipedia.org/wiki/Plate_heat_exchanger"),
  ("Wikipedia, Tubular Exchanger Manufacturers Association (fondée en 1939 ; 10e édition, 2019).", "https://en.wikipedia.org/wiki/Tubular_Exchanger_Manufacturers_Association"),
  ("D. Q. Kern, <i>Process Heat Transfer</i>, McGraw-Hill, 1950.", None),
  ("HTRI, About (fondé en 1962 par 12 entreprises).", "https://htri.net/about"),
  ("Core &amp; Nexus, Dimensionner un échangeur de chaleur.", ART)],
 liens=[("Dimensionner un échangeur de chaleur (dossier complet)", ART), ("La DTLM et le facteur F", "/concepts/dtlm/"), ("Le coefficient d'échange global U", "/concepts/coefficient-d-echange-global/"), ("Le thème Procédés", "/procedes/")],
 svg=SVG_ECH),

dict(
 slug="dtlm", pole=2,
 titre="La DTLM et le facteur F",
 sous="Quel écart de température faut-il prendre dans un échangeur ?",
 chapo="Dans un échangeur, l'écart de température entre les deux fluides change d'un bout à l'autre. La DTLM est la bonne moyenne de cet écart ; le facteur F la corrige quand l'écoulement n'est pas à contre-courant pur.",
 definition=[
  "La <b>DTLM</b> (différence de température logarithmique moyenne) vaut <b>(ΔT1 − ΔT2) / ln(ΔT1 / ΔT2)</b>, où ΔT1 et ΔT2 sont les écarts entre fluide chaud et fluide froid aux deux bouts de l'appareil, à contre-courant.",
  "Le <b>facteur F</b> (inférieur ou égal à 1) tient compte des passes : dans un tubes-calandre à plusieurs passes côté tubes, une partie de l'appareil travaille à co-courant. On l'obtient à partir de deux rapports de températures, <b>R</b> et <b>P</b>. On vise F ≥ 0,8."],
 image="Deux voitures qui roulent en sens inverse se croisent toujours avec un grand écart de vitesse ; à contre-courant, le fluide froid rencontre toujours un fluide plus chaud que lui. C'est l'écart qui fait passer la chaleur.",
 exemples=[
  ("E-101, brut et gazole", "Gazole de 220 à 110 °C, brut de 40 à 90 °C : 130 K d'écart au bout chaud, 70 K au bout froid, DTLM = 96,9 K."),
  ("Pourquoi pas la moyenne simple ?", "La moyenne simple (100 K) surestime l'écart moyen : l'écart varie de façon exponentielle le long de l'appareil, pas en ligne droite."),
  ("Quand F chute", "Si le fluide froid doit sortir plus chaud que le fluide chaud ne sort (un « croisement » de températures), F s'effondre avec une seule calandre : il en faut deux ou plus en série.")],
 terrain=[
  "Le procédé choisit les températures de sortie en pensant au coût : un petit écart au bout froid récupère plus de chaleur, mais demande beaucoup plus de surface.",
  "Le thermicien vérifie F avant d'aller plus loin : F trop bas signale une configuration à revoir.",
  "En exploitation, un écart qui se resserre aux bouts révèle un appareil encrassé ou un débit qui a changé."],
 choix=dict(mode="dim", titre="Dimensionnement et choix des composants",
  intro="La DTLM et F interviennent directement dans la surface : A = Q / (U · F · DTLM).",
  criteres=[
   "<b>Écarts aux bouts :</b> ΔT1 = th1 − tc2 et ΔT2 = th2 − tc1 à contre-courant.",
   "<b>R et P :</b> R = (th1 − th2)/(tc2 − tc1) et P = (tc2 − tc1)/(th1 − tc1).",
   "<b>F pour 1 passe calandre et 2, 4, 6… passes tubes :</b> F = [√(R²+1)/(R−1)] · ln[(1−P)/(1−PR)] / ln[(2−P(R+1−√(R²+1)))/(2−P(R+1+√(R²+1)))].",
   "<b>Règle pratique :</b> F au-dessus de 0,8 ; sinon, calandres en série ou calandre à deux passes (type F de TEMA)."],
  calcul=dict(titre="Exemple : E-101", etapes=[
   "ΔT1 = 220 − 90 = 130 K ; ΔT2 = 110 − 40 = 70 K.",
   "DTLM = (130 − 70) / ln(130/70) = 60 / 0,619 ≈ 96,9 K.",
   "R = 110 / 50 = 2,2 ; P = 50 / 180 ≈ 0,278.",
   "F ≈ 0,891 : au-dessus de 0,8, une seule calandre suffit.",
   "Écart moyen à utiliser : F × DTLM ≈ 86,4 K."]),
  normes="Abaques et formules du facteur F : Bowman, Mueller et Nagle (1940), repris par TEMA et les manuels de génie des procédés."),
 histoire=[
  ("1940", "R. A. Bowman, A. C. Mueller et W. M. Nagle publient « Mean Temperature Difference in Design » dans les Transactions de l'ASME : les abaques du facteur F pour les échangeurs à plusieurs passes."),
  ("1950", "Donald Q. Kern intègre la DTLM et le facteur F dans sa méthode de dimensionnement, enseignée depuis dans les cours de génie des procédés.")],
 sources=[
  ("R. A. Bowman, A. C. Mueller, W. M. Nagle, « Mean Temperature Difference in Design », <i>Transactions of the ASME</i>, 1940.", None),
  ("D. Q. Kern, <i>Process Heat Transfer</i>, McGraw-Hill, 1950.", None),
  ("Core &amp; Nexus, Dimensionner un échangeur de chaleur (étape 3).", ART)],
 liens=[("Dimensionner un échangeur de chaleur (dossier complet)", ART), ("L'échangeur de chaleur", "/concepts/echangeur-de-chaleur/"), ("Le coefficient d'échange global U", "/concepts/coefficient-d-echange-global/")],
 svg=SVG_DTLM),

dict(
 slug="coefficient-d-echange-global", pole=2,
 titre="Le coefficient d'échange global U",
 sous="Qu'est-ce qui freine la chaleur entre deux fluides ?",
 chapo="Entre le fluide chaud et le fluide froid, la chaleur traverse cinq obstacles en série. Le coefficient global U les résume tous : plus il est grand, plus l'échangeur est petit.",
 definition=[
  "Le <b>coefficient d'échange global U</b> (W/m².K) dit combien de watts passent par mètre carré de paroi et par degré d'écart. Son inverse est une somme de <b>résistances en série</b> : <b>1/U = 1/ho + Rfo + Rw + (do/di)·Rfi + (do/di)/hi</b>.",
  "<b>ho et hi</b> sont les coefficients de film côté calandre et côté tubes (ils dépendent de la vitesse et du fluide), <b>Rfo et Rfi</b> les résistances d'encrassement, <b>Rw</b> la paroi du tube. On distingue U <b>propre</b> (sans dépôt) et U <b>de calcul</b> (encrassé)."],
 image="Une chaîne n'est pas plus solide que son maillon le plus faible ; un échangeur n'échange pas mieux que sa résistance la plus forte. Améliorer un film déjà bon ne sert presque à rien.",
 exemples=[
  ("E-101, brut et gazole", "ho ≈ 820 et hi ≈ 1 040 W/m².K, encrassement 0,0003 et 0,0004 m².K/W : U propre ≈ 413, U de calcul ≈ 313 W/m².K. L'encrassement coûte un quart de U."),
  ("Eau contre eau", "Deux films d'eau rapides donnent des U de plusieurs milliers de W/m².K : les échangeurs à eau sont compacts."),
  ("Gaz", "Un film de gaz est faible : c'est lui qui commande, d'où les ailettes des aéroréfrigérants pour augmenter la surface côté air.")],
 terrain=[
  "Au départ, on prend U dans des tables d'expérience pour estimer la surface ; puis on le calcule avec la géométrie choisie.",
  "En service, on recalcule U avec les températures et débits mesurés : sa baisse dans le temps mesure l'encrassement.",
  "Surestimer l'encrassement « par sécurité » agrandit l'appareil, fait baisser la vitesse… et augmente l'encrassement."],
 choix=dict(mode="dim", titre="Dimensionnement et choix des composants",
  intro="U se calcule film par film, puis on additionne les résistances.",
  criteres=[
   "<b>Côté tubes :</b> Nu = 0,023 Re^0,8 Pr^0,4 (Dittus-Boelter, Re > 10 000), puis hi = Nu · k / di.",
   "<b>Côté calandre :</b> méthode de Kern, ho = 0,36 (k/De) Re^0,55 Pr^1/3 (μ/μw)^0,14, valable pour Re de 2 000 à 1 000 000.",
   "<b>Encrassement :</b> valeurs de la spécification du projet ou des tables TEMA ; ordre de grandeur 0,0002 m².K/W pour un hydrocarbure léger, 0,0005 pour un lourd.",
   "<b>Paroi :</b> Rw = do · ln(do/di) / (2 kw), petite pour l'acier, plus forte pour l'inox ou le titane."],
  calcul=dict(titre="Exemple : E-101", etapes=[
   "1/ho = 1/820 = 0,00122 m².K/W ; Rfo = 0,00030.",
   "Paroi (acier, 25,4 × 2,11 mm) : Rw ≈ 0,00005.",
   "(do/di)·Rfi = 1,2 × 0,0004 = 0,00048 ; (do/di)/hi = 1,2 / 1 040 = 0,00115.",
   "Somme ≈ 0,00320 m².K/W, donc U ≈ 313 W/m².K.",
   "Le film côté tubes et l'encrassement du brut pèsent le plus : c'est sur eux qu'il faut agir (vitesse, nettoyage)."]),
  normes="Encrassement : TEMA ; corrélations : Dittus et Boelter (1930), Kern (1950) ; manuels de génie des procédés (Coulson &amp; Richardson, vol. 6)."),
 histoire=[
  ("1930", "F. W. Dittus et L. M. K. Boelter publient leurs mesures sur les radiateurs d'automobile, à l'origine de la corrélation côté tubes qui porte leur nom."),
  ("1950", "Donald Q. Kern publie sa méthode de calcul côté calandre, avec les résistances d'encrassement."),
  ("1976", "Volker Gnielinski publie une corrélation plus précise pour les écoulements turbulents en tube, valable dès Re = 3 000.")],
 sources=[
  ("F. W. Dittus, L. M. K. Boelter, <i>University of California Publications in Engineering</i>, vol. 2, p. 443-461, 1930.", None),
  ("D. Q. Kern, <i>Process Heat Transfer</i>, McGraw-Hill, 1950.", None),
  ("V. Gnielinski, <i>International Chemical Engineering</i>, 16, 1976, p. 359-368.", None),
  ("R. K. Sinnott, <i>Coulson &amp; Richardson's Chemical Engineering</i>, vol. 6, chap. 12 (encrassement).", None),
  ("Core &amp; Nexus, Dimensionner un échangeur de chaleur (étapes 6 à 8).", ART)],
 liens=[("Dimensionner un échangeur de chaleur (dossier complet)", ART), ("L'échangeur de chaleur", "/concepts/echangeur-de-chaleur/"), ("La DTLM et le facteur F", "/concepts/dtlm/")],
 svg=SVG_U),
]

# ---------------------------------------------------------------- anglais
SVG_ECH_EN = SVG_ECH.replace('Un échangeur tubes-calandre : le fluide froid traverse les tubes, le fluide chaud circule autour en zigzag entre les chicanes',
  'A shell-and-tube exchanger: the cold fluid flows through the tubes, the hot fluid zigzags around them between the baffles').replace('>chaud<', '>hot<').replace('>froid (tubes)<', '>cold (tubes)<').replace('>froid<', '>cold<').replace('>calandre<', '>shell<').replace('>chicanes<', '>baffles<')
SVG_DTLM_EN = SVG_DTLM.replace("Profil de température à contre-courant : le fluide chaud baisse de 220 à 110 °C, le fluide froid monte de 40 à 90 °C ; écarts de 130 K et 70 K aux deux bouts",
  "Counter-current temperature profile: the hot fluid falls from 220 to 110 °C, the cold fluid rises from 40 to 90 °C; differences of 130 K and 70 K at the two ends").replace("longueur de l\\'échangeur", "exchanger length").replace("longueur de l'échangeur", "exchanger length")
SVG_U_EN = SVG_U.replace("La chaleur traverse cinq couches en série : film chaud, encrassement, paroi, encrassement, film froid ; U regroupe toutes ces résistances",
  "Heat crosses five layers in series: hot film, fouling, wall, fouling, cold film; U combines all these resistances").replace('1/U = somme des résistances', '1/U = sum of the resistances')

CONCEPTS_EN = [
dict(CONCEPTS[0],
 titre="The heat exchanger", sous="How do you heat one fluid with another without mixing them?",
 chapo="A heat exchanger moves heat from a hot fluid to a cold one through a wall. In a refinery it recovers heat from products to warm up the crude, so the furnace burns less fuel.",
 definition=[
  "A <b>heat exchanger</b> puts two fluids on either side of a metal wall. The hotter one gives up heat, the colder one takes it, and they never mix.",
  "Its size comes down to one equation: <b>Q = U · A · F · LMTD</b>. The duty Q depends on the ease of transfer U, the area A and the mean temperature difference (LMTD corrected by F). Sizing means finding A, then arranging it into tubes, passes and baffles."],
 image="A kettle on a hot plate heats the water through its bottom, without the flame touching the water. An exchanger does the same, continuously, over thousands of square metres of tubes.",
 exemples=[
  ("Crude preheat", "Before the distillation furnace, crude passes through a train of exchangers heated by gas oil and residue leaving the column hot: heat that is recovered instead of wasted."),
  ("Seawater cooler", "On a platform, compressed gas or oil is cooled by seawater, often in plate exchangers or shell-and-tube units with titanium tubes."),
  ("Air cooler", "Where water is scarce, fans blow air over finned tubes: the large deck of fans above the pipe racks.")],
 terrain=[
  "Process sets the duty and temperatures; the engineering office sizes the unit; the fabricator does the mechanical design and builds it.",
  "In operation, temperatures and pressure drops are monitored: when heat transfer drops, the unit is fouling and cleaning is planned for the next shutdown.",
  "The piping designer keeps space to pull the bundle and provides removable spools on the nozzles."],
 choix=dict(mode="dim", titre="Sizing and component selection",
  intro="First choose the exchanger type, then size the area and geometry.",
  criteres=[
   "<b>Type:</b> shell-and-tube for high pressures and temperatures and dirty fluids; plate for compactness at moderate pressure; air cooler where water is scarce; double pipe for small duties.",
   "<b>Which side:</b> the fluid that fouls, corrodes or has the higher pressure goes in the tubes.",
   "<b>Area:</b> A = Q / (U · F · LMTD), with a 10 to 25 % margin.",
   "<b>Geometry:</b> tube diameter and length, number of passes, pitch, baffles, to keep good velocities and pressure drops within budget.",
   "<b>Mechanics:</b> design pressures and temperatures, materials, corrosion allowance, tubesheets (TEMA, ASME VIII)."],
  calcul=dict(titre="Example: E-101, crude preheat with gas oil", etapes=[
   "Crude 56 t/h heated from 40 to 90 °C, cp ≈ 2,000 J/kg.K: Q = 15.56 × 2,000 × 50 ≈ 1,556 kW.",
   "Gas oil from 220 to 110 °C: LMTD = 96.9 K; F factor = 0.891 (1 shell pass, 4 tube passes).",
   "Overall coefficient from Kern's method, fouling included: U ≈ 313 W/m².K.",
   "Required area: A = 1,555,556 / (313 × 0.891 × 96.9) ≈ 57.6 m².",
   "Selection: 136 tubes of 25.4 mm × 6.1 m, i.e. 66.2 m² installed (15 % margin). Details in the full article."]),
  normes="TEMA; API 660 (shell-and-tube), API 661 (air coolers), API 662 (plate); ASME Section VIII Division 1."),
 histoire=[
  ("1923", "Richard Seligman invents the first commercially viable plate heat exchanger."),
  ("1939", "TEMA, the US Tubular Exchanger Manufacturers Association, is founded; its standard still governs shell-and-tube construction (10th edition, 2019)."),
  ("1950", "Donald Q. Kern publishes <i>Process Heat Transfer</i>, which becomes the reference textbook for exchanger sizing."),
  ("1962", "Twelve companies found HTRI in the United States for joint research on heat exchangers.")],
 sources=[
  ("Wikipedia, Plate heat exchanger (Richard Seligman, 1923).", "https://en.wikipedia.org/wiki/Plate_heat_exchanger"),
  ("Wikipedia, Tubular Exchanger Manufacturers Association (founded 1939; 10th edition, 2019).", "https://en.wikipedia.org/wiki/Tubular_Exchanger_Manufacturers_Association"),
  ("D. Q. Kern, <i>Process Heat Transfer</i>, McGraw-Hill, 1950.", None),
  ("HTRI, About (founded in 1962 by 12 companies).", "https://htri.net/about"),
  ("Core &amp; Nexus, Sizing a heat exchanger.", ART)],
 liens=[("Sizing a heat exchanger (full article)", ART), ("LMTD and the F factor", "/concepts/dtlm/"), ("The overall heat transfer coefficient U", "/concepts/coefficient-d-echange-global/"), ("Processes", "/procedes/")],
 svg=SVG_ECH_EN),
dict(CONCEPTS[1],
 titre="LMTD and the F factor", sous="Which temperature difference should be used in an exchanger?",
 chapo="In an exchanger, the temperature difference between the two fluids changes from one end to the other. The LMTD is the right average of that difference; the F factor corrects it when the flow is not pure counter-current.",
 definition=[
  "The <b>LMTD</b> (log mean temperature difference) is <b>(ΔT1 − ΔT2) / ln(ΔT1 / ΔT2)</b>, where ΔT1 and ΔT2 are the hot-to-cold differences at the two ends of the unit, in counter-current.",
  "The <b>F factor</b> (1 or less) accounts for passes: in a shell-and-tube unit with several tube passes, part of the exchanger works in co-current. It is found from two temperature ratios, <b>R</b> and <b>P</b>. Aim for F ≥ 0.8."],
 image="Two cars driving in opposite directions always pass each other at a large speed difference; in counter-current, the cold fluid always meets a fluid hotter than itself. That difference is what drives the heat.",
 exemples=[
  ("E-101, crude and gas oil", "Gas oil from 220 to 110 °C, crude from 40 to 90 °C: 130 K at the hot end, 70 K at the cold end, LMTD = 96.9 K."),
  ("Why not the simple average?", "The simple average (100 K) overstates the mean difference: it varies exponentially along the unit, not in a straight line."),
  ("When F collapses", "If the cold fluid must leave hotter than the hot fluid leaves (a temperature “cross”), F collapses with a single shell: two or more shells in series are needed.")],
 terrain=[
  "Process chooses outlet temperatures with cost in mind: a small cold-end approach recovers more heat but needs much more area.",
  "The thermal engineer checks F before going further: a low F flags a configuration to rethink.",
  "In operation, end approaches that narrow reveal a fouled unit or a changed flow rate."],
 choix=dict(mode="dim", titre="Sizing and component selection",
  intro="LMTD and F enter the area directly: A = Q / (U · F · LMTD).",
  criteres=[
   "<b>End differences:</b> ΔT1 = th1 − tc2 and ΔT2 = th2 − tc1 in counter-current.",
   "<b>R and P:</b> R = (th1 − th2)/(tc2 − tc1) and P = (tc2 − tc1)/(th1 − tc1).",
   "<b>F for 1 shell pass and 2, 4, 6… tube passes:</b> F = [√(R²+1)/(R−1)] · ln[(1−P)/(1−PR)] / ln[(2−P(R+1−√(R²+1)))/(2−P(R+1+√(R²+1)))].",
   "<b>Rule of thumb:</b> F above 0.8; otherwise shells in series or a two-pass shell (TEMA type F)."],
  calcul=dict(titre="Example: E-101", etapes=[
   "ΔT1 = 220 − 90 = 130 K; ΔT2 = 110 − 40 = 70 K.",
   "LMTD = (130 − 70) / ln(130/70) = 60 / 0.619 ≈ 96.9 K.",
   "R = 110 / 50 = 2.2; P = 50 / 180 ≈ 0.278.",
   "F ≈ 0.891: above 0.8, a single shell is enough.",
   "Mean difference to use: F × LMTD ≈ 86.4 K."]),
  normes="F factor charts and formulas: Bowman, Mueller and Nagle (1940), adopted by TEMA and process engineering textbooks."),
 histoire=[
  ("1940", "R. A. Bowman, A. C. Mueller and W. M. Nagle publish “Mean Temperature Difference in Design” in the Transactions of the ASME: the F factor charts for multipass exchangers."),
  ("1950", "Donald Q. Kern builds LMTD and the F factor into his sizing method, taught ever since in process engineering courses.")],
 sources=[
  ("R. A. Bowman, A. C. Mueller, W. M. Nagle, “Mean Temperature Difference in Design”, <i>Transactions of the ASME</i>, 1940.", None),
  ("D. Q. Kern, <i>Process Heat Transfer</i>, McGraw-Hill, 1950.", None),
  ("Core &amp; Nexus, Sizing a heat exchanger (step 3).", ART)],
 liens=[("Sizing a heat exchanger (full article)", ART), ("The heat exchanger", "/concepts/echangeur-de-chaleur/"), ("The overall heat transfer coefficient U", "/concepts/coefficient-d-echange-global/")],
 svg=SVG_DTLM_EN),
dict(CONCEPTS[2],
 titre="The overall heat transfer coefficient U", sous="What slows heat down between two fluids?",
 chapo="Between the hot and cold fluids, heat crosses five obstacles in series. The overall coefficient U sums them all up: the larger it is, the smaller the exchanger.",
 definition=[
  "The <b>overall heat transfer coefficient U</b> (W/m².K) says how many watts pass per square metre of wall per degree of difference. Its inverse is a sum of <b>resistances in series</b>: <b>1/U = 1/ho + Rfo + Rw + (do/di)·Rfi + (do/di)/hi</b>.",
  "<b>ho and hi</b> are the shell-side and tube-side film coefficients (they depend on velocity and fluid), <b>Rfo and Rfi</b> the fouling resistances, <b>Rw</b> the tube wall. There is a <b>clean</b> U (no deposits) and a <b>design</b> U (fouled)."],
 image="A chain is no stronger than its weakest link; an exchanger transfers no better than its largest resistance allows. Improving a film that is already good achieves almost nothing.",
 exemples=[
  ("E-101, crude and gas oil", "ho ≈ 820 and hi ≈ 1,040 W/m².K, fouling 0.0003 and 0.0004 m².K/W: clean U ≈ 413, design U ≈ 313 W/m².K. Fouling costs a quarter of U."),
  ("Water against water", "Two fast water films give U values of several thousand W/m².K: water exchangers are compact."),
  ("Gas", "A gas film is weak: it governs, hence the fins on air coolers to add area on the air side.")],
 terrain=[
  "At first, U is taken from experience tables to estimate the area; then it is calculated with the chosen geometry.",
  "In service, U is recalculated from measured temperatures and flows: its decline over time measures fouling.",
  "Overstating fouling “to be safe” enlarges the unit, lowers the velocity… and increases fouling."],
 choix=dict(mode="dim", titre="Sizing and component selection",
  intro="U is calculated film by film, then the resistances are added.",
  criteres=[
   "<b>Tube side:</b> Nu = 0.023 Re^0.8 Pr^0.4 (Dittus-Boelter, Re > 10,000), then hi = Nu · k / di.",
   "<b>Shell side:</b> Kern's method, ho = 0.36 (k/De) Re^0.55 Pr^1/3 (μ/μw)^0.14, valid for Re from 2,000 to 1,000,000.",
   "<b>Fouling:</b> values from the project specification or TEMA tables; typically 0.0002 m².K/W for a light hydrocarbon, 0.0005 for a heavy one.",
   "<b>Wall:</b> Rw = do · ln(do/di) / (2 kw), small for steel, larger for stainless steel or titanium."],
  calcul=dict(titre="Example: E-101", etapes=[
   "1/ho = 1/820 = 0.00122 m².K/W; Rfo = 0.00030.",
   "Wall (steel, 25.4 × 2.11 mm): Rw ≈ 0.00005.",
   "(do/di)·Rfi = 1.2 × 0.0004 = 0.00048; (do/di)/hi = 1.2 / 1,040 = 0.00115.",
   "Sum ≈ 0.00320 m².K/W, so U ≈ 313 W/m².K.",
   "The tube-side film and crude fouling weigh most: that is where to act (velocity, cleaning)."]),
  normes="Fouling: TEMA; correlations: Dittus and Boelter (1930), Kern (1950); process engineering textbooks (Coulson &amp; Richardson, vol. 6)."),
 histoire=[
  ("1930", "F. W. Dittus and L. M. K. Boelter publish their measurements on automobile radiators, the origin of the tube-side correlation bearing their names."),
  ("1950", "Donald Q. Kern publishes his shell-side method, with fouling resistances."),
  ("1976", "Volker Gnielinski publishes a more accurate correlation for turbulent tube flow, valid from Re = 3,000.")],
 sources=[
  ("F. W. Dittus, L. M. K. Boelter, <i>University of California Publications in Engineering</i>, vol. 2, pp. 443-461, 1930.", None),
  ("D. Q. Kern, <i>Process Heat Transfer</i>, McGraw-Hill, 1950.", None),
  ("V. Gnielinski, <i>International Chemical Engineering</i>, 16, 1976, pp. 359-368.", None),
  ("R. K. Sinnott, <i>Coulson &amp; Richardson's Chemical Engineering</i>, vol. 6, ch. 12 (fouling).", None),
  ("Core &amp; Nexus, Sizing a heat exchanger (steps 6 to 8).", ART)],
 liens=[("Sizing a heat exchanger (full article)", ART), ("The heat exchanger", "/concepts/echangeur-de-chaleur/"), ("LMTD and the F factor", "/concepts/dtlm/")],
 svg=SVG_U_EN),
]
