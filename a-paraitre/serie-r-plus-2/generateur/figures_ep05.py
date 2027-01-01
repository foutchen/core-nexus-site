# -*- coding: utf-8 -*-
"""Dessins de l'épisode 5 : cuisine, séjour et repas, chambre 2 et buanderie, salle d'eau d'aujourd'hui et variante accessible."""
import os, math, plans
from dessin import *
import maison as m
OKC = '#2f7466'; KO = ACI
def cot(D, x0, y0, x1, y1, txt, c=OKC, k=20, w=2.6, dx=0, dy=0, pos=.5):
    """cote avec étiquette blanche posée sur la ligne"""
    D.line(x0, y0, x1, y1, c, w); d = 6/D.e
    for x, y in ((x0, y0), (x1, y1)): D.line(x-d, y-d, x+d, y+d, c, w)
    D.et(x0+(x1-x0)*pos+dx, y0+(y1-y0)*pos-.36*k/D.e+dy, txt, k, c, 600, '#fff', pad=5)
def cuisine():
    D = plans.fond(1, (3.55, 2.95, 8.0, 8.35), 148, pieces=False, meub=1); C = m.CUISINE; f, c, e = C['frigo'], C['feu'], C['evier']
    a, b, d = (6.9, f[1]), (6.95, c[1]), (6.95, e[1])
    for p in (f, c, e): D.circ(*p, .085, TC, '#fff', 2.5)
    D.poly([f, (f[0]-.02, c[1]), e], 'none', TC, 4, '11 7', False)
    D.t(7.49, 5.02, '1,38', 20, TC, 600, rot=-90); D.t(7.49, 6.46, '1,38', 20, TC, 600, rot=-90)
    D.line(7.72, f[1], 7.72, e[1], TC, 3); [D.line(7.66, y, 7.78, y, TC, 3) for y in (f[1], e[1])]; D.et(7.74, 5.9, '2,76', 21, TC)
    cot(D, 5.8, 5.68, 6.95, 5.68, '1,15', k=23, pos=.5)
    cot(D, 3.85, 5.95, 5.1, 5.95, '1,25', k=23); cot(D, 5.45, 6.8, 5.45, 7.875, '1,08', k=23)
    cot(D, 6.80, 6.06, 6.80, 6.90, '0,84', KO, 22)
    D.t(6.85, 7.5, 'évier', 20, INK, 600, 'end', halo=True); 
    D.t(6.82, 4.33, 'réfrigérateur', 20, INK, 600, 'end', halo=True); D.t(5.45, 5.2, 'îlot', 20, INK, 600)
    D.t(5.15, 3.3, 'vers le séjour', 20, GR, 600, halo=True); D.fl(6.3, 3.37, 6.3, 3.0, GR, 3)
    return D
def sejour():
    D = plans.fond(1, (3.55, -1.5, 11.75, 4.3), 100, pieces=False, meub=1)
    cot(D, 5.315, .125, 5.315, 1.05, '0,93', k=20, pos=.36)
    cot(D, 3.85, 1.5, 4.7, 1.5, '0,85', k=20); cot(D, 6.55, 1.5, 7.4, 1.5, '0,85', k=20)
    cot(D, 5.62, 2.35, 5.62, 3.925, '1,58', k=22); cot(D, 8.3, .6, 8.7, .6, '0,40', k=20, dy=-.27); cot(D, 8.3, 1.9, 10.95, 1.9, '2,65', k=22)
    D.fl(11.0, 3.1, 9.9, 3.1, GR, 3); D.fl(9.6, 3.1, 6.6, 3.1, GR, 3, '10 7') ; D.t(8.1, 3.3, 'passage principal', 20, GR, 600, halo=True)
    D.t(5.62, 1.43, 'table de 6', 20, INK, 600); D.t(7.95, 2.42, 'canapé', 19, INK, 600, halo=True); D.t(11.12, .95, 'télévision', 18, INK, 600, rot=-90)
    D.t(5.7, -.82, 'Balcon', 20, GR, 600)
    return D
def chambre2():
    D = plans.fond(1, (-.3, -.3, 4.1, 5.5), 148, pieces=False, meub=1)
    cot(D, 1.1, .125, 1.1, .95, '0,83', k=22); cot(D, 1.5, 2.55, 1.5, 3.325, '0,78', k=22); cot(D, 2.125, 1.75, 3.75, 1.75, '1,63', k=23)
    cot(D, .425, 4.72, .425, 5.25, '0,53', KO, 22, dx=.0)
    D.t(1.25, 1.62, 'lit de 1,60', 20, INK, 600, halo=True); D.t(1.15, 3.55, 'placard', 20, INK, 600, halo=True); D.t(3.15, .5, 'Chambre 2', 21, INK, 600, halo=True)
    D.t(1.55, 4.95, 'Buanderie', 21, INK, 600, halo=True)
    return D
