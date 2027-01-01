# -*- coding: utf-8 -*-
"""Dessins de l'épisode 12 : colonne d'eau et pompe, évacuations jusqu'à la fosse, fosse qui flotte, entrée de pluie."""
import os, json, math, plans
from dessin import *
import maison as m
R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resultats_lots.json')))
H = m.H; W_, A_, P_ = R['eau'], R['assainissement'], R['pluie']
def douche(D, x, z):
    D.line(x, z+1.0, x, z+2.1, EAU, 3.5); D.line(x, z+2.1, x+.35, z+2.1, EAU, 3.5); D.poly([(x+.22, z+2.1), (x+.48, z+2.1), (x+.55, z+1.98), (x+.15, z+1.98)], INK)
    for i in range(4): D.line(x+.2+i*.1, z+1.9, x+.17+i*.12, z+1.35, EAU, 1.6, '5 5')
    D.rect(x-.05, z, x+.75, z+.07, '#fff', GR, 1.4)
def lavabo(D, x, z): D.rect(x, z+.78, x+.55, z+.95, '#fff', GR, 1.6, rx=4); D.rect(x+.2, z, x+.35, z+.78, '#fff', GR, 1.4); D.line(x+.28, z+.95, x+.28, z+1.15, EAU, 3.5)
def evier(D, x, z): D.rect(x, z, x+.95, z+.9, '#ece5d8', GR, 1.6); D.rect(x+.2, z+.72, x+.75, z+.9, '#fff', GR, 1.4); D.line(x+.47, z+.9, x+.47, z+1.15, EAU, 3.5)
def colonne():
    D = Dessin(-5.3, -2.55, 7.9, 10.0, 58); D.rect(-5.3, -2.3, 7.9, -.15, '#e9e0d0')
    D.rect(0, 0, 7.6, 3*H, '#fff')
    for l in range(4): D.rect(0, l*H-(.2 if l else .15), 7.6, l*H, MUR)
    D.rect(0, 0, .2, 3*H, MUR); D.rect(7.4, 0, 7.6, 3*H, MUR); D.line(-5.3, -.15, 7.9, -.15, INK, 2.4)
    for l in range(3):
        z = l*H; D.rect(1.55, z, 1.65, z+H-.2, '#9aa4aa'); D.line(.9, z+2.5, 5.9, z+2.5, '#fff', 8); D.line(.9, z+2.5, 5.9, z+2.5, EAU, 4.5)
        for x in (2.5, 4.28, 5.9): D.line(x, z+2.5, x, z+(1.15 if x < 5 else 1.9), EAU, 3)
        evier(D, 2.03, z); lavabo(D, 4.0, z); douche(D, 5.9, z); D.circ(1.3, z+2.5, 9, '#fff', EAU, 3, True)
        D.t(3.39, z+1.55, f'Logement {l+1}', 17, INK, 600)
    D.line(.9, -.5, .9, 2*H+2.5, EAU, 9)
    # bâche et pompe
    D.rect(-4.3, -1.75, -1.1, -.15, '#c9ced2', INK, 2); D.rect(-4.15, -1.6, -1.25, -.3, '#fff'); D.rect(-4.15, -1.6, -1.25, -.45, '#bcd7e8'); D.t(-2.7, -1.15, 'bâche 6 m³', 21, INK, 600)
    D.poly([(-1.6, -1.45), (-.55, -1.45), (-.55, -.55), (.9, -.55)], 'none', EAU, 7, None, False, join='round'); D.circ(.9, .55, 20, '#fff', EAU, 4, True); D.t(.9, .43, 'P', 22, EAU, 600)
    D.line(-5.3, -.62, -4.3, -.62, EAU, 5); D._pointe(-5.3, -.62, -4.0, -.62, EAU, 5, True); D.t(-5.2, .12, 'eau de la ville', 19, EAU, 600, 'start')
    # hauteur
    D.cote(-.62, -1.5, -.62, 2*H+2.1, '', TC, 20, w=2); D.et(-2.0, 3.9, '9,72 m à monter', 21, TC); D.fl(6.0, 2*H+2.1, 6.0, 2*H+2.1, TC, .1) if 0 else None; D.line(-.62, 2*H+2.1, 5.9, 2*H+2.1, TC, 1.2, '4 6')
    D.t(-5.2, 9.1, 'Ce que la pompe doit vaincre', 21, INK, 600, 'start')
    D.rect(-5.2, 5.6, -1.15, 8.75, '#f6f4ef', CL, 1.2, rx=8)
    for i, (t, v) in enumerate((('monter', '9,72 m'), ('pression', '15,00 m'), ('frottements', '4,94 m'))): D.t(-5.0, 8.15-i*.65, t, 18, INK, 400, 'start'); D.t(-1.3, 8.15-i*.65, v, 18, INK, 600, 'end')
    D.line(-5.0, 6.62, -1.3, 6.62, INK, 1.6); D.t(-5.0, 6.0, 'total', 21, TC, 600, 'start'); D.t(-1.3, 6.0, '29,7 m', 22, TC, 600, 'end')
    D.t(3.6, -1.0, '3,0 m³/h en pointe, tube de 27 mm', 20, EAU, 600); D.t(3.6, -1.65, 'pompe (P) : 0,75 kW', 20, INK, 600)
    return D
