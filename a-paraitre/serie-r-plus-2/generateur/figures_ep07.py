# -*- coding: utf-8 -*-
"""Dessins de l'épisode 7 : les réseaux dans le plan (terrain, logement, coupe des gaines, plafond)."""
import os, plans
from dessin import *
import maison as m
H = m.H
OX, OY = m.T['ox'], m.T['oy']
# chutes d'eaux usées, repère de la maison : ouest, cuisine, est, buanderie (comme les planches PL-02 et PL-03 du dossier A3)
CH_O, CH_C, CH_E, CH_B = (1.03, 7.76), (7.40, 7.78), (14.98, 6.45), (.30, 5.06)
def tuyau(D, P, c, w=5, dash=None, fin=None):
    """tuyau avec un liseré blanc pour que les croisements restent lisibles"""
    D.poly(P, 'none', '#fff', w+4, None, False, join='round'); D.poly(P, 'none', c, w, dash, False, join='round')
    if fin: (a, b), (x, y) = P[-2], P[-1]; D._pointe(a, b, x, y, c, w, fin)
def point(D, x, y, c, r=9): D.circ(x, y, r, '#fff', c, 4, True)
def nettoie(D):
    D.o = [o for o in D.o if not any(t in o for t in ('Réfr.', 'Fridge', 'monte', 'descend', '>up<', '>down<'))]; return D
