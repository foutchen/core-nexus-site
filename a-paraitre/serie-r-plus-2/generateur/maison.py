# -*- coding: utf-8 -*-
"""La maison de la série R+2 : UN SEUL jeu de données pour les plans, les calculs et les textes.
Design « Le Claustra », appartement « plan 2, deux pôles » choisi par Thierry le 31/12/2026
(repris du projet « Maison R+2 Core & Nexus – Revit », version-2/sources/v2.py option 2).
Repère : x vers l'est, y vers le nord, en mètres, origine au croisement des axes A et 1."""
import math
AX = dict(A=0.0, B=3.8, C=7.6, D=11.4, E=15.2); AY = {'1': 0.0, '2': 4.0, '3': 8.0}
H = 3.06; DALLE = .20; POUTRE = .40; E2 = .125; NIV = 3
COLS = [(n+m, x, y) for n, x in AX.items() for m, y in AY.items()]
ST = dict(n=18, h=.17, g=.27, larg=1.20, jour=.15, xe=(13.875, 15.075), xw=(12.525, 13.725), y0=.125, y1=1.325, y2=3.485, yn=5.25)
BAT = dict(L=15.45, P=8.25)
# terrain (repère du terrain : origine au coin sud-ouest)
T = dict(L=20.0, P=25.0, ox=2.40, oy=6.125, recul_rue=4.0, recul_cote=2.0)   # axe A / file 1 en (ox, oy)
SITE = dict(voitures=[(1.0, .5, 6.0, 3.0), (6.4, .5, 11.4, 3.0)], bache=(13.2, .8, 16.4, 2.8), allee=(18.1, 0, 19.6, 11.2),
            fosse=(2.6, 15.6, 6.1, 17.6), infiltration=(3.0, 19.25, 14.5, 22.0), groupe=(15.5, 20.9, 17.9, 22.9))

def W(o, c, a, b, t, ops=()): return dict(o=o, c=c, a=a, b=b, t=t, ops=list(ops))
def op(a, b, s=0, h=2.10, k='win', hinge=0, sw=1): return dict(a=a, b=b, s=s, h=h, k=k, hinge=hinge, sw=sw)
def door(a, b, hinge=0, sw=1): return op(a, b, 0, 2.10, 'door', hinge, sw)

def walls(l):
    """murs du niveau l (0 = rez-de-chaussée) ; les cotes des ouvertures sont le long du mur"""
    t = .25
    sud = [op(1.0, 2.8, 0 if l else .95, 2.4 if l else 1.45, 'slide' if l else 'win'), op(4.1, 7.3, 0, 2.4, 'slide'), op(8.1, 10.9, 0, 2.4, 'slide'),
           op(12.6, 14.9, .25 if l else .9, 2.41 if l else 1.76, 'claustra')]
    nord = [op(1.3, 2.1, 1.5, .9), op(4.3, 6.7, 0, 2.4, 'slide'), op(8.7, 10.5, .95, 1.45), op(13.3, 14.1, 1.5, .9)]
    return [W('x', 0, -E2, 15.2+E2, t, sud), W('x', 8, -E2, 15.2+E2, t, nord), W('y', 0, E2, 8-E2, t, [op(4.35, 4.95, 1.2, 1.2)]),
            W('y', 15.2, E2, 8-E2, t, [op(4.2, 5.2, 0, 2.2, 'door', 0, -1)] if l == 0 else []),
            W('y', 12.475, E2, 2.55, .10), W('x', 2.5, 11.5, 12.425, .10, [door(11.6, 12.35, 0, 1)]), W('x', 5.3, 11.4, 15.075, .10),
            W('y', 11.4, E2, 4, .20, [door(2.75, 3.70, 1, -1)]), W('y', 11.4, 4, 7.875, .15, [door(5.5, 6.4, 0, 1)]), W('y', 13.0, 5.35, 7.875, .10, [door(5.6, 6.5, 0, 1)]),
            W('x', 4, .125, 3.8, .15, [door(2.7, 3.6, 1, -1)]), W('x', 4, 7.6, 11.4, .15, [door(9.9, 10.8, 0, 1)]), W('y', 3.8, .125, 7.875, .10, [door(4.2, 5.1, 0, 1)]),
            W('y', 7.6, 4.075, 7.875, .10), W('y', 2.55, 4.075, 5.25, .10, [door(4.3, 5.1, 0, -1)]), W('x', 5.3, .125, 3.75, .10, [door(2.7, 3.6, 1, 1)]), W('x', 2.45, 9.7, 11.3, .10)]