def evacuations():
    """profil de principe, hauteurs étirées"""
    D = Dessin(0, -4.6, 15.2, 7.6, 54); D.rect(0, -4.6, 15.2, 0, '#e9e0d0')
    # maison
    for z in (0, 1.75, 3.5, 5.25): D.rect(0, z-.1, 3.5, z+.06, MUR)
    D.rect(3.34, 0, 3.5, 5.7, MUR); D.line(3.5, 0, 15.2, 0, INK, 2.4)
    for z in (.06, 1.81, 3.56): D.rect(.75, z, 1.15, z+.42, '#fff', GR, 1.8, rx=4); D.rect(.55, z, .75, z+.85, '#fff', GR, 1.8); D.poly([(.95, z), (.95, z-.24), (2.4, z-.36)], 'none', EU, 6, None, False, join='round')
    D.line(2.4, -1.05, 2.4, 6.35, EU, 10); D.poly([(2.15, 6.35), (2.65, 6.35), (2.4, 6.6)], EU); D.t(2.95, 6.55, 'air : la chute dépasse le toit', 20, EU, 600, 'start')
    D.t(3.75, 4.35, 'chute Ø 100', 21, EU, 600, 'start'); D.fl(3.7, 4.45, 2.6, 4.45, EU, 2)
    # regard, collecteur
    D.poly([(2.4, -1.0), (4.3, -1.08)], 'none', EU, 10, None, False); D.rect(4.0, -1.45, 4.7, .06, '#f4f1ea', INK, 2); D.poly([(4.35, -1.1), (9.3, -2.05)], 'none', EU, 10, None, False); D.t(3.95, .35, 'regard', 19, INK, 600, 'start')
    D.line(4.75, -1.1, 9.0, -1.1, TC, 1.6, '5 5'); D.cote(8.75, -1.1, 8.75, -1.94, '', TC, 19, w=1.8); D.t(8.6, -1.55, '26 cm', 20, TC, 600, 'end', halo=True); D.t(6.7, -.62, '12,8 m à 2 %', 21, TC, 600)
    # fosse
    D.rect(9.3, -3.95, 12.4, -.75, '#c9ced2', INK, 2.2); D.rect(9.48, -3.78, 12.22, -1.0, '#fff'); D.rect(9.48, -3.78, 12.22, -2.15, '#d7c3a6'); D.rect(9.48, -3.78, 12.22, -3.35, '#a98a5f'); D.line(9.25, -2.05, 9.7, -2.05, EU, 10); D.line(9.7, -2.02, 9.7, -2.5, EU, 8)
    D.rect(10.5, -1.0, 11.2, .06, '#f4f1ea', INK, 2); D.t(10.85, .35, 'tampon', 19, INK, 600); D.t(10.85, -2.85, 'fosse 7 m³', 21, INK, 600); D.t(10.85, -1.7, 'air', 18, GR)
    D.poly([(12.0, -2.5), (12.0, -2.2), (13.0, -2.3), (15.0, -2.35)], 'none', EU, 8, None, False, join='round'); D.rect(12.95, -2.95, 15.2, -2.42, '#dcd3bd', GR, 1.2, '4 4')
    for x in (13.4, 14.1, 14.8): D.fl(x, -2.95, x, -3.65, VERT, 3)
    D.t(13.95, -1.55, 'infiltration', 20, INK, 600); D.t(13.95, -4.2, '31,6 m²', 20, INK, 600)
    # pluie
    D.line(3.68, 5.2, 3.68, .15, EP, 6); D.fl(3.68, .15, 3.68, .1, EP, 1) if 0 else None
    D.t(5.1, 3.0, 'la pluie a son', 20, EP, 600, 'start'); D.t(5.1, 2.5, 'propre tuyau', 20, EP, 600, 'start'); D.fl(5.0, 2.8, 3.85, 2.8, EP, 2)
    D.poly([(3.68, .2), (3.68, -.35), (5.6, -.35)], 'none', EP, 5, None, False) if 0 else None
    D.line(11.6, -.8, 11.6, 3.2, EU, 5, '9 6'); D.poly([(11.42, 3.2), (11.78, 3.2), (11.6, 3.42)], EU); D.t(11.35, 3.9, 'gaz de la fosse, vers le toit', 19, EU, 600)
    D.t(.3, -4.2, 'Dessin de principe, hauteurs étirées', 18, GR, 400, 'start'); return D
