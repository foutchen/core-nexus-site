#!/usr/bin/env python3
"""Plans cotés de génie civil (coffrage et ferraillage) des éléments du R+2 de la série Core & Nexus.

Quatre planches SVG (élévation, coupe, vue en plan, vue 3D) et une page :
  public/genie-civil/plans-cotes/index.html, plans/<element>.svg
Bâtiment de la série « Concevoir un R+2 » : trame 3,80 × 4,00 m, poteaux 25 × 25,
poutres 20 × 40, planchers 16+4, semelles isolées. Les sections sont un pré-dimensionnement
pédagogique (hypothèses écrites sur chaque planche), pas une note de calcul d'exécution.
Usage : python3 outils/plans_genie_civil.py   (nécessite cadquery) ; puis outils/menu.py et outils/vivant.py
"""
import os
import re
from pathlib import Path
from html import escape
import cadquery as cq
import dessin_technique as D
from dessin_technique import Planche

SORTIE = Path(__file__).resolve().parent.parent / 'public' / 'genie-civil' / 'plans-cotes'
BETON = (196, 200, 204)
ACIER = (176, 128, 40)
GRIS_SEC = '#EEF0F2'
D.facettes_iso.tol = 0.12      # unités en cm : tessellation plus fine pour les barres


# --- briques 3D (unités : cm) -------------------------------------------------
def barre(a, b, d):
    v = cq.Vector(*b) - cq.Vector(*a)
    return cq.Solid.makeCylinder(d / 2, v.Length, cq.Vector(*a), v.normalized())


def chaine(pts, d):
    """Barre suivant une polyligne (cylindres + sphères aux coudes)."""
    s = [barre(pts[i], pts[i + 1], d) for i in range(len(pts) - 1)]
    return s


def boite(x0, y0, z0, x1, y1, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, cq.Vector(x0, y0, z0))


def compo(solides):
    return cq.Compound.makeCompound(solides)


def cadres_positions(nu0, nu1, premier=5, n_serre=7, e_serre=10, e=15):
    """Cadres resserrés près des appuis puis courants au milieu (symétrique)."""
    g = [nu0 + premier + i * e_serre for i in range(n_serre + 1)]
    d = [nu1 - premier - i * e_serre for i in range(n_serre + 1)]
    x = g[-1] + e
    milieu = []
    while x < d[-1] - e / 2:
        milieu.append(x); x += e
    return g + milieu + d[::-1]


def finir(pl, y_notes, notes, cart, aria):
    pl.note_libre(40, y_notes, notes)
    H = int(y_notes + 17 * len(notes) + 140)
    return pl.svg(H, cart, aria)


