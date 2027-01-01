# -*- coding: utf-8 -*-
"""Plans, coupes et façades de la maison, tous tirés de maison.py. python3 plans.py écrit les SVG et PDF (FR et EN) dans assets/plans/."""
import os, sys, math
import dessin as ds
from dessin import *
import maison as m
H = m.H
def murs(D, l, col=None):
    for w in m.walls(l):
        t = w['t']/2; c = w['c']; q = w['a']; f = col or (MUR if w['t'] > .11 else '#727c83')
        R = lambda a, b, f_, s='none', k=1: D.rect(a, c-t, b, c+t, f_, s, k) if w['o'] == 'x' else D.rect(c-t, a, c+t, b, f_, s, k)
        for p in sorted(w['ops'], key=lambda p: p['a']):
            if p['a'] > q: R(q, p['a'], f)
            q = p['b']; a, b, k = p['a'], p['b'], p['k']
            P = (lambda u, v: (u, v)) if w['o'] == 'x' else (lambda u, v: (v, u))
            if k in ('win', 'slide', 'claustra'):
                R(a, b, '#fff', INK, 1)
                if k == 'slide':
                    z = (a+b)/2; D.line(*P(a, c-.03), *P(z+.1, c-.03), INK, 2); D.line(*P(z-.1, c+.03), *P(b, c+.03), INK, 2)
                else: D.line(*P(a, c), *P(b, c), INK, 1.4)
            else:
                Lg = b-a; h, o = (a, b) if p['hinge'] == 0 else (b, a); s = p['sw']; D.line(*P(h, c), *P(h, c+s*Lg), INK, 2)
                pts = []
                for i in range(25):
                    an = math.pi/2*i/24; pts.append(P(h+(o-h)*math.sin(an), c+s*Lg*math.cos(an)))
                D.poly(pts, 'none', GR, .8, None, False)
        if w['b'] > q: R(q, w['b'], f)
    for _, x, y in m.COLS: D.rect(x-.125, y-.125, x+.125, y+.125, '#0d0f10')
def meubles(D, op=1, c=GR, garde=None):
    i0 = len(D.o)
    Q = lambda x0, y0, x1, y1, rx=0, f='#fff': D.rect(x0, y0, x1, y1, f, c, .9, rx=rx)
    for t, x0, y0, x1, y1, d in m.FURN:
        if garde and t not in garde: continue
        cx, cy = (x0+x1)/2, (y0+y1)/2
        if t == 'lit':
            Q(x0, y0, x1, y1, 4, '#fbfaf7'); Q(x0+.08, y0+.1, x0+.5, cy-.05, 5); Q(x0+.08, cy+.05, x0+.5, y1-.1, 5); D.line(x0+.75, y0, x0+.75, y1, c, .9); D.line(x0+.75, cy+.1, x1, y0+.25, c, .5)
        elif t == 'canape': Q(x0, y0, x1, y1, 7, '#f4f1ec'); D.line(x0+.22, y0+.05, x0+.22, y1-.05, c, .9); D.line(x0+.22, cy, x1, cy, c, .7)
        elif t == 'tapis': D.rect(x0, y0, x1, y1, '#f3ece1', '#d8cbb6', .8)
        elif t == 'table':
            for i in range(3):
                q = (i+.5)*(x1-x0)/3-.21
                for yy in (y0-.35, y1-.07): Q(x0+q, yy, x0+q+.42, yy+.42, 4)
            Q(x0, y0, x1, y1, 3, '#f0e4d3')
        elif t == 'baignoire': Q(x0, y0, x1, y1, 3); Q(x0+.08, y0+.1, x1-.08, y1-.1, 14, '#eef5f8')
        elif t == 'douche': Q(x0, y0, x1, y1, 0, '#eef5f8'); D.line(x0, y0, x1, y1, c, .6); D.line(x0, y1, x1, y0, c, .6)
        elif t == 'wc':
            if d == 'e': Q(x1-.18, y0, x1, y1); D.ell((x0+x1-.18)/2, cy, (x1-.18-x0)/2, .18, c=c)
            else: Q(x0, y1-.18, x1, y1); D.ell(cx, (y0+y1-.18)/2, .18, (y1-.18-y0)/2, c=c)
        elif t in ('vasque', 'evier'): Q(x0, y0, x1, y1); D.ell(cx, cy, min(.3, (x1-x0)*.36), min(.3, (y1-y0)*.36), '#eef5f8', c)
        elif t == 'machine': Q(x0, y0, x1, y1); D.circ(cx, cy, .2, '#fff', c, .9)
        elif t == 'placard': Q(x0, y0, x1, y1, 0, '#f4efe8'); D.line(x0, y0, x1, y1, c, .6)
        elif t == 'frigo': Q(x0, y0, x1, y1, 0, '#f1f3f4'); D.t(cx, cy-.05, 'Réfr.', 9, GR)
        elif t == 'plan':
            Q(x0, y0, x1, y1, 0, '#f6f4ef'); Q(x0+.1, 6.90, x1-.1, 7.40, 4, '#eef5f8')
            for dx in (-.13, .13):
                for dy in (-.13, .13): D.circ(7.25+dx, 5.77+dy, .09, '#fff', c, .9)
        elif t == 'ilot': Q(x0, y0, x1, y1, 2, '#f0e4d3')
        else: Q(x0, y0, x1, y1)
    if op != 1: D.o[i0:] = [f'<g opacity="{op}">']+D.o[i0:]+['</g>']
