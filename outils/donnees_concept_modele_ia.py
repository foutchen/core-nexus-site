# -*- coding: utf-8 -*-
"""Fiche « Comment choisir un modèle d'IA » (pôle 4), demandée par Thierry le 13/12/2026.
Elle a des parties en plus des autres fiches : lexique, arbre de décision, familles de modèles illustrées.
Rien d'inventé : chaque repère historique vient d'une référence listée dans « sources »."""
from donnees_concepts import S, AH

def mini(label, body):
    return f'<svg viewBox="0 0 220 150" role="img" aria-label="{label}">{AH}{body}</svg>'

LEXIQUE = [
 ("Modèle", "Le programme que l'on « entraîne » : une formule à très nombreux réglages, ajustés automatiquement à partir d'exemples.", "Comme une recette que l'on corrige essai après essai, jusqu'à ce que le plat soit bon."),
 ("Entraînement", "La phase où le modèle ajuste ses réglages en comparant ses réponses aux bonnes réponses. Elle se fait une fois, puis de temps en temps.", "Comme l'apprentissage d'un jeune technicien, avant qu'il ne travaille seul."),
 ("Données étiquetées", "Des exemples dont on connaît la bonne réponse : telle courbe de vibration a été suivie d'une casse de roulement, telle autre non.", "Comme des fiches d'exercices avec le corrigé au dos."),
 ("Apprentissage supervisé", "Le modèle apprend à partir de données étiquetées, puis prédit la réponse sur des cas nouveaux.", "L'élève qui s'entraîne avec le corrigé, puis passe l'examen."),
 ("Apprentissage non supervisé", "Sans bonnes réponses connues, le modèle cherche des groupes ou repère ce qui sort de l'ordinaire.", "Un opérateur expérimenté qui, sans manuel, entend qu'une machine « ne sonne pas comme d'habitude »."),
 ("Apprentissage par renforcement", "Le modèle agit, reçoit une note (récompense ou pénalité) et améliore peu à peu sa façon d'agir, par essais.", "Apprendre à faire du vélo : personne ne donne la formule, on corrige à chaque chute."),
 ("Réseau de neurones", "Un modèle fait de couches de petits calculs reliés entre eux, capable d'apprendre des formes très complexes.", "Une chaîne de contrôleurs : chacun regarde un détail et passe son avis au suivant."),
 ("Réseau convolutif (CNN)", "Un réseau de neurones spécialisé pour les images : il repère d'abord des traits, puis des formes, puis des objets.", "Un inspecteur qui balaie une photo avec une loupe, morceau par morceau."),
 ("Grand modèle de langage (LLM)", "Un très grand réseau de neurones entraîné sur d'énormes quantités de textes ; il lit et rédige du texte.", "Un collègue qui a lu des bibliothèques entières, mais qui peut se tromper avec aplomb : on vérifie ses sources."),
 ("Jeu de test", "Des exemples mis de côté, jamais montrés pendant l'entraînement, pour mesurer honnêtement la précision.", "L'examen final, avec des questions que l'élève n'a jamais vues."),
 ("Surapprentissage", "Le modèle a appris par cœur ses exemples et se trompe sur les cas nouveaux.", "L'élève qui récite le corrigé sans avoir compris."),
 ("Explicabilité", "La capacité à dire pourquoi le modèle a donné sa réponse. Un arbre de décision s'explique facilement, un grand réseau de neurones beaucoup moins.", "Un expert qui justifie son avis, face à un devin qui ne dit rien."),
 ("Sur place ou dans le cloud", "Le modèle peut tourner sur un ordinateur du site (réponse rapide, données qui restent sur place) ou chez un hébergeur (plus de puissance, mais il faut une connexion et sortir les données).", "Avoir l'outil dans sa caisse, ou devoir aller le chercher au magasin central."),
]

