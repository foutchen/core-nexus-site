# -*- coding: utf-8 -*-
"""Dessins de l'épisode 4 : bulles, deux plans comparés, trajets, vues depuis l'entrée."""
import os, math, plans
from dessin import *
import maison as m
Z = dict(vie='#f3e3c8', cuisine='#ecc9b2', nuit='#d3dde8', eau='#cfe6e6', service='#dddcd5', commun='#efefec')
BULLE = dict(vie='#c9973f', cuisine=TC, nuit='#5b7fa6', eau='#3f8f92', service='#85867f', commun='#85867f')
# ---- plan 1, relevé sur l'esquisse non retenue (mêmes poteaux, mêmes façades)
W, op, door = m.W, m.op, m.door
def murs1(l=1):
    t = .25; E = m.E2
    sud = [op(1.0, 2.8, 0, 2.4, 'slide'), op(4.1, 7.3, 0, 2.4, 'slide'), op(8.1, 10.9, 0, 2.4, 'slide'), op(12.6, 14.9, .25, 2.41, 'claustra')]
    nord = [op(1.0, 2.8), op(4.6, 5.4), op(6.2, 7.4, 0, 2.4, 'slide'), op(8.6, 10.4), op(13.3, 14.1)]
    return [W('x', 0, -E, 15.2+E, t, sud), W('x', 8, -E, 15.2+E, t, nord), W('y', 0, E, 8-E, t), W('y', 15.2, E, 8-E, t),
            W('y', 12.475, E, 2.55, .10), W('x', 2.5, 11.5, 12.425, .10, [door(11.6, 12.35, 0, 1)]), W('x', 5.3, 11.4, 15.075, .10),
            W('y', 11.4, E, 7.875, .18, [door(4.19, 5.15, 0, -1), door(5.55, 6.41, 0, 1)]), W('x', 4, .125, 3.8, .15),
            W('y', 3.8, .125, 7.875, .10, [door(2.8, 3.7, 1, -1), door(4.2, 5.1, 0, -1)]),
            W('x', 5.25, 3.8, 6.1, .10, [door(3.95, 4.85, 0, 1)]), W('y', 6.05, 3.55, 7.875, .10), W('y', 5.0, 2.6, 5.25, .10, [door(3.8, 4.6, 0, -1)]),
            W('x', 3.6, 5.0, 6.1, .10), W('x', 2.65, 3.8, 3.95, .10), W('x', 2.65, 4.85, 5.05, .10), W('x', 5.41, 8.4, 11.4, .10), W('x', 4, 9.0, 11.4, .10)]
MEUB1 = [('lit', .125, .95, 2.125, 2.55, 'w'), ('lit', .125, 5.2, 2.125, 6.8, 'w'), ('placard', .125, 3.325, 2.4, 3.925, ''), ('placard', .125, 4.08, 2.4, 4.68, ''), ('table', 4.7, .85, 6.55, 1.8, '6'),
         ('tapis', 7.6, .25, 10.7, 2.2, ''), ('canape', 7.4, .3, 8.3, 2.2, 'w'), ('tablebasse', 8.7, .75, 9.3, 1.75, ''), ('meuble', 10.95, .4, 11.3, 2.0, ''),
         ('meuble', 3.95, 7.12, 5.65, 7.875, ''), ('vasque', 5.5, 5.5, 6.0, 6.6, ''), ('wc', 5.35, 3.66, 5.75, 4.3, 's'), ('meuble', 7.54, 7.27, 10.59, 7.875, ''), ('frigo', 10.65, 7.22, 11.3, 7.875, ''),
         ('meuble', 8.59, 5.46, 10.29, 6.06, ''), ('machine', 13.2, 7.2, 13.8, 7.8, ''), ('machine', 13.85, 7.2, 14.45, 7.8, ''), ('placard', 13.0, 5.35, 15.07, 5.85, '')]
