# Journal des modifications du site

Chaque modification du site est notée ici : date et heure (heure de Brazzaville), ce qui a changé, pourquoi, et l'identifiant du commit pour pouvoir revenir en arrière.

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