def _sde(D, ox, l_=1, variante=False):
    """salle d'eau ; variante accessible : douche de plain-pied, lavabo suspendu, WC contre le mur sud, porte coulissante"""
    X = lambda x: x+ox; x0, y0, x1, y1 = 13.05, 5.35, 15.075, 7.875; M = '#8d979e'
    D.rect(X(x0), y0, X(x1), y1, '#fff')
    D.rect(X(12.75), 5.25, X(15.325), 5.35, M); D.rect(X(15.075), 5.25, X(15.325), 8.125, MUR); D.rect(X(12.75), 7.875, X(13.3), 8.125, MUR); D.rect(X(14.1), 7.875, X(15.325), 8.125, MUR)
    D.rect(X(13.3), 7.875, X(14.1), 8.125, '#fff', INK, 1.4); D.line(X(13.3), 8.0, X(14.1), 8.0, INK, 1.6)
    a, b = (5.6, 6.5) if not variante else (5.45, 6.35)
    D.rect(X(12.95), 5.35, X(13.05), a, M); D.rect(X(12.95), b, X(13.05), 7.875, M)
    Q = lambda a_, b_, c, d, f='#fff', rx=0: D.rect(X(a_), b_, X(c), d, f, GR, 1.4, rx=rx)
    if not variante:
        Q(14.1, 6.9, 15.075, 7.875, '#eaf3f6'); D.line(X(14.1), 6.9, X(15.075), 7.875, GR, 1); D.line(X(14.1), 7.875, X(15.075), 6.9, GR, 1)
        Q(13.05, 7.0, 13.5, 7.85); D.ell(X(13.275), 7.425, .16, .3, '#eaf3f6'); Q(14.895, 5.6, 15.075, 6.0); D.ell(X(14.66), 5.8, .235, .18)
        D.line(X(13), 5.6, X(13.9), 5.6, INK, 3); D.arc(X(13), 5.6, .9, 0, 90, GR, 1.4)
    else:
        D.rect(X(13.95), 6.85, X(15.075), 7.875, '#eaf3f6', EAU, 2, '8 6'); D.circ(X(14.51), 7.36, .06, '#fff', EAU, 2)
        Q(13.1, 7.43, 13.7, 7.875, '#fff', 5); D.ell(X(13.4), 7.65, .2, .15, '#eaf3f6'); Q(14.4, 5.35, 14.8, 5.53); D.ell(X(14.6), 5.77, .18, .24)
        D.rect(X(12.87), 6.35, X(12.93), 7.25, INK); D.line(X(12.9), 5.45, X(12.9), 6.35, INK, 1.6, '5 4'); D.fl(X(12.8), 6.1, X(12.8), 6.6, GR, 2)
        D.circ(X(13.87), 6.66, .76, '#2f7466', 'none', op=.14); D.circ(X(13.87), 6.66, .76, 'none', OKC, 3, dash='10 6')
        for P in ([(15.02, 5.55), (15.02, 6.25)], [(15.02, 6.95), (15.02, 7.55)], [(14.15, 7.82), (14.85, 7.82)]): D.line(X(P[0][0]), P[0][1], X(P[1][0]), P[1][1], TC, 8, cap='round')
    return X
def sde_pmr():
    e = 138; D = Dessin(-.12, 4.35, 5.65, 8.95, e)
    X = _sde(D, -12.72); cot(D, X(13.5), 7.3, X(14.1), 7.3, '0,60', KO, 21, dy=-.27); D.fl(X(13.12), 5.8, X(14.3), 5.8, KO, 3.4, '9 6')
    D.t(X(14.0), 5.0, 'la porte regarde le WC', 20, KO, 600); D.t(X(14.0), 8.55, 'Aujourd’hui', 25, INK, 600); D.t(X(14.6), 6.6, 'douche', 19, EAU, 600, halo=True)
    Y = _sde(D, -9.82, variante=True); D.t(Y(14.0), 8.55, 'Variante accessible', 25, OKC, 600)
    D.et(Y(13.87), 6.55, 'Ø 1,52', 23, OKC);  D.t(Y(14.56), 7.58, 'plain-pied', 19, EAU, 600, halo=True)
    D.line(Y(13.05), 5.07, Y(13.45), 5.07, TC, 8, cap='round'); D.t(Y(13.6), 5.0, 'barres d’appui', 20, TC, 600, 'start')
    D.t(X(14.0), 4.55, 'porte battante', 19, GR) ; D.t(Y(14.0), 4.55, 'porte coulissante', 19, GR)
    return D
FIG = {'ep05-cuisine': (cuisine, '', 'Plan de la cuisine : triangle réfrigérateur, feu, évier de 1,38, 1,38 et 2,76 m, allée de 1,15 m et passages autour de l’îlot', '', None),
       'ep05-sejour': (sejour, '', 'Plan du séjour et du repas avec les passages autour de la table et du canapé', '', None),
       'ep05-chambre2': (chambre2, '', 'Plan de la chambre 2 et de la buanderie avec les passages autour du lit et devant la machine', '', None),
       'ep05-salle-eau': (sde_pmr, '', 'Salle d’eau d’aujourd’hui et variante accessible avec cercle de rotation de 1,52 m, douche de plain-pied et barres d’appui', '', None)}
TR = {'évier': 'sink', 'îlot': 'island', 'réfrigérateur': 'fridge', 'vers le séjour': 'to the living room', 'passage principal': 'main route', 'table de 6': 'table for 6', 'canapé': 'sofa', 'télévision': 'television', 'Balcon': 'Balcony', 'lit de 1,60': '1.60 bed', 'placard': 'wardrobe',
      'la porte regarde le WC': 'the door faces the WC', 'Aujourd’hui': 'Today', 'douche': 'shower', 'Variante accessible': 'Accessible version', 'plain-pied': 'level floor', 'barres d’appui': 'grab rails', 'porte battante': 'hinged door', 'porte coulissante': 'sliding door',
      FIG['ep05-cuisine'][2]: 'Kitchen plan: fridge, hob and sink triangle of 1.38, 1.38 and 2.76 m, 1.15 m aisle and clearances around the island', FIG['ep05-sejour'][2]: 'Plan of the living and dining area with the clearances around the table and sofa',
      FIG['ep05-chambre2'][2]: 'Plan of bedroom 2 and the laundry with the clearances around the bed and in front of the machine', FIG['ep05-salle-eau'][2]: 'Shower room today and accessible version with a 1.52 m turning circle, level shower and grab rails'}
if __name__ == '__main__': plans.sortir(FIG, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'figures'), tr=TR, pdf=False)
