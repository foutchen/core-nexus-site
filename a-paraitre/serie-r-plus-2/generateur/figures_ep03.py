# -*- coding: utf-8 -*-
"""Dessins de l'épisode 3 : les trois soleils de midi, le chemin de l'air, le niveau du sol, les trois toits."""
import os, math, plans
from dessin import *
import maison as m
BX = '#8B3A4E'; SO = '#c08a1e'; tan = lambda a: math.tan(math.radians(a))
I = lambda x, y, z=0: ((x-y)*.866, (x+y)*.5+z)
def astre(D, x, y, r, c='#f1cf73'):
    D.circ(x, y, r, c, SO, 1.6)
    for i in range(12): g = math.radians(i*30); D.line(x+r*1.25*math.cos(g), y+r*1.25*math.sin(g), x+r*1.6*math.cos(g), y+r*1.6*math.sin(g), SO, 2)
def soleils():
    """coupe d'un étage (x = 5,7) avec le soleil de midi en juin, aux équinoxes et en décembre"""
    D = Dessin(-3.9, -1.25, 11.6, 8.15, 48); H = m.H; zb, zc = H-.24, 2.5; h6, h12 = m.soleil(23.44, 12)[0], m.soleil(-23.44, 12)[0]
    # arc du ciel et trois soleils, aux vrais angles vus du milieu de la maison
    cx, cy, R = 4.0, 1.95, 5.1; D.poly([(cx+R*math.cos(math.radians(g)), cy+R*math.sin(math.radians(g))) for g in range(38, 143, 4)], 'none', '#dcc48a', 2, '7 7', False)
    P = {'dec': 180-h12, 'equ': 85.2, 'juin': h6}; S = {k: (cx+R*math.cos(math.radians(g)), cy+R*math.sin(math.radians(g))) for k, g in P.items()}
    # ombres : balcon au sud en décembre, casquette au nord en juin
    yb = -1.325; xb = yb+zb/tan(h12); D.poly([(yb, zb), (xb, 0), (-.03, 0), (-.03, zb)], '#c9ced6', 'none', op=.75)
    yn = 8.925; zn = zc-.8*tan(h6); D.poly([(8.125, zn), (8.125, zc), (yn, zc)], '#c9ced6', 'none', op=.85)
    D.poly([(8.0, 0), (8.0, zn), (8.0-zn/tan(h6), 0)], '#f6dfa0', 'none')
    for k, (x0, z0), a in (('dec', (xb, 0), 180-h12), ('juin', (8.125, zn), h6)):
        L0 = 5.5 if k == 'dec' else 4.5; x1, z1 = x0+L0*math.cos(math.radians(a)), z0+L0*math.sin(math.radians(a)); D.line(x1, z1, x0, z0, SO, 2.6, fin=11)
    x1 = 9.9; D.line(x1+2.3*math.cos(math.radians(h6)), .0+2.3*math.sin(math.radians(h6)), x1, 0, SO, 2, '8 5', fin=10) if 0 else None
    # gros œuvre
    D.rect(-.125, -.2, 8.125, 0, MUR); D.rect(yb, -.24, -.125, 0, MUR); D.rect(-.125, H-.2, 8.125, H, MUR); D.rect(yb, zb, -.125, H, MUR)
    for y in (0, 4, 8): D.rect(y-.125, H-.4, y+.125, H-.2, MUR)
    for y in (0, 8): D.rect(y-.125, 2.4, y+.125, 2.66, MUR); D.rect(y-.035, 0, y+.035, 2.4, '#bcd6de', INK, 1)
    D.rect(8.125, zc, yn, zc+.1, MUR)
    D.rect(-1.30, 0, -1.25, 1.0, '#9fc0c6', GR, .8); D.line(-1.35, 1.02, -1.2, 1.02, INK, 4)
    D.rect(1.1, .70, 2.1, .76, BOIS); D.line(1.25, 0, 1.25, .7, BOIS, 4); D.line(1.95, 0, 1.95, .7, BOIS, 4); plans.perso(D, 3.0, 0); D.rect(4.9, 0, 6.8, .88, '#ece5d8', GR, .8); D.rect(4.86, .88, 6.84, .94, '#fff', GR, .8)
    D.t(1.9, 2.15, 'séjour', 19, INK, 600); D.t(5.85, 2.15, 'cuisine', 19, INK, 600)
    for k, (x, y) in S.items(): astre(D, x, y, .36)
    D.t(S['dec'][0]-.85, S['dec'][1]+.25, '21 décembre', 19, INK, 600, 'end'); D.t(S['dec'][0]-.85, S['dec'][1]-.2, '71,4°, au sud', 18, GR, 400, 'end')
    D.t(S['equ'][0], S['equ'][1]+.72, 'équinoxes, 85,2°', 19, INK, 600)
    D.t(S['juin'][0]+.85, S['juin'][1]+.05, '21 juin', 19, INK, 600, 'start'); D.t(S['juin'][0]+.85, S['juin'][1]-.4, '61,8°, au nord', 18, GR, 400, 'start')
    D.cote(yb, 3.42, -.125, 3.42, '1,20', BX, 18); D.cote(8.125, 3.42, yn, 3.42, '0,80', BX, 18)
    D.cote(9.25, zn, 9.25, zc-.1, '', GR); D.t(9.42, 1.6, '1,39 m', 19, INK, 600, 'start'); D.t(9.42, 1.2, 'à l’ombre', 18, GR, 400, 'start')
    D.cote(9.25, 0, 9.25, zn, '', SO); D.t(9.42, .5, '1,01 m', 19, SO, 600, 'start'); D.t(9.42, .1, 'au soleil', 18, SO, 400, 'start')
    D.t(-3.8, 1.75, 'toute la', 18, GR, 400, 'start'); D.t(-3.8, 1.35, 'baie est à', 18, GR, 400, 'start'); D.t(-3.8, .95, 'l’ombre', 18, GR, 400, 'start')
    D.t(-3.8, -.95, 'SUD, la rue', 18, GR, 600, 'start'); D.t(11.5, -.95, 'NORD, la cour', 18, GR, 600, 'end')
    return D