ROOMS = [  # nom, rectangles nets, position du texte, zone
 ("Séjour et repas", [(3.85, .125, 11.3, 2.4), (3.85, 2.4, 9.7, 3.925)], (7.3, 3.2), 'vie'),
 ("Entrée", [(9.7, 2.5, 11.3, 3.925)], (9.95, 3.45), 'vie'),
 ("Cuisine", [(3.85, 3.925, 7.55, 7.875)], (5.4, 7.4), 'cuisine'),
 ("Chambre 2", [(.125, .125, 3.75, 3.925)], (2.75, .55), 'nuit'),
 ("Dégagement", [(2.6, 4.075, 3.75, 5.25)], (3.15, 4.6), 'nuit'),
 ("Buanderie", [(.125, 4.075, 2.5, 5.25)], (1.75, 5.0), 'service'),
 ("Salle de bains", [(.125, 5.35, 3.75, 7.875)], (2.2, 6.6), 'nuit'),
 ("Chambre 1", [(7.65, 4.075, 11.325, 7.875)], (9.5, 7.35), 'nuit'),
 ("Dressing", [(11.475, 5.35, 12.95, 7.875)], (12.21, 6.9), 'nuit'),
 ("Salle d'eau", [(13.05, 5.35, 15.075, 7.875)], (13.95, 6.6), 'nuit'),
]
GAINE = ("Gaine", [(11.5, .125, 12.425, 2.45)], (11.96, 1.2), 'service')
def area(r): return sum((c-a)*(d-b) for a, b, c, d in r[1])
def surf(nom): return next(area(r) for r in ROOMS+[GAINE] if r[0] == nom)
HAB = sum(area(r) for r in ROOMS)            # surface d'un logement, sans la gaine commune
FURN = [  # type, x0, y0, x1, y1, sens
 ('lit', .125, .95, 2.125, 2.55, 'w'), ('tapis', 7.6, .25, 10.7, 2.2, ''), ('canape', 7.4, .3, 8.3, 2.2, 'w'), ('tablebasse', 8.7, .75, 9.3, 1.75, ''), ('meuble', 10.95, .4, 11.3, 2.0, ''),
 ('placard', .125, 3.325, 2.4, 3.925, ''), ('table', 4.7, 1.05, 6.55, 2.0, '6'), ('machine', .125, 4.12, .725, 4.72, ''), ('evier', .8, 4.075, 1.6, 4.6, ''),
 ('baignoire', .125, 6.0, .875, 7.7, ''), ('wc', 1.2, 7.2, 1.6, 7.875, 'n'), ('vasque', 2.4, 7.375, 3.7, 7.875, ''), ('frigo', 6.9, 4.075, 7.55, 4.7, ''), ('plan', 6.95, 4.7, 7.55, 7.875, ''),
 ('ilot', 5.1, 4.9, 5.8, 6.8, ''), ('meuble', 9.75, 2.5, 10.35, 2.9, ''), ('lit', 7.65, 5.2, 9.65, 6.8, 'w'), ('placard', 11.475, 7.275, 12.95, 7.875, ''),
 ('douche', 14.1, 6.9, 15.075, 7.875, ''), ('wc', 14.42, 5.6, 15.075, 6.0, 'e'), ('vasque', 13.05, 7.0, 13.5, 7.85, '')]
CUISINE = dict(frigo=(7.225, 4.39), feu=(7.25, 5.77), evier=(7.25, 7.15), feu_bord=(5.48, 6.06), evier_bord=(6.90, 7.40), plan=(4.70, 7.875))
HSP = H - DALLE - .05     # 5 cm de chape et carrelage
SOUS_POUTRE = H - POUTRE - .05

def baies(l=1):
    """par pièce : (nom, vitrage m2, ouvrant m2) ; coulissant = la moitié s'ouvre, fenêtre battante = tout s'ouvre"""
    B = {"Chambre 2": [(1.8, 2.4 if l else 1.45, .5 if l else 1)], "Séjour et repas": [(3.2, 2.4, .5), (2.8, 2.4, .5)], "Cuisine": [(2.4, 2.4, .5)],
         "Chambre 1": [(1.8, 1.45, 1)], "Salle de bains": [(.8, .9, 1)], "Salle d'eau": [(.8, .9, 1)], "Buanderie": [(.6, 1.2, 1)]}
    out = []
    for n, L in B.items():
        v = sum(a*b for a, b, _ in L); o = sum(a*b*c for a, b, c in L); s = surf(n); out.append((n, s, v, o, v/s, o/s))
    return out

def soleil(decl, h, lat=-4.8):
    """hauteur et azimut (degrés, depuis le nord, vers l'est) ; decl en degrés, h heure solaire"""
    f, d, w = map(math.radians, (lat, decl, 15*(h-12)))
    se = math.sin(f)*math.sin(d)+math.cos(f)*math.cos(d)*math.cos(w); el = math.asin(se)
    c = (math.sin(d)-math.sin(f)*se)/(math.cos(f)*math.cos(el)); az = math.degrees(math.acos(max(-1, min(1, c))))
    return math.degrees(el), az if w < 0 else 360-az

if __name__ == '__main__':
    for r in ROOMS+[GAINE]: print(r[0], round(area(r), 2))
    print('logement', round(HAB, 1), 'avec gaine', round(HAB+area(GAINE), 1), 'x3', round(3*HAB, 1))
    for l in (0, 1):
        print('niveau', l)
        for b in baies(l): print('  ', b[0], *(round(x, 2) for x in b[1:]))
    print('HSP', HSP, 'sous poutre', SOUS_POUTRE, 'blondel', 2*ST['h']+ST['g'])
    for d, n in ((23.44, '21 juin'), (0, 'équinoxe'), (-23.44, '21 déc')): print(n, [tuple(round(x, 1) for x in soleil(d, h)) for h in (8, 9, 10, 12, 15, 16, 17)])
    f, c, e = CUISINE['frigo'], CUISINE['feu'], CUISINE['evier']; D = math.dist
    print('triangle', round(D(f, c), 2), round(D(c, e), 2), round(D(f, e), 2), round(D(f, c)+D(c, e)+D(f, e), 2))