def escalier(D, l, c=TC):
    e = m.ST; y1, y2 = e['y1'], e['y2']; xe, xw = e['xe'], e['xw']
    D.rect(12.525, .125, 15.075, y2, '#f3f3f0')
    for x0, x1 in (xe, xw):
        for i in range(9): D.line(x0, y1+i*.27, x1, y1+i*.27, INK, .9)
        D.rect(x0, y1, x1, y2, 'none', INK, 1)
    D.rect(12.525, .125, 15.075, y1, 'none', INK, 1); D.line(12.525, 2.55, 12.525, y2, INK, 2.2)
    a, b = sum(xe)/2, sum(xw)/2
    if l < 2: D.poly([(a, y2+.1), (a, .72), (b, .72), (b, y2)], 'none', c, 2, None, False); D._pointe(b, 1, b, y2+.1, c, 2, True); D.t(a, y2+.2, 'monte', 11.5, c, 600)
    else: D.poly([(b, y2+.1), (b, .72), (a, .72), (a, y2)], 'none', c, 2, None, False); D._pointe(a, 1, a, y2+.1, c, 2, True); D.t(b, y2+.2, 'descend', 11.5, c, 600)
def exterieur(D, l):
    if l == 0: D.rect(-.125, -1.325, 11.525, -.125, '#efe7db', GR, .8, '6 4'); D.rect(15.325, 4.0, 16.4, 5.4, '#ecebe7', GR, .8)
    else:
        D.rect(-.125, -1.325, 11.525, -.125, '#efe7db', INK, 1.4); q = -.125
        while q < 3.78:
            if not 1.2 < q < 2.6: D.rect(q, -1.375, q+.05, -1.255, BOIS)
            q += .13
        for x in (7.65, 11.225): D.rect(x, -1.445, x+.4, -.125, PI, INK, .8)
    D.rect(11.625, -.36, 15.325, -.22, TC, INK, .6)
    for a, b in ((1.3, 2.1), (4.3, 6.7), (8.7, 10.5), (13.3, 14.1)): D.rect(a-.15, 8.125, b+.15, 8.925, 'none', GR, 1, '6 4')
def axes(D, haut=9.65, gauche=-1.35, cotes=True):
    for k, x in m.AX.items(): D.line(x, haut, x, haut+.85, GR, .8, '8 3 2 3'); D.circ(x, haut+1.13, 14, '#fff', INK, 1.2, True); D.t(x, haut+1.04, k, 14, INK, 600)
    for k, y in m.AY.items(): D.line(-.3, y, -1.95, y, GR, .8, '8 3 2 3'); D.circ(-2.25, y, 14, '#fff', INK, 1.2, True); D.t(-2.25, y-.1, k, 14, INK, 600)
    if cotes:
        for a, b in zip(list(m.AX.values()), list(m.AX.values())[1:]): D.cote(a, 9.3, b, 9.3, '3,80')
        D.cote(-.125, 9.8, 15.325, 9.8, '15,45 hors tout'); D.cote(-.8, 0, -.8, 4, '4,00'); D.cote(-.8, 4, -.8, 8, '4,00'); D.cote(-1.4, -.125, -1.4, 8.125, '8,25 hors tout')
def noms(D, surfaces=True, l=1):
    petit = {'Buanderie', 'Dressing', "Salle d'eau", 'Dégagement', 'Entrée', 'Gaine'}
    for r in m.ROOMS+[m.GAINE]:
        x, y = r[2]; k = 11.5 if r[0] in petit else 14.5; D.t(x, y, r[0].replace("'", '’'), k, INK, 600)
        if surfaces: D.t(x, y-(.25 if r[0] in petit else .31), n(m.area(r), 1)+' m²', k-1.5, GR)
def plan_niveau(l, nu=False):
    D = Dessin(-2.9, -3.0, 17.7, 11.4); exterieur(D, l); D.rect(-.125, -.125, 15.325, 8.125, '#fff'); D.rect(11.5, 2.55, 15.075, 5.25, '#f3f3f0')
    if not nu: meubles(D)
    escalier(D, l); murs(D, l); noms(D, l=l); axes(D)
    D.t(5.7, -.82, 'Terrasse couverte par le balcon' if l == 0 else 'Balcon, 1,20 m', 13, GR); D.t(13.45, 4.35, 'Hall d’entrée' if l == 0 else 'Palier d’étage', 13.5, INK, 600)
    if l == 0: D.t(13.45, 4.02, 'compteurs, boîtes aux lettres', 10, GR)
    if l == 2: D.line(13.725, 3.5, 15.075, 3.5, ACI, 4); D.t(14.5, 3.62, 'garde-corps', 10.5, ACI, 600)
    if l == 2: D.rect(14.15, 4.55, 14.95, 5.2, 'none', GR, 1, '5 3'); D.t(14.55, 4.8, 'trappe', 10, GR)
    D.t(13.45, -.72, 'claustra de terre cuite', 11.5, TC, 600)
    D.nord(17.0, 7.0); D.echelle(11.9, -2.1); D.t(-.125, -2.2, 'RUE (sud)', 12.5, GR, 600, 'start')
    D.fl(14.55, .125+4.5-.125-.1, 14.55, 4.5, INK, .1) if 0 else None
    return D
def fond(l=1, cadre=(-1.2, -1.9, 16.4, 9.3), e=44, pieces=True, meub=.45, k=15):
    """fond de plan allégé pour les réseaux et les schémas : murs gris, meubles pâles, noms des pièces. Dessiner par-dessus.
    cadre : x0, y0, x1, y1 en mètres (on peut ne montrer qu'une pièce) ; e : pixels par mètre"""
    D = Dessin(*cadre, e); exterieur(D, l); D.rect(-.125, -.125, 15.325, 8.125, '#fff'); D.rect(11.5, 2.55, 15.075, 5.25, '#f3f3f0'); D.rect(12.525, .125, 15.075, 3.485, '#f3f3f0')
    if meub: meubles(D, meub)
    i0 = len(D.o); escalier(D, l, GR); D.o[i0:] = ['<g opacity=".45">']+D.o[i0:]+['</g>']; murs(D, l, '#8d979e')
    if pieces:
        for r in m.ROOMS+[m.GAINE]:
            x, y = r[2]
            if cadre[0] < x < cadre[2] and cadre[1] < y < cadre[3]: D.t(x, y, r[0].replace("'", '’'), k-2 if m.area(r) < 6 else k, INK, 600, halo=True)
    return D
