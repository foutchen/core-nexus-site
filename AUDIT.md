# Audit complet du site Core & Nexus · 13 décembre 2026

Fait sur le dépôt foutchen/core-nexus-site (30 pages après corrections) et sur la page Notion « Animation du groupe Core & Nexus » (pôles, thèmes, 62 sujets, calendrier). Pas de navigateur dans l'environnement de travail : liens, ancres, balises et contrastes vérifiés par programme, rendu des nouvelles pages vérifié par impression en image.

## 1. Ce qui était déjà bon
- Aucun lien interne cassé, aucune ancre vide (contrôle automatique sur toutes les pages).
- Chaque page a un titre, une description, une image d'aperçu WhatsApp (og:image), l'adresse Render, la langue française et l'affichage mobile.
- Toutes les images ont un texte alternatif.
- Noms et ordre des 6 pôles et des 16 thèmes identiques entre l'accueil et Notion (seule différence d'écriture voulue : Notion écrit « Management – stratégie et veille » car il refuse la virgule).

## 2. Problèmes trouvés et corrigés (commit e225541)
| Où | Problème | Correction |
|---|---|---|
| Accueil | « 3 rendez-vous par semaine », étape « SAM · Votre retour », compteur 3 | 2 rendez-vous (lundi, jeudi) ; 3e étape « Bonus · L'actu », et certains samedis une question à tous |
| Accueil | Chapô : « une catastrophe célèbre décortiquée et vos retours de terrain » | « un concept clair le lundi et une étude de cas célèbre le jeudi » |
| Accueil | « Le Comet, ou la leçon des hublots carrés » et quiz « au coin de ses hublots », alors que la page Mécanique explique que c'est une idée reçue | Titre et quiz parlent du coin d'une découpe du fuselage |
| Accueil | Intelligence artificielle marquée « Bientôt » alors qu'elle a 3 actus | « 3 actus » |
| Page Mécanique | Fatigue des métaux datée du lundi 14 décembre ; Notion l'a passée au lundi 8 février (le 14 = actu IA JPT) | Article déplacé en « Semaine 9 · 8 février 2027 », encadré « Lundi 14 décembre · L'actu du jour » à sa place, phrase de fin « À relire : le Comet » |
| 4 pages thème | « Samedi : votre expérience » et retours d'expérience datés (19, 26 déc., 9, 16, 23 janv., 6 févr.) alors qu'ils sont retirés | Bandeau « Certains samedis : une question à tous » ; modèles gardés, marqués « en pause, sans date » |
| Page Informatique | Samedis 2 et 30 janvier titrés « retour d'expérience » | « La question à tous » (comme dans Notion) |
| Pages IA et Veille | « Rubrique en préparation » / « ouvrira bientôt » alors que du contenu est en ligne | « Rubrique ouverte », texte corrigé |
| Structure | Pas de page par pôle sur le site (Notion en a une ; les liens Notion « Voir le pôle » renvoyaient à l'accueil) | /poles/ + 6 pages pôle (thèmes, état, sujets proposés, dates du calendrier, autres pôles) |
| Pages « Bientôt » | 3 sujets génériques, alors que Notion a 4 à 8 sujets précis par thème | Section « Les sujets proposés » reprise du catalogue Notion (les sujets génériques sont gardés) |
| Contraste | Vert du pôle Numérique (#2E7D6B) sur vert clair : 4,1:1, sous le minimum de 4,5:1 | #2A7262 : 4,8:1 |
| Tailles | Étiquettes « En ligne / Bientôt » en 11 px | 12 px |
| Couleurs | Bandeau du haut des pages thème en rouge et bleu vifs, hors palette | Couleurs des pôles |
| Couleur et variété (demande du 13/12) | Pages surtout blanches | Fonds de section colorés, sections alternées, pastilles de date, encadrés, bandeau des 6 couleurs en pied de page |

## 3. Notion corrigé (sans rien supprimer)
- Encadré « Site public » : liens ajoutés vers les 6 pages pôle, /actu/ et la page animée de la fatigue des métaux.
- Les 6 pages pôle : « Voir le pôle sur le site » mène maintenant à la page du pôle (au lieu de l'accueil).
- « L'actu du jour » : n'est plus « pas encore lancé » ; lancée le 14/12 en bonus hors calendrier ; la mention « lundi, jeudi, samedi » devient « lundi et jeudi ».
- Ligne ajoutée dans l'Historique.

## 4. Écarts restants, à décider par Thierry
1. **Texte WhatsApp de la fatigue des métaux dans Notion** : il annonce peut-être encore « Jeudi : l'histoire vraie d'un avion… » alors que le Comet passe avant (17 déc.) et la fatigue après (8 févr.). Le site dit maintenant « À relire : le Comet ». À aligner dans la fiche Notion si tu gardes cette formule.
2. **L'automate (28 déc.)** : sur le site il est dans le thème Informatique (pôle Numérique et IA), dans le calendrier Notion la fiche est classée pôle Électricité et automatisme. Choisir un seul pôle.
3. **Piper Alpha et Texas City** : thème Procédés sur le site, pôle Sécurité et HSE dans le calendrier Notion. Normal si on veut les montrer dans les deux ; à confirmer.
4. **Nom du thème IA** : « Intelligence artificielle » à l'accueil et dans Notion, « Intelligence artificielle pour l'ingénieur » en titre de sa page. Gardé tel quel (plus parlant) ; à harmoniser si tu préfères.
5. **Règle Notion « une actu par jour, publiée le jour même »** : les 3 actus IA datent de fin novembre à début décembre et sortent en bonus. La règle écrite et la pratique diffèrent.
6. **Le site affiche les textes WhatsApp à copier** (boutons « Copier le texte WhatsApp ») : pratique pour toi, mais visibles par tous les visiteurs. Garder ou réserver à Notion ?
7. **Sujet « Le contenu local »** : la règle du Congo est à vérifier avant publication (note Notion) ; le titre seul apparaît dans les sujets proposés.
8. **Comet** : le texte dit « environ 1 300 vols pressurisés », l'encadré des faits « environ 1 290 ». Cohérent (arrondi), à garder ou à unifier.
9. **build.py** dépend de fichiers hors dépôt et ne connaît pas les nouvelles pages (pôles, actu, fatigue) : ne pas le relancer tel quel, il écraserait ces pages. Les scripts de cet audit sont dans le dossier du projet (core-nexus/audit/).

## 5. Ce qui n'a pas été touché
Le carrousel de l'accueil (travail d'un autre fil) et la page animée de la fatigue des métaux. Rien publié dans WhatsApp.
