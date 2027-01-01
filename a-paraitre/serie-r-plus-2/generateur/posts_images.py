# -*- coding: utf-8 -*-
"""Images 1080 x 1080 des posts WhatsApp : un dessin de l'épisode et trois points. Ni date ni semaine.
python3 posts_images.py [numéros]  ->  ../posts/epNN.png  (cairosvg, police Fredoka installée)"""
import importlib.util, os, re, sys, textwrap
import cairosvg
from PIL import ImageFont
ICI = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(ICI, '..'); OUT = os.path.join(SRC, 'posts')
sys.path.insert(0, os.path.join(SRC, '..', '..', 'outils')); sys.dont_write_bytecode = True
from donnees_poles import POLES
P = {n: (nm, c) for n, s, nm, c, t, d, _ in POLES}
FN = os.path.expanduser('~/.fonts/F-Bold.ttf')
def large(t, s): return ImageFont.truetype(FN, s).getlength(t)
def coupe(t, s, w):
    """coupe un texte à la largeur w ; les espaces avant : et ? et entre nombre et unité ne se coupent pas"""
    t = re.sub(r' ([:?×=])', '\u00a0\\1', t); t = re.sub(r'(\d) (m²|m|cm|kN\.m|kN|kW|MPa|lm|L/s|m³|m³/h|mm²|A|%)(?=\b|[ ,.]|$)', '\\1\u00a0\\2', t); t = re.sub(r'(\d) ([a-zé×])', '\\1\u00a0\\2', t); t = re.sub(r'([×+=]) (\d)', '\\1\u00a0\\2', t); L = ['']
    for m in t.split(' '):
        if L[-1] and large(L[-1]+' '+m, s) > w: L.append(m)
        else: L[-1] = (L[-1]+' '+m).strip()
    return L
E_ = lambda t: t.replace('&', '&amp;').replace('<', '&lt;')
def T(x, y, t, s, f='#111418', w=600, a='start'): return f'<text x="{x}" y="{y}" font-family="Fredoka" font-weight="{w}" font-size="{s}" fill="{f}" text-anchor="{a}">{E_(t)}</text>'
def points(pts, x, y, w, s, c, H=None):
    blocs = [coupe(p, s, w-58) for p in pts]; lh = s*1.22; gap = s*.95; h = sum(len(b)*lh for b in blocs)+gap*(len(blocs)-1)
    if H: y += max((H-h)/2, 0)
    o = ''
    for i, b in enumerate(blocs):
        o += f'<circle cx="{x+20}" cy="{y+lh*.5:.0f}" r="20" fill="{c}"/>'+T(x+20, round(y+lh*.5+8), str(i+1), 23, '#fff', a='middle')
        for l in b: o += T(x+58, round(y+lh*.5+s*.35), l, s); y += lh
        y += gap
    return o, h
def carte(ep):
    nm, c = P[ep['pole']]; svg = open(f"{SRC}/assets/{ep['image']['figure']}", encoding='utf-8').read(); m = re.search(r'<svg[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"[^>]*>(.*)</svg>', svg, re.S); vw, vh = float(m[1]), float(m[2])
    tt = coupe(ep['titre'], 50, 980); o = ''.join(f'<path d="M{i} 0V1080M0 {i}H1080" stroke="#DFE5EA"/>' for i in range(40, 1080, 40)); y = 150
    for l in tt: y += 0; o += T(50, y, l, 50); y += 58
    y0 = y-22; y1 = 1000; H = y1-y0
    if vw/vh > 1.25:      # dessin large : les points dessous
        w = 980; k = min((w-40)/vw, (H-262)/vh); ph = vh*k+40; px, pw = 50, w
        q, h = points(ep['image']['points'], 70, y0+ph+14, 940, 33, c, H-ph-24)
    else:                 # dessin haut : les points à droite
        pw = min(H*vw/vh, 610) if vw/vh > .85 else 560; k = min((pw-40)/vw, (H-40)/vh); pw = vw*k+40; ph = vh*k+40; px = 50; q, h = points(ep['image']['points'], px+pw+28, y0, 1030-px-pw-28, 35, c, H)
    fy = y0 if vw/vh > 1.25 else y0+(H-ph)/2
    o += f'<rect x="{px}" y="{fy:.0f}" width="{pw:.0f}" height="{ph:.0f}" rx="18" fill="#fff" stroke="#111418" stroke-width="2.5"/><svg x="{px+(pw-vw*k)/2:.1f}" y="{fy+20:.1f}" width="{vw*k:.1f}" height="{vh*k:.1f}" viewBox="0 0 {vw} {vh}">{m[3]}</svg>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080" viewBox="0 0 1080 1080"><rect width="1080" height="1080" fill="#EEF1F3"/>{o}<rect width="1080" height="14" fill="{c}"/>'+T(50, 72, f"Concevoir un R+2 · Épisode {ep['num']} sur 16", 28, c)+T(1030, 72, nm, 26, '#45505B', 400, 'end')+q+T(50, 1048, 'Core & Nexus', 28)+T(1030, 1048, 'La page complète : lien en légende', 24, '#45505B', 400, 'end')+'</svg>'
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for n in map(int, sys.argv[1:] or range(1, 17)):
        sp = importlib.util.spec_from_file_location('e', f'{SRC}/episodes/ep{n:02d}.py'); md = importlib.util.module_from_spec(sp); sp.loader.exec_module(md)
        cairosvg.svg2png(bytestring=carte(md.EP).encode(), write_to=f'{OUT}/ep{n:02d}.png', output_width=1080)