# --- 1. Poutre P1 20 × 40 --------------------------------------------------------
def planche_poutre():
    b, h, L, a = 20, 40, 400, 25          # largeur, hauteur, entraxe des poteaux, côté du poteau
    enr, dc, dl, dm = 2.5, 0.6, 1.4, 1.0  # enrobage, Ø cadre, Ø filantes basses, Ø montage
    zi, zs = enr + dc + dl / 2, h - enr - dc - dm / 2
    nu0, nu1 = a / 2, L - a / 2
    xs = cadres_positions(nu0, nu1)
    pl = Planche('Poutre P1 · 20 × 40', '', 1.9, unite='cm')
    # élévation
    E = 'elev'; pl.origine(E, 120, 205, 1.9)
    for xc in (0, L):
        pl.rect(E, xc - a / 2, -45, xc + a / 2, h + 15, ep=1.4, fond=GRIS_SEC)
        pl.axe(E, (xc, -55), (xc, h + 25))
    pl.rect(E, nu0, 0, nu1, h, ep=1.8)
    pl.trait(E, [(nu0, h), (nu1, h)], ep=1.8)
    for x in xs:
        pl.trait(E, [(x, enr), (x, h - enr)], ep=0.9, coul=D.MOUTARDE)
    pl.trait(E, [(4, zi + 12), (4, zi), (L - 4, zi), (L - 4, zi + 12)], ep=2.4, coul=D.MOUTARDE)
    pl.trait(E, [(4, zs - 10), (4, zs), (L - 4, zs), (L - 4, zs - 10)], ep=1.8, coul=D.MOUTARDE)
    pl.cote_h(E, (0, h + 15), (L, h + 15), h + 32, '400 (entraxe des poteaux)')
    pl.cote_h(E, (nu0, 0), (nu1, 0), -62, '375 (portée entre nus)')
    pl.cote_v(E, (L + a / 2, 0), (L + a / 2, h), L + a / 2 + 16)
    pl.cote_h(E, (nu0, h), (xs[0], h), h + 12, '5')
    pl.repere(E, (xs[4], h - enr - 3), (70, -36), '7 cadres e = 10, puis e = 15 au milieu')
    pl.repere(E, (300, zi), (30, 44), '3 HA14 filantes (lit inférieur)')
    pl.repere(E, (250, zs), (40, -26), '2 HA10 de montage')
    pl.coupe(E, (L / 2 + 30, h + 8), (L / 2 + 30, -12), 'A')
    pl.legende(E, L / 2, -92, 'ÉLÉVATION · COFFRAGE ET FERRAILLAGE (1/20)')
    # coupe A-A
    C = 'coupe'; pl.origine(C, 150, 700, 6.0)
    pl.rect(C, 0, 0, b, h, ep=1.8, fond=GRIS_SEC)
    pl.rect(C, enr + dc / 2, enr + dc / 2, b - enr - dc / 2, h - enr - dc / 2, ep=1.6, coul=D.MOUTARDE)
    pl.trait(C, [(b - enr - dc / 2 - 3, h - enr - dc / 2), (b - enr - dc / 2 - 6, h - enr - 4)], ep=1.6, coul=D.MOUTARDE)
    xb = [enr + dc + dl / 2, b / 2, b - enr - dc - dl / 2]
    for x in xb:
        pl.rond(C, (x, zi), dl / 2)
    for x in (enr + dc + dm / 2, b - enr - dc - dm / 2):
        pl.rond(C, (x, zs), dm / 2)
    pl.cote_h(C, (0, 0), (b, 0), -8)
    pl.cote_v(C, (0, 0), (0, h), -8)
    pl.cote_h(C, (b, h), (b - enr, h), h + 7, '2,5')
    pl.repere(C, (b / 2 + 0.5, zi + 0.5), (70, -20), '3 HA14')
    pl.repere(C, (b - enr - dc - dm / 2 + 0.4, zs + 0.3), (60, -22), '2 HA10')
    pl.repere(C, (b - enr - dc / 2, h / 2), (60, 0), 'Cadre HA6')
    pl.legende(C, b / 2, -22, 'COUPE A-A (1/5)')
    # vue 3D : écorché (béton sur une partie seulement)
    acier = []
    xs3 = [x for x in xs if x < nu0 + 70]
    for x in xs3:
        y0, y1, z0, z1 = enr + dc / 2, b - enr - dc / 2, enr + dc / 2, h - enr - dc / 2
        acier += chaine([(x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1), (x, y0, z0)], dc)
    for y in xb:
        acier.append(barre((nu0, y, zi), (nu0 + 70, y, zi), dl))
    for y in (enr + dc + dm / 2, b - enr - dc - dm / 2):
        acier.append(barre((nu0, y, zs), (nu0 + 70, y, zs), dm))
    corps = [(compo(acier), ACIER, 0, False), (boite(nu0 + 70, 0, 0, 150, b, h), BETON, 1)]
    pl.iso('iso', corps, 0, 0, 'VUE 3D ÉCORCHÉE', boite=(430, 450, 975, 830))
    notes = ['Hypothèses : travée de 4,00 m, plancher 16+4 sur une bande de 3,80 m.',
             'G = 18,7 kN/m (plancher, revêtement, poids propre) ; Q = 5,7 kN/m (habitation, 1,5 kN/m²).',
             'ELU : pu = 1,35 G + 1,5 Q = 33,8 kN/m ; M0 = pu·L²/8 = 67,6 kN·m ; en travée continue ≈ 0,8 M0 = 54 kN·m.',
             'BAEL 91, d = 36 cm, fbu = 14,2 MPa : μ = 0,147, z = 33 cm, As = 3,75 cm² → 3 HA14 (4,62 cm²).',
             'Chapeaux sur appuis et vérification de l\'effort tranchant : voir l\'épisode 7 de la série.']
    return finir(pl, 870, notes, [('Projet', 'Série R+2 · épisode 7'), ('Béton', 'C25/30 (fc28 25 MPa)'), ('Acier', 'HA FeE500'),
                                  ('Repère', 'P1'), ('Enrob.', '2,5 cm'), ('Qté', '× 14')],
                 'Plan de coffrage et ferraillage de la poutre P1 20 × 40 : élévation, coupe A-A et vue 3D écorchée')


