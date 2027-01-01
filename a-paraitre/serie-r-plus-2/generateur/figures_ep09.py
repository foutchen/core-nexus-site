# -*- coding: utf-8 -*-
"""Dessins de l'épisode 9 : moments de la poutre P2 (BAEL 91 et Eurocode 2), sections comparées, arrêt des chapeaux. Valeurs lues dans resultats_structure.json."""
import json, os, itertools, plans
from dessin import *
from beton import poutre_continue, travee
import arret_barres as ab
ICI = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(ICI, 'resultats_structure.json'))); E2 = R['P2']['etage']['EC2']; BA = R['P2']['etage']['BAEL']
BL = '#2F5D8A'; BR = '#A2492F'; BET = '#eceeec'
def env_ec2(N=76):
    """enveloppe Eurocode 2 : maximum et minimum du moment, toutes les combinaisons"""
    g, q = E2['g'], E2['q']; X = [15.2*i/(4*N) for i in range(4*N+1)]; hi = [-1e9]*len(X); lo = [1e9]*len(X)
    for p in itertools.product((0, 1), repeat=4):
        for c in (1.0, 1.35):
            w = [c*g[i]+1.5*q[i]*p[i] for i in range(4)]; M = poutre_continue([3.8]*4, w)
            for i, x in enumerate(X):
                t = min(int(x/3.8+1e-9), 3); u = x-3.8*t; V = travee(3.8, w[t], M[t], M[t+1])[1]; v = M[t]+V*u-w[t]*u*u/2; hi[i] = max(hi[i], v); lo[i] = min(lo[i], v)
    return X, hi, lo
def moments():
    D = Dessin(-.75, -4.75, 15.95, 5.65, 50); k = 1/24; X, hi, lo = env_ec2(); y = lambda M: -M*k
    D.t(-.5, 5.05, 'Poutre P2 : les moments retenus', 24, INK, 600, 'start'); D.t(-.5, 4.45, 'en kN.m, dessinés du côté où le béton est tiré', 19, GR, 400, 'start')
    P = [(a, y(min(v, 0))) for a, v in zip(X, lo)]+[(a, y(max(v, 0))) for a, v in reversed(list(zip(X, hi)))]
    D.poly(P, '#dbe6f1', 'none'); D.poly([(a, y(v)) for a, v in zip(X, lo) if v < -.3] if 0 else [(a, y(min(v, 0))) for a, v in zip(X, lo)], 'none', BL, 3, None, False, join='round'); D.poly([(a, y(max(v, 0))) for a, v in zip(X, hi)], 'none', BL, 3, None, False, join='round')
    # BAEL : parabole entre les moments d'appui retenus, calée sur le moment de travée retenu
    Ma, Mt = BA['Ma'], BA['Mt']
    for t in range(4):
        a, b = Ma[t], Ma[t+1]; lo_, hi_ = 0, 400
        f = lambda m0, u: 4*m0*u*(1-u)-a*(1-u)-b*u
        for _ in range(60):
            z = (lo_+hi_)/2
            if max(f(z, i/100) for i in range(101)) < Mt[t]: lo_ = z
            else: hi_ = z
        D.poly([(3.8*t+3.8*i/60, y(f(z, i/60))) for i in range(61)], 'none', BR, 3, '10 6', False, join='round')
    D.line(0, 0, 15.2, 0, INK, 3)
    for j, l in enumerate('ABCDE'): x = 3.8*j; D.poly([(x, -.03), (x-.2, -.36), (x+.2, -.36)], '#fff', INK, 1.6); D.t(x, -4.45, l, 20, INK, 600)
    D.et(3.8, y(-E2['MA'])+.28, n(E2['MA'], 1), 21, BL); D.et(2.95, y(-BA['MA'])+.15, n(BA['MA'], 1), 21, BR, an='end'); D.et(1.75, y(E2['MT'])-.72, n(E2['MT'], 1), 21, BL); D.et(1.75, y(20), n(BA['MT'], 1), 21, BR); D.fl(1.75, y(20)-.28, 1.75, y(BA['MT'])+.06, BR, 1.8)
    D.fl(3.05, y(-BA['MA'])+.18, 3.68, y(-BA['MA'])+.02, BR, 1.8)
    D.line(6.6, 3.55, 7.5, 3.55, BL, 4); D.t(7.7, 3.42, 'Eurocode 2 (enveloppe)', 20, BL, 600, 'start'); D.line(6.6, 2.9, 7.5, 2.9, BR, 4, '10 6'); D.t(7.7, 2.77, 'BAEL 91 (méthode forfaitaire)', 20, BR, 600, 'start')
    return D
