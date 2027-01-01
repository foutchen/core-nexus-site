# -*- coding: utf-8 -*-
"""Dessins de l'épisode 15 : méthode de palette, trois palettes d'exemple, les matières de la façade, les sols."""
import os, plans
from dessin import *
import maison as m
ICI = os.path.dirname(os.path.abspath(__file__))
# Trois palettes d'EXEMPLE : base, bois, couleur 1, couleur 2, touche. La palette de la maison est MAI, plus bas.
PAL = [('Exemple A : terre et ardoise', '#f2ebdc', '#a86f3c', '#4f6d84', '#cda65c', '#a94f2b', ('sable clair', 'bois', 'bleu ardoise', 'ocre doux', 'terre cuite')),
       ('Exemple B : jardin', '#eff0e6', '#7a5436', '#7d8f68', '#8fa7b3', '#b98a2f', ('lin', 'bois foncé', 'vert sauge', 'bleu gris', 'moutarde')),
       ('Exemple C : bord de mer', '#f4f1ea', '#c19a6b', '#2f6468', '#d6c089', '#8e4136', ('écru', 'bois blond', 'bleu pétrole', 'paille', 'brique'))]
def mel(a, b, k):
    """mélange de deux teintes : k = 0 donne a, k = 1 donne b"""
    A, B = ([int(z[i:i+2], 16) for i in (1, 3, 5)] for z in (a, b)); return '#'+''.join(f'{round(u+(v-u)*k):02x}' for u, v in zip(A, B))
def R(D, x, y, w, h, f, c=INK, l=1.8, rx=0, op=1): D.rect(x, y, x+w, y+h, f, c, l, rx=rx, op=op)
def bois(D, x, y, w, h):
    R(D, x, y, w, h, BOIS, '#7b4d25', 1.6, 6)
    for i in range(1, 6): D.line(x+w*i/6, y+4, x+w*i/6, y+h-4, '#7b4d25', 2)
def pierre(D, x, y, w, h):
    R(D, x, y, w, h, PI, '#9c8d6e', 1.6, 6); n_ = 4
    for i in range(1, n_): D.line(x, y+h*i/n_, x+w, y+h*i/n_, '#9c8d6e', 2)
    for i in range(n_):
        for q in ((.35, .8) if i % 2 else (.2, .6)): D.line(x+w*q, y+h*i/n_, x+w*q, y+h*(i+1)/n_, '#9c8d6e', 2)
def claustra(D, x, y, w, h):
    R(D, x, y, w, h, '#3a2a22', TC, 2, 6); nx = round(w/22); p = w/nx; ny = round(h/p); q = h/ny
    for i in range(nx):
        for j in range(ny):
            if (i+j) % 2: D.line(x+i*p, y+(j+.5)*q, x+(i+1)*p, y+(j+.5)*q, TC, 3.4)
            else: D.line(x+(i+.5)*p, y+j*q, x+(i+.5)*p, y+(j+1)*q, TC, 3.4)
    for i in range(1, nx): D.line(x+i*p, y, x+i*p, y+h, '#c0623a', 3)
    for j in range(1, ny): D.line(x, y+j*q, x+w, y+j*q, '#c0623a', 3)