# --- 2. Poteau 25 × 25 ----------------------------------------------------------
def planche_poteau():
    a, H, hp = 25, 300, 40                 # côté, hauteur d'étage, hauteur de la poutre
    enr, dc, dl = 2.5, 0.6, 1.2
    c = enr + dc + dl / 2                  # axe des barres depuis la face
    zs = cadres_positions(0, H - hp, premier=5, n_serre=3, e_serre=10, e=15)
    pl = Planche('Poteau P · 25 × 25', '', 1.55, unite='cm')
    E = 'elev'; pl.origine(E, 150, 620, 1.55)
    pl.rect(E, -60, -20, 60, 0, ep=1.2, fond=GRIS_SEC)                      # plancher bas
    pl.rect(E, -60, H - hp, 60, H, ep=1.2, fond=GRIS_SEC)                   # poutre et plancher haut
    pl.rect(E, 0, 0, a, H - hp, ep=1.8)
    pl.axe(E, (a / 2, -30), (a / 2, H + 70))
    for z in zs:
        pl.trait(E, [(enr, z), (a - enr, z)], ep=0.9, coul=D.MOUTARDE)
    for x in (c, a - c):
        pl.trait(E, [(x, -18), (x, H + 50)], ep=2.2, coul=D.MOUTARDE)
    pl.cote_v(E, (0, 0), (0, H - hp), -45, '260 (hauteur libre)')
    pl.cote_v(E, (60, 0), (60, H), 78, '300 (étage)')
    pl.cote_v(E, (a, H), (a, H + 50), a + 30, '50')
    pl.cote_h(E, (0, 0), (a, 0), -40)
    pl.repere(E, (a - c, H + 30), (50, -10), 'Attentes : recouvrement 50 cm (40 Ø)')
    pl.repere(E, (a - enr, zs[6]), (80, -10), 'Cadres HA6 e = 15 (e = 10 en pied)')
    pl.coupe(E, (-10, 150), (a + 10, 150), 'B')
    pl.legende(E, a / 2, -52, 'ÉLÉVATION (1/50)')
    C = 'coupe'; pl.origine(C, 420, 300, 8.0)
    pl.rect(C, 0, 0, a, a, ep=1.8, fond=GRIS_SEC)
    pl.rect(C, enr + dc / 2, enr + dc / 2, a - enr - dc / 2, a - enr - dc / 2, ep=1.6, coul=D.MOUTARDE)
    for x in (c, a - c):
        for y in (c, a - c):
            pl.rond(C, (x, y), dl / 2)
    pl.cote_h(C, (0, 0), (a, 0), -7)
    pl.cote_v(C, (0, 0), (0, a), -7)
    pl.cote_h(C, (a - enr, a), (a, a), a + 6, '2,5')
    pl.repere(C, (a - c + 0.4, a - c + 0.4), (60, -40), '4 HA12 (4,52 cm²)')
    pl.repere(C, (enr + dc / 2, a / 2), (-40, 90), 'Cadre HA6')
    pl.legende(C, a / 2, -18, 'COUPE B-B (1/5)')
    acier = []
    for z in [z for z in zs if 70 < z < 160]:
        p0, p1 = enr + dc / 2, a - enr - dc / 2
        acier += chaine([(p0, p0, z), (p1, p0, z), (p1, p1, z), (p0, p1, z), (p0, p0, z)], dc)
    for x in (c, a - c):
        for y in (c, a - c):
            acier.append(barre((x, y, 70), (x, y, 170), dl))
    corps = [(boite(0, 0, 0, a, a, 70), BETON, 0), (compo(acier), ACIER, 1, False)]
    pl.iso('iso', corps, 0, 0, 'VUE 3D ÉCORCHÉE', boite=(700, 140, 975, 620))
    notes = ['Hypothèses : poteau du rez-de-chaussée, effort Nu ≈ 0,68 MN (3 niveaux, surface reprise 3,80 × 4,00 m).',
             'Longueur de flambement lf = 0,7 × 3,00 = 2,10 m ; élancement λ = lf·√12 / a = 29 ; α = 0,75.',
             'BAEL 91 : α·Br·fc28 / 1,35 = 0,73 MN ≥ 0,68 MN : le béton suffit, on met l\'acier minimal.',
             'Amin = max(4 cm² par mètre de périmètre ; 0,2 % de la section) = 4 cm² → 4 HA12 (4,52 cm²).',
             'Cadres : e ≤ min(15 Øl = 18 cm ; 40 cm ; a + 10 = 35 cm) → e = 15 cm. Détail : épisode 8.']
    return finir(pl, 780, notes, [('Projet', 'Série R+2 · épisode 8'), ('Béton', 'C25/30 (fc28 25 MPa)'), ('Acier', 'HA FeE500'),
                                  ('Repère', 'P-RDC'), ('Enrob.', '2,5 cm'), ('Qté', '× 15')],
                 'Plan de coffrage et ferraillage du poteau 25 × 25 : élévation, coupe B-B et vue 3D écorchée')


