# -*- coding: utf-8 -*-
"""Dessins de l'épisode 6 : coupe cotée de l'escalier, une marche et la règle de Blondel, fenêtre de secours, garde-corps."""
import os, math, plans
from dessin import *
import maison as m
OKC = '#2f7466'; S = m.ST; H = m.H; y1, y2, yn, h, g = S['y1'], S['y2'], S['yn'], S['h'], S['g']; EP = .15/math.cos(math.atan(h/g))   # épaisseur verticale de la paillasse de 15 cm
def cot(D, x0, y0, x1, y1_, txt, c=OKC, k=20, w=2.6, dx=0, dy=0, pos=.5, f='#fff'):
    D.line(x0, y0, x1, y1_, c, w); d = 6/D.e
    for x, y in ((x0, y0), (x1, y1_)): D.line(x-d, y-d, x+d, y+d, c, w)
    D.et(x0+(x1-x0)*pos+dx, y0+(y1_-y0)*pos-.36*k/D.e+dy, txt, k, c, 600, f, pad=5)
def volee1(z, pied=False):
    """première volée, du palier d'étage (z) au palier de repos (z + 1,53)"""
    p = [(y2, z)]; y, q = y2, z
    for i in range(9):
        q += h; p.append((y, q))
        if i < 8: y -= g; p.append((y, q))
    return p+[(.125, q), (.125, q-.18), (y1, q-.18), (y1, q+h-.17-EP)]+([(y2-EP*g/h, z)] if pied else [(y2, z-EP)])
def volee2(z):
    p = [(y1, z)]; y, q = y1, z
    for i in range(9):
        q += h; p.append((y, q))
        if i < 8: y += g; p.append((y, q))
    return p+[(y2, z+8*h-EP), (y1, z-EP)]
def coupe():
    e = 112; D = Dessin(-.95, -.95, 6.35, 5.15, e)
    D.rect(-.95, -.55, 6.35, -.15, '#e4dac8'); D.rect(-.125, -.15, 6.35, 0, MUR)
    D.rect(y2, H-.2, 6.35, H, MUR); D.rect(y2, H-.4, y2+.2, H-.2, MUR); D.rect(3.9, H-.4, 4.1, H-.2, MUR); D.rect(yn, 0, yn+.1, H-.2, '#9aa4aa'); D.rect(yn, H, yn+.1, 5.15, '#9aa4aa')
    D.rect(-.125, 0, .125, .9, MUR); D.rect(-.125, 2.66, .125, H+.25, MUR); D.rect(-.36, -.15, -.22, .9, TC); z = .9
    while z < 5.1: D.rect(-.36, z, -.22, z+.05, TC); z += .18
    D.poly(volee2(1.53), '#e6e2d8', INK, 1.4);
    D.poly(volee1(0, True), MUR); D.poly(volee1(H), MUR)
    D.poly([(y2, h+1.0), (y1, 1.53+1.0)], 'none', INK, 3.5, None, False); [D.line(y2-i*g-.1, (i+1)*h, y2-i*g-.1, (i+1)*h+1.0+.1*h/g, INK, 1.3) for i in range(8)]
    plans.perso(D, 4.6, 0, 1); plans.perso(D, .72, 1.53, 1)
    a = 2.27; n0 = h+(y2-a)*h/g; cot(D, a, n0, a, n0+H-h-EP, '2,71', k=25, pos=.66); D.t(a-.14, n0+2.22, 'hauteur\nlibre', 20, OKC, 600, 'end', halo=True)
    cot(D, y2+.1, .05, y2+.1, H-.4, '2,61', OKC, 22, pos=.6); cot(D, 5.85, 0, 5.85, H, '3,06', TC, 23); D.t(5.85, 3.35, '18 marches', 19, TC, 600, halo=True)
    cot(D, .125, -.72, y1, -.72, '1,20', TC, 20); cot(D, y1, -.72, y2, -.72, '8 × 0,27 = 2,16', TC, 20); cot(D, y2, -.72, yn, -.72, '1,77', TC, 20)
    D.et(.72, 1.02, 'repos +1,53', 18, TC) ; D.t(4.35, 3.35, 'palier', 20, INK, 600, halo=True) ; D.t(.74, .42, 'rangement', 18, INK, 600)
    D.t(-.29, -.45, 'claustra', 18, TC, 600)
    return D
