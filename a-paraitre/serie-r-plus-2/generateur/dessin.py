# -*- coding: utf-8 -*-
"""Moteur de dessin de la série : SVG en mètres (y vers le haut), planches A3 en PDF, versions française et anglaise."""
import math, html, re
INK = '#1b1f22'; GR = '#5c656c'; CL = '#aab2b8'; TC = '#b4552d'; PI = '#cbbd9f'; BOIS = '#a86f3c'; MUR = '#3a4248'; EAU = '#2f6f9f'; EU = '#8a5a2b'; EP = '#3f9a8c'; AIR = '#5b83b5'; ELEC = '#b08400'; VERT = '#7f9a5a'; ACI = '#a2322b'
FONT = "Fredoka, 'Trebuchet MS', Arial, sans-serif"
TR = {}           # français -> anglais, rempli par traductions.py
LANG = 'fr'
def L(s):
    s = str(s)
    if LANG == 'fr': return s
    if s in TR: return TR[s]
    t = re.sub(r'(\d),(\d)', r'\1.\2', s)
    if re.search(r'[A-Za-zÀ-ÿ]{3,}', t) and s not in MANQUE: MANQUE.append(s)
    return t
MANQUE = []
esc = lambda s: html.escape(s, quote=True)
def n(v, d=2): return f'{v:.{d}f}'.replace('.', ',')
class Dessin:
    def __init__(s, x0, y0, x1, y1, e=50, fond='#fff'):
        s.x0, s.y0, s.x1, s.y1, s.e = x0, y0, x1, y1, e; s.w, s.h = (x1-x0)*e, (y1-y0)*e; s.o = []; s.defs = {}; s.fond = fond
    X = lambda s, x: (x-s.x0)*s.e
    Y = lambda s, y: (s.y1-y)*s.e
    def a(s, t): s.o.append(t)
    def rect(s, x0, y0, x1, y1, f='none', c='none', w=1, dash=None, rx=0, op=1):
        if x1 < x0: x0, x1 = x1, x0
        if y1 < y0: y0, y1 = y1, y0
        s.a(f'<rect x="{s.X(x0):.1f}" y="{s.Y(y1):.1f}" width="{(x1-x0)*s.e:.1f}" height="{(y1-y0)*s.e:.1f}" fill="{f}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{dash}"' if dash else '')+(f' rx="{rx}"' if rx else '')+(f' opacity="{op}"' if op != 1 else '')+'/>')
    def line(s, x0, y0, x1, y1, c=INK, w=1, dash=None, fin=None, deb=None, cap='butt'):
        s.a(f'<line x1="{s.X(x0):.1f}" y1="{s.Y(y0):.1f}" x2="{s.X(x1):.1f}" y2="{s.Y(y1):.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="{cap}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
        if fin: s._pointe(x0, y0, x1, y1, c, w, fin)
        if deb: s._pointe(x1, y1, x0, y0, c, w, deb)
    def _pointe(s, x0, y0, x1, y1, c, w, t):
        X0, Y0, X1, Y1 = s.X(x0), s.Y(y0), s.X(x1), s.Y(y1); g = math.atan2(Y1-Y0, X1-X0); k = (6+1.6*w) if t is True else t
        p = ' '.join(f'{X1+k*math.cos(g+d):.1f},{Y1+k*math.sin(g+d):.1f}' for d in (math.pi-.38, math.pi+.38)); s.a(f'<polygon points="{X1:.1f},{Y1:.1f} {p}" fill="{c}"/>')
    def fl(s, x0, y0, x1, y1, c=INK, w=1.6, dash=None, k=True): s.line(x0, y0, x1, y1, c, w, dash, fin=k)
    def poly(s, P, f='none', c='none', w=1, dash=None, ferme=True, op=1, join='miter'):
        s.a(f'<{"polygon" if ferme else "polyline"} points="'+' '.join(f'{s.X(x):.1f},{s.Y(y):.1f}' for x, y in P)+f'" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="{join}"'+(f' stroke-dasharray="{dash}"' if dash else '')+(f' opacity="{op}"' if op != 1 else '')+'/>')
    def circ(s, x, y, r, f='none', c=INK, w=1, px=False, dash=None, op=1):
        s.a(f'<circle cx="{s.X(x):.1f}" cy="{s.Y(y):.1f}" r="{r if px else r*s.e:.1f}" fill="{f}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{dash}"' if dash else '')+(f' opacity="{op}"' if op != 1 else '')+'/>')
    def ell(s, x, y, rx, ry, f='#fff', c=GR, w=.9): s.a(f'<ellipse cx="{s.X(x):.1f}" cy="{s.Y(y):.1f}" rx="{rx*s.e:.1f}" ry="{ry*s.e:.1f}" fill="{f}" stroke="{c}" stroke-width="{w}"/>')
    def arc(s, cx, cy, r, a0, a1, c=GR, w=.9, dash=None):
        p = [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/24)), cy+r*math.sin(math.radians(a0+(a1-a0)*i/24))) for i in range(25)]; s.poly(p, 'none', c, w, dash, False)
    def t(s, x, y, txt, k=13, c=INK, b=400, an='middle', rot=0, halo=False, brut=False):
        txt = txt if brut else L(txt); X, Y = s.X(x), s.Y(y); lg = txt.split('\n')
        for i, z in enumerate(lg):
            yy = Y+i*k*1.2
            if halo: s.a(f'<text x="{X:.1f}" y="{yy:.1f}" font-family="{FONT}" font-size="{k}" font-weight="{600 if b >= 600 else 400}" fill="#fff" stroke="#fff" stroke-width="5" stroke-linejoin="round" text-anchor="{an}"'+(f' transform="rotate({rot} {X:.1f} {Y:.1f})"' if rot else '')+f'>{esc(z)}</text>')
            s.a(f'<text x="{X:.1f}" y="{yy:.1f}" font-family="{FONT}" font-size="{k}" font-weight="{600 if b >= 600 else 400}" fill="{c}" text-anchor="{an}"'+(f' transform="rotate({rot} {X:.1f} {Y:.1f})"' if rot else '')+f'>{esc(z)}</text>')
    def et(s, x, y, txt, k=13, c=INK, b=600, f='#fff', an='middle', pad=5, bord=None):
        """étiquette sur fond"""
        z = L(txt); w = len(z)*k*.54+2*pad; X, Y = s.X(x), s.Y(y); x0 = X-w/2 if an == 'middle' else (X-pad if an == 'start' else X-w+pad)
        s.a(f'<rect x="{x0:.1f}" y="{Y-k*.98:.1f}" width="{w:.1f}" height="{k*1.42:.1f}" rx="4" fill="{f}"'+(f' stroke="{bord}" stroke-width="1"' if bord else '')+'/>'); s.t(x, y, txt, k, c, b, an)
    def cote(s, x0, y0, x1, y1, txt=None, c=GR, k=12.5, cote_txt=1, w=1):
        """ligne de cote avec traits obliques ; texte du côté demandé"""
        v = abs(x1-x0) < abs(y1-y0); s.line(x0, y0, x1, y1, c, w)
        for x, y in ((x0, y0), (x1, y1)): d = 4.5/s.e; s.line(x-d, y-d, x+d, y+d, INK if c == GR else c, 1.6)
        txt = n(math.dist((x0, y0), (x1, y1))) if txt is None else txt; mx, my = (x0+x1)/2, (y0+y1)/2; off = 5/s.e
        if v: s.t(mx-off*cote_txt-(0 if cote_txt > 0 else -k*.75/s.e), my, txt, k, c, 600 if c != GR else 400, rot=-90)
        else: s.t(mx, my+off*cote_txt-(0 if cote_txt > 0 else k*.7/s.e), txt, k, c, 600 if c != GR else 400)
    def hach(s, x0, y0, x1, y1, c=GR, pas=.15, w=.6, sens=1):
        W, H_ = x1-x0, y1-y0; k = -H_
        while k < W:
            a, b = max(k, 0), min(k+H_, W)
            if sens > 0: s.line(x0+a, y0+a-k, x0+b, y0+b-k, c, w)
            else: s.line(x0+a, y1-(a-k), x0+b, y1-(b-k), c, w)
            k += pas
    def nord(s, x, y, k=1):
        s.line(x, y-.5*k, x, y+.35*k, INK, 2); s.poly([(x, y+.62*k), (x-.13*k, y+.27*k), (x+.13*k, y+.27*k)], INK); s.t(x, y+.72*k, 'N', 14*k, INK, 600)
    def echelle(s, x, y, m=5):
        for i in range(m): s.rect(x+i, y, x+i+1, y+.1, INK if i % 2 == 0 else '#fff', INK, .8)
        s.t(x, y-.32, '0', 11, GR); s.t(x+m, y-.32, f'{m} m', 11, GR)
    def corps(s): return ''.join(s.defs.values())+''.join(s.o)
    def svg(s, titre='', police=True):
        d = f'<defs>{"".join(s.defs.values())}</defs>' if s.defs else ''
        if police: d = police_css(''.join(s.o))+d
        f = f'<rect width="100%" height="100%" fill="{s.fond}"/>' if s.fond else ''
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w:.0f} {s.h:.0f}" role="img" aria-label="{esc(L(titre))}">{d}{f}{"".join(s.o)}</svg>'
_PC = {}
def police_css(corps):
    """police Fredoka réduite aux lettres utilisées et incluse dans le SVG (une image SVG ne voit pas les polices de la page)"""
    import base64, io, os
    from fontTools import subset, ttLib
    car = ''.join(sorted(set(html.unescape(''.join(re.findall(r'>([^<]+)</text>', corps)))))); out = ''
    if not car: return ''
    for w, f in ((400, 'Fredoka-400.ttf'), (600, 'Fredoka-600.ttf')):
        k = (w, car)
        if k not in _PC:
            o = subset.Options(); o.flavor = 'woff2'; o.layout_features = ['kern']; o.notdef_outline = True
            ft = subset.load_font(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'public', 'fonts', f), o); z = subset.Subsetter(o); z.populate(text=car); z.subset(ft)
            b = io.BytesIO(); ft.flavor = 'woff2'; ft.save(b); _PC[k] = base64.b64encode(b.getvalue()).decode()
        out += f'@font-face{{font-family:Fredoka;font-weight:{w};src:url(data:font/woff2;base64,{_PC[k]}) format("woff2")}}'
    return f'<style>{out}</style>'
