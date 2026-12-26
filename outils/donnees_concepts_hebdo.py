# -*- coding: utf-8 -*-
"""Fiches Concepts clés créées par la mise à jour hebdomadaire de « À la une » (une fiche par concept nouveau).
Même format que outils/donnees_concepts.py. CONCEPTS = version française ; CONCEPTS_EN = version anglaise (mêmes slugs).
Chargées par outils/concepts.py (rangées à la fin de leur pôle) ; pages anglaises : outils/concepts_en_hebdo.py.
Règle : rien d'inventé ; chaque repère historique vient d'une référence listée dans « sources ».
Ajout du 20/12/2026 : corrosion et revêtements (pôle 01), champ mature (pôle 02), fréquence du réseau (pôle 03)."""
from donnees_concepts import S

# ------------------------------------------------------------------ croquis (textes FR / EN)
def svg_corrosion(t):
    return S(t['label'],
  '<path class="ln" d="M40 120H440M40 240H440"/><path class="ln thick" d="M40 132H440M40 228H440"/>'
  '<path class="lc dash" d="M40 140H440M40 220H440"/>'
  '<path class="lc thick" d="M70 180H410" marker-end="url(#ah)"/>'
  + ''.join(f'<circle cx="{x}" cy="{y}" r="3" class="ln"/>' for x, y in ((120, 168), (180, 194), (250, 172), (320, 190), (380, 170))) +
  '<path class="ln" d="M300 120V70M300 70H380"/><text x="300" y="62" class="sk">' + t['acier'] + '</text>'
  '<path class="ln" d="M150 140V96M150 96H70"/><text x="40" y="88" class="sk c">' + t['liner'] + '</text>'
  '<text x="150" y="208" class="lb s">' + t['eau'] + '</text>'
  '<path class="ln" d="M60 300H200"/><path class="ln dash" d="M60 300V240M200 300V240"/>'
  '<text x="40" y="330" class="sk">' + t['bas'] + '</text>')

def svg_declin(t):
    return S(t['label'],
  '<path class="ln" d="M60 310V40M60 310H450" marker-end="url(#ah)"/>'
  '<path class="lc thick" d="M60 300C90 120 110 90 150 90H230C270 92 300 150 340 200C380 240 410 255 440 262"/>'
  '<path class="ln dash" d="M60 270H440"/><text x="330" y="292" class="sk">' + t['limite'] + '</text>'
  '<text x="70" y="70" class="sk c">' + t['plateau'] + '</text><path class="ln dash" d="M150 80V310M230 80V310"/>'
  '<text x="300" y="150" class="sk c">' + t['declin'] + '</text>'
  '<text x="20" y="36" class="lb s">q</text><text x="400" y="336" class="lb s">' + t['temps'] + '</text>'
  '<path class="ln" d="M380 170l20-18"/><text x="360" y="124" class="sk">' + t['injection'] + '</text>')

def svg_frequence(t):
    return S(t['label'],
  '<path class="ln" d="M240 300V120"/><path class="ln thick" d="M120 150L360 150"/>'
  '<rect x="80" y="160" width="80" height="60" rx="6" class="bx"/><text x="92" y="196" class="lb s">' + t['prod'] + '</text>'
  '<rect x="320" y="160" width="80" height="60" rx="6" class="bx"/><text x="330" y="196" class="lb s">' + t['conso'] + '</text>'
  '<path class="ln thick" d="M200 300H280"/><circle cx="240" cy="110" r="14" class="fy"/>'
  '<path class="lc thick" d="M240 110L300 70" marker-end="url(#ah)"/>'
  '<text x="190" y="60" class="sk c">50 Hz</text><text x="304" y="66" class="sk">' + t['chute'] + '</text>'
  '<path class="lc" d="M100 250C130 270 160 270 190 250"/><text x="40" y="290" class="sk">' + t['perte'] + '</text>'
  '<path class="ln dash" d="M330 240l40 40M370 240l-40 40"/><text x="300" y="320" class="sk c">' + t['delestage'] + '</text>')

TXT_FR = dict(
 corrosion=dict(label="Coupe d'une conduite chemisée : un tube en acier carbone, un chemisage intérieur en polyéthylène, et l'eau qui circule sans toucher l'acier",
                acier="acier carbone", liner="chemisage PEHD", eau="eau d'injection", bas="l'acier tient la pression, le chemisage tient l'eau"),
 declin=dict(label="Courbe de production d'un champ : montée, plateau, puis déclin jusqu'à la limite économique",
             limite="limite économique", plateau="montée, puis plateau", declin="déclin", temps="temps", injection="injection d'eau"),
 frequence=dict(label="Une balance : production d'un côté, consommation de l'autre ; quand une production disparaît, la fréquence chute et on déleste une partie de la consommation",
                prod="production", conso="consommation", chute="la fréquence chute", perte="une centrale déclenche", delestage="délestage"))
TXT_EN = dict(
 corrosion=dict(label="Cross-section of a lined pipe: a carbon steel pipe, an inner polyethylene liner, and water flowing without touching the steel",
                acier="carbon steel", liner="HDPE liner", eau="injection water", bas="the steel holds the pressure, the liner holds the water"),
 declin=dict(label="Production profile of a field: build-up, plateau, then decline down to the economic limit",
             limite="economic limit", plateau="build-up, then plateau", declin="decline", temps="time", injection="water injection"),
 frequence=dict(label="A balance: generation on one side, demand on the other; when generation is lost, frequency falls and part of the demand is shed",
                prod="generation", conso="demand", chute="frequency falls", perte="a power station trips", delestage="load shedding"))

# ------------------------------------------------------------------ version française
CONCEPTS = [
dict(
 slug="corrosion-et-revetements", pole=1,
 titre="La corrosion et les revêtements",
 sous="Pourquoi l'acier rouille, et comment le protéger ?",
 chapo="La corrosion, c'est le métal qui retourne lentement à l'état de minerai. On la combat en prévoyant de l'épaisseur en plus, en séparant le métal du fluide (peinture, revêtement, chemisage) ou en lui envoyant un petit courant électrique.",
 definition=[
  "La <b>corrosion</b> est une réaction chimique entre un métal et son milieu (eau, air humide, sol, gaz acides). Pour l'acier, c'est le plus souvent une réaction <b>électrochimique</b> : une partie du métal se dissout (l'anode), des électrons passent dans le métal, et la rouille se forme. Il faut de l'eau, de l'oxygène ou un acide, et un chemin électrique.",
  "On la combat de quatre façons : <b>choisir le matériau</b> (acier inoxydable, alliage, plastique), <b>séparer le métal du fluide</b> (peinture, revêtement, chemisage intérieur), <b>changer le milieu</b> (inhibiteur, désoxygénation de l'eau) ou <b>protéger électriquement</b> (protection cathodique). Et on prévoit une <b>surépaisseur de corrosion</b> : du métal en plus, que la corrosion pourra manger pendant la vie de l'ouvrage."],
 image="Une casserole en fonte se protège par une couche d'huile ; une coque de bateau, par une peinture et des blocs de zinc qui se sacrifient à sa place. C'est le même combat, à deux échelles.",
 exemples=[
  ("La conduite chemisée de Tilenga", "En Ouganda, Sinopec a posé dans le lac Albert une conduite composite pour le champ Tilenga : un tube extérieur en acier carbone et un chemisage intérieur en polyéthylène haute densité, choisis pour résister à la corrosion (actu de décembre 2026)."),
  ("Le pipeline enterré", "Un revêtement extérieur (polyéthylène, époxy) isole le tube du sol, et une protection cathodique protège les défauts du revêtement."),
  ("La plateforme en mer", "Les jambes d'une plateforme portent des anodes sacrificielles en aluminium ou en zinc : elles se corrodent à la place de l'acier et sont remplacées.")],
 terrain=[
  "À la conception, l'ingénieur matériaux fixe pour chaque ligne le matériau, la surépaisseur de corrosion et le revêtement, à partir de la nature du fluide (eau, CO₂, H₂S, chlorures) et de la durée de vie voulue.",
  "En exploitation, on suit la corrosion avec des coupons, des sondes et des mesures d'épaisseur par ultrasons ; on compare la vitesse mesurée à la vitesse prévue.",
  "En inspection, une épaisseur sous le minimum calculé oblige à réparer, à remplacer ou à baisser la pression de service."],
 choix=dict(mode="dim", titre="Dimensionnement et choix des composants",
  intro="Pour une tuyauterie, on calcule d'abord l'épaisseur qui tient la pression, puis on ajoute ce que la corrosion va consommer pendant la vie de la ligne. Le chemisage peut supprimer une grande partie de cette surépaisseur.",
  criteres=[
   "<b>Le fluide :</b> eau aérée, eau de mer, eau de production, CO₂ et H₂S dissous, température : ils fixent la vitesse de corrosion attendue.",
   "<b>La durée de vie :</b> la surépaisseur vaut la vitesse de corrosion multipliée par la durée de vie (par exemple 0,2 mm/an pendant 20 ans = 4 mm).",
   "<b>La solution de protection :</b> surépaisseur seule, matériau résistant, revêtement interne, chemisage plastique, inhibiteur ; on compare le coût sur toute la vie.",
   "<b>Les limites du chemisage :</b> température maximale du plastique, perméation des gaz, raccordement aux brides et aux soudures, contrôle à la pose."],
  calcul=dict(titre="Exemple : l'épaisseur d'une ligne d'eau d'injection, avec et sans chemisage", etapes=[
   "Données (valeurs d'illustration) : tube de 6 pouces (diamètre extérieur D = 168,3 mm) en acier carbone, pression de calcul P = 10 MPa (100 bar), contrainte admissible S = 138 MPa, tube sans soudure (E = 1, W = 1), coefficient Y = 0,4.",
   "Épaisseur de pression (formule de l'ASME B31.3) : t = P × D / (2 × (S × E × W + P × Y)) = 10 × 168,3 / (2 × (138 + 4)) ≈ 5,93 mm.",
   "Sans chemisage : vitesse de corrosion supposée 0,2 mm/an pendant 20 ans, surépaisseur c = 4 mm. Épaisseur minimale : 5,93 + 4 = 9,93 mm. Avec la tolérance de fabrication de 12,5 % : 9,93 / 0,875 ≈ 11,3 mm. Le schedule 80 (10,97 mm) ne suffit pas : il faut le schedule 120 (14,27 mm).",
   "Avec chemisage intérieur : l'eau ne touche plus l'acier, la surépaisseur interne tombe à zéro. Épaisseur : 5,93 / 0,875 ≈ 6,8 mm : le schedule 40 (7,11 mm) suffit.",
   "Conclusion : le chemisage permet ici de passer de 14,27 à 7,11 mm d'acier, soit environ deux fois moins de métal, au prix du plastique et de raccords plus délicats. Le code applicable et l'étude de corrosion du projet fixent les vraies valeurs."]),
  normes="ASME B31.3 (tuyauteries de procédé : épaisseur et surépaisseur de corrosion) ; ASME B36.10M (dimensions des tubes) ; API RP 15LE (tubes en polyéthylène) ; ISO 15589-1 (protection cathodique des conduites) ; NACE MR0175 / ISO 15156 (matériaux en présence d'H₂S) ; ISO 12944 (peintures anticorrosion)."),
 histoire=[
  ("1824", "Humphry Davy décrit devant la Royal Society la protection des doublages en cuivre des navires de la Royal Navy par des morceaux de fer ou de zinc : c'est la première protection cathodique, appliquée la même année au navire HMS Samarang."),
  ("1834", "Michael Faraday, ancien assistant de Davy, établit la relation quantitative entre la perte de métal par corrosion et le courant électrique : la base du calcul de la protection cathodique."),
  ("1865", "En Pennsylvanie, l'injection d'eau commence par accident dans les champs pétroliers ; elle devient une technique courante, et avec elle le problème de la corrosion des réseaux d'eau."),
  ("2021", "NACE International (l'ancienne National Association of Corrosion Engineers) et la SSPC, l'association des peintures de protection, fusionnent pour former l'AMPP, référence mondiale de la lutte contre la corrosion.")],
 sources=[
  ("H. Davy, communications à la Royal Society, <i>Philosophical Transactions of the Royal Society</i>, vol. 114, 1824 ; résumé dans l'article « Cathodic protection », Wikipédia en anglais (consulté en décembre 2026).", "https://en.wikipedia.org/wiki/Cathodic_protection"),
  ("Article « Waterflooding », Wikipédia en anglais (consulté en décembre 2026) : premières injections d'eau à Pithole, Pennsylvanie, vers 1865.", "https://en.wikipedia.org/wiki/Waterflooding"),
  ("Article « Association for Materials Protection and Performance », Wikipédia en anglais (consulté en décembre 2026).", "https://en.wikipedia.org/wiki/Association_for_Materials_Protection_and_Performance"),
  ("Xinhua, « Sinopec completes underwater pipeline pull-in operation for Uganda's oil project », Global Times, 14 décembre 2026.", "https://www.globaltimes.cn/page/202612/1376193.shtml"),
  ("ASME B31.3, <i>Process Piping</i> (formule d'épaisseur sous pression interne) ; ASME B36.10M (épaisseurs des schedules).", None)],
 liens=[("Ouganda : une conduite chemisée tirée sous le lac Albert", "/actu/tilenga-conduite-lac-albert/"), ("Matériaux et corrosion", "/materiaux/"), ("La contrainte et la limite d'élasticité", "/concepts/contrainte-et-limite-elastique/")],
 svg=svg_corrosion(TXT_FR['corrosion'])),

dict(
 slug="champ-mature-et-declin", pole=2,
 titre="Le champ mature et la courbe de déclin",
 sous="Pourquoi un champ pétrolier produit-il de moins en moins ?",
 chapo="Un champ pétrolier monte en production, tient un plateau, puis décline : la pression du gisement baisse et l'eau arrive dans les puits. Un champ mature est un champ entré dans ce déclin, qu'on fait durer par des travaux ciblés.",
 definition=[
  "Le pétrole sort d'un gisement parce que la roche et les fluides sont sous <b>pression</b>. En produisant, on fait baisser cette pression, et le débit des puits diminue. Souvent, l'eau qui est sous le pétrole monte peu à peu vers les puits : la part d'eau produite (le <b>water cut</b>) augmente.",
  "La <b>courbe de déclin</b> décrit cette baisse du débit dans le temps. On l'utilise pour prévoir la production future et les réserves. Un <b>champ mature</b> est un champ entré dans sa phase de déclin, souvent après des décennies de production. Il reste exploitable tant que ce qu'il rapporte dépasse ce qu'il coûte : c'est la <b>limite économique</b>."],
 image="Une bouteille de soda ouverte : au début, le gaz pousse fort et le liquide jaillit ; puis la pression retombe et il faut pencher la bouteille. Un gisement fait la même chose, en quelques décennies.",
 exemples=[
  ("Yanga et Sendji, au Congo", "Ces deux champs en mer peu profonde produisent depuis 1981 et 1983. En 2026, leur production commune attendue est d'environ 6 000 barils par jour ; TotalEnergies vend sa participation de 65 % à Perenco Congo (actu de décembre 2026)."),
  ("L'injection d'eau", "On injecte de l'eau dans le gisement pour soutenir la pression et pousser le pétrole vers les puits producteurs ; c'est l'usage prévu de l'eau du lac Albert au champ Tilenga, en Ouganda."),
  ("L'activation des puits", "Quand la pression ne suffit plus à faire monter le pétrole, on l'aide : injection de gaz dans le puits (gas-lift) ou pompe au fond du puits.")],
 terrain=[
  "Les ingénieurs réservoir ajustent une courbe de déclin sur l'historique de chaque puits et du champ, pour prévoir la production et classer les réserves.",
  "Les équipes de production suivent la pression, le débit et le water cut de chaque puits, et choisissent les travaux qui rapportent le plus : reprise de puits, nouveaux puits intercalaires, activation.",
  "Sur un vieux champ, les installations de surface sont souvent dimensionnées pour beaucoup de pétrole et peu d'eau : il faut les adapter à l'inverse, et traiter puis réinjecter l'eau produite."],
 choix=dict(mode="dim", titre="Dimensionnement et choix",
  intro="Prévoir la production d'un champ mature, c'est ajuster une courbe sur son passé, puis calculer combien il produira encore et pendant combien de temps il restera rentable.",
  criteres=[
   "<b>Le débit actuel</b> qi (barils par jour) et <b>le taux de déclin</b> D (en % par an), tirés de l'historique de production.",
   "<b>La forme de la courbe :</b> exponentielle (le débit perd la même fraction chaque année), hyperbolique ou harmonique (le déclin ralentit avec le temps), selon les équations d'Arps.",
   "<b>La limite économique :</b> le débit en dessous duquel les recettes ne couvrent plus les frais d'exploitation.",
   "<b>Les leviers :</b> injection d'eau, activation, nouveaux puits ; chacun change la courbe et doit rapporter plus qu'il ne coûte."],
  calcul=dict(titre="Exemple : prévoir un déclin exponentiel", etapes=[
   "Données (valeurs d'illustration, pas celles d'un champ réel) : débit actuel qi = 10 000 barils par jour, déclin exponentiel D = 12 % par an, limite économique 1 500 barils par jour.",
   "Débit dans 5 ans : q = qi × e^(−D × t) = 10 000 × e^(−0,12 × 5) = 10 000 × e^(−0,6) ≈ 5 490 barils par jour.",
   "Production cumulée pendant ces 5 ans : Np = (qi − q) / D = (10 000 − 5 490) / 0,12 ≈ 37 600 barils par jour × an, soit × 365 ≈ 13,7 millions de barils.",
   "Durée de vie restante : t = ln(qi / q limite) / D = ln(10 000 / 1 500) / 0,12 ≈ 1,90 / 0,12 ≈ 15,8 ans.",
   "Lecture : si l'injection d'eau ramène le déclin à 8 % par an, la même formule donne environ 23,7 ans de vie. C'est ce gain que l'opérateur compare au coût des travaux."]),
  normes="SPE-PRMS (Petroleum Resources Management System : classement des réserves et ressources) ; J. J. Arps, « Analysis of Decline Curves » (1945) pour les équations de déclin."),
 histoire=[
  ("1865", "À Pithole, en Pennsylvanie, l'injection d'eau dans un gisement commence par accident ; elle devient courante en Pennsylvanie dans les années 1880, pour pousser le pétrole vers les puits."),
  ("1918", "Lewis et Beal publient dans les Transactions de l'American Institute of Mining Engineers de nouvelles méthodes pour estimer la production future des puits à partir de leurs courbes de déclin."),
  ("1945", "J. J. Arps publie « Analysis of Decline Curves » : les courbes exponentielle, hyperbolique et harmonique, encore utilisées aujourd'hui."),
  ("1981 et 1983", "Mise en production des champs Yanga et Sendji, au large du Congo ; plus de quarante ans plus tard, ils sont un exemple de champ mature.")],
 sources=[
  ("Article « Waterflooding », Wikipédia en anglais (consulté en décembre 2026).", "https://en.wikipedia.org/wiki/Waterflooding"),
  ("Article « Decline curve analysis », Wikipédia en anglais (consulté en décembre 2026) : Lewis et Beal, « Some New Methods for Estimating the Future Production of Oil Wells », Transactions of the AIME, 1918.", "https://en.wikipedia.org/wiki/Decline_curve_analysis"),
  ("J. J. Arps, « Analysis of Decline Curves », Transactions of the AIME, vol. 160, 1945 (référence citée par le cours PNG 301 de Penn State).", "https://www.e-education.psu.edu/png301/node/860"),
  ("Offshore Engineer, « TotalEnergies Calls Time on Congo Mature Fields with Perenco Sale Deal », 14 décembre 2026.", "https://www.oedigital.com/news/545033-totalenergies-calls-time-on-congo-mature-fields-with-perenco-sale-deal")],
 liens=[("Congo : TotalEnergies cède Yanga et Sendji à Perenco", "/actu/yanga-sendji-perenco/"), ("Ouganda : une conduite chemisée sous le lac Albert", "/actu/tilenga-conduite-lac-albert/"), ("Le thème Procédés", "/procedes/"), ("La cavitation et le NPSH", "/concepts/cavitation-et-npsh/")],
 svg=svg_declin(TXT_FR['declin'])),

dict(
 slug="frequence-du-reseau", pole=3,
 titre="La fréquence du réseau et le délestage",
 sous="Pourquoi un réseau électrique peut-il s'effondrer en quelques secondes ?",
 chapo="Sur un réseau électrique, la production doit égaler la consommation à chaque instant. La fréquence (50 Hz en Afrique et en Europe) dit si l'équilibre tient : quand une centrale tombe, elle chute, et il faut couper une partie des clients pour sauver le reste.",
 definition=[
  "Les alternateurs des centrales tournent tous ensemble, à une vitesse qui fixe la <b>fréquence</b> du réseau : 50 hertz en Afrique et en Europe, 60 Hz en Amérique du Nord. Si la consommation dépasse la production, l'énergie manquante est prise dans la rotation des machines : elles ralentissent, et la fréquence baisse. Si la production dépasse, elle monte.",
  "Pour arrêter une chute, le réseau a trois défenses : l'<b>inertie</b> des machines tournantes, qui ralentit la chute ; la <b>réserve primaire</b>, où les régulateurs des centrales augmentent leur puissance en quelques secondes ; et le <b>délestage</b> automatique : des relais à minimum de fréquence coupent des quartiers ou des usines, par tranches, pour rétablir l'équilibre. Sans ces défenses, les centrales se protègent en se déconnectant, et tout s'effondre."],
 image="Un vélo en côte : si l'effort demandé augmente d'un coup, la roue ralentit. Pour ne pas tomber, il faut pédaler plus fort, ou alléger le vélo. Le délestage, c'est alléger le vélo.",
 exemples=[
  ("Le Nigeria, décembre 2026", "Le 16 décembre, quatre lignes de transport déclenchent en même temps et environ 838 MW de production disparaissent : le réseau national s'effondre, puis retombe le lendemain (actu de décembre 2026)."),
  ("La Grande-Bretagne, août 2019", "Le parc éolien en mer Hornsea et la centrale à gaz de Little Barford décrochent à une minute d'intervalle (environ 1 450 MW). La fréquence descend vers 48,8 Hz : le premier étage de délestage coupe une partie de la consommation, et le reste du réseau tient."),
  ("Le site industriel en îlotage", "Une usine avec ses propres turbines peut se séparer du réseau public quand il défaille et continuer à alimenter ses charges essentielles, à condition d'avoir prévu son propre délestage.")],
 terrain=[
  "Le gestionnaire du réseau garde en permanence une réserve de puissance au moins égale à la perte du plus gros groupe ou de la plus grosse ligne.",
  "Les relais de délestage sont réglés par seuils de fréquence et par tranches de consommation ; on choisit à l'avance ce qu'on coupe en premier et ce qu'on ne coupe jamais (hôpitaux, auxiliaires des centrales).",
  "Dans une usine, les générateurs de secours, les onduleurs et la logique d'îlotage sont testés régulièrement : le jour de la panne, c'est trop tard pour découvrir un réglage faux."],
 choix=dict(mode="dim", titre="Dimensionnement et choix des composants",
  intro="Le premier chiffre à connaître est la vitesse de chute de la fréquence juste après une perte de production. Elle dit combien de temps les protections ont pour agir.",
  criteres=[
   "<b>La perte la plus grave</b> à couvrir (ΔP, en MW) : le plus gros groupe, la plus grosse ligne, ou un ensemble qui peut tomber ensemble.",
   "<b>L'inertie du réseau :</b> la puissance des machines en service S (en MVA) et leur constante d'inertie H (en secondes), de l'ordre de 2 à 9 s pour les grosses machines.",
   "<b>Les seuils et les tranches de délestage :</b> à quelle fréquence on coupe, combien de puissance par tranche, avec quel retard.",
   "<b>La réserve primaire :</b> combien les centrales peuvent ajouter en quelques secondes, et à quelle vitesse."],
  calcul=dict(titre="Exemple : la vitesse de chute de la fréquence", etapes=[
   "Données (valeurs d'illustration, pas celles d'un réseau réel) : réseau à 50 Hz, machines en service S = 3 000 MVA, constante d'inertie H = 4 s, perte brutale ΔP = 838 MW.",
   "Équation du mouvement des alternateurs (forme simplifiée) : la pente initiale de la fréquence vaut df/dt = ΔP × f₀ / (2 × H × S).",
   "Calcul : df/dt = 838 × 50 / (2 × 4 × 3 000) = 41 900 / 24 000 ≈ 1,75 Hz par seconde.",
   "Lecture : sans réaction, la fréquence passerait de 50 à 49 Hz en 1 / 1,75 ≈ 0,57 seconde. Les relais de délestage doivent donc agir en une fraction de seconde : c'est pour cela qu'ils sont automatiques.",
   "Quantité à délester : si la réserve primaire disponible est de 300 MW, il faut couper au moins 838 − 300 = 538 MW, soit environ 18 % d'une consommation de 3 000 MW, réparti en plusieurs tranches."]),
  normes="P. Kundur, <i>Power System Stability and Control</i> (McGraw-Hill, 1994) pour l'équation du mouvement et la stabilité en fréquence ; codes de réseau du gestionnaire national (réserves, délestage) ; IEC 60255 (relais de protection)."),
 histoire=[
  ("14 août 2003", "Dans le nord-est des États-Unis et au Canada, des lignes touchent des arbres et un bogue bloque le logiciel d'alarmes de FirstEnergy : la panne en cascade prive d'électricité environ 55 millions de personnes. Le rapport final de la commission américano-canadienne paraît en avril 2004."),
  ("4 novembre 2006", "En Allemagne, une ligne qui franchit l'Ems est mise hors tension pour laisser passer un navire de croisière. Des déclenchements en cascade coupent le réseau européen en plusieurs morceaux en une vingtaine de secondes ; plus de 15 millions de clients sont touchés."),
  ("9 août 2019", "En Grande-Bretagne, Hornsea 1 (environ 790 MW) et Little Barford (environ 660 MW) décrochent à une minute d'intervalle. La fréquence descend vers 48,8 Hz, seuil du premier étage de délestage, prévu pour couper 5 % de la consommation.")],
 sources=[
  ("Article « Northeast blackout of 2003 », Wikipédia en anglais (consulté en décembre 2026), et U.S.-Canada Power System Outage Task Force, <i>Final Report on the August 14, 2003 Blackout in the United States and Canada</i>, avril 2004.", "https://en.wikipedia.org/wiki/Northeast_blackout_of_2003"),
  ("Article « 2006 European blackout », Wikipédia en anglais (consulté en décembre 2026).", "https://en.wikipedia.org/wiki/2006_European_blackout"),
  ("UK Energy Research Centre, « What happened to our electricity system on Friday August 9th 2019? ».", "https://ukerc.ac.uk/news/what-happened-electricity-system-fri-aug-9-2019/"),
  ("Al Jazeera, « Nigeria suffers nationwide blackout after grid collapses twice in 24 hours », 17 décembre 2026.", "https://www.aljazeera.com/news/2026/12/17/nigeria-suffers-nationwide-blackout-after-grid-collapses-twice-in-24-hours"),
  ("P. Kundur, <i>Power System Stability and Control</i>, McGraw-Hill, 1994.", None)],
 liens=[("Nigeria : le réseau s'effondre deux fois en 24 heures", "/actu/nigeria-reseau-effondrement/"), ("Le grand black-out de 2003", "/electricite/#p01"), ("Le thème Électricité", "/electricite/"), ("L'automate programmable", "/concepts/automate-programmable/")],
 svg=svg_frequence(TXT_FR['frequence'])),
]

