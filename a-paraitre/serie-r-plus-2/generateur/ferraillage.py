# -*- coding: utf-8 -*-
"""Dessins de ferraillage : poutre P2 sur le poteau B2, poteau D2, semelle D2 (version Eurocode 2 ; les sections BAEL sont dessinées à côté)."""
import json, os
import dessin as ds
from dessin import *
BET = '#eef0ee'
R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resultats_structure.json')))
def bar(D, P, d, c=ACI): D.poly(P, 'none', c, max(d*.001*D.e, 2), None, False, join='round')
def section_poutre(D, x, y, haut, bas, titre, sous, e=.006, c_=.03, k=1.0):
    """coupe transversale 20 x 40 posée au point bas (x, y) ; haut et bas : listes de diamètres en mm"""
    D.rect(x, y, x+.2, y+.4, BET, INK, 2); a = c_+.003; D.rect(x+a, y+a, x+.2-a, y+.4-a, 'none', EAU, max(6e-3*D.e, 2), rx=5); D.line(x+a+.005, y+.4-a-.004, x+a+.04, y+.4-a-.04, EAU, 2)
    for L_, yy, s in ((haut, y+.4, -1), (bas, y, 1)):
        for i, d in enumerate(L_):
            r = d/2000; x0 = x+c_+.006+L_[0]/2000; x1 = x+.2-c_-.006-L_[-1]/2000; xx = x0+(x1-x0)*i/max(len(L_)-1, 1); D.circ(xx, yy+s*(c_+.006+r), r, ACI, ACI, .5)
    D.t(x+.1, y+.47, titre, 15, INK, 600); D.t(x+.1, y+.44, sous, 12, GR) if sous else None
def txt(L_):
    d = sorted(set(L_), reverse=True); return ' + '.join(f'{L_.count(p)} HA{p}' for p in d)
def poutre():
    E = R['P2']['etage']['EC2']; B = R['P2']['etage']['BAEL']; hb, bb = E['MA_ch'][2], E['MT_ch'][2]; hB, bB = B['MA_ch'][2], B['MT_ch'][2]
    o = lambda l: sorted(l, reverse=True) if len(l) < 3 else [max(l), min(l), max(l)]
    D = Dessin(-2.35, -1.3, 2.55, .95, 260); s = E['cadres']['s']/100
    D.rect(-2.2, -.4, 2.2, 0, BET, INK, 1.6); D.rect(-.125, -.72, .125, -.4, BET, INK, 1.6); D.rect(-.125, 0, .125, .22, BET, INK, 1.6)
    for x in (-2.2, 2.2): D.line(x, -.46, x, .06, '#fff', 5); D.line(x, -.46, x, .06, GR, 1.2, '7 5')
    for sg in (-1, 1):
        x = .125+.05
        while x < 2.17:
            D.line(sg*x, -.37, sg*x, -.03, EAU, 2); x += s if x < 1.325 else .20
    bar(D, [(-2.2, -.044), (2.2, -.044)], 10, '#c9857f'); bar(D, [(-1.6, -.052), (1.6, -.052)], hb[0])
    bar(D, [(-2.2, -.355), (.10, -.355)], bb[0]); bar(D, [(-.10, -.338), (2.2, -.338)], bb[0])
    D.fl(.72, .2, .62, -.045, ACI, 1.4); D.t(.75, .23, f'{txt(hb)}, 1,60 m de chaque côté de l’axe', 15, ACI, 600, 'start')
    D.fl(-.95, .2, -1.95, -.04, '#b36b64', 1.4); D.t(-.92, .23, '2 HA10 de montage', 14, '#b36b64', 600, 'end' if 0 else 'middle')
    D.fl(-1.3, -.6, -1.15, -.36, ACI, 1.4); D.t(-1.3, -.68, f'{txt(bb)} en bas', 15, ACI, 600)
    D.fl(1.25, -.6, 1.12, -.3, EAU, 1.4); D.t(1.25, -.68, f'cadres HA6 : {round(s*100)} cm, puis 20 cm au milieu', 15, EAU, 600)
    D.line(0, -.85, 0, .42, GR, 1, '9 4 2 4'); D.circ(0, .54, 17, '#fff', INK, 1.3, True); D.t(0, .518, 'B', 16, INK, 600); D.cote(0, .36, 1.6, .36, '1,60'); D.cote(-1.6, .36, 0, .36, '1,60')
    D.t(-2.3, .84, 'Poutre P2 sur le poteau B2', 22, INK, 600, 'start'); D.t(-2.3, .74, 'Plancher du R+1 et du R+2, béton C25/30, acier B500B, enrobage 3 cm', 14, GR, 400, 'start')
    section_poutre(D, -1.95, -1.25, [10, 10], o(bb), 'Milieu de travée', None); section_poutre(D, -1.25, -1.25, hb, [bb[0]]*2, 'Sur appui', None); D.t(-1.5 if 0 else -2.2, -1.05, 'EC2', 16, '#2F5D8A', 600)
    section_poutre(D, .75, -1.25, [10, 10], o(bB), 'Milieu de travée', None); section_poutre(D, 1.45, -1.25, o(hB), [bB[0]]*2, 'Sur appui', None); D.t(.48, -1.05, 'BAEL', 16, '#A2492F', 600)
    D.t(-1.70 if 0 else -.98, -1.06, txt(hb), 13, ACI, 600, 'start'); D.t(1.70, -1.06, txt(hB), 13, ACI, 600, 'start'); D.t(-.98, -1.14, f"cadres {E['cadres']['s']} cm", 12.5, EAU, 400, 'start'); D.t(1.70, -1.14, f"cadres {B['cadres']['s']} cm", 12.5, EAU, 400, 'start')
    return D