def sections():
    D = Dessin(0, 0, 1.2, 1.72, 600); c_ = .03
    def une(x, y, haut, bas, t1, t2, cad):
        D.rect(x, y, x+.2, y+.4, BET, INK, 2.4); a = c_+.003; D.rect(x+a, y+a, x+.2-a, y+.4-a, 'none', EAU, 3.6, rx=8); D.line(x+a+.006, y+.4-a-.006, x+a+.035, y+.4-a-.035, EAU, 3)
        for L_, yy, s, pr in ((haut, y+.4, -1, t1), (bas, y, 1, t2)):
            r0 = L_[0]/2000; u0, u1 = x+c_+.006+r0, x+.2-c_-.006-L_[-1]/2000; fort = (L_ is haut) == (pr == 'H')
            for i, d in enumerate(L_): r = d/2000; D.circ(u0+(u1-u0)*i/(len(L_)-1), yy+s*(c_+.006+r), r, ACI, ACI, .5)
    Y1, Y2 = .93, .20
    D.t(.03, 1.64, 'Poutre P2, 20 × 40 cm : les mêmes barres en travée,', 20, INK, 600, 'start'); D.t(.03, 1.595, 'deux fois plus d’acier sur appui avec l’Eurocode 2', 20, INK, 600, 'start')
    D.t(.25, 1.50, 'Milieu de travée', 20, GR, 600); D.t(.80, 1.50, 'Sur appui', 20, GR, 600)
    D.et(.52, 1.38, 'Eurocode 2', 20, '#fff', f=BL); D.et(.52, .65, 'BAEL 91', 20, '#fff', f=BR)
    une(.15, Y1, [10, 10], [16, 14, 16], '', '', 20); une(.70, Y1, [20, 20], [16, 16], '', '', 14); une(.15, Y2, [10, 10], [16, 14, 16], '', '', 20); une(.70, Y2, [12, 10, 12], [16, 16], '', '', 12)
    for y in (Y1, Y2): D.t(.25, y-.05, '2 HA16 + 1 HA14', 20, ACI, 600)
    D.t(.25, Y1-.09, '5,56 cm²', 19, GR); D.t(.25, Y2-.09, '5,56 cm²', 19, GR)
    D.t(.93, Y1+.335, '2 HA20', 20, ACI, 600, 'start'); D.t(.93, Y1+.295, '6,28 cm²', 19, GR, 400, 'start'); D.t(.93, Y2+.335, '2 HA12 + 1 HA10', 20, ACI, 600, 'start'); D.t(.93, Y2+.295, '3,05 cm²', 19, GR, 400, 'start')
    D.t(.93, Y1+.17, 'cadres HA6', 19, EAU, 600, 'start'); D.t(.93, Y1+.13, 'tous les 14 cm', 19, EAU, 400, 'start'); D.t(.93, Y2+.17, 'cadres HA6', 19, EAU, 600, 'start'); D.t(.93, Y2+.13, 'tous les 12 cm', 19, EAU, 400, 'start')
    return D
