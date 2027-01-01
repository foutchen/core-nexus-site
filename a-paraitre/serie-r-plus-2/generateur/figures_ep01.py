# -*- coding: utf-8 -*-
"""Dessins de l'épisode 1 : le terrain et ce qu'on y relève ; mesuré, calculé, supposé ; les trois vérifications."""
import os, math, plans
from dessin import *
import maison as m
BX = '#8B3A4E'                       # couleur du pôle Architecture
I = lambda x, y, z=0: ((x-y)*.866, (x+y)*.5+z)   # vue en perspective, depuis le sud-ouest
def boite(D, x0, y0, x1, y1, h, toit='#e9e2d5', ouest='#d6ccba', sud='#c6bba6', c=GR, w=1, z=0):
    D.poly([I(x0, y0, z), I(x0, y1, z), I(x0, y1, z+h), I(x0, y0, z+h)], ouest, c, w, join='round')
    D.poly([I(x0, y0, z), I(x1, y0, z), I(x1, y0, z+h), I(x0, y0, z+h)], sud, c, w, join='round')
    D.poly([I(x0, y0, z+h), I(x1, y0, z+h), I(x1, y1, z+h), I(x0, y1, z+h)], toit, c, w, join='round')
def sol_iso(D, P, f, c='none', w=1, dash=None): D.poly([I(*p) for p in P], f, c, w, dash, join='round')
def arbre_iso(D, x, y, r=1.7, h=3.2):
    a = I(x, y); D.ell(a[0]+.5, a[1]-.1, r*.9, r*.38, '#d7dcc6', 'none'); D.line(*a, a[0], a[1]+h, '#8a6a45', 4); D.circ(a[0], a[1]+h+r*.5, r, '#cfdcba', VERT, 1.2); D.circ(a[0]-r*.25, a[1]+h+r*.75, r*.55, '#dfe8d0', 'none')
def pastille(D, x, y, k, c=BX, r=14):
    D.circ(x, y, r+2.5, '#fff', 'none', 0, True); D.circ(x, y, r, c, 'none', 0, True); D.t(x, y-6/D.e, str(k), 17, '#fff', 600)