def courbe(D, P, c, w=5, k=17, dash=None):
    """ligne souple par les points P, terminée par une pointe"""
    Q = []
    for i in range(len(P)-1):
        p0, p1, p2, p3 = P[max(i-1, 0)], P[i], P[i+1], P[min(i+2, len(P)-1)]
        for j in range(14):
            t = j/14; Q.append(tuple(.5*(2*p1[a]+(p2[a]-p0[a])*t+(2*p0[a]-5*p1[a]+4*p2[a]-p3[a])*t*t+(3*p1[a]-p0[a]-3*p2[a]+p3[a])*t**3) for a in (0, 1)))
    Q.append(P[-1]); g = math.atan2(Q[-1][1]-Q[-3][1], Q[-1][0]-Q[-3][0]); e = (Q[-1][0]-.2*math.cos(g), Q[-1][1]-.2*math.sin(g)); D.poly(Q[:-1]+[e], 'none', c, w, dash, False, join='round'); D._pointe(*e, *Q[-1], c, w, k)
def vent():
    D = plans.fond(1, (-1.9, -3.9, 17.0, 11.2), 41, pieces=False, meub=.3)
    D.o = [q for q in D.o if not any('>'+w+'<' in q for w in ('Réfr.', 'Fridge', 'monte', 'up'))]
    D.hach(-.55, .1, -.2, 7.9, SO, .28, 1.4); D.hach(15.4, .1, 15.75, 7.9, SO, .28, 1.4)
    for x in (4.75, 5.75): courbe(D, [(x-1.1, -3.0), (x-.35, -.6), (x-.1, 2.3), (x-.1, 5.2), (x+.15, 9.6)], AIR, 5.5)
    courbe(D, [(8.3, -3.0), (9.1, -.6), (8.9, 1.7), (7.0, 3.1), (6.5, 5.2), (6.4, 7.0), (6.55, 9.6)], AIR, 5.5)
    courbe(D, [(1.0, -3.0), (1.55, -.5), (1.5, 1.6), (2.15, 2.4), (2.7, 1.4), (2.45, -.9)], '#a9775f', 4, 14, '9 6')
    courbe(D, [(9.0, 9.7), (9.15, 8.3), (9.0, 6.0), (9.7, 5.2), (10.3, 6.1), (10.15, 9.0)], '#a9775f', 4, 14, '9 6')
    for x, y, t in ((8.9, 3.2, 'séjour'), (5.3, 7.2, 'cuisine'), (1.62, 3.0, 'chambre 2'), (9.5, 4.55, 'chambre 1'), (1.9, 6.6, 'bains'), (13.8, 2.1, 'escalier')): D.t(x, y, t, 20, INK, 600, halo=True)
    D.t(12.6, -2.4, 'vent du sud-sud-ouest', 20, AIR, 600); D.t(5.6, 10.25, 'l’air traverse', 20, AIR, 600); D.t(11.0, 9.2, 'une seule façade', 19, '#a9775f', 600, 'start'); D.t(-1.8, -3.55, 'une seule façade', 19, '#a9775f', 600, 'start')
    D.t(-.95, 4.0, 'soleil du soir', 19, SO, 600, rot=-90); D.t(16.5, 4.0, 'soleil du matin', 19, SO, 600, rot=-90); D.nord(15.9, 9.5, 1.15)
    return D