# ------------------------------------------------------------------ English version
CONCEPTS_EN = [
dict(CONCEPTS[0],
 titre="Corrosion and linings",
 sous="Why does steel rust, and how do you protect it?",
 chapo="Corrosion is metal slowly turning back into ore. We fight it by adding extra thickness, by separating the metal from the fluid (paint, coating, lining) or by sending it a small electric current.",
 definition=[
  "<b>Corrosion</b> is a chemical reaction between a metal and its environment (water, moist air, soil, acid gases). For steel it is most often an <b>electrochemical</b> reaction: part of the metal dissolves (the anode), electrons flow through the metal, and rust forms. It needs water, oxygen or an acid, and an electrical path.",
  "There are four ways to fight it: <b>choose the material</b> (stainless steel, alloy, plastic), <b>separate the metal from the fluid</b> (paint, coating, internal lining), <b>change the environment</b> (inhibitor, deaeration of the water) or <b>protect it electrically</b> (cathodic protection). And we add a <b>corrosion allowance</b>: extra metal that corrosion can eat away during the life of the asset."],
 image="A cast-iron pan is protected by a layer of oil; a ship's hull by paint and zinc blocks that sacrifice themselves in its place. It is the same fight, at two scales.",
 exemples=[
  ("The Tilenga lined pipe", "In Uganda, Sinopec has laid a composite pipe in Lake Albert for the Tilenga field: an outer carbon steel pipe and an inner high-density polyethylene lining, chosen to resist corrosion (December 2026 news)."),
  ("The buried pipeline", "An external coating (polyethylene, epoxy) isolates the pipe from the soil, and cathodic protection protects the coating defects."),
  ("The offshore platform", "Platform legs carry aluminium or zinc sacrificial anodes: they corrode instead of the steel and are replaced.")],
 terrain=[
  "At the design stage, the materials engineer sets the material, the corrosion allowance and the coating for each line, based on the fluid (water, CO₂, H₂S, chlorides) and the required design life.",
  "In operation, corrosion is monitored with coupons, probes and ultrasonic thickness measurements; the measured rate is compared with the predicted rate.",
  "At inspection, a thickness below the calculated minimum means repairing, replacing or lowering the operating pressure."],
 choix=dict(mode="dim", titre="Sizing and choosing components",
  intro="For a pipe, we first calculate the thickness that holds the pressure, then add what corrosion will consume during the life of the line. A lining can remove much of this allowance.",
  criteres=[
   "<b>The fluid:</b> aerated water, seawater, produced water, dissolved CO₂ and H₂S, temperature: they set the expected corrosion rate.",
   "<b>The design life:</b> the allowance equals the corrosion rate times the design life (for example 0.2 mm/year for 20 years = 4 mm).",
   "<b>The protection option:</b> allowance alone, resistant material, internal coating, plastic liner, inhibitor; compare the whole-life cost.",
   "<b>The limits of a liner:</b> maximum plastic temperature, gas permeation, connection to flanges and welds, inspection at installation."],
  calcul=dict(titre="Example: wall thickness of an injection water line, with and without a liner", etapes=[
   "Data (illustrative values): 6-inch carbon steel pipe (outside diameter D = 168.3 mm), design pressure P = 10 MPa (100 bar), allowable stress S = 138 MPa, seamless pipe (E = 1, W = 1), coefficient Y = 0.4.",
   "Pressure thickness (ASME B31.3 formula): t = P × D / (2 × (S × E × W + P × Y)) = 10 × 168.3 / (2 × (138 + 4)) ≈ 5.93 mm.",
   "Without a liner: assumed corrosion rate 0.2 mm/year for 20 years, allowance c = 4 mm. Minimum thickness: 5.93 + 4 = 9.93 mm. With the 12.5% mill tolerance: 9.93 / 0.875 ≈ 11.3 mm. Schedule 80 (10.97 mm) is not enough: schedule 120 (14.27 mm) is needed.",
   "With an internal liner: the water no longer touches the steel, so the internal allowance drops to zero. Thickness: 5.93 / 0.875 ≈ 6.8 mm: schedule 40 (7.11 mm) is enough.",
   "Conclusion: here the liner takes the steel from 14.27 to 7.11 mm, about half the metal, at the cost of the plastic and of more delicate connections. The applicable code and the project's corrosion study set the real values."]),
  normes="ASME B31.3 (process piping: thickness and corrosion allowance); ASME B36.10M (pipe dimensions); API RP 15LE (polyethylene line pipe); ISO 15589-1 (cathodic protection of pipelines); NACE MR0175 / ISO 15156 (materials in H₂S service); ISO 12944 (protective paint systems)."),
 histoire=[
  ("1824", "Humphry Davy describes to the Royal Society how the copper sheathing of Royal Navy ships can be protected by pieces of iron or zinc: the first cathodic protection, applied the same year to HMS Samarang."),
  ("1834", "Michael Faraday, Davy's former assistant, establishes the quantitative link between corrosion weight loss and electric current: the basis for calculating cathodic protection."),
  ("1865", "In Pennsylvania, water injection into oil reservoirs begins by accident; it becomes common practice, and with it the corrosion of water systems."),
  ("2021", "NACE International (formerly the National Association of Corrosion Engineers) and SSPC, the protective coatings society, merge to form AMPP, the global reference body for corrosion control.")],
 sources=[
  ("H. Davy, papers to the Royal Society, <i>Philosophical Transactions of the Royal Society</i>, vol. 114, 1824; summarised in the article 'Cathodic protection', English Wikipedia (accessed December 2026).", "https://en.wikipedia.org/wiki/Cathodic_protection"),
  ("Article 'Waterflooding', English Wikipedia (accessed December 2026): first water injection at Pithole, Pennsylvania, around 1865.", "https://en.wikipedia.org/wiki/Waterflooding"),
  ("Article 'Association for Materials Protection and Performance', English Wikipedia (accessed December 2026).", "https://en.wikipedia.org/wiki/Association_for_Materials_Protection_and_Performance"),
  ("Xinhua, 'Sinopec completes underwater pipeline pull-in operation for Uganda's oil project', Global Times, 14 December 2026.", "https://www.globaltimes.cn/page/202612/1376193.shtml"),
  ("ASME B31.3, <i>Process Piping</i> (thickness under internal pressure); ASME B36.10M (schedule thicknesses).", None)],
 liens=[("Uganda: a lined pipe pulled into Lake Albert", "/actu/tilenga-conduite-lac-albert/"), ("Materials and corrosion", "/materiaux/"), ("Stress and yield strength", "/concepts/contrainte-et-limite-elastique/")],
 svg=svg_corrosion(TXT_EN['corrosion'])),

dict(CONCEPTS[1],
 titre="Mature fields and the decline curve",
 sous="Why does an oil field produce less and less?",
 chapo="An oil field builds up production, holds a plateau, then declines: reservoir pressure falls and water reaches the wells. A mature field is a field that has entered this decline, and that is kept going with targeted work.",
 definition=[
  "Oil flows out of a reservoir because the rock and fluids are under <b>pressure</b>. Producing lowers that pressure, and well rates fall. Often the water below the oil slowly rises towards the wells: the share of water produced (the <b>water cut</b>) increases.",
  "The <b>decline curve</b> describes this fall in rate over time. It is used to forecast future production and reserves. A <b>mature field</b> is a field that has entered its decline phase, often after decades of production. It remains worth producing as long as it earns more than it costs: that is the <b>economic limit</b>."],
 image="An open bottle of soda: at first the gas pushes hard and the liquid gushes out; then the pressure drops and you have to tip the bottle. A reservoir does the same thing, over a few decades.",
 exemples=[
  ("Yanga and Sendji, in Congo", "These two shallow-water fields have been producing since 1981 and 1983. In 2026 their combined expected output is about 6,000 barrels per day; TotalEnergies is selling its 65% interest to Perenco Congo (December 2026 news)."),
  ("Water injection", "Water is injected into the reservoir to support pressure and push the oil towards the producing wells; this is what the water from Lake Albert is for at the Tilenga field, in Uganda."),
  ("Artificial lift", "When pressure is no longer enough to lift the oil, it gets help: gas injected into the well (gas lift) or a pump at the bottom of the well.")],
 terrain=[
  "Reservoir engineers fit a decline curve to the history of each well and of the field, to forecast production and classify reserves.",
  "Production teams track the pressure, rate and water cut of each well, and pick the work that pays back most: well workovers, new infill wells, artificial lift.",
  "On an old field, surface facilities are often sized for a lot of oil and little water: they have to be adapted to the opposite, and the produced water treated and reinjected."],
 choix=dict(mode="dim", titre="Sizing and choices",
  intro="Forecasting a mature field means fitting a curve to its past, then calculating how much more it will produce and for how long it will stay profitable.",
  criteres=[
   "<b>The current rate</b> qi (barrels per day) and <b>the decline rate</b> D (% per year), taken from the production history.",
   "<b>The shape of the curve:</b> exponential (the rate loses the same fraction each year), hyperbolic or harmonic (the decline slows over time), following Arps' equations.",
   "<b>The economic limit:</b> the rate below which revenue no longer covers operating costs.",
   "<b>The levers:</b> water injection, artificial lift, new wells; each one changes the curve and must earn more than it costs."],
  calcul=dict(titre="Example: forecasting an exponential decline", etapes=[
   "Data (illustrative values, not those of a real field): current rate qi = 10,000 barrels per day, exponential decline D = 12% per year, economic limit 1,500 barrels per day.",
   "Rate in 5 years: q = qi × e^(−D × t) = 10,000 × e^(−0.12 × 5) = 10,000 × e^(−0.6) ≈ 5,490 barrels per day.",
   "Cumulative production over these 5 years: Np = (qi − q) / D = (10,000 − 5,490) / 0.12 ≈ 37,600 barrels per day × year, i.e. × 365 ≈ 13.7 million barrels.",
   "Remaining life: t = ln(qi / q limit) / D = ln(10,000 / 1,500) / 0.12 ≈ 1.90 / 0.12 ≈ 15.8 years.",
   "Reading: if water injection brings the decline down to 8% per year, the same formula gives about 23.7 years of life. That gain is what the operator weighs against the cost of the work."]),
  normes="SPE-PRMS (Petroleum Resources Management System: classification of reserves and resources); J. J. Arps, 'Analysis of Decline Curves' (1945) for the decline equations."),
 histoire=[
  ("1865", "At Pithole, Pennsylvania, water injection into a reservoir begins by accident; it becomes common in Pennsylvania in the 1880s, to drive the oil towards the wells."),
  ("1918", "Lewis and Beal publish in the Transactions of the American Institute of Mining Engineers new methods for estimating the future production of wells from their decline curves."),
  ("1945", "J. J. Arps publishes 'Analysis of Decline Curves': the exponential, hyperbolic and harmonic curves still used today."),
  ("1981 and 1983", "The Yanga and Sendji fields off Congo start production; more than forty years later, they are an example of a mature field.")],
 sources=[
  ("Article 'Waterflooding', English Wikipedia (accessed December 2026).", "https://en.wikipedia.org/wiki/Waterflooding"),
  ("Article 'Decline curve analysis', English Wikipedia (accessed December 2026): Lewis and Beal, 'Some New Methods for Estimating the Future Production of Oil Wells', Transactions of the AIME, 1918.", "https://en.wikipedia.org/wiki/Decline_curve_analysis"),
  ("J. J. Arps, 'Analysis of Decline Curves', Transactions of the AIME, vol. 160, 1945 (reference cited by Penn State's PNG 301 course).", "https://www.e-education.psu.edu/png301/node/860"),
  ("Offshore Engineer, 'TotalEnergies Calls Time on Congo Mature Fields with Perenco Sale Deal', 14 December 2026.", "https://www.oedigital.com/news/545033-totalenergies-calls-time-on-congo-mature-fields-with-perenco-sale-deal")],
 liens=[("Congo: TotalEnergies sells Yanga and Sendji to Perenco", "/actu/yanga-sendji-perenco/"), ("Uganda: a lined pipe pulled into Lake Albert", "/actu/tilenga-conduite-lac-albert/"), ("The Processes theme", "/procedes/"), ("Cavitation and NPSH", "/concepts/cavitation-et-npsh/")],
 svg=svg_declin(TXT_EN['declin'])),

dict(CONCEPTS[2],
 titre="Grid frequency and load shedding",
 sous="Why can a power grid collapse in a few seconds?",
 chapo="On a power grid, generation must match demand at every instant. The frequency (50 Hz in Africa and Europe) shows whether the balance holds: when a power station trips, it falls, and some customers must be cut off to save the rest.",
 definition=[
  "The generators of all the power stations spin together, at a speed that sets the grid <b>frequency</b>: 50 hertz in Africa and Europe, 60 Hz in North America. If demand exceeds generation, the missing energy is taken from the rotation of the machines: they slow down, and the frequency falls. If generation exceeds demand, it rises.",
  "To stop a fall, the grid has three defences: the <b>inertia</b> of the rotating machines, which slows the fall; the <b>primary reserve</b>, where the governors of the power stations raise their output within seconds; and automatic <b>load shedding</b>: under-frequency relays disconnect districts or plants, in blocks, to restore the balance. Without these defences, power stations protect themselves by disconnecting, and everything collapses."],
 image="A bicycle on a hill: if the effort needed suddenly increases, the wheel slows down. To avoid falling, you pedal harder, or lighten the bike. Load shedding is lightening the bike.",
 exemples=[
  ("Nigeria, December 2026", "On 16 December, four transmission lines trip at the same time and about 838 MW of generation disappears: the national grid collapses, then fails again the next day (December 2026 news)."),
  ("Great Britain, August 2019", "The Hornsea offshore wind farm and the Little Barford gas-fired power station trip a minute apart (about 1,450 MW). The frequency falls to around 48.8 Hz: the first stage of load shedding disconnects part of the demand, and the rest of the grid holds."),
  ("An industrial site in island mode", "A plant with its own turbines can separate from the public grid when it fails and keep supplying its essential loads, provided it has planned its own load shedding.")],
 terrain=[
  "The grid operator permanently keeps a power reserve at least equal to the loss of the largest unit or the largest line.",
  "Load-shedding relays are set by frequency thresholds and demand blocks; it is decided in advance what is cut first and what is never cut (hospitals, power station auxiliaries).",
  "In a plant, standby generators, UPS systems and islanding logic are tested regularly: on the day of the outage, it is too late to discover a wrong setting."],
 choix=dict(mode="dim", titre="Sizing and choosing components",
  intro="The first figure to know is how fast the frequency falls just after a loss of generation. It tells you how much time the protection has to act.",
  criteres=[
   "<b>The worst loss</b> to cover (ΔP, in MW): the largest unit, the largest line, or a group that can trip together.",
   "<b>Grid inertia:</b> the rating of the machines online S (in MVA) and their inertia constant H (in seconds), typically 2 to 9 s for large machines.",
   "<b>Load-shedding thresholds and blocks:</b> at what frequency to cut, how much power per block, with what delay.",
   "<b>The primary reserve:</b> how much power the stations can add within seconds, and how fast."],
  calcul=dict(titre="Example: the rate of change of frequency", etapes=[
   "Data (illustrative values, not those of a real grid): 50 Hz grid, machines online S = 3,000 MVA, inertia constant H = 4 s, sudden loss ΔP = 838 MW.",
   "Swing equation of the generators (simplified form): the initial slope of the frequency is df/dt = ΔP × f₀ / (2 × H × S).",
   "Calculation: df/dt = 838 × 50 / (2 × 4 × 3,000) = 41,900 / 24,000 ≈ 1.75 Hz per second.",
   "Reading: with no response, the frequency would go from 50 to 49 Hz in 1 / 1.75 ≈ 0.57 seconds. Load-shedding relays must therefore act within a fraction of a second: that is why they are automatic.",
   "Amount to shed: if the available primary reserve is 300 MW, at least 838 − 300 = 538 MW must be cut, about 18% of a 3,000 MW demand, spread over several blocks."]),
  normes="P. Kundur, <i>Power System Stability and Control</i> (McGraw-Hill, 1994) for the swing equation and frequency stability; the national grid code (reserves, load shedding); IEC 60255 (protection relays)."),
 histoire=[
  ("14 August 2003", "In the north-east of the United States and in Canada, lines touch trees and a bug stalls FirstEnergy's alarm software: the cascading failure leaves about 55 million people without power. The final report of the US-Canada task force is published in April 2004."),
  ("4 November 2006", "In Germany, a line crossing the river Ems is switched off to let a cruise ship pass. Cascading trips split the European grid into several parts within about twenty seconds; more than 15 million customers are affected."),
  ("9 August 2019", "In Great Britain, Hornsea 1 (about 790 MW) and Little Barford (about 660 MW) trip a minute apart. The frequency falls to around 48.8 Hz, the threshold of the first stage of load shedding, designed to disconnect 5% of demand.")],
 sources=[
  ("Article 'Northeast blackout of 2003', English Wikipedia (accessed December 2026), and U.S.-Canada Power System Outage Task Force, <i>Final Report on the August 14, 2003 Blackout in the United States and Canada</i>, April 2004.", "https://en.wikipedia.org/wiki/Northeast_blackout_of_2003"),
  ("Article '2006 European blackout', English Wikipedia (accessed December 2026).", "https://en.wikipedia.org/wiki/2006_European_blackout"),
  ("UK Energy Research Centre, 'What happened to our electricity system on Friday August 9th 2019?'.", "https://ukerc.ac.uk/news/what-happened-electricity-system-fri-aug-9-2019/"),
  ("Al Jazeera, 'Nigeria suffers nationwide blackout after grid collapses twice in 24 hours', 17 December 2026.", "https://www.aljazeera.com/news/2026/12/17/nigeria-suffers-nationwide-blackout-after-grid-collapses-twice-in-24-hours"),
  ("P. Kundur, <i>Power System Stability and Control</i>, McGraw-Hill, 1994.", None)],
 liens=[("Nigeria: the grid collapses twice in 24 hours", "/actu/nigeria-reseau-effondrement/"), ("The great blackout of 2003", "/electricite/#p01"), ("The Electricity theme", "/electricite/"), ("The programmable logic controller", "/concepts/automate-programmable/")],
 svg=svg_frequence(TXT_EN['frequence'])),
]