def terrain():
    D = Dessin(-.7, -6.2, 21.9, 25.9, 38); s = m.SITE
    D.rect(-.7, -3.1, 21.9, -.9, '#dcdfe1'); D.line(-.7, -2.0, 21.9, -2.0, '#fff', 3, '20 16'); D.rect(-.7, -.9, 21.9, 0, '#eceae5'); D.t(4.6, -2.72, 'RUE', 20, GR, 600)
    D.rect(0, 0, 20, 25, '#f1f3ea', INK, 3); D.rect(.15, .15, 17.9, 6, '#ebe8e1'); D.rect(*s['allee'], '#e0dbd1')
    for a, b, c, d in s['voitures']: D.rect(a, b, c, d, '#fff', CL, 1.2); D.rect(a+.35, b+.4, c-.35, d-.4, '#eef1f3', CL, 1, rx=14); D.t((a+c)/2, (b+d)/2-.18, 'voiture', 18, GR)
    # maison
    x0, y0 = OX-.125, OY-.125; D.rect(x0, y0, x0+15.45, y0+8.25, '#e3dccf', INK, 3); D.t(8.3, 9.9, 'La maison', 27, INK, 600)
    D.rect(13.9, 6.25, 14.83, 8.6, '#fff', INK, 2); D.et(11.9, 7.2, 'gaine commune', 19, INK, f='#e3dccf')
    D.rect(11.1, 14.12, 12.9, 14.34, '#fff', INK, 1.5); D.t(12.0, 13.35, 'chambre 1', 18, GR, 600)
    # zones dans la cour et devant
    D.rect(*s['infiltration'], '#dfe7cd', EU, 2, '9 6'); D.rect(*s['fosse'], '#ecd9c3', EU, 2.4); D.rect(*s['groupe'], '#dfe1e3', INK, 2.4); D.rect(*s['bache'], '#cfe2ee', EAU, 2.4)
    # eaux usées
    E = lambda p: (p[0]+OX, p[1]+OY)
    xe, ye = E(CH_E); xc, yc = E(CH_C); xo, yo = E(CH_O); xb, yb = E(CH_B); yc_ = 14.86   # collecteur
    tuyau(D, [(xb, yb), (1.72, yb), (1.72, yc_), (7.4, yc_)], EU); tuyau(D, [(xo, yo), (xo, yc_)], EU); tuyau(D, [(xc, yc), (xc, yc_)], EU)
    tuyau(D, [(xe, ye), (xe, yc_), (7.4, yc_), (7.4, 16.6), (6.2, 16.6)], EU, fin=16); tuyau(D, [(2.6, 16.6), (2.1, 16.6), (2.1, 20.6), (2.95, 20.6)], EU, fin=16)
    for x, y in (E(CH_E), E(CH_C), E(CH_O), E(CH_B)): point(D, x, y, EU)
    # pluie : un tuyau enterré de chaque côté de la maison, vers le caniveau de la rue (choix de Thierry, 1/01/2027)
    tuyau(D, [(2.95, 14.2), (2.95, 14.5), (.95, 14.5), (.95, -.75)], EP, 4, fin=15); tuyau(D, [(17.05, 14.2), (17.05, 14.5), (19.68, 14.5), (19.68, -.75)], EP, 4, fin=15)
    for x in (2.95, 17.05): D.circ(x, 14.25, 6, EP, '#fff', 2, True)
    D.t(1.45, 9.3, 'pluie', 19, EP, 600, rot=-90)
    # eau potable
    tuyau(D, [(12.5, -.7), (12.5, 1.8), (13.15, 1.8)], EAU, 5, fin=15); tuyau(D, [(14.37, 2.8), (14.37, 6.6)], EAU, 5); point(D, 14.37, 6.9, EAU)
    # courant
    tuyau(D, [(18.72, -.7), (18.72, 10.6), (14.2, 10.6), (14.2, 7.9)], ELEC, 4); tuyau(D, [(17.9, 21.9), (19.3, 21.9), (19.3, 11.2), (14.58, 11.2), (14.58, 7.9)], ELEC, 4, '10 6')
    D.rect(14.0, 7.6, 14.75, 8.1, ELEC, INK, 1.2)
    # camion
    D.line(.55, -.3, .55, 17.1, GR, 4, '3 8', cap='round'); D.line(.55, 17.1, 2.5, 17.1, GR, 4, '3 8', cap='round')
    D.t(4.35, 16.72, 'Fosse 7 m³', 20, INK, 600); D.t(4.35, 15.95, 'toutes eaux', 18, GR); D.t(8.75, 20.75, 'Infiltration 31,6 m²', 22, INK, 600); D.t(8.75, 19.95, 'selon l’étude de sol', 18, GR)
    D.t(16.7, 21.95, 'Groupe', 20, INK, 600); D.t(16.7, 21.3, 'local ventilé', 15, GR); D.t(14.8, 1.85, 'Bâche', 21, INK, 600); D.t(14.8, 1.15, '6 m³', 20, INK, 600)
    D.cote(11.6, 14.34, 11.6, 19.25, '5 m', TC, 21, w=1.6); D.cote(8.75, 22, 8.75, 25, '3 m', TC, 21, w=1.6); D.cote(0, 22.5, 3.0, 22.5, '3 m', TC, 21, w=1.6)
    D.line(15.5, 20.9, 12.9, 14.34, TC, 1.6, '7 5'); D.et(14.25, 17.5, '7 m', 21, TC, f='#f1f3ea')
    D.nord(21.0, 21.4, 1.5)
    L_ = [(EAU, 'eau potable', None), (ELEC, 'courant', None), (EU, 'eaux usées', None), (EP, 'eau de pluie', None), (GR, 'tuyau du camion, 19 m', '3 8'), (ELEC, 'câble du groupe, 20 m', '10 6')]
    for i, (c, t, d) in enumerate(L_): x, y = (-.2+(i % 3)*6.1 if i < 4 else 0), -4.1; x, y = [(-.3, -4.2), (6.6, -4.2), (11.9, -4.2), (-.3, -5.5), (6.6, -5.5), (14.4, -5.5)][i]; D.line(x, y+.16, x+1.3, y+.16, c, 6, d, cap='butt' if d != '3 8' else 'round'); D.t(x+1.55, y, t, 19.5, INK, 400, 'start')
    return D