def niveau():
    """coupe du sol autour de la maison, hauteurs étirées 4 fois"""
    K = 4; D = Dessin(-7.6, -7.9, 12.0, 6.5, 41); z = lambda v: v*K
    prof = [(-7.6, z(-.38)), (-5.6, z(-.38)), (-5.6, z(-.34)), (-3.0, z(-.30)), (0, z(-.15)), (0, z(-.3)), (5, z(-.3)), (5, z(-.15)), (8, z(-.30)), (12, z(-.34))]
    D.poly([(-7.6, -7.9)]+prof+[(12, -7.9)], '#e9dfcb'); D.rect(0, z(-.42), 5, z(-.15), '#d8c39a')     # remblai mince
    for x in (0, 5): D.rect(x-.85, z(-1.5), x+.85, z(-1.05), '#c9ced2', INK, 1.3); D.rect(x-.13, z(-1.05), x+.13, z(-.15), '#c9ced2', INK, 1.3)
    D.line(-7.6, 0, -.3, 0, BX, 2, '3 5'); D.line(-7.6, z(-.11), -3.5, z(-.11), EAU, 3, '10 7'); D.t(-5.55, z(-.11)-.55, 'eau la plus haute', 19, EAU, 600)
    D.rect(-.13, z(-.15), 5.13, 0, MUR); D.rect(-.13, 0, .13, 5.6, MUR); D.rect(4.87, 0, 5.13, 1.2, MUR); D.rect(4.87, 4.6, 5.13, 5.6, MUR); D.rect(4.96, 1.2, 5.04, 4.6, '#bcd6de', INK, 1); D.t(2.5, 2.8, 'logement', 20, INK, 600)
    D.poly([(-7.6, z(-.38)), (-5.6, z(-.38)), (-5.6, z(-.34))], 'none', INK, 2.4, None, False); D.rect(-7.6, z(-.42), -5.6, z(-.38), '#8f989e'); D.poly([(-5.6, z(-.34)), (-3, z(-.30)), (-.13, z(-.15))], 'none', INK, 2.6, None, False); D.poly([(5.13, z(-.15)), (8, z(-.30)), (12, z(-.34))], 'none', INK, 2.6, None, False)
    D.fl(-.5, z(-.15)+.45, -3.0, z(-.30)+.5, EAU, 4); D.fl(5.5, z(-.15)+.45, 8.0, z(-.30)+.5, EAU, 4); D.t(-1.75, 1.05, '5 %', 23, EAU, 600); D.t(6.75, 1.05, '5 %', 23, EAU, 600)
    D.cote(-3, 2.0, -.13, 2.0, '3 m', BX, 20); D.cote(5.13, 2.0, 8, 2.0, '3 m', BX, 20); D.t(-4.9, z(-.5)-.35, 'rue', 20, INK, 600) if 0 else None
    # descente de pluie du toit, puis tuyau enterré qui contourne la maison et sort dans le caniveau de la rue
    D.line(5.42, 5.6, 5.42, z(-.52), EAU, 7); D.poly([(5.42, z(-.52)), (-5.3, z(-.72)), (-6.3, z(-.74))], 'none', EAU, 7, '14 8', False, join='round'); D.rect(-6.95, z(-.84), -6.25, z(-.38), '#fff', INK, 2)
    D.t(-6.6, z(-.84)-.6, 'caniveau', 18, INK, 600); D.t(8.9, 5.0, 'pluie du toit', 19, EAU, 600); D.fl(7.05, 5.05, 5.65, 4.7, EAU, 2); D.et(2.5, z(-.9), 'vers la rue', 19, EAU, f='#e9dfcb')
    D.line(-3.6, 0, 7.3, 0, BX, 1.6, '5 5') if 0 else None; D.t(-5.55, .2, '±0,00', 21, BX, 600); D.t(2.5, .28, '±0,00', 21, BX, 600)
    D.t(2.5, z(-1.28), 'semelles dans le sol en place', 19, INK, 600) if 0 else None; D.t(-7.4, -6.9, 'semelles dans le sol en place, pas dans le remblai', 19, INK, 600, 'start'); D.t(-7.4, -7.5, 'hauteurs étirées 4 fois pour voir les pentes', 17, GR, 400, 'start')
    return D