# ================================================================== ajout du 26/12/2026
# affouillement (01), gaz de synthèse et méthanol (02), puissance hydraulique (03), haute tension (03),
# dépassement de capacité (04), course du soleil (07). Une fonction par croquis, textes FR et EN.
def svg_affouillement(t):
    return S(t['label'],
  '<path class="ln thick" d="M30 70H450M30 86H450"/><path class="ln" d="M60 70V86M120 70V86M180 70V86M300 70V86M360 70V86M420 70V86"/>'
  '<path class="ln thick" d="M215 86V262H265V86"/><rect x="195" y="262" width="90" height="26" class="bx"/>'
  '<path class="lc" d="M30 140C60 134 90 146 120 140S180 146 215 140M265 140C300 134 330 146 360 140S420 146 450 140"/>'
  '<path class="lc thick" d="M50 175H150" marker-end="url(#ah)"/><text x="50" y="166" class="sk c">' + t['courant'] + '</text>'
  '<path class="ln dash" d="M30 225H450"/><path class="ln thick" d="M30 225H130C165 226 180 276 200 276M280 276C300 276 330 228 370 225H450"/>'
  '<text x="330" y="216" class="sk">' + t['lit'] + '</text><path class="lc" d="M160 228V270" marker-start="url(#ah)" marker-end="url(#ah)"/>'
  '<text x="60" y="262" class="sk c">' + t['fosse'] + '</text><text x="196" y="314" class="sk">' + t['semelle'] + '</text>'
  '<text x="275" y="112" class="sk">' + t['pile'] + '</text>')

def svg_methanol(t):
    def b(x, y, w, a, c=''): return f'<rect x="{x}" y="{y}" width="{w}" height="58" rx="6" class="bx"/><text x="{x+10}" y="{y+26}" class="lb s">{a}</text><text x="{x+10}" y="{y+46}" class="sk">{c}</text>'
    return S(t['label'],
  b(20, 50, 130, 'CH₄ + H₂O', t['gaz']) + b(250, 50, 200, t['ref'], t['refc']) + b(250, 170, 200, 'CO + 3 H₂', t['syn']) + b(20, 170, 190, t['rea'], t['reac']) + b(20, 280, 190, 'CH₃OH', t['meth']) +
  '<path class="lc thick" d="M152 79H246" marker-end="url(#ah)"/><path class="lc thick" d="M350 110V166" marker-end="url(#ah)"/>'
  '<path class="lc thick" d="M248 199H214" marker-end="url(#ah)"/><path class="lc thick" d="M105 230V276" marker-end="url(#ah)"/>'
  '<text x="232" y="300" class="sk">' + t['note1'] + '</text><text x="232" y="322" class="sk">' + t['note2'] + '</text>')

def svg_hydro(t):
    return S(t['label'],
  '<path class="ln thick" d="M30 90H190V300"/><path class="lc" d="M30 104C50 98 70 110 90 104S130 110 190 104"/>'
  '<path class="ln thick" d="M190 130L340 262M190 156L326 276"/><circle cx="352" cy="278" r="26" class="fy"/><path class="ln" d="M352 252V304M326 278H378M334 260L370 296M370 260L334 296"/>'
  '<path class="lc" d="M378 296C400 290 420 302 450 296"/><path class="ln thick" d="M190 320H450"/>'
  '<path class="ln dash" d="M200 104H430M380 296H430"/><path class="lc thick" d="M420 108V290" marker-start="url(#ah)" marker-end="url(#ah)"/><text x="428" y="200" class="lb s">H</text>'
  '<path class="lc thick" d="M212 160L290 230" marker-end="url(#ah)"/><text x="262" y="176" class="lb s">Q</text>'
  '<text x="40" y="78" class="sk">' + t['amont'] + '</text><text x="270" y="344" class="sk">' + t['turbine'] + '</text>'
  '<text x="30" y="344" class="sk c">P = η · ρ · g · Q · H</text>')

def svg_ht(t):
    return S(t['label'],
  '<path class="ln thick" d="M150 300L175 90L200 300M158 230H192M154 265H196M130 110H220M140 140H210"/><path class="ln thick" d="M330 300L355 90L380 300M338 230H372M334 265H376M310 110H400M320 140H390"/>'
  '<path class="lc thick" d="M40 120C80 128 110 122 130 112C190 150 260 150 310 112C360 142 420 132 450 124"/>'
  '<rect x="20" y="230" width="70" height="50" rx="6" class="bx"/><text x="28" y="260" class="lb s">' + t['centrale'] + '</text>'
  '<path class="ln" d="M55 230V130"/><path class="ln thick" d="M20 300H460"/>'
  '<text x="40" y="40" class="sk c">P = √3 · U · I · cos φ</text><text x="40" y="64" class="sk c">' + t['pertes'] + '</text>'
  '<text x="215" y="190" class="sk">' + t['l1'] + '</text><text x="215" y="212" class="sk">' + t['l2'] + '</text>')

def svg_depassement(t):
    cells = ''.join(f'<rect x="{30+26*i}" y="70" width="26" height="36" class="bx"/><text x="{38+26*i}" y="95" class="lb s">{c}</text>' for i, c in enumerate('0111111111111111'))
    cells2 = ''.join(f'<rect x="{30+26*i}" y="200" width="26" height="36" class="bx"/><text x="{38+26*i}" y="225" class="lb s">{c}</text>' for i, c in enumerate('1000000000000000'))
    return S(t['label'], cells + cells2 +
  '<text x="30" y="58" class="sk">' + t['haut'] + '</text><text x="30" y="130" class="lb s">32 767</text>'
  '<path class="lc thick" d="M424 116V190" marker-end="url(#ah)"/><text x="384" y="160" class="sk c">+ 1</text>'
  '<text x="30" y="188" class="sk">' + t['bas'] + '</text><text x="30" y="262" class="lb s">− 32 768 ?!</text>'
  '<text x="30" y="306" class="sk c">' + t['n1'] + '</text><text x="30" y="328" class="sk c">' + t['n2'] + '</text>')

def svg_soleil(t):
    return S(t['label'],
  '<path class="ln thick" d="M30 290H450"/><rect x="200" y="220" width="80" height="70" class="bx"/><path class="ln thick" d="M186 220H294"/>'
  '<path class="lc thick" d="M60 290C70 130 150 70 205 62"/><path class="lc thick dash" d="M420 290C410 130 330 70 275 62"/>'
  '<circle cx="150" cy="92" r="13" class="fy"/><circle cx="240" cy="50" r="13" class="fy"/><circle cx="330" cy="92" r="13" class="fy"/>'
  '<path class="ln dash" d="M158 104L214 216M240 66V214M322 104L268 216"/>'
  '<text x="24" y="76" class="sk c">' + t['juin'] + '</text><text x="196" y="26" class="sk c">' + t['equi'] + '</text><text x="348" y="76" class="sk c">' + t['dec'] + '</text>'
  '<text x="40" y="316" class="lb s">N</text><text x="430" y="316" class="lb s">S</text><text x="100" y="344" class="sk">' + t['bas'] + '</text>')

TXT_FR.update(
 affouillement=dict(label="Coupe d'une pile de pont dans une rivière : le courant creuse une fosse autour de la semelle et la prive de son appui", courant="courant", lit="lit d'origine", fosse="fosse", semelle="semelle", pile="pile"),
 methanol=dict(label="Schéma en blocs : gaz naturel et vapeur, reformage, gaz de synthèse, réacteur, méthanol", gaz="gaz + vapeur", ref="Reformage", refc="800 à 900 °C, nickel", syn="gaz de synthèse", rea="Réacteur", reac="250 °C, 50 à 100 bar", meth="méthanol liquide", note1="le four brûle une partie", note2="du gaz pour chauffer"),
 hydro=dict(label="Coupe d'une centrale hydroélectrique : l'eau descend d'une hauteur H avec un débit Q et fait tourner la turbine", amont="eau en amont", turbine="turbine et alternateur"),
 ht=dict(label="Deux pylônes et une ligne partant d'une centrale : à puissance égale, plus la tension est haute, plus le courant et les pertes sont faibles", centrale="usine", pertes="pertes = 3 · R · I²", l1="tension × 2 :", l2="pertes ÷ 4"),
 depassement=dict(label="Seize cases binaires pleines représentant 32 767 ; en ajoutant 1, le signe bascule et la valeur lue devient moins 32 768", haut="16 bits, le plus grand nombre signé", bas="on ajoute 1 : le bit de signe bascule", n1="le compteur est plein,", n2="et le programme lit un nombre faux"),
 soleil=dict(label="Une maison près de l'équateur au sud : en juin le soleil de midi passe au nord, aux équinoxes presque à la verticale, en décembre au sud", juin="juin : 62°", equi="équinoxes : 85°", dec="décembre : 71°", bas="hauteur du soleil à midi, Pointe-Noire"))
TXT_EN.update(
 affouillement=dict(label="Section through a bridge pier in a river: the current digs a hole around the footing and removes its support", courant="current", lit="original bed", fosse="scour hole", semelle="footing", pile="pier"),
 methanol=dict(label="Block diagram: natural gas and steam, reforming, synthesis gas, reactor, methanol", gaz="gas + steam", ref="Reforming", refc="800 to 900 °C, nickel", syn="synthesis gas", rea="Reactor", reac="250 °C, 50 to 100 bar", meth="liquid methanol", note1="the furnace burns part", note2="of the gas for heat"),
 hydro=dict(label="Section through a hydropower plant: water drops through a head H with a flow Q and turns the turbine", amont="upstream water", turbine="turbine and generator"),
 ht=dict(label="Two pylons and a line leaving a power station: at equal power, the higher the voltage, the lower the current and the losses", centrale="plant", pertes="losses = 3 · R · I²", l1="voltage × 2:", l2="losses ÷ 4"),
 depassement=dict(label="Sixteen full binary cells holding 32,767; adding 1 flips the sign and the value read becomes minus 32,768", haut="16 bits, the largest signed number", bas="add 1: the sign bit flips", n1="the counter is full,", n2="and the program reads a wrong number"),
 soleil=dict(label="A house just south of the equator: in June the noon sun passes to the north, at the equinoxes almost overhead, in December to the south", juin="June: 62°", equi="equinoxes: 85°", dec="December: 71°", bas="noon sun altitude, Pointe-Noire"))

