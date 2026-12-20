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
