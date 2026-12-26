# Page « 27 mètres dans le vide » (galerie Richard Rogers) : comment la modifier

- **Texte, sources, mise en page :** `outils/galerie_rogers.py` (français et anglais côte à côte) et `outils/galerie-3d/page.css`.
- **Illustrations dynamiques** (balançoire, coupe qui calcule, longueur, montage) : `public/genie-civil/galerie-richard-rogers/page.js`.
- **3D :** `outils/galerie-3d/src/galerie3d.js` (three.js 0.188) et `data3d.json` (géométrie). Pour la reconstruire, depuis ce dossier :
  `npm install three@0.188 esbuild` puis
  `npx esbuild src/galerie3d.js --bundle --minify --format=esm --target=es2020 --outfile=../../public/genie-civil/galerie-richard-rogers/galerie3d.js`
- **Décor de la 3D** (panorama, sol, arbres) : `scene.py`, `r_assets.py`, `r_herbe.py` ; géométrie : `geom.py`, `export.py` (Blender en Python, paquet `bpy`).
- **Ordre après une modification :** `galerie_rogers.py`, puis `en.py`, `menu.py`, et `vivant.py` en dernier.
- **Images de secours** (si la 3D ne peut pas s'afficher) : `vue-*.webp` et `etape-*.webp`, captures de cette même 3D.
- **Rendus de Thierry :** `pinede-*`, `appui-*`, `crepuscule-*`, versions légères des originaux de la branche `images-galerie-rogers` (ne pas supprimer cette branche).

Cotes d'après un plan non officiel, donc approximatives. Le calcul de la coupe est un modèle pédagogique : jamais les valeurs du vrai ouvrage.