_WK = " (consulté en décembre 2026)."
CONCEPTS += [
dict(
 slug="affouillement-et-fondations", pole=1,
 titre="Les fondations d'un pont et l'affouillement",
 sous="Pourquoi un pont sain peut-il tomber par le bas ?",
 chapo="Un pont tient d'abord par ce qu'on ne voit pas : ses fondations. Quand l'eau rapide emporte le sol autour d'une pile, l'appui disparaît, et l'ouvrage peut tomber sans qu'aucune poutre n'ait cassé.",
 definition=[
  "La <b>fondation</b> transmet au sol le poids du pont et des véhicules. Elle peut être <b>superficielle</b> (une semelle large posée sur un bon sol) ou <b>profonde</b> (pieux, caissons) quand le bon sol est plus bas. Dans une rivière, elle doit descendre plus bas que le lit que l'eau peut creuser.",
  "L'<b>affouillement</b> est l'enlèvement du sable et du gravier autour des piles et des culées par le courant. On distingue l'abaissement général du lit sur de longues périodes, le creusement dû au <b>rétrécissement</b> du passage sous le pont, et l'affouillement <b>local</b>, une fosse creusée par les tourbillons au pied de chaque pile. Les trois s'additionnent."],
 image="Au bord de la mer, les pieds dans le sable, une vague se retire : le sable file sous les talons et on s'enfonce. La pile d'un pont vit la même chose pendant une crue.",
 exemples=[
  ("Le viaduc de la Spey, en Écosse", "Des travées de cet ancien pont ferroviaire sont tombées dans la rivière en décembre 2025. L'affouillement a été soupçonné d'abord ; l'étude suivante juge les preuves insuffisantes et désigne plutôt une défaillance de l'appui de pile, de la fondation ou des colonnes. La cause reste à confirmer."),
  ("Le pont de Schoharie Creek, aux États-Unis", "Le 5 avril 1987, pendant une crue, une fosse creusée sous une pile à semelle superficielle fait tomber le pont de l'autoroute : dix morts. Les enrochements qui devaient protéger la semelle étaient trop légers."),
  ("La conduite sous-marine", "Au fond de la mer, le courant peut aussi creuser sous une conduite et la laisser suspendue entre deux appuis : on surveille ces portées libres pour éviter la vibration et la fatigue.")],
 terrain=[
  "Avant de dessiner, on fait une étude de sol et une étude hydraulique : débit de crue, vitesse, hauteur d'eau, nature du lit.",
  "En service, on compare le profil du lit d'une année à l'autre, au pied de chaque pile, surtout après une crue. Un contrôle de la partie visible ne suffit pas.",
  "On protège avec des enrochements assez lourds, des tapis ou des palplanches, et on ferme le pont quand l'eau dépasse un niveau fixé à l'avance."],
 choix=dict(mode="dim", titre="Dimensionnement et choix",
  intro="La question de départ : jusqu'où l'eau peut-elle creuser au pied de la pile ? La fondation doit être assez basse pour tenir encore quand la fosse est au plus profond.",
  criteres=[
   "<b>La pile :</b> sa largeur face au courant et sa forme (ronde, carrée, à nez pointu). Plus elle est large, plus la fosse est profonde.",
   "<b>L'écoulement de crue :</b> hauteur d'eau, vitesse, angle du courant par rapport à la pile.",
   "<b>Le lit :</b> sable, gravier, argile ou rocher ; les matériaux fins partent en premier.",
   "<b>Le total :</b> abaissement général + rétrécissement + affouillement local, puis une marge."],
  calcul=dict(titre="Exemple : la fosse au pied d'une pile ronde", etapes=[
   "Données (valeurs d'illustration) : pile ronde de largeur a = 1,5 m, hauteur d'eau y = 4 m, vitesse V = 2,5 m/s, courant dans l'axe de la pile.",
   "Nombre de Froude : Fr = V / √(g × y) = 2,5 / √(9,81 × 4) ≈ 0,40.",
   "Formule de la circulaire américaine HEC-18 : ys = 2 × K1 × K2 × K3 × a × (y / a)^0,35 × Fr^0,43. Ici K1 = 1 (pile ronde), K2 = 1 (courant aligné), K3 = 1,1 (lit plan ou petites dunes).",
   "Calcul : ys = 2 × 1,1 × 1,5 × 1,41 × 0,674 ≈ 3,1 m. Avec une crue plus rapide (V = 3,5 m/s), on trouve environ 3,6 m.",
   "Lecture : une semelle posée à 2 m sous le lit serait suspendue dans le vide. Il faut descendre plus bas que la fosse, ou passer à des pieux ; des pieux de 12 m perdraient déjà environ un quart de leur longueur utile."]),
  normes="FHWA HEC-18 <i>Evaluating Scour at Bridges</i> (affouillement) et HEC-23 (protections) ; NF EN 1997-1 (Eurocode 7 : calcul géotechnique) ; AASHTO LRFD (ponts, États-Unis)."),
 histoire=[
  ("1886", "Mise en service du viaduc de la Spey, en Écosse, pour le chemin de fer : une grande travée en treillis de fer de 350 pieds (environ 107 m) et six travées plus courtes."),
  ("1961-1976", "Aux États-Unis, 46 des 86 grandes ruptures de ponts routiers de cette période viennent de l'affouillement près des piles."),
  ("5 avril 1987", "Effondrement du pont de Schoharie Creek, dans l'État de New York : dix morts. L'accident pousse à revoir la conception et l'inspection des fondations de ponts."),
  ("1995 et 2001", "Troisième puis quatrième édition de la circulaire américaine sur l'évaluation de l'affouillement des ponts (HEC-18).")],
 sources=[
  ("Article « Bridge scour », Wikipédia en anglais" + _WK, "https://en.wikipedia.org/wiki/Bridge_scour"),
  ("Article « Schoharie Creek Bridge collapse », Wikipédia en anglais" + _WK, "https://en.wikipedia.org/wiki/Schoharie_Creek_Bridge_collapse"),
  ("C. Quirie, « Investigation identifies likely cause of 19th century Spey Viaduct's collapse », Project Scotland, 30 octobre 2026.", "https://projectscot.com/2026/10/investigation-identifies-likely-cause-of-19th-century-spey-viaducts-collapse/"),
  ("STV News, « Historic Moray viaduct to be removed in new year following collapse », 22 décembre 2026.", "https://news.stv.tv/north/historic-moray-viaduct-to-be-removal-in-new-year-following-collapse"),
  ("E. V. Richardson et S. R. Davis, <i>Evaluating Scour at Bridges</i>, Federal Highway Administration, HEC-18, 4e édition, 2001 (formule de l'affouillement local).", None)],
 liens=[("Écosse : le viaduc de la Spey s'est effondré", "/actu/viaduc-spey-fondations/"), ("Génie civil et structures", "/genie-civil/"), ("Le flambement", "/concepts/flambement/")],
 svg=svg_affouillement(TXT_FR['affouillement'])),

dict(
 slug="gaz-de-synthese-et-methanol", pole=2,
 titre="Du gaz naturel au méthanol",
 sous="Comment transformer un gaz en liquide utile ?",
 chapo="On casse d'abord le gaz naturel avec de la vapeur pour obtenir un mélange d'hydrogène et de monoxyde de carbone, le gaz de synthèse. Puis un catalyseur le recombine en méthanol, un liquide facile à stocker et à vendre.",
 definition=[
  "Le <b>gaz de synthèse</b> est un mélange d'hydrogène (H₂) et de monoxyde de carbone (CO). On l'obtient surtout par <b>reformage à la vapeur</b> : CH₄ + H₂O → CO + 3 H₂. Cette réaction absorbe beaucoup de chaleur (206 kJ par mole) et se fait vers 800 à 900 °C, dans des tubes remplis de catalyseur au nickel.",
  "Le <b>méthanol</b> (CH₃OH) se forme ensuite dans un réacteur, vers 250 °C et 50 à 100 bar, sur un catalyseur au cuivre et à l'oxyde de zinc : CO + 2 H₂ → CH₃OH. Le même gaz de synthèse sert aussi à produire de l'hydrogène, de l'ammoniac (pour les engrais) et des carburants liquides."],
 image="On démonte un jouet en briques pour récupérer les pièces, puis on construit autre chose avec. Le reformage démonte le méthane ; le réacteur assemble les pièces en méthanol.",
 exemples=[
  ("Le projet Meliora, au Nigeria", "NNPC et Indorama ont signé un accord-cadre pour une usine de 1,75 million de tonnes par an à Eleme, alimentée par environ 170 millions de pieds cubes de gaz par jour. La décision finale d'investissement reste à prendre."),
  ("Le formaldéhyde", "Une grande partie du méthanol devient du formaldéhyde, base de colles et de résines pour le bois et l'industrie."),
  ("L'injection contre les hydrates", "Sur les champs de gaz, on injecte du méthanol dans les conduites pour empêcher la formation d'hydrates, ces bouchons de glace et de gaz.")],
 terrain=[
  "Le gaz doit être débarrassé du soufre avant le reformeur : le soufre empoisonne le catalyseur au nickel.",
  "On surveille la température de peau des tubes du four : trop chaud, le métal flue et les tubes éclatent ; pas assez de vapeur, du carbone se dépose sur le catalyseur.",
  "Le méthanol est toxique et inflammable, et sa flamme est presque invisible en plein jour : détection, mousse résistant à l'alcool et consignes propres au produit."],
 choix=dict(mode="dim", titre="Dimensionnement et choix",
  intro="Le premier contrôle d'un projet gaz est un bilan de matière : le carbone qui entre avec le gaz doit suffire pour le produit annoncé.",
  criteres=[
   "<b>Le gaz disponible :</b> débit, composition, durée du contrat.",
   "<b>Le procédé de reformage :</b> à la vapeur (four extérieur) ou autotherme (oxygène dans le réacteur), selon la taille et le prix de l'oxygène.",
   "<b>L'équilibre du mélange :</b> le reformage donne 3 H₂ pour 1 CO, le méthanol en demande 2 : l'hydrogène en trop sert de combustible, ou on ajoute du CO₂.",
   "<b>Le débouché :</b> port, stockage, clients ; le méthanol voyage en navire-citerne ordinaire."],
  calcul=dict(titre="Exemple : 170 millions de pieds cubes par jour suffisent-ils pour 1,75 Mt/an ?", etapes=[
   "Hypothèse : gaz assimilé à du méthane pur, usine en marche 365 jours par an. Un pied cube standard contient environ 1,195 mole.",
   "Carbone entrant : 170 × 10⁶ × 1,195 ≈ 203 millions de moles par jour, soit environ 74 milliards de moles par an.",
   "Une mole de méthane donne au mieux une mole de méthanol (32 g) : maximum théorique ≈ 74 × 10⁹ × 32 g ≈ 2,4 millions de tonnes par an.",
   "Rendement en carbone annoncé : 1,75 / 2,4 ≈ 73 à 74 %.",
   "Lecture : environ les trois quarts du carbone finissent dans le produit ; le reste est surtout brûlé pour chauffer le four et faire de la vapeur. Le chiffre du projet est plausible. Un vrai bilan part de la composition exacte du gaz et du procédé retenu."]),
  normes="API 560 (fours) ; API 530 (épaisseur des tubes de four) ; API 941 (aciers et hydrogène à chaud, courbes de Nelson) ; IMPCA (spécification commerciale du méthanol) ; NFPA 30 (liquides inflammables)."),
 histoire=[
  ("1661", "Robert Boyle isole le méthanol pur en distillant du bois de buis : on l'appellera longtemps « esprit de bois »."),
  ("1834", "Jean-Baptiste Dumas et Eugène Péligot déterminent la composition du produit."),
  ("1923", "BASF fabrique du méthanol à partir de gaz de synthèse à Leuna, en Allemagne, à 300 à 400 °C et 250 à 350 atmosphères."),
  ("1966", "ICI utilise un catalyseur au cuivre et à l'oxyde de zinc : le procédé fonctionne à bien plus basse pression, et c'est la base des usines actuelles.")],
 sources=[
  ("Article « Methanol », Wikipédia en anglais" + _WK, "https://en.wikipedia.org/wiki/Methanol"),
  ("Article « Steam reforming », Wikipédia en anglais" + _WK, "https://en.wikipedia.org/wiki/Steam_reforming"),
  ("NNPC Limited, « NNPC, Indorama Sign Agreements for US$1.65bn, 1.75MTPA Methanol Plant », communiqué, 24 décembre 2026.", "https://nnpcgroup.com/insights/press-release-nnpc-indorama-sign-agreements-for-us-1-65bn-1-75-mtpa-methanol-plant"),
  ("Bilan de matière : calcul Core & Nexus.", None)],
 liens=[("Nigeria : du gaz au méthanol à Eleme", "/actu/methanol-nnpc-indorama/"), ("Le thème Procédés", "/procedes/"), ("L'échangeur de chaleur", "/concepts/echangeur-de-chaleur/"), ("La soupape de sécurité", "/concepts/soupape-de-securite/")],
 svg=svg_methanol(TXT_FR['methanol'])),

dict(
 slug="puissance-hydraulique", pole=3,
 titre="La puissance d'une chute d'eau",
 sous="Combien d'électricité peut-on tirer d'une rivière ?",
 chapo="Deux choses comptent : la hauteur de chute et le débit. Leur produit donne la puissance. Mais une rivière ne coule pas au maximum toute l'année : l'énergie livrée dépend des saisons.",
 definition=[
  "L'eau qui descend d'une <b>hauteur de chute</b> H (en mètres) avec un <b>débit</b> Q (en m³ par seconde) peut fournir une puissance P = η × ρ × g × Q × H, où ρ est la masse volumique de l'eau (1 000 kg/m³), g la pesanteur (9,81 m/s²) et η le rendement de la turbine et de l'alternateur.",
  "Une centrale <b>au fil de l'eau</b> a peu ou pas de réserve : elle utilise l'eau qui arrive à cet instant, et l'eau en trop passe sans être turbinée. Une centrale <b>à réservoir</b> garde l'eau pour les heures de pointe. Le <b>facteur de charge</b> compare l'énergie produite en un an à ce que donnerait la puissance maximale en continu."],
 image="Verser une cruche d'eau de la table ou du troisième étage : même eau, mais le choc n'est pas le même. La hauteur compte autant que la quantité.",
 exemples=[
  ("Kinguélé Aval, au Gabon", "Centrale au fil de l'eau d'environ 35 MW sur la rivière Mbei, inaugurée en décembre 2026 pour alimenter Libreville. Prévision du propriétaire en 2021 : jusqu'à 205 GWh par an."),
  ("Itaipu, entre le Brésil et le Paraguay", "Mis en service en 1984 avec 14 000 MW, ce barrage a été le plus puissant du monde jusqu'à celui des Trois-Gorges, en Chine, en 2008."),
  ("La pompe qui tourne à l'envers", "Dans les stations de pompage-turbinage, on remonte l'eau quand l'électricité est abondante et on la turbine quand elle manque : c'est une grande batterie.")],
 terrain=[
  "On choisit la turbine selon la chute et le débit : Pelton pour les hautes chutes, Francis pour les chutes moyennes, Kaplan pour les faibles chutes et les gros débits.",
  "Avant de raccorder un groupe, on le synchronise : même fréquence, même tension et même phase que le réseau. Une erreur ici peut casser l'arbre de la machine.",
  "En saison sèche, le débit baisse et la centrale au fil de l'eau aussi : le réseau garde d'autres moyens de production."],
 choix=dict(mode="dim", titre="Dimensionnement et choix",
  intro="On part de la rivière : son débit au fil des mois et la chute disponible. La puissance installée se choisit ensuite, ni trop petite (eau perdue), ni trop grande (machines arrêtées).",
  criteres=[
   "<b>La chute nette :</b> la différence de niveau moins les pertes dans les conduites.",
   "<b>La courbe des débits classés :</b> combien de jours par an la rivière dépasse chaque débit.",
   "<b>Le débit réservé :</b> l'eau qu'il faut laisser dans la rivière pour la vie et les riverains.",
   "<b>Le réseau :</b> ce qu'il peut recevoir, et à quelles heures il en a besoin."],
  calcul=dict(titre="Exemple : le débit nécessaire pour 35 MW, puis l'énergie d'une année", etapes=[
   "Données (la chute est une valeur d'illustration : l'article ne donne pas celle de Kinguélé Aval) : P = 35 MW, H = 40 m, rendement global η = 0,90.",
   "Débit : Q = P / (η × ρ × g × H) = 35 000 000 / (0,90 × 1 000 × 9,81 × 40) ≈ 99 m³/s.",
   "En saison sèche, si le débit tombe à 60 m³/s, la puissance n'est plus que 0,90 × 1 000 × 9,81 × 60 × 40 ≈ 21 MW.",
   "Maximum théorique sur un an : 35 MW × 8 760 h ≈ 307 GWh.",
   "Avec les 205 GWh prévus en 2021, le facteur de charge serait 205 / 307 ≈ 67 %. C'est élevé : la moyenne mondiale de l'hydroélectricité est d'environ 38 %. Seule la production mesurée dira s'il est atteint."]),
  normes="IEC 60041 (essais de réception des turbines) ; IEC 60193 (essais sur modèle) ; IEC 62270 (automatisation des centrales hydroélectriques) ; codes de réseau du gestionnaire national (raccordement)."),
 histoire=[
  ("1848", "James B. Francis améliore les turbines jusqu'à un rendement de 90 % : la turbine Francis porte son nom."),
  ("1878", "À Cragside, en Angleterre, la première installation hydroélectrique alimente une seule lampe à arc."),
  ("30 septembre 1882", "À Appleton, dans le Wisconsin, la centrale de Vulcan Street commence à fonctionner, avec environ 12,5 kW."),
  ("1984 et 2008", "Itaipu (14 000 MW), puis les Trois-Gorges (22 500 MW) deviennent les plus grandes centrales du monde.")],
 sources=[
  ("Article « Hydropower », Wikipédia en anglais" + _WK, "https://en.wikipedia.org/wiki/Hydropower"),
  ("Article « Hydroelectricity », Wikipédia en anglais" + _WK, "https://en.wikipedia.org/wiki/Hydroelectricity"),
  ("energynews.pro, « Gabon Opens Delayed Kinguele Aval Hydropower Plant of About 35 MW », 25 décembre 2026.", "https://energynews.pro/gabon-opens-delayed-kinguele-aval-hydropower-plant-of-about-35-mw")],
 liens=[("Gabon : le barrage de Kinguélé Aval", "/actu/kinguele-aval-gabon/"), ("La fréquence du réseau et le délestage", "/concepts/frequence-du-reseau/"), ("Le thème Électricité", "/electricite/"), ("La cavitation et le NPSH", "/concepts/cavitation-et-npsh/")],
 svg=svg_hydro(TXT_FR['hydro'])),

dict(
 slug="haute-tension-et-pertes", pole=3,
 titre="La haute tension et les pertes en ligne",
 sous="Pourquoi transporter l'électricité à des centaines de milliers de volts ?",
 chapo="Un câble chauffe, et cette chaleur est de l'électricité perdue. Elle dépend du carré du courant. En montant la tension, on fait passer la même puissance avec moins de courant : les pertes s'effondrent.",
 definition=[
  "Pour une même puissance, <b>tension</b> et <b>courant</b> se compensent. En triphasé : P = √3 × U × I × cos φ. Si la tension double, le courant est divisé par deux.",
  "Le courant qui traverse un câble de résistance R le chauffe : c'est l'<b>effet Joule</b>. Sur une ligne triphasée, les pertes valent 3 × R × I². Courant divisé par deux, pertes divisées par quatre. Le <b>transformateur</b> permet de monter la tension à la sortie de la centrale, puis de la redescendre par étapes près des clients."],
 image="Pour livrer 1 000 litres d'eau, on peut envoyer un gros débit à faible pression ou un petit débit à forte pression. La tension est la pression, le courant est le débit : le petit débit frotte moins dans le tuyau.",
 exemples=[
  ("Le réseau de transport", "Les lignes de transport travaillent en général à 110 kV et plus ; les réseaux de distribution sont en dessous de 33 kV, et la prise de la maison est à 220 ou 230 V."),
  ("Lauffen-Francfort, 1891", "Cette ligne triphasée d'environ 175 km, à 15 kV, prouve qu'on peut transporter du courant alternatif sur une longue distance."),
  ("L'usine et son poste électrique", "Un site industriel reçoit souvent 20 ou 30 kV et transforme sur place. Alimenter un gros moteur en 5,5 ou 6,6 kV plutôt qu'en 400 V réduit la section des câbles.")],
 terrain=[
  "La haute tension impose des distances : on n'approche ni un engin, ni une grue, ni un échafaudage d'une ligne sans étude et sans accord de l'exploitant.",
  "Les poteaux portent des isolateurs, et la végétation est coupée sous les lignes : un arbre trop proche provoque un arc et peut faire déclencher tout un couloir.",
  "Un transformateur chaud ou bruyant se surveille : température, analyse des gaz dissous dans l'huile, mesure des vibrations."],
 choix=dict(mode="dim", titre="Dimensionnement et choix",
  intro="Choisir la tension d'une ligne, c'est comparer le prix des pertes à celui du matériel : plus la tension monte, plus les isolateurs, les pylônes et les postes coûtent cher.",
  criteres=[
   "<b>La puissance à transporter</b> et son évolution prévue.",
   "<b>La distance :</b> plus elle est longue, plus la résistance et la chute de tension augmentent.",
   "<b>La section et le métal du câble :</b> ils fixent la résistance R et l'échauffement admissible.",
   "<b>Les tensions déjà utilisées dans le pays :</b> elles évitent des transformateurs en plus."],
  calcul=dict(titre="Exemple : 100 MW sur 150 km, à trois tensions", etapes=[
   "Données (valeurs d'illustration) : P = 100 MW, cos φ = 0,95, câble en aluminium d'environ 425 mm² par phase, soit R ≈ 0,0283 × 150 000 / 425 ≈ 10 Ω.",
   "À 225 kV : I = 100 × 10⁶ / (√3 × 225 000 × 0,95) ≈ 270 A ; pertes = 3 × 10 × 270² ≈ 2,2 MW, soit 2,2 %.",
   "À 110 kV : I ≈ 552 A ; pertes ≈ 9,2 MW, soit plus de 9 %.",
   "À 20 kV : I ≈ 3 040 A ; le calcul donne 277 MW de pertes, plus que la puissance envoyée : c'est impossible, la ligne ne peut pas fonctionner.",
   "Lecture : la tension choisit presque tout. Un vrai projet ajoute la réactance de la ligne, la chute de tension et l'effet couronne."]),
  normes="IEC 60038 (tensions normalisées) ; IEC 60076 (transformateurs) ; IEC 60826 (lignes aériennes) ; NF C 18-510 (sécurité des opérations électriques, France)."),
 histoire=[
  ("1884", "Première longue ligne en courant alternatif, 34 km, à l'exposition de Turin, en Italie."),
  ("1886", "William Stanley montre à Great Barrington, dans le Massachusetts, un réseau qui abaisse la tension par transformateurs pour alimenter 23 commerces."),
  ("1891", "Ligne triphasée de Lauffen à Francfort, environ 175 km à 15 kV."),
  ("1914", "55 réseaux dans le monde fonctionnent déjà à plus de 70 kV ; la tension la plus haute atteint 150 kV.")],
 sources=[
  ("Article « Electric power transmission », Wikipédia en anglais" + _WK, "https://en.wikipedia.org/wiki/Electric_power_transmission"),
  ("Exemple chiffré : calcul Core & Nexus.", None)],
 liens=[("Le thème Électricité", "/electricite/"), ("La fréquence du réseau et le délestage", "/concepts/frequence-du-reseau/"), ("La puissance d'une chute d'eau", "/concepts/puissance-hydraulique/")],
 svg=svg_ht(TXT_FR['ht'])),

dict(
 slug="depassement-de-capacite", pole=4,
 titre="Le dépassement de capacité",
 sous="Que se passe-t-il quand un nombre est trop grand pour sa case ?",
 chapo="Dans un ordinateur ou un automate, chaque nombre a une case de taille fixe. S'il devient trop grand, la case déborde et le programme lit une valeur fausse. C'est ce qui a détruit la première Ariane 5.",
 definition=[
  "Un nombre entier est rangé dans un nombre fixe de <b>bits</b>. Sur 16 bits avec signe, on va de −32 768 à 32 767. Sur 32 bits, jusqu'à 2 147 483 647. Au-delà, il n'y a plus de place : c'est le <b>dépassement de capacité</b> (<i>overflow</i>).",
  "Selon le langage et le matériel, le résultat <b>repart de l'autre côté</b> (32 767 + 1 donne −32 768), <b>reste bloqué</b> au maximum, ou <b>déclenche une erreur</b> qui peut arrêter le programme. Dans les trois cas, le reste du système reçoit une information fausse ou plus d'information du tout."],
 image="Le compteur kilométrique d'une vieille voiture : après 99 999 km, il affiche 00 000. La voiture n'est pas neuve, c'est le compteur qui n'a plus de chiffres.",
 exemples=[
  ("Ariane 5, vol 501", "Un nombre sur 64 bits est converti vers une case de 16 bits. Le logiciel, repris d'Ariane 4, n'avait pas prévu la vitesse plus grande d'Ariane 5. Les deux calculateurs, identiques, s'arrêtent pour la même raison, et la fusée est détruite moins d'une minute après le décollage."),
  ("Le Boeing 787", "En 2015, l'autorité américaine de l'aviation demande de redémarrer régulièrement le système électrique : un compteur en centièmes de seconde sur 32 bits déborde après environ 249 jours."),
  ("Le totalisateur d'un débitmètre", "Un compteur de litres sur 16 bits dans un automate déborde en quelques heures : la production du jour devient négative à l'écran.")],
 terrain=[
  "Dans un automate, on vérifie le type de chaque variable (INT sur 16 bits, DINT sur 32 bits, REAL) au moment où l'on reprend un programme d'un autre site.",
  "Aux essais, on teste avec les valeurs extrêmes : capteur en butée, compteur presque plein, marche continue pendant des semaines.",
  "Deux calculateurs identiques avec le même logiciel tombent ensemble : la redondance protège d'une panne de matériel, pas d'une erreur de programme."],
 choix=dict(mode="dim", titre="Choisir la bonne case",
  intro="Pour chaque variable, on se demande quelle est la plus grande valeur possible, puis combien de temps elle mettra à l'atteindre.",
  criteres=[
   "<b>La plage réelle :</b> minimum et maximum physiques, y compris en situation anormale.",
   "<b>Le temps avant débordement :</b> pour les compteurs et les horloges, en marche continue.",
   "<b>La conversion :</b> toute conversion vers une case plus petite est vérifiée avant, jamais supposée.",
   "<b>La réaction :</b> que fait le système si la valeur sort de la plage : alarme, valeur bloquée, position de repli ?"],
  calcul=dict(titre="Exemple : le totalisateur de litres", etapes=[
   "Un débitmètre envoie une impulsion par litre, avec un débit de 120 litres par minute.",
   "Compteur sur 16 bits signé : maximum 32 767 litres. Durée : 32 767 / 120 ≈ 273 minutes, soit environ 4 h 33. Il déborde avant la fin du poste.",
   "Compteur sur 32 bits signé : maximum 2 147 483 647 litres. Durée : environ 34 ans de marche continue.",
   "Horloge en millisecondes sur 32 bits sans signe : 4 294 967 296 ms ≈ 49,7 jours. Un automate qui tourne depuis deux mois peut donc se tromper, alors que tout allait bien aux essais.",
   "Règle pratique : choisir 32 ou 64 bits, noter la durée avant débordement dans l'analyse fonctionnelle, et tester le passage."]),
  normes="IEC 61131-3 (langages et types de données des automates) ; IEC 61508-3 (logiciels de sécurité) ; MISRA C (règles de programmation pour systèmes embarqués)."),
 histoire=[
  ("1985-1987", "L'appareil de radiothérapie Therac-25 donne des surdoses mortelles ; un dépassement de capacité fait partie des causes, avec l'absence de sécurités matérielles."),
  ("4 juin 1996", "Premier vol d'Ariane 5 : la conversion d'un nombre de 64 bits en 16 bits échoue, 37 secondes après le décollage. Perte : plus de 370 millions de dollars."),
  ("19 juillet 1996", "Le rapport de la commission d'enquête présidée par Jacques-Louis Lions est publié : les essais n'avaient pas utilisé la trajectoire d'Ariane 5."),
  ("2038", "Les horloges qui comptent les secondes depuis 1970 sur 32 bits signés déborderont ; les systèmes sont progressivement corrigés.")],
 sources=[
  ("Article « Ariane flight V88 », Wikipédia en anglais" + _WK, "https://en.wikipedia.org/wiki/Ariane_flight_V88"),
  ("Article « Integer overflow », Wikipédia en anglais" + _WK, "https://en.wikipedia.org/wiki/Integer_overflow"),
  ("J.-L. Lions et al., <i>Ariane 5 Flight 501 Failure</i>, rapport de la commission d'enquête, ESA et CNES, 19 juillet 1996 (cité par la première source).", None)],
 liens=[("Ariane 5, vol 501", "/informatique/#p01"), ("L'automate programmable", "/concepts/automate-programmable/"), ("Les barrières de sécurité", "/concepts/barrieres-de-securite/")],
 svg=svg_depassement(TXT_FR['depassement'])),

dict(
 slug="course-du-soleil", pole=7,
 titre="La course du soleil",
 sous="D'où vient le soleil, et comment s'en servir ou s'en protéger ?",
 chapo="Le soleil ne passe pas au même endroit toute l'année. Une formule simple donne sa hauteur à midi pour n'importe quelle ville. Elle décide de l'orientation d'un bâtiment, de la taille d'un débord et de la pente d'un panneau solaire.",
 definition=[
  "Vu du sol, le soleil décrit chaque jour un arc d'est en ouest. Sa position se repère par sa <b>hauteur</b> au-dessus de l'horizon et son <b>azimut</b> (la direction). L'axe de la Terre est incliné d'environ 23,4° : c'est pour cela que l'arc monte et descend avec les saisons.",
  "À midi solaire, la hauteur vaut h = 90° − |φ − δ|, où φ est la <b>latitude</b> du lieu et δ la <b>déclinaison</b> du soleil : +23,44° le 21 juin, 0° aux équinoxes, −23,44° le 21 décembre. Entre les deux tropiques, le soleil de midi passe tantôt au nord, tantôt au sud."],
 image="Une lampe qu'on promène au-dessus d'une boîte : juste au-dessus, elle chauffe le couvercle ; sur le côté, elle chauffe une paroi. Le bâtiment est la boîte.",
 exemples=[
  ("L'immeuble R+2 de la série", "À Pointe-Noire, le soleil de midi est à 62° au nord le 21 juin et à 71° au sud le 21 décembre : les grandes façades regardent le nord et le sud, et des débords les protègent (épisode 2)."),
  ("Sun Rock, à Taïwan", "L'agence MVRDV a dessiné ce bâtiment pour capter le soleil : pente douce au sud pour midi, dôme au nord pour le matin et le soir, avec 2 270 panneaux."),
  ("Le panneau solaire", "Près de l'équateur, un panneau presque à plat reçoit le plus d'énergie sur l'année ; on garde quand même une petite pente pour que la pluie le lave.")],
 terrain=[
  "L'architecte trace le diagramme solaire du terrain avant le premier plan, puis vérifie les ombres des bâtiments voisins et des arbres.",
  "Une boussole ne suffit pas : elle donne le nord magnétique, différent du nord géographique. On corrige, ou on utilise un plan calé.",
  "Sur un chantier, la même étude sert à placer l'ombre des postes de travail et à éviter l'éblouissement des grutiers."],
 choix=dict(mode="dim", titre="Dimensionnement et choix",
  intro="On cherche la profondeur du débord (balcon, casquette) qui met une fenêtre à l'ombre à midi, au moment où le soleil fait face à la façade.",
  criteres=[
   "<b>La latitude</b> du lieu et <b>la date</b> la plus gênante pour chaque façade.",
   "<b>L'orientation :</b> au nord et au sud, un débord horizontal suffit ; à l'est et à l'ouest, le soleil est bas, il faut un écran vertical.",
   "<b>La fenêtre :</b> sa hauteur et la distance entre son haut et le débord.",
   "<b>Le but :</b> se protéger toute l'année (climat chaud) ou laisser entrer le soleil d'hiver (climat froid)."],
  calcul=dict(titre="Exemple : ombrer une fenêtre au nord, à Pointe-Noire", etapes=[
   "Données : latitude φ = −4,78° ; date la plus gênante pour le nord : 21 juin, δ = +23,44°.",
   "Hauteur du soleil à midi : h = 90 − |−4,78 − 23,44| = 61,8°.",
   "La fenêtre mesure 1,20 m de haut et son sommet est à 0,30 m sous le débord : il faut une ombre de 1,50 m.",
   "L'ombre descend de d = p × tan h. Donc p = 1,50 / tan 61,8° = 1,50 / 1,87 ≈ 0,80 m.",
   "Lecture : un débord de 0,80 m met toute la fenêtre à l'ombre à midi, toute l'année. Avec 0,50 m, l'ombre s'arrête à 0,93 m : un peu plus de la moitié haute du vitrage est protégée."]),
  normes="ISO 52010-1 (rayonnement solaire sur une surface, pour les calculs d'énergie des bâtiments) ; ISO 15927 (données climatiques) ; réglementation thermique du pays, quand elle existe."),
 histoire=[
  ("Ier siècle avant J.-C.", "Dans <i>De architectura</i> (livre VI, chapitre 1), Vitruve demande d'adapter la maison au climat : fermée et abritée dans le Nord, plus ouverte et tournée vers le nord ou le nord-est dans les pays chauds du Sud."),
  ("1957", "Les frères Aladar et Victor Olgyay publient <i>Solar Control and Shading Devices</i> : comment calculer les protections solaires d'un bâtiment."),
  ("1963", "Victor Olgyay publie <i>Design with Climate</i>, un des livres fondateurs de l'architecture bioclimatique.")],
 sources=[
  ("Vitruve, <i>The Ten Books on Architecture</i>, livre VI, chapitre 1, traduction anglaise de M. H. Morgan.", "https://lexundria.com/vitr/6.1/mg"),
  ("Article « Victor Olgyay », Wikipédia en anglais" + _WK, "https://en.wikipedia.org/wiki/Victor_Olgyay"),
  ("Article « Sun path », Wikipédia en anglais" + _WK, "https://en.wikipedia.org/wiki/Sun_path"),
  ("K. Barandy, « MVRDV completes solar-covered 'sun rock' shaped by the path of the sun in taiwan », designboom, 17 décembre 2026.", "https://www.designboom.com/architecture/mvrdv-completes-solar-covered-sun-rock-changhua-taiwan/"),
  ("Hauteurs du soleil : calcul Core & Nexus.", None)],
 liens=[("Série R+2, épisode 2 : soleil, vent et orientation", "/serie-r-plus-2/02-soleil-vent-et-orientation/"), ("Taïwan : un bâtiment dessiné par la course du soleil", "/actu/sun-rock-taiwan/"), ("La ventilation naturelle", "/concepts/ventilation-naturelle/"), ("Architecture bioclimatique et confort tropical", "/architecture-bioclimatique/")],
 svg=svg_soleil(TXT_FR['soleil'])),
]

