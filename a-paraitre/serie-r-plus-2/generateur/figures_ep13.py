# -*- coding: utf-8 -*-
"""Dessins de l'épisode 13 : bilan de froid, circulation de l'air, place du climatiseur et du lit, hauteurs de la chambre."""
import os, json, plans
from dessin import *
import maison as m
R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resultats_lots.json')))['clim']
H = m.H
mil = lambda v: f'{v:,.0f}'.replace(',', ' ')
def nettoie(D):
    D.o = [o for o in D.o if not any(t in o for t in ('Réfr.', 'Fridge', 'monte', 'descend', '>up<', '>down<'))]; return D
def W(v): return mil(round(v/10)*10)+' W'
def bilan():
    D = Dessin(0, .45, 8.2, 8.55, 100); p = R['sejour']['postes']; k = 3.9/R['sejour_toit_nu']['postes']['Toit']; x0 = 3.0
    L_ = [('air neuf et humidité', p['Air neuf'], EAU), ('cuisson, appareils', p['Appareils'], CL), ('6 personnes', p['Personnes'], CL), ('soleil par les baies', p['Soleil par les vitrages'], ELEC), ('chaleur des vitres', p['Chaleur par les vitrages'], ELEC), ('éclairage', p['Éclairage'], CL), ('murs de façade', p['Murs de façade'], CL)]
    D.t(.1, 8.15, 'Séjour et cuisine, étage courant', 24, INK, 600, 'start'); y = 7.5
    for t, v, c in L_:
        D.rect(x0, y-.19, x0+v*k, y+.19, c, rx=3); D.t(x0-.15, y-.07, t, 20, INK, 400, 'end'); D.t(x0+v*k+.12, y-.07, W(v), 20, INK, 600, 'start'); y -= .56
    D.line(x0, 7.8, x0, y+.27, INK, 1.6); y -= .12
    D.rect(.1, y-.36, 8.1, y+.3, '#eef3f7', rx=8); D.t(.3, y-.1, 'total avec 10 % de marge', 21, INK, 600, 'start'); D.t(7.9, y-.11, '5,9 kW', 26, EAU, 600, 'end')
    y -= 1.0; D.t(.1, y, 'Sous le toit, il faut ajouter', 24, INK, 600, 'start'); y -= .6
    for t, v, c, z in (('toit nu', R['sejour_toit_nu']['postes']['Toit'], TC, '8,2 kW'), ('toit isolé', R['sejour_toit_isole']['postes']['Toit'], VERT, '6,3 kW')):
        D.rect(x0, y-.19, x0+v*k, y+.19, c, rx=3); D.t(x0-.15, y-.07, t, 20, INK, 400, 'end'); D.t(x0+v*k+.12, y-.07, W(v), 20, INK, 600, 'start'); D.t(1.05, y-.08, z, 23, c if c != VERT else '#4f6b2f', 600, 'middle'); y -= .6
    D.line(x0, y+1.52, x0, y+.3, INK, 1.6); D.t(.1, y-.05, 'à gauche, le nouveau total', 18, GR, 400, 'start'); return D
def fleche(D, P, c, w=13, op=.75, dash=None):
    """flux d'air : bande douce, lissée, avec une pointe"""
    i0 = len(D.o); D.poly(P, 'none', c, w, dash, False, join='round'); (a, b), (x, y) = P[-2], P[-1]; import math
    g = math.atan2(y-b, x-a); D._pointe(a, b, x+.42*math.cos(g), y+.42*math.sin(g), c, w, w*1.9); D.o[i0:] = [f'<g opacity="{op}">']+D.o[i0:]+['</g>']
def courbe(P0, P1, P2, P3, n_=24):
    o = []
    for i in range(n_+1):
        t = i/n_; u = 1-t; o.append(tuple(u**3*a+3*u*u*t*b+3*u*t*t*c+t**3*d for a, b, c, d in zip(P0, P1, P2, P3)))
    return o
