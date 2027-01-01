# Journal des modifications du site

**Règle : toute modification du site ajoute une entrée ici**, en haut de la liste : date et heure (heure de Brazzaville), ce qui a changé, pourquoi, et l'identifiant du commit.

**Pour revenir en arrière :** chaque entrée donne l'identifiant du commit (par exemple cf4902c). Claude peut annuler ce commit précis (git revert), puis redéployer le site sur Render. Une copie de ce journal et des archives du site sont rangées dans le Drive « Core & Nexus », dossier Archive.

Site : https://core-nexus-tkzi.onrender.com · Dépôt : foutchen/core-nexus-site · Hébergement : Render (site statique).

## 01/01/2027, 17 h 30 · Série R+2 : le film complet de l'épisode 1 et les plans A3 (FR et EN)
- **Épisode 1 (FR et EN) :** le film complet (7 min 09) en haut de la page, avec 16 chapitres et des sous-titres français ; la visite de la maison (55 s) sous le rendu de la rue. Les cinq vidéos courtes restent.
- **Nouvelle page /serie-r-plus-2/dossier-de-plans/ (FR et EN) :** la couverture et les 47 planches A3, en images, à agrandir dans la page. Aucun PDF, aucun lien vers un fichier. Liens depuis le sommaire de la série et l'épisode 1.
- **Plans de la série et /genie-civil/plans-cotes/ :** les plans s'ouvrent dans la même visionneuse ; les quatre boutons « Télécharger le plan (SVG) » sont retirés.
- **Outils :** outils/serie_r2.py, outils/importer_planches_a3.py (nouveau, pour remplacer les planches), a-paraitre/serie-r-plus-2/planches.py, public/concepts/serie.js et serie.css. Le menu est régénéré sur toutes les pages (nouvelle page anglaise).
- Pourquoi : demandes de Thierry du 1/01 (« mettre à jour les vidéos du site avec les nouvelles », « les plans seront dans le site mais non téléchargeable »).
- Commit : celui de cette ligne du journal.

## 01/01/2027, 14 h 05 · Film sur les normes offshore (FR)
- **Page /genie-civil/normes-offshore/ :** film de 4 min 18 (Léo, voix de synthèse), 10 chapitres, sous-titres français à activer dans le lecteur, boutons vers le groupe et la chaîne WhatsApp sous le film.
- **Outils :** outils/normes_offshore.py. Fichiers du film : public/genie-civil/normes-offshore/video/.
- Pourquoi : demande de Thierry du 1/01. En ligne avec l'accord de Thierry du 1/01.
- Commit : celui de cette ligne du journal.

## 01/01/2027, 13 h 36 · Article « Quelles normes pour une structure en mer ? » (FR)
- **Page /genie-civil/normes-offshore/ (FR) :** réponse à une question du groupe (DNV, NORSOK, ASME, API) : les quatre familles, qui impose, puis le template en 10 phases, de la conception à la mise en service. Choix du pays et filtre par famille. Client et plateforme non nommés.
- **Liens :** accueil (FR et EN), menu, pôle 01, page Génie civil, page du template.
- **Outils :** outils/normes_offshore.py (nouveau), outils/menu.py, outils/poles.py.
- Pourquoi : demande de Thierry du 1/01. En ligne avec l'accord de Thierry du 1/01.
- Commit : 37548be et ee36fed (et celui de cette ligne du journal).

## 01/01/2027, 13 h 10 · Série R+2 en 16 épisodes : le nouvel épisode 1 (FR et EN)
- **Épisode 1 (FR et EN) :** « Le projet, l'équipe et le terrain » remplace l'ancien « Le projet et la parcelle », à la même adresse. Rendu réaliste de la rue, cinq vidéos courtes (en français) et tableau des acteurs et des étapes aligné sur la vidéo 5.
- **Sommaire de la série (FR et EN) :** 16 épisodes ; les épisodes 2 à 16 sont marqués « À venir », sans lien.
- **Ancien épisode 2 (Soleil, vent et orientation) :** la page reste en ligne, avec une note qui annonce sa nouvelle version à l'épisode 3.
- **Accueil et pôle Architecture (FR et EN) :** 16 épisodes au lieu de 13, lien vers l'épisode 1.
- **Outils :** outils/serie_r2.py (vidéos, rendus ; aucun lien vers un épisode pas encore publié), outils/importer_rendus_r2.py, a-paraitre/serie-r-plus-2/publies.json = [1].
- Pourquoi : accord de Thierry du 1/01 pour publier l'épisode 1 maintenant ; les 15 autres restent hors ligne.
- Commit : d856604 (et celui de cette ligne du journal).

## 01/01/2027, 11 h 18 · Série R+2 : plus aucun document à télécharger (FR et EN)
- **Épisode 1 (FR et EN) :** le lien « Plan de masse (PDF A3) » est retiré. Le plan reste visible en image sur la page.
- **Sommaire de la série (FR et EN) :** la phrase sur la méthode n'annonce plus de classeur Excel téléchargeable.
- **Épisode 2 :** vérifié, il ne proposait aucun document. Les liens vers les sources officielles restent.
- **Fichier gardé :** le PDF du plan de masse sort du dossier public ; il reste dans a-paraitre/serie-r-plus-2/assets/plans/A01-plan-de-masse.pdf.
- **Outils :** outils/serie_r2.py et la source de l'épisode 1, pour que le lien ne revienne pas.
- Pourquoi : demande de Thierry du 1/01 (« Pour le site aucun document est téléchargeable sur cet article. »).
- Commit : bffb46b (et celui de cette ligne du journal).

