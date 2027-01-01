# -*- coding: utf-8 -*-
"""Dessins de l'épisode 8 : chemin des charges, surface reprise par D2, charges par niveau, porte-à-faux. Valeurs lues dans resultats_structure.json."""
import json, os, plans
from dessin import *
import maison as m
ICI = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(ICI, 'resultats_structure.json')))
BL = '#2F5D8A'; BP = '#dfe9f3'; SABLE = '#e4dac8'; BET = '#eceeec'; BET2 = '#d5dad8'; BET3 = '#bcc4c3'
def puce(D, x, y, k, c=BL, r=15): D.circ(x, y, r, c, '#fff', 2, True); D.t(x, y-6/D.e, k, 17, '#fff', 600, brut=True)
def chemin():
    """vue en perspective simple : plancher, poutre, poteau, semelle, sol"""
    D = Dessin(-3.35, -5.0, 3.55, 4.35, 95); cx, cy = .42, .36
    P = lambda x, y, z: (x+cx*y, z+cy*y)
    def boite(x0, y0, z0, x1, y1, z1, f=BET, t=None, d=None, w=1.4):
        D.poly([P(x1, y0, z0), P(x1, y1, z0), P(x1, y1, z1), P(x1, y0, z1)], d or BET3, INK, w, join='round')
        D.poly([P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1)], t or '#f8f9f8', INK, w, join='round')
        D.poly([P(x0, y0, z0), P(x1, y0, z0), P(x1, y0, z1), P(x0, y0, z1)], f, INK, w, join='round')
    # sol et fouille
    D.rect(-3.35, -2.35, 3.55, -.18, '#f0e9db'); D.line(-3.35, -.18, 3.55, -.18, '#b9a888', 2)
    for i in range(26):
        x = -3.2+i*.265; D.circ(x, -2.15+.13*(i*7 % 5), .018, '#c9b893', 'none')
    boite(-.95, -.95, -1.5, .95, .95, -1.0)
    boite(-.125, -.125, -1.0, .125, .125, 2.66, BET2)
    # plancher nord (derrière la poutre)
    boite(-2.1, .1, 2.86, 2.1, 1.9, 3.06)
    # chaînage nord-sud puis poutre P2
    boite(-.1, -1.9, 2.66, .1, -.1, 2.96, BET2)
    boite(-2.1, -.1, 2.66, 2.1, .1, 3.06, BP, '#f3f7fb', '#b9cde0', 1.8)
    boite(-.125, -.125, 3.06, .125, .125, 3.66, BET2)
    # plancher sud à gauche, coupé : on voit les poutrelles et les entrevous
    x0, x1, y0 = -2.1, -.1, -1.9; boite(x0, y0, 2.86, x1, -.1, 3.06)
    k = x0+.14
    while k+.42 < x1: D.poly([P(k, y0, 2.875), P(k+.42, y0, 2.875), P(k+.38, y0, 3.0), P(k+.04, y0, 3.0)], '#fff', GR, 1); k += .6
    for i in range(3):      # poutrelles vues à travers le plancher
        xx = x0+.07+(i+1)*.6-.02; D.line(*P(xx, y0+.05, 3.06), *P(xx, -.15, 3.06), CL, 1.2, '6 5')
    # flèches
    for x, y in ((-1.75, -1.35), (-1.15, -1.35), (-1.9, 1.25), (-1.1, 1.25), (.5, 1.25), (1.3, 1.25)):
        X, Y = P(x, y, 3.06); D.fl(X, Y+.62, X, Y+.06, TC, 2.6)
    X0, Y0 = P(-.85, -1.55, 3.06); X1, Y1 = P(-.85, -.28, 3.06); D.fl(X0, Y0, X1, Y1, TC, 4)
    X0, Y0 = P(1.75, -.1, 2.86); X1, Y1 = P(.32, -.1, 2.86); D.fl(X0, Y0, X1, Y1, TC, 4)
    X0, Y0 = P(0, -.125, 2.25); D.fl(X0, Y0, X0, -.55, TC, 5)
    for i in range(7): x = -.95+.06+i*.297; X, Y = P(x, -.95, -1.5); D.fl(X, Y-.03, X+(x-0)*.13, Y-.44, TC, 2.4)
    puce(D, *P(-1.45, -1.62, 3.3), '1'); puce(D, *P(-.42, -1.25, 3.18), '2'); puce(D, 1.3, 2.42, '3'); puce(D, .42, 1.25, '4'); puce(D, 1.22, -1.28, '5'); puce(D, -1.72, -2.1, '6')
    L_ = [('1', 'La charge se pose sur le plancher.'), ('2', 'Les poutrelles la portent vers la poutre.'), ('3', 'La poutre la porte vers le poteau.'), ('4', 'Le poteau la descend, niveau après niveau.'), ('5', 'La semelle l’étale.'), ('6', 'Le sol la reçoit.')]
    for i, (k, t) in enumerate(L_): y = -2.72-i*.40; puce(D, -3.05, y, k); D.t(-2.78, y-.07, t, 20, INK, 400, 'start')
    return D