def methode():
    D = Dessin(0, 0, 900, 880, 1); b, bo, c1, c2, to = PAL[0][1:6]; Y = lambda k: 880-k*146+34   # bas de la bande de l'étape k
    for k, t, z in ((1, 'Partir des matières', 'celles de la façade'), (2, 'Une base claire', 'murs, sols, plafond'), (3, 'Deux couleurs', 'qui se répondent'), (4, 'Une seule touche', 'un objet fort'), (5, 'Essayer sur place', 'le jour, puis le soir')):
        y = Y(k); D.circ(46, y+48, 26, '#8B3A4E', 'none'); D.t(46, y+39, str(k), 27, '#fff', 600); D.t(92, y+54, t, 25, INK, 600, 'start'); D.t(92, y+24, z, 21, GR, 400, 'start'); D.line(24, y-34, 876, y-34, CL, 1.4)
    for x, f, t in ((400, bois, 'bois'), (565, pierre, 'pierre'), (730, claustra, 'terre cuite')): f(D, x, Y(1)+18, 140, 76); D.t(x+70, Y(1)-9, t, 21, INK)
    R(D, 400, Y(2), 470, 92, b, GR, 1.6, 8); D.t(635, Y(2)+38, 'sable clair', 22, INK)
    R(D, 400, Y(3), 228, 92, c1, 'none', 0, 8); R(D, 642, Y(3), 228, 92, c2, 'none', 0, 8); D.t(514, Y(3)+38, 'bleu ardoise', 22, '#fff', 600); D.t(756, Y(3)+38, 'ocre doux', 22, INK, 600)
    R(D, 400, Y(4), 92, 92, to, 'none', 0, 8); D.t(512, Y(4)+38, 'terre cuite', 22, INK, 400, 'start')
    for x, fo, a, t in ((400, '#eef3f6', c1, 'lumière du jour'), (642, '#f6dfb4', mel(c1, '#8a6a3a', .35), 'lampe de 2 700 K')): R(D, x, Y(5)+18, 228, 76, fo, GR, 1.4, 8); R(D, x+64, Y(5)+28, 100, 56, a, 'none', 0, 4); D.t(x+114, Y(5)-9, t, 21, INK)
    D.t(24, 92, 'Le dosage, en gros', 23, INK, 600, 'start'); x = 24
    for p, f, t, c in ((.60, b, '60 % de base', INK), (.30, c1, '30 % de couleurs', '#fff'), (.10, to, '10 %', '#fff')): R(D, x, 14, 852*p, 60, f, GR, 1.4); D.t(x+426*p, 36, t, 22, c, 600); x += 852*p
    return D
def salon(D, oy, P, maison=False):
    t, b, bo, c1, c2, to, noms = P; X = 20; W = 860; o1, o2, cl = mel(c1, '#000000', .28), mel(c2, '#000000', .25), mel(c2, '#ffffff', .5)
    if maison: cl = '#d8c9ae'
    D.t(X, oy+392, t, 25, INK, 600, 'start')
    y = oy+96; R(D, X, y, W, 280, b, 'none', 0, 10); R(D, X, y, W, 74, '#d9d2c4', 'none', 0); D.line(X, y+74, X+W, y+74, '#b9b0a0', 1.6)
    # baie et rideaux
    R(D, X+34, y+86, 150, 168, '#dfe9ec', INK, 2); D.line(X+109, y+86, X+109, y+254, INK, 2)
    for x in (X+18, X+160):
        R(D, x, y+78, 44, 182, cl, 'none', 0, 3)
        for i in (11, 22, 33): D.line(x+i, y+80, x+i, y+258, mel(cl, '#000000', .14), 2)
    D.line(X+10, y+262, X+212, y+262, INK, 4)
    # tapis sous tous les sièges
    D.poly([(X+236, y+56), (X+778, y+56), (X+826, y+10), (X+196, y+10)], cl, GR, 1.2); D.poly([(X+252, y+50), (X+764, y+50), (X+800, y+16), (X+220, y+16)], 'none', c1, 3)
    if maison:
        for i in range(13):
            x, f = X+262+i*41, (to, c1, c2)[i % 3]; D.poly([(x-15, y+33), (x, y+45), (x+15, y+33), (x, y+21)], f, 'none')
    # tableau : l'objet fort
    R(D, X+372, y+186, 150, 78, '#fff', INK, 2.4); R(D, X+382, y+194, 62, 62, to, 'none', 0); R(D, X+450, y+226, 62, 30, c1, 'none', 0); R(D, X+450, y+194, 62, 26, c2, 'none', 0)
    # canapé
    for x in (X+290, X+590): R(D, x, y+30, 12, 18, bo, 'none', 0)
    R(D, X+286, y+78, 320, 86, c1, 'none', 0, 16); R(D, X+270, y+44, 352, 56, c1, 'none', 0, 12); R(D, X+262, y+44, 40, 88, c1, o1, 1.4, 12); R(D, X+590, y+44, 40, 88, c1, o1, 1.4, 12); D.line(X+446, y+48, X+446, y+150, o1, 2); D.line(X+302, y+98, X+590, y+98, o1, 2)
    R(D, X+312, y+98, 54, 50, to, 'none', 0, 9); R(D, X+524, y+98, 54, 50, c2, 'none', 0, 9)
    # table basse
    R(D, X+380, y+44, 140, 11, bo, INK, 1.2, 3); D.line(X+394, y+44, X+394, y+14, bo, 6); D.line(X+506, y+44, X+506, y+14, bo, 6)
    # lampadaire
    D.line(X+660, y+40, X+660, y+200, INK, 4); D.line(X+644, y+40, X+676, y+40, INK, 5); D.poly([(X+632, y+196), (X+688, y+196), (X+674, y+238), (X+646, y+238)], '#fbf4e2', INK, 1.8)
    # fauteuil de bois
    R(D, X+716, y+84, 92, 78, c2, o2, 1.4, 12); R(D, X+706, y+52, 112, 38, c2, o2, 1.4, 9); 
    for x in (X+700, X+814): D.line(x, y+18, x, y+108, bo, 8)
    D.line(X+696, y+108, X+720, y+108, bo, 8); D.line(X+804, y+108, X+828, y+108, bo, 8); R(D, X+738, y+88, 46, 42, to, 'none', 0, 8)
    if maison: return
    # échantillons
    w = W/5
    for i, (f, z) in enumerate(zip((b, bo, c1, c2, to), noms)): R(D, X+i*w+4, oy+44, w-8, 40, f, GR, 1.2, 6); D.t(X+i*w+w/2, oy+16, z, 21, INK)
