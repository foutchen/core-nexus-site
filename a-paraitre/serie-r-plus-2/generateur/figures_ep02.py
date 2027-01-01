# -*- coding: utf-8 -*-
"""Dessins de l'épisode 2 : zone constructible, bande d'infiltration, parcours du permis."""
import os, plans
from dessin import *
import maison as m
BX = '#8B3A4E'; T = m.T
def zone():
    D = Dessin(-4.3, -4.9, 24.0, 28.0, 25); x0, y0 = T['ox']-.125, T['oy']-.125; x1, y1 = x0+m.BAT['L'], y0+m.BAT['P']
    D.rect(-4.3, -4.9, 24.0, -1.0, '#dcdfe1'); D.line(-4.3, -3.0, 24.0, -3.0, '#fff', 3, '18 14'); D.rect(-4.3, -1.0, 24.0, 0, '#eceae5')
    D.rect(0, 0, 20, 25, '#f1f3e9', INK, 3); D.rect(2, 4, 18, 23, '#f6e7e2', TC, 2.4, '9 6'); D.hach(2, 4, 18, 23, '#e3b9a8', 1.0, .8)
    D.rect(x0, 4.8, x0+11.65, y0, '#efe7db', INK, 1.4); D.rect(x0, y0, x1, y1, '#d9cfc0', INK, 2.6)
    D.t(10, 10.6, 'la maison', 24, INK, 600); D.t(10, 9.35, '15,45 × 8,25 = 127,5 m²', 20, INK); D.t(8, 5.15, 'balcon', 17, GR)
    D.rect(3.6, 17.2, 16.4, 20.6, '#fff', 'none', rx=8, op=.9); D.t(10, 19.2, 'zone constructible', 22, TC, 600); D.t(10, 17.85, '16 × 19 = 304 m²', 21, TC, 600)
    D.cote(0, 26.1, 20, 26.1, '20,00 m', k=20); D.cote(-1.4, 0, -1.4, 25, '25,00 m', k=20)
    for a, b in ((0, 2), (18, 20)): D.cote(a, 15.3, b, 15.3, '2', BX, 20)
    D.cote(10, 23, 10, 25, '2', BX, 20, cote_txt=-1); D.cote(19.0, 0, 19.0, 4, '4', BX, 20); D.cote(15.9, 0, 15.9, y0, '6,00', GR, 19)
    D.t(5.6, -2.1, 'RUE (sud)', 19, GR, 600); D.nord(22.4, 22.8, 1.5)
    return D
def bande():
    """profondeur d'un terrain de 20 m, puis de 25 m"""
    D = Dessin(-1.0, -19.6, 26.6, 15.9, 26.5)
    def rangee(y, prof, seg, titre, ok, note):
        D.t(-.4, y+11.6, titre, 23, INK, 600, 'start'); D.rect(-.4, y-1.1, 26.0, y, '#e4dac8'); D.line(-.4, y, 26.0, y, INK, 2)
        for x in (0, prof): D.line(x, y, x, y+9.6, BX, 2.4, '9 6')
        D.t(0, y+9.9, 'rue', 18, BX, 600, 'start'); D.t(prof, y+9.9, 'limite du fond', 18, BX, 600, 'end')
        for a, b, t, k in seg:
            if k == 'maison':
                D.rect(a, y, b, y+9.0, '#d9cfc0', INK, 2)
                for l in (1, 2): D.line(a, y+3*l, b, y+3*l, INK, 1.4)
                for l in range(3): D.rect(a+1, y+.9+3*l, a+2.8, y+2.4+3*l, '#9db7bf', INK, 1); D.rect(b-2.8, y+.9+3*l, b-1, y+2.4+3*l, '#9db7bf', INK, 1)
            if k == 'bande':
                D.rect(a, y-.95, b, y-.25, '#b9cf9a', EU, 1.6)
                for i in range(3): q = a+(i+.5)*(b-a)/3; D.fl(q, y-.45, q, y-1.35, EU, 2)
            c = {'maison': INK, 'bande': EU}.get(k, GR); D.cote(a, y-2.15, b, y-2.15, t, c, 19, cote_txt=-1)
        D.t(-.4, y-4.25, note, 20, '#2A7262' if ok else '#A2492F', 600, 'start')
    rangee(3.0, 20, [(0, 4, '4', ''), (4, 12.25, '8,25', 'maison'), (12.25, 20, '7,75', '')], 'Terrain de 20 m de profondeur', False, 'Il faut 5 + bande + 3 : plus de 8 m. Ça ne passe pas.')
    rangee(-15.0, 25, [(0, 6, '6', ''), (6, 14.25, '8,25', 'maison'), (14.25, 19.25, '5', ''), (19.25, 22, '2,75', 'bande'), (22, 25, '3', '')], 'Le nôtre : 25 m', True, '5 + 2,75 + 3 = 10,75 m. Ça passe, sans marge.')
    return D