def surface():
    """ce que reprend le poteau D2 sur un plancher courant"""
    D = Dessin(5.6, -2.45, 15.95, 9.35, 68)
    D.rect(5.6, -.125, 15.325, 8.125, '#fbfaf7')
    k = 5.9
    while k < 15.1:
        D.line(k, 4.1, k, 7.9, CL, 1)
        if k < 11.3: D.line(k, .1, k, 3.9, CL, 1)
        k += .6
    for a, b, c, d in ((9.5, 4, 13.3, 6), (9.5, 2, 11.4, 4)): D.rect(a, b, c, d, '#f0c9b6', 'none', op=.85)
    for a, b, c, d in ((9.5, 4, 13.3, 6), (9.5, 2, 11.4, 4)):
        k = a+.05
        while k < c: D.line(k, b, k, d, '#d9a58c', 1); k += .3
    D.poly([(9.5, 2), (9.5, 6), (13.3, 6), (13.3, 4), (11.4, 4), (11.4, 2)], 'none', TC, 2.6, '9 6')
    D.rect(12.525, .125, 15.075, 3.485, '#f3f3f0', GR, 1)
    for i in range(9): y = 1.325+.27*i; D.line(12.525, y, 13.725, y, GR, 1); D.line(13.875, y, 15.075, y, GR, 1)
    D.rect(13.725, 1.325, 13.875, 3.485, '#fff', GR, 1)
    for x in (7.6, 11.4, 15.2): D.rect(x-.1, 0, x+.1, 8, BP, BL, 1)
    for y in (0, 4, 8): D.rect(5.6, y-.1, 15.2, y+.1, BP, BL, 1.2)
    D.rect(11.3, .1, 11.5, 3.9, MUR); D.rect(11.325, 4.1, 11.475, 7.9, '#8b959b')
    D.rect(11.4, 3.485, 15.2, 3.685, '#e3a98f', TC, 1.4)
    for x in (7.6, 11.4, 15.2):
        for y in (0, 4, 8): D.rect(x-.14, y-.14, x+.14, y+.14, '#0d0f10')
    D.circ(11.4, 4, .42, 'none', ACI, 4)
    for x, l in ((7.6, 'C'), (11.4, 'D'), (15.2, 'E')): D.line(x, 8.15, x, 8.5, GR, 1); D.circ(x, 8.8, 18, '#fff', INK, 1.4, True); D.t(x, 8.71, l, 18, INK, 600)
    D.fl(13.1, 2.85, 13.1, 3.44, TC, 4); D.fl(14.5, 2.85, 14.5, 3.44, TC, 4); D.fl(12.6, 3.585, 11.62, 3.585, TC, 4)
    D.et(9.45, 7.05, 'plancher repris', 20, TC); D.et(9.45, 6.6, '11,4 m²', 20, TC); D.et(13.8, 1.85, 'escalier', 20, INK); D.et(9.72, .95, 'mur de 20 cm', 20, INK, an='middle'); D.fl(10.72, 1.03, 11.24, 1.03, INK, 2)
    D.et(13.35, 6.95, 'mur de 15 cm', 20, INK); D.fl(12.35, 7.03, 11.55, 7.03, INK, 2); D.et(10.1, 4.75, 'D2', 24, ACI); D.fl(10.45, 4.68, 11.0, 4.28, ACI, 2.4); D.et(14.45, 4.35, 'poutre PH', 20, TC); D.fl(14.2, 4.28, 13.9, 3.75, TC, 2)
    y = -.75
    for c, t in (('#f0c9b6', 'Plancher : 3 quarts de 15,2 m²'), (MUR, 'Un mur de 20 cm et un mur de 15 cm posés sur l’axe D'), ('#e3a98f', 'Une part de l’escalier, apportée par la poutre PH')):
        D.rect(5.9, y-.13, 6.25, y+.22, c, INK, 1.2); D.t(6.5, y-.06, t, 20, INK, 400, 'start'); y -= .62
    return D