def flux():
    D = nettoie(plans.fond(1, (-.6, -3.0, 15.9, 11.3), 54, pieces=False, meub=.35)); z = '#3f9a8c'
    fleche(D, courbe((5.7, -1.1), (5.7, 1.5), (5.5, 4), (5.5, 8.6)), AIR); fleche(D, courbe((9.4, -1.1), (9.4, 2.6), (6.3, 3.2), (6.2, 8.6)), AIR)
    fleche(D, courbe((10.35, 3.2), (10.3, 5), (9.7, 6), (9.6, 8.6)), AIR, 8, .75, '14 9')
    fleche(D, courbe((1.6, -1.1), (1.6, 1.2), (1.6, 1.4), (1.6, 1.75)), AIR, 8); fleche(D, courbe((2.3, 1.75), (2.3, 1.2), (2.3, 0), (2.3, -1.0)), AIR, 8)
    for (x0, y0, x1, y1), q in (((1.7, 7.5, 1.7, 9.0), '30'), ((7.22, 5.8, 7.22, 9.0), '105'), ((13.7, 7.3, 13.7, 9.0), '15')):
        D.fl(x0, y0, x1, y1, TC, 6, '9 5', 20); D.circ(x1, 9.75, 27, '#fff', TC, 3, True); D.t(x1, 9.62, q, 21, TC, 600)
    T = lambda x, y, t, k=19, c=INK, an='middle': D.t(x, y, t, k, c, 600, an, halo=True)
    T(1.95, 6.15, 'Salle de bains', 18); T(4.68, 7.2, 'Cuisine'); T(8.62, 7.25, 'Chambre 1', 18); T(1.95, 2.75, 'Chambre 2'); T(7.3, 2.75, 'Séjour'); T(14.15, 6.35, 'Salle d’eau', 16)
    T(7.6, 10.75, 'air extrait, en m³ par heure', 20, TC); T(6.0, -2.25, 'le vent entre au sud et ressort au nord', 21, AIR)
    T(-.1, -2.85, '', 10); return D
def chambre():
    e = 150; D = nettoie(plans.fond(1, (7.2, 3.55, 12.35, 9.35), e, pieces=False, meub=0)); D.o = [o for o in D.o if not o.startswith('<text')]
    # jet d'air
    D.poly([(9.98, 7.6), (10.82, 7.6), (11.2, 4.7), (9.85, 4.7)], '#cfe2ee'); [D.fl(x, 7.45, x2, 5.0, AIR, 4, None, 18) for x, x2 in ((10.15, 10.08), (10.4, 10.5), (10.65, 10.95))]
    D.o.append('<g>'); plans.meubles(D, 1, GR, ('lit',)); D.o.append('</g>')
    D.circ(8.9, 6.0, .65, 'none', BOIS, 2.6, dash='9 6'); D.circ(8.9, 6.0, .07, BOIS, BOIS)
    for a in (20, 110, 200, 290):
        import math; c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a)); D.line(8.9, 6.0, 8.9+.62*c, 6.0+.62*s_, BOIS, 9, cap='round')
    D.rect(10.0, 7.66, 10.8, 7.875, '#fff', INK, 2.6, rx=4); D.t(10.4, 7.71, 'clim', 19, INK, 600)
    # mauvaise place
    D.rect(11.11, 6.55, 11.325, 7.35, '#f4dedb', ACI, 2.4, rx=4); D.line(11.0, 6.45, 11.43, 7.45, ACI, 5, cap='round'); D.line(11.0, 7.45, 11.43, 6.45, ACI, 5, cap='round')
    D.poly([(10.9, 8.0), (10.9, 8.55)], 'none', EAU, 5, '8 6', False); D._pointe(10.9, 8.0, 10.9, 8.75, EAU, 5, 18); D.t(10.75, 9.02, 'eau vers un siphon', 21, EAU, 600)
    D.t(8.55, 8.35, 'fenêtre au nord', 20, GR, 600, 'start') if 0 else None; D.t(8.45, 9.02, 'fenêtre nord', 20, GR, 600)
    D.t(8.9, 4.95, 'ventilateur', 21, BOIS, 600); D.t(8.65, 7.25, 'Chambre 1', 23, INK, 600); D.t(10.5, 4.35, 'le jet passe au pied du lit', 19, AIR, 600, halo=True); D.t(11.9, 7.9, 'à éviter', 19, ACI, 600, halo=True); D.fl(11.85, 7.8, 11.5, 7.4, ACI, 2)
    return D
