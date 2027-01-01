# -*- coding: utf-8 -*-
"""Dessins de l'épisode 14 : tableau électrique, éclairage et prises, volumes de la salle d'eau, groupe électrogène."""
import os, json, plans
from dessin import *
import maison as m
ICI = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(ICI, 'resultats_lots.json')))
LU = '#d9a520'; PR = '#2f6f9f'; AL = ACI
V1 = '#8db4cf'; V2 = '#d6e6ef'; V0 = '#4f86ab'
# ---------- 1. le tableau d'un logement
RANGS = [('type A', '#f7efe0', [('32 A', 'Plaque\nde cuisson', '6 mm²'), ('20 A', 'Four', '2,5 mm²'), ('20 A', 'Lave-linge', '2,5 mm²'), ('20 A', 'Prises\nde la cuisine', '2,5 mm²'), ('10 A', 'Lumières\ndu jour', '1,5 mm²')]),
         ('type F', '#e7eff4', [('20 A', 'Climatiseur\ndu séjour', '2,5 mm²'), ('20 A', 'Climatiseur\nchambre 1', '2,5 mm²'), ('20 A', 'Climatiseur\nchambre 2', '2,5 mm²'), None, None]),
         ('type A', '#f7efe0', [('20 A', 'Chauffe-eau', '2,5 mm²'), ('20 A', 'Réfrigérateur', '2,5 mm²'), ('20 A', 'Prises\ndu séjour', '2,5 mm²'), ('20 A', 'Prises\ndes chambres', '2,5 mm²'), ('10 A', 'Lumières\nde la nuit', '1,5 mm²')])]
def tableau():
    D = Dessin(0, 0, 900, 890, 1); D.rect(12, 118, 888, 752, '#fff', INK, 2.6, rx=14)
    # tête
    D.t(28, 850, 'Arrivée : câble cuivre de 16 mm²', 22, INK, 600, 'start'); D.t(28, 820, 'depuis le compteur du hall', 20, GR, 400, 'start')
    D.rect(395, 776, 515, 872, '#fff', INK, 2.4, rx=8); D.t(455, 832, '60 A', 30, INK, 600); D.t(455, 797, 'général', 20, GR)
    D.line(355, 824, 393, 824, ELEC, 5, fin=16); D.t(540, 838, 'Il coupe tout le logement', 21, INK, 400, 'start'); D.t(540, 808, 'et limite à 60 A', 21, INK, 400, 'start')
    D.line(455, 776, 455, 752, ELEC, 5)
    for i, (ty, f, L_) in enumerate(RANGS):
        y = 548-i*206; D.rect(24, y, 876, y+190, f, 'none', rx=10)
        D.rect(36, y+62, 150, y+178, '#fff', ELEC, 3, rx=8); D.t(93, y+132, '30 mA', 26, INK, 600); D.t(93, y+100, ty, 20, INK, 400); D.circ(93, y+76, 5, ELEC, 'none')
        D.t(93, y+34, 'différentiel', 20, GR)
        D.line(150, y+164, 866, y+164, ELEC, 4)
        for j, c in enumerate(L_):
            x = 226+j*143
            if c is None:
                D.rect(x-44, y+84, x+44, y+152, 'none', GR, 1.6, '6 5', rx=6); D.t(x, y+110, 'libre', 20, GR); continue
            D.line(x, y+164, x, y+152, ELEC, 3); D.rect(x-44, y+84, x+44, y+152, '#fff', INK, 2, rx=6); D.t(x, y+109, c[0], 24, INK, 600)
            D.t(x, y+62, c[1], 19.5, INK, 600); D.t(x, y+14, c[2], 19, GR)
    # terre
    y = 76; D.line(60, y, 840, y, VERT, 7); D.t(450, y+14, 'Barre de terre : reliée à chaque prise et à chaque appareil', 21, INK, 600)
    D.line(450, y, 450, 40, VERT, 5)
    for i, w in enumerate((34, 22, 10)): D.line(450-w, 40-i*9, 450+w, 40-i*9, INK, 3)
    D.t(500, 26, 'boucle sous les fondations, mesurée', 20, GR, 400, 'start')
    return D