_BY = {c['slug']: c for c in CONCEPTS}
_WE = " (accessed December 2026)."
CONCEPTS_EN += [
dict(_BY["affouillement-et-fondations"],
 titre="Bridge foundations and scour",
 sous="Why can a sound bridge fall from below?",
 chapo="A bridge stands first of all on what you cannot see: its foundations. When fast water carries away the soil around a pier, the support disappears, and the structure can fall without a single beam having broken.",
 definition=[
  "The <b>foundation</b> transfers the weight of the bridge and its traffic to the ground. It can be <b>shallow</b> (a wide footing resting on good soil) or <b>deep</b> (piles, caissons) when the good soil lies lower. In a river, it must go deeper than the bed the water can dig out.",
  "<b>Scour</b> is the removal of sand and gravel around piers and abutments by the current. There is the general lowering of the bed over long periods, <b>contraction</b> scour where the bridge narrows the channel, and <b>local</b> scour, a hole dug by vortices at the foot of each pier. The three add up."],
 image="At the seaside, feet in the sand, a wave draws back: the sand runs away under your heels and you sink. A bridge pier goes through the same thing during a flood.",
 exemples=[
  ("The Spey Viaduct, in Scotland", "Spans of this former railway bridge fell into the river in December 2025. Scour was suspected first; the later investigation found insufficient evidence and points instead to a failure in the pier support, foundation or columns. The cause remains to be confirmed."),
  ("The Schoharie Creek bridge, in the United States", "On 5 April 1987, during a flood, a hole scoured under a pier on a shallow footing brought down the motorway bridge: ten people died. The riprap meant to protect the footing was too light."),
  ("The subsea pipeline", "On the seabed, the current can also dig under a pipeline and leave it hanging between two supports: these free spans are monitored to avoid vibration and fatigue.")],
 terrain=[
  "Before drawing anything, a soil investigation and a hydraulic study are carried out: flood flow, velocity, water depth, nature of the bed.",
  "In service, the bed profile is compared from year to year at the foot of each pier, especially after a flood. Checking the visible part is not enough.",
  "Protection means riprap that is heavy enough, mats or sheet piles, and closing the bridge when the water exceeds a level set in advance."],
 choix=dict(mode="dim", titre="Sizing and choice",
  intro="The starting question: how deep can the water dig at the foot of the pier? The foundation must be low enough to hold even when the hole is at its deepest.",
  criteres=[
   "<b>The pier:</b> its width facing the current and its shape (round, square, sharp-nosed). The wider it is, the deeper the hole.",
   "<b>The flood flow:</b> water depth, velocity, angle of the current to the pier.",
   "<b>The bed:</b> sand, gravel, clay or rock; fine materials go first.",
   "<b>The total:</b> general lowering + contraction + local scour, then a margin."],
  calcul=dict(titre="Example: the hole at the foot of a round pier", etapes=[
   "Data (illustrative values): round pier of width a = 1.5 m, water depth y = 4 m, velocity V = 2.5 m/s, current aligned with the pier.",
   "Froude number: Fr = V / √(g × y) = 2.5 / √(9.81 × 4) ≈ 0.40.",
   "Formula from the US circular HEC-18: ys = 2 × K1 × K2 × K3 × a × (y / a)^0.35 × Fr^0.43. Here K1 = 1 (round pier), K2 = 1 (aligned current), K3 = 1.1 (plane bed or small dunes).",
   "Calculation: ys = 2 × 1.1 × 1.5 × 1.41 × 0.674 ≈ 3.1 m. With a faster flood (V = 3.5 m/s), the result is about 3.6 m.",
   "Reading: a footing placed 2 m below the bed would hang in mid-water. You must go deeper than the hole, or use piles; 12 m piles would already lose about a quarter of their useful length."]),
  normes="FHWA HEC-18 <i>Evaluating Scour at Bridges</i> and HEC-23 (countermeasures); EN 1997-1 (Eurocode 7: geotechnical design); AASHTO LRFD (bridges, United States)."),
 histoire=[
  ("1886", "The Spey Viaduct opens in Scotland for the railway: one large 350-foot (about 107 m) iron lattice span and six shorter spans."),
  ("1961-1976", "In the United States, 46 of the 86 major highway bridge failures of this period result from scour near piers."),
  ("5 April 1987", "The Schoharie Creek bridge in New York State collapses: ten people die. The accident leads to a review of how bridge foundations are designed and inspected."),
  ("1995 and 2001", "Third and then fourth edition of the US circular on evaluating scour at bridges (HEC-18).")],
 sources=[
  ("\"Bridge scour\", Wikipedia" + _WE, "https://en.wikipedia.org/wiki/Bridge_scour"),
  ("\"Schoharie Creek Bridge collapse\", Wikipedia" + _WE, "https://en.wikipedia.org/wiki/Schoharie_Creek_Bridge_collapse"),
  ("C. Quirie, \"Investigation identifies likely cause of 19th century Spey Viaduct's collapse\", Project Scotland, 30 October 2026.", "https://projectscot.com/2026/10/investigation-identifies-likely-cause-of-19th-century-spey-viaducts-collapse/"),
  ("STV News, \"Historic Moray viaduct to be removed in new year following collapse\", 22 December 2026.", "https://news.stv.tv/north/historic-moray-viaduct-to-be-removal-in-new-year-following-collapse"),
  ("E. V. Richardson and S. R. Davis, <i>Evaluating Scour at Bridges</i>, Federal Highway Administration, HEC-18, 4th edition, 2001 (local scour formula).", None)],
 liens=[("Scotland: the Spey Viaduct collapsed", "/actu/viaduc-spey-fondations/"), ("Civil and structural engineering", "/genie-civil/"), ("Buckling", "/concepts/flambement/")],
 svg=svg_affouillement(TXT_EN['affouillement'])),

dict(_BY["gaz-de-synthese-et-methanol"],
 titre="From natural gas to methanol",
 sous="How do you turn a gas into a useful liquid?",
 chapo="First, natural gas is broken up with steam to give a mixture of hydrogen and carbon monoxide: synthesis gas. Then a catalyst recombines it into methanol, a liquid that is easy to store and sell.",
 definition=[
  "<b>Synthesis gas</b> is a mixture of hydrogen (H₂) and carbon monoxide (CO). It is mostly made by <b>steam reforming</b>: CH₄ + H₂O → CO + 3 H₂. This reaction absorbs a lot of heat (206 kJ per mole) and takes place at about 800 to 900 °C, in tubes filled with nickel catalyst.",
  "<b>Methanol</b> (CH₃OH) then forms in a reactor, at about 250 °C and 50 to 100 bar, over a copper and zinc oxide catalyst: CO + 2 H₂ → CH₃OH. The same synthesis gas is also used to make hydrogen, ammonia (for fertiliser) and liquid fuels."],
 image="You take a brick toy apart to get the pieces, then build something else with them. Reforming takes methane apart; the reactor assembles the pieces into methanol.",
 exemples=[
  ("The Meliora project, in Nigeria", "NNPC and Indorama have signed a framework agreement for a 1.75 million tonne per year plant at Eleme, fed by about 170 million cubic feet of gas per day. The final investment decision is still to come."),
  ("Formaldehyde", "A large share of methanol becomes formaldehyde, the basis of glues and resins for wood and industry."),
  ("Injection against hydrates", "On gas fields, methanol is injected into flowlines to prevent hydrates, plugs made of ice and gas.")],
 terrain=[
  "Sulphur must be removed from the gas before the reformer: it poisons the nickel catalyst.",
  "The skin temperature of the furnace tubes is monitored: too hot, and the metal creeps and the tubes burst; too little steam, and carbon builds up on the catalyst.",
  "Methanol is toxic and flammable, and its flame is almost invisible in daylight: detection, alcohol-resistant foam and product-specific instructions are needed."],
 choix=dict(mode="dim", titre="Sizing and choice",
  intro="The first check on a gas project is a material balance: the carbon that comes in with the gas must be enough for the product announced.",
  criteres=[
   "<b>The available gas:</b> flow, composition, length of the contract.",
   "<b>The reforming process:</b> steam (external furnace) or autothermal (oxygen inside the reactor), depending on size and the price of oxygen.",
   "<b>The balance of the mixture:</b> reforming gives 3 H₂ for 1 CO, methanol needs 2: the excess hydrogen is used as fuel, or CO₂ is added.",
   "<b>The outlet:</b> port, storage, customers; methanol travels in an ordinary tanker."],
  calcul=dict(titre="Example: are 170 million cubic feet per day enough for 1.75 Mt/yr?", etapes=[
   "Assumption: gas treated as pure methane, plant running 365 days a year. One standard cubic foot contains about 1.195 moles.",
   "Carbon in: 170 × 10⁶ × 1.195 ≈ 203 million moles per day, about 74 billion moles per year.",
   "One mole of methane gives at best one mole of methanol (32 g): theoretical maximum ≈ 74 × 10⁹ × 32 g ≈ 2.4 million tonnes per year.",
   "Announced carbon yield: 1.75 / 2.4 ≈ 73 to 74%.",
   "Reading: about three quarters of the carbon ends up in the product; the rest is mostly burned to heat the furnace and raise steam. The project's figure is plausible. A real balance starts from the exact gas composition and the chosen process."]),
  normes="API 560 (fired heaters); API 530 (heater tube thickness); API 941 (steels in hot hydrogen service, Nelson curves); IMPCA (commercial methanol specification); NFPA 30 (flammable liquids)."),
 histoire=[
  ("1661", "Robert Boyle isolates pure methanol by distilling boxwood: it will long be called \"wood spirit\"."),
  ("1834", "Jean-Baptiste Dumas and Eugène Péligot determine its composition."),
  ("1923", "BASF makes methanol from synthesis gas at Leuna, Germany, at 300 to 400 °C and 250 to 350 atmospheres."),
  ("1966", "ICI uses a copper and zinc oxide catalyst: the process works at much lower pressure and is the basis of today's plants.")],
 sources=[
  ("\"Methanol\", Wikipedia" + _WE, "https://en.wikipedia.org/wiki/Methanol"),
  ("\"Steam reforming\", Wikipedia" + _WE, "https://en.wikipedia.org/wiki/Steam_reforming"),
  ("NNPC Limited, \"NNPC, Indorama Sign Agreements for US$1.65bn, 1.75MTPA Methanol Plant\", press release, 24 December 2026.", "https://nnpcgroup.com/insights/press-release-nnpc-indorama-sign-agreements-for-us-1-65bn-1-75-mtpa-methanol-plant"),
  ("Material balance: Core & Nexus calculation.", None)],
 liens=[("Nigeria: from gas to methanol at Eleme", "/actu/methanol-nnpc-indorama/"), ("The Processes theme", "/procedes/"), ("The heat exchanger", "/concepts/echangeur-de-chaleur/"), ("The pressure safety valve", "/concepts/soupape-de-securite/")],
 svg=svg_methanol(TXT_EN['methanol'])),

dict(_BY["puissance-hydraulique"],
 titre="The power of falling water",
 sous="How much electricity can you get from a river?",
 chapo="Two things matter: the head and the flow. Their product gives the power. But a river does not run at its peak all year: the energy delivered depends on the seasons.",
 definition=[
  "Water falling through a <b>head</b> H (in metres) with a <b>flow</b> Q (in m³ per second) can supply a power P = η × ρ × g × Q × H, where ρ is the density of water (1,000 kg/m³), g gravity (9.81 m/s²) and η the efficiency of the turbine and generator.",
  "A <b>run-of-river</b> plant has little or no storage: it uses the water arriving at that moment, and any excess passes unused. A <b>reservoir</b> plant keeps water for peak hours. The <b>capacity factor</b> compares the energy produced in a year with what continuous full power would give."],
 image="Pour a jug of water from the table or from the third floor: same water, but not the same impact. Height matters as much as quantity.",
 exemples=[
  ("Kinguélé Aval, in Gabon", "A run-of-river plant of about 35 MW on the Mbei River, opened in December 2026 to supply Libreville. The owner's 2021 forecast: up to 205 GWh per year."),
  ("Itaipu, between Brazil and Paraguay", "Opened in 1984 with 14,000 MW, this dam was the most powerful in the world until China's Three Gorges in 2008."),
  ("The pump that runs backwards", "In pumped storage plants, water is pumped up when electricity is plentiful and turbined when it is scarce: it is a large battery.")],
 terrain=[
  "The turbine is chosen from the head and the flow: Pelton for high heads, Francis for medium heads, Kaplan for low heads and large flows.",
  "Before a unit is connected, it is synchronised: same frequency, same voltage and same phase as the grid. A mistake here can break the machine's shaft.",
  "In the dry season the flow drops, and so does a run-of-river plant: the grid keeps other means of generation."],
 choix=dict(mode="dim", titre="Sizing and choice",
  intro="Start from the river: its flow month by month and the available head. The installed capacity is then chosen, neither too small (wasted water) nor too large (idle machines).",
  criteres=[
   "<b>The net head:</b> the difference in level minus the losses in the waterways.",
   "<b>The flow duration curve:</b> how many days a year the river exceeds each flow.",
   "<b>The environmental flow:</b> the water that must be left in the river for wildlife and residents.",
   "<b>The grid:</b> what it can take, and at what times it needs it."],
  calcul=dict(titre="Example: the flow needed for 35 MW, then a year's energy", etapes=[
   "Data (the head is an illustrative value: the article does not give Kinguélé Aval's): P = 35 MW, H = 40 m, overall efficiency η = 0.90.",
   "Flow: Q = P / (η × ρ × g × H) = 35,000,000 / (0.90 × 1,000 × 9.81 × 40) ≈ 99 m³/s.",
   "In the dry season, if the flow drops to 60 m³/s, the power is only 0.90 × 1,000 × 9.81 × 60 × 40 ≈ 21 MW.",
   "Theoretical maximum over a year: 35 MW × 8,760 h ≈ 307 GWh.",
   "With the 205 GWh forecast in 2021, the capacity factor would be 205 / 307 ≈ 67%. That is high: the world average for hydropower is about 38%. Only measured output will tell whether it is reached."]),
  normes="IEC 60041 (turbine acceptance tests); IEC 60193 (model tests); IEC 62270 (hydropower plant automation); national grid codes (connection)."),
 histoire=[
  ("1848", "James B. Francis improves turbines to 90% efficiency: the Francis turbine bears his name."),
  ("1878", "At Cragside, in England, the first hydroelectric installation powers a single arc lamp."),
  ("30 September 1882", "In Appleton, Wisconsin, the Vulcan Street Plant starts operating, with about 12.5 kW."),
  ("1984 and 2008", "Itaipu (14,000 MW), then Three Gorges (22,500 MW) become the largest power stations in the world.")],
 sources=[
  ("\"Hydropower\", Wikipedia" + _WE, "https://en.wikipedia.org/wiki/Hydropower"),
  ("\"Hydroelectricity\", Wikipedia" + _WE, "https://en.wikipedia.org/wiki/Hydroelectricity"),
  ("energynews.pro, \"Gabon Opens Delayed Kinguele Aval Hydropower Plant of About 35 MW\", 25 December 2026.", "https://energynews.pro/gabon-opens-delayed-kinguele-aval-hydropower-plant-of-about-35-mw")],
 liens=[("Gabon: the Kinguélé Aval plant", "/actu/kinguele-aval-gabon/"), ("Grid frequency and load shedding", "/concepts/frequence-du-reseau/"), ("The Electricity theme", "/electricite/"), ("Cavitation and NPSH", "/concepts/cavitation-et-npsh/")],
 svg=svg_hydro(TXT_EN['hydro'])),

dict(_BY["haute-tension-et-pertes"],
 titre="High voltage and line losses",
 sous="Why carry electricity at hundreds of thousands of volts?",
 chapo="A cable heats up, and that heat is lost electricity. It depends on the square of the current. Raising the voltage carries the same power with less current: losses collapse.",
 definition=[
  "For the same power, <b>voltage</b> and <b>current</b> trade off. In three-phase: P = √3 × U × I × cos φ. If the voltage doubles, the current is halved.",
  "Current flowing through a cable of resistance R heats it: this is <b>Joule heating</b>. On a three-phase line the losses are 3 × R × I². Halve the current and the losses are divided by four. The <b>transformer</b> raises the voltage at the power station, then lowers it step by step near the customers."],
 image="To deliver 1,000 litres of water, you can send a large flow at low pressure or a small flow at high pressure. Voltage is the pressure, current is the flow: the small flow rubs less against the pipe.",
 exemples=[
  ("The transmission grid", "Transmission lines generally run at 110 kV and above; distribution networks are below 33 kV, and the home socket is at 220 or 230 V."),
  ("Lauffen-Frankfurt, 1891", "This three-phase line of about 175 km, at 15 kV, proved that alternating current can be carried over a long distance."),
  ("The plant and its substation", "An industrial site often receives 20 or 30 kV and transforms it on site. Feeding a large motor at 5.5 or 6.6 kV rather than 400 V reduces cable size.")],
 terrain=[
  "High voltage imposes distances: no machine, crane or scaffolding goes near a line without a study and the operator's agreement.",
  "Pylons carry insulators, and vegetation is cut under the lines: a tree that is too close causes an arc and can trip a whole corridor.",
  "A hot or noisy transformer is watched: temperature, dissolved gas analysis of the oil, vibration measurement."],
 choix=dict(mode="dim", titre="Sizing and choice",
  intro="Choosing a line's voltage means comparing the cost of losses with the cost of equipment: the higher the voltage, the more insulators, pylons and substations cost.",
  criteres=[
   "<b>The power to carry</b> and how it is expected to grow.",
   "<b>The distance:</b> the longer it is, the higher the resistance and voltage drop.",
   "<b>The size and metal of the conductor:</b> they set the resistance R and the allowable heating.",
   "<b>The voltages already used in the country:</b> they avoid extra transformers."],
  calcul=dict(titre="Example: 100 MW over 150 km, at three voltages", etapes=[
   "Data (illustrative values): P = 100 MW, cos φ = 0.95, aluminium conductor of about 425 mm² per phase, so R ≈ 0.0283 × 150,000 / 425 ≈ 10 Ω.",
   "At 225 kV: I = 100 × 10⁶ / (√3 × 225,000 × 0.95) ≈ 270 A; losses = 3 × 10 × 270² ≈ 2.2 MW, or 2.2%.",
   "At 110 kV: I ≈ 552 A; losses ≈ 9.2 MW, more than 9%.",
   "At 20 kV: I ≈ 3,040 A; the calculation gives 277 MW of losses, more than the power sent: impossible, the line cannot work.",
   "Reading: voltage decides almost everything. A real project adds the line's reactance, the voltage drop and the corona effect."]),
  normes="IEC 60038 (standard voltages); IEC 60076 (transformers); IEC 60826 (overhead lines); NF C 18-510 (safety of electrical work, France)."),
 histoire=[
  ("1884", "First long alternating current line, 34 km, at the Turin exhibition in Italy."),
  ("1886", "In Great Barrington, Massachusetts, William Stanley demonstrates a network that steps the voltage down with transformers to supply 23 businesses."),
  ("1891", "Three-phase line from Lauffen to Frankfurt, about 175 km at 15 kV."),
  ("1914", "55 systems around the world already operate above 70 kV; the highest voltage reaches 150 kV.")],
 sources=[
  ("\"Electric power transmission\", Wikipedia" + _WE, "https://en.wikipedia.org/wiki/Electric_power_transmission"),
  ("Worked example: Core & Nexus calculation.", None)],
 liens=[("The Electricity theme", "/electricite/"), ("Grid frequency and load shedding", "/concepts/frequence-du-reseau/"), ("The power of falling water", "/concepts/puissance-hydraulique/")],
 svg=svg_ht(TXT_EN['ht'])),

dict(_BY["depassement-de-capacite"],
 titre="Integer overflow",
 sous="What happens when a number is too big for its box?",
 chapo="In a computer or a PLC, every number has a box of fixed size. If it becomes too big, the box overflows and the program reads a wrong value. That is what destroyed the first Ariane 5.",
 definition=[
  "An integer is stored in a fixed number of <b>bits</b>. On 16 signed bits, it runs from −32,768 to 32,767. On 32 bits, up to 2,147,483,647. Beyond that there is no room left: this is <b>overflow</b>.",
  "Depending on the language and the hardware, the result <b>wraps around</b> (32,767 + 1 gives −32,768), <b>stays stuck</b> at the maximum, or <b>raises an error</b> that can stop the program. In all three cases, the rest of the system receives wrong information, or none at all."],
 image="The odometer of an old car: after 99,999 km it shows 00,000. The car is not new, the counter has simply run out of digits.",
 exemples=[
  ("Ariane 5, flight 501", "A 64-bit number is converted to a 16-bit box. The software, reused from Ariane 4, had not allowed for Ariane 5's higher speed. The two identical computers stop for the same reason, and the rocket is destroyed less than a minute after lift-off."),
  ("The Boeing 787", "In 2015, the US aviation authority asks for the electrical system to be restarted regularly: a 32-bit counter in hundredths of a second overflows after about 249 days."),
  ("A flowmeter totaliser", "A 16-bit litre counter in a PLC overflows within a few hours: the day's production turns negative on the screen.")],
 terrain=[
  "In a PLC, check the type of every variable (INT on 16 bits, DINT on 32 bits, REAL) whenever a program is reused from another site.",
  "During testing, use extreme values: sensor at its limit, counter almost full, weeks of continuous running.",
  "Two identical computers with the same software fail together: redundancy protects against a hardware failure, not against a programming error."],
 choix=dict(mode="dim", titre="Choosing the right box",
  intro="For each variable, ask what the largest possible value is, then how long it will take to reach it.",
  criteres=[
   "<b>The real range:</b> physical minimum and maximum, including in abnormal situations.",
   "<b>The time to overflow:</b> for counters and clocks, in continuous operation.",
   "<b>The conversion:</b> any conversion to a smaller box is checked first, never assumed.",
   "<b>The reaction:</b> what does the system do if the value leaves its range: alarm, clamped value, fallback position?"],
  calcul=dict(titre="Example: the litre totaliser", etapes=[
   "A flowmeter sends one pulse per litre, at a flow of 120 litres per minute.",
   "16-bit signed counter: maximum 32,767 litres. Time: 32,767 / 120 ≈ 273 minutes, about 4 h 33. It overflows before the end of the shift.",
   "32-bit signed counter: maximum 2,147,483,647 litres. Time: about 34 years of continuous running.",
   "32-bit unsigned millisecond clock: 4,294,967,296 ms ≈ 49.7 days. A PLC that has been running for two months can therefore go wrong, although everything was fine during testing.",
   "Rule of thumb: choose 32 or 64 bits, write the time to overflow in the functional specification, and test the rollover."]),
  normes="IEC 61131-3 (PLC languages and data types); IEC 61508-3 (safety software); MISRA C (programming rules for embedded systems)."),
 histoire=[
  ("1985-1987", "The Therac-25 radiotherapy machine gives fatal overdoses; an overflow is one of the causes, along with the lack of hardware safety controls."),
  ("4 June 1996", "First flight of Ariane 5: converting a 64-bit number to 16 bits fails 37 seconds after launch. Loss: more than 370 million dollars."),
  ("19 July 1996", "The report of the inquiry board chaired by Jacques-Louis Lions is published: the tests had not used Ariane 5's trajectory."),
  ("2038", "Clocks that count the seconds since 1970 on 32 signed bits will overflow; systems are gradually being corrected.")],
 sources=[
  ("\"Ariane flight V88\", Wikipedia" + _WE, "https://en.wikipedia.org/wiki/Ariane_flight_V88"),
  ("\"Integer overflow\", Wikipedia" + _WE, "https://en.wikipedia.org/wiki/Integer_overflow"),
  ("J.-L. Lions et al., <i>Ariane 5 Flight 501 Failure</i>, inquiry board report, ESA and CNES, 19 July 1996 (cited by the first source).", None)],
 liens=[("Ariane 5, flight 501", "/informatique/#p01"), ("The programmable logic controller", "/concepts/automate-programmable/"), ("Safety barriers", "/concepts/barrieres-de-securite/")],
 svg=svg_depassement(TXT_EN['depassement'])),

dict(_BY["course-du-soleil"],
 titre="The path of the sun",
 sous="Where does the sun come from, and how do you use it or keep it out?",
 chapo="The sun does not pass in the same place all year. A simple formula gives its altitude at noon for any city. It decides a building's orientation, the size of an overhang and the tilt of a solar panel.",
 definition=[
  "Seen from the ground, the sun follows an arc from east to west every day. Its position is given by its <b>altitude</b> above the horizon and its <b>azimuth</b> (direction). The Earth's axis is tilted by about 23.4°: that is why the arc rises and falls with the seasons.",
  "At solar noon, the altitude is h = 90° − |φ − δ|, where φ is the <b>latitude</b> of the place and δ the <b>declination</b> of the sun: +23.44° on 21 June, 0° at the equinoxes, −23.44° on 21 December. Between the two tropics, the noon sun passes sometimes to the north, sometimes to the south."],
 image="A lamp moved around above a box: directly overhead, it heats the lid; from the side, it heats a wall. The building is the box.",
 exemples=[
  ("The three-storey building of the series", "In Pointe-Noire, the noon sun is at 62° to the north on 21 June and 71° to the south on 21 December: the long facades face north and south, and overhangs protect them (episode 2)."),
  ("Sun Rock, in Taiwan", "The architects MVRDV designed this building to capture the sun: a gentle slope to the south for midday, a dome to the north for morning and evening, with 2,270 panels."),
  ("The solar panel", "Near the equator, an almost flat panel receives the most energy over the year; a slight tilt is kept so that rain washes it.")],
 terrain=[
  "The architect draws the plot's sun path diagram before the first plan, then checks the shadows of nearby buildings and trees.",
  "A compass is not enough: it shows magnetic north, which differs from true north. Correct it, or use a georeferenced plan.",
  "On a construction site, the same study is used to place shade for workstations and to avoid dazzling crane operators."],
 choix=dict(mode="dim", titre="Sizing and choice",
  intro="We look for the depth of the overhang (balcony, canopy) that puts a window in the shade at noon, when the sun faces the facade.",
  criteres=[
   "<b>The latitude</b> of the place and the most troublesome <b>date</b> for each facade.",
   "<b>The orientation:</b> to the north and south, a horizontal overhang is enough; to the east and west the sun is low and a vertical screen is needed.",
   "<b>The window:</b> its height and the distance between its top and the overhang.",
   "<b>The aim:</b> protection all year round (hot climate) or letting in the winter sun (cold climate)."],
  calcul=dict(titre="Example: shading a north-facing window in Pointe-Noire", etapes=[
   "Data: latitude φ = −4.78°; most troublesome date for the north: 21 June, δ = +23.44°.",
   "Altitude of the sun at noon: h = 90 − |−4.78 − 23.44| = 61.8°.",
   "The window is 1.20 m high and its top is 0.30 m below the overhang: 1.50 m of shade is needed.",
   "The shade reaches down d = p × tan h. So p = 1.50 / tan 61.8° = 1.50 / 1.87 ≈ 0.80 m.",
   "Reading: a 0.80 m overhang puts the whole window in the shade at noon, all year round. With 0.50 m, the shade stops at 0.93 m: just over the upper half of the glazing is protected."]),
  normes="ISO 52010-1 (solar radiation on a surface, for building energy calculations); ISO 15927 (climatic data); the country's thermal regulations, where they exist."),
 histoire=[
  ("1st century BC", "In <i>De architectura</i> (Book VI, chapter 1), Vitruvius asks for the house to suit the climate: roofed over and sheltered in the north, more open and facing north or north-east in the hot countries of the south."),
  ("1957", "The brothers Aladar and Victor Olgyay publish <i>Solar Control and Shading Devices</i>: how to calculate a building's sun protection."),
  ("1963", "Victor Olgyay publishes <i>Design with Climate</i>, one of the founding books of bioclimatic architecture.")],
 sources=[
  ("Vitruvius, <i>The Ten Books on Architecture</i>, Book VI, chapter 1, translated by M. H. Morgan.", "https://lexundria.com/vitr/6.1/mg"),
  ("\"Victor Olgyay\", Wikipedia" + _WE, "https://en.wikipedia.org/wiki/Victor_Olgyay"),
  ("\"Sun path\", Wikipedia" + _WE, "https://en.wikipedia.org/wiki/Sun_path"),
  ("K. Barandy, \"MVRDV completes solar-covered 'sun rock' shaped by the path of the sun in taiwan\", designboom, 17 December 2026.", "https://www.designboom.com/architecture/mvrdv-completes-solar-covered-sun-rock-changhua-taiwan/"),
  ("Sun altitudes: Core & Nexus calculation.", None)],
 liens=[("Three-storey series, episode 2: sun, wind and orientation", "/serie-r-plus-2/02-soleil-vent-et-orientation/"), ("Taiwan: a building shaped by the path of the sun", "/actu/sun-rock-taiwan/"), ("Natural ventilation", "/concepts/ventilation-naturelle/"), ("Bioclimatic architecture and tropical comfort", "/architecture-bioclimatique/")],
 svg=svg_soleil(TXT_EN['soleil'])),
]