def arret():
    """côté B-C de l'appui B : moment demandé, décalé, et moment que les barres savent reprendre"""
    g, q = E2['g'], E2['q']; D = Dessin(-.38, -1.62, 2.42, 1.72, 257); k = 1/100
    X = [i*.02 for i in range(6, 106)]; f0 = lambda x: max(ab.env(g, q, 1, x), 0); f1 = lambda x: max(ab.env(g, q, 1, max(x-ab.al, 0)), 0); m20, m10 = ab.mr(6.28), ab.mr(1.57)
    res = lambda x: m20*min(1, max(0, (1.6-x)/ab.lb(20)))+m10*min(1, max(0, (x-1.0)/ab.lb(10)))
    D.t(-.33, 1.56, 'Où arrêter les chapeaux ?', 23, INK, 600, 'start'); D.t(-.33, 1.44, 'côté B-C, moments en kN.m, Eurocode 2', 18, GR, 400, 'start')
    XX = [0]+X; D.poly([(x, res(x)*k) for x in [i*.01 for i in range(0, 211)]], 'none', ACI, 4, None, False, join='round')
    D.poly([(0, 0)]+[(x, f1(x)*k) for x in [i*.01 for i in range(0, 211)]]+[(2.1, 0)], '#dbe6f1', 'none', op=.9); D.poly([(x, f1(x)*k) for x in [i*.01 for i in range(0, 211)]], 'none', BL, 4, None, False, join='round'); D.poly([(x, f0(x)*k) for x in [i*.01 for i in range(0, 167)]], 'none', BL, 2.4, '8 6', False)
    D.line(0, 0, 2.15, 0, INK, 2); D.line(0, 0, 0, 1.08, INK, 2); D.t(-.04, .79, '82,3', 19, BL, 600, 'end'); D.t(-.04, .92, '90,9', 19, ACI, 600, 'end')
    D.fl(.335, .35, .335+ab.al-.01, .35, INK, 2) if 0 else None
    u = next(x for x in [i*.005 for i in range(400)] if f0(x)*k <= .33); D.fl(u, .33, u+ab.al-.012, .33, INK, 2.2); D.et(u+.05, .17, 'décalage 0,39 m', 18, INK, an='middle')
    D.t(.80, .98, 'ce que les barres reprennent', 19, ACI, 600, 'start'); D.fl(.79, .96, .66, res(.66)*k+.03, ACI, 1.8); D.t(1.18, .70, 'moment demandé, décalé', 19, BL, 600, 'start'); D.fl(1.17, .68, .80, f1(.80)*k+.03, BL, 1.8)
    # poutre
    y = -1.05; D.rect(-.3, y, 2.15, y+.4, BET, INK, 2); D.rect(-.125, y-.2, .125, y, BET, INK, 2); D.rect(-.125, y+.4, .125, y+.5, BET, INK, 2)
    D.line(-.3, y+.352, 1.6, y+.352, ACI, 7); D.line(1.0, y+.322, 2.15, y+.322, '#c9857f', 4); D.line(-.3, y+.05, 2.15, y+.05, ACI, 5)
    x = .175
    while x < 2.12: D.line(x, y+.03, x, y+.37, EAU, 2); x += .14 if x < 1.325 else .20
    D.line(0, y-.28, 0, 1.0, GR, 1, '9 4 2 4'); D.line(1.6, y-.06, 1.6, .05, GR, 1, '5 4'); D.cote(0, y-.33, 1.6, y-.33, '1,60 m', k=19, cote_txt=-1); D.t(-.02, y+.56, 'B', 20, INK, 600, 'end') if 0 else None
    D.cote(.447, -.28, 1.6, -.28, 'ancrage 1,15 m', ACI, 19); D.et(.62, y+.235, '2 HA20', 18, ACI); D.et(1.86, y+.205, '2 HA10', 18, '#b36b64'); D.t(-.3, y-.16, '', 18); return D
FIG = {'ep09-moments': (moments, '', 'Courbes des moments de la poutre P2 sur ses cinq appuis, avec l’Eurocode 2 et avec le BAEL 91', '', None),
 'ep09-sections': (sections, '', 'Quatre coupes de la poutre P2 : milieu de travée et appui, à l’Eurocode 2 et au BAEL 91', '', None),
 'ep09-arret-des-barres': (arret, '', 'Arrêt des chapeaux : la résistance des barres reste au-dessus du moment demandé, même décalé', '', None)}
TR = {'Poutre P2 : les moments retenus': 'Beam P2: the design moments', 'en kN.m, dessinés du côté où le béton est tiré': 'in kN.m, drawn on the side where concrete is in tension', 'Eurocode 2 (enveloppe)': 'Eurocode 2 (envelope)', 'BAEL 91 (méthode forfaitaire)': 'BAEL 91 (coefficient method)',
 'Poutre P2, 20 × 40 cm : les mêmes barres en travée,': 'Beam P2, 20 × 40 cm: the same bars in the span,', 'deux fois plus d’acier sur appui avec l’Eurocode 2': 'twice as much steel over the support with Eurocode 2', 'Milieu de travée': 'Midspan', 'Sur appui': 'Over support', 'Eurocode 2': 'Eurocode 2', 'BAEL 91': 'BAEL 91',
 '2 HA16 + 1 HA14': '2 T16 + 1 T14', '2 HA20': '2 T20', '2 HA12 + 1 HA10': '2 T12 + 1 T10', '2 HA10': '2 T10', 'cadres HA6': 'T6 links', 'tous les 14 cm': 'every 14 cm', 'tous les 12 cm': 'every 12 cm',
 'Où arrêter les chapeaux ?': 'Where can the top bars stop?', 'côté B-C, moments en kN.m, Eurocode 2': 'side B-C, moments in kN.m, Eurocode 2', 'décalage 0,39 m': 'shift 0.39 m', 'ce que les barres reprennent': 'what the bars can take', 'moment demandé, décalé': 'required moment, shifted', 'ancrage 1,15 m': 'anchorage 1.15 m'}
TR.update({f[2]: t for f, t in zip(FIG.values(), ('Moment curves of beam P2 over its five supports, with Eurocode 2 and with BAEL 91', 'Four sections of beam P2: midspan and support, to Eurocode 2 and to BAEL 91', 'Curtailment of the top bars: the resistance of the bars stays above the required moment, even when shifted'))})
if __name__ == '__main__': plans.sortir(FIG, os.path.join(ICI, '..', 'assets', 'figures'), tr=TR, pdf=False)