def palettes():
    D = Dessin(0, 0, 900, 1310, 1)
    for i, P in enumerate(PAL): salon(D, 880-i*438, P)
    return D
MAI = ('Le séjour', '#eee4d0', '#a86f3c', '#1f5160', '#c2922e', '#b4552d', ()); SAUGE = '#869a6f'
def choix():
    """la palette retenue pour la maison, d'après les rendus validés du séjour et de la cuisine"""
    D = Dessin(0, 0, 900, 930, 1); _, b, bo, c1, c2, to, _n = MAI; salon(D, 505, MAI, True)
    X, W, y = 20, 860, 150; D.t(X, 545, 'La cuisine', 25, INK, 600, 'start')
    R(D, X, y, W, 378, b, 'none', 0, 10); R(D, X, y, W, 62, '#d9d2c4', 'none', 0); D.line(X, y+62, X+W, y+62, '#b9b0a0', 1.6)
    # baie, colonne de bois, meubles
    R(D, X+24, y+62, 190, 228, '#dfe9ec', INK, 2); D.line(X+119, y+62, X+119, y+290, INK, 2); R(D, X+720, y+46, 112, 262, bo, mel(bo, '#000000', .3), 1.6)
    for i in range(1, 6): D.line(X+720, y+46+i*43, X+832, y+46+i*43, mel(bo, '#000000', .16), 1.6)
    D.line(X+738, y+110, X+738, y+200, INK, 5)
    R(D, X+250, y+136, 470, 62, '#f7f4ee', GR, 1.2); R(D, X+250, y+128, 470, 10, '#f7f4ee', INK, 1.4); R(D, X+250, y+56, 470, 72, SAUGE, mel(SAUGE, '#000000', .3), 1.6); R(D, X+250, y+46, 470, 10, '#2a2e30')
    R(D, X+250, y+198, 470, 92, '#dccfb7', GR, 1.4)
    for i in range(1, 4): D.line(X+250+i*117.5, y+56, X+250+i*117.5, y+128, mel(SAUGE, '#000000', .3), 1.6); D.line(X+250+i*117.5, y+198, X+250+i*117.5, y+290, GR, 1.2)
    # îlot de pierre, tabourets, suspensions
    R(D, X+300, y+12, 360, 92, '#e6e1d7', GR, 1.6); R(D, X+288, y+98, 384, 14, '#f7f4ee', INK, 1.4)
    for i in range(4):
        x = X+338+i*84; R(D, x, y+70, 58, 15, to, mel(to, '#000000', .3), 1.4, 7); D.line(x+12, y+70, x+6, y-6, bo, 5); D.line(x+46, y+70, x+52, y-6, bo, 5)
    for x in (X+390, X+480, X+570): D.line(x, y+378, x, y+262, INK, 2.4); D.poly([(x-32, y+226), (x+32, y+226), (x+17, y+264), (x-17, y+264)], to, mel(to, '#000000', .3), 1.4, join='round')
    w = W/6
    for i, (f, z) in enumerate(((b, 'sable'), (bo, 'bois'), (c1, 'bleu pétrole'), (c2, 'moutarde'), (to, 'terre cuite'), (SAUGE, 'vert sauge'))): R(D, X+i*w+4, 58, w-8, 52, f, GR, 1.2, 6); D.t(X+i*w+w/2, 26, z, 21, INK)
    return D