# ------------------------------------------------------------------ fiches liées à la page « 27 mètres dans le vide » (galerie Richard Rogers), pôle 01
def svg_levier(t):
    return S(t['label'],
  '<path class="ln thick" d="M50 200H430"/><path class="ln" d="M150 204l-28 60h56Z"/><circle cx="150" cy="200" r="6" class="fy"/>'
  '<path class="lc thick" d="M410 110V190" marker-end="url(#ah)"/><text x="392" y="98" class="lb s">F</text>'
  '<path class="lc thick" d="M62 110V190" marker-end="url(#ah)"/><text x="40" y="98" class="lb s">R</text>'
  '<path class="ln dash" d="M62 210V310M150 268V310M410 210V310"/><path class="ln" d="M62 300H150M150 300H410"/>'
  '<text x="100" y="328" class="sk c">a</text><text x="270" y="328" class="sk c">d</text>'
  '<text x="150" y="50" class="sk">' + t['eq'] + '</text>')

def svg_porte(t):
    return S(t['label'],
  '<path class="ln thick" d="M80 60V260"/><path class="ln" d="M50 80l30-20M50 110l30-20M50 140l30-20M50 170l30-20M50 200l30-20M50 230l30-20M50 260l30-20"/>'
  '<path class="ln dash" d="M80 140H430"/><path class="lc thick" d="M80 140C200 142 320 160 430 192"/>'
  + ''.join(f'<path class="ln" d="M{x} 88V122" marker-end="url(#ah)"/>' for x in (120, 190, 260, 330, 400)) +
  '<text x="150" y="72" class="sk">' + t['charge'] + '</text><path class="ln" d="M446 142V188"/><text x="384" y="222" class="sk c">' + t['fleche'] + '</text>'
  '<path class="fy" d="M80 262L80 330C170 326 300 274 430 262Z"/><text x="190" y="332" class="sk c">' + t['moment'] + '</text>')

