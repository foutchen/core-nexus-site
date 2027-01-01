# -*- coding: utf-8 -*-
"""Dessins de l'épisode 16 : l'arbre du dossier, un seul fichier de données, la liste de contrôle, les points à reprendre."""
import os, plans
from dessin import *
import maison as m
ICI = os.path.dirname(os.path.abspath(__file__)); BX = '#8B3A4E'; BXC = '#f4e6ea'
OK, RES, COR = '#2f7a5f', '#9a7410', '#a2322b'
def R(D, x, y, w, h, f, c=INK, l=1.8, rx=0): D.rect(x, y, x+w, y+h, f, c, l, rx=rx)
# ---------- 1. l'arbre du dossier
ARBRE = [('A', 'Situation', 'où est la maison', 'plan de situation, plan de masse', '#e3ead6'), ('B', 'Architecture', 'à quoi elle ressemble', 'niveaux, toit, coupes, façades', '#f4e6ea'), ('C', 'Lots techniques', 'comment elle marche', 'structure, eau, froid, électricité', '#dfeaf1'),
         ('D', 'Perspectives', 'ce qu’on verra', 'images de la maquette', '#f5ead3'), ('E', 'Notes de calcul', 'pourquoi ça tient', 'charges, béton, réseaux', '#ebe6de')]
def arbre():
    D = Dessin(0, 0, 900, 850, 1); R(D, 24, 742, 852, 92, BX, 'none', 0, 14); D.t(450, 794, 'Le dossier de la maison', 29, '#fff', 600); D.t(450, 761, 'couverture, sommaire, descriptif', 21, '#fff')
    D.line(74, 742, 74, 79.5, BX, 5)
    for i, (l, t, q, c, f) in enumerate(ARBRE):
        y = 590-i*142; D.line(74, y+60, 132, y+60, BX, 5); R(D, 132, y, 744, 120, f, INK, 2, 14); D.circ(190, y+60, 34, BX, 'none'); D.t(190, y+47, l, 36, '#fff', 600); D.t(246, y+76, t, 27, INK, 600, 'start'); D.t(246, y+46, c, 21, INK, 400, 'start'); D.t(246, y+18, q, 20, GR, 400, 'start')
        for k in range(3): x = 752+k*13; R(D, x, y+28+k*6, 66, 50, '#fff', INK, 1.6)
        x, yy = 778, y+40
        if l == 'A': D.rect(x+10, yy+10, x+56, yy+40, '#dfe7cd', GR, 1.2); D.rect(x+20, yy+16, x+44, yy+30, TC)
        if l == 'B': D.rect(x+10, yy+10, x+56, yy+40, 'none', INK, 3); D.line(x+30, yy+10, x+30, yy+40, INK, 3); D.line(x+30, yy+24, x+56, yy+24, INK, 3)
        if l == 'C': D.line(x+10, yy+36, x+56, yy+36, EAU, 4); D.line(x+10, yy+25, x+56, yy+25, ELEC, 4); D.line(x+10, yy+14, x+56, yy+14, EU, 4)
        if l == 'D': D.poly([(x+12, yy+10), (x+12, yy+30), (x+30, yy+40), (x+54, yy+32), (x+54, yy+12), (x+30, yy+8)], '#d9cfc0', INK, 1.4); D.line(x+30, yy+8, x+30, yy+40, INK, 1.4)
        if l == 'E':
            D.poly([(x+10+q_, yy+36-26*(1-((q_-23)/23)**2)) for q_ in range(0, 47, 2)], 'none', ACI, 3, None, False); D.line(x+8, yy+36, x+58, yy+36, INK, 2)
    return D
# ---------- 2. un seul fichier de données
def iso(D, ox, oy, k):
    """ossature vue en perspective, tirée des axes de maison.py"""
    P = lambda x, y, z: (ox+k*(x*.87-y*.62), oy+k*(x*.26+y*.36+z))
    for z in range(4):
        h = z*m.H; q = [P(0, 0, h), P(15.2, 0, h), P(15.2, 8, h), P(0, 8, h)]
        if z: D.poly(q, '#d9dde0', INK, 1.2, op=.92)
        else: D.poly(q, '#e4dac8', GR, 1)
        if z < 3:
            for _, x, y in sorted(m.COLS, key=lambda c: -c[2]): a, b = P(x, y, h), P(x, y, h+m.H); D.line(*a, *b, MUR, 3.4)
