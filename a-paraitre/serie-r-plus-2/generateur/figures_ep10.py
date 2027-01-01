# -*- coding: utf-8 -*-
"""Dessins de l'épisode 10 : flambement, excentricités de l'Eurocode 2, cadres du poteau D2. Valeurs lues dans resultats_structure.json."""
import json, os, math, plans
from dessin import *
ICI = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(ICI, 'resultats_structure.json'))); P = R['poteau']
BL = '#2F5D8A'; BET = '#eceeec'; BET2 = '#d5dad8'
def capacite(l0):
    """BAEL 91, B.8.4,1 : 25 x 25, 4 HA12, longueur de flambement 0,7 l0"""
    lam = .7*l0*math.sqrt(12)/.25; al = .85/(1+.2*(lam/35)**2) if lam <= 50 else .60*(50/lam)**2; return lam, al/1.1*(P['BAEL']['Nb']+P['BAEL']['ch'][1]*500/1.15/10)
def flambement():
    D = Dessin(0, -2.05, 7.2, 8.15, 92); H1, H2 = 3.06, 6.12; x1, x2 = 1.9, 5.0; b = .25
    D.t(.15, 7.75, 'Le même poteau, deux hauteurs', 23, INK, 600, 'start')
    for x, H, am in ((x1, H1, .05), (x2, H2, .36)):
        D.rect(x-.95, -.3, x+.95, 0, BET2, INK, 1.8); D.rect(x-.95, H, x+.95, H+.3, BET2, INK, 1.8)
        # encastré aux deux bouts : déformée en cosinus
        N = 40; f = lambda z: am*(1-math.cos(2*math.pi*z/H))/2
        D.rect(x-b/2, 0, x+b/2, H, 'none', CL, 1.4, '5 5')
        G = [(x-b/2+f(H*i/N), H*i/N) for i in range(N+1)]; Dd = [(x+b/2+f(H*i/N), H*i/N) for i in range(N+1)]; D.poly(G+Dd[::-1], BET if am < .1 else '#f6ddd2', INK, 2, join='round')
        D.fl(x, H+1.0, x, H+.34, TC, 5)
    for x, H, t, d in ((x1, H1, '3,06 m', .7), (x2, H2, '6,12 m', .75)): D.cote(x-d, 0, x-d, H, t, k=20)
    l1, c1 = capacite(3.06); l2, c2 = capacite(6.12); Nu = P['BAEL']['Nu']
    D.t(x1, -.75, 'élancement '+n(l1, 1), 20, INK, 600); D.t(x2, -.75, 'élancement '+n(l2, 1), 20, INK, 600)
    D.t(x1, -1.15, f'il porte {n(c1, 0)} kN', 20, VERT if 0 else '#3f7a3a', 600); D.t(x2, -1.15, f'il porte {n(c2, 0)} kN', 20, ACI, 600)
    D.t(3.6, -1.72, f'Charge à porter : {n(Nu, 0)} kN. Béton et acier identiques, BAEL 91.', 19, GR)
    D.et(5.95, 2.6, 'il plie', 20, ACI); D.fl(4.95+.0, 2.66, 5.26, 2.66, ACI, 2.6) if 0 else None; D.et(2.72, 1.28, 'il reste droit', 19, INK, an='middle') if 0 else None
    return D