def arbre(D, x, y, r=1.1):
    D.circ(x, y, r, '#dfe8d0', VERT, 1); D.circ(x+.15*r, y+.12*r, r*.62, '#cfdcba', VERT, .6); D.circ(x, y, .08, VERT, VERT, 1)
def plan_masse(reseaux=False, reculs=True, cotes=True):
    D = Dessin(-3.2, -5.6, 24.6, 28.2, 32); s = m.SITE; T = m.T
    D.rect(-3.2, -4.2, 24.6, -1.2, '#dcdfe1'); D.line(-3.2, -2.7, 24.6, -2.7, '#fff', 2, '18 14'); D.rect(-3.2, -1.2, 24.6, -.1, '#eceae5')
    D.rect(0, 0, 20, 25, '#eef1e6', INK, 2.4)
    D.rect(.2, .2, 17.9, 6, '#e9e6df'); x0, y0 = T['ox']-.125, T['oy']-.125; x1, y1 = x0+15.45, y0+8.25
    D.rect(*s['allee'], '#ddd8ce', GR, .8)
    if reculs: D.rect(2, 4, 18, 23, 'none', TC, 1.6, '8 6'); D.t(10, 23.25, 'limite des reculs : 4 m sur rue, 2 m ailleurs', 11.5, TC, 600)
    if not reseaux:
        for x, y, r in ((1.1, 16.2, .95), (10.5, 17.0, 1.3), (18.9, 15.8, .95), (2.6, 24.0, .75), (18.9, 19.6, .9), (18.9, 23.6, .85)): arbre(D, x, y, r)
    D.rect(x0, y0, x1, y1, '#d9cfc0', INK, 2.4); D.rect(x0, 4.8, x0+11.65, 6, '#efe7db', INK, 1); D.rect(x0+11.75, 5.765, x0+15.45, 5.9, TC)
    D.t(10, 10.5, 'Maison R+2', 18, INK, 600); D.t(10, 9.75, 'Le Claustra, 15,45 × 8,25 m', 12.5, GR); D.t(x0+5.8, 5.28, 'balcons aux étages', 11, GR)
    for v in s['voitures']:
        D.rect(*v, '#fff', GR, 1.2); a, b, c, d = v; D.rect(a+.3, b+.35, c-.3, d-.35, '#eef1f3', GR, 1, rx=12); D.rect(a+1.5, b+.5, a+2.1, d-.5, '#cdd6dc', GR, .6, rx=3); D.rect(a+3.7, b+.55, a+4.1, d-.55, '#cdd6dc', GR, .6, rx=3); D.t((a+c)/2, d+.14, 'Voiture, 5,0 × 2,5', 10.5, GR)
    B = lambda k, f, t1, t2, c=INK: (D.rect(*s[k], f, c, 1.3), D.t((s[k][0]+s[k][2])/2, (s[k][1]+s[k][3])/2+.12, t1, 12, INK, 600), D.t((s[k][0]+s[k][2])/2, (s[k][1]+s[k][3])/2-.42, t2, 10.5, GR))
    B('bache', '#cfe2ee', 'Bâche 6 m³', 'eau, enterrée', EAU); B('fosse', '#e6d5c1', 'Fosse 7 m³', 'toutes eaux', EU); B('groupe', '#dedede', 'Groupe', 'local ventilé')
    D.rect(15.9, 17.35, 17.9, 19.35, '#d6ece7', EP, 1.3, '7 5'); D.t(16.9, 18.45, 'Pluie', 12, INK, 600); D.t(16.9, 17.95, 'puits', 10.5, GR)
    D.rect(*s['infiltration'], '#dfe7cd', EU, 1.2, '7 5'); D.t(8.75, 20.7, 'Infiltration, 11,5 × 2,75 m', 12.5, INK, 600); D.t(8.75, 20.1, 'selon l’étude de sol', 10.5, GR)
    D.t(18.85, 11.5, 'Entrée', 12, INK, 600); D.fl(18.85, -.9, 18.85, 1.6, TC, 2.4); D.fl(18.1, 10.55, 17.8, 10.55, TC, 2.2)
    D.t(10, -2.25 if 0 else -3.5, 'RUE (sud)', 14, GR, 600)
    if cotes:
        D.cote(0, 25.6, 20, 25.6, '20,00'); D.cote(21.0, 0, 21.0, 25, '25,00', cote_txt=-1); D.cote(0, 12.6, x0, 12.6, '2,28'); D.cote(x1, 12.6, 20, 12.6, '2,28'); D.cote(1.6, 0, 1.6, 0) if 0 else None
        D.cote(12.3, 0, 12.3, y0, '6,00'); D.cote(14.9, y1, 14.9, 25, '10,75', cote_txt=-1); D.cote(2.1, y1, 2.1, 19.25, '5,00') if reseaux else None
    D.nord(23.2, 21.5, 1.15); D.fl(21.9, -4.9, 23.3, -1.9, AIR, 3); D.t(21.6, -4.9, 'vent dominant', 11.5, AIR, 600, 'end'); D.echelle(-.2, -5.0) if 0 else None
    return D
def lit_pl(D, y0, y1, z, f='#fff'): pass
def dalle(D, a, b, z, e=.20): D.rect(a, z-e, b, z, MUR)
def perso(D, x, z, k=1, c='#9aa4aa'):
    D.circ(x, z+1.62*k, .11*k, c, 'none'); D.poly([(x-.19*k, z+1.45*k), (x+.19*k, z+1.45*k), (x+.16*k, z+.78*k), (x+.13*k, z), (x+.02, z), (x, z+.7*k), (x-.02, z), (x-.13*k, z), (x-.16*k, z+.78*k)], c)