def toits():
    D = Dessin(0, 0, 6.6, 9.2, 100, '#F7F5F0'); k = .275; L, P, h = 6.0, 4.0, 2.5
    R = [('Deux pans', ['+ évacue le mieux, coûte peu', '− pignons à bien tenir au vent', '− pas de terrasse utile'], 'g'), ('Quatre pans', ['+ résiste le mieux au vent', '+ protège les quatre murs', '− charpente plus compliquée'], 'h'), ('Toit plat, le nôtre', ['+ place pour clim et solaire', '− étanchéité à entretenir', '− déconseillé sous forte pluie'], 'p')]
    for i, (t, Z, f) in enumerate(R):
        y1 = 9.08-i*3.03; y0 = y1-2.92; D.rect(.1, y0, 6.5, y1, '#fff', INK if f != 'p' else BX, 1.6 if f != 'p' else 3, rx=16); ox, oy = 1.5, y0+.3
        J = lambda x, y, z=0: (ox+I(x, y, z)[0]*k, oy+I(x, y, z)[1]*k)
        Q = lambda pts, fi, w=1.4: D.poly([J(*p) for p in pts], fi, INK, w, join='round')
        D.poly([J(-.6, -.6), J(L+.6, -.6), J(L+.6, P+.6), J(-.6, P+.6)], '#e7ead9'); Q([(0, 0, 0), (0, P, 0), (0, P, h), (0, 0, h)], '#d6ccba'); Q([(0, 0, 0), (L, 0, 0), (L, 0, h), (0, 0, h)], '#e9e0cf')
        for a in (.8, 2.5, 4.2): Q([(a, 0, .7), (a+1, 0, .7), (a+1, 0, 1.9), (a, 0, 1.9)], '#9db7bf', 1)
        o = .45; z0 = h-.05; zr = h+2.0; fl = lambda a, b: D.fl(*J(*a), *J(*b), EAU, 4)
        if f == 'g':
            Q([(0, 0, h), (0, P, h), (0, P/2, h+1.75)], '#d6ccba'); Q([(-o, P/2, zr), (L+o, P/2, zr), (L+o, P+o, z0-.3), (-o, P+o, z0-.3)], '#a95f43'); Q([(-o, -o, z0-.3), (L+o, -o, z0-.3), (L+o, P/2, zr), (-o, P/2, zr)], '#c67a5a')
            for a in (1.2, 3.0, 4.8): fl((a, P/2-.3, zr-.35), (a, -.1, z0+.05))
        elif f == 'h':
            a, b = 2.0, L-2.0; Q([(-o, P+o, z0-.3), (L+o, P+o, z0-.3), (b, P/2, zr), (a, P/2, zr)], '#96523a'); Q([(-o, -o, z0-.3), (-o, P+o, z0-.3), (a, P/2, zr)], '#a95f43'); Q([(-o, -o, z0-.3), (L+o, -o, z0-.3), (b, P/2, zr), (a, P/2, zr)], '#c67a5a')
            for q in (2.2, 3.8): fl((q, P/2-.3, zr-.35), (q, -.1, z0+.05))
            fl((a-.5, P/2, zr-.55), (.05, P/2, z0+.1))
        else:
            e, zt, zp = .3, h+.75, h+.1; Q([(e, e, zp), (L-e, e, zp), (L-e, P-e, zp), (e, P-e, zp)], '#dfe3e4'); Q([(e, P-e, zp), (L-e, P-e, zp), (L-e, P-e, zt), (e, P-e, zt)], '#cbbfa9', 1); Q([(L-e, e, zp), (L-e, P-e, zp), (L-e, P-e, zt), (L-e, e, zt)], '#b9ad96', 1)
            Q([(0, 0, 0), (0, P, 0), (0, P, zt), (0, 0, zt)], '#d6ccba'); Q([(0, 0, 0), (L, 0, 0), (L, 0, zt), (0, 0, zt)], '#e9e0cf')
            for a in (.8, 2.5, 4.2): Q([(a, 0, .7), (a+1, 0, .7), (a+1, 0, 1.9), (a, 0, 1.9)], '#9db7bf', 1)
            for p in ([(0, 0), (e, e), (e, P-e), (0, P)], [(0, 0), (L, 0), (L-e, e), (e, e)], [(L, 0), (L, P), (L-e, P-e), (L-e, e)], [(0, P), (L, P), (L-e, P-e), (e, P-e)]): Q([(a, b, zt) for a, b in p], '#f6f1e6', 1)
            for q in (1.7, 3.3): fl((q, 1.15, zp), (q, P-.6, zp))
            D.t(*J(4.75, 1.75, zp), '2 %', 20, EAU, 600)
        D.t(3.98 if 0 else 3.75, y1-.55, t, 22, BX if f == 'p' else INK, 600, 'start')
        for j, zt_ in enumerate(Z): D.t(3.75, y1-1.0-j*.42, zt_[2:], 17.5, INK, 400, 'start'); c = '#3f7f72' if zt_[0] == '+' else '#A2492F'; X, Y = 3.56, y1-.94-j*.42; D.line(X-.07, Y, X+.07, Y, c, 3.4); D.line(X, Y-.07, X, Y+.07, c, 3.4) if zt_[0] == '+' else None
    return D