def ecarts():
    """les trois décalages de l'Eurocode 2, agrandis"""
    E = P['EC2']; D = Dessin(0, 0, 7.2, 5.6, 100); k = .2; x0 = .25
    D.t(.15, 5.2, 'De combien l’effort est-il décalé ?', 23, INK, 600, 'start'); D.t(.15, 4.85, 'poteau D2, Eurocode 2, dessin agrandi', 18, GR, 400, 'start')
    V = [('défaut de pose', E['ei']*1e3, BL), ('courbure sous charge', E['e2']*1e3, TC)]
    y = 3.75; x = x0
    for t, v, c in V: D.rect(x, y, x+v*k, y+.55, c, '#fff', 2); D.t(x+v*k/2, y+.18, n(v, 1)+' mm', 18, '#fff', 600); x += v*k
    D.t(x+.14, y+.18, n(sum(v for _, v, _ in V), 1)+' mm calculés', 20, INK, 600, 'start')
    D.rect(x0, y+.68, x0+.2, y+.88, BL); D.t(x0+.28, y+.70, V[0][0], 18, GR, 400, 'start'); D.rect(x0+2.1, y+.68, x0+2.3, y+.88, TC); D.t(x0+2.38, y+.70, V[1][0], 18, GR, 400, 'start')
    y = 2.75; D.rect(x0, y, x0+20*k, y+.55, INK); D.t(x0+10*k, y+.18, 'minimum imposé : 20 mm', 18, '#fff', 600); D.t(x0+20*k+.14, y+.18, 'c’est lui qui compte', 20, INK, 600, 'start')
    D.line(.15, 2.35, 7.05, 2.35, CL, 1.2); kk = 6.4/45; y = 1.28
    D.t(.15, 1.96, 'Moment dans le poteau, en kN.m', 19, INK, 600, 'start')
    D.rect(x0, y, x0+E['MRd']*kk, y+.5, '#dfe8d0', '#6b8a4a', 1.6); D.rect(x0, y, x0+E['MEd']*kk, y+.5, TC); D.t(x0+E['MEd']*kk/2, y+.16, 'demandé : '+n(E['MEd'], 1), 18, '#fff', 600); D.t(x0+(E['MEd']+E['MRd'])*kk/2, y+.16, 'résistance : '+n(E['MRd'], 1), 18, '#40602a', 600)
    D.t(.15, .72, f"Effort {n(E['NEd'], 0)} kN × 20 mm = {n(E['MEd'], 1)} kN.m", 20, INK, 400, 'start'); D.t(.15, .3, 'Il reste une bonne réserve pour ce que la poutre ajoute.', 18, GR, 400, 'start'); return D
def cadres():
    D = Dessin(0, -.75, 7.2, 7.1, 92); H = 2.66; s = 2.05; b = .25*s*1.15
    D.t(.15, 6.68, 'Poteau D2 : quatre barres et des cadres', 23, INK, 600, 'start')
    x = 1.95; Z = lambda z: z*s
    D.rect(x-1.05, Z(H), x+1.05, Z(H)+.55, BET2, INK, 1.6); D.rect(x-b/2, 0, x+b/2, Z(H), BET, INK, 2); D.rect(x-1.05, -.42, x+1.05, -.02, BET2, INK, 1.6)
    for u in (-.36, .36): D.line(x+u*b, -.4, x+u*b, Z(H)+.5, ACI, 5); D.line(x+u*b*.72, -.4, x+u*b*.72, Z(.60), '#c9857f', 5)
    z = .05
    while z < 2.64: D.line(x-.40*b, Z(z), x+.40*b, Z(z), EAU, 3.6); z += .14 if (z < .60 or z > 2.18) else .24
    for a, c, t in ((0, .6, 'serrés'), (.6, 2.2, 'courants'), (2.2, 2.66, 'serrés')): pass
    for a, c, t in ((0, .60, '0,60'), (.60, 2.20, '1,60'), (2.20, 2.66, '0,46')): D.cote(x-.75, Z(a), x-.75, Z(c), t, k=18)
    for z, t in ((.30, 'tous les 14 cm'), (1.40, 'tous les 24 cm'), (2.43, 'tous les 14 cm')): D.t(x+.52, Z(z)-.06, t, 19, EAU, 600, 'start')
    D.t(x+.52, Z(.30)-.36, 'et attentes, 60 cm', 18, '#b36b64', 400, 'start')
    # pourquoi les cadres
    X = 5.75; D.t(X, 5.9, 'Sans cadre, la', 19, GR); D.t(X, 5.63, 'barre sort du béton', 19, GR)
    y0, y1 = 3.45, 5.3; D.rect(X-.34, y0, X+.34, y1, BET, INK, 2)
    for sg in (-1, 1):
        p = [(X+sg*(.24+.34*math.sin(math.pi*i/30)**2), y0+(y1-y0)*i/30) for i in range(31)]; D.poly([(X+sg*.34, y0+.45), (X+sg*.66, y0+.9), (X+sg*.34, y1-.45)], '#fff', GR, 1, '4 3', join='round') if 0 else None; D.poly(p, 'none', ACI, 5, None, False, join='round')
    D.fl(X, y1+.22, X, y1+.02, TC, 4) if 0 else None
    c = .25*6.2; cx, cy = X-c/2, .35; D.rect(cx, cy, cx+c, cy+c, BET, INK, 2.4); a = .033*6.2; D.rect(cx+a, cy+a, cx+c-a, cy+c-a, 'none', EAU, 6, rx=9); D.line(cx+a+.04, cy+c-a-.04, cx+a+.3, cy+c-a-.3, EAU, 5)
    for u in (.042*6.2, c-.042*6.2):
        for v in (.042*6.2, c-.042*6.2): D.circ(cx+u, cy+v, .006*6.2*1.35, ACI, ACI, 1)
    D.cote(cx, cy-.2, cx+c, cy-.2, '25 cm', k=19, cote_txt=-1); D.t(X, cy+c+.5, '4 HA12', 20, ACI, 600); D.t(X, cy+c+.18, 'cadre HA6 fermé', 18, EAU, 600); return D