ARBRE = ('<svg viewBox="0 0 960 600" role="img" aria-label="Arbre de décision : partir du problème et des données pour choisir la famille de modèle d\'IA">' + AH +
 '<rect x="330" y="14" width="300" height="56" rx="14" class="fi"/><text x="350" y="40" class="lb s w">Quel est le problème ?</text><text x="350" y="60" class="sk w2">la question précise à résoudre</text>'
 '<path class="ln" d="M480 70V100"/>'
 '<rect x="300" y="100" width="360" height="56" rx="14" class="bx"/><text x="318" y="124" class="lb s">Une règle ou un calcul suffit-il ?</text><text x="318" y="146" class="sk">ex. « si P &gt; 12 bar, alarme »</text>'
 '<path class="ln" d="M660 128H760" marker-end="url(#ah)"/><text x="690" y="120" class="sk c">oui</text>'
 '<rect x="766" y="100" width="180" height="56" rx="14" class="ok"/><text x="782" y="124" class="lb s">Pas d\'IA</text><text x="782" y="146" class="sk">règle, calcul</text>'
 '<path class="ln" d="M480 156V190" marker-end="url(#ah)"/><text x="490" y="180" class="sk c">non</text>'
 '<rect x="250" y="194" width="460" height="56" rx="14" class="bx"/><text x="268" y="218" class="lb s">Que doit faire le modèle ?</text><text x="268" y="240" class="sk">prévoir, repérer l\'inhabituel, ou agir lui-même</text>'
 # three branches
 '<path class="ln" d="M330 250V290H150V320" marker-end="url(#ah)"/><path class="ln" d="M480 250V320" marker-end="url(#ah)"/><path class="ln" d="M630 250V290H810V320" marker-end="url(#ah)"/>'
 '<text x="160" y="284" class="sk c">prévoir ou reconnaître</text><text x="490" y="306" class="sk c">repérer l\'inhabituel</text><text x="660" y="284" class="sk c">agir et s\'améliorer</text>'
 '<rect x="40" y="326" width="220" height="56" rx="14" class="bx"/><text x="56" y="350" class="lb s">Bonnes réponses</text><text x="56" y="372" class="lb s">connues ?</text>'
 '<rect x="380" y="326" width="200" height="72" rx="14" class="ok"/><text x="394" y="350" class="lb s">Non supervisé</text><text x="394" y="370" class="sk">détection</text><text x="394" y="390" class="sk">d\'anomalies</text>'
 '<rect x="700" y="326" width="220" height="72" rx="14" class="ok"/><text x="716" y="350" class="lb s">Renforcement</text><text x="716" y="370" class="sk">d\'abord en simulation,</text><text x="716" y="390" class="sk">jamais seul sur l\'usine</text>'
 '<path class="ln" d="M150 382V412" marker-end="url(#ah)"/><text x="160" y="406" class="sk c">oui : quel type de données ?</text>'
 '<path class="ln" d="M260 354H372" marker-end="url(#ah)"/><text x="276" y="346" class="sk c">non</text>'
 '<path class="ln" d="M150 418V440M40 440H880M60 440V470M330 440V470M620 440V470" />'
 '<path class="ln" d="M60 466V472M330 466V472M620 466V472" marker-end="url(#ah)"/>'
 '<rect x="10" y="476" width="250" height="96" rx="14" class="ok"/><text x="24" y="500" class="lb s">Mesures en tableau</text><text x="24" y="522" class="sk">(capteurs, historiques)</text><text x="24" y="544" class="sk c">arbres de décision,</text><text x="24" y="564" class="sk c">gradient boosting</text>'
 '<rect x="280" y="476" width="230" height="96" rx="14" class="ok"/><text x="294" y="500" class="lb s">Images, vidéos</text><text x="294" y="522" class="sk">(photos, drones)</text><text x="294" y="544" class="sk c">réseau de neurones</text><text x="294" y="564" class="sk c">convolutif (CNN)</text>'
 '<rect x="530" y="476" width="230" height="96" rx="14" class="ok"/><text x="544" y="500" class="lb s">Textes, dialogue</text><text x="544" y="522" class="sk">(procédures, rapports)</text><text x="544" y="544" class="sk c">grand modèle de</text><text x="544" y="564" class="sk c">langage (LLM)</text>'
 '<rect x="780" y="476" width="170" height="96" rx="14" class="bx"/><text x="794" y="500" class="lb s">Toujours :</text><text x="794" y="522" class="sk">le plus simple</text><text x="794" y="544" class="sk">qui atteint la</text><text x="794" y="564" class="sk">précision voulue</text>'
 '</svg>')