FIG = {'ep03-trois-soleils': (soleils, '', 'Coupe d’un étage avec les trois soleils de midi et les ombres du balcon et de la casquette', '', None), 'ep03-chemin-de-l-air': (vent, '', 'Plan d’un logement : l’air traverse le séjour et la cuisine, les chambres n’ont qu’une façade', '', None),
       'ep03-niveau-et-pentes': (niveau, '', 'Coupe du sol autour de la maison : niveau zéro, pentes, pluie vers la rue', '', None), 'ep03-trois-toits': (toits, '', 'Trois toits comparés : deux pans, quatre pans, toit plat', '', None)}
TR = {'séjour': 'living', 'cuisine': 'kitchen', '21 décembre': '21 December', '71,4°, au sud': '71.4°, south', 'équinoxes, 85,2°': 'equinoxes, 85.2°', '21 juin': '21 June', '61,8°, au nord': '61.8°, north', 'à l’ombre': 'in shade', 'au soleil': 'in the sun', 'toute la': 'the whole', 'baie est à': 'window is', 'l’ombre': 'in shade',
 'SUD, la rue': 'SOUTH, street', 'NORD, la cour': 'NORTH, yard', 'chambre 1': 'bedroom 1', 'chambre 2': 'bedroom 2', 'bains': 'bathroom', 'escalier': 'stairs', 'vent du sud-sud-ouest': 'south-south-west wind', 'l’air traverse': 'air flows through', 'une seule façade': 'one side only', 'soleil du soir': 'evening sun', 'soleil du matin': 'morning sun',
 'eau la plus haute': 'highest water', '5 %': '5%', '2 %': '2%', 'logement': 'flat', 'rue': 'street', 'infiltration': 'soakaway', 'caniveau': 'street gutter', 'pluie du toit': 'roof water', 'vers la rue': 'to the street', 'semelles dans le sol en place, pas dans le remblai': 'footings in natural ground, not in the fill', 'hauteurs étirées 4 fois pour voir les pentes': 'heights stretched 4 times to show the falls',
 'Deux pans': 'Gable roof', 'Quatre pans': 'Hip roof', 'Toit plat, le nôtre': 'Flat roof, ours', 'évacue le mieux, coûte peu': 'sheds water best, cheap', 'pignons à bien tenir au vent': 'gables need wind bracing', 'pas de terrasse utile': 'no usable terrace', 'résiste le mieux au vent': 'best in strong wind', 'protège les quatre murs': 'protects all four walls', 'charpente plus compliquée': 'more complex roof frame',
 'place pour clim et solaire': 'room for AC and solar', 'étanchéité à entretenir': 'waterproofing to maintain', 'déconseillé sous forte pluie': 'not advised in heavy rain',
 'Coupe d’un étage avec les trois soleils de midi et les ombres du balcon et de la casquette': 'Section of one floor with the three noon suns and the shade of the balcony and the canopy', 'Plan d’un logement : l’air traverse le séjour et la cuisine, les chambres n’ont qu’une façade': 'Plan of a flat: air flows through the living room and kitchen, the bedrooms have one outside wall',
 'Coupe du sol autour de la maison : niveau zéro, pentes, pluie vers la rue': 'Section of the ground around the house: level zero, falls, rain to the street', 'Trois toits comparés : deux pans, quatre pans, toit plat': 'Three roofs compared: gable, hip, flat'}
if __name__ == '__main__': plans.sortir(FIG, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'figures'), tr=TR, pdf=False)