def terrain():
    D = Dessin(-28.6, -25.4, 31.2, 38.4, 12.2); X0, X1, Y0, Y1 = -1.5, 27.5, -7.5, 30.5
    # bloc de terrain : couches du sol et nappe
    for z0, z1, f, g in ((0, -2.2, '#dcc9a4', '#cfba92'), (-2.2, -5.0, '#c9ad80', '#bb9e70')):
        D.poly([I(X0, Y0, z0), I(X0, Y1, z0), I(X0, Y1, z1), I(X0, Y0, z1)], f); D.poly([I(X0, Y0, z0), I(X1, Y0, z0), I(X1, Y0, z1), I(X0, Y0, z1)], g)
    D.poly([I(X0, Y1, -3.9), I(X0, Y0, -3.9), I(X1, Y0, -3.9)], 'none', EAU, 3, '9 6', False)
    sol_iso(D, [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], '#e7ead9', GR, 1)
    sol_iso(D, [(X0, Y0), (X1, Y0), (X1, -1.6), (X0, -1.6)], '#d6dadd', GR, .8); sol_iso(D, [(X0, -1.6), (X1, -1.6), (X1, -.1), (X0, -.1)], '#eceae5', GR, .6)
    a, b = I(X0, -4.6), I(X1, -4.6); D.line(*a, *b, '#fff', 3, '16 12')
    sol_iso(D, [(0, 0), (20, 0), (20, 25), (0, 25)], '#f4f5ec', BX, 3.2)
    boite(D, 4, 27, 15, 30, 3.2); boite(D, 22.3, 8, 27, 17, 3.4)
    for x, y in ((3, 21.3), (18, 15.5)): arbre_iso(D, x, y)
    # emplacement possible de la maison
    x0, y0 = m.T['ox']-.125, m.T['oy']-.125; sol_iso(D, [(x0, y0), (x0+15.45, y0), (x0+15.45, y0+8.25), (x0, y0+8.25)], '#e6dccb', INK, 1.8, '8 6')
    D.t(*I(10, 9.4, 0), 'maison ?', 17, GR, 600)
    for x, y in ((0, 0), (20, 0), (20, 25), (0, 25)): p = I(x, y); D.line(*p, p[0], p[1]+1.5, BX, 5); D.circ(p[0], p[1]+1.5, 4, '#fff', BX, 2, True)
    # eau de pluie
    for x in (5.5, 11.5): D.fl(*I(x, 20.3), *I(x, 15.8), EAU, 3.2)
    # réseaux : poteau électrique, conduite d'eau
    for x in (3.5, 24): p = I(x, -1); D.line(*p, p[0], p[1]+7, '#6b5137', 4); D.line(p[0]-1, p[1]+6.3, p[0]+1, p[1]+6.3, '#6b5137', 3)
    p, q = I(3.5, -1), I(24, -1); D.poly([(p[0]+(q[0]-p[0])*i/16, p[1]+6.4+(q[1]-p[1])*i/16-1.1*math.sin(math.pi*i/16)) for i in range(17)], 'none', ELEC, 2, None, False)
    D.line(*I(X0, -2.5), *I(X1, -2.5), EAU, 2.6, '2 5')
    # soleil et nord
    S = lambda g: (-1.7+19*math.cos(math.radians(g)), 11+11*math.cos(math.radians(g))+21*math.sin(math.radians(g)))   # course du soleil, d'est en ouest
    D.poly([S(8+i*5) for i in range(26)], 'none', '#c99a2e', 2, '7 7', False); sx, sy = S(47); D.circ(sx, sy, 3.9, '#fff', 'none'); D.circ(sx, sy, 2.0, '#f1cf73', '#c99a2e', 1.6)
    for i in range(12): g = math.radians(i*30); D.line(sx+2.5*math.cos(g), sy+2.5*math.sin(g), sx+3.4*math.cos(g), sy+3.4*math.sin(g), '#c99a2e', 2.2)
    a, b = (-22.5, 21.0), (-25.5, 22.73); D.fl(a[0]+2.6, a[1]-1.5, b[0]+.3, b[1]-.17, INK, 3.4); D.t(-26.2, 23.0, 'N', 20, INK, 600)
    # vent : arrive du sud-sud-ouest
    for dx in (0, 3.6, 7.2): D.fl(20+dx, -9.0+dx*.577, 16.9+dx, -4.7+dx*.577, AIR, 3.8)
    N = [(1, *I(20, 0, 3.6)), (2, sx+5.0, sy-1.2), (3, *I(14, -4.6)), (4, *I(24.5, 12.5, 3.6)), (5, *I(8.5, 18.3)), (6, *I(12, Y0, -1.6)), (7, I(3.5, -1)[0]-2.9, I(3.5, -1)[1]+4.3), (8, 27.2, -7.6)]
    for k, x, y in N: pastille(D, x, y, k)
    L_ = ['limites et bornes', 'nord et soleil', 'rue, accès, niveau', 'voisins, arbres, vues', 'pente, chemin de la pluie', 'sol et nappe d’eau', 'eau, électricité, égout', 'vent dominant']
    for i, t in enumerate(L_): x, y = (-26.9 if i < 4 else .8), -13.4-(i % 4)*3.0; pastille(D, x, y, i+1); D.t(x+1.9, y-.5, t, 21, INK, 400, 'start')
    return D