# --- 3. Semelle isolée S1 150 × 150 × 35 ------------------------------------------
def planche_semelle():
    B, hs, a, pr = 150, 35, 25, 5
    enr, d = 5, 1.2
    n = 8
    pas = (B - 2 * enr - d) / (n - 1)
    ys = [enr + d / 2 + i * pas for i in range(n)]
    pl = Planche('Semelle isolée S1 · 150 × 150', '', 2.4, unite='cm')
    # vue en plan (origine au coin)
    P_ = 'plan'; pl.origine(P_, 110, 470, 2.4)
    pl.rect(P_, 0, 0, B, B, ep=1.8)
    pl.rect(P_, -pr, -pr, B + pr, B + pr, ep=0.8, tirets='5 3')
    pl.rect(P_, (B - a) / 2, (B - a) / 2, (B + a) / 2, (B + a) / 2, ep=1.6, fond=GRIS_SEC)
    for y in ys:
        pl.trait(P_, [(enr, y), (B - enr, y)], ep=1.6, coul=D.MOUTARDE)
        pl.trait(P_, [(y, enr), (y, B - enr)], ep=1.6, coul=D.MOUTARDE)
    pl.axe(P_, (B / 2, -15), (B / 2, B + 15)); pl.axe(P_, (-15, B / 2), (B + 15, B / 2))
    pl.cote_h(P_, (0, B), (B, B), B + 16)
    pl.cote_v(P_, (0, 0), (0, B), -16)
    pl.cote_h(P_, ((B - a) / 2, 0), ((B + a) / 2, 0), -14, '25')
    pl.repere(P_, (B - 5, ys[6]), (30, -90), '8 HA12 e = 20 (2 sens)')
    pl.coupe(P_, (-20, B / 2 - 10), (B + 20, B / 2 - 10), 'C')
    pl.legende(P_, B / 2, -60, 'VUE EN PLAN (1/25)')
    # coupe C-C (x horizontal, z vertical, origine coin bas de la semelle)
    C = 'coupe'; pl.origine(C, 560, 470, 2.4)
    pl.rect(C, -pr, -pr, B + pr, 0, ep=1.0, fond='#F4EAD0')
    pl.rect(C, 0, 0, B, hs, ep=1.8, fond=GRIS_SEC)
    pl.rect(C, (B - a) / 2, hs, (B + a) / 2, hs + 60, ep=1.8, fond=GRIS_SEC)
    z1, z2 = enr + d / 2, enr + 1.5 * d
    pl.trait(C, [(enr, z1 + 12), (enr, z1), (B - enr, z1), (B - enr, z1 + 12)], ep=1.8, coul=D.MOUTARDE)
    for y in ys:
        pl.rond(C, (y, z2), d / 2)
    c = 2.5 + 0.6 + 0.6
    for x in ((B - a) / 2 + c, (B + a) / 2 - c):
        sg = -1 if x < B / 2 else 1
        pl.trait(C, [(x + sg * 20, z2 + d), (x, z2 + d), (x, hs + 60)], ep=2.0, coul=D.MOUTARDE)
    pl.cote_v(C, (B, 0), (B, hs), B + 14)
    pl.cote_v(C, (B, -pr), (B, 0), B + 28, '5')
    pl.cote_h(C, (0, -pr), (B, -pr), -16)
    pl.cote_v(C, (0, 0), (0, z1), -10, '5')
    pl.repere(C, ((B + a) / 2 - c, hs + 40), (40, -30), 'Attentes du poteau 4 HA12, retour 20')
    pl.repere(C, (B - 22, -2.5), (-170, 80), 'Béton de propreté 5 cm')
    pl.repere(C, (ys[1], z2 + 0.6), (-40, 58), 'Deux nappes croisées HA12')
    pl.legende(C, B / 2, -60, 'COUPE C-C (1/25)')
    # vue 3D écorchée : propreté, semelle à moitié, nappes, attentes
    acier = []
    for y in ys:
        if y < B / 2:
            acier.append(barre((enr, y, z1), (B - enr, y, z1), d))
        acier.append(barre((y, enr, z2), (y, B / 2, z2), d))
    for x in ((B - a) / 2 + c, (B + a) / 2 - c):
        for y in ((B - a) / 2 + c, (B + a) / 2 - c):
            sx = -1 if x < B / 2 else 1
            if y < B / 2:
                acier += chaine([(x + sx * 20, y, z2 + d), (x, y, z2 + d), (x, y, hs + 80)], d)
            else:
                acier.append(barre((x, y, hs), (x, y, hs + 80), d))
    corps = [(boite(-pr, -pr, -pr, B + pr, B + pr, 0), (214, 196, 150), 0),
             (boite((B - a) / 2, B / 2, hs, (B + a) / 2, (B + a) / 2, hs + 30), BETON, 1),
             (boite(0, B / 2, 0, B, B, hs), BETON, 1), (compo(acier), ACIER, 2, False)]
    pl.iso('iso', corps, 0, 0, 'VUE 3D ÉCORCHÉE', boite=(240, 640, 760, 960))
    notes = ['Hypothèses : effort normal en pied de poteau 0,50 MN à l\'ELS (0,68 MN à l\'ELU), sol sableux admissible 0,22 MPa.',
             'Surface : A = 0,50 / 0,22 = 2,27 m² → semelle carrée 1,50 × 1,50 m (2,25 m², à 1 % près).',
             'Hauteur (méthode des bielles, BAEL 91) : d ≥ (B − a) / 4 = 31 cm → h = 35 cm, d = 30 cm.',
             'Acier par sens : As = Nu (B − a) / (8 d fsu) = 0,68 × 1,25 / (8 × 0,30 × 435) = 8,1 cm² → 8 HA12 (9,05 cm²).',
             'Contrainte du sol à confirmer par une étude géotechnique avant toute exécution. Détail : épisode 9.']
    return finir(pl, 1000, notes, [('Projet', 'Série R+2 · épisode 9'), ('Béton', 'C25/30 (fc28 25 MPa)'), ('Acier', 'HA FeE500'),
                                  ('Repère', 'S1'), ('Enrob.', '5 cm'), ('Qté', '× 15')],
                 'Plan de coffrage et ferraillage de la semelle isolée S1 : vue en plan, coupe C-C et vue 3D écorchée')