# ---------- 2. séjour et cuisine : lumières et prises
SPOTS = [(x, 1.15) for x in (4.85, 6.2, 7.55, 8.9, 10.25)]+[(x, 2.55) for x in (4.85, 6.2, 7.55, 8.9)]
SP_C = [(x, y) for x in (4.75, 6.35) for y in (4.75, 5.55, 6.35, 7.0)]
PRISES = [(3.85, 1.0, 'e'), (3.85, 3.0, 'e'), (7.7, .125, 'n'), (11.3, .55, 'w'), (11.3, 1.5, 'w'), (8.3, 3.925, 's'), (9.45, 3.925, 's')]
PR_C = [(7.55, y, 'w') for y in (5.05, 6.25, 6.65, 7.65)]+[(7.55, 4.38, 'w'), (3.85, 7.2, 'e')]
def spot(D, x, y, r=10): D.circ(x, y, r+7, LU, 'none', px=True, op=.28); D.circ(x, y, r, '#fff', LU, 3, px=True); D.circ(x, y, 3.2, LU, 'none', px=True)
def prise(D, x, y, d, k=.13):
    dx, dy = dict(e=(1, 0), w=(-1, 0), n=(0, 1), s=(0, -1))[d]; cx, cy = x+dx*.24, y+dy*.24
    a = dict(e=90, w=-90, n=180, s=0)[d]; P = [(cx+k*math.cos(math.radians(a+180*i/16)), cy+k*math.sin(math.radians(a+180*i/16))) for i in range(17)]
    D.poly(P, '#fff', PR, 3); D.line(cx-dx*k, cy-dy*k, x, y, PR, 3.4); D.line(cx-dx*k-dy*k, cy-dy*k-dx*k, cx-dx*k+dy*k, cy-dy*k+dx*k, PR, 3)
def susp(D, x, y): D.circ(x, y, 25, LU, 'none', px=True, op=.28); D.circ(x, y, 17, LU, INK, 1.6, px=True)
def detect(D, x, y): D.circ(x, y, 15, '#fff', AL, 3, px=True); D.circ(x, y, 6, AL, 'none', px=True)
def eclairage():
    D = plans.fond(1, (3.5, -.45, 11.75, 8.3), 109, pieces=False, meub=.5)
    for x, y in SPOTS+SP_C: spot(D, x, y)
    susp(D, 5.625, 1.62); susp(D, 5.45, 5.25); susp(D, 5.45, 6.45)
    D.line(7.5, 4.72, 7.5, 7.86, LU, 7)
    D.circ(7.12, .42, 22, LU, 'none', px=True, op=.28); D.circ(7.12, .42, 13, '#fff', LU, 3, px=True); D.line(7.03, .33, 7.21, .51, LU, 3); D.line(7.03, .51, 7.21, .33, LU, 3)
    for p in PRISES+PR_C: prise(D, *p)
    D.rect(10.5, 2.5, 11.15, 2.72, ELEC, INK, 1.4)
    D.t(8.25, 3.3, 'Séjour et repas', 23, INK, 600, halo=True); D.t(5.0, 7.5, 'Cuisine', 23, INK, 600, halo=True); D.t(10.35, 3.42, 'Entrée', 20, INK, 600, halo=True)
    D.cote(4.85, .72, 6.2, .72, '1,35 m', TC, 21, cote_txt=-1, w=2); D.cote(3.85, 2.05, 4.85, 2.05, '1,00 m', TC, 21, w=2)
    # légende à la place de la chambre 1
    D.rect(7.72, 4.12, 11.28, 7.83, '#fbfaf6', CL, 1.4, rx=10); x = 8.05; T = lambda y, a: D.t(x+.38, y-.07, a, 21, INK, 400, 'start')
    D.t(7.9, 7.45, 'Lumières et prises', 23, INK, 600, 'start')
    spot(D, x, 7.0); T(7.0, 'spot de 800 lumens'); susp(D, x, 6.48); T(6.48, 'suspension, 1 600 lumens')
    D.circ(x, 5.96, 22, LU, 'none', px=True, op=.28); D.circ(x, 5.96, 13, '#fff', LU, 3, px=True); D.line(x-.09, 5.87, x+.09, 6.05, LU, 3); D.line(x-.09, 6.05, x+.09, 5.87, LU, 3); T(5.96, 'lampadaire, 800 lumens')
    D.line(x-.2, 5.46, x+.2, 5.46, LU, 7); T(5.46, 'bandeau, 3 200 lumens'); prise(D, x-.12, 4.98, 'e'); T(4.98, 'prise de courant'); D.rect(x-.2, 4.40, x+.2, 4.58, ELEC, INK, 1.4); T(4.49, 'tableau')
    return D