ZONE1 = [('nuit', .125, .125, 3.75, 3.95), ('nuit', .125, 4.05, 3.75, 7.875), ('eau', 3.85, 5.25, 6.05, 7.875), ('eau', 5.0, 3.6, 6.05, 5.25), ('nuit', 3.85, 2.65, 5.0, 5.25),
         ('cuisine', 6.1, 5.41, 11.4, 7.875), ('vie', 6.1, 3.6, 11.3, 5.41), ('vie', 5.0, 2.6, 11.3, 3.6), ('vie', 3.85, .125, 11.3, 2.65), ('service', 11.45, 5.35, 15.075, 7.875)]
ZONE2 = [('nuit', .125, .125, 3.75, 3.95), ('vie', 3.85, .125, 11.3, 3.95), ('cuisine', 3.85, 3.95, 7.55, 7.875), ('nuit', 7.65, 4.05, 11.3, 7.875), ('nuit', 11.45, 5.35, 12.95, 7.875),
         ('eau', 13.05, 5.35, 15.075, 7.875), ('eau', .125, 5.35, 3.75, 7.875), ('service', .125, 4.05, 2.5, 5.25), ('nuit', 2.6, 4.05, 3.75, 5.25)]
def _plan(D, dy, murs_, meubles_, zones):
    """dessine un plan décalé de dy vers le haut"""
    i0 = len(D.o); k = D.e
    D.rect(-.125, -1.2, 11.525, -.125, '#f0eadf', GR, .8)
    D.rect(-.125, -.125, 15.325, 8.125, '#fff'); D.rect(11.45, .125, 15.075, 5.3, Z['commun'])
    for z, *r in zones: D.rect(*r, Z[z])
    fu, wa = m.FURN, m.walls
    try:
        m.FURN = [f for f in meubles_ if f[0] != 'tapis']; m.walls = murs_; plans.meubles(D, .55); j = len(D.o); plans.escalier(D, 1, GR); D.o[j:] = [x for x in D.o[j:] if '<text' not in x]; D.o[j:] = ['<g opacity=".5">']+D.o[j:]+['</g>']; plans.murs(D, 1)
    finally: m.FURN, m.walls = fu, wa
    D.o[i0:] = [f'<g transform="translate(0,{-dy*k:.1f})">']+[x for x in D.o[i0:] if '>Réfr.<' not in x and '>Fridge<' not in x]+['</g>']
def deux_plans():
    e = 50; D = Dessin(-.45, -3.05, 15.65, 19.6, e); g = 10.7
    _plan(D, g, murs1, MEUB1, ZONE1); _plan(D, 0, m.walls, m.FURN, ZONE2)
    def T(x, y, a, b=None, k=20): D.t(x, y, a, k, INK, 600, halo=True); (D.t(x, y-.45, b, k-2, INK, 400, halo=True) if b else None)
    D.t(-.1, g+8.4, 'Plan 1 : la nuit à l’ouest', 25, INK, 600, 'start'); D.t(-.1, 8.4, 'Plan 2 : deux pôles, le plan retenu', 25, TC, 600, 'start')
    T(2.6, g+7.35, 'Chambre 1', '13,8 m²'); T(2.72, g+.75, 'Chambre 2', '13,8 m²'); T(4.75, g+6.45, 'Bains', '5,5 m²', 19); T(5.53, g+4.72, 'WC', None, 18); T(9.3, g+6.85, 'Cuisine', '13,1 m²')
    T(7.6, g+2.95, 'Séjour et repas', '26,5 m²'); T(13.25, g+6.75, 'Buanderie, cellier', '9,1 m²', 19); T(10.2, g+4.7, 'Entrée', None, 19); T(13.5, g+4.4, 'Palier', None, 19)
    D.circ(7.6, g+4, .36, 'none', ACI, 3.4); D.t(7.6, g+4.62, 'poteau visible', 18, ACI, 600, halo=True)
    T(2.72, .75, 'Chambre 2', '13,8 m²'); T(2.3, 6.55, 'Salle de bains', '9,2 m²', 19); T(1.35, 4.6, 'Buanderie', None, 18); T(5.35, 7.45, 'Cuisine', '14,6 m²'); T(9.6, 7.45, 'Chambre 1', '14,0 m²')
    T(7.4, 3.1, 'Séjour et repas', '25,9 m²'); T(12.2, 6.75, 'Dressing', None, 17); T(14.1, 6.75, 'Salle d’eau', None, 17); T(13.5, 4.4, 'Palier', None, 19)
    D.line(7.6, 5.15, 7.6, 6.85, ACI, 6); D.t(7.6, 4.62, 'lit contre la cuisine', 18, ACI, 600, halo=True)
    L_ = [('vie', 'vie'), ('cuisine', 'cuisine'), ('nuit', 'nuit'), ('eau', 'eau'), ('service', 'service')]; x = -.1
    for z, t in L_: D.rect(x, -2.1, x+.5, -1.65, Z[z], GR, 1); D.t(x+.65, -2.0, t, 20, INK, 400, 'start'); x += 3.0 if z != 'cuisine' else 3.3
    D.t(-.1, -2.75, 'Au sud, la rue et le balcon. Au nord, la cour.', 19, GR, 400, 'start')
    return D
