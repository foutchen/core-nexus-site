# Série « Concevoir un R+2 à Pointe-Noire » : épisodes à paraître

13 épisodes, un par semaine. L'épisode 1 et le sommaire (/serie-r-plus-2/) sont en ligne ; les autres attendent ici, prêts.

## Où sont les fichiers
- `episodes/epNN.py` : le contenu de chaque épisode (texte, schémas, sources, post WhatsApp dans `post`). La version anglaise est dans `EP['en']` quand elle existe.
- `assets/plans/` : les 9 plans (SVG pour la page, PDF A3 pour le téléchargement, un fichier par plan).
- `assets/figures/` : les schémas des épisodes ; `assets/calculs/r-plus-2-calculs.xlsx` : le classeur Excel (publié avec l'épisode 6).
- `publies.json` : la liste des épisodes en ligne, par exemple `[1, 2]`.
- `calc_structure.py`, `calc_mep.py` : les scripts de contrôle des calculs (BAEL 91 / Eurocode 2, plomberie, climatisation, électricité).
- Générateur : `outils/serie_r2.py` (titres, pôles et adresses des 13 épisodes dans la liste EPISODES).

## Publier l'épisode de la semaine (ex. l'épisode 2)
1. Ajouter le numéro dans `publies.json` : `[1, 2]`.
2. Si l'épisode n'a pas encore de version anglaise (`EP['en']`), la rédiger selon outils/TRADUCTION-EN.md (mêmes clés que la version française : titre, question, chapo, hero_svg, sections, sources, liens).
3. Lancer, depuis la racine du dépôt :
   ```
   python3 outils/serie_r2.py   # pages FR et EN de l'épisode, sommaire mis à jour, fichiers copiés dans public/serie-r-plus-2/
   python3 outils/poles.py      # l'épisode apparaît dans « Les articles du pôle » (si cairosvg manque : PYTHONPATH vers un module vide nommé cairosvg)
   python3 outils/en.py
   python3 outils/menu.py       # EN DERNIER
   ```
4. Ajouter une entrée en haut de JOURNAL.md, `git pull --rebase`, push sur main, déclencher le déploiement Render (srv-dcf2ud0m7kps73d1g23g) et attendre « live ».
5. Le post WhatsApp prêt est dans `EP['post']` (citation d'ouverture vérifiée, texte, lien) et dans le calendrier Notion. Thierry le publie lui-même.