FIG = {'ep10-flambement': (flambement, '', 'Deux poteaux de même section : le court reste droit, celui qui est deux fois plus haut plie et porte moins', '', None),
 'ep10-excentricites': (ecarts, '', 'Décalages de l’effort dans le poteau D2 : défaut de pose, courbure sous charge, minimum de 20 mm, et moment comparé à la résistance', '', None),
 'ep10-cadres': (cadres, '', 'Élévation du poteau D2 avec ses barres et ses cadres resserrés en pied et en tête, coupe et rôle des cadres', '', None)}
TR = {'Le même poteau, deux hauteurs': 'The same column, two heights', 'élancement 29,7': 'slenderness 29.7', 'élancement 59,4': 'slenderness 59.4', 'il plie': 'it bends', 'Charge à porter : 724 kN. Béton et acier identiques, BAEL 91.': 'Load to carry: 724 kN. Same concrete and steel, BAEL 91.', 'il porte 795 kN': 'it carries 795 kN', 'il porte 455 kN': 'it carries 455 kN',
 'De combien l’effort est-il décalé ?': 'How far off centre is the load?', 'poteau D2, Eurocode 2, dessin agrandi': 'column D2, Eurocode 2, enlarged drawing', 'défaut de pose': 'site imperfection', 'courbure sous charge': 'bending under load', '11,3 mm calculés': '11.3 mm calculated', 'minimum imposé : 20 mm': 'imposed minimum: 20 mm', 'c’est lui qui compte': 'this one governs', 'Moment dans le poteau, en kN.m': 'Moment in the column, in kN.m', 'demandé : 15,4': 'required: 15.4', 'résistance : 38,2': 'resistance: 38.2', 'Effort 770 kN × 20 mm = 15,4 kN.m': 'Load 770 kN × 20 mm = 15.4 kN.m', 'Il reste une bonne réserve pour ce que la poutre ajoute.': 'There is a good reserve left for what the beam adds.',
 'Poteau D2 : quatre barres et des cadres': 'Column D2: four bars and links', 'tous les 14 cm': 'every 14 cm', 'tous les 24 cm': 'every 24 cm', 'et attentes, 60 cm': 'and starter bars, 60 cm', 'Sans cadre, la': 'Without links, the', 'barre sort du béton': 'bar breaks out', '4 HA12': '4 T12', 'cadre HA6 fermé': 'closed T6 link'}
TR.update({f[2]: t for f, t in zip(FIG.values(), ('Two columns with the same section: the short one stays straight, the one twice as tall bends and carries less', 'Load offsets in column D2: site imperfection, bending under load, 20 mm minimum, and the moment compared with the resistance', 'Elevation of column D2 with its bars and its links closer together at foot and head, section and role of the links'))})
if __name__ == '__main__': plans.sortir(FIG, os.path.join(ICI, '..', 'assets', 'figures'), tr=TR, pdf=False)