def perso2(D, x, y, c, k=1): D.circ(x, y+.27*k, .13*k, c, 'none'); D.poly([(x-.24*k, y-.22*k), (x-.24*k, y-.02*k), (x-.14*k, y+.1*k), (x+.14*k, y+.1*k), (x+.24*k, y-.02*k), (x+.24*k, y-.22*k)], c, join='round')
def parcours():
    D = Dessin(0, 0, 6.4, 7.9, 100, '#F7F5F0')
    R = [('Propriétaire', 'demande, titre, extrait cadastral', BX), ('Architecte inscrit', 'plans et projet architectural', BX), ('Ingénieur agréé', 'étude de sol, calculs', BX), ('Guichet unique, mairie', 'avis 20 jours, permis 10 jours', '#2F5D8A'), ('Contrôle technique', 'obligatoire dès un étage', '#2F5D8A'), ('Certificat de conformité', 'avant d’habiter', '#3f7f72')]
    D.line(.78, 7.25, .78, .6, CL, 5)
    for i, (a, b, c) in enumerate(R):
        y = 7.2-i*1.28; D.rect(1.5, y-.5, 6.25, y+.5, '#fff', INK, 1.6, rx=14); D.circ(.78, y, .47, c, '#F7F5F0', 5)
        if i < 3: perso2(D, .78, y-.06, '#fff', 1.05)
        elif i == 3: D.rect(.52, y-.25, 1.04, y+.05, '#fff'); D.poly([(.46, y+.07), (1.10, y+.07), (.78, y+.3)], '#fff'); [D.rect(.6+k*.13, y-.2, .66+k*.13, y+.03, c) for k in range(3)]
        elif i == 4: D.circ(.74, y+.05, .15, 'none', '#fff', 5); D.line(.85, y-.06, 1.0, y-.23, '#fff', 6, cap='round')
        else: D.poly([(.57, y-.02), (.72, y-.17), (1.0, y+.17)], 'none', '#fff', 7, None, False, join='round')
        D.t(1.75, y+.08, a, 23, c, 600, 'start'); D.t(1.75, y-.27, b, 19, INK, 400, 'start')
    return D
FIG = {'ep02-zone-constructible': (zone, '', 'Le terrain, les reculs, la zone constructible et la maison', '', None), 'ep02-bande-infiltration': (bande, '', 'Coupe de deux terrains : la bande d’infiltration ne tient pas dans 20 m de profondeur', '', None), 'ep02-parcours-du-permis': (parcours, '', 'Le parcours du permis, du propriétaire au certificat de conformité', '', None)}
TR = {'la maison': 'the house', '15,45 × 8,25 = 127,5 m²': '15.45 × 8.25 = 127.5 m²', 'balcon': 'balcony', 'zone constructible': 'buildable area', '16 × 19 = 304 m²': '16 × 19 = 304 m²', 'rue': 'street', 'limite du fond': 'rear boundary',
 'Terrain de 20 m de profondeur': 'A plot 20 m deep', 'Il faut 5 + bande + 3 : plus de 8 m. Ça ne passe pas.': 'We need 5 + strip + 3: more than 8 m. It does not fit.', 'Le nôtre : 25 m': 'Ours: 25 m deep', '5 + 2,75 + 3 = 10,75 m. Ça passe, sans marge.': '5 + 2.75 + 3 = 10.75 m. It fits, with no margin.',
 'Propriétaire': 'Owner', 'demande, titre, extrait cadastral': 'application, title, cadastral extract', 'Architecte inscrit': 'Registered architect', 'plans et projet architectural': 'drawings and architectural design', 'Ingénieur agréé': 'Approved engineer', 'étude de sol, calculs': 'soil investigation, calculations',
 'Guichet unique, mairie': 'One-stop desk, town hall', 'avis 20 jours, permis 10 jours': 'opinion 20 days, permit 10 days', 'Contrôle technique': 'Technical inspection', 'obligatoire dès un étage': 'compulsory from one upper floor', 'Certificat de conformité': 'Certificate of conformity', 'avant d’habiter': 'before moving in',
 'Le terrain, les reculs, la zone constructible et la maison': 'The plot, the setbacks, the buildable area and the house', 'Coupe de deux terrains : la bande d’infiltration ne tient pas dans 20 m de profondeur': 'Section of two plots: the soakaway strip does not fit in a depth of 20 m', 'Le parcours du permis, du propriétaire au certificat de conformité': 'The path of the permit, from the owner to the certificate of conformity'}
if __name__ == '__main__': plans.sortir(FIG, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'figures'), tr=TR, pdf=False)