def hauteurs():
    """chambre 1 vue vers la fenêtre nord"""
    D = Dessin(7.3, -.3, 11.7, 3.4, 150); a, b = 7.65, 11.325; D.rect(a, -.2, b, 0, '#d9d2c4'); D.rect(a, 0, b, 2.81, '#fbfaf7'); D.rect(a-.12, 2.81, b+.12, 3.06, MUR); D.rect(a-.1, 0, a, 2.81, '#8d979e'); D.rect(b, 0, b+.15, 2.81, '#8d979e'); D.line(a, 0, b, 0, INK, 2.4)
    D.rect(8.7, .95, 10.5, 2.40, '#dfeaee', INK, 2.4); D.line(9.6, .95, 9.6, 2.40, INK, 2.4)
    D.rect(a, 0, a+.08, 1.0, BOIS); D.rect(a+.08, .15, 9.65, .5, '#efe9df', GR, 1.6, rx=6); D.rect(a+.15, .5, a+.6, .62, '#fff', GR, 1.4, rx=6)
    D.rect(10.0, 2.45, 10.8, 2.75, '#fff', INK, 2.4, rx=6); D.line(10.08, 2.51, 10.72, 2.51, GR, 2); D.t(10.4, 2.57, 'clim', 19, INK, 600)
    D.line(8.95, 2.81, 8.95, 2.66, INK, 6); D.rect(8.83, 2.63, 9.07, 2.70, '#fff', INK, 2, rx=4); D.line(8.3, 2.645, 9.6, 2.645, BOIS, 7, cap='round')
    D.cote(11.1, 0, 11.1, 2.81, '2,81 m', INK, 23, w=1.8); D.cote(8.28, .66, 8.28, .67, '', INK) if 0 else None
    D.cote(8.95, 0, 8.95, 2.60, '', TC, 21, w=2); D.et(9.15, 1.45, 'pales à 2,60 m au moins', 21, TC, an='middle')
    D.t(9.5, 3.22, 'plafond', 20, GR, 600); D.t(8.65, .25, 'lit', 20, INK, 600, halo=True) if 0 else None
    D.cote(10.9, 2.40, 10.9, 2.81, '', INK, 20, w=1.8) if 0 else None; D.t(12.3, 2.15, '41 cm', 20, INK, 600, 'end') if 0 else None
    return D
FIG = {'ep13-bilan': (bilan, '', 'Bilan de froid du séjour et de la cuisine, poste par poste', '', None), 'ep13-flux': (flux, '', 'Plan d’un logement avec le vent qui traverse et l’air extrait', '', None),
       'ep13-chambre': (chambre, '', 'Plan de la chambre 1 : lit, climatiseur, jet d’air et ventilateur', '', None), 'ep13-hauteurs': (hauteurs, '', 'Coupe de la chambre 1 : climatiseur au-dessus de la fenêtre et ventilateur', '', None)}
TR = {'1 860 W': '1,860 W', '2 120 W': '2,120 W', 'Séjour': 'Living room', 'Séjour et cuisine, étage courant': 'Living room and kitchen, typical floor', 'air neuf et humidité': 'fresh air, moisture', 'cuisson, appareils': 'cooking, appliances', '6 personnes': '6 people', 'soleil par les baies': 'sun through glass', 'chaleur des vitres': 'heat through glass', 'éclairage': 'lighting', 'murs de façade': 'outside walls',
 'total avec 10 % de marge': 'total with a 10% margin', 'Sous le toit, il faut ajouter': 'Under the roof, add', 'toit nu': 'bare roof', 'toit isolé': 'insulated', 'à gauche, le nouveau total': 'on the left, the new total', 'air extrait, en m³ par heure': 'air extracted, in m³ per hour', 'le vent entre au sud et ressort au nord': 'the wind enters in the south and leaves in the north',
 'clim': 'AC', 'eau vers un siphon': 'water to a trap', 'fenêtre nord': 'north window', 'ventilateur': 'ceiling fan', 'le jet passe au pied du lit': 'jet at the foot of the bed', 'à éviter': 'avoid', 'pales à 2,60 m au moins': 'blades at 2.60 m or more', 'plafond': 'ceiling',
 'Bilan de froid du séjour et de la cuisine, poste par poste': 'Cooling load of the living room and kitchen, item by item', 'Plan d’un logement avec le vent qui traverse et l’air extrait': 'Plan of a flat with the through breeze and the extracted air', 'Plan de la chambre 1 : lit, climatiseur, jet d’air et ventilateur': 'Plan of bedroom 1: bed, air conditioner, air jet and fan', 'Coupe de la chambre 1 : climatiseur au-dessus de la fenêtre et ventilateur': 'Section of bedroom 1: air conditioner above the window, and fan'}
if __name__ == '__main__': plans.sortir(FIG, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'figures'), tr=TR, pdf=False)