def marche():
    e = 640; D = Dessin(-.2, -.35, .91, .78, e); P = [(-.2, 0), (0, 0)]; x = z = 0
    for i in range(3): z += h; P.append((x, z)); x += g; P.append((x, z))
    P = P[:-1]+[(.91, z), (.91, z-.13)]; D.poly(P+[(.91, .36), (.37, -.0), (.37, -.05), (-.2, -.05)], '#e0d9cb', 'none') ; D.poly(P[:-1], 'none', INK, 5, None, False)
    k = 24
    cot(D, .0, h+.035, g, h+.035, 'g = 27', TC, k, dy=.033);
    cot(D, -.085, 0, -.085, h, 'h = 17', TC, k)
    D.t(.355, .70, '2 × 17 + 27 = 61 cm', 30, INK, 600); D.t(.355, .655, 'deux hauteurs et un giron : un pas', 20, GR, 400)
    X = lambda c: -.1+(c-56)*.0765; zz = -.22
    D.rect(X(56), zz, X(68), zz+.035, '#e7eaec', GR, 1, rx=8); D.rect(X(60), zz, X(64), zz+.035, '#b9d8cd', OKC, 1.5); D.t(X(62), zz+.058, 'confort : 60 à 64', 20, OKC, 600)
    c, col = 61, TC; D.poly([(X(c), zz-.005), (X(c)-.016, zz-.04), (X(c)+.016, zz-.04)], col); D.t(X(c), zz-.08, 'notre escalier : 61', 21, col, 600)
    for c in (56, 64, 68): D.t(X(c), zz-.035, str(c), 18, GR)
    return D
def secours():
    e = 150; D = Dessin(-.35, -.35, 4.55, 3.15, e); D.rect(-.35, 0, 4.55, 2.81, '#f4efe6'); D.rect(-.35, -.35, 4.55, 0, '#d9cfc0'); D.line(-.35, 0, 4.55, 0, INK, 3); D.rect(-.35, 2.81, 4.55, 3.15, MUR)
    x0, z0, W_, H_ = 1.0, .95, 1.8, 1.45; D.rect(x0-.06, z0-.06, x0+W_+.06, z0+H_+.06, '#fff', INK, 2); D.rect(x0, z0, x0+W_, z0+H_, '#dbe8ee', INK, 2)
    D.poly([(x0, z0), (x0-.42, z0-.13), (x0-.42, z0+H_+.13), (x0, z0+H_)], '#c3d6df', INK, 2, op=.9); D.rect(x0+.9, z0, x0+1.8, z0+H_, '#c9dbe3', INK, 3)
    for i in range(1, 7): D.line(x0+.9+i*.9/7, z0, x0+.9+i*.9/7, z0+H_, GR, 2.4)
    for zz in (.35, 1.1): D.line(x0+.9, z0+zz, x0+1.8, z0+zz, GR, 2.4)
    a = x0+.2; D.rect(a, z0+.02, a+.51, z0+.63, '#b9d8cd', OKC, 3, '8 5'); D.t(a+.255, z0+.37, '0,51', 19, OKC, 600); D.t(a+.255, z0+.16, '× 0,61', 19, OKC, 600)
    cot(D, x0, z0+1.2, x0+.9, z0+1.2, '0,90', TC, 21, f='#dbe8ee'); D.t(x0+.45, z0+.82, 'libre', 20, TC, 600)
    cot(D, 3.2, 0, 3.2, z0, '0,95', TC, 22); D.line(x0+W_+.1, z0, 3.3, z0, TC, 1.4); cot(D, 3.2, z0, 3.2, z0+H_, '1,45', TC, 22); D.line(x0+W_+.1, z0+H_, 3.3, z0+H_, TC, 1.4)
    D.line(-.35, 1.12, x0-.5, 1.12, OKC, 2.4, '9 6'); D.t(-.3, 1.2, '1,12', 20, OKC, 600, 'start'); D.t(-.3, .82, 'au plus', 18, OKC, 600, 'start')
    plans.perso(D, 4.0, 0, 1); D.t(1.9, .42, 'grille qui s’ouvre de l’intérieur', 20, INK, 600); D.line(2.5, .55, 2.45, .93, INK, 1.6)
    return D