FAMILLES = [
 dict(nom="Apprentissage supervisé « classique »", modeles="Arbres de décision, forêts aléatoires, gradient boosting",
  quand="Vous avez des mesures en tableau (vibrations, températures, pressions) et l'historique des bonnes réponses (pannes passées).",
  terrain="Prévoir la panne d'une pompe : à partir de ses vibrations et de sa température, le modèle donne un risque de casse de roulement dans les semaines qui viennent.",
  atout="Rapide, peu gourmand, assez facile à expliquer. C'est souvent le meilleur premier choix sur des données de capteurs.",
  svg=mini("Un arbre de décision : vibration élevée ? température élevée ? risque de panne", '<rect x="70" y="6" width="80" height="26" rx="8" class="bx"/><text x="80" y="24" class="sk sm">vibration ?</text><path class="ln" d="M90 32L50 62M130 32L170 62"/><rect x="10" y="62" width="80" height="26" rx="8" class="bx"/><text x="22" y="80" class="sk sm">normal</text><rect x="130" y="62" width="84" height="26" rx="8" class="bx"/><text x="136" y="80" class="sk sm">température ?</text><path class="ln" d="M150 88L120 118M194 88L200 118"/><rect x="80" y="118" width="70" height="26" rx="8" class="bx"/><text x="88" y="136" class="sk sm">surveiller</text><rect x="160" y="118" width="58" height="26" rx="8" class="fi"/><text x="166" y="136" class="sk sm w2">panne</text>')),
 dict(nom="Apprentissage non supervisé et détection d'anomalies", modeles="Regroupement (clustering), forêts d'isolement, autoencodeurs",
  quand="Vous n'avez pas d'historique de pannes, mais beaucoup de données de fonctionnement normal.",
  terrain="Détecter une anomalie de pression sur un compresseur : le modèle apprend à quoi ressemble le fonctionnement normal et signale ce qui s'en écarte, même une panne jamais vue.",
  atout="Pas besoin d'étiqueter les données. Mais il dit « c'est inhabituel », pas « c'est telle panne » : un expert doit interpréter.",
  svg=mini("Un nuage de points normaux et un point isolé, signalé comme anomalie", '<path class="ln" d="M14 136H210M14 136V10"/><circle cx="60" cy="96" r="4" class="fi"/><circle cx="72" cy="88" r="4" class="fi"/><circle cx="66" cy="104" r="4" class="fi"/><circle cx="80" cy="98" r="4" class="fi"/><circle cx="90" cy="86" r="4" class="fi"/><circle cx="76" cy="80" r="4" class="fi"/><circle cx="86" cy="108" r="4" class="fi"/><circle cx="96" cy="96" r="4" class="fi"/><ellipse cx="78" cy="94" rx="36" ry="24" class="ln dash"/><circle cx="172" cy="34" r="6" class="ln"/><circle cx="172" cy="34" r="13" class="lc"/><text x="120" y="64" class="sk sm c">anomalie</text>')),
 dict(nom="Réseaux de neurones convolutifs (CNN)", modeles="Réseaux convolutifs pour la classification et la détection d'objets",
  quand="Vos données sont des images ou des vidéos.",
  terrain="Inspecter la corrosion par photo : les images prises par drone sur une torche ou une structure offshore sont triées, et les zones suspectes sont encadrées pour l'inspecteur.",
  atout="Très performants sur les images. Il faut des milliers de photos annotées, et un humain confirme ce qui est signalé.",
  svg=mini("Une photo de structure balayée par une petite fenêtre qui repère une zone de corrosion", '<rect x="10" y="10" width="200" height="130" rx="6" class="bx"/><path class="ln" d="M30 120L80 40L130 120M55 80H105M80 40V120"/><rect x="118" y="78" width="40" height="40" class="lc thick"/><circle cx="134" cy="96" r="5" class="fi"/><circle cx="144" cy="104" r="3" class="fi"/><path class="ln dash" d="M10 52H210M10 94H210M60 10V140M110 10V140M160 10V140"/><text x="128" y="30" class="sk sm c">corrosion ?</text>')),
 dict(nom="Grands modèles de langage (LLM)", modeles="Assistants conversationnels, souvent reliés aux documents de l'entreprise",
  quand="Vos données sont des textes : procédures, spécifications, rapports, courriels.",
  terrain="Un assistant qui lit les procédures : l'opérateur demande comment isoler une pompe, l'assistant répond en citant la procédure et sa page, pour que l'on vérifie.",
  atout="Comprend les questions en langage courant. Mais il peut inventer : on exige qu'il cite ses sources, et l'humain vérifie.",
  svg=mini("Un document de procédure et une bulle de réponse qui cite la page", '<path class="ln" d="M14 12H90L110 32V140H14Z"/><path class="ln" d="M90 12V32H110"/><path class="ln dash" d="M28 50H96M28 66H96M28 82H96M28 98H80M28 114H90"/><path d="M124 40H210V100H160L140 120V100H124Z" class="bx"/><text x="132" y="64" class="sk sm">réponse +</text><text x="132" y="86" class="sk sm c">« voir p. 12 »</text>')),
 dict(nom="Apprentissage par renforcement", modeles="Agents qui apprennent par essais, avec une récompense",
  quand="Le système doit agir en continu et s'améliorer : piloter, régler, planifier.",
  terrain="Régler une vanne : le modèle s'entraîne d'abord sur un simulateur du procédé, où il peut se tromper sans danger. Sur une vraie installation, les régulations classiques (PID) restent la règle ; le renforcement reste surtout un sujet d'essais encadrés.",
  atout="Peut trouver des stratégies efficaces. Mais il apprend en se trompant : jamais d'essais libres sur une installation réelle.",
  svg=mini("Une boucle : l'agent agit sur une vanne, observe le résultat et reçoit une récompense", '<rect x="12" y="50" width="70" height="44" rx="10" class="fi"/><text x="24" y="78" class="sk sm w2">agent</text><path class="ln" d="M130 58v28l40-28v28z"/><path class="lc" d="M82 62C100 30 140 30 150 50" marker-end="url(#ah)"/><path class="lc" d="M150 96C140 124 100 124 82 86" marker-end="url(#ah)"/><text x="96" y="24" class="sk sm">action</text><text x="70" y="142" class="sk sm c">résultat + note</text>')),
]

