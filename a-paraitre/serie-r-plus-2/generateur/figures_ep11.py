# -*- coding: utf-8 -*-
"""Dessins de l'épisode 11 : fondation dans le sol en place, diffusion de la charge, bielles et poinçonnement, taille des semelles selon le sol."""
import json, os, math, plans
import numpy as np, contourpy
from dessin import *
import maison as m
ICI = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(ICI, 'resultats_structure.json'))); S = R['semelles']
BL = '#2F5D8A'; BET = '#eceeec'; BET2 = '#d5dad8'; SABLE = '#e9dfcc'; REM = '#d8c6a3'
def taille(Ns, qadm, C=.25, cf=.05, prof=1.50):
    """même démarche que calc_structure.semelle, avec une autre contrainte admise (MPa)"""
    A = math.ceil(math.sqrt(Ns/(qadm*1e3))*20)/20
    while True:
        h = math.ceil(round((max((A-C)/4, .20)+cf)*20, 9))/20; po = A*A*h*25+(A*A-C*C)*(prof-h)*18; q = (Ns+po)/(A*A)*1e-3
        if q <= qadm: return A, h, q, po
        A = round(A+.05, 2)
def toutes(qadm):
    """côté de la semelle de chaque poteau ; efforts Eurocode 2 sur la file 2, et ordres de grandeur du calcul commun sur les façades"""
    D = R['descente']; return {k: taille((D['EC2'] if k in D['EC2'] else D['BAEL'])[k]['Ns']+S['longrines'][k]+S['amorce'], qadm)[0] for k in S['longrines']}
def grains(D, x0, y0, x1, y1, c, pas=.34):
    j = 0; y = y0+.12
    while y < y1-.05:
        x = x0+.1+(j % 2)*pas/2
        while x < x1-.05: D.circ(x, y, 1.6, c, 'none', px=True); x += pas
        y += pas*.8; j += 1
def coupe():
    D = Dessin(-2.6, -2.95, 4.9, 2.0, 92); A, h = S['EC2']['A'], S['EC2']['h']; a = A/2
    D.rect(-2.6, -2.95, 4.9, -.55, SABLE); grains(D, -2.6, -2.95, 4.9, -.6, '#c4b08a'); D.rect(-2.6, -.55, 4.9, -.15, REM); D.line(-2.6, -.55, 4.9, -.55, '#a08a5c', 2, '9 6')
    D.poly([(-1.45, -1.6), (1.45, -1.6), (1.75, -.15), (-1.75, -.15)], '#dccba9', '#a08a5c', 1.4, '5 4')
    D.rect(-2.6, -.15, 2.75, 0, BET2, INK, 1.6); D.rect(2.75, -.15, 2.95, 1.35, '#c7ccce', INK, 1.6)
    D.rect(-a-.1, -1.6, a+.1, -1.5, '#fff', INK, 1.6); D.rect(-a, -1.5, a, -1.0, BET, INK, 2.2); D.rect(-.125, -1.0, .125, 1.35, BET, INK, 2.2)
    for s in (-1, 1): D.rect(s*.125, -.45, s*(2.6 if s < 0 else 2.95), -.15, BET, INK, 1.6)
    D.line(-a+.05, -1.45, a-.05, -1.45, ACI, 5); D.line(2.95, -.15, 4.9, -.24, INK, 2.2)
    D.line(-2.3, -1.5, -a, -1.5, INK, 1, '5 5'); D.cote(-2.1, -1.5, -2.1, 0, '1,50 m', INK, 19); D.cote(-a, -1.75, a, -1.75, '1,95 m', INK, 19, cote_txt=-1)
    D.t(.3, 1.02, 'poteau D2', 20, INK, 600, 'start'); D.t(3.1, .95, 'pente de 5 %', 20, EAU, 600, 'start'); D.t(3.1, .68, 'sur 3 m', 20, EAU, 600, 'start'); D.fl(3.3, .22, 4.5, .12, EAU, 3.2)
    D.et(1.85, -.37, 'longrine', 18, INK, 600, f=BET); D.t(3.15, -.46, 'remblai', 19, '#7a6433', 600, 'start', halo=True); D.t(1.75, -1.12, 'sol en place', 21, '#6e5a2c', 600, 'start', halo=True); D.t(1.75, -1.42, 'c’est lui qui porte', 19, '#6e5a2c', 400, 'start', halo=True)
    D.fl(1.75, -1.98, 1.1, -1.57, GR, 1.8); D.t(1.8, -2.08, 'béton de propreté, 10 cm', 19, INK, 400, 'start', halo=True)
    D.line(-2.6, -2.62, 4.9, -2.62, EAU, 2.2, '12 6'); D.t(-2.45, -2.55, 'nappe d’eau : à repérer', 19, EAU, 600, 'start', halo=True)
    D.t(-2.45, 1.62, 'La semelle traverse le remblai', 23, INK, 600, 'start'); return D
