#!/usr/bin/env python3
"""Moteur de dessin technique Core & Nexus (plans cotés 2D et vue 3D ombrée, en SVG).

Les pièces sont modélisées avec CadQuery (pip install cadquery). Ce module :
- projette un solide sur une vue (face, dessus, gauche, iso) avec suppression des lignes cachées
  (algorithme HLR d'OpenCascade) : arêtes vues en trait fort, arêtes cachées en tirets ;
- dessine les cotes (horizontales, verticales, diamètres, repères) en coordonnées de la vue, en mm ;
- rend une vue 3D ombrée (facettes triées de l'arrière vers l'avant, éclairage diffus) avec ses arêtes vues ;
- assemble le tout en une planche : cadre, cartouche, échelle, convention de projection européenne.

Conventions des vues (projection européenne, celle des dessins français) :
  face   : on regarde la pièce depuis -Y ; x = X, y = Z
  dessus : on regarde depuis +Z ; placée SOUS la vue de face ; x = X, y = Y
  gauche : on regarde depuis -X ; placée À DROITE de la vue de face ; x = -Y, y = Z
  iso    : vue 3D depuis (+X, -Y, +Z)
"""
import math
from html import escape

from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape
from OCP.HLRAlgo import HLRAlgo_Projector
from OCP.gp import gp_Ax2, gp_Pnt, gp_Dir
import cadquery as cq

ENCRE = '#111418'
CACHE = '#6b7380'
COTE = '#111418'
MOUTARDE = '#8A6200'
PAPIER = '#FFFFFF'
GRILLE = '#E4E8EC'
POLICE = "Fredoka, 'Segoe UI', Arial, sans-serif"

ISO_V = (1 / math.sqrt(3), -1 / math.sqrt(3), 1 / math.sqrt(3))
VUES = {
    'face':   ((0, -1, 0), (1, 0, 0)),
    'dessus': ((0, 0, 1), (1, 0, 0)),
    'gauche': ((-1, 0, 0), (0, -1, 0)),
    'droite': ((1, 0, 0), (0, 1, 0)),
    'iso':    (ISO_V, (1 / math.sqrt(2), 1 / math.sqrt(2), 0)),
}


def _norm(v):
    n = math.sqrt(sum(c * c for c in v))
    return tuple(c / n for c in v)


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _polylines(compound):
    """Transforme un résultat HLR (arêtes dans le plan de projection) en polylignes 2D."""
    if compound is None or compound.IsNull():
        return []
    out = []
    for e in cq.Shape.cast(compound).Edges():
        if e.geomType() == 'LINE':
            pts = [e.startPoint(), e.endPoint()]
        else:
            n = int(min(96, max(10, e.Length() / 0.6)))
            pts = e.positions([i / n for i in range(n + 1)])
        out.append([(round(p.x, 3), round(p.y, 3)) for p in pts])
    return out


def projeter(shape, vue):
    """Arêtes vues et cachées d'un solide (ou composé) sur une vue. Coordonnées en mm."""
    d, x = VUES[vue] if isinstance(vue, str) else vue
    algo = HLRBRep_Algo()
    algo.Add(shape.wrapped)
    algo.Projector(HLRAlgo_Projector(gp_Ax2(gp_Pnt(0, 0, 0), gp_Dir(*d), gp_Dir(*x))))
    algo.Update()
    algo.Hide()
    h = HLRBRep_HLRToShape(algo)
    vues = _polylines(h.VCompound()) + _polylines(h.OutLineVCompound()) + _polylines(h.Rg1LineVCompound())
    cachees = _polylines(h.HCompound()) + _polylines(h.OutLineHCompound())
    return vues, cachees


def bornes(lignes):
    xs = [p[0] for l in lignes for p in l]
    ys = [p[1] for l in lignes for p in l]
    return min(xs), min(ys), max(xs), max(ys)


def facettes_iso(corps, vue='iso', tol=0.15):
    """Triangles projetés, triés et ombrés. corps = [(shape, couleur_rgb)]."""
    d, x = VUES[vue]
    d = _norm(d); x = _norm(x); y = _cross(d, x)
    lumiere = _norm((0.35, -0.55, 0.85))
    tris = []
    for shape, coul in corps:
        verts, faces = shape.tessellate(tol, 0.35)
        P = [(v.x, v.y, v.z) for v in verts]
        for a, b, c in faces:
            pa, pb, pc = P[a], P[b], P[c]
            n = _cross(tuple(pb[i] - pa[i] for i in range(3)), tuple(pc[i] - pa[i] for i in range(3)))
            ln = math.sqrt(_dot(n, n))
            if ln < 1e-9:
                continue
            n = tuple(c_ / ln for c_ in n)
            if _dot(n, d) <= 0:          # face tournée vers l'arrière
                continue
            prof = (_dot(pa, d) + _dot(pb, d) + _dot(pc, d)) / 3
            k = 0.42 + 0.58 * max(0.0, _dot(n, lumiere))
            k = min(1.0, k + 0.12 * max(0.0, _dot(n, d)))
            col = tuple(int(min(255, ch * k)) for ch in coul)
            pts = [(round(_dot(p, x), 2), round(_dot(p, y), 2)) for p in (pa, pb, pc)]
            tris.append((prof, pts, col))
    tris.sort(key=lambda t: t[0])
    return tris