def poteau():
    P = R['poteau']; st = P['EC2']['st']/100; serre = .14
    D = Dessin(-1.15, -.75, 2.75, 4.15, 190); D.rect(-.9, 2.66, .9, 3.06, BET, INK, 1.6); D.rect(-.125, 0, .125, 2.66, BET, INK, 1.8); D.rect(-.125, 3.06, .125, 3.66, BET, INK, 1.8); D.rect(-.5, -.45, .5, 0, BET, INK, 1.6) if 0 else None
    D.rect(-.9, -.45, .9, -.05, BET, INK, 1.4); D.rect(-.125, -.6, .125, 0, BET, INK, 1.6); D.line(-.9, 0, .9, 0, GR, 1.4)
    for s in (-1, 1): bar(D, [(s*.083, .0), (s*.083, 3.62)], 12); bar(D, [(s*.068, -.6), (s*.068, .60)], 12, '#c9857f')
    z = .05; n_ = 0
    while z < 2.64:
        D.line(-.092, z, .092, z, EAU, 2.2); z += serre if (z < .60 or z > 2.18) else st; n_ += 1
    for z in (2.74, 2.86, 2.98): D.line(-.092, z, .092, z, EAU, 2.2)
    for z in (3.12, 3.26, 3.40, 3.54): D.line(-.092, z, .092, z, EAU, 2.2)
    D.cote(-.42, 0, -.42, .60, '0,60'); D.cote(-.42, .60, -.42, 2.2, '1,60'); D.cote(-.42, 2.2, -.42, 2.66, '0,46'); D.cote(-.78, 0, -.78, 2.66, '2,66 sous poutre')
    D.fl(.62, .33, .10, .30, '#b36b64', 1.4); D.t(.66, .30, 'attentes, recouvrement 60 cm', 14, '#b36b64', 600, 'start'); D.fl(.62, 1.45, .10, 1.42, ACI, 1.4); D.t(.66, 1.42, '4 HA12, un dans chaque angle', 15, ACI, 600, 'start')
    D.fl(.62, 1.9, .10, 1.9 if 0 else 1.88, EAU, 1.4); D.t(.66, 1.86, f'cadres HA6 tous les {round(st*100)} cm', 15, EAU, 600, 'start'); D.t(.66, 1.74, 'resserrés à 14 cm en pied et en tête', 13, EAU, 400, 'start')
    D.t(1.0, 2.84, 'poutre P2', 14, GR, 400, 'start'); D.t(1.0, -.28, 'longrine 20 × 40', 14, GR, 400, 'start'); D.t(-1.1, 3.95, 'Poteau D2', 22, INK, 600, 'start'); D.t(-1.1, 3.79, 'rez-de-chaussée, 25 × 25, Eurocode 2', 14, GR, 400, 'start')
    k = 2.6; x, y = 1.9, .62; c = .25*k; D.rect(x, y, x+c, y+c, BET, INK, 2); a = .033*k; D.rect(x+a, y+a, x+c-a, y+c-a, 'none', EAU, 4, rx=6); D.line(x+a+.02, y+c-a-.02, x+a+.12, y+c-a-.12, EAU, 3)
    for u in (.042*k, c-.042*k):
        for v in (.042*k, c-.042*k): D.circ(x+u, y+v, .006*k, ACI, ACI, 1)
    D.cote(x, y-.1, x+c, y-.1, '25 cm', cote_txt=-1); D.t(x+c/2, y+c+.06, 'Coupe', 15, INK, 600); return D