def garde():
    e = 118; D = Dessin(0, 0, 6.1, 7.15, e)
    def cadre(x, y, t, s, c=INK): D.rect(x, y, x+2.9, y+3.4, '#fbfaf6', CL, 1.6, rx=10); D.t(x+.15, y+3.08, t, 21, c, 600, 'start'); D.t(x+.15, y+2.84, s, 18, GR, 400, 'start')
    def mur(x, z, a, b): D.rect(x, z+a, x+.2, z+b, MUR)
    Zs = .55
    # 1 chambre 1 : allège 0,95
    x, y = .1, 3.65; cadre(x, y, 'Chambre 1', 'allège 0,95 : rien à ajouter'); z = y+.3; w = x+1.9
    D.rect(x+.1, z-.16, w+.2, z, MUR); mur(w, z, -.16, .95); D.rect(w+.07, z+.95, w+.13, z+2.4, '#bcd3dc', GR, 1); plans.perso(D, x+.95, z, .98); cot(D, w-.28, z, w-.28, z+.95, '0,95', OKC, 21)
    # 2 cuisine aux étages
    x, y = 3.1, 3.65; cadre(x, y, 'Cuisine, aux étages', 'baie jusqu’au sol', ACI); z = y+.3; w = x+1.65
    D.rect(x+.1, z-.16, w+.2, z, MUR); D.rect(w+.07, z, w+.13, z+2.4, '#bcd3dc', GR, 1); plans.perso(D, x+.7, z, .98)
    D.line(w+.3, z-.1, w+.3, z+1.0, TC, 5); D.line(w+.22, z+1.0, w+.38, z+1.0, TC, 8, cap='round'); cot(D, w+.62, z, w+.62, z+1.0, '1,00', TC, 21); D.t(w+.72, z+1.2, 'proposé', 19, TC, 600)
    # 3 balcon
    x, y = .1, .1; cadre(x, y, 'Balcon', 'barreaux : moins de 10 cm'); z = y+.3; w = x+2.55
    D.rect(x+.1, z-.16, w+.1, z, MUR); q = x+1.0
    while q < w: D.line(q, z+.06, q, z+.97, INK, 2); q += .095
    D.line(x+.95, z+1.0, w+.05, z+1.0, INK, 6, cap='round'); D.line(x+.95, z+.06, w+.05, z+.06, INK, 3); plans.perso(D, x+.55, z, .98); D.et(x+1.75, z+1.12, '1,00', 21, OKC)
    # 4 palier de repos
    x, y = 3.1, .1; cadre(x, y, 'Palier de repos', 'devant le claustra', ACI); z = y+.3; w = x+1.75
    D.rect(x+.1, z-.16, w, z, MUR); mur(w, z, 1.13, 1.78); D.rect(w+.06, z-.16, w+.14, z+1.13, '#e9eff1', GR, .8); q = z-.16
    while q < z+2.3: D.rect(w+.42, q, w+.56, q+.05, TC); q += .18
    plans.perso(D, x+.6, z, .98); D.line(w-.1, z, w-.1, z+1.0, TC, 5); D.line(w-.18, z+1.0, w-.02, z+1.0, TC, 8, cap='round'); cot(D, w-.4, z, w-.4, z+1.0, '1,00', TC, 21); D.t(w-.35, z+1.2, 'à ajouter', 19, TC, 600)
    return D
FIG = {'ep06-escalier': (coupe, '', 'Coupe cotée de l’escalier : palier de repos 1,20 m, volée de 8 girons, palier d’étage 1,77 m, hauteur libre 2,71 m', '', None),
       'ep06-marche': (marche, '', 'Une marche de 17 cm et un giron de 27 cm : 2 fois 17 plus 27 font 61 cm, dans la plage de confort de 60 à 64 cm', '', None),
       'ep06-secours': (secours, '', 'Fenêtre de la chambre 1 vue de l’intérieur : un vantail ouvert laisse 0,90 m sur 1,45 m, allège à 0,95 m', '', None),
       'ep06-garde-corps': (garde, '', 'Quatre cas de protection contre les chutes : chambre, cuisine aux étages, balcon, palier de repos', '', None)}
TR = {'hauteur\nlibre': 'headroom', '18 marches': '18 risers', 'repos +1,53': 'half landing', 'palier': 'landing', 'rangement': 'storage', 'claustra': 'screen', 'h = 17': 'r = 17', 'g = 27': 'g = 27', '2 × 17 + 27 = 61 cm': '2 × 17 + 27 = 61 cm', 'deux hauteurs et un giron : un pas': 'two risers and one going: one stride',
      'confort : 60 à 64': 'comfort: 60 to 64', 'notre escalier : 61': 'our staircase: 61', 'libre': 'clear', 'au plus': 'at most', 'grille qui s’ouvre de l’intérieur': 'grille that opens from inside', 'allège 0,95 : rien à ajouter': '0.95 sill: nothing to add', 'Cuisine, aux étages': 'Kitchen, upper floors', 'baie jusqu’au sol': 'glazing down to the floor',
      'proposé': 'proposed', 'Balcon': 'Balcony', 'barreaux : moins de 10 cm': 'balusters: under 10 cm', 'Palier de repos': 'Half landing', 'devant le claustra': 'behind the screen', 'à ajouter': 'to add',
      FIG['ep06-escalier'][2]: 'Dimensioned staircase section: 1.20 m half landing, flight of 8 goings, 1.77 m landing, 2.71 m headroom', FIG['ep06-marche'][2]: 'A 17 cm riser and a 27 cm going: twice 17 plus 27 makes 61 cm, within the 60 to 64 cm comfort range',
      FIG['ep06-secours'][2]: 'Bedroom 1 window seen from inside: one open casement leaves 0.90 m by 1.45 m, sill at 0.95 m', FIG['ep06-garde-corps'][2]: 'Four cases of protection against falls: bedroom, kitchen on the upper floors, balcony, half landing'}
if __name__ == '__main__': plans.sortir(FIG, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'figures'), tr=TR, pdf=False)