def cadre(D, x0, y0, x1, y1, c): D.rect(x0, y0, x1, y1, '#fff', INK, 1.6, rx=16); D.rect(x0, y0+.18, x0+.1, y1-.18, c, 'none', rx=3)
def mcs():
    """fiche : mesuré, calculé, supposé"""
    D = Dessin(0, 0, 6.4, 6.05, 100, '#F7F5F0')
    R = [('MESURÉ', 'relevé sur place, avec un outil', ['largeur entre les bornes', 'niveau de la rue', 'pente du terrain'], '#3f7f72'),
         ('CALCULÉ', 'tiré d’une mesure, calcul écrit', ['emprise : 15,45 × 8,25 = 127,5 m²', 'recul restant : 2,28 m', 'eau : 12 × 150 × 3 = 5 400 L'], '#2F5D8A'),
         ('SUPPOSÉ', 'choisi faute de mieux, à confirmer', ['4 personnes par logement', 'coupures d’eau de 3 jours', 'sol qui porte 0,20 MPa'], '#9a6a12')]
    for i, (t, s, Z, c) in enumerate(R):
        y1 = 5.93-i*2.0; y0 = y1-1.88; cadre(D, .1, y0, 6.3, y1, c); X, Y = .92, (y0+y1)/2; D.circ(X, Y, .56, c, 'none')
        if i == 0:      # mètre ruban
            D.rect(X-.33, Y-.22, X+.13, Y+.24, '#fff', rx=8); D.circ(X-.1, Y+.01, .11, c, 'none'); D.rect(X-.1, Y-.22, X+.42, Y-.08, '#fff')
            for k in range(5): D.line(X+.02+k*.085, Y-.22, X+.02+k*.085, Y-(.16 if k % 2 else .12), c, 1.8)
        elif i == 1:    # calculatrice
            D.rect(X-.25, Y-.34, X+.25, Y+.34, '#fff', rx=6); D.rect(X-.18, Y+.1, X+.18, Y+.26, c)
            for a in range(3):
                for b in range(3): D.rect(X-.18+a*.135, Y-.27+b*.115, X-.09+a*.135, Y-.2+b*.115, c)
        else: D.t(X, Y-.24, '?', 68, '#fff', 600)
        D.t(1.75, y1-.43, t, 25, c, 600, 'start'); D.t(1.75, y1-.72, s, 18, GR, 400, 'start')
        for k, z in enumerate(Z): D.circ(1.82, y1-1.01-k*.3, 3.5, c, 'none', 0, True); D.t(1.98, y1-1.07-k*.3, z, 19, INK, 400, 'start')
    return D