def logement():
    D = nettoie(plans.fond(1, (-.6, -1.75, 15.9, 10.3), 54, pieces=False, meub=.5)); z = len(D.o)
    for r, c in (((.125, 4.075, 3.75, 7.875), EAU), ((13.05, 5.35, 15.075, 7.875), EAU)): D.rect(*r, c, op=.16)
    D.rect(11.5, .125, 12.425, 2.45, '#f2e3b8', INK, 2); 
    # poutre de la file 2 et coffre au plafond
    w = [(11.96, 2.1), (11.96, 3.2), (11.05, 3.2), (11.05, 3.62), (7.28, 3.62), (7.28, 4.4), (3.38, 4.4), (3.38, 7.1)]
    D.poly(w, 'none', '#fff', 9, None, False, join='round', op=.8); D.poly(w, 'none', EAU, 5, None, False, join='round')
    for p in ([(7.28, 4.4), (7.28, 7.0)], [(11.96, 3.2), (11.96, 4.65), (13.25, 4.65), (13.25, 6.95)], [(3.38, 4.4), (1.25, 4.4)], [(3.38, 5.75), (.6, 5.75), (.6, 6.1)]): D.poly(p, 'none', '#fff', 9, None, False, join='round', op=.8); D.poly(p, 'none', EAU, 5, None, False, join='round')
    # évacuations
    for p in ([(3.1, 7.62), (1.03, 7.62)], [(1.2, 4.5), (.3, 5.06)], [(.5, 4.4), (.3, 5.06)], [(13.3, 7.3), (14.3, 6.45), (14.9, 6.45)], [(14.6, 7.3), (14.9, 6.5)], [(7.25, 7.2), (7.4, 7.7)]): D.poly(p, 'none', EU, 4, '8 5', False)
    for p in (CH_O, CH_C, CH_E, CH_B): D.circ(*p, 11, EU, '#fff', 3, True)
    D.rect(10.65, 2.52, 11.25, 2.66, ELEC, INK, 1.4); D.line(11.25, 2.58, 11.85, 2.0, ELEC, 4, '8 5')
    T = lambda x, y, t, k=20, c=INK, an='middle': D.t(x, y, t, k, c, 600, an, halo=True)
    T(2.2, 6.5, 'Salle de bains', 18); T(5.5, 7.1, 'Cuisine'); T(9.9, 7.2, 'Chambre 1'); T(2.0, 2.75, 'Chambre 2'); T(5.7, 2.55, 'Séjour et repas'); T(13.5, 3.75, 'Palier', 18)
    T(1.72, 4.98, 'Buanderie', 16); T(14.22, 5.02+.0, 'Salle d’eau', 17) if 0 else T(14.25, 5.48, 'Salle d’eau', 16)
    # étiquettes hors du plan
    T(-.1, 9.5, 'Pôle ouest', 22, EAU, 'start'); D.fl(1.0, 9.35, 1.0, 7.98, EU, 2); T(5.4, 9.5, 'petite chute de la cuisine', 20, EU, 'start'); D.fl(7.4, 9.35, 7.4, 8.0, EU, 2)
    T(15.7, 9.5, 'Pôle est', 22, EAU, 'end'); D.fl(14.98, 9.35, 14.98, 6.72, EU, 2)
    T(12.9, -1.35, 'Gaine commune, 2,2 m²', 20, INK); D.fl(11.96, -.95, 11.96, .5, INK, 2); T(9.42, 2.85, 'tableau', 20, ELEC, 'end'); D.fl(9.52, 2.95, 10.58, 2.62, ELEC, 2)
    return D
