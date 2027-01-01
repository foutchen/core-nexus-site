# Série « Concevoir un R+2 » : 16 épisodes, du terrain au dossier

Maison « Le Claustra », plan 2. Les 16 épisodes sont écrits, en français et en anglais, avec leurs plans, leurs schémas, leurs images de post et un classeur de calcul. **Rien de cette version n'est en ligne.** L'ancienne série de 13 est gardée dans `ancienne-serie-13/`.

## Où sont les fichiers
- `episodes/epNN.py` : texte FR, version anglaise (`en`), post WhatsApp (`post`), dessin et points de l'image (`image`), rendus attendus (`rendus`).
- `generateur/maison.py` : la maison, écrite une seule fois. Tout le reste en découle :
  - `calc_structure.py`, `calc_lots.py`, `arret_barres.py` : calculs, résultats dans `resultats_*.json` ;
  - `plans.py`, `ferraillage.py` : planches A3 (SVG et PDF, FR et EN) dans `assets/plans/` ;
  - `figures_epNN.py` : schémas dans `assets/figures/` ;
  - `classeur.py` : `assets/calculs/r-plus-2-calculs.xlsx`, recalculé et comparé aux scripts (205 valeurs). Document de travail, jamais publié ;
  - `posts_images.py` : `posts/epNN.png`, 1080 × 1080.
- `assets/rendus/` : les images réalistes, à déposer sous le nom prévu (`ep01-rue.jpg`…). Sans fichier, la page ne montre rien à cet endroit. Reçues le 1/01/2027 (26 vues et 16 carrées) ; pour les remplacer : `python3 outils/importer_rendus_r2.py <dossier>`, qui crée aussi la version téléphone et la vignette du sommaire. Origine et licences : `assets/rendus/CREDITS.md`. Liste : `/mnt/project-files/core-nexus/serie-r-plus-2/refonte-16/rendus-necessaires.md`.
- `assets/videos/` : vidéos courtes verticales et leur affiche (`.jpg`), citées dans `videos` de l'épisode et placées par `{{videos}}`. Épisode 1 : 5 vidéos reçues le 1/01/2027. Le film complet (7 min 09) et la visite (55 s) sont dans `films` de l'épisode, avec leurs chapitres et leurs sous-titres (`.fr.vtt`), et placés par `{{film:<nom>}}`.
- `planches.py` et `assets/planches/` : les planches A3 en images, montrées sur `/serie-r-plus-2/dossier-de-plans/` (FR et EN). Pour un nouvel indice : `python3 outils/importer_planches_a3.py <dossier.pdf>`, puis `serie_r2.py` et `menu.py`.
- `publies.json` : épisodes en ligne. `calendrier-propose.json` : dates **proposées**, à valider par Thierry. Le renommer `calendrier.json` une fois validé.
- `generateur/SPEC-16.md` : règles d'écriture.

## Aucun téléchargement sur le site
Demande de Thierry (1/01/2027), transmise par le projet Revit : aucun document à télécharger dans cet article. Les plans sont montrés en images, dans une visionneuse (`public/concepts/serie.js`) : pas de lien vers les fichiers. Les PDF et le classeur restent dans `assets/`, hors du dossier public : `outils/serie_r2.py` s'arrête si une page de la série en cite un. Les pages 1 et 2 déjà en ligne ont été corrigées le même jour (commit bffb46b sur main) ; l'ancien PDF du plan de masse est gardé dans `ancienne-serie-13/assets/plans/`.

## Voir la série sans rien publier
```
SERIE_OUT=/tmp/essai SERIE_PUB=$(seq -s, 1 16) python3 outils/serie_r2.py
```

## Première mise en ligne (épisode 1)
1. Ramener `main` dans la branche, puis la branche dans `main`.
2. Mettre `publies.json` à `[1]`. L'adresse de l'épisode 1 ne change pas : la nouvelle page remplace l'ancienne.
3. L'ancienne page `/serie-r-plus-2/02-soleil-vent-et-orientation/` (FR et EN) reste en ligne. Ajouter en haut : « Cette page vient de la première version de la série. Une version refaite arrive avec l'épisode 3. » À la sortie de l'épisode 3, y mettre le lien.
4. Les liens vers cette ancienne page (menu, accueil, pôle Architecture, fiche « La course du soleil », À la une) passent vers l'épisode 3 quand il est en ligne.
5. Accueil (`public/index.html`, `public/en/index.html`, `home_tpl.html`) : « 16 épisodes », numéro et lien du dernier épisode.
6. `/genie-civil/plans-cotes/` montre encore l'ancien R+2 : reprendre ses valeurs avec l'épisode 8.

## Chaque épisode
1. Ajouter son numéro dans `publies.json`.
2. Depuis la racine : `python3 outils/serie_r2.py`, `python3 outils/poles.py`, `python3 outils/en.py`, puis `python3 outils/menu.py` **en dernier**. Ne jamais lancer `build.py`.
3. À la main : carte de l'accueil et liste « Articles in this division » du pôle anglais.
4. Entrée en haut de `JOURNAL.md`, `git pull --rebase`, push sur `main`, déploiement Render, attendre « live ».
5. Le post est dans `post` et dans Notion. Thierry le publie lui-même.

## Concepts clés à créer ou enrichir
- 3 : « La course du soleil » (angles de la maison). 8 : « Descente de charges ». 9 : « Béton armé ». 10 : « Flambement ». 12 : « Coefficient de simultanéité ». 13 : « Ventilation naturelle ». 14 : « Chute de tension ». 16 : « BIM » (un seul fichier pour tout dessiner).

## Dossier A3
Le projet Revit prépare un dossier A3 complet, avec cartouche et logo. Une fois ses écarts corrigés (`refonte-16/ECARTS-DOSSIER-A3.md`), ses planches peuvent être montrées en images dans l'épisode 16, sans téléchargement.