def verifs():
    """les trois contrôles du premier jour"""
    D = Dessin(0, 0, 6.4, 7.35, 100, '#F7F5F0'); T_ = ['L’échelle du plan', 'La vraie limite', 'Le niveau de la rue']
    for i, t in enumerate(T_):
        y1 = 7.23-i*2.42; cadre(D, .1, y1-2.3, 6.3, y1, BX); pastille(D, .5, y1-.38, i+1); D.t(.78, y1-.45, t, 22, INK, 600, 'start')
    # 1. échelle
    y = 5.1; D.rect(.55, y+.12, 2.75, y+1.32, '#fdfcf8', GR, 1.2); D.rect(.95, y+.4, 2.35, y+1.02, '#e6dccb', INK, 1.6); D.cote(.95, y+.26, 2.35, y+.26, '', BX); D.t(1.65, y+.6, '20,00 m', 20, BX, 600)
    D.t(3.0, y+1.02, 'écrit sur le plan : 20,00 m', 19, INK, 400, 'start'); D.t(3.0, y+.7, 'lu au ruban : 19,60 m', 19, INK, 400, 'start'); D.t(3.0, y+.32, '19,60 / 20,00 = 0,98', 20, BX, 600, 'start')
    # 2. limite
    y = 2.62; D.rect(.4, y+.1, 6.0, y+.32, '#e4dac8'); D.line(.4, y+.32, 6.0, y+.32, INK, 2)
    D.rect(1.55, y+.32, 1.75, y+1.25, '#b9b2a6', INK, 1.2)
    for k in range(3): D.line(1.55, y+.55+k*.22, 1.75, y+.55+k*.22, GR, .8)
    D.t(1.45, y+1.02, 'vieux mur', 18, GR, 400, 'end'); D.line(2.75, y+.15, 2.75, y+1.3, BX, 2.4, '9 6'); D.rect(2.67, y+.2, 2.83, y+.52, BX, 'none', rx=2); D.cote(1.75, y+.82, 2.75, y+.82, '', GR); D.t(2.25, y+.9, '?', 21, BX, 600)
    D.t(3.0, y+1.02, 'la borne fait foi,', 19, INK, 400, 'start'); D.t(3.0, y+.72, 'pas le mur du voisin', 19, INK, 400, 'start')
    # 3. niveau de la rue
    y = .22; D.poly([(.4, y+.08), (6.0, y+.08), (6.0, y+.42), (3.05, y+.42), (2.55, y+.72), (1.95, y+.72), (1.7, y+.64), (.4, y+.64)], '#e4dac8'); D.poly([(.4, y+.64), (1.7, y+.64), (1.95, y+.72), (2.55, y+.72), (3.05, y+.42), (6.0, y+.42)], 'none', INK, 2, None, False)
    D.rect(.4, y+.64, 1.7, y+.72, '#8f989e'); D.t(1.05, y+.84, 'rue', 19, INK, 600); D.line(.4, y+.72, 4.15, y+.72, BX, 1.8, '7 5'); D.cote(3.75, y+.42, 3.75, y+.72, '', BX)
    D.poly([(4.2, y+.42), (3.5, y+.42)], 'none', INK, 2, None, False); D.rect(3.1, y+.43, 6.0, y+.52, '#bcd6e6'); D.t(4.25, y+.66, 'rue plus haute', 19, INK, 400, 'start'); D.t(2.95, y+1.1, 'le terrain devient une cuvette', 19, BX, 600, 'start')
    return D
def acteurs():
    """qui fait quoi, étape par étape : 2 = mène l'étape, 1 = participe"""
    D = Dessin(0, 62, 900, 930, 1); X0, CW, Y1, RH = 262, 104, 776, 84
    E_ = ['Esquisse', 'Avant-\nprojet', 'Permis', 'Projet\ndétaillé', 'Chantier', 'Réception']
    A_ = [('Propriétaire', '111112'), ('Architecte', '221111'), ('Géotechnicien', '110010'), ('Ingénieurs', '011210'), ('Contrôleur\ntechnique', '010111'), ('Mairie', '002001'), ('Entreprises', '000121')]
    for c, t in enumerate(E_):
        x = X0+CW*(c+.5); D.circ(x, 902, 20, BX, 'none'); D.t(x, 894, str(c+1), 23, '#fff', 600); D.t(x, 852 if '\n' in t else 838, t, 20.5, INK, 600)
        if c % 2 == 0: D.rect(X0+CW*c, Y1-7*RH+36, X0+CW*(c+1), Y1+36, '#f6f1ee')
    for r, (t, v) in enumerate(A_):
        y = Y1-r*RH; D.line(20, y+36, 886, y+36, CL, 1.2); D.t(24, y+4 if '\n' in t else y-13, t, 23, INK, 600, 'start')
        for c, k in enumerate(v):
            if k != '0': h = 28 if k == '2' else 15; D.rect(X0+CW*c+6, y-5-h, X0+CW*(c+1)-6, y-5+h, BX if k == '2' else '#dcb9a8', rx=7)
    D.line(20, Y1-7*RH+36, 886, Y1-7*RH+36, CL, 1.2)
    D.rect(262, 126, 312, 166, BX, rx=7); D.t(326, 139, 'mène l’étape', 22, INK, 400, 'start'); D.rect(560, 134, 610, 158, '#dcb9a8', rx=6); D.t(624, 139, 'participe', 22, INK, 400, 'start')
    D.t(262, 90, 'L’ordre des étapes, sans échelle de durée.', 19, GR, 400, 'start')
    return D