FIL_ROUGE = [
 ("1. Le besoin", "Les pompes de transfert de brut s'arrêtent sans prévenir, surtout à cause des roulements. Question précise : « tel roulement va-t-il casser dans les 4 prochaines semaines ? »"),
 ("2. Les données", "Deux ans de mesures de vibration et de température, et le registre de maintenance qui note chaque casse de roulement. Ce sont des données étiquetées : on sait quand il y a eu panne."),
 ("3. Le type de solution", "Mesures en tableau et bonnes réponses connues : apprentissage supervisé. On commence par le plus simple, un modèle de type gradient boosting, avant d'essayer un réseau de neurones."),
 ("4. Les critères", "Précision : détecter au moins la plupart des casses, sans fausses alertes en série. Temps de réponse : une fois par jour suffit. Calcul sur place, pour garder les données sur le site. Coût : une licence et quelques jours d'ingénieur. Explicabilité : le modèle doit montrer quelles mesures l'ont alerté."),
 ("5. Le pilote", "Trois mois sur une seule pompe. Indicateur : le nombre d'arrêts imprévus évités, comparé à l'année précédente, et le nombre de fausses alertes."),
 ("6. Le passage à l'échelle", "Si le pilote est bon, on étend aux autres pompes, pas à pas. Le modèle propose ; le responsable maintenance valide chaque intervention. On le réentraîne quand les machines ou les conditions changent."),
]