def flotte():
    D = Dessin(0, -.35, 15.2, 9.0, 54)
    for i, (x, t, eau, P, c, mot) in enumerate(((.5, 'Fosse vide', 0, '126 kN', ACI, 'elle flotte'), (8.1, 'Fosse gardée en eau', 1, '196 kN', VERT, 'elle reste en place'))):
        D.rect(x-.3, 1.0, x+6.9, 6.2, '#cfe2ee'); D.rect(x-.3, 6.1, x+6.9, 6.2, EAU); D.t(x+3.3, 8.45, t, 24, INK, 600)
        dz = .55 if not eau else 0; D.rect(x+1.2, 2.55+dz, x+5.4, 6.0+dz, '#c9ced2', INK, 2.4); D.rect(x+1.5, 2.85+dz, x+5.1, 5.7+dz, '#fff')
        if eau: D.rect(x+1.5, 2.85, x+5.1, 5.1, '#8fbdd8')
        D.line(x+3.3, 5.35+dz, x+3.3, 3.95+dz, INK, 9); D._pointe(x+3.3, 5.35+dz, x+3.3, 3.55+dz, INK, 9, 26); D.t(x+3.0, 4.75+dz, 'poids', 20, INK, 600, 'end'); D.t(x+3.6, 4.75+dz, P, 21, INK, 600, 'start')
        D.line(x+3.3, 1.15, x+3.3, 2.05+dz*.9, EAU, 9); D._pointe(x+3.3, 1.15, x+3.3, 2.45+dz*.95, EAU, 9, 26); D.t(x+3.0, 1.35, 'poussée', 20, EAU, 600, 'end'); D.t(x+3.6, 1.35, '140 kN', 21, EAU, 600, 'start')
        D.t(x+3.3, .2, mot, 24, '#4f6b2f' if eau else c, 600)
    D.t(7.6, 7.45, 'eau du sol jusqu’en surface : le pire cas', 20, EAU, 600); D.line(7.6, .9, 7.6, 7.0, CL, 1.4, '6 6'); return D