def donnees():
    D = Dessin(0, 30, 900, 1010, 1); R(D, 200, 812, 500, 184, BX, 'none', 0, 16); D.t(450, 953, 'Un seul fichier de données', 27, '#fff', 600)
    for i, t in enumerate(('axes tous les 3,80 m et 4,00 m', 'étages de 3,06 m, murs, portes', 'fenêtres, poteaux, meubles')): D.t(450, 915-i*33, t, 22, '#fff')
    B = [(24, 426, 'Les plans', 'planches A3 en PDF'), (462, 426, 'Les calculs', 'structure et réseaux'), (24, 52, 'Les tableaux', 'surfaces et ouvertures'), (462, 52, 'La maquette', 'Blender, Revit, images')]
    for x, y, t, s in B: R(D, x, y, 414, 330, '#fff', INK, 2.2, 14); D.t(x+207, y+50, t, 26, INK, 600); D.t(x+207, y+20, s, 21, GR)
    for x in (231, 669): D.poly([(450, 784), (x, 784), (x, 760)], 'none', BX, 5, None, False); D._pointe(x, 784, x, 758, BX, 5, 18)
    for x in (231, 669): D.poly([(450, 404), (x, 404), (x, 386)], 'none', BX, 5, None, False); D._pointe(x, 404, x, 384, BX, 5, 18)
    D.rect(447, 404, 453, 814, BX)
    # plan
    L_ = plans.plan_niveau(1); D.a(f'<svg x="44" y="{1010-426-322:.0f}" width="374" height="236" viewBox="130 150 800 500">{"".join(L_.o)}</svg>')
    # calculs : moment de la poutre sur deux travées
    x0, y0 = 490, 622; D.rect(x0, y0, x0+358, y0+22, '#c9ced2', INK, 1.6)
    for q in (0, 179, 358): D.poly([(x0+q, y0), (x0+q-14, y0-24), (x0+q+14, y0-24)], MUR)
    for i in range(13): D.fl(x0+6+i*28.8, y0+70, x0+6+i*28.8, y0+26, GR, 1.6)
    p = []
    for i in range(61): u = i/30; s = u if u <= 1 else 2-u; p.append((x0+u*179, 545-(4*s*(1-s)*40-s*52)))
    D.poly(p+[(x0+358, 545), (x0, 545)], '#f3dcd9', ACI, 3); D.line(x0, 545, x0+358, 545, INK, 1.4); D.t(669, 708, 'charges, moments, aciers', 20, INK)
    # tableau
    for i, r in enumerate((m.ROOMS[0], m.ROOMS[2], m.ROOMS[7], m.ROOMS[3], m.ROOMS[6])):
        y = 322-i*43; D.line(44, y-10, 418, y-10, CL, 1.4); D.t(56, y+4, r[0], 21, INK, 400, 'start'); D.t(406, y+4, n(m.area(r), 1)+' m²', 21, INK, 600, 'end')
    iso(D, 596, 142, 14.2)
    return D
# ---------- 3. la liste de contrôle passée
LISTE = [('Reculs, emprise et limites', OK), ('Mêmes surfaces partout', OK), ('Pièces meublées, passages mesurés', COR), ('Portes : sens et débattement', COR), ('Rien dans un poteau', COR), ('Hauteur libre', OK), ('Fenêtres et air', RES), ('Soleil et protections', RES),
         ('Niveau du sol, eau de pluie', RES), ('Fosse, bâche, groupe, tableau', RES), ('Secours et détecteurs', OK), ('Vue depuis l’entrée', COR), ('Aucune ancienne version', OK), ('Cartouche complet', RES), ('Hypothèses écrites', OK)]
