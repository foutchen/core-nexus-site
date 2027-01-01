#!/usr/bin/env python3
"""Prépare les rendus réalistes de la série R+2 pour le web.
python3 outils/importer_rendus_r2.py <dossier des rendus>
Lit epNN-*.jpg à la racine du dossier et carre/*-carre.jpg (jamais essais/), écrit dans a-paraitre/serie-r-plus-2/assets/rendus/ :
<nom>.jpg (1600 px de large au plus) <nom>-800.jpg (téléphone, aperçu de lien) et epNN-vignette.jpg (sommaire). Signale les vues attendues absentes et les vues sans emplacement."""
import glob, os, sys
from PIL import Image, ImageOps
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import serie_r2 as s
src = sys.argv[1]; out = f'{s.SRC}/assets/rendus'; os.makedirs(out, exist_ok=True)
attendus = {r for n in range(1, s.N + 1) for r in s.load(n).get('rendus', {})}
recus = {os.path.splitext(os.path.basename(f))[0]: f for f in sorted(glob.glob(os.path.join(src, 'ep*.jpg')))}
for nom, f in recus.items():
    im = ImageOps.exif_transpose(Image.open(f)).convert('RGB')
    for w, suf, q in ((1600, '', 82), (800, '-800', 78)):
        r = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        r.save(f'{out}/{nom}{suf}.jpg', quality=q, optimize=True, progressive=True)
    print(f'{nom:24} {im.width}x{im.height}', os.path.getsize(f'{out}/{nom}.jpg') // 1024, 'Ko')
for f in sorted(glob.glob(os.path.join(src, 'carre', 'ep*-carre.jpg'))):
    Image.open(f).convert('RGB').resize((320, 320), Image.LANCZOS).save(f'{out}/{os.path.basename(f)[:4]}-vignette.jpg', quality=80, optimize=True)
print('Attendus et absents :', sorted(attendus - set(recus)) or 'aucun')
print('Reçus sans emplacement :', sorted(set(recus) - attendus) or 'aucun')