class Planche:
    """Une planche de dessin. Les vues sont placées en mm puis mises à l'échelle."""

    def __init__(self, titre, sous_titre, echelle_px_mm, largeur=1000):
        self.titre, self.sous_titre = titre, sous_titre
        self.s = echelle_px_mm
        self.W = largeur
        self.el = []          # éléments SVG
        self.vues = {}        # nom -> (ox, oy) origine de la vue en px
        self.ech = {}         # nom -> échelle propre (vue 3D ajustée à sa boîte)

    # --- placement -------------------------------------------------------
    def P(self, vue, x, y):
        ox, oy = self.vues[vue]
        k = self.ech.get(vue, self.s)
        return ox + k * x, oy - k * y

    def placer(self, nom, lignes_v, lignes_c, ox, oy, legende=None):
        """Dessine une vue projetée avec son origine (0,0) au point px (ox, oy)."""
        self.vues[nom] = (ox, oy)
        for l in lignes_c:
            self.el.append(self._poly(nom, l, CACHE, 0.9, '4 3'))
        for l in lignes_v:
            self.el.append(self._poly(nom, l, ENCRE, 1.7))
        if legende:
            x0, y0, x1, y1 = bornes(lignes_v)
            px, py = self.P(nom, (x0 + x1) / 2, y0)
            self.el.append(f'<text x="{px:.1f}" y="{py + 18 + self.decal_leg:.1f}" class="dl" text-anchor="middle">{escape(legende)}</text>')

    decal_leg = 50

    def _poly(self, vue, l, coul, ep, tirets=None):
        pts = ' '.join(f'{self.P(vue, x, y)[0]:.1f},{self.P(vue, x, y)[1]:.1f}' for x, y in l)
        da = f' stroke-dasharray="{tirets}"' if tirets else ''
        return f'<polyline points="{pts}" fill="none" stroke="{coul}" stroke-width="{ep}" stroke-linecap="round" stroke-linejoin="round"{da}/>'

    def iso(self, nom, corps, ox, oy, legende=None, aretes=True, boite=None):
        tris = facettes_iso(corps)
        if boite:  # ajuste échelle et origine pour remplir la boîte (x0, y0, x1, y1) en px
            xs = [x for _, pts, _ in tris for x, _ in pts]; ys = [y for _, pts, _ in tris for _, y in pts]
            bx0, by0, bx1, by1 = boite
            k = min((bx1 - bx0) / (max(xs) - min(xs)), (by1 - by0 - 40) / (max(ys) - min(ys)), self.s * 1.6)
            self.ech[nom] = k
            ox = (bx0 + bx1) / 2 - k * (min(xs) + max(xs)) / 2
            oy = (by0 + by1 - 40) / 2 + k * (min(ys) + max(ys)) / 2
        self.vues[nom] = (ox, oy)
        g = []
        for _, pts, col in tris:
            c = '#%02x%02x%02x' % col
            p = ' '.join(f'{self.P(nom, x, y)[0]:.1f},{self.P(nom, x, y)[1]:.1f}' for x, y in pts)
            g.append(f'<polygon points="{p}" fill="{c}" stroke="{c}" stroke-width="0.6"/>')
        self.el.append('<g>' + ''.join(g) + '</g>')
        if aretes:
            comp = cq.Compound.makeCompound([s for s, _ in corps])
            v, _ = projeter(comp, 'iso')
            for l in v:
                self.el.append(self._poly(nom, l, ENCRE, 1.1))
        if legende:
            xs = [x for _, pts, _ in tris for x, _ in pts]
            ys = [y for _, pts, _ in tris for _, y in pts]
            px, py = self.P(nom, (min(xs) + max(xs)) / 2, min(ys))
            self.el.append(f'<text x="{px:.1f}" y="{py + 30:.1f}" class="dl" text-anchor="middle">{escape(legende)}</text>')

    # --- cotation ----------------------------------------------------------
    def _fleche(self, x, y, ang):
        L, w = 9, 3.2
        ca, sa = math.cos(ang), math.sin(ang)
        p1 = (x - L * ca + w * sa, y - L * sa - w * ca)
        p2 = (x - L * ca - w * sa, y - L * sa + w * ca)
        return f'<polygon points="{x:.1f},{y:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{COTE}"/>'

    def _texte(self, x, y, t, ang=0, ancre='middle'):
        rot = f' transform="rotate({ang} {x:.1f} {y:.1f})"' if ang else ''
        return f'<text x="{x:.1f}" y="{y:.1f}" class="ct" text-anchor="{ancre}"{rot}>{escape(t)}</text>'

    def cote_h(self, vue, a, b, y, texte=None):
        """Cote horizontale entre les points a et b (mm, repère de la vue), ligne de cote à l'ordonnée y."""
        (xa, ya), (xb, yb) = a, b
        texte = texte or _fmt(abs(xb - xa))
        A, B = self.P(vue, xa, ya), self.P(vue, xb, yb)
        _, Y = self.P(vue, 0, y)
        s = 1 if Y < A[1] else -1
        for X, Y0 in (A, B):
            self.el.append(f'<line x1="{X:.1f}" y1="{Y0 - s * 3:.1f}" x2="{X:.1f}" y2="{Y - s * 5:.1f}" stroke="{COTE}" stroke-width="0.7"/>')
        x1, x2 = min(A[0], B[0]), max(A[0], B[0])
        self.el.append(f'<line x1="{x1:.1f}" y1="{Y:.1f}" x2="{x2:.1f}" y2="{Y:.1f}" stroke="{COTE}" stroke-width="0.8"/>')
        if x2 - x1 > 26:
            self.el += [self._fleche(x1, Y, math.pi), self._fleche(x2, Y, 0)]
            self.el.append(self._texte((x1 + x2) / 2, Y - 5, texte))
        else:
            self.el += [self._fleche(x1, Y, 0), self._fleche(x2, Y, math.pi)]
            self.el.append(f'<line x1="{x1 - 14:.1f}" y1="{Y:.1f}" x2="{x2 + 14:.1f}" y2="{Y:.1f}" stroke="{COTE}" stroke-width="0.8"/>')
            self.el.append(self._texte(x2 + 16, Y + 4, texte, ancre='start'))

    def cote_v(self, vue, a, b, x, texte=None):
        (xa, ya), (xb, yb) = a, b
        texte = texte or _fmt(abs(yb - ya))
        A, B = self.P(vue, xa, ya), self.P(vue, xb, yb)
        X, _ = self.P(vue, x, 0)
        s = 1 if X < A[0] else -1
        for X0, Y0 in (A, B):
            self.el.append(f'<line x1="{X0 - s * 3:.1f}" y1="{Y0:.1f}" x2="{X - s * 5:.1f}" y2="{Y0:.1f}" stroke="{COTE}" stroke-width="0.7"/>')
        y1, y2 = min(A[1], B[1]), max(A[1], B[1])
        self.el.append(f'<line x1="{X:.1f}" y1="{y1:.1f}" x2="{X:.1f}" y2="{y2:.1f}" stroke="{COTE}" stroke-width="0.8"/>')
        if y2 - y1 > 26:
            self.el += [self._fleche(X, y1, -math.pi / 2), self._fleche(X, y2, math.pi / 2)]
            self.el.append(self._texte(X - 5, (y1 + y2) / 2, texte, ang=-90))
        else:
            self.el += [self._fleche(X, y1, math.pi / 2), self._fleche(X, y2, -math.pi / 2)]
            self.el.append(f'<line x1="{X:.1f}" y1="{y1 - 14:.1f}" x2="{X:.1f}" y2="{y2 + 14:.1f}" stroke="{COTE}" stroke-width="0.8"/>')
            self.el.append(self._texte(X - 5, y1 - 16, texte, ang=-90, ancre='start'))

    def repere(self, vue, pt, vers, texte):
        """Ligne de rappel avec texte (diamètres, notes). vers = décalage (dx, dy) en px."""
        X, Y = self.P(vue, *pt)
        X2, Y2 = X + vers[0], Y + vers[1]
        ang = math.atan2(Y - Y2, X - X2)
        self.el.append(f'<line x1="{X2:.1f}" y1="{Y2:.1f}" x2="{X:.1f}" y2="{Y:.1f}" stroke="{COTE}" stroke-width="0.8"/>')
        self.el.append(self._fleche(X, Y, ang))
        dx = 1 if vers[0] >= 0 else -1
        w = 7.2 * len(texte)
        self.el.append(f'<line x1="{X2:.1f}" y1="{Y2:.1f}" x2="{X2 + dx * (w + 6):.1f}" y2="{Y2:.1f}" stroke="{COTE}" stroke-width="0.8"/>')
        self.el.append(self._texte(X2 + dx * 3, Y2 - 4, texte, ancre='start' if dx > 0 else 'end'))

    def axe(self, vue, a, b):
        A, B = self.P(vue, *a), self.P(vue, *b)
        self.el.append(f'<line x1="{A[0]:.1f}" y1="{A[1]:.1f}" x2="{B[0]:.1f}" y2="{B[1]:.1f}" stroke="{MOUTARDE}" stroke-width="0.7" stroke-dasharray="14 3 2 3"/>')

    def croix(self, vue, c, r):
        self.axe(vue, (c[0] - r - 3, c[1]), (c[0] + r + 3, c[1]))
        self.axe(vue, (c[0], c[1] - r - 3), (c[0], c[1] + r + 3))

    def note_libre(self, x, y, lignes, classe='nt'):
        for i, t in enumerate(lignes):
            self.el.append(f'<text x="{x:.1f}" y="{y + i * 17:.1f}" class="{classe}">{escape(t)}</text>')

    # --- rendu --------------------------------------------------------------
    def svg(self, hauteur, cartouche, aria):
        W, H = self.W, hauteur
        css = (f'.ct{{font:600 13px {POLICE};fill:{COTE}}}.dl{{font:600 14px {POLICE};fill:{MOUTARDE};letter-spacing:.04em}}'
               f'.nt{{font:400 13px {POLICE};fill:{ENCRE}}}.cb{{font:600 13px {POLICE};fill:{ENCRE}}}.cg{{font:700 17px {POLICE};fill:{ENCRE}}}'
               f'.cs{{font:400 11px {POLICE};fill:{CACHE}}}')
        grille = (f'<defs><pattern id="gq" width="20" height="20" patternUnits="userSpaceOnUse">'
                  f'<path d="M20 0H0V20" fill="none" stroke="{GRILLE}" stroke-width="0.7"/></pattern></defs>')
        # cartouche en bas à droite
        cw, ch = 400, 96
        cx, cy = W - cw - 14, H - ch - 14
        lignes = [f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" fill="#fff" stroke="{ENCRE}" stroke-width="1.6"/>',
                  f'<line x1="{cx}" y1="{cy + 34}" x2="{cx + cw}" y2="{cy + 34}" stroke="{ENCRE}" stroke-width="1"/>',
                  f'<line x1="{cx + 250}" y1="{cy + 34}" x2="{cx + 250}" y2="{cy + ch}" stroke="{ENCRE}" stroke-width="1"/>',
                  f'<text x="{cx + 12}" y="{cy + 23}" class="cg">{escape(self.titre)}</text>']
        for i, (k, v) in enumerate(cartouche[:3]):
            lignes.append(f'<text x="{cx + 12}" y="{cy + 52 + i * 18}" class="cs">{escape(k)}</text>'
                          f'<text x="{cx + 92}" y="{cy + 52 + i * 18}" class="cb">{escape(v)}</text>')
        for i, (k, v) in enumerate(cartouche[3:6]):
            lignes.append(f'<text x="{cx + 262}" y="{cy + 52 + i * 18}" class="cs">{escape(k)}</text>'
                          f'<text x="{cx + 312}" y="{cy + 52 + i * 18}" class="cb">{escape(v)}</text>')
        # symbole de projection européenne
        sx, sy = 30, H - 46
        sym = (f'<g stroke="{ENCRE}" stroke-width="1.2" fill="none"><path d="M{sx} {sy - 8}L{sx + 26} {sy - 14}V{sy + 14}L{sx} {sy + 8}Z"/>'
               f'<circle cx="{sx + 52}" cy="{sy}" r="14"/><circle cx="{sx + 52}" cy="{sy}" r="7"/></g>'
               f'<text x="{sx + 76}" y="{sy + 5}" class="cs">Projection européenne · cotes en mm</text>')
        corps = ''.join(self.el)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(aria)}" class="plan">'
                f'<style>{css}</style>{grille}<rect width="{W}" height="{H}" fill="{PAPIER}"/><rect width="{W}" height="{H}" fill="url(#gq)"/>'
                f'<rect x="6" y="6" width="{W - 12}" height="{H - 12}" fill="none" stroke="{ENCRE}" stroke-width="2"/>'
                f'{corps}{"".join(lignes)}{sym}</svg>')


def _fmt(v):
    v = round(v, 1)
    return (f'{v:.0f}' if abs(v - round(v)) < 1e-6 else f'{v:.1f}').replace('.', ',')
