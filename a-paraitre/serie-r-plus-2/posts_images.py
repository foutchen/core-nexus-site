# -*- coding: utf-8 -*-
"""Images illustratives 1080 x 1080 des posts WhatsApp de la série (une par épisode).
Usage : python3 a-paraitre/serie-r-plus-2/posts_images.py  (depuis la racine du dépôt ; LibreOffice et les polices Fredoka/Kalam requis)."""
import importlib.util, os, re, subprocess, sys, textwrap
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, '..', '..', 'outils'))
from donnees_poles import POLES
P = {n: dict(nom=nm, c=c, ct=t) for n, s, nm, c, t, d, _ in POLES}
OUT = os.path.join(ROOT, 'posts')
os.makedirs(OUT, exist_ok=True)

def load(n):
    spec = importlib.util.spec_from_file_location(f'ep{n:02d}', os.path.join(ROOT, 'episodes', f'ep{n:02d}.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.EP

def css(c, ct):
    return (f".ln{{fill:none;stroke:#111418;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}}"
            f".lc{{fill:none;stroke:{c};stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}}"
            f".thick{{stroke-width:4.2}}.thin{{stroke-width:1.3;opacity:.55}}.dash{{stroke-dasharray:6 7}}"
            f".bx{{fill:{ct};stroke:#111418;stroke-width:2.4}}.fi{{fill:{c}}}.fw{{fill:{ct}}}.fy{{fill:#C99A2E}}.wbg{{fill:#fff}}.mk{{fill:#111418}}"
            f".sk{{font-family:Kalam;font-size:19px;fill:#45505B}}.sk.c{{fill:{c}}}.sk.sm{{font-size:13.5px}}"
            f".lb{{font-family:'Fredoka Light';font-weight:600;font-size:18px;fill:#111418}}.lb.s{{font-size:16px}}")

def card(ep):
    p = P[ep['pole']]
    m = re.search(r'<svg[^>]*viewBox="0 0 (\d+) (\d+)"[^>]*>(.*)</svg>', ep['hero_svg'], re.S)
    vw, vh, inner = int(m.group(1)), int(m.group(2)), m.group(3)
    s = min(840/vw, 560/vh)
    x0 = (1080 - vw*s)/2
    lines = textwrap.wrap(ep['titre'], 28)
    tt = ''.join(f'<text x="80" y="{250+i*70}" style="font-family:\'Fredoka Light\';font-weight:600;font-size:60px;fill:#111418">{l}</text>' for i, l in enumerate(lines))
    y0 = 250 + len(lines)*70 + 10
    s = min(s, (1000 - y0)/vh)
    x0 = (1080 - vw*s)/2
    grid = ''.join(f'<path d="M{i} 0V1080" stroke="#E2E7EB" stroke-width="1"/>' for i in range(40, 1080, 40)) + ''.join(f'<path d="M0 {i}H1080" stroke="#E2E7EB" stroke-width="1"/>' for i in range(40, 1080, 40))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080" viewBox="0 0 1080 1080"><style>{css(p["c"], p["ct"])}</style>'
           f'<rect width="1080" height="1080" fill="#EEF1F3"/>{grid}<rect width="1080" height="16" fill="{p["c"]}"/>'
           f'<text x="80" y="110" style="font-family:\'Fredoka Light\';font-weight:600;font-size:30px;fill:{p["c"]}">Concevoir un R+2 à Pointe-Noire</text>'
           f'<text x="80" y="155" style="font-family:\'Fredoka Light\';font-weight:500;font-size:26px;fill:#45505B">Épisode {ep["num"]} sur 13 · {p["nom"]}</text>'
           f'{tt}<rect x="{x0-20:.0f}" y="{y0-10:.0f}" width="{vw*s+40:.0f}" height="{vh*s+20:.0f}" rx="22" fill="#fff" stroke="#111418" stroke-width="3"/>'
           f'<g transform="translate({x0:.1f},{y0:.1f}) scale({s:.4f})">{inner}</g>'
           f'<text x="80" y="1050" style="font-family:\'Fredoka Light\';font-weight:600;font-size:26px;fill:#111418">Core &amp; Nexus</text>'
           f'<text x="1000" y="1050" text-anchor="end" style="font-family:\'Fredoka Light\';font-weight:500;font-size:22px;fill:#45505B">lien en légende</text></svg>')
    return svg

for n in range(1, 14):
    ep = load(n)
    f = os.path.join(OUT, f'ep{n:02d}.svg')
    open(f, 'w').write(card(ep))
    subprocess.run(['soffice', '--headless', '--convert-to', 'png', '--outdir', OUT, f], capture_output=True, timeout=180)
    os.remove(f)
    print('ok', n)