def niveaux(D, x, L_=(('±0,00', 0), ('+3,06', 3.06), ('+6,12', 6.12), ('+9,18', 9.18), ('+9,78', 9.78))):
    for t, z in L_: D.line(x-.5, z, x+.35, z, GR, .9); D.poly([(x-.1, z), (x-.2, z+.16), (x, z+.16)], INK); D.t(x+.45, z-.07, t, 13, INK, 400, 'start')
def sol(D, x0, x1, z=-.15):
    D.rect(x0, z-.5, x1, z, '#e4dac8'); D.line(x0, z, x1, z, INK, 2)
def coupe_aa(soleil=False, charges=False):
    """coupe nord-sud dans la travée B-C (x = 5,7) : séjour au sud, cuisine au nord, balcon et toit"""
    D = Dessin(-3.4, -2.2, 11.6, 11.2); sol(D, -3.4, 11.6)
    for y in (0, 4, 8):
        A = .85 if y != 4 else .95; D.rect(y-A, -1.5, y+A, -1.0, '#c9ced2', INK, 1.2); D.rect(y-.125, -1.0, y+.125, 0, '#c9ced2', INK, 1); D.rect(y-.10, -.45, y+.10, -.05, '#c9ced2', INK, 1)
    D.rect(-.125, -.15, 8.125, 0, MUR); D.rect(-1.325, -.15, -.125, 0, '#b9b2a6', INK, .8)
    for l in (1, 2, 3):
        z = l*H; dalle(D, -.125, 8.125, z)
        for y in (0, 4, 8): D.rect(y-(.125 if y != 4 else .1), z-.4, y+(.125 if y != 4 else .1), z-.2, MUR)
        D.rect(-1.325, z-.24, -.125, z-(0 if l < 3 else 0), MUR)
        if l < 3:
            D.rect(-1.30, z, -1.26, z+1.0, '#9fc0c6', GR, .6); D.line(-1.33, z+1.02, -1.2, z+1.02, INK, 3); D.rect(8.14, z+.02, 8.17, z+1.0, '#9fc0c6', GR, .6)
    for l in range(3):
        z = l*H
        for y, o in ((0, -1), (8, 1)):
            D.rect(y-.125, z+2.4, y+.125, z+2.66, MUR); (D.rect(8.125, z+2.5, 8.925, z+2.6, MUR) if o > 0 else None); D.rect(y-.03, z, y+.03, z+2.4, '#dfeaee', GR, .8)
        D.rect(-.125, z, 8.125, z+.05, '#d8c9ae') if 0 else None
        D.t(2.0, z+1.95, 'Séjour et repas', 13, INK, 600); D.t(6.0, z+1.95, 'Cuisine', 13, INK, 600)
        D.rect(1.05, z+.70, 2.0, z+.75, BOIS); D.line(1.2, z, 1.2, z+.7, BOIS, 3); D.line(1.85, z, 1.85, z+.7, BOIS, 3)
        D.rect(4.9, z, 6.8, z+.88, '#ece5d8', GR, .8); D.rect(4.88, z+.88, 6.82, z+.93, '#fff', GR, .8); D.rect(4.08, z, 4.7, z+2.1, '#f1f3f4', GR, .8)
        perso(D, 3.1, z)
    D.rect(-.125, H*3, .075, 9.78, MUR); D.rect(7.925, H*3, 8.125, 9.78, MUR); D.poly([(.075, 9.18), (7.925, 9.18), (7.925, 9.22), (.075, 9.38)], '#cfc8bb', GR, .6); D.line(.075, 9.41, 7.925, 9.25, EAU, 2.4)
    D.t(4.0, 9.52, 'pente 2 % vers le nord', 12, EAU, 600); niveaux(D, 9.9)
    D.cote(3.55, .0, 3.55, 2.81, '2,81', cote_txt=1) if 0 else None
    for l in range(3): D.cote(7.45, l*H+.0, 7.45, l*H+2.81, '2,81'); 
    D.cote(4.35 if 0 else 3.72, H+0, 3.72, H+2.66, '2,61') if 0 else None
    D.cote(-1.325, -.55, -.125, -.55, '1,20', cote_txt=-1); D.t(-2.3, .2, 'Rue', 13, GR, 600); D.t(9.2 if 0 else 8.9, .2, 'Cour', 13, GR, 600); D.t(-3.3, 10.75, 'Coupe nord-sud, séjour et cuisine', 16, INK, 600, 'start')
    D.t(4.0, -1.95, 'semelles à -1,50 m, longrines sous les murs', 12, GR)
    return D
