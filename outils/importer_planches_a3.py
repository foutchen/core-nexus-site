#!/usr/bin/env python3
"""Remplace les planches A3 montrées sur le site (images seulement).
Usage, depuis la racine du dépôt :  python3 outils/importer_planches_a3.py <dossier-A3.pdf>
Les pages du PDF doivent suivre l'ordre de a-paraitre/serie-r-plus-2/planches.py (couverture, puis PG-01…). Ensuite : python3 outils/serie_r2.py, puis python3 outils/menu.py.
Demande : poppler (pdftoppm, pdftotext) et Pillow."""
import sys, os, re, subprocess, tempfile
from PIL import Image
sys.path.insert(0, 'a-paraitre/serie-r-plus-2')
from planches import GROUPES
pdf = sys.argv[1]; out = 'a-paraitre/serie-r-plus-2/assets/planches'; ids = [x[0] for g in GROUPES for x in g[2]]
pages = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True, check=True).stdout.split('\f')[:-1]
assert len(pages) == len(ids), f'{len(pages)} pages dans le PDF, {len(ids)} planches dans planches.py'
for r, t in zip(ids, pages): assert r == '00' or r in t, f'{r} absent de sa page : ordre du PDF différent de planches.py'
with tempfile.TemporaryDirectory() as d:
    subprocess.run(['pdftoppm', '-r', '150', '-png', pdf, f'{d}/p'], check=True)
    for r, f in zip(ids, sorted(os.listdir(d))):
        i = Image.open(f'{d}/{f}').convert('RGB'); i.save(f'{out}/{r}.webp', quality=80, method=4)
        i.resize((640, round(640*i.height/i.width)), Image.LANCZOS).save(f'{out}/{r}-640.webp', quality=78)
print(len(ids), 'planches remplacées')
