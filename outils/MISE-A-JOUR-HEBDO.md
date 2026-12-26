# Mise à jour hebdomadaire de « À la une »

Rythme : une fois par semaine. Règle : au moins une carte par pôle (7), chaque carte = un article court sur le site, tiré d'une actualité récente et vérifiée, avec une vidéo YouTube en support quand il en existe une sérieuse. Aucune date de publication sur le site : les dates vivent dans Notion.

## 1. Chercher les 7 actualités
- Une par pôle : 01 Mécanique et structures · 02 Énergie et procédés · 03 Électricité et automatisme · 04 Numérique et IA · 05 Sécurité et HSE · 06 Management, stratégie et veille · 07 Architecture (pole 7 dans une.json ; si aucune actualité récente et vérifiée n'existe cette semaine pour l'architecture, ne rien inventer : le noter dans le rapport).
- Publiée dans les deux à trois dernières semaines, par une source sûre (média reconnu, presse professionnelle, communiqué officiel, organisme d'enquête). Pas de rumeur, pas de pure publicité de marque.
- Lire l'article en entier (pas seulement l'extrait de recherche). N'écrire que des faits présents dans la source.
- Vidéo : chaîne sérieuse (média, agence, entreprise ou organisme officiel, université). Vérifier l'identifiant (titre et chaîne). Si la vidéo ne traite que du même sujet général, le dire dans « note ». Sinon, pas de vidéo.

## 2. Mettre à jour public/data/une.json (le seul fichier à éditer)
1. Déplacer chaque carte de « semaine » au début de « deja_parus », en ne gardant que : slug, pole, etiquette, titre, chapo, et "url": "actu/<slug>/".
2. Écrire les 7 nouvelles cartes dans « semaine » (mêmes champs que les cartes actuelles : slug, pole, etiquette, titre, chapo, chiffre, chiffre_legende, etapes ×3, pourquoi, limite, question, video, source, a_lire). Le slug devient l'adresse /actu/<slug>/ : minuscules, sans accents, tirets.
3. Les pages des semaines précédentes restent en ligne (rien n'est supprimé).

## 3. Générer et publier
```
python3 outils/une.py      # pages des nouveaux articles, bloc « À la une » de l'accueil, /actu/, /actu/deja-parus/
python3 outils/atelier.py  # rubrique « L'atelier » (seulement si outils/donnees_atelier.py a changé)
python3 outils/une_en.py   # version anglaise : textes des 7 cartes dans public/data/une_en.json (mêmes slugs) ; pages /en/actu/, accueil EN, pôles EN
python3 outils/concepts.py # fiches Concepts clés (nouvelles fiches : outils/donnees_concepts_hebdo.py, FR et EN ; enrichir les autres dans donnees_concepts.py)
python3 outils/concepts_en_hebdo.py  # pages anglaises des nouvelles fiches et des ajouts (ajouter à la liste ENRICHIS_SUITE du script : une fiche peut être enrichie plusieurs fois)
python3 outils/poles.py    # pages des pôles (l'article à la une de chaque pôle)
python3 outils/formules.py # remet l'encart « Manipulez la formule » dans les fiches régénérées
# Version anglaise : traduire chaque nouvelle page (et les pages changées) en public/en/<même chemin>/index.html,
# selon outils/TRADUCTION-EN.md ; vérifier avec python3 outils/verif_en.py public/<page>/index.html ; traduire aussi
# les nouvelles citations dans public/en/citations.js (même ordre, texte anglais d'origine quand il existe).
python3 outils/en.py       # adresses, langue et liens hreflang des pages anglaises
python3 outils/menu.py     # menu commun (FR et EN) et sélecteur de langue sur toutes les pages
python3 outils/vivant.py   # EN DERNIER : photos réelles, animations, jeu « Devine la machine », crédits photos
```
Puis : vérifier qu'aucun lien n'est cassé, ajouter une entrée en haut de JOURNAL.md, git pull --rebase, push sur main, déclencher le déploiement Render (srv-dcf2ud0m7kps73d1g23g) et attendre « live ».

## 4. Notion
Dans la base « Sujets proposés » : une fiche par article (Type « Actualité », Statut « Gardé », Pôle, Thème du site, Date de l'actualité, Source, Semaine choisie = la semaine, Notes = page du site et vidéo). Ajouter une ligne dans « Historique du projet Core & Nexus ». Les fiches anciennes restent dans Notion (ou passent dans l'Archive si la base devient trop chargée).