def coupe_esc():
    D = Dessin(-2.0, -1.7, 11.0, 11.2); e = m.ST; sol(D, -2.0, 11.0); D.rect(-.125, -.15, 8.125, 0, MUR); y1, y2, yn = e['y1'], e['y2'], e['yn']
    for l in (1, 2, 3):
        z = l*H; dalle(D, y2 if l < 3 else -.125, 8.125, z); D.rect(3.9, z-.4, 4.1, z-.2, MUR); D.rect(-.125, z-.4, .125, z, MUR); D.rect(7.875, z-.4, 8.125, z-.2, MUR)
        if l < 3: D.rect(y2, z-.4, y2+.2, z-.2, MUR)
    for l in range(3):
        z = l*H; D.rect(5.25, z, 5.35, z+2.86, '#8b959b'); D.rect(7.875, z, 8.125, z+1.5, MUR); D.rect(7.875, z+2.4, 8.125, z+2.66, MUR); D.rect(7.97, z+1.5, 8.03, z+2.4, '#dfeaee', GR, .8)
        D.rect(-.125, z, .125, z+(.9 if l == 0 else .25), MUR); zz = z+(.9 if l == 0 else .25)
        while zz < z+2.6: D.rect(-.36, zz, -.22, zz+.05, TC); zz += .18
        D.t(4.45, z+1.95, 'Hall' if l == 0 else 'Palier', 13, INK, 600); D.t(6.6, z+1.95, 'Salle d’eau', 13, INK, 600); perso(D, 4.75, z)
    D.rect(-.36, -.15, -.22, .9, TC); D.rect(-.125, 9.18, .075, 9.78, MUR); D.rect(7.925, 9.18, 8.125, 9.78, MUR); D.line(.075, 9.41, 7.925, 9.25, EAU, 2.4)
    for l in range(2):
        z = l*H; zr = z+1.53
        p = [(y1, zr)]; y, q = y1, zr
        for i in range(9):
            q += .17; p.append((y, q))
            if i < 8: y += .27; p.append((y, q))
        D.poly(p+[(y2, z+2.713), (y1, z+1.353)], '#eceae5', INK, 1.1)
        D.poly([(y1+.1, zr+1.12), (y2, zr+1.12+.17*8)], 'none', GR, 2, None, False)
        p = [(y2, z)]; y, q = y2, z
        for i in range(9):
            q += .17; p.append((y, q))
            if i < 8: y -= .27; p.append((y, q))
        p += [(.125, q), (.125, q-.18), (y1, q-.18), (y1, z+1.183)]+([(3.204, 0)] if l == 0 else [(y2, z-.177)]); D.poly(p, MUR)
        D.poly([(y2, z+1.1), (y1, z+1.1+.17*8)], 'none', INK, 2.4, None, False); D.rect(-.1, zr-.4, .125, zr, MUR); D.line(.17, zr, .17, zr+1.0, INK, 2.4); D.line(.13, zr+1.0, .23, zr+1.0, INK, 3); D.t(.76, zr+.1, '+'+n(zr), 11.5, TC, 600)
    D.cote(2.55, .62, 2.55, 2.62, 'passage 2,0 m min.', TC, 11.5) if 0 else None
    niveaux(D, 9.4)
    for a, b, t in ((.125, y1, '1,20'), (y1, y2, '8 × 0,27 = 2,16'), (y2, yn, '1,77')): D.cote(a, -.95, b, -.95, t, TC, 12)
    D.t(.72, -1.35, 'repos', 11, GR); D.t(2.4, -1.35, 'volée', 11, GR); D.t(4.37, -1.35, 'arrivée', 11, GR); D.t(-1.3, .2, 'Rue', 13, GR, 600); D.t(8.9, .2, 'Cour', 13, GR, 600)
    D.t(-1.9, 10.75, 'Coupe nord-sud, escalier', 16, INK, 600, 'start'); return D
def facade_sud(ombres=True):
    D = Dessin(-2.2, -1.5, 18.4, 11.0); sol(D, -2.2, 18.4)
    D.rect(-.125, -.15, 15.325, 9.78, '#eee4d3', INK, 1.4); D.line(-.125, 9.72, 15.325, 9.72, GR, 1)
    def baie(x0, x1, z0, z1, k):
        D.rect(x0, z0, x1, z1, '#51646c', INK, 2); D.poly([(x0+.05, z0+.05), (x0+(x1-x0)*.45, z1-.05), (x0+(x1-x0)*.62, z1-.05), (x0+(x1-x0)*.2, z0+.05)], '#73878f')
        for i in range(1, k): q = x0+(x1-x0)*i/k; D.line(q, z0, q, z1, INK, 2.4)
    for l in range(3):
        z = l*H; baie(1.0, 2.8, z+(0 if l else .95), z+2.4, 2); baie(4.1, 7.3, z, z+2.4, 3); baie(8.1, 10.9, z, z+2.4, 3)
        if ombres: D.rect(-.125, z+1.55 if l else z+1.5, 11.5, z+H-.24, '#6b5f4c', op=.20)
    for l in (1, 2): z = l*H; D.rect(-.125, z-.24, 11.525, z, '#e2d6c1', INK, 1)
    D.rect(-.125, 8.94, 7.65, 9.55, '#e9dfcc', INK, 1)
    for l in (1, 2):
        z = l*H; D.rect(3.95, z, 7.65, z+1.0, '#a9cdd3', GR, .8, op=.55); D.line(3.95, z+1.02, 7.65, z+1.02, INK, 3); D.rect(8.05, z, 11.2, z+1.0, '#a9cdd3', GR, .8, op=.55); D.line(8.05, z+1.02, 11.2, z+1.02, INK, 3)
        q = 1.17
        while q < 2.68: D.line(q, z, q, z+1.0, INK, 1.1); q += .11
        D.line(1.15, z+1.02, 2.68, z+1.02, INK, 3)
    q = -.125
    while q < 3.78:
        if not 1.2 < q < 2.6: D.rect(q, H-.3, q+.05, 9.62, BOIS, '#7b4d25', .5)
        q += .13
    for a, b in ((H-.34, H-.2), (2*H-.34, 2*H), (9.0, 9.62)): D.rect(-.175, a, 3.85, b, BOIS, '#7b4d25', .8)
    D.rect(3.8, H-.34, 3.95, 9.62, '#8e5a2c')
    def pierre(x0, z0, x1, z1):
        D.rect(x0, z0, x1, z1, PI, INK, 1); z = z0; k = 0
        while z < z1-.02:
            D.line(x0, z, x1, z, '#9c8d6e', .6); x = x0+(.21 if k % 2 else .42)
            while x < x1-.02: D.line(x, z, x, min(z+.145, z1), '#9c8d6e', .6); x += .42
            z += .145; k += 1
    pierre(7.65, H-.34, 8.05, 9.98); pierre(11.225, H-.34, 11.625, 9.98); pierre(8.05, 9.0, 11.225, 9.98); pierre(8.05, H-.44, 11.225, H); pierre(8.05, 2*H-.44, 11.225, 2*H)
    D.rect(3.95, 9.4, 7.65, 9.5, INK)
    D.rect(11.625, -.15, 15.325, 10.0, '#3a2a22'); p = (15.325-11.625)/13; z = .3; k = 0
    while z < 9.75:
        for i in range(13):
            x = 11.625+i*p
            if (i+k) % 2 == 0: D.rect(x+.045, z+p/2, x+p, z+p/2+.045, TC)
            else: D.rect(x+p/2, z+.045, x+p/2+.045, z+p, TC)
        D.rect(11.625, z, 15.325, z+.05, '#c0623a'); z += p; k += 1
    for i in range(14): D.rect(11.625+i*p-(.045 if i == 13 else 0), .3, 11.625+i*p+(0 if i == 13 else .045), 9.95, '#c0623a')
    D.rect(11.625, -.15, 15.325, .3, TC, INK, 1); D.rect(11.58, 9.86, 15.37, 10.02, TC, INK, 1)
    perso(D, -1.1, -.15, 1)
    for t, z in (('±0,00', 0), ('+3,06', 3.06), ('+6,12', 6.12), ('+9,18', 9.18), ('+9,78', 9.78)): D.line(15.5, z, 15.9, z, GR, .8); D.t(16.0, z-.07, t, 12.5, GR, 400, 'start')
    D.cote(-.125, -.95, 15.325, -.95, '15,45', cote_txt=-1); D.t(-2.1, 10.55, 'Façade sud, côté rue', 16, INK, 600, 'start'); return D