# --- 4. Plancher à corps creux 16+4 ------------------------------------------------
def planche_plancher():
    e, ht, tb = 60, 16, 4                 # entraxe des poutrelles, hauteur hourdis, table de compression
    pl = Planche('Plancher à corps creux 16+4', '', 5.0, unite='cm')
    C = 'coupe'; pl.origine(C, 200, 230, 5.0)
    xs = [0, e, 2 * e]

    def poutrelle(x):
        return [(x - 6, 0), (x + 6, 0), (x + 6, 4), (x + 3, 4), (x + 3, ht), (x - 3, ht), (x - 3, 4), (x - 6, 4)]
    for x in xs:
        pl.trait(C, poutrelle(x), ep=1.6, ferme=True)
    for x0 in (0, e):
        g, d_ = x0 + 6, x0 + e - 6
        pl.trait(C, [(g - 2.5, 4), (d_ + 2.5, 4), (d_ + 2.5, 5), (d_ - 0.5, ht), (g + 0.5, ht), (g - 2.5, 5)], ep=1.4, ferme=True)
        for i in range(3):
            xa = g + 3 + i * (d_ - g - 6) / 3 + 1
            pl.rect(C, xa, 6.5, xa + (d_ - g - 6) / 3 - 2, ht - 2.5, ep=0.8)
    pl.rect(C, -10, ht, 2 * e + 10, ht + tb, ep=1.8, fond=GRIS_SEC)
    pl.trait(C, [(-8, ht + 2), (2 * e + 8, ht + 2)], ep=1.4, coul=D.MOUTARDE, tirets='10 4')
    for x in xs:
        pl.rond(C, (x - 3, 1.6), 0.5); pl.rond(C, (x + 3, 1.6), 0.5); pl.rond(C, (x, ht + 1), 0.5)
    pl.cote_h(C, (0, 0), (e, 0), -9, '60 (entraxe)')
    pl.cote_h(C, (e, 0), (2 * e, 0), -9, '60')
    pl.cote_v(C, (2 * e + 10, 0), (2 * e + 10, ht), 2 * e + 18, '16')
    pl.cote_v(C, (2 * e + 10, ht), (2 * e + 10, ht + tb), 2 * e + 18, '4')
    pl.cote_h(C, (e - 6, 0), (e + 6, 0), -18, '12')
    pl.repere(C, (112, ht + 2), (30, -78), 'TS Ø5 maille 20 × 20')
    pl.repere(C, (e + 3, 12), (60, -40), 'Poutrelle (talon 12 × 4)')
    pl.repere(C, (30, 12), (90, -70), 'Entrevous (hourdis) de 16')
    pl.repere(C, (5, ht + 3.5), (25, -70), 'Table de compression 4 cm')
    pl.legende(C, e, -32, 'COUPE TRANSVERSALE (1/5)')
    # 3D : un panneau de 2 entraxes sur 80 cm, table coupée pour voir les hourdis
    Lp = 80
    sol_av, sol_ar = [], []
    for x in xs:
        for (y0, y1, lst) in ((0, 40, sol_av), (40, Lp, sol_ar)):
            lst.append(boite(x - 6, y0, 0, x + 6, y1, 4)); lst.append(boite(x - 3, y0, 4, x + 3, y1, ht))
    hourdis, hourdis_ar = [], []
    for x0 in (0, e):
        for k in range(4):
            y0 = k * 20
            blk = boite(x0 + 6.5, y0 + 0.4, 4, x0 + e - 6.5, y0 + 19.6, ht)
            for i in range(3):
                xa = x0 + 9 + i * 14.3
                blk = blk.cut(boite(xa, y0 - 1, 6.5, xa + 11.5, y0 + 21, ht - 2.5))
            (hourdis if k < 2 else hourdis_ar).append(blk)
    table = boite(-6, 40, ht, 2 * e + 6, Lp, ht + tb)
    ts = [barre((-4, y, ht + 1.5), (2 * e + 4, y, ht + 1.5), 0.5) for y in range(2, 40, 20)]
    ts += [barre((x, 2, ht + 1.5), (x, 40, ht + 1.5), 0.5) for x in range(0, 2 * e + 1, 20)]
    corps = [(compo(sol_ar), (170, 176, 182), 0), (compo(hourdis_ar), (196, 150, 120), 0), (table, BETON, 1),
             (compo(sol_av), (170, 176, 182), 2), (compo(hourdis), (196, 150, 120), 2), (compo(ts), ACIER, 3, False)]
    pl.iso('iso', corps, 0, 0, 'VUE 3D (TABLE COUPÉE POUR VOIR LES ENTREVOUS)', boite=(200, 440, 800, 780))
    notes = ['Plancher le plus courant en Afrique centrale : des poutrelles posées tous les 60 cm, des entrevous',
             '(hourdis) en béton ou en terre cuite qui servent de coffrage perdu, puis une table de béton coulée en place.',
             'Hauteur totale 16 + 4 = 20 cm, adaptée à des portées de 4 à 5 m (règle : h ≥ L / 22,5 = 400 / 22,5 = 18 cm).',
             'Poids propre ≈ 2,85 kN/m² ; avec chape et carrelage ≈ 4,4 kN/m². Les poutrelles portent dans le sens de la plus',
             'petite portée (3,80 m) et s\'appuient sur les poutres P1. Détail : épisode 6 de la série.']
    return finir(pl, 810, notes, [('Projet', 'Série R+2 · épisode 6'), ('Table', 'C25/30, 4 cm'), ('Entraxe', '60 cm'),
                                  ('Repère', 'PL1'), ('Hauteur', '20 cm'), ('Portée', '3,80 m')],
                 'Coupe cotée du plancher à corps creux 16+4 et vue 3D')