VERD = {OK: 'bon', RES: 'réserve', COR: 'à corriger'}; FD = {OK: '#dcebe3', RES: '#f5e9c8', COR: '#f4dcd8'}
def controle():
    D = Dessin(0, 0, 900, 960, 1); x = 24
    for v in (OK, RES, COR):
        k = sum(1 for _, z in LISTE if z == v); R(D, x, 858, 276, 84, v, 'none', 0, 14); D.t(x+62, 883, str(k), 48, '#fff', 600); D.t(x+108, 891, {OK: 'bons', RES: 'réserves', COR: 'à corriger'}[v], 25, '#fff', 600, 'start'); x += 288
    for i, (t, v) in enumerate(LISTE):
        y = 790-i*55
        if i % 2 == 0: R(D, 24, y, 852, 55, '#f7f5f0', 'none', 0, 6)
        D.t(74, y+19, str(i+1), 22, GR, 600, 'end'); D.t(96, y+19, t, 24, INK, 400, 'start'); R(D, 678, y+9, 186, 38, FD[v], v, 1.8, 19); X, Yy = 706, y+28
        if v == OK: D.poly([(X-9, Yy), (X-2, Yy-8), (X+11, Yy+9)], 'none', v, 4, None, False)
        elif v == COR: D.line(X-8, Yy-8, X+8, Yy+8, v, 4); D.line(X-8, Yy+8, X+8, Yy-8, v, 4)
        else: D.line(X, Yy+10, X, Yy-3, v, 4); D.circ(X, Yy-9, 2.6, v, 'none')
        D.t(X+22, y+19, VERD[v], 21, v, 600, 'start')
    return D
# ---------- 4. les points à reprendre, sur le plan
PTS = [(13.95, 6.05, COR, 'La porte de la salle d’eau ouvre face au WC'), (13.8, 7.38, COR, 'Devant le lavabo : 0,60 m pour 0,61 m'), (.43, 4.97, COR, 'Devant le lave-linge : 0,53 m pour 1,06 m'), (9.35, 5.6, COR, 'Le lit de la chambre 1 se voit depuis l’entrée'), (7.3, 4.38, COR, 'Le réfrigérateur touche le poteau, sur 5 cm'),
       (10.62, 3.62, COR, 'La porte d’entrée ouverte gêne celle de la chambre 1'), (1.95, 7.55, RES, 'Salle de bains : vitrage de 7,9 % pour 8 %'), (6.5, 5.75, RES, 'Triangle de cuisine : un côté de 2,76 m pour 2,70 m'), (5.5, 8.52, RES, 'La casquette ne couvre pas toute la baie'), (2.9, 2.6, RES, 'Chaque chambre n’a qu’une façade'), (8.6, 3.05, RES, 'Pas de WC pour les invités')]
def defauts():
    D = plans.fond(1, (-.95, -8.6, 15.75, 9.05), 54, pieces=False, meub=.75); D.rect(-1, -9, 16, -.2, '#fff')
    D.line(11.25, 3.2, 9.6, 5.3, COR, 2.4, '9 6'); D.poly([m.CUISINE['frigo'], m.CUISINE['feu'], m.CUISINE['evier']], 'none', RES, 2.4, '9 6')
    for t, x, y, k in (('Séjour et repas', 6.0, 2.95, 21), ('Cuisine', 4.75, 7.2, 21), ('Chambre 1', 9.5, 7.3, 21), ('Chambre 2', 1.95, .45, 21), ('Entrée', 10.75, 2.78, 20), ('Palier', 13.3, 4.5, 20)): D.t(x, y, t, k, INK, 600, halo=True)
    for i, (x, y, v, t) in enumerate(PTS):
        D.circ(x, y, 17, v, '#fff', 2.4, px=True); D.t(x, y-.135, str(i+1), 21, '#fff', 600)
        yy = -1.15-i*.66; D.circ(-.45, yy, 16, v, 'none', px=True); D.t(-.45, yy-.13, str(i+1), 20, '#fff', 600); D.t(.1, yy-.13, t, 22, INK, 400, 'start')
    return D