def bulles():
    D = Dessin(0, 0, 7.6, 6.3, 100)
    D.rect(.15, .95, 7.45, 5.45, '#fbfaf6', CL, 2, '9 7', rx=14)
    P = {'sdb': (1.1, 4.5, .78, 'eau', 'Salle de\nbains'), 'bua': (.95, 3.2, .47, 'service', 'Linge'), 'ch2': (1.25, 1.85, .82, 'nuit', 'Chambre 2'), 'cui': (2.95, 4.15, .84, 'cuisine', 'Cuisine'),
         'sej': (3.55, 2.1, 1.05, 'vie', 'Séjour\net repas'), 'ch1': (4.85, 4.3, .82, 'nuit', 'Chambre 1'), 'sde': (6.6, 4.55, .68, 'eau', 'Salle\nd’eau'), 'ent': (5.2, 2.55, .47, 'vie', 'Entrée'), 'esc': (6.6, 2.35, .7, 'commun', 'Escalier\ncommun')}
    def lien(a, b, c=INK, w=7, dash=None):
        x0, y0, r0 = P[a][:3]; x1, y1, r1 = P[b][:3]; d = math.dist((x0, y0), (x1, y1)); u = ((x1-x0)/d, (y1-y0)/d)
        D.line(x0+u[0]*r0, y0+u[1]*r0, x1-u[0]*r1, y1-u[1]*r1, c, w, dash, cap='round')
    for a, b in (('sej', 'cui'), ('sej', 'ent'), ('ent', 'esc'), ('ent', 'ch1'), ('ch1', 'sde')): lien(a, b)
    D.poly([(2.25, 3.66), (1.95, 3.3), (1.45, 3.22)], 'none', INK, 7, None, False, join='round'); D.line(1.95, 3.3, 1.62, 2.6, INK, 7, cap='round'); D.line(1.95, 3.3, 1.5, 3.83, INK, 7, cap='round'); D.circ(1.95, 3.3, .1, INK, INK)
    D.poly([(3.79+.05, 4.9), (3.79+.17, 4.55), (3.79+.02, 4.2), (3.79+.17, 3.85)], 'none', ACI, 4, None, False, join='round'); D.t(3.93, 5.1, 'bruit', 18, ACI, 600)
    for x, y, r, z, t in P.values():
        D.circ(x, y, r, Z[z], BULLE[z], 3.5); L2 = L(t).split('\n'); k = 19 if r > .6 else 17
        for i, s in enumerate(L2): D.t(x, y-.06+(len(L2)-1)*.115-i*.23, s, k, INK, 600, brut=True)
    D.t(.3, 5.75, 'NORD : la cour, le calme', 20, GR, 600, 'start'); D.t(.3, .45, 'SUD : la rue, le vent, le balcon', 20, GR, 600, 'start')
    D.fl(6.9, .2, 6.9, .85, TC, 4); D.t(6.7, .42, 'on arrive', 19, TC, 600, 'end'); D.line(6.9, .85, 6.75, 1.62, TC, 4, '9 7')
    return D