def facade_nord(casquettes=True):
    """vue depuis la cour : l'est est à gauche"""
    D = Dessin(-2.2, -1.5, 18.4, 11.0); sol(D, -2.2, 18.4); X = lambda x: 15.2-x
    D.rect(-.125, -.15, 15.325, 9.78, '#eee4d3', INK, 1.4); D.line(-.125, 9.72, 15.325, 9.72, GR, 1)
    for l in range(3):
        z = l*H
        for a, b, s, h in ((1.3, 2.1, 1.5, .9), (4.3, 6.7, 0, 2.4), (8.7, 10.5, .95, 1.45), (13.3, 14.1, 1.5, .9)):
            x0, x1 = X(b), X(a); D.rect(x0, z+s, x1, z+s+h, '#51646c', INK, 2); D.poly([(x0+.05, z+s+.05), (x0+(x1-x0)*.45, z+s+h-.05), (x0+(x1-x0)*.62, z+s+h-.05), (x0+(x1-x0)*.2, z+s+.05)], '#73878f')
            if b-a > 1: D.line((x0+x1)/2, z+s, (x0+x1)/2, z+s+h, INK, 2.4)
            if casquettes:
                D.rect(x0-.15, z+2.5-.16, x1+.15, z+2.5, '#8d8069', op=.35); D.rect(x0-.15, z+2.5, x1+.15, z+2.6, '#e2d6c1', INK, 1.2)
                if s < .9 and l: D.rect(x0-.05, z, x1+.05, z+1.0, 'none', TC, 1.4, '6 4')
    for x, t in ((.55, 'EP'), (14.65, 'EP')): D.rect(x-.05, -.15, x+.05, 9.3, '#d5d9db', GR, .8); D.rect(x-.16, 9.2, x+.16, 9.42, '#d5d9db', GR, .8)
    for x in (3.2, 12.2): D.rect(x-.15, 9.35, x+.15, 9.45, '#51646c', INK, 1)
    D.t(7.6, 9.28, 'deux descentes de pluie, deux trop-pleins', 12, EAU, 600); 
    if casquettes: D.t(-2.1, 10.15, 'En pointillé : garde-corps proposé', 12.5, TC, 600, 'start')
    perso(D, 16.6, -.15, 1); D.cote(-.125, -.95, 15.325, -.95, '15,45', cote_txt=-1); D.t(-2.1, 10.55, 'Façade nord, côté cour', 16, INK, 600, 'start'); return D
def facades_cotes():
    """façades est (entrée) et ouest, l'une à côté de l'autre"""
    D = Dessin(-3.0, -1.5, 27.6, 11.0); sol(D, -3.0, 27.6)
    def vit(x0, z0, x1, z1): D.rect(x0, z0, x1, z1, '#51646c', INK, 2); D.poly([(x0+.05, z0+.05), (x0+(x1-x0)*.45, z1-.05), (x0+(x1-x0)*.7, z1-.05), (x0+(x1-x0)*.25, z0+.05)], '#73878f')
    def corps(X):   # X : y de la maison -> x du dessin
        for l in range(3): z = l*H; D.rect(X(8.125), z+2.5, X(8.925), z+2.6, '#e2d6c1', INK, 1)
        D.rect(X(-.125), -.15, X(8.125), 9.78, '#eee4d3', INK, 1.4); D.line(X(-.125), 9.72, X(8.125), 9.72, GR, 1)
    # est : le sud est à gauche
    X = lambda y: y
    D.rect(-1.445, H-.34, -.36, 9.98, PI, INK, 1); corps(X); D.rect(-.36, -.15, -.22, 10.0, TC, INK, 1); D.rect(4.2, 0, 5.2, 2.2, BOIS, INK, 2); D.circ(4.35, 1.05, .05, INK); D.rect(4.0, -.15, 5.4, 0, '#cfc8bb', INK, 1); D.rect(4.0, 2.45, 5.4, 2.57, '#e2d6c1', INK, 1)
    D.t(4.7, 2.75, 'entrée', 13, TC, 600); D.t(-1.6, 10.4, 'Façade est, l’entrée', 16, INK, 600, 'start'); D.t(-2.9, .2, 'Rue', 13, GR, 600, 'start'); D.t(9.2, .2, 'Cour', 13, GR, 600, 'start'); perso(D, 6.5, -.15); D.cote(-.125, -.95, 8.125, -.95, '8,25', cote_txt=-1)
    # ouest : le nord est à gauche
    X = lambda y: 23.5-y; corps(X)
    for l in range(3): vit(X(4.95), l*H+1.2, X(4.35), l*H+2.4)
    for l in (1, 2): z = l*H; D.rect(X(-.125), z-.24, X(-1.325), z, '#e2d6c1', INK, 1)
    D.rect(X(-.125), 8.94, X(-1.325), 9.18, '#e9dfcc', INK, 1); D.rect(X(-1.255), H-.34, X(-1.375), 9.62, BOIS, '#7b4d25', 1)
    for a, b in ((H-.34, H-.2), (2*H-.34, 2*H), (9.0, 9.62)): D.rect(X(-.125), a, X(-1.375), b, BOIS, '#7b4d25', .8)
    D.t(X(8.1), 10.4, 'Façade ouest, presque fermée au soleil du soir', 16, INK, 600, 'start'); D.t(X(8.9)-.9, .2, 'Cour', 13, GR, 600, 'start'); D.t(X(-1.5)+.2, .2, 'Rue', 13, GR, 600, 'start'); D.cote(X(8.125), -.95, X(-.125), -.95, '8,25', cote_txt=-1)
    return D