def facade():
    F = plans.facade_sud(); H = 800; D = Dessin(0, 0, 900, H, 1); k = 900/806
    D.a(f'<svg x="0" y="0" width="900" height="{528*k:.1f}" viewBox="78 42 806 528">{"".join(F.o)}</svg>')
    yb = H-528*k
    for x, c, zc, t in ((139, BOIS, 355, ('Lames de bois', 'ombrent la chambre', 'à nourrir, à surveiller')), (360, '#e2d6c1', 168, ('Enduit clair', 'renvoie le soleil', 'se salit, se repeint')), (572, PI, 181, ('Cadre de pierre', 'demande peu de soin', 'lourd à accrocher')), (785, TC, 330, ('Claustra', 'laisse passer l’air', 'prend la poussière'))):
        D.circ(x, yb+zc, 9, '#fff', INK, 2.6); D.line(x, yb+zc-9, x, 176, '#fff', 6); D.line(x, yb+zc-9, x, 176, INK, 2.6); R(D, x-30, 134, 60, 40, c, INK, 2, 6)
        D.t(x, 100, t[0], 20, INK, 600); D.t(x, 68, t[1], 19.5, '#3f6b4a'); D.t(x, 38, t[2], 19.5, '#8a3c24')
    return D
SEC, EAU_, DEH = '#ece3d0', '#a9c8da', '#c9b48f'
def sols():
    D = plans.fond(1, (-.7, -5.2, 15.9, 8.5), 54, pieces=False, meub=0)
    D.rect(-.125, -1.325, 11.525, -.125, DEH, INK, 1.4)
    for r in m.ROOMS:
        f = EAU_ if r[0] in ('Salle de bains', "Salle d'eau", 'Buanderie') else SEC
        for q in r[1]: D.rect(*q, f, f, 2)
    D.rect(11.475, 2.6, 15.075, 5.25, DEH); D.rect(12.525, .125, 15.075, 3.0, DEH)
    for x0, x1 in (m.ST['xe'], m.ST['xw']):
        for i in range(9): D.line(x0, m.ST['y1']+i*.27, x1, m.ST['y1']+i*.27, INK, 1.2)
        D.rect(x0, m.ST['y1'], x1, m.ST['y2'], 'none', INK, 1.2)
    D.rect(12.525, .125, 15.075, m.ST['y1'], 'none', INK, 1.2); D.rect(11.4, 2.6, 11.5, 3.0, MUR) if 0 else None
    plans.meubles(D, .55, INK, ('baignoire', 'douche', 'wc', 'vasque', 'evier', 'machine')); plans.murs(D, 1, '#8d979e')
    for x, y, t, k in ((7.2, 1.7, 'Séjour et repas', 23), (5.7, 6.2, 'Cuisine', 23), (1.95, 2.0, 'Chambre 2', 22), (9.5, 6.2, 'Chambre 1', 22), (2.25, 6.3, 'Salle de bains', 20), (13.95, 6.35, 'Douche', 20), (13.3, 4.3, 'Palier', 21), (5.7, -.85, 'Balcon', 22)): D.t(x, y-.1, t, k, INK, 600, halo=t in ('Salle de bains', 'Douche'))
    y = -2.15
    for f, a, b in ((SEC, 'Pièces sèches et cuisine', 'grès cérame mat, facile à laver'), (EAU_, 'Salle de bains, douche, buanderie', 'carrelage antidérapant pieds nus, classe B'), (DEH, 'Balcon, palier, escalier', 'carrelage antidérapant R11, nez de marche visible')):
        D.rect(-.3, y-.42, .55, y+.34, f, INK, 1.6, rx=6); D.t(.85, y+.04, a, 23, INK, 600, 'start'); D.t(.85, y-.42, b, 21, GR, 400, 'start'); y -= 1.08
    return D