FIG = {'ep01-acteurs-etapes': (acteurs, '', 'Les sept acteurs et les six étapes d’un projet', '', None), 'ep01-terrain': (terrain, '', 'Le terrain vu en perspective, avec les huit choses à relever', '', None), 'ep01-mesure-calcule-suppose': (mcs, '', 'Fiche : mesuré, calculé, supposé', '', None), 'ep01-trois-verifications': (verifs, '', 'Les trois vérifications du premier jour', '', None)}
TR = {'Esquisse': 'Sketch', 'Avant-\nprojet': 'Scheme\ndesign', 'Permis': 'Permit', 'Projet\ndétaillé': 'Detailed\ndesign', 'Chantier': 'Building', 'Réception': 'Handover', 'Propriétaire': 'Owner', 'Architecte': 'Architect', 'Géotechnicien': 'Soil engineer', 'Ingénieurs': 'Engineers', 'Contrôleur\ntechnique': 'Technical\ninspector', 'Mairie': 'Town hall', 'Entreprises': 'Contractors', 'mène l’étape': 'leads the stage', 'participe': 'takes part', 'L’ordre des étapes, sans échelle de durée.': 'The order of the stages, not to a time scale.', 'Les sept acteurs et les six étapes d’un projet': 'The seven players and the six stages of a project',
 'maison ?': 'house?', 'limites et bornes': 'boundaries and pegs', 'nord et soleil': 'north and sun', 'rue, accès, niveau': 'street, access, level', 'voisins, arbres, vues': 'neighbours, trees, views', 'pente, chemin de la pluie': 'slope, path of the rain',
 'sol et nappe d’eau': 'soil and groundwater', 'eau, électricité, égout': 'water, power, sewer', 'vent dominant': 'prevailing wind', 'MESURÉ': 'MEASURED', 'CALCULÉ': 'CALCULATED', 'SUPPOSÉ': 'ASSUMED',
 'relevé sur place, avec un outil': 'taken on site, with a tool', 'tiré d’une mesure, calcul écrit': 'from a measurement, sum written down', 'choisi faute de mieux, à confirmer': 'chosen for now, to be confirmed',
 'largeur entre les bornes': 'width between the pegs', 'niveau de la rue': 'street level', 'pente du terrain': 'slope of the ground', 'emprise : 15,45 × 8,25 = 127,5 m²': 'footprint: 15.45 × 8.25 = 127.5 m²', 'recul restant : 2,28 m': 'remaining setback: 2.28 m', 'eau : 12 × 150 × 3 = 5 400 L': 'water: 12 × 150 × 3 = 5,400 L',
 '4 personnes par logement': '4 people per flat', 'coupures d’eau de 3 jours': 'water cuts lasting 3 days', 'sol qui porte 0,20 MPa': 'soil bearing 0.20 MPa', 'L’échelle du plan': 'The scale of the plan', 'La vraie limite': 'The true boundary', 'Le niveau de la rue': 'The level of the street',
 'écrit sur le plan : 20,00 m': 'written on the plan: 20.00 m', 'lu au ruban : 19,60 m': 'read on the tape: 19.60 m', 'vieux mur': 'old wall', 'la borne fait foi,': 'trust the peg,', 'pas le mur du voisin': 'not the neighbour’s wall', 'rue': 'street', 'rue plus haute': 'street is higher', 'le terrain devient une cuvette': 'the plot becomes a basin',
 'Le terrain vu en perspective, avec les huit choses à relever': 'The plot in perspective, with the eight things to record', 'Fiche : mesuré, calculé, supposé': 'Card: measured, calculated, assumed', 'Les trois vérifications du premier jour': 'The three checks of the first day'}
if __name__ == '__main__': plans.sortir(FIG, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'figures'), tr=TR, pdf=False)