def coupe_gaines():
    D = Dessin(-.9, -2.9, 16.1, 11.9, 50); gz = -.15
    D.rect(-.9, -1.5, 16.1, gz, '#e9e0d0'); D.line(-.9, gz, 16.1, gz, INK, 2.4)
    for a, b in ((.125, 3.75), (13.05, 15.075)): D.rect(a, 0, b, 3*H, '#dce8f0')
    for l in range(4): D.rect(-.125, l*H-(.2 if l else .15), 15.325, l*H, MUR)
    for a, b in ((-.125, .125), (15.075, 15.325)): D.rect(a, 0, b, 3*H+.6, MUR)
    for x in (3.8, 7.6, 11.4, 13.0):
        for l in range(3): D.rect(x-.05, l*H, x+.05, (l+1)*H-.2, '#9aa4aa')
    for x in (0, 3.8, 7.6, 11.4, 15.2):
        for l in (1, 2, 3): D.rect(x-.12, l*H-.3, x+.12, l*H-.2, MUR)
    # gaine commune, en avant
    D.rect(11.52, .03, 12.9, 3*H-.22, '#faf1d8', INK, 1.6, '8 5'); D.line(11.95, -.05, 11.95, 2*H+2.4, EAU, 6); D.line(12.5, .6, 12.5, 2*H+1.8, ELEC, 5)
    for l in range(3): D.line(11.95, l*H+2.4, 11.42, l*H+2.4, EAU, 5); D.line(12.5, l*H+1.8, 11.42, l*H+1.8, ELEC, 4)
    D.rect(11.66, .35, 12.24, .95, '#fff', EAU, 3, rx=5); D.t(11.95, .5, 'P', 20, EAU, 600)
    # chutes
    for x in (.32, 1.03, 7.4, 14.9):
        D.line(x, -.6, x, 10.5, EU, 8); D.poly([(x-.2, 10.5), (x+.2, 10.5), (x, 10.72)], EU)
    for l in range(3):
        z = l*H
        # WC, baignoire, évier, douche, lavabo
        D.rect(1.9, z, 2.3, z+.42, '#fff', GR, 1.6, rx=3); D.rect(2.3, z, 2.48, z+.85, '#fff', GR, 1.6); D.line(2.05, z-.24, 1.03, z-.28, EU, 5); D.line(2.05, z, 2.05, z-.24, EU, 5)
        D.rect(6.55, z, 7.25, z+.9, '#fff', GR, 1.6); D.line(6.9, z+.55, 7.4, z+.5, EU, 4)
        D.rect(13.3, z, 13.7, z+.42, '#fff', GR, 1.6, rx=3); D.rect(13.15, z, 13.32, z+.85, '#fff', GR, 1.6); D.line(13.5, z, 13.5, z-.24, EU, 5); D.line(13.5, z-.24, 14.9, z-.28, EU, 5)
        D.t(2.3, z+1.85, 'Salle de bains', 19, INK, 600, halo=True); D.t(5.45, z+1.85, 'Cuisine', 19, INK, 600); D.t(9.5, z+1.3, 'Chambre 1', 19, INK, 600); D.t(13.93, z+1.85, 'Salle d’eau', 16.5, INK, 600, halo=True)
    # collecteur
    D.line(14.9, -.6, 5.0, -.8, EU, 7); D.line(.32, -.7, 5.0, -.8, EU, 7); D.circ(5.0, -.8, 9, '#fff', EU, 4, True); D.fl(5.0, -.95, 5.0, -1.9, EU, 4); D.t(5.0, -2.45, 'vers la fosse', 20, EU, 600); D.t(9.9, -1.25, 'pente 2 %', 19, EU, 600)
    D.t(7.4, 11.15, 'les chutes montent jusqu’au toit, pour respirer', 20, EU, 600); D.t(12.2, -2.45, 'pompe (P), eau et courant', 20, INK, 600); D.t(12.2, 9.95, 'gaine commune', 19, INK, 600); D.fl(12.2, 9.85, 12.2, 9.0, INK, 1.6); D.fl(12.2, -2.0, 11.97, -.25, INK, 1.6)
    return D
