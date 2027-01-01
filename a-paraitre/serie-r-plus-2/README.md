# Série « Concevoir un R+2 » : épisodes à paraître

13 épisodes, un par semaine. L'épisode 1 et le sommaire (/serie-r-plus-2/) sont en ligne ; les épisodes 2 à 13 sont rédigés et testés, et attendent ici.

## Calendrier (aussi dans `calendrier.json` et dans le calendrier Notion)
Le post WhatsApp de chaque épisode sort le **samedi** (troisième rendez-vous de la semaine, après le lundi et le jeudi). Deux exceptions le **dimanche**, parce que le samedi porte déjà une question : épisode 3 le 3 janvier, épisode 7 le 31 janvier.

| Épisode | Post WhatsApp | | Épisode | Post WhatsApp |
|---|---|---|---|---|
| 1 | sam. 19/12/2026 (déjà en ligne) | | 8 | sam. 06/02/2027 |
| 2 | sam. 26/12/2026 | | 9 | sam. 13/02/2027 |
| 3 | dim. 03/01/2027 | | 10 | sam. 20/02/2027 |
| 4 | sam. 09/01/2027 | | 11 | sam. 27/02/2027 |
| 5 | sam. 16/01/2027 | | 12 | sam. 06/03/2027 |
| 6 | sam. 23/01/2027 | | 13 | sam. 13/03/2027 |
| 7 | dim. 31/01/2027 | | | |

**Règle pour la routine du samedi :** publier sur le site chaque épisode de `calendrier.json` dont la date de post tombe au plus tard le lendemain du passage de la routine (samedi ou dimanche) et qui n'est pas encore dans `publies.json`. Ainsi la page est en ligne avant que Thierry poste.

## Concepts clés à créer ou enrichir avec chaque épisode
- 2 : « La course du soleil » (nouvelle fiche, pôle 07) : faite.
- 5 : enrichir « BIM » (IFC, BCF, étude solaire).
- 6 : « Descente de charges » (nouvelle fiche, pôle 01).
- 7 : « Béton armé » (nouvelle fiche, pôle 01 : pourquoi l'acier en bas, BAEL et Eurocode 2).
- 8 : enrichir « Flambement » (poteau en béton armé, coefficient α du BAEL, second ordre de l'Eurocode 2).
- 11 : « Coefficient de simultanéité » (nouvelle fiche, pôle 02).
- 12 : enrichir « Ventilation naturelle » (chaleur sensible et latente, débits de ventilation).
- 13 : « Chute de tension » (nouvelle fiche, pôle 03).
Chaque fiche reprend les valeurs vérifiées de l'épisode ; ajouter le lien « Comprendre le concept » dans la page de l'épisode (liste `liens` de `epNN.py`).

## Où sont les fichiers
- `episodes/epNN.py` : le contenu de chaque épisode (texte, schémas, sources, post WhatsApp dans `post`). La version anglaise est dans `EP['en']` quand elle existe.
- `assets/plans/` : les 9 plans (SVG pour la page, PDF A3 gardés ici, jamais copiés sur le site : aucun document à télécharger dans la série, demande de Thierry du 1/01/2027).
- `assets/figures/` : les schémas des épisodes ; `assets/calculs/r-plus-2-calculs.xlsx` : le classeur Excel (gardé ici, pas publié).
- `publies.json` : la liste des épisodes en ligne, par exemple `[1, 2]`.
- `calc_structure.py`, `calc_mep.py` : les scripts de contrôle des calculs (BAEL 91 / Eurocode 2, plomberie, climatisation, électricité).
- `posts/epNN.png` : l'image illustrative 1080 × 1080 du post WhatsApp de chaque épisode (régénérée par `posts_images.py` si un épisode change).
- `classeur_build.py` : le script qui fabrique le classeur Excel (formules actives, vérifié contre les scripts de calcul à 0,5 % près).
- Générateur : `outils/serie_r2.py` (titres, pôles et adresses des 13 épisodes dans la liste EPISODES).

## Publier l'épisode de la semaine (ex. l'épisode 2)
1. Ajouter le numéro dans `publies.json` : `[1, 2]`.
2. Les épisodes 2 à 13 n'ont pas encore de version anglaise. Si l'épisode n'a pas encore de version anglaise (`EP['en']`), la rédiger selon outils/TRADUCTION-EN.md (mêmes clés que la version française : titre, question, chapo, hero_svg, sections, sources, liens).
3. Lancer, depuis la racine du dépôt :
   ```
   python3 outils/serie_r2.py   # pages FR et EN de l'épisode, sommaire mis à jour, fichiers copiés dans public/serie-r-plus-2/
   python3 outils/poles.py      # l'épisode apparaît dans « Les articles du pôle » (si cairosvg manque : créer /tmp/stub/cairosvg.py avec `def svg2png(*a, **k): raise RuntimeError('absent')` et lancer avec PYTHONPATH=/tmp/stub ; les aperçus existent déjà)
   python3 outils/en.py
   python3 outils/menu.py       # EN DERNIER
   ```
   Puis, à la main : carte « Concevoir un R+2 » de l'accueil (public/index.html, home_tpl.html, public/en/index.html : numéro et lien du dernier épisode) et liste « Articles in this division » de la page anglaise du pôle (public/en/poles/<pôle>/index.html), que les scripts ne mettent pas à jour.
4. Ajouter une entrée en haut de JOURNAL.md, `git pull --rebase`, push sur main, déclencher le déploiement Render (srv-dcf2ud0m7kps73d1g23g) et attendre « live ».
5. Le post WhatsApp prêt est dans `EP['post']` (citation d'ouverture vérifiée, texte, lien) et dans le calendrier Notion. Thierry le publie lui-même.