def planche(D, num, titre, sous, ech=None):
    """planche A3 paysage (420 x 297 mm), dessin à l'échelle demandée (mm par mètre) ou ajusté"""
    k = (ech/D.e) if ech else min(396/D.w, 244/D.h); w, h = D.w*k, D.h*k; x, y = (420-w)/2, 12+(246-h)/2
    T = lambda X, Y, z, s_, b=400, c=INK, an='start': f'<text x="{X}" y="{Y}" font-family="{FONT}" font-size="{s_}" font-weight="{b}" fill="{c}" text-anchor="{an}">{esc(z)}</text>'
    e = L('Échelle 1/')+f'{round(1000/ech)}' if ech else L('Sans échelle')
    d = f'<defs>{"".join(D.defs.values())}</defs>' if D.defs else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 420 297">{d}<rect width="420" height="297" fill="#fff"/>'
        f'<g transform="translate({x:.2f},{y:.2f}) scale({k:.5f})">{"".join(D.o)}</g><rect x="8" y="8" width="404" height="281" fill="none" stroke="{INK}" stroke-width=".6"/>'
        f'<path d="M8 264H412M250 264V289M330 264V289M374 264V289" stroke="{INK}" stroke-width=".4" fill="none"/>'
        +T(13, 273, 'Core & Nexus', 4.2, 600, '#8B3A4E')+T(13, 279.5, L('Concevoir un R+2 · Le Claustra'), 3.6)+T(13, 285, L("Document pédagogique : à refaire et à signer par des professionnels pour un vrai chantier"), 2.7, 400, GR)
        +T(254, 274, L(titre), 4.6, 600)+T(254, 281, L(sous), 3.1, 400, GR)+T(334, 274, e+' (A3)', 3.4)+T(334, 281, L('Cotes en mètres'), 3.1, 400, GR)+T(393, 281, num, 9, 600, INK, 'middle')+'</svg>')