def plafond():
    """coupe nord-sud au droit de la poutre de la file 2, entre séjour et cuisine"""
    D = Dessin(1.75, -.18, 5.95, 3.5, 190); D.rect(1.75, -.18, 5.95, 0, '#d9d2c4'); D.line(1.75, 0, 5.95, 0, INK, 2.4)
    D.rect(1.75, 2.86, 5.95, 3.06, MUR); D.rect(1.75, 2.81, 5.95, 2.86, '#cfd5d9')
    D.rect(3.42, 2.50, 4.58, 2.81, '#fdf6e3', INK, 2); D.rect(3.9, 2.61, 4.1, 2.87, MUR)
    for h, c, d in ((2.575, EAU, 0), (2.535, ACI, .07)): D.poly([(3.56+d, 2.80), (3.56+d, h), (4.36-d, h), (4.36-d, 2.80)], 'none', c, 6, None, False, join='round')
    D.poly([(3.70, 2.80), (3.70, 2.595), (4.22, 2.595), (4.22, 2.80)], 'none', ELEC, 5, None, False, join='round')
    plans.perso(D, 2.85, 0); D.rect(4.75, 0, 5.4, 2.1, '#f1f3f4', GR, 1.6); D.rect(5.4, 0, 5.95, .9, '#ece5d8', GR, 1.6); D.t(5.075, 1.1, 'réfrigérateur', 17, GR, 400, rot=-90)
    D.cote(2.2, 0, 2.2, 2.81, '2,81 m', INK, 24, w=1.8); D.cote(4.0, 0, 4.0, 2.50, '2,50 m', TC, 24, w=2)
    D.t(4.0, 3.26, 'poutre, dessous à 2,61 m', 22, INK, 600); D.fl(4.0, 3.2, 4.0, 2.9, INK, 2)
    D.t(5.3, 2.36, 'coffre', 22, INK, 600); D.fl(4.95, 2.42, 4.6, 2.58, INK, 2); D.t(2.85, 2.0, 'séjour', 22, GR, 600); D.t(5.62, 1.35, 'cuisine', 21, GR, 600)
    D.t(3.38, 2.33, 'eau froide, eau chaude, courant', 17, GR, 400) if 0 else None
    return D
FIG = {'ep07-terrain': (terrain, '', 'Plan du terrain avec l’eau, le courant, les eaux usées, la pluie et le groupe électrogène', '', None),
       'ep07-logement': (logement, '', 'Plan d’un logement avec les deux pôles d’eau, la gaine commune et les parcours', '', None),
       'ep07-coupe-gaines': (coupe_gaines, '', 'Coupe de la maison avec les chutes superposées et la gaine commune', '', None),
       'ep07-plafond': (plafond, '', 'Coupe du plafond entre le séjour et la cuisine, avec la poutre et le coffre', '', None)}
TR = {'pluie': 'rain', 'Groupe': 'Genset', 'local ventilé': 'vented shed', 'RUE': 'STREET', 'voiture': 'car', 'La maison': 'The house', 'gaine commune': 'shared shaft', 'chambre 1': 'bedroom 1', 'Fosse 7 m³': 'Septic 7 m³', 'Infiltration 31,6 m²': 'Soakaway bed 31.6 m²', 'Bâche': 'Tank',
 'eau potable': 'drinking water', 'courant': 'power', 'eaux usées': 'waste water', 'eau de pluie': 'rainwater', 'tuyau du camion, 19 m': 'truck hose, 19 m', 'câble du groupe, 20 m': 'generator cable, 20 m',
 'Pôle ouest': 'West core', 'Pôle est': 'East core', 'petite chute de la cuisine': 'small kitchen stack', 'Gaine commune, 2,2 m²': 'Shared shaft, 2.2 m²', 'tableau': 'fuse board',
 'vers la fosse': 'to the septic tank', 'les chutes montent jusqu’au toit, pour respirer': 'the stacks rise to the roof, to breathe', 'pompe (P), eau et courant': 'pump (P), water and power',
 'poutre, dessous à 2,61 m': 'beam, underside at 2.61 m', 'coffre': 'service box', 'réfrigérateur': 'refrigerator', 'séjour': 'living', 'cuisine': 'kitchen',
 'Plan du terrain avec l’eau, le courant, les eaux usées, la pluie et le groupe électrogène': 'Site plan with water, power, waste water, rain and generator', 'Plan d’un logement avec les deux pôles d’eau, la gaine commune et les parcours': 'Plan of a flat with its two wet cores, the shared shaft and the pipe runs',
 'Coupe de la maison avec les chutes superposées et la gaine commune': 'Section of the house with the stacked drains and the shared shaft', 'Coupe du plafond entre le séjour et la cuisine, avec la poutre et le coffre': 'Ceiling section between living room and kitchen, with the beam and the service box'}
if __name__ == '__main__': plans.sortir(FIG, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'figures'), tr=TR, pdf=False)