## 31/12/2026, 12 h 22 · Dixième étude de cas « Projets » : le hangar (FR et EN)
- **Page /projets/hangar/ (FR et EN) :** fermer un hangar ouvert avec des tôles, et pourquoi il faut d'abord bloquer les pieds de poteaux. Petit calcul : part de façade fermée et blocage des pieds, déplacement en tête. Client non nommé.
- **Textes ajustés :** « neuf projets » devient « dix projets » (liste /projets/, page Génie civil, pôle 01).
- **Outils :** outils/donnees_projets.py, outils/projets_etapes.json, public/projets/projets.js (calcul portique), outils/projets.py, outils/poles.py.
- Pourquoi : accord de Thierry du 31/12 pour diffuser le hangar (« c'est bon »).
- Commit : 01ee623 (et celui de cette ligne du journal).

## 31/12/2026, 09 h 50 · Neuf études de cas « Projets » (FR et EN)
- **Page /projets/ (FR et EN) :** la liste des neuf études de cas, plus le lien vers le template offshore.
- **Pages /projets/<projet>/ (FR et EN) :** forage, turbine, transformateur, plateformes-reliees, villa, controle-des-plans, levage-elements-finis, lignes-sous-pression, rejet-en-mer. Chaque page a un rendu 3D, un petit calcul à régler (modèle pédagogique, hypothèses écrites sous le dessin), les étapes du vrai projet, trois idées à retenir et une question pour le groupe.
- **Règles suivies :** aucun client ni nom de plateforme ; plans montrés sans cartouche. Le hangar du site bio n'est pas repris ici, car l'accord du client pour diffuser est encore attendu.
- **Liens :** page Génie civil (bloc PROJETS), pôle 01, menu et accueil, en français et en anglais. Rien n'a été supprimé.
- **Outils :** outils/projets.py (génère les 20 pages), outils/donnees_projets.py (textes), outils/projets_etapes.json (étapes, chiffres, images), public/projets/projets.js (les neuf calculs), outils/poles.py (CARTE_PRJ), outils/menu.py.
- Pourquoi : demande de Thierry des 30 et 31/12 (étoffer les projets comme LIF1, puis « la mise à jour de la bio et des pages Core & Nexus sur les projets personnels »).
- Commit : cdc4892 (et celui de cette ligne du journal).

## 30/12/2026, 19 h 00 · Nouvelle page « À 36 mètres sous l'eau : un template offshore » (FR et EN)
- **Page /genie-civil/template-offshore/ (FR et EN) :** étude de cas d'un cadre d'acier posé sous l'eau, entre les jambes d'une plateforme. Le film de la démarche (4 min 26, commentaire en français) avec ses chapitres, une vague à régler, une coupe de clamp avec 1 mm de jeu, un goujon à serrer, le chantier en 6 étapes, les sources et ce qui n'est pas encore connu. Rendus 3D de Thierry. Résultats présentés comme provisoires ; client non nommé.
- **Liens :** page Génie civil (bloc TEMPLATE-OFF), pôle 01, menu et accueil, en français et en anglais. Rien n'a été supprimé.
- **Outils :** outils/poles.py (CARTE_TPL), outils/menu.py. Les deux pages sont écrites à la main (index.html et page.js dans chaque langue).
- Pourquoi : demande de Thierry du 30/12 (« un article au format core et nexus. la video doit biensur etre toujours integré »), mise en ligne avec son accord (« on peut lancer la sauce »).
- Commit : 41f6de0 (et celui de cette ligne du journal).

## 26/12/2026, 23 h 27 · Nouvelle page « La galerie Rogers en 3D, pas à pas » (FR et EN) et 3 fiches Concepts clés
- **Page /genie-civil/galerie-richard-rogers/ (FR et EN) :** la galerie de dessins Richard Rogers (Château La Coste, 27 m de porte-à-faux). Les trois rendus 3D de Thierry en version légère, une maquette 3D complète à faire tourner (6 points de vue, sous-sol compris), une balançoire à manipuler, une coupe en treillis qui calcule les efforts en direct, le montage en 6 étapes au défilement, l'effet de la longueur, la question « 24 m ou 27 m ? », les sources et ce qui n'est pas publié. Calcul présenté comme un modèle pédagogique ; cotes du plan non officiel données comme approximatives. Images de secours si la 3D ne s'affiche pas ; animations coupées si le téléphone le demande.
- **À savoir :** une autre page plus courte sur le même sujet, /genie-civil/galerie-rogers/, a été mise en ligne le même soir depuis un autre canal, avec l'accord de Thierry. Elle n'est pas modifiée. Les deux pages ont des noms différents dans le menu ; Thierry décidera s'il en garde une seule en avant.
- **Concepts clés, 3 nouvelles fiches (pôle 01, FR et EN) :** le bras de levier et le moment, le porte-à-faux, les tirants et les micropieux (croquis, calcul pas à pas, histoire, sources).
- **Liens :** page Génie civil, pôles 01 et 07, menu (pôles 01 et 07), accueil (pôle 07), en français et en anglais. Rien n'a été supprimé.
- **Outils :** outils/galerie_rogers.py (génère la page FR et EN), outils/galerie-3d/ (sources de la 3D et mode d'emploi LISEZ-MOI.md), outils/poles.py (CARTE_GAL), outils/menu.py, outils/donnees_concepts_hebdo.py.
- Pourquoi : demande de Thierry du 26/12 (« Tu peux aussi crée une page sur le site avec des images sur accrocheur et des, illustrations dynamiques avancé »).
- Commit : d8af961 (et celui de cette ligne du journal).

## 26/12/2026, 23 h 10 · Nouvelle page « Galerie Rogers : 27 mètres dans le vide »
- **Page /genie-civil/galerie-rogers/ (FR) :** étude de cas de la Richard Rogers Drawing Gallery (Château La Coste, Provence). Trois rendus 3D fournis par Thierry, simulateur de levier (poids, longueur, visiteurs, coupure des tirants), treillis calculé en direct, maquette 3D à faire tourner, points à toucher sur l'appui, exemples du quotidien et sources. Le calcul est un exemple pédagogique avec des hypothèses écrites sur la page, pas la note de calcul du projet.
- **Liens :** accueil FR et EN (carte pôle 01), home_tpl.html, menu (outils/menu.py), page du pôle 01 (outils/poles.py, CARTE_ROGERS) et page Génie civil (bloc GALERIE-ROGERS). Pas encore de version anglaise de la page.
- Pourquoi : demande de Thierry (« Une page du site consacrée à ce sujet et aussi une publication WhatsApp »).
- Mise en ligne avec l'accord de Thierry du 26/12 (« Pour moi c'est bon »).
- Commit : c206e70 (et celui de cette ligne du journal).

## 26/12/2026, 17 h 20 · Mise à jour hebdomadaire : À la une (7 actus), épisode 2 du R+2, Concepts clés, citations
- **À la une, 7 nouveaux articles (FR et EN), un par pôle, tous avec une vidéo :** 01 viaduc de la Spey en Écosse (fondations) ; 02 usine de méthanol NNPC et Indorama au Nigeria ; 03 centrale hydroélectrique de Kinguélé Aval au Gabon ; 04 l'IA face à 50 travaux de mécanicien ; 05 caillebotis défectueux, United Utilities condamnée ; 06 décision finale d'investissement UTM FLNG au Nigeria ; 07 bâtiment Sun Rock à Taïwan. Pour 02, 04 et 05, la vidéo traite d'un sujet voisin et la page le dit. Les 7 cartes précédentes passent dans « Déjà parus » (rien supprimé).
- **Série R+2 : épisode 2 en ligne** (Soleil, vent et orientation, FR et EN), avec le lien vers la fiche « La course du soleil ». Correction avant mise en ligne : un débord de 0,50 m n'ombre qu'un peu plus de la moitié haute de la fenêtre à midi le 21 juin (0,63 m sur 1,20 m) ; il faut 0,80 m pour l'ombrer en entier. Carte de l'accueil mise à jour (épisodes 1 et 2).
- **Concepts clés :** 6 nouvelles fiches (FR et EN) avec croquis et calcul : fondations d'un pont et affouillement (01), du gaz naturel au méthanol (02), puissance d'une chute d'eau (03), haute tension et pertes en ligne (03), dépassement de capacité (04), course du soleil (07). 3 fiches enrichies : agent IA, barrières de sécurité, chemin critique.
- **Citations du jour :** 9 citations vérifiées ajoutées (FR et EN) : Fairbairn, Kurokawa, Franklin, von Neumann, Lord Cullen, Weiler, Viollet-le-Duc, Engelbart, Parsons (60 au total).
- **Outils :** outils/concepts_en_hebdo.py accepte plusieurs ajouts par fiche (ENRICHIS_SUITE) ; procédures complétées.
- Pourquoi : mise à jour du samedi demandée par Thierry (« Oui, chaque samedi »).
- Commit : 78ebb31 (et celui de cette ligne du journal).

## 20/12/2026, 17 h 10 · Mise à jour hebdomadaire : À la une (7 actus), Concepts clés, citations
- Rattrapage du passage du samedi 19/12 (la tâche planifiée n'avait pas pu enregistrer dans le dépôt), fait le dimanche 20/12 à la demande de Thierry.
- **À la une, 7 nouveaux articles (FR et EN), un par pôle :** 01 conduite chemisée de Tilenga sous le lac Albert (Ouganda) ; 02 TotalEnergies cède Yanga et Sendji à Perenco (Congo) ; 03 effondrement du réseau nigérian deux fois en 24 h ; 04 TurnTag, logiciel malveillant qui réécrit des automates ; 05 Tata Steel condamnée à Port Talbot (gestion des modifications) ; 06 bloc gazier Mounda au Gabon pour six centrales ; 07 campus Baobab à Dakar sans climatisation centrale. Six ont une vidéo (pas de vidéo sérieuse trouvée pour le Gabon, c'est dit sur la page). Les 6 cartes de la semaine précédente passent dans « Déjà parus » (rien supprimé).
- **Concepts clés :** 3 nouvelles fiches (FR et EN) : « La corrosion et les revêtements » (pôle 01), « Le champ mature et la courbe de déclin » (02), « La fréquence du réseau et le délestage » (03). 4 fiches enrichies (exemple tiré de l'actu, source, lien vers l'article) : automate programmable (et repère 2026), barrières de sécurité, chemin critique, ventilation naturelle. Chaque article a son bouton « Comprendre le concept ».
- **Citations du jour :** 8 citations vérifiées ajoutées (FR et EN) : Galilée, Clausius, Volta, Hoare, Leveson, Fayol, Kéré, Fathy (51 au total).
- **Série R+2 :** aucun épisode à publier (épisode 2 prévu le 26/12).
- **Outils :** public/data/une_en.json et outils/une_en.py (version anglaise de « À la une », générée) ; outils/donnees_concepts_hebdo.py (fiches de la mise à jour hebdomadaire, FR et EN) et outils/concepts_en_hebdo.py (pages anglaises de ces fiches et des fiches enrichies) ; outils/concepts.py charge les nouvelles fiches. Puis poles.py, formules.py, en.py, menu.py, vivant.py.
- Commit : 951014a (et celui de cette ligne du journal).

## 14/12/2026, 6 h 28 · Chaîne WhatsApp « Engineering Core & Nexus »
- Lien de la chaîne ajouté : bouton « Suivre la chaîne WhatsApp » à côté de « Rejoindre le groupe » sur l'accueil (FR, EN, home_tpl.html), avec une phrase qui explique la différence groupe/chaîne.
- Menu (outils/menu.py) : bouton « Chaîne » sur ordinateur (masqué entre 980 et 1119 px faute de place), deux gros boutons chaîne et groupe en bas du menu mobile, et une petite carte animée « Nouveau : la chaîne WhatsApp » en bas de page, qui revient au plus une fois par semaine si on la ferme.
- Demande de Thierry du 14/12.

## 14/12/2026, 6 h 15 · Formules : 10 par domaine (110) et convertisseur d'unités
- 93 formules ajoutées dans public/formules-plus.js (cartes à courbe animée : le résultat tracé en fonction de la première donnée, point bordeaux = le calcul en cours). Avec les 17 formules à schéma, chaque domaine en compte 10.
- Un convertisseur d'unités avec tableau en bas de chaque domaine (20 grandeurs : longueur, pression, énergie, puissance, température, débit, couple, données…).
- Barre de filtres défilante sur mobile. Textes de la page et de l'accueil mis à jour (110 formules).
- Demande de Thierry du 14/12.

## 14/12/2026, 6 h 00 · Formules animées : 17 formules rangées par domaine
- 9 formules ajoutées : engrenages (mécanique), réponse d'un système du premier ordre (automatique), logique à contacts ET/OU (automatisme), puissance triphasée (électricité), résistance d'une LED (électronique), puissance d'une éolienne (énergie), gaz parfaits (thermodynamique), nombre de Reynolds (mécanique des fluides), temps de transfert d'un fichier (informatique).
- Page /formules/ rangée par domaine (11 domaines) avec une barre de filtres ; liens directs /formules/#d-<domaine> depuis l'accueil.
- Demande de Thierry du 14/12.

## 14/12/2026, 5 h 45 · Impression 3D : actualités et salons
- Nouvelle page /mecanique/impression-3d-actualites/ (FR et EN) : à la une Formnext 2026 (38 477 visiteurs, 765 exposants), 4 actualités expliquées (quais de gare imprimés JR West, Snapmaker U1, tuiles en tungstène pour la fusion, injecteur imprimé pour turbines à hydrogène), calendrier de 10 salons jusqu'à Formnext 2027 (26 au 29 octobre), conseils de visite. Chaque info a sa source.
- Visible depuis : bouton dans la rubrique #p20 de /mecanique/, ligne sur la carte du pôle 01 de l'accueil, menu (Pôles, Mécanique et structures).
- Fichiers : outils/actu_impression3d.py (nouveau, données ACTUS et SALONS à mettre à jour), outils/impression3d.py (bouton), outils/menu.py (EXTRA).

## 14/12/2026, 5 h 40 · Formules animées
- Nouvelle page /formules/ (et /en/formules/) : 8 formules d'ingénierie interactives (loi d'Ohm, contrainte et loi de Hooke, flèche d'une poutre IPE, flambement d'Euler, débit et Bernoulli, puissance d'une pompe, chaleur à travers une paroi, moment et couple de serrage). Curseurs, schéma animé au style calque, calcul détaillé et verdict.
- Visible depuis : le menu (entrée « Formules »), un encart sur l'accueil après les concepts clés (flèche d'une poutre en direct), et un encart « Manipulez la formule » dans les fiches contrainte, flambement, coefficient d'échange global et cavitation (FR et EN).
- Fichiers : public/formules.js et public/formules.css (animations), outils/formules.py (pages et encarts), outils/menu.py (entrée de menu, libellés sans retour à la ligne).
- Demande de Thierry du 14/12 (« je te laisse choisir l'endroit adéquat »).

## 14/12/2026, 5 h 30 · Série R+2 : image sur la carte d'accueil, « Pointe-Noire » retiré
- Carte « Concevoir un R+2 » de l'accueil (FR et EN) : photo de chantier (armatures d'un poteau, Commons CC BY-SA 4.0) avec le croquis de la série en secours si la photo ne charge pas.
- « Pointe-Noire » retiré du nom de la série et des textes (accueil, page de la série, épisodes publiés, générateurs). Gardés : actualités (Nguya, Eni), citations de sources, données climatiques des épisodes non publiés.
- Demande de Thierry du 14/12.

## 13/12/2026, 23 h 55 · Génie civil : plans cotés de coffrage et ferraillage du R+2
- Nouvelle page /genie-civil/plans-cotes/ : poutre P1 20 × 40, poteau 25 × 25, semelle isolée S1 150 × 150, plancher 16+4 (bâtiment de la série R+2). Chaque plan : élévation ou vue en plan, coupes, vue 3D écorchée, cotes en cm, hypothèses et calcul BAEL 91 résumés, cartouche.
- Visible depuis l'accueil (carte du pôle 01), la page du pôle, le menu et un encadré en tête de /genie-civil/ (FR et EN).
- Fichiers : outils/plans_genie_civil.py (nouveau), outils/dessin_technique.py (dessin libre, coupes, couches 3D), outils/poles.py (CARTE_GC), outils/menu.py (EXTRA).

## 13/12/2026, 23 h 30 · Mécanique : « Plans à imprimer » (plans cotés 2D et 3D)
- Nouvelle page /mecanique/plans-impression-3d/ : 4 pièces des projets de l'atelier (support de servo MG996R, boîtier de station météo, vanne à guillotine Ø100, plateau de balance), chacune avec planche cotée SVG (3 vues en projection européenne + vue 3D ombrée + cartouche), cotes clés, réglages d'impression, fichiers STL et STEP.
- Générateurs : outils/pieces3d.py (modèles CadQuery), outils/dessin_technique.py (projection HLR, cotation, planche), outils/plans3d.py (planches et fichiers), outils/page_plans3d.py (page). Lien ajouté dans la rubrique #p20 (outils/impression3d.py).

## 13/12/2026, 23 h 20 · Citation du jour : portrait de l'auteur en filigrane
- Derrière la citation du jour (accueil FR et EN), portrait de l'auteur en noir et blanc, haute définition, très clair et fondu dans le fond. Crédit « Portrait : auteur, licence » sous la source. 35 auteurs sur 36 (aucun portrait libre pour James Reason).
- Données : public/portraits.js (Wikimedia Commons, licences libres) et champ « portrait » dans public/citations.js et public/en/citations.js. ?citation=N affiche une citation précise. Commit 7e159cd et suivants.
- Pourquoi : demande de Thierry.

## 13/12/2026 · Impression 3D visible depuis l'accueil, le pôle 01 et le menu
- Ligne « Impression 3D · En ligne » dans la carte du pôle 01 de l'accueil (FR et EN), carte dans la page du pôle Mécanique et structures (outils/poles.py, CARTE_3D), entrée dans le menu (outils/menu.py, EXTRA). Toutes mènent à /mecanique/#p20.

## 13/12/2026, 23 h 10 · Atelier : analyse fonctionnelle et photos réelles
- Chaque page /atelier/<projet>/ gagne une section « L'analyse fonctionnelle » (besoin en trois questions, fonctions FP/FC avec critères, chaîne d'information, chaîne d'énergie) et des photos réelles : une réalisation comparable au projet fini (sauf E4, aucune photo libre trouvée) et les composants dans « Le matériel ».
- Photos Wikimedia Commons sous licence libre, vues une par une avant mise en ligne, crédit sous chaque photo. Planche complète : /atelier/photos/.
- Pourquoi : demande de Thierry (photo réaliste du projet fini, approche d'analyse fonctionnelle, photos réelles des composants).
- Fichiers : outils/atelier.py, outils/donnees_atelier_af.py (nouveau). Commits 1494a7e (planche) et le suivant.

## 13/12/2026 · Mécanique : rubrique « L'impression 3D »
- Nouvelle section sur /mecanique/ (FR et EN) : concept « L'impression 3D : fabriquer couche par couche » (procédés, avantages, anisotropie et fatigue) et étude de cas « La buse de carburant du moteur LEAP » (GE : 20 pièces → 1, -25 % de masse).
- Trois croquis animés, cinq photos réelles (Wikimedia Commons, licences libres, crédits sous chaque photo), deux vidéos (ASME, GE Aviation), encadré de liens vers les projets de l'atelier qui utilisent des pièces imprimées (E1, M1, M3, M4).
- Générateur idempotent : outils/impression3d.py (sources GE Reports, Fortune, ISO/ASTM 52900).

## 13/12/2026 · Nouvelle rubrique « L'atelier » : projets pratiques Arduino et ESP32
- **Ce qui a changé :**
  - **Page /atelier/** : sommaire des 8 projets, en deux parties séparées mais reliées (électronique E1 à E4, mécanique M1 à M4), tableau « Ce qui relie les deux parties », parcours conseillé, rappel de sécurité.
  - **8 pages de projet** (/atelier/<projet>/) : le concept, la datasheet du composant clé (tableau commenté), le matériel, le câblage, les étapes, un code de départ, les pièges, les projets liés de l'autre partie, les sources (tutoriels de référence et fiches des fabricants).
  - Lien « L'atelier » dans le menu ; projets listés dans « Les articles du pôle » des pôles 01, 03 et 04 ; renvois vers la rubrique impression 3D (/mecanique/#p20).
  - Générateur : outils/atelier.py, données : outils/donnees_atelier.py. Pas encore de version anglaise.
- **Pourquoi :** demande de Thierry (projets réalisables de bout en bout, bien documentés ; mécanique et électronique séparées mais liées).

## 13/12/2026 · Site plus vivant : photos réelles, animations, jeu
- **Ce qui a changé :**
  - **Photos du monde réel** (Wikimedia Commons, licences libres) : section « Sur le terrain » sur l'accueil (7 photos épinglées, une par pôle, avec cotes animées et ruban de chantier), photo dans chaque carte pôle, bandeau photo en haut des pages thème et pôle, bloc « Crédits photos » (auteur, licence, lien) en bas de chaque page concernée.
  - **Jeu « Devine la machine »** sur l'accueil : zoom sur une photo, 3 réponses, indices qui dézooment, score, partage du score dans WhatsApp.
  - **Animations** : barre de progression de lecture, apparition des photos, effet de zoom lent, parallaxe des bandeaux, petite explosion d'engrenages quand on trouve la bonne réponse. Tout s'arrête si le téléphone demande moins d'animations.
  - **Charte** : grain de papier discret sur tout le site, ruban de chantier jaune moutarde et noir, scotch et tampon « Vu sur le terrain ».
- **Comment :** un seul script, outils/vivant.py, à relancer en dernier (après menu.py). Il écrit public/vivant.css et public/vivant.js et ajoute les liens dans chaque page.
- **Pourquoi :** demande de Thierry, un site plus réaliste, animé, ludique, moins « fait par l'IA ».

## 13/12/2026 à 21 h 05 · Série R+2 : liens visibles sur l'accueil, dans le menu et dans les pôles
- **Commit :** f8e669c
- **Pourquoi :** Thierry ne trouvait pas la série sur le site : elle n'était reliée qu'à la page du pôle Architecture en français.
- **Ce qui change :** accueil FR et EN : un bandeau « Concevoir un R+2 à Pointe-Noire » (boutons « Voir la série » et « Lire l'épisode 1 ») juste avant les pôles ; menu commun : nouvelle entrée « Série R+2 » / « R+2 series », avec un réglage plus compact du menu entre 980 et 1180 px de large pour que tout tienne ; pages des pôles 01, 02, 03 et 07 (FR et EN) : le sommaire de la série en tête des articles, et l'épisode 1 dans le pôle Architecture en anglais. Fichiers : public/index.html, public/en/index.html, home_tpl.html, public/poles/*, public/en/poles/*, outils/poles.py, outils/menu.py, public/menu.js, public/menu.css et le lien du menu dans chaque page.

## 13/12/2026 à 21 h 00 · Série R+2 : épisodes 2 à 13 rédigés (à paraître), classeur Excel, images des posts
- **Commit :** 2db8840
- **Pourquoi :** suite de la série demandée par Thierry : tous les épisodes prêts d'avance, un par semaine.
- **Ce qui change :** aucune page en ligne ne change. Les 13 posts WhatsApp (citation, image, texte, lien) sont dans le calendrier Notion, un épisode par semaine du samedi 19/12 au samedi 13/03 (épisodes 3 et 7 le dimanche). Ajouts dans a-paraitre/serie-r-plus-2/ (hors du site) : episodes/ep02.py à ep13.py, assets/calculs/r-plus-2-calculs.xlsx (formules actives, vérifié contre les scripts de calcul), posts/epNN.png (images des posts WhatsApp), calendrier.json et README.md (procédure et calendrier pour la routine du samedi), classeur_build.py et posts_images.py.
- **Rien n'a été supprimé.**

## 13/12/2026 à 20 h 30 · Série « Concevoir un R+2 à Pointe-Noire » : sommaire et épisode 1
- **Commit :** f38483d
- **Pourquoi :** demande de Thierry (appel du 13/12) : une série d'articles, un par semaine, qui suit un même immeuble R+2 de la conception de l'architecte au calcul béton armé (BAEL 91 et Eurocode 2), puis la plomberie, la climatisation et l'électricité, avec plans, feuilles de calcul et livrables comparés (Afrique centrale, France, États-Unis).
- **Ce qui change :**
  - Nouvelle page /serie-r-plus-2/ (sommaire des 13 épisodes ; les épisodes à venir sont marqués « À venir », sans lien) et sa version anglaise /en/serie-r-plus-2/.
  - Épisode 1 « Le projet et la parcelle » (pôle 07 Architecture) : /serie-r-plus-2/01-le-projet-et-la-parcelle/ et sa version anglaise, avec le plan de masse (SVG et PDF A3).
  - Les pages des pôles listent les épisodes publiés dans « Les articles du pôle » (outils/poles.py).
  - Style commun : public/concepts/serie.css.
- **Outils :** générateur outils/serie_r2.py ; épisodes à paraître, plans, figures et scripts de calcul dans a-paraitre/serie-r-plus-2/ (procédure dans son README.md).
- **Rien n'a été supprimé.**

## 13/12/2026 à 16 h 55 · Dossier « Dimensionner un échangeur de chaleur » (pôle 02)
- **Commit :** a686279
- **Pourquoi :** demande de Thierry (appel du 13/12) : un article sur le dimensionnement des échangeurs, avec définitions et mots-clés, étapes numérotées, méthode de Kern, et comme exemple une unité type de préchauffe et de dessalage de brut (E-101 et E-102). Aucun nom ni logo d'établissement d'enseignement sur le site ; le schéma de procédé est redessiné.
- **Ce qui change :**
  - Nouvelle page /procedes/echangeurs-de-chaleur/ : 20 définitions, les 4 familles d'échangeurs (tubes-calandre, plaques, aéroréfrigérant, double tube), la désignation TEMA AES, le schéma de procédé redessiné, les principes, les 13 étapes appliquées à E-101 (bilan, DTLM et F, estimation de U, géométrie, Dittus-Boelter, Kern, U encrassé, surface et marge, pertes de charge, contrôle NTU, vérification mécanique ASME VIII UG-27 et rupture de tube API 521, fiche technique), E-102 côte à côte, sécurités, tuyauterie, normes, livrables, logiciels, histoire sourcée, sources.
  - Résultats : E-101 1 556 kW, U 313 W/m².K, 57,6 m² nécessaires, 66,2 m² installés (marge 15 %), ΔP brut 0,57 bar ; E-102 1 369 kW, 34,2 m² nécessaires, 39,9 m² installés (marge 17 %).
  - Téléchargements : feuille Excel echangeur-tubes-calandre-kern.xlsx (148 formules actives, cellules jaunes à saisir, onglets Kern-DTLM, NTU, Tables) et script Python calcul_echangeurs_E101_E102.py ; les deux donnent les mêmes chiffres (vérifié cellule par cellule). Copie dans le dossier du projet core-nexus/echangeurs/.
  - 3 fiches Concepts clés (pôle 02) : /concepts/echangeur-de-chaleur/, /concepts/dtlm/, /concepts/coefficient-d-echange-global/, avec lien « Comprendre le concept » depuis le dossier ; elles apparaissent sur la page Concepts clés, sur l'accueil et dans le menu.
  - Page Procédés : bloc « Dossier » vers le nouvel article.
  - Version anglaise de tout cela sous /en/.
  - Outils : outils/article_echangeurs.py (génère les deux pages à partir du script de calcul), outils/donnees_concepts_echangeurs.py (fiches FR et EN), outils/concepts_en_echangeurs.py (pages anglaises des fiches) ; outils/concepts.py charge les nouvelles fiches.
  - Hypothèses pédagogiques signalées sur la page : débits et températures côté gazole et résidu, propriétés des fluides, encrassements.
- **Rien n'a été supprimé.**

## 13/12/2026 à 16 h 47 · Septième pôle « Architecture »
- **Commit :** fb3cea1
- **Pourquoi :** Thierry a demandé d'ajouter l'architecture comme septième pôle (« Oui, septième pôle »).
- **Ce qui change :**
  - Nouveau pôle 07 « Architecture » (couleur bordeaux #8B3A4E) : page /poles/architecture/, et 2 thèmes de départ : /architecture-bioclimatique/ (« Architecture bioclimatique et confort tropical ») et /bim-et-plans/ (« Du plan d'architecte au plan d'exécution (BIM) »), marqués « Bientôt ».
  - 2 fiches Concepts clés : /concepts/ventilation-naturelle/ (avec un calcul pas à pas du tirage thermique) et /concepts/bim/ (méthode de mise en place en 7 étapes), historique sourcé.
  - Accueil : carte du pôle 07, planche 08 « Rafraîchir sans climatiseur » dans le carrousel, neuvième mini-jeu « Quelle maison reste la plus fraîche ? », « 7 pôles, 18 thèmes ».
  - Citation du jour : 2 citations vérifiées ajoutées (Vitruve, De architectura I, 3, 2 ; Louis Sullivan, Lippincott's Magazine, mars 1896).
  - Le pôle 07 apparaît partout où les pôles sont listés : menu, page des pôles, page Concepts clés, « Les autres pôles » sur chaque pôle, page L'actu (« Les sept pôles »).
  - Version anglaise de tout cela sous /en/ (Division 07 · Architecture).
  - Outils : une.py, poles.py, concepts.py, menu.py, MISE-A-JOUR-HEBDO.md et TRADUCTION-EN.md passent à 7 pôles ; nouvel outil outils/rubrique_page.py pour créer une page de thème.
  - Pas de carte « À la une » pour l'architecture cette fois : la routine du samedi en ajoutera une quand une actualité récente et vérifiée existe.
- **Rien n'a été supprimé.**

## 13/12/2026 à 16 h 31 · Menu : correctif sur téléphone
- **Commit :** 47ffdc3
- **Pourquoi :** Thierry a signalé que, sur son téléphone, toucher le menu n'affichait pas les rubriques.
- **Cause :** la barre du menu avait un effet de flou d'arrière-plan ; sur les navigateurs, cet effet fait que le panneau du menu se mesure par rapport à la barre elle-même et non à l'écran : il s'ouvrait avec une hauteur nulle, donc invisible.
- **Ce qui a changé :**
  - Barre du menu en fond uni, sans flou ; le panneau du téléphone s'ouvre sous la barre et occupe le reste de l'écran.
  - Toucher une rubrique (Pôles, Concepts clés, L'actu) ouvre ou ferme ses sous-rubriques. Sur ordinateur, le survol à la souris ouvre aussi le sous-menu, et un clic juste après ne le referme plus.
  - Les styles propres à certaines pages (listes, en-têtes, boutons) ne peuvent plus déformer le menu.
- **Fichiers :** outils/menu.py, public/menu.js, public/menu.css. Commit 11582a6 : un numéro de version est ajouté à l'adresse du menu dans chaque page, pour que les téléphones ne gardent pas l'ancienne copie.

## 13/12/2026 à 16 h 10 · Version anglaise du site et sélecteur FR / EN
- **Commit :** 60d63c0
- **Pourquoi :** demande de Thierry : pouvoir lire le site en français ou en anglais.
- **Ce qui a changé :**
  - Les 50 pages du site existent en anglais, à la même adresse précédée de /en/ (ex. /en/concepts/flambement/) : accueil (citation du jour, carrousel des planches, mini-jeux du défi, À la une), pôles, thèmes, rubriques, actus, concepts clés, page animée de la fatigue des métaux, veille de fin 2026.
  - Sélecteur FR / EN dans le menu de chaque page : il mène à la même page dans l'autre langue, et le choix est mémorisé sur l'appareil.
  - Le français reste la langue par défaut. Liens hreflang entre les deux versions pour les moteurs de recherche.
  - Citations : les citations dont l'original est en anglais (Faraday, Turing…) sont données dans leur texte original ; les autres sont traduites, avec la mention « translated from French » (ou de la langue d'origine).
  - Restent en français : les images qui contiennent du texte (planches de l'actu agents IA, document de mise en œuvre) ; seul leur texte de description est traduit.
- **Outils :** règles de traduction outils/TRADUCTION-EN.md ; contrôle de structure outils/verif_en.py ; outils/en.py (adresses, langue, hreflang) ; outils/menu.py (menu bilingue). Procédure du samedi mise à jour (outils/MISE-A-JOUR-HEBDO.md).
- **Fichiers :** public/en/ (50 pages et citations.js), public/menu.js, ligne hreflang ajoutée dans l'en-tête des pages françaises.

## 13/12/2026 à 16 h 06 · Menu commun en tête de toutes les pages
- **Commit :** fd25810
- **Pourquoi :** demande de Thierry : un menu en tête de toutes les pages, avec des sous-rubriques, pour naviguer plus facilement.
- **Ce qui a changé :**
  - Une barre de menu unique, la même sur les 51 pages : Accueil · Pôles (les 6 pôles et, sous chacun, ses thèmes) · Concepts clés (les fiches, rangées par pôle) · L'actu (À la une, L'actu de la semaine, Déjà parus) · Le défi · bouton « Rejoindre le groupe ».
  - Sur ordinateur : sous-menus qui s'ouvrent au survol ou au clic. Sur téléphone : bouton « menu » (trois traits) qui ouvre un menu plein écran, rubrique par rubrique. Utilisable au clavier (Tab, Entrée, Échap).
  - La page en cours est mise en évidence dans le menu. Les anciennes barres du haut de chaque page sont masquées (elles restent dans le code, au cas où le menu ne se charge pas).
  - Le sélecteur de langue FR / EN est prévu dans le menu : il apparaîtra sur chaque page dès que sa version anglaise existera.
- **Source unique :** outils/menu.py écrit public/menu.js et public/menu.css et ajoute la ligne qui charge le menu dans chaque page. À relancer en dernier après tout autre générateur (ajouté à outils/MISE-A-JOUR-HEBDO.md).
- **Fichiers :** public/menu.js, public/menu.css, toutes les pages public/**/index.html (une ligne dans l'en-tête), home_tpl.html.

## 13/12/2026 à 16 h 04 · Nouvelle rubrique « Concepts clés » (13 fiches)
- **Commit :** 16f9953
- **Pourquoi :** demande de Thierry (appel du 13/12) : une rubrique qui explique simplement les concepts clés par pôle, avec pour chacun une définition, des exemples, comment c'est utilisé, un peu d'historique, le dimensionnement et le choix des composants (ou, en informatique et en IA, une méthode de choix), et une fiche illustrée « Comment choisir un modèle d'IA ».
- **Ce qui a changé :**
  - Nouvelle page /concepts/, rangée par pôle, et 13 fiches /concepts/<nom>/ : contrainte et limite d'élasticité, flambement (pôle 01) ; cavitation et NPSH, soupape de sécurité (02) ; capteur intelligent, automate programmable (03) ; l'IA c'est quoi, agent IA, comment choisir un modèle d'IA (04) ; atmosphère explosive ATEX, barrières de sécurité (05) ; chemin critique, loi de Pareto (06).
  - Chaque fiche : définition, image à retenir, exemples, usage sur le terrain, « Dimensionnement et choix des composants » avec un exemple de calcul pas à pas (ou « Méthode de choix » pas à pas pour l'IA et le management), repères historiques vérifiés, sources, liens vers le site, croquis dans le style des planches.
  - Fiche « Comment choisir un modèle d'IA » : lexique de 13 mots avec une image pour chacun, arbre de décision illustré, 5 familles de modèles avec un exemple de terrain et un croquis, démarche en 6 étapes sur un exemple fil rouge (pompes de transfert).
  - Accueil : lien « Concepts clés » dans le menu et nouvelle section « Concepts clés » sous les pôles.
  - Pages des pôles : section « Les concepts clés du pôle ».
  - Boutons « Comprendre le concept » sur les actus agents IA, Huawei, présentateur IA, explosion de Fremont, et sur les thèmes Mécanique, Procédés, Informatique ; liste « Les concepts clés » sur les pages Instrumentation, Intelligence artificielle, HSE, Management, Génie civil.
- **Outils :** contenu dans outils/donnees_concepts.py et outils/donnees_concept_modele_ia.py ; générer avec python3 outils/concepts.py. outils/poles.py ne recrée plus les images d'aperçu si elles existent déjà ; outils/une.py sait afficher le champ facultatif « concept » d'une carte.
- **Fichiers :** public/concepts/, public/data/concepts.json, public/index.html, home_tpl.html, public/poles/*, public/actu/* (4 pages), pages de thème et de rubrique citées.

## 13/12/2026 à 15 h 54 · Actu agents IA : planches et document de mise en œuvre en carrousels
- **Commit :** 25518c8
- **Pourquoi :** demande de Thierry, qui ne voyait pas sur le site les planches de l'actu IA ni le document de mise en œuvre, et qui préfère des pages séparées à un PDF unique pour qu'on voie chaque page.
- **Ce qui a changé (page /actu/agents-ia-petrole/ seulement) :**
  - En haut de page, un carrousel des 3 planches « L'actu du jour » (1/3 à 3/3), à faire défiler avec les flèches, les points ou au doigt. Il remplace l'image carrée du haut de page (qui reste la vignette des cartes).
  - Sous « Pourquoi ça compte », nouvelle section « Mise en œuvre : la méthode en 6 étapes » : carrousel des 8 pages du document « Agents IA : comment les mettre en œuvre ? » et bouton « Télécharger les 8 pages (PDF) ».
  - Images allégées pour le web (1080 px de large, environ 150 Ko chacune) : dossiers planches/ et mise-en-oeuvre/ de la page ; PDF d'origine : mise-en-oeuvre/agents-ia-mise-en-oeuvre.pdf.
- **Fichiers :** public/actu/agents-ia-petrole/ (index.html, planches/, mise-en-oeuvre/).

## 13/12/2026 à 15 h 52 · Actus IA : les illustrations sont sur le site
- **Commit :** c878f56
- **Pourquoi :** demande de Thierry, qui ne voyait pas sur le site les images faites le matin pour les trois actus IA.
- **Ce qui a changé :**
  - Les trois images carrées (agents IA, Huawei, présentateur IA) sont en haut de leur page : /actu/agents-ia-petrole/, /actu/huawei-infrastructure-ia/, /actu/presentateur-ia/ (fichier illustration.png dans chaque dossier). Elles remplacent le croquis du haut de page.
  - Une vignette de l'image apparaît sur la carte de ces actus : « À la une » de l'accueil et /actu/ (agents IA), /actu/deja-parus/ (Huawei et présentateur IA), et « Les autres articles à la une » des autres articles.
  - Nouveau champ facultatif « image » dans public/data/une.json, lu par outils/une.py.
- **Fichiers :** public/actu/agents-ia-petrole/, public/actu/huawei-infrastructure-ia/, public/actu/presentateur-ia/, public/data/une.json, outils/une.py, public/index.html, home_tpl.html, pages générées de /actu/.

## 13/12/2026 à 9 h 20 · Citation du jour : bouton et numérotation retirés
- **Commit :** ec82ad4
- **Pourquoi :** demande de Thierry, ne garder que la citation avec son auteur et sa référence.
- **Ce qui a changé :** le bouton « Une autre citation » et la mention « Citation x sur 41 » sont retirés. Il reste la citation, l'auteur, sa qualité, la source et le lien de vérification. La citation change toujours seule chaque jour.
- **Fichiers :** public/index.html, home_tpl.html.

## 13/12/2026 à 9 h 00 · Accueil : citation du jour en haut de page
- **Commit :** a1591e6
- **Pourquoi :** demande de Thierry, une grande citation d'un chercheur visible dès l'ouverture, qui change chaque jour, pour inspirer et donner envie de lire.
- **Ce qui a changé :**
  - Nouvelle bande en haut de l'accueil, juste sous la barre du haut : grande citation, auteur, qualité, source et lien pour vérifier ; couleur du pôle de l'auteur ; mots qui apparaissent un à un ; bouton « Une autre citation ».
  - La citation change chaque jour toute seule, en suivant l'ordre de la liste (les pôles alternent).
  - Réserve de 41 citations vérifiées dans des sources fiables avec leur référence d'origine (livre, discours, lettre, rapport), environ 7 par pôle ; les citations douteuses ou mal attribuées ont été écartées. Les traductions sont signalées.
  - Pour en ajouter : fichier public/citations.js (mode d'emploi en tête du fichier).
- **Fichiers :** public/index.html, home_tpl.html, public/citations.js.

## 13/12/2026 à 8 h 51 · Plus de dates sur le site, nouvelle rubrique « À la une » (6 articles, un par pôle)
- **Commit :** 1e3d10b
- **Pourquoi :** demande de Thierry : « les dates c'est seulement sur Notion » ; « À la une » avec au moins un article par rubrique, qui change chaque semaine, avec une vidéo en support.
- **Ce qui a changé :**
  - Pages Mécanique, Électricité, Informatique, Procédés : plus de « Semaine 1, 2… » ni de dates de publication. Les sections s'appellent « Les bases » et « Pour aller plus loin », la barre du haut mène à chaque sujet. La fatigue des métaux reprend sa place en tête de la page Mécanique. L'encadré daté « Lundi 14 décembre » est retiré.
  - Pages des pôles : la liste datée « Au programme dans le groupe » devient « Les articles du pôle », sans date, avec l'article à la une.
  - Accueil, « À la une » : 6 cartes aux couleurs des pôles. 5 nouveaux articles (/actu/pont-galafoot-beton/, flng-standardisees-wison/, black-out-repsol-plainte/, explosion-poussieres-fremont/, fid-argentina-lng/) et l'article IA déjà en ligne, chacun avec sa vidéo et sa source.
  - /actu/ devient la page de l'actu de la semaine (tous pôles) ; nouvelle page /actu/deja-parus/ avec les anciennes cartes (Comet, veille de fin 2026, deux actus IA).
  - Fichier unique des cartes : public/data/une.json. Outils : outils/une.py, outils/poles.py, mode d'emploi outils/MISE-A-JOUR-HEBDO.md.
  - Ancien calendrier daté gardé hors ligne : archive/calendrier-site-2026-12-13/ (pages thème et pages pôle telles qu'avant).
- **Seule date restante :** celle de la source citée en bas de chaque actualité.

## 13/12/2026 à 8 h 38 · Accueil : le défi devient un carrousel de huit mini-jeux, et une planche de plus
- **Commits :** b3cd8c6 (défis), 8853444 (planches)
- **Pourquoi :** demande de Thierry, un défi « interactif, varié et dynamique comme un carrousel » ; et l'automate rangé en Électricité et automatisme par l'audit.
- **Ce qui a changé :**
  - La section « Le défi » est un carrousel de huit mini-jeux, au moins un par pôle : la pièce qui casse et la courbe de Wöhler (Mécanique), la pompe qui cavite (Procédés), la haute tension et l'ordre du cycle d'un automate (Électricité et automatisme), la redondance de deux serveurs (Numérique et IA), prévention ou protection (HSE), le retard qui ne coûte rien sur un planning (Management). Points, flèches, défilement lent jusqu'au premier clic, et un « Défi de la semaine » qui change chaque semaine.
  - Courbe de Wöhler corrigée : la zone noire sous la courbe a disparu, la légende de l'axe n'est plus coupée, « limite d'endurance » ne chevauche plus la courbe.
  - Carrousel de planches : la planche de l'automate passe au pôle 03 et mène au thème Instrumentation et automatisme ; nouvelle planche « Redondance » pour le pôle 04 (sept planches).
- **Fichiers :** public/index.html, home_tpl.html.

## 13/12/2026 à 8 h 32 · L'automate rangé en Électricité et automatisme, textes WhatsApp retirés du site
- **Commit :** 22b4c60
- **Pourquoi :** Thierry a répondu « Oui pour les deux » aux deux choix laissés par l'audit.
- **Ce qui a changé :**
  - L'automate (lundi 28 décembre) est rangé dans le pôle 03 Électricité et automatisme : étiquette sur l'article de la page Informatique, « Déjà en ligne » sur le thème Instrumentation et automatisme (passé « Rubrique ouverte », « 1 article » à l'accueil et sur la page du pôle). Notion le classait déjà dans ce pôle.
  - Les blocs « Copier le texte WhatsApp / Voir le texte WhatsApp » sont retirés des pages Mécanique, Électricité, Informatique et Procédés (24 blocs), ainsi que la « Version courte pour WhatsApp » de l'article de veille. Le contenu des pages ne change pas. Les textes restent dans Notion ; copie de sauvegarde : textes-whatsapp-retires-du-site.md (dossier du projet et Drive, dossier Archive).
- **Fichiers :** public/index.html, home_tpl.html, public/informatique/, public/instrumentation/, public/mecanique/, public/electricite/, public/procedes/, public/veille-fin-2026/, public/poles/.

## 13/12/2026 à 8 h 22 · Audit complet du site et corrections
- **Commit :** e225541
- **Archive avant ces changements :** site-public-avant-audit-2026-12-13.zip (Drive Core & Nexus, dossier Archive, et dossier du projet).
- **Pourquoi :** demande de Thierry du 13/12 : audit complet, cohérence avec Notion et les nouvelles règles, plus de couleur et de variété.
- **Ce qui a changé :**
  - **Rythme aligné sur les règles Notion** : accueil passé de « 3 rendez-vous » à 2 (lundi concept, jeudi étude de cas ou défi) ; le samedi « Votre retour » devient « Bonus · L'actu » (et certains samedis, une question à tous) ; compteur à 2.
  - **Dates alignées sur le calendrier Notion** : la fatigue des métaux passe du lundi 14 décembre au lundi 8 février (nouvelle « Semaine 9 » sur la page Mécanique), avec un encadré « Lundi 14 décembre · L'actu du jour » à sa place ; sa phrase de fin annonce maintenant le Comet « à relire » (aussi dans le texte WhatsApp de la page).
  - **Samedis retirés** : les modèles « retour d'expérience » restent sur les pages thème mais portent « en pause, sans date » ; les deux samedis gardés (2 et 30 janvier) deviennent « La question à tous ». Bandeau « Samedi : votre expérience » remplacé par « Certains samedis : une question à tous ».
  - **Comet** : l'accueil disait « la leçon des hublots carrés » alors que la page explique que c'est une idée reçue (la fissure part d'une découpe d'antenne) : titre et quiz corrigés.
  - **Une page par pôle** (structure voulue, comme dans Notion) : /poles/ et six pages /poles/…/ avec les thèmes, leur état, le nombre de sujets proposés et les dates du calendrier ; liens depuis les cartes de l'accueil, les pages thème et les pages « Bientôt ».
  - **Sujets du catalogue Notion** affichés sur chaque page « Bientôt » (« Les sujets proposés »).
  - **Intelligence artificielle** : marquée « 3 actus » à l'accueil et « Rubrique ouverte » sur sa page (elle disait « en préparation ») ; textes « ouvrira bientôt » corrigés pour IA et Veille.
  - **Couleur et variété** : fonds de section colorés (rythme en jaune moutarde doux, « À la une » en bleu, deuxième article en violet), sections alternées sur les pages thème, dates en pastilles, bandeau de couleur des pôles en pied de page, en-têtes des pages « Bientôt » soulignés de la couleur du pôle, bandeau du haut des pages thème aux couleurs des pôles (il était rouge et bleu vifs).
  - **Lisibilité** : vert du pôle Numérique et IA un peu plus foncé (#2A7262) pour que le texte sur fond vert clair passe le contraste minimum ; petites étiquettes passées de 11 à 12 px.
  - Pied de page de l'accueil : liens « L'actu » et « Tous les pôles ».
  - Non touchés : le carrousel de l'accueil et la page animée de la fatigue des métaux.
- **Détail de l'audit :** AUDIT.md dans le dépôt.

## 13/12/2026 à 8 h 27 · Accueil : planches plus colorées
- **Ce qui a changé :** chaque planche du carrousel a maintenant un fond quadrillé à la couleur de son pôle, une pastille du pôle en couleur pleine et des dessins sur fond blanc qui ressortent.
- **Pourquoi :** demande de Thierry, plus de couleur et de variété sur le site.
- **Fichiers :** public/index.html, home_tpl.html.
- **Commit :** 35e1d1c

## 13/12/2026 à 8 h 21 · Accueil : carrousel de planches
- **Ce qui a changé :** la grande planche fixe de l'accueil (« Planche 01 · Arbre étagé ») est remplacée par un carrousel de six planches, une par pôle, chacune liée à un thème : arbre étagé (fatigue des métaux), pompe centrifuge (cavitation), transport haute tension, cycle d'un automate, nœud papillon (analyse de risques), planning de projet (chemin critique). L'ancienne planche reste la planche 01, avec la légende « la fissure part d'ici » qui tient maintenant dans le cadre sur téléphone.
- **Fonctionnement :** défilement automatique, pause au survol ou au toucher, points et flèches, rien ne bouge si le téléphone demande moins d'animations. La planche affichée en premier change toute seule chaque semaine.
- **Pourquoi :** demande de Thierry, que l'accueil ne soit plus statique.
- **Fichiers :** public/index.html, home_tpl.html.
- **Commit :** e785093

## 13/12/2026 à 7 h 38 · Page thème animée : la fatigue des métaux
- **Ce qui a changé :** nouvelle page /mecanique/fatigue-des-metaux/ (schémas animés, courbe de Wöhler au curseur, cassure en trois étapes, trou et fente, sources citées) et un bouton vers elle sur la page Mécanique.
- **Pourquoi :** demande de Thierry, du contenu animé qui explique vraiment chaque thème ; page pilote validée par lui avant mise en ligne.
- **Fichiers :** public/mecanique/fatigue-des-metaux/index.html, public/mecanique/index.html.
- **Commit :** 0bd2e50

## 13/12/2026 à 7 h 59 · Vidéos des actus
- **Ce qui a changé :** une vidéo YouTube sur chaque page d'actualité IA.
- **Commit :** cf4902c

## 13/12/2026 à 7 h 49 · L'actu du jour
- **Ce qui a changé :** rubrique /actu/ et trois pages d'actualité IA (JPT, Huawei, China Petroleum News), liées depuis le thème Intelligence artificielle. Publié sur l'accord écrit de Thierry.
- **Commit :** c7b5f6f

## 13/12/2026 à 7 h 23 à 7 h 25 · Lien d'invitation WhatsApp
- **Ce qui a changé :** les boutons « Rejoindre le groupe » ouvrent le lien d'invitation du groupe (c8ba0a1 est une simple fusion).
- **Commit :** 1eea8a0, df3a778, c8ba0a1

## 13/12/2026 à 7 h 19 · Note interne retirée
- **Ce qui a changé :** une note de travail visible sous le bouton « Rejoindre » est retirée.
- **Commit :** d311ae8

## 13/12/2026 à 7 h 18 · Nouvelle version : six pôles
- **Ce qui a changé :** accueil animé, organisation en six pôles et seize thèmes, pages « Bientôt » pour les thèmes pas encore ouverts.
- **Commit :** e171f89

## 13/12/2026 à 6 h 38 · Adresse du site dans les aperçus
- **Ce qui a changé :** les aperçus de liens (image et titre affichés dans WhatsApp) pointent vers l'adresse Render.
- **Commit :** c8f3ea8

## 13/12/2026 à 6 h 31 · Première version du site
- **Ce qui a changé :** accueil, quatre pages thème (Mécanique, Électricité, Informatique, Procédés), article de veille « Les innovations de fin 2026 », aperçus de liens.
- **Commit :** 439e370