def sigma(x, z, a):
    def I(L, B):
        r1, r2, r3 = L*L+z*z, B*B+z*z, math.sqrt(L*L+B*B+z*z); return (math.atan(L*B/(z*r3))+L*B*z/r3*(1/r1+1/r2))/(2*math.pi)
    return 2*(I(a+x, a)+I(a-x, a))
def diffusion():
    a = .975; D = Dessin(-3.6, -4.45, 3.6, 2.05, 100); X = np.linspace(-3.6, 3.6, 181); Z = np.linspace(.02, 5.3, 160); M = np.array([[sigma(x, z, a) for x in X] for z in Z])
    D.rect(-3.6, -4.45, 3.6, 0, SABLE); g = contourpy.contour_generator(X, -Z, M)
    for v, c in ((.1, '#e3cfb0'), (.2, '#dcbb95'), (.5, '#d09a74'), (.8, '#bf7352')):
        for l in g.lines(v): D.poly([tuple(p) for p in l]+([] if abs(l[0][0]-l[-1][0]) < 1e-6 else [(-l[0][0], 0) if 0 else tuple(l[0])]), c, '#8c4a2c', 1.2, join='round')
    D.rect(-a, 0, a, .5, BET, INK, 2.2); D.rect(-.125, .5, .125, 1.25, BET, INK, 2.2); D.fl(0, 1.78, 0, 1.28, TC, 6); D.line(-3.6, 0, 3.6, 0, '#a08a5c', 1.6)
    for v, x in ((.8, 0), (.5, 0), (.2, 0), (.1, 0)):
        z = next(z for z in np.linspace(.05, 6, 1200) if sigma(0, z, a) <= v); D.et(0, -z+(.1 if v > .15 else .12), f'{round(v*100)} %', 20, INK, f='#fff')
    D.cote(2.95, -.0, 2.95, -3.9, '3,90 m, deux largeurs', INK, 19); D.line(.42, -3.9, 3.1, -3.9, INK, 1, '5 5'); D.cote(-a, .72, a, .72, '1,95 m', INK, 19) if 0 else None
    D.t(1.1, .2, 'semelle de 1,95 m', 19, INK, 400, 'start'); D.t(-3.45, 1.62, 'La charge s’étale', 23, INK, 600, 'start'); D.t(-3.45, 1.28, 'part de la pression qui reste', 18, GR, 400, 'start'); D.t(-3.45, 1.02, 'sous le milieu', 18, GR, 400, 'start'); return D
def bielles():
    D = Dessin(-1.5, -2.2, 1.5, 2.02, 240); a = .975
    def sem(y): D.rect(-a, y, a, y+.5, BET, INK, 2.4); D.rect(-.125, y+.5, .125, y+.85, BET, INK, 2.4); D.fl(0, y+1.13, 0, y+.87, TC, 6)
    y = .48; sem(y); D.t(-1.45, 1.86, 'La semelle s’ouvre : l’acier la retient', 22, INK, 600, 'start')
    for s in (-1, 1):
        for u in (.25, .55, .85): D.line(s*.09*u/.85, y+.5, s*u, y+.07, '#c98f6f', 9, cap='round')
        D.fl(s*.45, y+.055, s*.92, y+.055, ACI, 3) if 0 else None
    D.line(-a+.05, y+.055, a-.05, y+.055, ACI, 7)
    for i in range(9): x = -.9+.225*i; D.fl(x, y-.2, x, y-.02, GR, 2)
    D.t(0, y-.33, 'le sol pousse vers le haut', 19, GR); D.t(.20, y+.72, 'béton comprimé', 19, '#a2603c', 600, 'start'); D.fl(.42, y+.69, .32, y+.38, '#a2603c', 1.8); D.t(-1.45, y+.72, 'acier tendu', 19, ACI, 600, 'start'); D.fl(-1.16, y+.69, -.78, y+.08, ACI, 1.8)
    D.line(-1.45, -.02, 1.45, -.02, CL, 1.2)
    y = -1.72; D.t(-1.45, -.24, 'Le poteau ne doit pas la percer', 22, INK, 600, 'start'); sem(y); w = .338
    D.poly([(-.125, y+.5), (.125, y+.5), (.125+w, y+.05), (-.125-w, y+.05)], '#f0c9b6', TC, 3, '8 5')
    D.line(-a+.05, y+.055, a-.05, y+.055, ACI, 7); D.cote(.125, y-.12, .125+w, y-.12, None if 0 else '0,338 m', INK, 19, cote_txt=-1); D.line(.125, y+.5, .125, y-.12, GR, 1, '4 4'); D.line(.125+w, y+.05, .125+w, y-.12, GR, 1, '4 4')
    D.t(-1.45, y-.2, 'effort : 0,48 MPa', 20, TC, 600, 'start'); D.t(-1.45, y-.37, 'résistance : 1,00 MPa', 20, '#40602a', 600, 'start'); return D