def pluie():
    """entrée de pluie droite ou en cône, coupe"""
    D = Dessin(0, 0, 15.2, 7.4, 54)
    for x, t, k, b, c, mot in ((.4, 'Entrée droite', 0, '212 cm² demandés', ACI, '157 cm² : trop petit'), (8.0, 'Entrée en cône', 1, '149 cm² demandés', VERT, '157 cm² : suffit')):
        D.t(x+3.4, 6.75, t, 24, INK, 600); z = 4.1
        g = .55; d = 1.25 if k else g
        D.poly([(x, z), (x+3.4-d, z), (x+3.4-g, z-.95), (x+3.4-g, z-1.1), (x, z-1.1)], MUR); D.poly([(x+6.8, z), (x+3.4+d, z), (x+3.4+g, z-.95), (x+3.4+g, z-1.1), (x+6.8, z-1.1)], MUR)
        for s in (-1, 1): D.line(x+3.4+s*(g+.04), z-.9, x+3.4+s*(g+.04), 1.75, GR, 4)
        D.rect(x, z, x+6.8, z+.42, '#a9cbe0', op=.9); D.poly([(x+3.4-d, z), (x+3.4+d, z), (x+3.4+g*.75, z-1.0), (x+3.4+g*.75, 1.75), (x+3.4-g*.75, 1.75), (x+3.4-g*.75, z-1.0)], '#a9cbe0', op=.9)
        for s in (-1, 1): D.fl(x+3.4+s*2.9, z+.75, x+3.4+s*1.5, z+.75, EAU, 3)
        D.fl(x+3.4, 3.0, x+3.4, 2.0, EAU, 3); D.arc(x+3.4, z, 1.0 if not k else 1.45, 0, 180, INK, 2); D.arc(x+3.4, z, .55 if not k else .8, 0, 180, INK, 1.4); D.line(x+3.4, z, x+3.4, z+(1.0 if not k else 1.45), INK, 1.4)
        D.t(x+3.4, 1.05, b, 20, INK, 400); D.t(x+3.4, .35, mot, 22, '#4f6b2f' if k else c, 600)
    return D
FIG = {'ep12-colonne': (colonne, '', 'La bâche, la pompe et la colonne d’eau sur trois niveaux', '', None),
       'ep12-evacuations': (evacuations, '', 'Les eaux usées, de la chute à la fosse puis à l’infiltration', '', None),
       'ep12-fosse-flotte': (flotte, '', 'Poids et poussée de l’eau sur une fosse vide et sur une fosse en eau', '', None),
       'ep12-entree-pluie': (pluie, '', 'Entrée de pluie droite et entrée en cône sur le toit', '', None)}
TR = {'Logement 1': 'Flat 1', 'Logement 2': 'Flat 2', 'Logement 3': 'Flat 3', 'bâche 6 m³': 'tank 6 m³', 'eau de la ville': 'town water', '9,72 m à monter': '9.72 m to climb', 'Ce que la pompe doit vaincre': 'What the pump must overcome', 'monter': 'climb', 'pression': 'pressure', 'frottements': 'pipe friction', 'total': 'total',
 '3,0 m³/h en pointe, tube de 27 mm': '3.0 m³/h at peak, 27 mm pipe', 'pompe (P) : 0,75 kW': 'pump (P): 0.75 kW', 'air : la chute dépasse le toit': 'air: the stack rises above the roof', 'chute Ø 100': 'stack Ø 100', 'regard': 'chamber', '12,8 m à 2 %': '12.8 m at 2%', 'tampon': 'cover', 'fosse 7 m³': 'septic 7 m³', 'air': 'air', 'infiltration': 'soakaway',
 'la pluie a son': 'rain has its', 'propre tuyau': 'own pipe', 'gaz de la fosse, vers le toit': 'septic gases, to the roof', 'Dessin de principe, hauteurs étirées': 'Diagram only, heights stretched', 'Fosse vide': 'Empty tank', 'Fosse gardée en eau': 'Tank kept full', 'elle flotte': 'it floats', 'elle reste en place': 'it stays put', 'poids': 'weight', 'poussée': 'uplift', 'eau du sol jusqu’en surface : le pire cas': 'groundwater up to the surface: the worst case',
 'Entrée droite': 'Straight outlet', 'Entrée en cône': 'Tapered outlet', '212 cm² demandés': '212 cm² needed', '149 cm² demandés': '149 cm² needed', '157 cm² : trop petit': '157 cm²: too small', '157 cm² : suffit': '157 cm²: enough',
 'La bâche, la pompe et la colonne d’eau sur trois niveaux': 'The tank, the pump and the water riser over three levels', 'Les eaux usées, de la chute à la fosse puis à l’infiltration': 'Waste water, from the stack to the septic tank and the soakaway', 'Poids et poussée de l’eau sur une fosse vide et sur une fosse en eau': 'Weight and uplift on an empty tank and on a full tank', 'Entrée de pluie droite et entrée en cône sur le toit': 'Straight and tapered rain outlets on the roof'}
if __name__ == '__main__': plans.sortir(FIG, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'figures'), tr=TR, pdf=False)