# ---------- 3. les volumes de la salle d'eau, en plan et en coupe
def volumes():
    D = plans.fond(1, (12.78, 2.98, 17.78, 8.35), 180, pieces=False, meub=.0)
    D.rect(12.0, 2.5, 15.4, 5.24, '#fff'); D.rect(15.33, 2.5, 17.9, 8.5, '#fff')
    # plan
    D.rect(13.5, 6.3, 15.075, 7.875, V2); D.rect(14.1, 6.9, 15.075, 7.875, V1); D.rect(13.5, 6.3, 15.075, 7.875, 'none', EAU, 2, '8 6'); D.rect(14.1, 6.9, 15.075, 7.875, 'none', EAU, 2.4)
    plans.meubles(D, .9, INK, ('wc', 'vasque')); i = [k for k, z in enumerate(D.o) if 'opacity="0.9"' in z]
    plans.murs(D, 1, '#8d979e'); D.rect(12.0, 2.5, 15.4, 5.24, '#fff'); D.rect(12.5, 5.2, 12.94, 8.0, '#fff') if 0 else None
    D.t(14.59, 7.32, '1', 40, '#fff', 600); D.t(13.8, 6.95, '2', 36, EAU, 600); D.circ(15.0, 7.39, 8, INK, 'none', px=True)
    D.cote(13.5, 6.15, 14.1, 6.15, '0,60 m', TC, 21, cote_txt=-1, w=2); D.cote(13.94, 6.3, 13.94, 6.9, '', TC, 20, w=2)
    prise(D, 13.05, 6.72, 'e', .1); D.t(13.95, 8.2, 'Vue de dessus', 22, INK, 600, halo=True)
    D.t(13.62, 5.42, 'porte', 20, GR)
    # coupe, même échelle, décalée : le mur est à x = 17.55
    o = 17.45-15.075; z0 = 5.35; X = lambda x: x+o
    D.rect(X(13.05)-.0, z0-.1, X(15.075)+.12, z0, '#8d979e'); D.rect(X(15.075), z0, X(15.075)+.12, z0+2.81, '#8d979e'); D.rect(X(13.05), z0+2.72, X(15.075)+.12, z0+2.81, '#8d979e') if 0 else None
    D.rect(X(13.5), z0, X(14.1), z0+2.25, V2, EAU, 2, '8 6'); D.rect(X(14.1), z0, X(15.075), z0+2.25, V1, EAU, 2.4); D.rect(X(14.1), z0, X(15.075), z0+.07, V0)
    D.t(X(14.59), z0+1.25, '1', 40, '#fff', 600); D.t(X(13.8), z0+1.25, '2', 36, EAU, 600); D.t(X(14.59), z0+.13, '0', 28, '#fff', 600)
    D.line(X(15.075), z0+2.05, X(14.85), z0+2.05, INK, 4); D.poly([(X(14.85)-.1, z0+1.95), (X(14.85)+.1, z0+1.95), (X(14.85), z0+2.06)], INK)
    D.cote(X(13.38), z0, X(13.38), z0+2.25, '2,25 m', TC, 21, w=2); D.t(X(14.3), 8.2, 'Vue de côté', 22, INK, 600)
    prise(D, X(13.05), z0+1.15, 'e', .1) if 0 else None
    # légende
    y = 4.92
    for c, n_, a, b in ((V0, '0', 'dans le receveur', 'très basse tension de 12 V, étanche'), (V1, '1', 'au-dessus du receveur', 'très basse tension de 12 V seulement'), (V2, '2', '0,60 m tout autour', 'lampe à double isolation, protégée par le 30 mA')):
        D.rect(12.9, y-.28, 13.24, y+.06, c, EAU, 1.6, rx=5); D.t(13.07, y-.2, n_, 24, '#fff' if c != V2 else EAU, 600); D.t(13.36, y-.07, a, 22, INK, 600, 'start'); D.t(13.36, y-.24, b, 21, GR, 400, 'start'); y -= .46
    prise(D, 12.92, y-.1, 'e', .1); D.t(13.36, y-.07, 'hors volume', 22, INK, 600, 'start'); D.t(13.36, y-.24, 'prises, lave-linge, interrupteurs ordinaires', 21, GR, 400, 'start')
    return D