def selon_sol():
    D = Dessin(-1.9, -1.9, 22.3, 34.9, 30); y0 = 22.8
    D.t(-1.5, 33.6, 'Plus le sol est faible, plus la semelle est large', 23, INK, 600, 'start')
    for q, c in ((.20, '#7f9a5a'), (.15, '#c99a2e'), (.10, '#b4552d')):
        T = toutes(q); tot = sum(v*v for v in T.values()); emp = m.BAT['L']*m.BAT['P']
        D.rect(-.125, y0-.125, 15.325, y0+8.125, '#faf8f3', INK, 1.8)
        for k, x, y in m.COLS: z = T[k]/2; D.rect(x-z, y0+y-z, x+z, y0+y+z, c, INK, 1.4, op=.8); D.rect(x-.125, y0+y-.125, x+.125, y0+y+.125, '#0d0f10')
        D.t(17.0, y0+6.5, n(q)+' MPa', 24, INK, 600, 'start'); D.t(17.0, y0+5.35, 'semelle D2', 18, GR, 400, 'start'); D.t(17.0, y0+4.45, n(T['D2'])+' m', 22, INK, 600, 'start')
        D.t(17.0, y0+2.9, 'sol occupé', 18, GR, 400, 'start'); D.t(17.0, y0+1.55, f'{round(100*tot/emp)} %', 32, ACI if tot/emp >= .5 else INK, 600, 'start'); y0 -= 11.4
    return D
FIG = {'ep11-sol-en-place': (coupe, '', 'Coupe de la semelle sous le poteau D2 : elle traverse le remblai et s’appuie sur le sol en place, à 1,50 m', '', None),
 'ep11-diffusion': (diffusion, '', 'Bulbe de pression sous la semelle : la pression diminue avec la profondeur, il en reste un dixième à deux largeurs', '', None),
 'ep11-bielles-et-poinconnement': (bielles, '', 'Deux coupes de la semelle : le béton comprimé en biais retenu par l’acier du bas, et le cône de poinçonnement sous le poteau', '', None),
 'ep11-semelles-selon-le-sol': (selon_sol, '', 'Trois plans de fondations pour des sols à 0,20, 0,15 et 0,10 MPa : les semelles occupent de plus en plus de place', '', None)}
TR = {'1,50 m': '1.50 m', 'poteau D2': 'column D2', 'pente de 5 %': '5% fall', 'sur 3 m': 'over 3 m', 'longrine': 'ground beam', 'remblai': 'fill', 'sol en place': 'natural ground', 'c’est lui qui porte': 'this is what carries', 'béton de propreté, 10 cm': 'blinding concrete, 10 cm', 'nappe d’eau : à repérer': 'water table: to be located', 'La semelle traverse le remblai': 'The footing goes through the fill',
 '3,90 m, deux largeurs': '3.90 m, two widths', 'semelle de 1,95 m': '1.95 m footing', 'La charge s’étale': 'The load spreads out', 'part de la pression qui reste': 'share of the pressure left', 'sous le milieu': 'under the centre', '80 %': '80%', '50 %': '50%', '20 %': '20%', '10 %': '10%',
 'La semelle s’ouvre : l’acier la retient': 'The footing opens: steel holds it', 'le sol pousse vers le haut': 'the ground pushes up', 'béton comprimé': 'concrete in compression', 'acier tendu': 'steel in tension', 'Le poteau ne doit pas la percer': 'The column must not punch through', 'effort : 0,48 MPa': 'stress: 0.48 MPa', 'résistance : 1,00 MPa': 'resistance: 1.00 MPa',
 'Plus le sol est faible, plus la semelle est large': 'The weaker the soil, the wider the footing', '0,20 MPa': '0.20 MPa', '0,15 MPa': '0.15 MPa', '0,10 MPa': '0.10 MPa', 'semelle D2': 'footing D2', 'sol occupé': 'ground used', '26 %': '26%', '27 %': '27%', '38 %': '38%', '65 %': '65%'}
TR.update({f[2]: t for f, t in zip(FIG.values(), ('Section of the footing under column D2: it goes through the fill and rests on natural ground, 1.50 m down', 'Pressure bulb under the footing: pressure falls with depth, one tenth is left at two widths', 'Two sections of the footing: concrete struts held by the bottom steel, and the punching cone under the column', 'Three foundation plans for soils at 0.20, 0.15 and 0.10 MPa: the footings take up more and more room'))})
if __name__ == '__main__':
    plans.sortir(FIG, os.path.join(ICI, '..', 'assets', 'figures'), tr=TR, pdf=False)
    for v in (.8, .5, .2, .1): print(v, round(next(z for z in np.linspace(.05, 6, 1200) if sigma(0, z, .95) <= v), 2), 'à 3,80 :', round(sigma(0, 3.8, .95), 3))