def extra_html(E):
    lex = "".join(f'<li><b>{E(t)}</b><p>{E(x)}</p><p class="an"><span>Image :</span> {E(a)}</p></li>' for t, x, a in LEXIQUE)
    fam = "".join(f'<article class="fam"><div class="fs">{f["svg"]}</div><div><h3>{E(f["nom"])}</h3><p class="mod">{E(f["modeles"])}</p>'
                  f'<p><b>Quand :</b> {E(f["quand"])}</p><p><b>Sur le terrain :</b> {E(f["terrain"])}</p><p><b>À savoir :</b> {E(f["atout"])}</p></div></article>' for f in FAMILLES)
    return (f'<section class="blk p" id="lexique"><div class="wrap"><h2>Les mots, expliqués simplement</h2><p class="intro">Treize mots reviennent sans cesse quand on parle de modèles d\'IA. Chacun avec une image pour s\'en souvenir.</p><ul class="lex">{lex}</ul></div></section>'
            f'<section class="blk" id="arbre"><div class="wrap"><h2>L\'arbre de décision : quel modèle pour quel problème ?</h2><p class="intro">On part toujours du problème et des données, jamais de l\'outil à la mode. Suivez les flèches.</p><div class="tree">{ARBRE}</div></div></section>'
            f'<section class="blk p" id="familles"><div class="wrap"><h2>Les cinq grandes familles, avec un exemple de terrain</h2><div class="fams">{fam}</div></div></section>')