# ---------- 4. le groupe électrogène dans la cour
def groupe():
    D = Dessin(-1.35, -9.6, 11.55, 5.2, 70); g0 = m.SITE['groupe'][1]-(m.T['oy']-.125+m.BAT['P']); g1 = m.SITE['groupe'][3]-(m.T['oy']-.125+m.BAT['P']); lim = 25-(m.T['oy']-.125+m.BAT['P'])
    plans.sol(D, -1.35, 11.55, 0)
    D.rect(-1.35, 0, 0, 3.06, '#eee4d3'); D.rect(-.12, 0, 0, 5.2, MUR); D.rect(-1.35, 2.86, 0, 3.06, MUR); D.rect(-1.35, 3.06, 0, 5.2, '#eee4d3'); D.rect(-.12, .95, 0, 2.4, '#cfe0e6', INK, 1); D.rect(-.12, 4.01, 0, 5.2, '#cfe0e6', INK, 1); D.rect(0, 2.5, .8, 2.6, MUR)
    D.t(-.72, 1.55, 'Maison', 20, INK, 600, rot=-90)
    D.rect(g0, 0, g1, 2.5, '#f4f2ec', INK, 2.6); D.rect(g0-.15, 2.5, g1+.15, 2.64, MUR)
    D.rect(g0+.42, .12, g1-.42, .3, GR); D.rect(g0+.5, .3, g1-.5, 1.12, '#c9b27a', INK, 1.6, rx=5); D.t((g0+g1)/2, .6, '12 kVA', 20, INK, 600)
    for x in (g0, g1):
        a, b = (.35, .95) if x == g0 else (1.45, 2.15)
        D.rect(x-.09, a, x+.09, b, '#fff', INK, 1.4)
        for i in range(1, 5): z = a+(b-a)*i/5; D.line(x-.09, z-.03, x+.09, z+.03, INK, 2)
    D.fl(g0-1.5, .65, g0-.15, .65, AIR, 5); D.t(g0-.95, .95, 'air neuf', 21, AIR, 600); D.fl(g1+.14, 1.8, g1+1.2, 1.8, TC, 5); D.t(g1+.92, 1.3, 'air chaud', 21, TC, 600)
    D.line(g1-.62, 1.12, g1-.62, 3.35, INK, 7); D.line(g1-.62, 3.3, g1+.25, 3.3, INK, 7); D.fl(g1+.3, 3.3, g1+1.15, 3.62, GR, 4); D.t(g1+.1, 4.0, 'gaz d’échappement', 21, GR, 600)
    D.rect(lim-.1, 0, lim+.1, 2.0, '#b9b2a6', INK, 1.4); D.t(lim, 2.55, 'limite', 20, GR)
    D.fl(1.3, 3.75, 4.4, 3.75, AIR, 5); D.t(2.85, 4.0, 'vent dominant', 21, AIR, 600); D.t(.3, 4.82, 'Sud', 20, GR, 600, 'start'); D.t(11.3, 4.82, 'Nord', 20, GR, 600, 'end')
    D.cote(0, -1.05, g0, -1.05, '6,65 m', TC, 22, w=2); D.cote(g0, -1.05, g1, -1.05, '2,00', TC, 22, w=2); D.cote(g1, -1.05, lim, -1.05, '2,10', TC, 22, w=2)
    # plan d'un logement avec les détecteurs, sous la coupe
    P = plans.fond(1, (-.7, -.4, 15.9, 8.35), 54, pieces=False, meub=.4)
    for t, x, y in (('Chambre 1', 9.45, 7.35), ('Chambre 2', 1.95, .5), ('Cuisine', 5.45, 7.35), ('Séjour et repas', 7.3, 3.1)): P.t(x, y, t, 22, INK, 600, halo=True)
    for x, y in ((3.2, 4.65), (2.95, 2.75), (10.5, 5.15)): detect(P, x, y)
    for x, y in ((10.5, 6.5), (4.5, 5.9)): P.rect(x-.3, y-.3, x+.3, y+.3, '#fff', EU, 3, rx=4); P.t(x, y-.14, 'CO', 21, EU, 600)
    y0 = D.Y(-1.75); D.a(f'<svg x="3" y="{y0:.0f}" width="{P.w:.0f}" height="{P.h:.0f}" viewBox="0 0 {P.w:.0f} {P.h:.0f}">{"".join(P.o)}</svg>')
    detect(D, -.85, -9.0); D.t(-.5, -9.1, 'détecteur de fumée', 22, INK, 600, 'start'); D.rect(4.7, -9.23, 5.18, -8.75, '#fff', EU, 3, rx=4); D.t(4.94, -9.09, 'CO', 21, EU, 600); D.t(5.4, -9.1, 'détecteur de monoxyde de carbone', 22, INK, 600, 'start')
    return D