PLANCHES = [
    dict(slug='poutre-20x40', no='P1', titre='Poutre 20 × 40', f=planche_poutre, pc='#2F5D8A', ep=7,
         resume="La poutre porte le plancher et renvoie sa charge aux poteaux. Le plan montre le coffrage (le béton) et le ferraillage : trois barres de 14 mm en bas, là où la poutre est tendue, et des cadres plus serrés près des appuis, là où l'effort tranchant est le plus fort.",
         lire="Sur l'élévation, les cadres sont espacés de 10 cm près des poteaux puis de 15 cm au milieu. La coupe A-A montre la section telle qu'on la verrait en sciant la poutre : les trois barres du bas, les deux barres de montage en haut, le cadre qui les tient, à 2,5 cm du bord."),
    dict(slug='poteau-25x25', no='P', titre='Poteau 25 × 25', f=planche_poteau, pc='#6A4C93', ep=8,
         resume="Le poteau descend les charges d'un étage à l'autre. Il est surtout comprimé : le béton travaille, l'acier évite le flambement et tient le béton. Les barres dépassent en haut pour se recouvrir avec celles du poteau de l'étage supérieur.",
         lire="Le calcul montre que le béton suffit : on met l'acier minimal réglementaire, 4 barres de 12 mm. Les cadres, tous les 15 cm, empêchent ces barres de flamber vers l'extérieur sous la compression."),
    dict(slug='semelle-isolee', no='S1', titre='Semelle isolée 150 × 150', f=planche_semelle, pc='#6B6A1E', ep=9,
         resume="La semelle répartit la charge du poteau sur le sol. Plus le sol est faible, plus elle est grande. Elle est armée par deux nappes de barres croisées en fond, car sous la charge elle fléchit comme une assiette retournée.",
         lire="La vue en plan donne les dimensions et l'espacement des barres ; la coupe C-C montre la hauteur, le béton de propreté qui protège les armatures de la terre, et les attentes du poteau qui descendent jusqu'au fond avec un retour."),
    dict(slug='plancher-16-4', no='PL1', titre='Plancher à corps creux 16+4', f=planche_plancher, pc='#A2492F', ep=6,
         resume="Le plancher le plus utilisé en Afrique centrale : poutrelles préfabriquées, entrevous qui servent de coffrage, table de compression coulée sur place. Léger, rapide, sans grand coffrage.",
         lire="La coupe est faite perpendiculairement aux poutrelles. Les entrevous reposent sur les talons des poutrelles ; la table de 4 cm, armée d'un treillis soudé, solidarise le tout et répartit les charges."),
]