FIG = {'ep16-arbre': (arbre, '', 'L’arbre du dossier en cinq parties', '', None), 'ep16-donnees': (donnees, '', 'Un fichier de données alimente plans, calculs, tableaux et maquette', '', None), 'ep16-controle': (controle, '', 'La liste de contrôle passée sur la maison', '', None), 'ep16-defauts': (defauts, '', 'Les points à reprendre, situés sur le plan', '', None)}
TR = {'Situation': 'Location', 'où est la maison': 'where the house is', 'plan de situation, plan de masse': 'location plan, site plan', 'Architecture': 'Architecture', 'à quoi elle ressemble': 'what it looks like', 'niveaux, toit, coupes, façades': 'floors, roof, sections, elevations', 'Lots techniques': 'Technical trades', 'comment elle marche': 'how it works', 'structure, eau, froid, électricité': 'structure, water, cooling, power',
 'Perspectives': '3D views', 'ce qu’on verra': 'what you will see', 'images de la maquette': 'images from the model', 'Notes de calcul': 'Calculation notes', 'pourquoi ça tient': 'why it stands up', 'charges, béton, réseaux': 'loads, concrete, services', 'Le dossier de la maison': 'The house file', 'couverture, sommaire, descriptif': 'cover, contents, description',
 'Un seul fichier de données': 'A single data file', 'axes tous les 3,80 m et 4,00 m': 'grid lines at 3.80 m and 4.00 m', 'étages de 3,06 m, murs, portes': '3.06 m storeys, walls, doors', 'fenêtres, poteaux, meubles': 'windows, columns, furniture', 'Les plans': 'Drawings', 'planches A3 en PDF': 'A3 sheets in PDF', 'Les calculs': 'Calculations', 'structure et réseaux': 'structure and services', 'Les tableaux': 'Schedules', 'surfaces et ouvertures': 'areas and openings', 'La maquette': '3D model', 'Blender, Revit, images': 'Blender, Revit, images', 'charges, moments, aciers': 'loads, moments, steel',
 'Reculs, emprise et limites': 'Setbacks, footprint, boundaries', 'Mêmes surfaces partout': 'Same areas everywhere', 'Pièces meublées, passages mesurés': 'Rooms furnished, gaps measured', 'Portes : sens et débattement': 'Doors: direction and swing', 'Rien dans un poteau': 'Nothing inside a column', 'Hauteur libre': 'Headroom', 'Fenêtres et air': 'Windows and air', 'Soleil et protections': 'Sun and shading', 'Niveau du sol, eau de pluie': 'Floor level, rainwater', 'Fosse, bâche, groupe, tableau': 'Septic and water tanks, generator', 'Secours et détecteurs': 'Escape and detectors', 'Vue depuis l’entrée': 'View from the entrance', 'Aucune ancienne version': 'No trace of an old version', 'Cartouche complet': 'Complete title block', 'Hypothèses écrites': 'Assumptions written down',
 'bon': 'good', 'réserve': 'caution', 'à corriger': 'to fix', 'bons': 'good', 'réserves': 'cautions',
 'La porte de la salle d’eau ouvre face au WC': 'The shower room door opens facing the WC', 'Devant le lavabo : 0,60 m pour 0,61 m': 'In front of the washbasin: 0.60 m for 0.61 m', 'Devant le lave-linge : 0,53 m pour 1,06 m': 'In front of the washing machine: 0.53 m for 1.06 m', 'Le lit de la chambre 1 se voit depuis l’entrée': 'The bed in bedroom 1 can be seen from the entrance', 'Le réfrigérateur touche le poteau, sur 5 cm': 'The fridge overlaps the column by 5 cm',
 'La porte d’entrée ouverte gêne celle de la chambre 1': 'The open front door obstructs the bedroom 1 door', 'Salle de bains : vitrage de 7,9 % pour 8 %': 'Bathroom: 7.9% glazing for 8%', 'Triangle de cuisine : un côté de 2,76 m pour 2,70 m': 'Kitchen triangle: one side of 2.76 m for 2.70 m', 'La casquette ne couvre pas toute la baie': 'The canopy does not cover the whole window', 'Chaque chambre n’a qu’une façade': 'Each bedroom has only one outside wall', 'Pas de WC pour les invités': 'No guest WC',
 'L’arbre du dossier en cinq parties': 'The set of documents in five parts', 'Un fichier de données alimente plans, calculs, tableaux et maquette': 'One data file feeds drawings, calculations, schedules and model', 'La liste de contrôle passée sur la maison': 'The checklist applied to the house', 'Les points à reprendre, situés sur le plan': 'The points to revise, located on the plan'}
if __name__ == '__main__': plans.sortir(FIG, os.path.join(ICI, '..', 'assets', 'figures'), tr=TR, pdf=False)