FIG = {'ep15-choix': (choix, '', 'La palette de la maison, au séjour et à la cuisine', '', None), 'ep15-methode': (methode, '', 'Construire une palette en cinq étapes, avec un exemple', '', None), 'ep15-palettes': (palettes, '', 'Trois palettes d’exemple pour un séjour', '', None),
       'ep15-facade': (facade, '', 'Les matières de la façade sud', '', None), 'ep15-sols': (sols, '', 'Quel sol dans quelle pièce', '', None)}
TR = {'Le séjour': 'The living room', 'La cuisine': 'The kitchen', 'sable': 'sand', 'La palette de la maison, au séjour et à la cuisine': 'The house palette, in the living room and the kitchen', 'Exemple A : terre et ardoise': 'Example A: earth and slate', 'Exemple B : jardin': 'Example B: garden', 'Exemple C : bord de mer': 'Example C: seaside', 'sable clair': 'light sand', 'bois': 'timber', 'bleu ardoise': 'slate blue', 'pierre': 'stone', 'terre cuite': 'terracotta', 'lin': 'linen', 'bois foncé': 'dark timber', 'vert sauge': 'sage green', 'paille': 'straw', 
 'écru': 'ecru', 'bois blond': 'pale timber', 'bleu pétrole': 'petrol blue', 'bleu gris': 'grey blue', 'ocre doux': 'soft ochre', 'moutarde': 'mustard', 'brique': 'brick', 'Partir des matières': 'Start from materials', 'celles de la façade': 'those of the front', 'Une base claire': 'A light base', 'murs, sols, plafond': 'walls, floors, ceiling', 'Deux couleurs': 'Two colours', 'qui se répondent': 'that answer each other', 'Une seule touche': 'A single accent', 'un objet fort': 'one strong object',
 'Essayer sur place': 'Try it in the room', 'le jour, puis le soir': 'by day, then at night', 'lumière du jour': 'daylight', 'lampe de 2 700 K': '2,700 K lamp', 'Le dosage, en gros': 'Rough proportions', '60 % de base': '60% base', '30 % de couleurs': '30% colours', '10 %': '10%',
 'Lames de bois': 'Timber slats', 'ombrent la chambre': 'shade the bedroom', 'à nourrir, à surveiller': 'need oil and checks', 'Enduit clair': 'Light render', 'renvoie le soleil': 'reflects the sun', 'se salit, se repeint': 'stains, needs repainting', 'Cadre de pierre': 'Stone frame', 'demande peu de soin': 'needs little care', 'lourd à accrocher': 'heavy to fix', 'Claustra': 'Terracotta screen', 'laisse passer l’air': 'lets air through', 'prend la poussière': 'collects dust',
 'Douche': 'Shower', 'Balcon': 'Balcony', 'Pièces sèches et cuisine': 'Dry rooms and kitchen', 'grès cérame mat, facile à laver': 'matt porcelain tile, easy to wash', 'Salle de bains, douche, buanderie': 'Bathroom, shower room, laundry', 'carrelage antidérapant pieds nus, classe B': 'barefoot slip-resistant tile, class B', 'Balcon, palier, escalier': 'Balcony, landing, staircase', 'carrelage antidérapant R11, nez de marche visible': 'R11 slip-resistant tile, visible nosings',
 'Construire une palette en cinq étapes, avec un exemple': 'Building a palette in five steps, with an example', 'Trois palettes d’exemple pour un séjour': 'Three example palettes for a living room', 'Les matières de la façade sud': 'The materials of the south front', 'Quel sol dans quelle pièce': 'Which floor in which room'}
if __name__ == '__main__': plans.sortir(FIG, os.path.join(ICI, '..', 'assets', 'figures'), tr=TR, pdf=False)