def page():
    titre = 'Plans cotés de génie civil : coffrage et ferraillage du R+2'
    desc = "Plans de coffrage et de ferraillage cotés, en 2D et en 3D, des éléments d'un petit immeuble R+2 : poutre, poteau, semelle et plancher, avec les hypothèses de calcul."
    idx = ''.join(f'<a href="#{p["slug"]}" style="--pc:{p["pc"]}"><span class="t">Repère {p["no"]}</span><b>{escape(p["titre"])}</b>'
                  f'<span class="d">Série R+2, épisode {p["ep"]}</span></a>' for p in PLANCHES)
    arts = ''.join(f'''<article class="part" id="{p['slug']}" style="--pc:{p['pc']}"><p class="kick">Repère {p['no']}</p><h2>{escape(p['titre'])}</h2>
<p>{escape(p['resume'])}</p>
<figure class="plan"><button type="button" class="zoom" data-grand="/genie-civil/plans-cotes/plans/{p['slug']}.svg"><img src="plans/{p['slug']}.svg" alt="Plan coté : {escape(p['titre'])}" loading="lazy" decoding="async"></button>
<figcaption>Coffrage en noir, armatures en moutarde, cotes en centimètres. Touchez le plan pour l'ouvrir en grand.</figcaption></figure>
<div class="fx"><span>Comment le lire</span><b>{escape(p['lire'])}</b></div>
<div class="dl"><a class="b" href="/serie-r-plus-2/">L'épisode {p['ep']} de la série R+2</a></div></article>''' for p in PLANCHES)
    css = open(Path(__file__).with_name('page_plans3d.py'), encoding='utf-8').read().split("CSS = '''")[1].split("'''")[0]
    return f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{escape(titre)} · Core &amp; Nexus</title>