FIG = {'ep14-tableau': (tableau, '', 'Tableau électrique simplifié d’un logement', '', None), 'ep14-eclairage': (eclairage, '', 'Lumières et prises du séjour et de la cuisine', '', None),
       'ep14-volumes': (volumes, '', 'Volumes de protection de la salle d’eau', '', None), 'ep14-groupe': (groupe, '', 'Groupe électrogène dans la cour et détecteurs du logement', '', None)}
TR = {'Arrivée : câble cuivre de 16 mm²': 'Supply: 16 mm² copper cable', 'depuis le compteur du hall': 'from the meter in the hall', 'général': 'main', 'Il coupe tout le logement': 'Cuts off the whole flat', 'et limite à 60 A': 'and limits it to 60 A', 'différentiel': 'RCD', 'type A': 'type A', 'type F': 'type F',
 'Plaque\nde cuisson': 'Hob', 'Four': 'Oven', 'Lave-linge': 'Washing\nmachine', 'Prises\nde la cuisine': 'Kitchen\nsockets', 'Lumières\ndu jour': 'Day-side\nlighting', 'Climatiseur\ndu séjour': 'Living room\nAC unit', 'Climatiseur\nchambre 1': 'Bedroom 1\nAC unit', 'Climatiseur\nchambre 2': 'Bedroom 2\nAC unit',
 'libre': 'spare', 'Chauffe-eau': 'Water heater', 'Réfrigérateur': 'Fridge', 'Prises\ndu séjour': 'Living room\nsockets', 'Prises\ndes chambres': 'Bedroom\nsockets', 'Lumières\nde la nuit': 'Night-side\nlighting', 'Barre de terre : reliée à chaque prise et à chaque appareil': 'Earth bar: connected to every socket and appliance', 'boucle sous les fondations, mesurée': 'loop under the foundations, measured',
 'Lumières et prises': 'Lights and sockets', 'spot de 800 lumens': '800 lumen downlight', 'suspension, 1 600 lumens': 'pendant, 1,600 lumens', 'lampadaire, 800 lumens': 'floor lamp, 800 lumens', 'bandeau, 3 200 lumens': 'light strip, 3,200 lumens', 'prise de courant': 'socket outlet', 'tableau': 'board', 'Vue de dessus': 'Top view', 'Vue de côté': 'Side view', 'porte': 'door',
 'dans le receveur': 'inside the tray', 'très basse tension de 12 V, étanche': '12 V extra-low voltage, watertight', 'au-dessus du receveur': 'above the tray', 'très basse tension de 12 V seulement': '12 V extra-low voltage only', '0,60 m tout autour': '0.60 m all around', 'lampe à double isolation, protégée par le 30 mA': 'double-insulated light, 30 mA protected', 'hors volume': 'outside the zones', 'prises, lave-linge, interrupteurs ordinaires': 'sockets, washing machine, ordinary switches',
 'Maison': 'House', 'air neuf': 'fresh air', 'air chaud': 'hot air', 'gaz d’échappement': 'exhaust gas', 'limite': 'boundary', 'Sud': 'South', 'Nord': 'North', '12 kVA': '12 kVA', 'Tableau électrique simplifié d’un logement': 'Simplified distribution board of a flat', 'Lumières et prises du séjour et de la cuisine': 'Lights and sockets in the living room and kitchen', 'Volumes de protection de la salle d’eau': 'Protection zones of the shower room', 'Groupe électrogène dans la cour et détecteurs du logement': 'Generator in the yard and detectors in the flat', 'CO': 'CO', 'détecteur de fumée': 'smoke detector', 'détecteur de monoxyde de carbone': 'carbon monoxide detector'}
if __name__ == '__main__': plans.sortir(FIG, os.path.join(ICI, '..', 'assets', 'figures'), tr=TR, pdf=False)