def semelle():
    S = R['semelles']['EC2']; A, h, nb = S['A'], S['h'], S['nb']; D = Dessin(-1.5, -1.95, 5.3, .95, 185); a = A/2
    D.rect(-a-.1, -1.60, a+.1, -1.5, '#d8d2c4', GR, 1); D.rect(-a, -1.5, a, -1.5+h, BET, INK, 1.8); D.rect(-.125, -1.5+h, .125, .25, BET, INK, 1.8); D.rect(-a-.3, -.45, -.125, -.05, BET, INK, 1.3); D.rect(.125, -.45, a+.3, -.05, BET, INK, 1.3); D.line(-1.4, 0, -.125, 0, GR, 1.4); D.line(.125, 0, 1.4, 0, GR, 1.4)
    bar(D, [(-a+.05, -1.28), (-a+.05, -1.444), (a-.05, -1.444), (a-.05, -1.28)], 12)
    for i in range(nb): D.circ(-a+.05+(A-.1)*i/(nb-1), -1.431, .0075, ACI, ACI, 1)
    for s in (-1, 1): bar(D, [(s*.28, -1.415), (s*.083, -1.415), (s*.083, .25)], 12, '#b36b64')
    for z in (-1.3, -1.1, -.9, -.7, -.5, -.3, -.1): D.line(-.092, z, .092, z, EAU, 2.2)
    for y in (-.41, -.09): bar(D, [(-a-.3, y), (a+.3, y)], 12)
    D.cote(-a, -1.72, a, -1.72, n(A), cote_txt=-1); D.cote(-1.22, -1.5, -1.22, -1.5+h, n(h)); D.t(1.15, -1.30, f'{nb} HA12 dans chaque sens', 15, ACI, 600, 'start'); D.t(1.15, -1.42, 'un tous les 18,5 cm, enrobage 5 cm', 13, GR, 400, 'start'); D.t(1.15, -1.56, 'béton de propreté, 10 cm', 13, GR, 400, 'start'); D.t(.25, -.74, 'attentes du poteau, 4 HA12', 14, '#b36b64', 600, 'start'); D.t(1.32, -.28, 'longrine, file D : 2 HA12 en haut et en bas', 13.5, INK, 400, 'start')
    D.t(-1.4, .74, f'Semelle D2, {n(A)} × {n(A)} × {n(h)}', 22, INK, 600, 'start'); D.t(-1.4, .58, 'Eurocode 2, sol à 0,20 MPa, fond à -1,50 m', 14, GR, 400, 'start'); D.t(-1.4, .12, 'Coupe', 15, INK, 600, 'start')
    x, y = 4.25, -.55; k = .98; q = a*k; D.rect(x-q, y-q, x+q, y+q, BET, INK, 1.8)
    for i in range(nb): u = -q+.05+(2*q-.1)*i/(nb-1); D.line(x+u, y-q+.05, x+u, y+q-.05, ACI, 2.2); D.line(x-q+.05, y+u, x+q-.05, y+u, ACI, 2.2)
    D.rect(x-.125, y-.125, x+.125, y+.125, '#0d0f10'); D.t(x-q, y+q+.07, 'Vue de dessus', 15, INK, 600, 'start'); return D
DES = {'F09-ferraillage-poutre': (poutre, 'S03', 'Ferraillage de la poutre P2', 'Appui B2 et milieu de travée', None), 'F10-ferraillage-poteau': (poteau, 'S04', 'Ferraillage du poteau D2', 'Le plus chargé de la maison', None), 'F11-ferraillage-semelle': (semelle, 'S05', 'Ferraillage de la semelle D2', 'Coupe et vue de dessus', None)}
if __name__ == '__main__':
    import plans; plans.sortir(DES, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'plans'))