<meta name="description" content="{escape(desc)}">
<link rel="icon" href="/logo.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Core &amp; Nexus">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{escape(titre)} · Core &amp; Nexus">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="https://core-nexus-tkzi.onrender.com/genie-civil/plans-cotes/">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#2F5D8A">
<link rel="stylesheet" href="/concepts/concepts.css">
<link rel="stylesheet" href="/concepts/serie.css">
<link rel="stylesheet" href="/atelier/atelier.css">
<style>:root{{--c:#2F5D8A;--ct:#E3ECF5}}
{css}</style></head><body>
<div class="top"><div class="wrap"><a class="brand" href="/"><img src="/logo.png" alt="">Core &amp; Nexus</a><a class="crumb" href="/genie-civil/">Génie civil et structures</a><a class="join" href="/#rejoindre">Rejoindre le groupe</a></div></div>
<header class="hero"><div class="wrap"><div><p class="kick">Génie civil et structures · Pôle 01</p><h1>Plans cotés : coffrage et ferraillage</h1><p class="q">Ce que le chef de chantier a sous les yeux</p>
<p class="lede">Les quatre éléments porteurs du petit immeuble de la série « Concevoir un R+2 », dessinés comme un bureau d'études les livre au chantier : élévation, coupes, vue en plan, vue 3D, et le calcul qui justifie chaque section.</p>
<div class="idx">{idx}</div></div></div></header>
<main>
<section class="blk"><div class="wrap"><div class="col"><h2>Lire un plan de béton armé</h2>
<ul class="lire"><li>Le <b>plan de coffrage</b> donne la forme du béton : c'est le moule que le coffreur construit. Le <b>plan de ferraillage</b> donne les barres d'acier à placer dedans.</li>
<li>« <b>3 HA14</b> » veut dire trois barres à haute adhérence de 14 mm de diamètre. « <b>e = 15</b> » est l'espacement, en centimètres.</li>
<li>L'<b>enrobage</b> est l'épaisseur de béton entre la barre et l'air (ou la terre) : il protège l'acier de la rouille et du feu.</li>
<li>Un <b>trait de coupe</b> (A, B, C) indique où l'on « scie » l'élément pour dessiner la coupe, et dans quel sens on la regarde.</li></ul>
<div class="warn"><b>Exemple pédagogique.</b> Ces sections sont un pré-dimensionnement réaliste pour le bâtiment de la série, avec les hypothèses écrites sur chaque plan. Un vrai chantier demande une note de calcul complète et une étude de sol, signées par un ingénieur.</div></div></div></section>
<section class="blk p"><div class="wrap">{arts}</div></section>
<section class="blk"><div class="wrap"><div class="col"><h2>Références</h2><ul class="lire">
<li>Règles BAEL 91 révisées 99 : calcul du béton armé aux états limites (méthode utilisée dans les notes de calcul de ces plans).</li>
<li>Eurocode 2 (NF EN 1992-1-1) : le règlement européen qui remplace le BAEL, comparé dans les épisodes 7 à 9 de la série.</li>
<li>NF EN ISO 3766 : représentation simplifiée des armatures de béton sur les dessins.</li></ul></div>
<div class="btns"><a class="b i" href="/serie-r-plus-2/">La série R+2</a><a class="b" href="/genie-civil/">Génie civil et structures</a><a class="b" href="/mecanique/plans-impression-3d/">Plans de pièces à imprimer</a></div></div></section>
</main>
<footer><div class="wrap">Core &amp; Nexus · Engineering Community · <a href="/">Accueil</a> · <a href="/genie-civil/">Génie civil</a> · <a href="/serie-r-plus-2/">Série R+2</a></div></footer>
<script src="/concepts/serie.js" defer></script>
</body></html>'''


BLOC = {
    'fr': ('<!--PLANS-GC--><a href="/genie-civil/plans-cotes/" style="display:block;text-decoration:none;color:#111418;background:#fff;'
           'border:2px solid #111418;border-left:10px solid #2F5D8A;border-radius:16px;padding:16px 18px;margin:0 0 30px">'
           '<span style="display:inline-block;background:#2F5D8A;color:#fff;font-weight:600;font-size:13px;padding:3px 11px;border-radius:999px">En ligne</span>'
           '<b style="display:block;font-size:21px;margin:8px 0 4px">Plans cotés : coffrage et ferraillage du R+2</b>'
           '<span style="color:#45505B">Poutre, poteau, semelle et plancher, en 2D et en 3D, avec le calcul qui justifie chaque section.</span></a><!--/PLANS-GC-->'),
    'en': ('<!--PLANS-GC--><a href="/genie-civil/plans-cotes/" style="display:block;text-decoration:none;color:#111418;background:#fff;'
           'border:2px solid #111418;border-left:10px solid #2F5D8A;border-radius:16px;padding:16px 18px;margin:0 0 30px">'
           '<span style="display:inline-block;background:#2F5D8A;color:#fff;font-weight:600;font-size:13px;padding:3px 11px;border-radius:999px">Online</span>'
           '<b style="display:block;font-size:21px;margin:8px 0 4px">Dimensioned drawings: formwork and reinforcement of the R+2 building</b>'
           '<span style="color:#45505B">Beam, column, footing and floor, in 2D and 3D, with the calculation behind each section (page in French).</span></a><!--/PLANS-GC-->'),
}


def bloc_rubrique():
    """Encadré « Plans cotés » en tête de la page /genie-civil/ (idempotent)."""
    racine = SORTIE.parent.parent
    for lang, f in (('fr', racine / 'genie-civil' / 'index.html'), ('en', racine / 'en' / 'genie-civil' / 'index.html')):
        if not f.exists():
            continue
        t = f.read_text(encoding='utf-8')
        t = re.sub(r'<!--PLANS-GC-->.*?<!--/PLANS-GC-->', '', t, flags=re.S)
        t = t.replace('<main><div class="w">', '<main><div class="w">' + BLOC[lang], 1)
        f.write_text(t, encoding='utf-8')
        print('ok bloc', f.relative_to(racine))


def main(seulement=None):
    (SORTIE / 'plans').mkdir(parents=True, exist_ok=True)
    for p in PLANCHES:
        if seulement and p['slug'] != seulement:
            continue
        svg = p['f']()
        (SORTIE / 'plans' / f'{p["slug"]}.svg').write_text(svg, encoding='utf-8')
        print('ok', p['slug'], f'{len(svg) // 1024} Ko')
    if not seulement:
        (SORTIE / 'index.html').write_text(page(), encoding='utf-8')
        print('ok page')
        bloc_rubrique()


if __name__ == '__main__':
    import sys
    main(sys.argv[1] if len(sys.argv) > 1 else None)