def svg_tirant(t):
    return S(t['label'],
  '<path class="ln thick" d="M30 130H450"/><rect x="80" y="96" width="80" height="34" class="bx"/><rect x="310" y="96" width="80" height="34" class="bx"/>'
  '<path class="lc thick" d="M120 96V26" marker-end="url(#ah)"/><path class="lc thick" d="M350 26V90" marker-end="url(#ah)"/>'
  '<text x="136" y="50" class="sk c">' + t['tire'] + '</text><text x="366" y="50" class="sk c">' + t['pousse'] + '</text>'
  '<path class="ln thick" d="M120 130V320M350 130V320"/><path class="ln dash" d="M30 200H450"/>'
  '<path class="lc" d="M108 210V320H132V210ZM338 210V320H362V210Z"/>'
  + ''.join(f'<path class="ln" d="M{x} {a}V{b}" marker-end="url(#ah)"/>' for x, a, b in ((96, 236, 286), (144, 236, 286), (326, 286, 236), (374, 286, 236))) +
  '<text x="176" y="176" class="sk">' + t['mou'] + '</text><text x="176" y="258" class="sk">' + t['rocher'] + '</text>')

_GAL = "/genie-civil/galerie-richard-rogers/"
_AR = "https://www.architecturalrecord.com/articles/15014-richard-rogers-final-project"
_GA = "https://galileoandeinstein.phys.virginia.edu/tns_draft/tns_109to152.html"

CONCEPTS += [
dict(
 slug="bras-de-levier-et-moment", pole=1,
 titre="Le bras de levier et le moment",
 sous="Pourquoi la distance compte autant que la force ?",
 chapo="Une petite force placée loin peut faire autant d'effet qu'une grande force placée près. Le moment mesure cet effet : c'est la force multipliée par sa distance au point d'appui.",
 definition=[
  "Le <b>bras de levier</b> est la distance entre un point d'appui (ou un axe) et la ligne d'action d'une force, mesurée à angle droit de cette force. Le <b>moment</b> est le produit des deux : <b>M = F × d</b>. Il se mesure en newtons-mètres (N·m) ou, dans le bâtiment, en kilonewtons-mètres (kN·m).",
  "Un objet reste immobile quand les moments qui veulent le faire tourner dans un sens sont égaux à ceux qui veulent le faire tourner dans l'autre. Cette règle d'équilibre sert partout : une balance, une grue, une clé, une poutre."],
 image="Essayez de fermer une porte en poussant tout près des gonds, puis au bord. La porte est la même, mais au bord il faut beaucoup moins de force : le bras de levier travaille pour vous.",
 exemples=[
  ("La galerie Richard Rogers, en Provence", "Cette galerie avance de 27 m au-dessus d'une pente. Un kilo posé au bout sollicite l'appui autant que 27 kg posés à 1 m du pivot. À l'arrière, des tirants empêchent l'ensemble de basculer."),
  ("La clé et le boulon", "Pour serrer un boulon à 300 N·m, il faut 1 000 N au bout d'une clé de 30 cm, mais 300 N au bout d'une clé d'un mètre."),
  ("La grue mobile", "Une grue lève beaucoup de charge près d'elle, et très peu au bout de sa flèche. Son tableau de charges donne le poids permis pour chaque distance.")],
 terrain=[
  "Au levage, on vérifie toujours le couple « poids et portée » : une charge correcte à 5 m peut faire basculer l'engin à 12 m.",
  "En charpente et en tuyauterie, on cherche où le moment est le plus grand : c'est là qu'on met la section la plus forte ou le meilleur assemblage.",
  "Au serrage, on contrôle le couple avec une clé dynamométrique, au lieu de rallonger la clé avec un tube."],
 choix=dict(mode="dim", titre="Dimensionnement et choix",
  intro="Vérifier un basculement, c'est comparer deux moments autour du même axe : celui qui renverse et celui qui retient.",
  criteres=[
   "<b>L'axe de basculement :</b> le bord d'appui autour duquel l'objet tournerait (pivot, patin, roue).",
   "<b>Les forces qui renversent :</b> charge levée, vent, élan, chacune avec sa distance à l'axe.",
   "<b>Les forces qui retiennent :</b> poids propre, contrepoids, ancrage, chacun avec sa distance.",
   "<b>La marge :</b> le moment qui retient doit dépasser nettement celui qui renverse ; la norme ou le constructeur fixe l'écart."],
  calcul=dict(titre="Exemple : une grue va-t-elle basculer ?", etapes=[
   "Données (valeurs d'illustration) : engin et contrepoids de 12 t, centre de gravité à 2,5 m en arrière de l'axe de basculement ; charge de 2 t, crochet et élingues compris, à 10 m en avant.",
   "Moment qui retient : 12 × 2,5 = 30 t·m, soit environ 294 kN·m.",
   "Moment qui renverse : 2 × 10 = 20 t·m, soit environ 196 kN·m. Le rapport vaut 30 / 20 = 1,5.",
   "Avec la même charge à 15 m : 2 × 15 = 30 t·m. Le rapport tombe à 1 : la grue est au point de basculer.",
   "Lecture : la charge n'a pas changé, seule la distance a changé. Sur chantier, on suit le tableau de charges du constructeur, qui compte aussi le vent, le mouvement et la résistance de la flèche."]),
  normes="ISO 4305 (stabilité des grues mobiles) ; NF EN 13000 (grues mobiles) ; NF EN 1990 (Eurocode : équilibre statique d'une structure)."),
 histoire=[
  ("IIIe siècle av. J.-C.", "Archimède démontre la loi du levier dans <i>De l'équilibre des figures planes</i> : deux poids s'équilibrent à des distances inversement proportionnelles à leur valeur."),
  ("1638", "Galilée applique le levier à la résistance d'une poutre fixée dans un mur, dans ses <i>Discours concernant deux sciences nouvelles</i>."),
  ("1687", "Pierre Varignon publie le théorème qui porte son nom : le moment de la résultante de plusieurs forces concourantes est égal à la somme de leurs moments.")],
 sources=[
  ("Article « On the Equilibrium of Planes », Wikipédia en anglais" + _WK, "https://en.wikipedia.org/wiki/On_the_Equilibrium_of_Planes"),
  ("Galilée, <i>Dialogues Concerning Two New Sciences</i>, 1638, deuxième journée, traduction de H. Crew et A. de Salvio.", _GA),
  ("Article « Varignon's theorem (mechanics) », Wikipédia en anglais" + _WK, "https://en.wikipedia.org/wiki/Varignon%27s_theorem_(mechanics)"),
  ("T. Abrahams, « Richard Rogers' Final Project », Architectural Record, 24 février 2021 (image de la balançoire).", _AR)],
 liens=[("27 mètres dans le vide : la galerie Richard Rogers", _GAL), ("Le porte-à-faux", "/concepts/porte-a-faux/"), ("La contrainte et la limite d'élasticité", "/concepts/contrainte-et-limite-elastique/")],
 svg=svg_levier(dict(label="Un levier sur un pivot : une force F à la distance d d'un côté, une force R à la distance a de l'autre", eq="F × d = R × a"))),

dict(
 slug="porte-a-faux", pole=1,
 titre="Le porte-à-faux",
 sous="Comment tenir dans le vide avec un seul côté d'appui ?",
 chapo="Un balcon, une aile d'avion, un plongeoir : un côté tenu, l'autre dans le vide. Le porte-à-faux dégage l'espace en dessous, mais chaque mètre de plus coûte beaucoup plus cher que le précédent.",
 definition=[
  "Une structure est en <b>porte-à-faux</b> (ou en <b>console</b>) quand elle dépasse son dernier appui et finit dans le vide. Tout son poids est repris du même côté : l'appui doit la porter et aussi l'empêcher de tourner.",
  "L'effort est le plus grand à l'appui et nul au bout. Pour une poutre uniforme sous une charge répartie q, le moment à l'appui vaut <b>M = q × L² / 2</b> et la flèche au bout <b>f = q × L⁴ / (8 × E × I)</b>. Doubler la longueur multiplie donc le moment par 4 et la flèche par 16."],
 image="Tenez un livre bras tendu. Près du corps, il ne pèse presque rien ; à bout de bras, c'est l'épaule qui souffre, pas la main. L'épaule, c'est l'appui du porte-à-faux.",
 exemples=[
  ("La galerie Richard Rogers, en Provence", "Un porte-à-faux de 27 m en treillis d'acier, posé sur quatre points : deux pivots à l'avant, deux groupes de tirants à l'arrière."),
  ("Le balcon d'un immeuble", "La dalle dépasse de la façade. Les aciers principaux sont en haut, car c'est le dessus qui est tendu : les poser en bas est une faute grave."),
  ("Le pont du Forth, en Écosse", "Achevé en 1890, ce pont ferroviaire en acier a des travées de 521 m portées par de grands bras en porte-à-faux.")],
 terrain=[
  "On prévoit l'ancrage en même temps que la poutre : un porte-à-faux tient par ce qui se passe derrière l'appui.",
  "Au montage, on garde les étais ou on suit un ordre précis de levage : une console à moitié montée n'a pas encore son équilibre final.",
  "Sur un ouvrage occupé, on contrôle la flèche au bout et les vibrations sous les pas, pas seulement la résistance."],
 choix=dict(mode="dim", titre="Dimensionnement et choix",
  intro="On vérifie trois choses : la résistance à l'appui, la flèche au bout et l'ancrage à l'arrière. Pour une console longue, la flèche ou les vibrations décident souvent avant la résistance.",
  criteres=[
   "<b>La longueur L :</b> elle compte au carré pour le moment et à la puissance 4 pour la flèche.",
   "<b>La hauteur de la section :</b> c'est le moyen le plus efficace de gagner en raideur ; on peut la réduire vers le bout, où l'effort est faible.",
   "<b>Le type de structure :</b> poutre pleine pour quelques mètres, treillis pour les grandes portées, plus léger à raideur égale.",
   "<b>L'arrière :</b> un contrepoids, une travée arrière ou des tirants doivent reprendre le soulèvement."],
  calcul=dict(titre="Exemple : une console en IPE 200, à 3 m puis à 6 m", etapes=[
   "Données (valeurs d'illustration) : charge répartie q = 5 kN/m, poids propre compris ; IPE 200 en acier S235 : W = 194 cm³, I = 1 943 cm⁴, E = 210 000 MPa.",
   "À L = 3 m, moment à l'appui : M = 5 × 3² / 2 = 22,5 kN·m. Contrainte : σ = M / W = 22 500 000 / 194 000 ≈ 116 MPa, sous la limite de 235 MPa.",
   "Flèche au bout : f = 5 × 3 000⁴ / (8 × 210 000 × 19 430 000) ≈ 12 mm, soit L / 240 environ.",
   "À L = 6 m : M = 5 × 6² / 2 = 90 kN·m, donc σ ≈ 464 MPa : le profil ne passe plus. La flèche théorique monte à environ 198 mm, 16 fois plus.",
   "Lecture : deux fois plus long ne demande pas deux fois plus d'acier, mais une autre structure. Un calcul réel ajoute les coefficients de sécurité, le déversement et l'attache."]),
  normes="NF EN 1990 et NF EN 1991-1-1 (bases de calcul et charges) ; NF EN 1993-1-1 (acier) ; NF EN 1992-1-1 (béton armé) ; ISO 10137 (vibrations des bâtiments et passerelles)."),
 histoire=[
  ("1638", "Galilée étudie une poutre fixée dans un mur et montre que le moment dû à son propre poids croît comme le carré de sa longueur."),
  ("1866-1867", "L'ingénieur allemand Heinrich Gerber brevette une poutre à articulations, puis construit le pont de Hassfurt, sur le Main : l'un des premiers ponts modernes en porte-à-faux."),
  ("1890", "Le pont du Forth, en Écosse, est achevé, avec des travées de 521 m. Ses ingénieurs l'avaient expliqué par une photo célèbre : deux hommes assis, bras tendus, en portent un troisième."),
  ("2021", "Ouverture de la galerie de dessins Richard Rogers, au Château La Coste : 27 m dans le vide.")],
 sources=[
  ("Galilée, <i>Dialogues Concerning Two New Sciences</i>, 1638, deuxième journée, traduction de H. Crew et A. de Salvio.", _GA),
  ("Article « Cantilever bridge », Wikipédia en anglais" + _WK, "https://en.wikipedia.org/wiki/Cantilever_bridge"),
  ("T. Abrahams, « Richard Rogers' Final Project », Architectural Record, 24 février 2021.", _AR),
  ("Formules de la console : résistance des matériaux classique ; calcul Core & Nexus.", None)],
 liens=[("27 mètres dans le vide : la galerie Richard Rogers", _GAL), ("Le bras de levier et le moment", "/concepts/bras-de-levier-et-moment/"), ("Les tirants et les micropieux", "/concepts/tirants-et-micropieux/"), ("Plans cotés : coffrage et ferraillage", "/genie-civil/plans-cotes/")],
 svg=svg_porte(dict(label="Une poutre fixée dans un mur, chargée sur toute sa longueur : elle descend au bout, et le moment est le plus grand contre le mur", charge="charge répartie q", fleche="flèche", moment="moment, le plus grand à l'appui"))),

dict(
 slug="tirants-et-micropieux", pole=1,
 titre="Les tirants et les micropieux",
 sous="Comment accrocher un ouvrage au sol ?",
 chapo="Une fondation ne sert pas seulement à porter : parfois, elle doit retenir. Le tirant travaille en traction, le micropieu descend chercher le bon terrain par un trou de petit diamètre. Ensemble, ils accrochent un ouvrage au sol.",
 definition=[
  "Un <b>tirant</b> est une barre ou un câble d'acier qui travaille en <b>traction</b> : il tire, il ne pousse pas. Un tirant d'ancrage est scellé dans le terrain par un coulis de ciment ; on peut le tendre à l'avance pour limiter les mouvements.",
  "Un <b>micropieu</b> est un pieu de petit diamètre (moins de 300 mm quand il est foré), fait d'une armature d'acier scellée au coulis. Il tient surtout par le <b>frottement</b> le long de son fût, si bien qu'il peut porter en compression ou retenir en traction. Une petite foreuse suffit, ce qui le rend utile dans les endroits difficiles d'accès."],
 image="Une cheville dans un mur : la vis ne tient pas par son bout, mais par le frottement sur toute la longueur de la cheville. Un micropieu, c'est une cheville de plusieurs mètres.",
 exemples=[
  ("La galerie Richard Rogers, en Provence", "À l'arrière, deux groupes de quatre tirants d'acier empêchent la galerie de basculer. Les efforts descendent dans des micropieux qui atteignent 65 pieds, soit 20 m environ."),
  ("La reprise d'un bâtiment ancien", "Quand le sol cède sous un vieux mur, on fore des micropieux à travers la fondation existante, sans démolir."),
  ("Le mur de soutènement", "Au bord d'une fouille profonde, des tirants ancrés dans le terrain, derrière la paroi, évitent les étais au milieu du chantier.")],
 terrain=[
  "On commence par une étude de sol : le frottement disponible change beaucoup entre une argile molle et un rocher.",
  "On fait des essais de traction ou de chargement sur place, avant ou pendant les travaux, pour vérifier la capacité réelle.",
  "On protège l'acier contre la corrosion : enrobage de coulis, gaine ou épaisseur en plus. C'est ce qui fixe la durée de vie d'un ancrage."],
 choix=dict(mode="dim", titre="Dimensionnement et choix",
  intro="Un ancrage peut céder de trois façons : l'acier casse, le scellement glisse, ou le bloc de terrain se soulève en entier. On vérifie les trois.",
  criteres=[
   "<b>L'effort :</b> traction, compression ou les deux selon les cas de charge (vent, foule, séisme).",
   "<b>Le terrain :</b> frottement entre coulis et sol, profondeur du bon terrain, présence d'eau.",
   "<b>L'acier :</b> section de la barre ou du tube, et métal perdu par corrosion pendant la vie de l'ouvrage.",
   "<b>Le groupe :</b> des micropieux trop rapprochés soulèvent le même bloc de terrain et s'aident moins."],
  calcul=dict(titre="Exemple : un micropieu qui retient 300 kN", etapes=[
   "Données (valeurs d'illustration) : traction de service F = 300 kN, forage D = 200 mm, frottement coulis et rocher altéré qs = 200 kPa, coefficient de sécurité global de 2 sur le scellement.",
   "Résistance à atteindre : 2 × 300 = 600 kN.",
   "Longueur scellée : L = 600 / (π × 0,20 × 200) ≈ 4,8 m, donc 5 m dans le bon terrain. La couche molle au-dessus ne compte pas.",
   "Acier : avec une limite d'élasticité de 500 MPa utilisée à 60 %, il faut 300 000 / 300 = 1 000 mm², soit une barre de 40 mm (1 257 mm²). Ce qui dépasse sert de réserve contre la corrosion.",
   "Lecture : il reste à vérifier le poids du bloc de terrain accroché et l'allongement de la barre. Sur un vrai projet, l'étude de sol et les essais fixent qs."]),
  normes="NF EN 14199 (exécution des micropieux) ; NF EN 1537 (exécution des tirants d'ancrage) ; NF EN 1997-1 (Eurocode 7) ; NF P 94-262 (fondations profondes, France) ; FHWA NHI-05-039 (micropieux, États-Unis)."),
 histoire=[
  ("1934-1935", "Au barrage des Cheurfas, en Algérie, André Coyne ancre l'ouvrage dans le calcaire avec 37 câbles tendus à 1 100 tonnes : l'une des premières grandes applications des ancrages précontraints."),
  ("Années 1950", "En Italie, l'ingénieur Fernando Lizzi et l'entreprise Fondedile mettent au point les « pali radice » (pieux racines), ancêtres des micropieux, pour reprendre des bâtiments anciens à Naples."),
  ("1952", "Première application des pieux racines hors d'Italie, en Allemagne."),
  ("2021", "Ouverture de la galerie Richard Rogers, au Château La Coste, tenue par des tirants et des micropieux jusqu'à 20 m environ.")],
 sources=[
  ("« Prestressed Concrete Dams, 1934-1964 », PCI Journal, février 1965.", "https://www.pci.org/PCI_Docs/Publications/PCI%20Journal/1965/February-1965/Prestressed%20Concrete%20Dams%201934-1964.pdf"),
  ("Article « Fernando Lizzi », Wikipédia en anglais" + _WK, "https://en.wikipedia.org/wiki/Fernando_Lizzi"),
  ("T. Abrahams, « Richard Rogers' Final Project », Architectural Record, 24 février 2021 (micropieux jusqu'à 65 pieds).", _AR),
  ("NF EN 14199, <i>Exécution des travaux géotechniques spéciaux : micropieux</i>.", None)],
 liens=[("27 mètres dans le vide : la galerie Richard Rogers", _GAL), ("Le porte-à-faux", "/concepts/porte-a-faux/"), ("Les fondations d'un pont et l'affouillement", "/concepts/affouillement-et-fondations/"), ("La corrosion et les revêtements", "/concepts/corrosion-et-revetements/")],
 svg=svg_tirant(dict(label="Deux massifs sur micropieux : à gauche l'ouvrage tire vers le haut et le terrain retient, à droite il appuie et le terrain porte", tire="ça tire", pousse="ça appuie", mou="terrain mou", rocher="bon terrain"))),
]