CONCEPT = dict(
 slug="choisir-un-modele-d-ia", pole=4,
 titre="Comment choisir un modèle d'IA",
 sous="Ouvrir la « boîte noire » : partir du problème et des données",
 chapo="Il n'y a pas « une » IA, mais plusieurs familles de modèles, chacune faite pour un type de problème et de données. On choisit toujours le modèle le plus simple qui atteint la précision voulue, et on ne monte en complexité que si c'est nécessaire.",
 definition=[
  "Un <b>modèle d'IA</b> est un programme qui apprend à partir d'exemples. Choisir un modèle, c'est d'abord répondre à deux questions : <b>que doit-il faire ?</b> (prévoir, reconnaître, repérer l'inhabituel, rédiger, agir) et <b>quelles données a-t-on ?</b> (des mesures en tableau, des images, des textes ; avec ou sans les bonnes réponses).",
  "La réponse mène à une <b>famille de modèles</b> : apprentissage supervisé, non supervisé, réseaux de neurones pour les images, grands modèles de langage pour les textes, apprentissage par renforcement pour agir. Ensuite seulement viennent les critères pratiques : précision, temps de réponse, explication de la réponse, calcul sur place ou dans le cloud, sécurité, coût."],
 image="On ne choisit pas une clé avant d'avoir vu l'écrou. En IA, c'est pareil : le problème et les données décident de l'outil, pas l'inverse.",
 exemples=[],
 terrain=[
  "La plupart des projets d'IA industriels qui réussissent commencent petit : un équipement, une question, un indicateur.",
  "Sur des données de capteurs, des modèles « classiques » (arbres de décision, gradient boosting) font souvent aussi bien qu'un réseau de neurones, pour bien moins cher, et s'expliquent mieux.",
  "Les grands modèles de langage servent surtout à lire et rédiger des documents ; on ne les utilise pas pour piloter une installation.",
  "Dans tous les cas, un ingénieur reste responsable de la décision : le modèle propose, l'humain valide."],
 extra=extra_html,
 choix=dict(mode="methode", titre="La démarche en six étapes, sur un exemple fil rouge",
  intro="Voici la démarche complète, appliquée pas à pas à un cas réel de terrain : prévoir la casse des roulements des pompes de transfert de brut.",
  etapes=FIL_ROUGE,
  calcul=None,
  normes="Règlement européen sur l'IA (règlement (UE) 2024/1689) ; ISO/IEC 42001:2023 (système de management de l'IA) ; ISO/IEC 22989 (concepts et vocabulaire de l'IA)."),
 histoire=[
  ("1959", "Arthur Samuel, chez IBM, publie ses travaux sur un programme de jeu de dames qui s'améliore en jouant : il parle d'« apprentissage automatique » (<i>machine learning</i>)."),
  ("1984", "Leo Breiman et ses collègues publient la méthode CART des arbres de décision, qui reste à la base de nombreux modèles sur des données en tableau."),
  ("1986", "David Rumelhart, Geoffrey Hinton et Ronald Williams popularisent la rétropropagation, la méthode qui permet d'entraîner les réseaux de neurones à plusieurs couches."),
  ("1998", "Yann LeCun et ses collègues décrivent le réseau convolutif LeNet-5, qui lit les chiffres écrits à la main. La même année, Richard Sutton et Andrew Barto publient le manuel de référence de l'apprentissage par renforcement."),
  ("2001", "Leo Breiman publie les forêts aléatoires ; Jerome Friedman publie le gradient boosting. En 2016, la bibliothèque XGBoost rend le gradient boosting très populaire."),
  ("2008", "Fei Tony Liu, Kai Ming Ting et Zhi-Hua Zhou proposent la forêt d'isolement, très utilisée pour détecter les anomalies."),
  ("2012-2017", "Le réseau convolutif AlexNet domine la reconnaissance d'images (2012) ; l'architecture Transformer (2017) ouvre la voie aux grands modèles de langage."),
  ("2016", "AlphaGo, de DeepMind, qui combine réseaux de neurones et apprentissage par renforcement, bat le joueur de go Lee Sedol.")],
 sources=[
  ("A. L. Samuel, « Some Studies in Machine Learning Using the Game of Checkers », <i>IBM Journal of Research and Development</i>, 1959.", None),
  ("L. Breiman, J. Friedman, R. Olshen, C. Stone, <i>Classification and Regression Trees</i>, Wadsworth, 1984.", None),
  ("D. Rumelhart, G. Hinton, R. Williams, « Learning representations by back-propagating errors », <i>Nature</i>, 1986.", None),
  ("Y. LeCun, L. Bottou, Y. Bengio, P. Haffner, « Gradient-Based Learning Applied to Document Recognition », <i>Proceedings of the IEEE</i>, 1998.", None),
  ("R. Sutton et A. Barto, <i>Reinforcement Learning: An Introduction</i>, MIT Press, 1998.", None),
  ("L. Breiman, « Random Forests », <i>Machine Learning</i>, 2001 ; J. Friedman, « Greedy Function Approximation: A Gradient Boosting Machine », <i>Annals of Statistics</i>, 2001.", None),
  ("T. Chen et C. Guestrin, « XGBoost: A Scalable Tree Boosting System », KDD, 2016.", None),
  ("F. T. Liu, K. M. Ting, Z.-H. Zhou, « Isolation Forest », IEEE ICDM, 2008.", None),
  ("D. Silver et al., « Mastering the game of Go with deep neural networks and tree search », <i>Nature</i>, 2016.", None),
  ("A. Vaswani et al., « Attention Is All You Need », NeurIPS, 2017.", None)],
 liens=[("L'intelligence artificielle, c'est quoi ?", "/concepts/intelligence-artificielle/"), ("L'agent IA", "/concepts/agent-ia/"), ("Des milliers d'agents IA arrivent dans les compagnies pétrolières", "/actu/agents-ia-petrole/"), ("Agents IA : la méthode de mise en œuvre en 6 étapes", "/actu/agents-ia-petrole/#mise-en-oeuvre")],
 svg=S("Un problème et des données entrent dans un entonnoir de choix qui mène à la bonne famille de modèle",
  '<rect x="30" y="30" width="170" height="54" rx="12" class="bx"/><text x="46" y="63" class="lb s">le problème</text>'
  '<rect x="280" y="30" width="170" height="54" rx="12" class="bx"/><text x="296" y="63" class="lb s">les données</text>'
  '<path class="ln" d="M115 84L200 140M365 84L280 140"/>'
  '<path d="M120 140H360L280 230H200Z" class="bx thick"/><text x="186" y="176" class="lb s">critères</text><text x="182" y="204" class="sk">précision, coût</text>'
  '<path class="lc thick" d="M240 230V270" marker-end="url(#ah)"/>'
  '<rect x="130" y="276" width="220" height="56" rx="14" class="fi"/><text x="146" y="300" class="lb s w">le modèle le plus</text><text x="146" y="322" class="lb s w">simple qui suffit</text>'))