def trajets():
    D = plans.fond(1, (-.5, -3.5, 15.7, 8.2), 50, pieces=False, meub=.35)
    def ch(P, c, w=5): D.poly(P, 'none', c, w, None, False, join='round'); D._pointe(*P[-2], *P[-1], c, w, 17)
    A, B, C = TC, '#3c6a96', '#5f7f3d'
    ch([(13.1, 3.95), (12.0, 3.3), (10.9, 3.1), (9.5, 2.9), (8.9, 2.42)], A)
    ch([(10.9, 3.38), (9.3, 3.25), (6.4, 3.05), (4.55, 3.3), (4.42, 5.3), (4.42, 6.2)], C)
    ch([(2.9, 2.5), (2.92, 5.4), (2.95, 6.9)], B)
    V = [(9.6, 2.62), (4.25, 2.62), (4.1, 4.75), (3.35, 4.75), (3.3, 5.75), (1.75, 7.0)]; D.poly(V, 'none', A, 4, '9 7', False, join='round'); D._pointe(*V[-2], *V[-1], A, 4, 17)
    ch([(10.35, 5.0), (10.6, 5.75), (12.3, 5.95), (13.9, 6.35)], B)
    def T(x, y, a, k=20): D.t(x, y, a, k, INK, 600, halo=True)
    T(2.0, .6, 'Chambre 2'); T(1.5, 5.62, 'Salle de bains', 19); T(5.75, 7.3, 'Cuisine'); T(9.4, 7.3, 'Chambre 1'); T(6.4, 2.08, 'Séjour et repas'); T(1.1, 4.6, 'Linge', 18); T(13.75, 4.5, 'Palier', 19); T(14.0, 6.95, 'Salle d’eau', 18); T(12.2, 7.1, 'Dressing', 17)
    for x, y, c, t, d in ((-.1, -1.95, A, 'le visiteur', None), (-.1, -2.85, A, 'le visiteur aux toilettes', '9 7'), (8.2, -1.95, C, 'les courses', None), (8.2, -2.85, B, 'la nuit, sans le séjour', None)): D.line(x, y, x+.9, y, c, 6 if not d else 4, d); D.t(x+1.1, y-.12, t, 20, INK, 600, 'start')
    return D
def visible(x, y, portes, n_=1440):
    """polygone vu depuis (x, y) : rayons lancés contre les murs, vantaux ouverts à 90 degrés pour les portes données"""
    S = []
    for w in m.walls(1):
        q = w['a']; t = w['t']/2; c = w['c']
        P = (lambda u, v: (u, v)) if w['o'] == 'x' else (lambda u, v: (v, u))
        def bl(a, b):
            for p, q_ in (((a, c-t), (b, c-t)), ((a, c+t), (b, c+t)), ((a, c-t), (a, c+t)), ((b, c-t), (b, c+t))): S.append((P(*p), P(*q_)))
        for o in sorted(w['ops'], key=lambda o: o['a']):
            if o['k'] != 'door': continue
            if (w['o'], c) in portes:
                bl(q, o['a']); q = o['b']; h = o['a'] if o['hinge'] == 0 else o['b']; S.append((P(h, c), P(h, c+o['sw']*(o['b']-o['a']))))
        bl(q, w['b'])
    out = []
    for i in range(n_):
        g = 2*math.pi*i/n_; dx, dy = math.cos(g), math.sin(g); best = 30
        for (ax, ay), (bx, by) in S:
            ex, ey = bx-ax, by-ay; d = dx*ey-dy*ex
            if abs(d) < 1e-9: continue
            u = ((ax-x)*ey-(ay-y)*ex)/d; v = ((ax-x)*dy-(ay-y)*dx)/d
            if u > 1e-6 and -1e-9 <= v <= 1+1e-9 and u < best: best = u
        out.append((x+best*dx, y+best*dy))
    return out