def toiture():
    D = Dessin(-3.0, -3.0, 17.6, 10.6); D.rect(-.125, -1.325, 11.525, -.125, '#e7e1d6', INK, 1.2); D.rect(-.125, -.125, 15.325, 8.125, '#f1f0ec', INK, 2.4); D.rect(.075, .075, 15.125, 7.925, '#f8f8f5', INK, 1); [D.rect(a-.15, 8.125, b+.15, 8.925, '#e7e1d6', INK, 1) for a, b in ((1.3, 2.1), (4.3, 6.7), (8.7, 10.5), (13.3, 14.1))]
    for x in (2.2, 5.6, 9.0, 12.6): D.fl(x, 1.6, x, 6.4, EAU, 2)
    D.t(7.3, 4.2, 'pente 2 %', 15, EAU, 600); D.line(.3, 7.45, 7.3, 7.7, EAU, 1.4, '5 4'); D.line(14.9, 7.45, 7.9, 7.7, EAU, 1.4, '5 4')
    for x, a in ((.55, 'start'), (14.65, 'end')): D.circ(x, 7.55, .17, '#fff', EAU, 2.4); D.t(x+(.35 if a == 'start' else -.35), 7.1, 'descente Ø 100', 12, EAU, 600, a); D.t(x+(.35 if a == 'start' else -.35), 6.8, 'entrée en cône', 11, EAU, 400, a)
    for x in (3.0, 12.0): D.rect(x-.25, 7.925, x+.25, 8.125, '#fff', EAU, 1.6); D.t(x, 8.3, 'trop-plein', 11.5, EAU, 600)
    D.rect(14.15, 4.55, 14.95, 5.2, '#fff', INK, 1.2); D.t(14.55, 4.25, 'trappe', 11, GR); D.rect(1.2, 1.2, 4.6, 2.4, '#e7edf2', AIR, 1.2, '6 4'); D.t(2.9, 1.72, 'unités extérieures', 11.5, AIR, 600)
    D.rect(6.4, 1.2, 10.8, 2.6, '#f3ecd6', ELEC, 1.2, '6 4'); D.t(8.6, 1.82, 'panneaux solaires (option)', 11.5, ELEC, 600)
    D.cote(-.125, 9.1, 15.325, 9.1, '15,45'); D.cote(-.9, -.125, -.9, 8.125, '8,25'); D.cote(-.9, -1.325, -.9, -.125, '1,20'); D.t(5.7, -.8, 'toit au-dessus du balcon du R+2', 12, GR); D.circ(.15, -1.05, .12, '#fff', EAU, 2); D.fl(3.2, -1.05, .6, -1.05, EAU, 1.6); D.t(3.35, -1.15, 'sa propre sortie d’eau, au sud', 11, EAU, 600, 'start'); D.nord(16.7, 6.8); D.echelle(11.9, -2.1); D.t(-2.9, 10.1, 'Plan du toit-terrasse', 16, INK, 600, 'start'); return D
def coffrage():
    D = Dessin(-2.9, -3.0, 17.9, 11.4); B = '#2F5D8A'; b = '#dfe9f3'
    D.rect(-.125, -1.325, 11.525, -.125, '#f1e9dc', INK, 1.1); D.t(3.0, -.82, 'balcon, dalle pleine de 18 cm', 12, GR)
    D.rect(-.125, -.125, 15.325, 8.125, '#fff', INK, 1)
    for u, v in ((1.3, 2.1), (4.3, 6.7), (8.7, 10.5), (13.3, 14.1)): D.rect(u-.15, 8.125, v+.15, 8.925, '#f1e9dc', INK, 1)
    D.t(5.5, 8.45, 'casquettes de 10 cm', 11, GR)
    for x0, x1 in ((.1, 3.7), (3.9, 7.5), (7.7, 11.3)):
        for y0, y1 in ((.15, 3.85), (4.15, 7.85)):
            k = x0+.55
            while k < x1-.2: D.line(k, y0, k, y1, CL, 1); k += .6
    k = 11.70
    while k < 14.8: D.line(k, 4.15, k, 7.85, CL, 1); k += .6
    D.rect(12.475, .125, 15.1, 3.485, '#fff', INK, 1.4); D.line(12.475, .125, 15.1, 3.485, GR, .9); D.line(12.475, 3.485, 15.1, .125, GR, .9); D.et(13.8, 1.75, 'trémie', 13, INK)
    D.rect(11.5, .125, 12.375, 3.485, '#eef0f1', GR, .8); D.rect(11.5, 3.685, 15.1, 3.9, '#eef0f1', GR, .8)
    for x in m.AX.values(): D.rect(x-.1, 0, x+.1, 8, b, B, 1)
    for y in m.AY.values(): D.rect(0, y-.1, 15.2, y+.1, b, B, 1.2)
    D.rect(11.4, 3.485, 15.2, 3.685, '#f6ddd2', TC, 1.4); D.rect(12.375, 0, 12.575, 3.485, '#f6ddd2', TC, 1.2)
    for k, x, y in m.COLS: D.rect(x-.125, y-.125, x+.125, y+.125, '#0d0f10'); D.t(x-.2, y+.2, k, 11, GR, 600, 'end')
    D.rect(11.525, -.07, 15.075, .07, 'none', TC, 1.6, '6 4'); D.t(13.3, -.42, 'PR 20 × 40, sous le palier de repos', 10.5, TC, 600)
    for y, t in ((8, 'P3'), (0, 'P1')): D.et(5.7, y-.09, t+' 20 × 40', 12, B)
    D.et(5.7, 3.91, 'P2 20 × 40', 13, '#fff', f=B); D.et(13.55, 3.22 if 0 else 3.3, 'PH 20 × 40', 11.5, TC); D.t(12.3, 1.9, 'chevêtre 20 × 30', 10.5, TC, 600, rot=-90)
    for x, k in ((0, 'A'), (3.8, 'B'), (7.6, 'C'), (11.4, 'D'), (15.2, 'E')): D.t(x+.3, 6.2, f'C{k} 20 × 30', 10.5, B, 400, rot=-90)
    for x in (1.9, 9.5): D.fl(x, 2.9, x, 1.1, INK, 1.4); D.fl(x, 1.1, x, 2.9, INK, 1.4); D.et(x, 1.95, 'plancher 16 + 4', 11.5, INK, 400)
    D.circ(11.4, 4, .33, 'none', ACI, 2.6); D.t(10.95, 4.35, 'poteau D2', 12.5, ACI, 600, 'end', halo=True)
    axes(D); D.nord(17.2, 7.0); D.echelle(11.9, -2.1); return D