def niveaux():
    """charges de service G + Q par niveau sur D2, BAEL 91"""
    rows = R['descente']['BAEL']['D2']['rows']; D = Dessin(0, 0, 7.2, 7.5, 100)
    col = [('plancher et poutre P2', BL, lambda r: r['P2_G']+r['P2_Q']), ('murs', MUR, lambda r: r['mur']), ('escalier', TC, lambda r: r['esc_G']+r['esc_Q']), ('chaînage et poteau', '#aab2b8', lambda r: r['chainage']+r['poteau'])]
    k = 4.15/180; x0 = 1.45; cum = 0; ys = (5.75, 4.05, 2.35); noms = ('Toit', 'Plancher\ndu R+2', 'Plancher\ndu R+1')
    for r, y, nom in zip(rows, ys, noms):
        x = x0; tot = sum(f(r) for _, _, f in col); cum += tot
        for j, (_, c, f) in enumerate(col):
            v = f(r)
            if v <= 0: continue
            D.rect(x, y, x+v*k, y+.72, c, '#fff', 2); 
            if v*k > .36: D.t(x+v*k/2, y+.28, n(v, 0), 18, '#fff', 600, brut=True)
            x += v*k
        D.t(.12, y+(.28 if '\n' not in nom else .42), nom, 18, INK, 600, 'start'); D.t(x+.1, y+.28, n(tot, 0)+' kN', 20, INK, 600, 'start')
        if y > 2.4: D.fl(6.75, y+.36, 6.75, y-.95, ACI, 3)
        else: D.fl(6.75, y+.36, 6.75, 1.62, ACI, 3)
    D.t(6.75, 6.6, 'cumul', 18, ACI, 600)
    c = 0
    for r, y in zip(rows, ys): c += sum(f(r) for _, _, f in col); D.et(6.72, y+.5, n(c, 0), 20, ACI)
    D.rect(x0, 1.28, 7.05, 1.3, INK); D.t(x0, .92+.02, 'Au pied du poteau : '+n(cum, 0)+' kN, soit environ 50 tonnes', 20, ACI, 600, 'start') if 0 else None
    D.et(3.6, 1.42, 'Au pied du poteau : '+n(cum, 0)+' kN', 22, ACI); 
    for i, (t, c, _) in enumerate(col): X = .15+(i % 2)*3.6; Y = .78-(i//2)*.42; D.rect(X, Y-.03, X+.26, Y+.23, c); D.t(X+.38, Y+.02, t, 18, INK, 400, 'start')
    D.t(.12, 7.1, 'Poteau D2 : ce que chaque niveau ajoute', 22, INK, 600, 'start'); return D
def consoles():
    """balcon et casquette : où mettre l'acier"""
    D = Dessin(0, 0, 7.2, 6.5, 100); e = 2.0
    D.t(.15, 6.1, 'Balcon, 1,20 m', 21, INK, 600, 'start'); y = 4.35; h = .18*e; L_ = 1.2*e; xm = 3.3
    D.rect(xm-.02, y-.2*e-.22, xm+.25*e, y+h*.0, BET2, INK, 1.6); D.rect(xm-L_, y, xm, y+h, BET, INK, 1.8); D.rect(xm, y-.02*e, xm+3.3, y+h, BET, INK, 1.8); D.rect(xm, y-.2*e-.22, xm+.25*e, y-.02*e, BET2, INK, 1.6) if 0 else None
    for i in range(6): D.rect(xm+.62+i*.45, y-.04, xm+.62+i*.45+.43, y+.26, '#fff', GR, 1)
    D.poly([(xm-L_+.06, y+.12), (xm-L_+.06, y+h-.06), (xm+2.0, y+h-.06)], 'none', ACI, 5, None, False, join='round'); D.fl(1.9, y+1.0, 1.9, y+h+.02, TC, 3.4); D.fl(1.2, y+1.0, 1.2, y+h+.02, TC, 3.4); D.fl(2.6, y+1.0, 2.6, y+h+.02, TC, 3.4)
    D.t(3.6, y+.95, 'acier en haut, prolongé', 19, ACI, 600, 'start'); D.t(3.6, y+.68, 'dans le plancher', 19, ACI, 600, 'start'); D.fl(4.3, y+.62, 4.15, y+h-.02, ACI, 1.8)
    D.cote(xm-L_, y-.32, xm, y-.32, '1,20 m', k=18, cote_txt=-1); D.t(xm+.72, y-.42, 'poutre P1', 18, GR, 400, 'start')
    D.line(.15, 3.35, 7.05, 3.35, CL, 1.2)
    D.t(.15, 2.9, 'Casquette nord, 0,80 m', 21, INK, 600, 'start'); xm = 4.2; z = .95; h = .10*e; L_ = .8*e
    D.rect(1.2, z+.56*e, xm-.25*e+.25*e, z+.76*e, BET, INK, 1.6) if 0 else None
    D.rect(xm-.5, z-.1*e, xm, z+.56*e+.2*e, BET2, INK, 1.6); D.rect(.4, z+.36*e+.2*e, xm-.5, z+.76*e, BET, INK, 1.6); D.rect(xm, z, xm+L_, z+h, BET, INK, 1.8)
    for i in range(7): D.rect(.42+i*.45, z+.56*e, .42+i*.45+.43, z+.56*e+.3, '#fff', GR, 1)
    D.poly([(xm+L_-.06, z+.05), (xm+L_-.06, z+h-.05), (xm-.42, z+h-.05), (xm-.42, z+.95)], 'none', ACI, 5, None, False, join='round')
    D.fl(xm+.5, z+.95, xm+.5, z+h+.02, TC, 3.4); D.fl(xm+1.2, z+.95, xm+1.2, z+h+.02, TC, 3.4); D.cote(xm, z-.22, xm+L_, z-.22, '0,80 m', k=18, cote_txt=-1)
    D.rect(xm-.28, .3, xm-.22, z-.1*e, '#dfeaee', GR, 1.2); D.t(xm-.72, .48, 'fenêtre', 18, GR, 400, 'end'); D.fl(xm-.66, .54, xm-.32, .54, GR, 1.6); D.t(.5, z+.25, 'acier ancré', 19, ACI, 600, 'start'); D.t(.5, z-.02, 'dans la poutre', 19, ACI, 600, 'start'); D.fl(2.15, z+.16, xm-.48, z+.2, ACI, 1.8)
    return D
FIG = {'ep08-chemin-des-charges': (chemin, '', 'Vue en perspective d’un plancher, d’une poutre, d’un poteau et d’une semelle : des flèches montrent la charge qui descend jusqu’au sol', '', None),
 'ep08-surface-d2': (surface, '', 'Plan de la maison autour du poteau D2 : la surface de plancher reprise, les deux murs et la poutre palière de l’escalier', '', None),
 'ep08-charges-par-niveau': (niveaux, '', 'Diagramme en barres des charges apportées au poteau D2 par le toit, le plancher du R+2 et le plancher du R+1', '', None),
 'ep08-porte-a-faux': (consoles, '', 'Coupes du balcon de 1,20 m et de la casquette nord de 0,80 m, avec les barres d’acier placées en haut', '', None)}
TR = {'La charge se pose sur le plancher.': 'The load lands on the floor.', 'Les poutrelles la portent vers la poutre.': 'The ribs carry it to the beam.', 'La poutre la porte vers le poteau.': 'The beam carries it to the column.', 'Le poteau la descend, niveau après niveau.': 'The column takes it down, level by level.', 'La semelle l’étale.': 'The footing spreads it.', 'Le sol la reçoit.': 'The ground receives it.',
 'plancher repris': 'floor carried', 'escalier': 'staircase', 'mur de 20 cm': '20 cm wall', 'mur de 15 cm': '15 cm wall', 'poutre PH': 'beam PH', 'Plancher : 3 quarts de 15,2 m²': 'Floor: three quarters of 15.2 m²', 'Un mur de 20 cm et un mur de 15 cm posés sur l’axe D': 'A 20 cm wall and a 15 cm wall on gridline D', 'Une part de l’escalier, apportée par la poutre PH': 'A share of the stairs, brought by beam PH',
 'plancher et poutre P2': 'floor and beam P2', 'murs': 'walls', 'chaînage et poteau': 'tie beam and column', 'Toit': 'Roof', 'Plancher\ndu R+2': 'Second\nfloor', 'Plancher\ndu R+1': 'First\nfloor', 'cumul': 'total', 'Poteau D2 : ce que chaque niveau ajoute': 'Column D2: what each level adds', 'Au pied du poteau : 527 kN': 'At the foot of the column: 527 kN',
 'Balcon, 1,20 m': 'Balcony, 1.20 m', 'acier en haut, prolongé': 'steel at the top, running', 'dans le plancher': 'on into the floor', 'poutre P1': 'beam P1', 'Casquette nord, 0,80 m': 'North canopy, 0.80 m', 'fenêtre': 'window', 'acier ancré': 'steel anchored', 'dans la poutre': 'in the beam'}
TR.update({f[2]: t for f, t in zip(FIG.values(), ('Perspective view of a floor, a beam, a column and a footing: arrows show the load travelling down to the ground', 'Plan of the house around column D2: the floor area it carries, the two walls and the landing beam of the staircase', 'Bar chart of the loads brought to column D2 by the roof, the second floor and the first floor', 'Sections through the 1.20 m balcony and the 0.80 m north canopy, with the steel bars placed at the top'))})
if __name__ == '__main__': plans.sortir(FIG, os.path.join(ICI, '..', 'assets', 'figures'), tr=TR, pdf=False)