OEIL = (10.95, 3.15)
def vues():
    D = plans.fond(1, (3.3, -.3, 15.5, 8.2), 66, pieces=False, meub=.9); P = visible(*OEIL, {('x', 4)})
    i = next(k for k, s in enumerate(D.o) if 'fill="#8d979e"' in s); j = len(D.o)
    D.poly(P, '#e9b44c', 'none', op=.38); v = D.o[j:]; D.o[j:] = []; D.o[i:i] = v
    D.circ(*OEIL, .17, TC, '#fff', 3); D.t(10.95, 2.66, 'on entre ici', 19, TC, 600, halo=True)
    def T(x, y, a, k=21, c=INK): D.t(x, y, a, k, c, 600, halo=True)
    T(5.1, 7.35, 'Cuisine'); T(9.45, 7.35, 'Chambre 1'); T(6.2, 2.75, 'Séjour et repas'); T(14.05, 6.2, 'Salle d’eau', 19); T(13.5, 4.4, 'Palier', 20); T(12.2, 6.9, 'Dressing', 18)
    D.circ(9.3, 6.0, .62, 'none', ACI, 4); T(8.2, 4.62, 'on voit le lit', 20, ACI); D.line(8.55, 4.9, 8.95, 5.45, ACI, 3)
    return D
FIG = {'ep04-bulles': (bulles, '', 'Schéma de bulles du logement posé sur le terrain : au sud le séjour et la chambre 2, au nord la cuisine, la chambre 1 et les pièces d’eau, à l’est l’escalier commun', '', None),
       'ep04-deux-plans': (deux_plans, '', 'Les deux plans comparés, en zones de couleur : plan 1, la nuit à l’ouest, et plan 2, deux pôles', '', None),
       'ep04-trajets': (trajets, '', 'Plan 2 avec trois trajets : le visiteur vers le séjour, les courses vers la cuisine, chaque chambre vers sa salle d’eau sans passer par le séjour', '', None),
       'ep04-vues': (vues, '', 'Plan 2 : en jaune, ce que voit une personne qui entre quand la porte de la chambre 1 est ouverte', '', None)}
TR = {'Salle d’eau': 'Shower', 'Plan 1 : la nuit à l’ouest': 'Plan 1: bedrooms on the west', 'Plan 2 : deux pôles, le plan retenu': 'Plan 2: two poles, the chosen plan', 'Bains': 'Bath', 'WC': 'WC', 'Buanderie, cellier': 'Laundry, larder', 'poteau visible': 'visible column', 'lit contre la cuisine': 'bed against kitchen',
      'vie': 'living', 'cuisine': 'kitchen', 'nuit': 'night', 'eau': 'water', 'service': 'service', 'Au sud, la rue et le balcon. Au nord, la cour.': 'South: the street and the balcony. North: the yard.',
      'Salle de\nbains': 'Bathroom', 'Linge': 'Laundry', 'Séjour\net repas': 'Living\nand dining', 'Salle\nd’eau': 'Shower\nroom', 'Escalier\ncommun': 'Shared\nstaircase', 'bruit': 'noise',
      'NORD : la cour, le calme': 'NORTH: the yard, quiet', 'SUD : la rue, le vent, le balcon': 'SOUTH: the street, the breeze, the balcony', 'on arrive': 'arrival',
      'le visiteur': 'the visitor', 'les courses': 'the shopping', 'la nuit, sans le séjour': 'night, not through the living room', 'le visiteur aux toilettes': 'the visitor to the toilet', 'on entre ici': 'you enter here', 'on voit le lit': 'the bed is visible',
      FIG['ep04-bulles'][2]: 'Bubble diagram of the flat placed on the plot: living room and bedroom 2 to the south, kitchen, bedroom 1 and wet rooms to the north, shared staircase to the east',
      FIG['ep04-deux-plans'][2]: 'The two plans compared in coloured zones: plan 1, bedrooms on the west, and plan 2, two poles',
      FIG['ep04-trajets'][2]: 'Plan 2 with three routes: the visitor to the living room, the shopping to the kitchen, each bedroom to its bathroom without crossing the living room',
      FIG['ep04-vues'][2]: 'Plan 2: in yellow, what a person sees on entering when the door of bedroom 1 is open'}
if __name__ == '__main__': plans.sortir(FIG, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'figures'), tr=TR, pdf=False)