def fondations(T):
    """T : tailles des types de semelles, tirées de resultats_structure.json"""
    D = Dessin(-2.9, -3.0, 17.9, 11.4); B = '#2F5D8A'
    for x in m.AX.values(): D.rect(x-.1, 0, x+.1, 8, '#dfe9f3', B, 1)
    for y in m.AY.values(): D.rect(0, y-.1, 15.2, y+.1, '#dfe9f3', B, 1)
    for s, v in T.items():
        for k in v['poteaux']:
            x, y = next((a, b) for c, a, b in m.COLS if c == k); A = v['A']/2; D.rect(x-A, y-A, x+A, y+A, '#f6f2ea', INK, 1.6, op=.93); D.rect(x-.125, y-.125, x+.125, y+.125, '#0d0f10'); D.t(x+.2, y-.48, s, 13, ACI if k == 'D2' else INK, 600, 'start')
    i = 0
    for s, v in T.items(): D.t(-.9+i*3.6, -1.75, f"{s} : {n(v['A'])} × {n(v['A'])} × {n(v['h'])}", 13, INK, 600, 'start', brut=ds.LANG == 'fr'); i += 1
    D.t(-.9, -2.2, 'Longrines 20 × 40 sur toutes les files. Fond des semelles à -1,50 m.', 12.5, GR, 400, 'start'); axes(D); D.nord(17.2, 7.0); return D
def types():
    import json; return json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resultats_structure.json')))['semelles']['types']
PLANS = {
 'A01-plan-de-masse': (plan_masse, 'A01', 'Plan de masse', 'Terrain de 500 m², reculs, accès, cour', 6.25),
 'A02-plan-rdc': (lambda: plan_niveau(0), 'A02', 'Plan du rez-de-chaussée', 'Logement 1, hall et escalier', 12.5), 'A03-plan-r1': (lambda: plan_niveau(1), 'A03', 'Plan du R+1', 'Logement 2, balcon au sud', 12.5), 'A04-plan-r2': (lambda: plan_niveau(2), 'A04', 'Plan du R+2', 'Logement 3, trappe vers le toit', 12.5),
 'A05-coupe-sejour': (coupe_aa, 'A05', 'Coupe sur le séjour', 'Niveaux, hauteurs, fondations', 16.667), 'A06-coupe-escalier': (coupe_esc, 'A06', 'Coupe sur l’escalier', 'Volées, palier de repos, palier d’arrivée', 16.667),
 'A07-facade-sud': (facade_sud, 'A07', 'Façade sud', 'Côté rue : bois, pierre et claustra', 16.667), 'A08-facade-nord': (facade_nord, 'A08', 'Façade nord', 'Côté cour, casquettes de 0,80 m', 16.667),
 'A10-facades-est-ouest': (facades_cotes, 'A10', 'Façades est et ouest', 'Entrée à l’est, petites fenêtres à l’ouest', 12.5),
 'A09-toit': (toiture, 'A09', 'Plan du toit-terrasse', 'Pentes, descentes, trop-pleins', 16.667), 'S01-coffrage': (coffrage, 'S01', 'Plan de coffrage', 'Plancher haut du rez-de-chaussée et du R+1', 12.5), 'S02-fondations': (lambda: fondations(types()), 'S02', 'Plan de fondations', 'Semelles isolées et longrines', 12.5)}
def sortir(dic, dossier, langues=('fr', 'en'), tr=None, pdf=True):
    """dic : nom de fichier -> (fonction, numéro de planche, titre, sous-titre, échelle en mm par mètre ou None)"""
    import cairosvg, traductions; ds.TR.update(traductions.TR); ds.TR.update(tr or {}); os.makedirs(dossier, exist_ok=True)
    for lg in langues:
        ds.LANG = lg; suf = '' if lg == 'fr' else '-en'
        for k, (f, num, t, s, e) in dic.items():
            D = f(); open(f'{dossier}/{k}{suf}.svg', 'w').write(D.svg(t))
            if pdf: cairosvg.svg2pdf(bytestring=planche(D, num, t, s, e).encode(), write_to=f'{dossier}/{k}{suf}.pdf')
    ds.LANG = 'fr'
    if ds.MANQUE: print('À traduire :', ds.MANQUE)
if __name__ == '__main__': sortir(PLANS, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'plans'))