_BY = {c['slug']: c for c in CONCEPTS}
CONCEPTS_EN += [
dict(_BY["bras-de-levier-et-moment"],
 titre="Lever arm and moment",
 sous="Why does distance matter as much as force?",
 chapo="A small force placed far away can do as much as a large force placed close. The moment measures that effect: it is the force multiplied by its distance from the support.",
 definition=[
  "The <b>lever arm</b> is the distance between a support (or an axis) and the line of action of a force, measured at right angles to that force. The <b>moment</b> is the product of the two: <b>M = F × d</b>. It is measured in newton-metres (N·m) or, in construction, in kilonewton-metres (kN·m).",
  "An object stays still when the moments trying to turn it one way equal those trying to turn it the other way. This balance rule is used everywhere: scales, cranes, spanners, beams."],
 image="Try closing a door by pushing right next to the hinges, then at the edge. It is the same door, but at the edge you need far less force: the lever arm is working for you.",
 exemples=[
  ("The Richard Rogers Drawing Gallery, in Provence", "This gallery reaches 27 m out over a slope. One kilo placed at the tip loads the support as much as 27 kg placed 1 m from the pivot. At the back, tie rods stop the whole thing from tipping."),
  ("The spanner and the bolt", "To tighten a bolt to 300 N·m, you need 1,000 N at the end of a 30 cm spanner, but 300 N at the end of a one-metre spanner."),
  ("The mobile crane", "A crane lifts a lot close to its base and very little at the end of its boom. Its load chart gives the weight allowed at each distance.")],
 terrain=[
  "In lifting, always check weight and reach together: a load that is fine at 5 m can tip the machine at 12 m.",
  "In steelwork and piping, look for where the moment is largest: that is where the strongest section or the best connection goes.",
  "When tightening, check the torque with a torque wrench instead of lengthening the spanner with a tube."],
 choix=dict(mode="dim", titre="Sizing and selection",
  intro="Checking for overturning means comparing two moments about the same axis: the one that tips and the one that holds.",
  criteres=[
   "<b>The tipping axis:</b> the edge of support the object would turn about (pivot, outrigger, wheel).",
   "<b>The forces that tip:</b> lifted load, wind, momentum, each with its distance from the axis.",
   "<b>The forces that hold:</b> self-weight, counterweight, anchorage, each with its distance.",
   "<b>The margin:</b> the holding moment must clearly exceed the tipping moment; the standard or the manufacturer sets by how much."],
  calcul=dict(titre="Example: will the crane tip over?", etapes=[
   "Data (illustrative values): machine and counterweight of 12 t, centre of gravity 2.5 m behind the tipping axis; load of 2 t, hook and slings included, 10 m in front.",
   "Holding moment: 12 × 2.5 = 30 t·m, or about 294 kN·m.",
   "Tipping moment: 2 × 10 = 20 t·m, or about 196 kN·m. The ratio is 30 / 20 = 1.5.",
   "With the same load at 15 m: 2 × 15 = 30 t·m. The ratio falls to 1: the crane is on the point of tipping.",
   "Reading: the load has not changed, only the distance has. On site, follow the manufacturer's load chart, which also allows for wind, movement and boom strength."]),
  normes="ISO 4305 (stability of mobile cranes); EN 13000 (mobile cranes); EN 1990 (Eurocode: static equilibrium of a structure)."),
 histoire=[
  ("3rd century BC", "Archimedes proves the law of the lever in <i>On the Equilibrium of Planes</i>: two weights balance at distances inversely proportional to their size."),
  ("1638", "Galileo applies the lever to the strength of a beam fixed in a wall, in his <i>Two New Sciences</i>."),
  ("1687", "Pierre Varignon publishes the theorem named after him: the moment of the resultant of several concurrent forces equals the sum of their moments.")],
 sources=[
  ("\"On the Equilibrium of Planes\", Wikipedia" + _WE, "https://en.wikipedia.org/wiki/On_the_Equilibrium_of_Planes"),
  ("Galileo, <i>Dialogues Concerning Two New Sciences</i>, 1638, second day, translated by H. Crew and A. de Salvio.", _GA),
  ("\"Varignon's theorem (mechanics)\", Wikipedia" + _WE, "https://en.wikipedia.org/wiki/Varignon%27s_theorem_(mechanics)"),
  ("T. Abrahams, \"Richard Rogers' Final Project\", Architectural Record, 24 February 2021 (the see-saw image).", _AR)],
 liens=[("27 metres into thin air: the Richard Rogers Drawing Gallery", _GAL), ("The cantilever", "/concepts/porte-a-faux/"), ("Stress and yield strength", "/concepts/contrainte-et-limite-elastique/")],
 svg=svg_levier(dict(label="A lever on a pivot: a force F at distance d on one side, a force R at distance a on the other", eq="F × d = R × a"))),

dict(_BY["porte-a-faux"],
 titre="The cantilever",
 sous="How do you reach into thin air with support on one side only?",
 chapo="A balcony, an aircraft wing, a diving board: one side held, the other in thin air. A cantilever frees the space below, but every extra metre costs far more than the one before.",
 definition=[
  "A structure is a <b>cantilever</b> when it reaches past its last support and ends in thin air. All its weight is taken on the same side: the support has to carry it and also stop it from turning.",
  "The effort is largest at the support and zero at the tip. For a uniform beam under a distributed load q, the moment at the support is <b>M = q × L² / 2</b> and the deflection at the tip <b>f = q × L⁴ / (8 × E × I)</b>. Doubling the length therefore multiplies the moment by 4 and the deflection by 16."],
 image="Hold a book at arm's length. Close to your body it weighs almost nothing; at full stretch it is the shoulder that suffers, not the hand. The shoulder is the support of the cantilever.",
 exemples=[
  ("The Richard Rogers Drawing Gallery, in Provence", "A 27 m steel truss cantilever resting on four points: two pivots at the front, two sets of tie rods at the back."),
  ("The balcony of a building", "The slab projects from the façade. The main bars are at the top, because the top is in tension: placing them at the bottom is a serious mistake."),
  ("The Forth Bridge, in Scotland", "Completed in 1890, this steel railway bridge has 521 m spans carried by huge cantilever arms.")],
 terrain=[
  "Plan the anchorage together with the beam: a cantilever stands because of what happens behind the support.",
  "During erection, keep the props or follow a precise lifting order: a half-built cantilever does not yet have its final balance.",
  "On an occupied structure, check deflection at the tip and vibration under footsteps, not only strength."],
 choix=dict(mode="dim", titre="Sizing and selection",
  intro="Three checks: strength at the support, deflection at the tip and anchorage at the back. For a long cantilever, deflection or vibration often governs before strength.",
  criteres=[
   "<b>The length L:</b> it counts squared for the moment and to the power of 4 for the deflection.",
   "<b>The depth of the section:</b> the most effective way to gain stiffness; it can be reduced towards the tip, where the effort is small.",
   "<b>The type of structure:</b> a solid beam for a few metres, a truss for long reaches, lighter for the same stiffness.",
   "<b>The back:</b> a counterweight, a back span or tie rods must resist the uplift."],
  calcul=dict(titre="Example: an IPE 200 cantilever, at 3 m then at 6 m", etapes=[
   "Data (illustrative values): distributed load q = 5 kN/m, self-weight included; IPE 200 in S235 steel: W = 194 cm³, I = 1,943 cm⁴, E = 210,000 MPa.",
   "At L = 3 m, moment at the support: M = 5 × 3² / 2 = 22.5 kN·m. Stress: σ = M / W = 22,500,000 / 194,000 ≈ 116 MPa, below the 235 MPa limit.",
   "Deflection at the tip: f = 5 × 3,000⁴ / (8 × 210,000 × 19,430,000) ≈ 12 mm, or about L / 240.",
   "At L = 6 m: M = 5 × 6² / 2 = 90 kN·m, so σ ≈ 464 MPa: the section no longer works. The theoretical deflection rises to about 198 mm, 16 times more.",
   "Reading: twice as long does not call for twice the steel, but for a different structure. A real calculation adds safety factors, lateral torsional buckling and the connection."]),
  normes="EN 1990 and EN 1991-1-1 (basis of design and loads); EN 1993-1-1 (steel); EN 1992-1-1 (reinforced concrete); ISO 10137 (vibration of buildings and walkways)."),
 histoire=[
  ("1638", "Galileo studies a beam fixed in a wall and shows that the moment of its own weight grows with the square of its length."),
  ("1866-1867", "German engineer Heinrich Gerber patents a hinged girder, then builds the Hassfurt bridge over the Main: one of the first modern cantilever bridges."),
  ("1890", "The Forth Bridge, in Scotland, is completed, with 521 m spans. Its engineers had explained it with a famous photograph: two seated men, arms stretched out, carry a third."),
  ("2021", "The Richard Rogers Drawing Gallery opens at Château La Coste: 27 m into thin air.")],
 sources=[
  ("Galileo, <i>Dialogues Concerning Two New Sciences</i>, 1638, second day, translated by H. Crew and A. de Salvio.", _GA),
  ("\"Cantilever bridge\", Wikipedia" + _WE, "https://en.wikipedia.org/wiki/Cantilever_bridge"),
  ("T. Abrahams, \"Richard Rogers' Final Project\", Architectural Record, 24 February 2021.", _AR),
  ("Cantilever formulas: standard strength of materials; Core & Nexus calculation.", None)],
 liens=[("27 metres into thin air: the Richard Rogers Drawing Gallery", _GAL), ("Lever arm and moment", "/concepts/bras-de-levier-et-moment/"), ("Tie rods and micropiles", "/concepts/tirants-et-micropieux/"), ("Dimensioned drawings: formwork and reinforcement", "/genie-civil/plans-cotes/")],
 svg=svg_porte(dict(label="A beam fixed in a wall and loaded along its whole length: it drops at the tip, and the moment is largest against the wall", charge="distributed load q", fleche="deflection", moment="moment, largest at the support"))),

dict(_BY["tirants-et-micropieux"],
 titre="Tie rods and micropiles",
 sous="How do you tie a structure to the ground?",
 chapo="A foundation does not only carry: sometimes it has to hold back. A tie rod works in tension; a micropile reaches good ground through a small-diameter hole. Together they tie a structure to the ground.",
 definition=[
  "A <b>tie rod</b> is a steel bar or cable that works in <b>tension</b>: it pulls, it does not push. A ground anchor is bonded into the ground with cement grout; it can be tensioned in advance to limit movement.",
  "A <b>micropile</b> is a small-diameter pile (less than 300 mm when drilled), made of a steel reinforcement bonded with grout. It holds mainly by <b>friction</b> along its shaft, so it can carry in compression or hold in tension. A small drilling rig is enough, which makes it useful where access is difficult."],
 image="A wall plug: the screw does not hold by its tip but by friction along the whole length of the plug. A micropile is a wall plug several metres long.",
 exemples=[
  ("The Richard Rogers Drawing Gallery, in Provence", "At the back, two sets of four steel rods stop the gallery from tipping. The forces go down into micropiles reaching 65 ft, about 20 m."),
  ("Underpinning an old building", "When the ground gives way under an old wall, micropiles are drilled through the existing foundation, without demolition."),
  ("The retaining wall", "At the edge of a deep excavation, anchors fixed in the ground behind the wall avoid props in the middle of the site.")],
 terrain=[
  "Start with a ground investigation: the friction available varies widely between soft clay and rock.",
  "Pull-out or load tests are carried out on site, before or during the works, to check the real capacity.",
  "The steel is protected against corrosion: grout cover, sheath or extra thickness. That is what sets the life of an anchor."],
 choix=dict(mode="dim", titre="Sizing and selection",
  intro="An anchor can fail in three ways: the steel breaks, the bond slips, or the block of ground lifts as a whole. All three are checked.",
  criteres=[
   "<b>The force:</b> tension, compression or both depending on the load case (wind, crowd, earthquake).",
   "<b>The ground:</b> friction between grout and soil, depth of good ground, presence of water.",
   "<b>The steel:</b> section of the bar or tube, and metal lost to corrosion over the life of the structure.",
   "<b>The group:</b> micropiles set too close together lift the same block of ground and help each other less."],
  calcul=dict(titre="Example: a micropile holding back 300 kN", etapes=[
   "Data (illustrative values): service tension F = 300 kN, drilled diameter D = 200 mm, friction between grout and weathered rock qs = 200 kPa, overall safety factor of 2 on the bond.",
   "Resistance to reach: 2 × 300 = 600 kN.",
   "Bonded length: L = 600 / (π × 0.20 × 200) ≈ 4.8 m, so 5 m in good ground. The soft layer above does not count.",
   "Steel: with a 500 MPa yield strength used at 60%, 300,000 / 300 = 1,000 mm² is needed, i.e. a 40 mm bar (1,257 mm²). The surplus is a reserve against corrosion.",
   "Reading: the weight of the block of ground engaged and the stretch of the bar remain to be checked. On a real project, the ground investigation and the tests set qs."]),
  normes="EN 14199 (execution of micropiles); EN 1537 (execution of ground anchors); EN 1997-1 (Eurocode 7); NF P 94-262 (deep foundations, France); FHWA NHI-05-039 (micropiles, United States)."),
 histoire=[
  ("1934-1935", "At the Cheurfas dam, in Algeria, André Coyne anchors the structure into limestone with 37 cables tensioned to 1,100 tons: one of the first major uses of prestressed anchors."),
  ("1950s", "In Italy, engineer Fernando Lizzi and the company Fondedile develop the \"pali radice\" (root piles), ancestors of micropiles, to underpin old buildings in Naples."),
  ("1952", "First use of root piles outside Italy, in Germany."),
  ("2021", "The Richard Rogers Drawing Gallery opens at Château La Coste, held by tie rods and micropiles down to about 20 m.")],
 sources=[
  ("\"Prestressed Concrete Dams, 1934-1964\", PCI Journal, February 1965.", "https://www.pci.org/PCI_Docs/Publications/PCI%20Journal/1965/February-1965/Prestressed%20Concrete%20Dams%201934-1964.pdf"),
  ("\"Fernando Lizzi\", Wikipedia" + _WE, "https://en.wikipedia.org/wiki/Fernando_Lizzi"),
  ("T. Abrahams, \"Richard Rogers' Final Project\", Architectural Record, 24 February 2021 (micropiles up to 65 ft).", _AR),
  ("EN 14199, <i>Execution of special geotechnical works: micropiles</i>.", None)],
 liens=[("27 metres into thin air: the Richard Rogers Drawing Gallery", _GAL), ("The cantilever", "/concepts/porte-a-faux/"), ("Bridge foundations and scour", "/concepts/affouillement-et-fondations/"), ("Corrosion and coatings", "/concepts/corrosion-et-revetements/")],
 svg=svg_tirant(dict(label="Two blocks on micropiles: on the left the structure pulls up and the ground holds, on the right it presses down and the ground carries", tire="pulls up", pousse="presses", mou="soft ground", rocher="good ground"))),
]
