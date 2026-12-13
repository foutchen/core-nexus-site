#!/usr/bin/env python3
"""Planches cotées (SVG) et fichiers 3D (STL, STEP) des pièces à imprimer de l'atelier.

Écrit dans public/mecanique/plans-impression-3d/ : plans/<piece>.svg et fichiers/<piece>-*.stl|step.
La page HTML est écrite par outils/page_plans3d.py.
Usage : python3 outils/plans3d.py   (nécessite cadquery)
"""
from pathlib import Path
import cadquery as cq
import pieces3d as P
from dessin_technique import Planche, projeter, bornes

SORTIE = Path(__file__).resolve().parent.parent / 'public' / 'mecanique' / 'plans-impression-3d'
MOUT = (214, 170, 72)
GRIS = (150, 165, 180)


def vues(shape):
    return {v: projeter(shape, v) for v in ('face', 'dessus', 'gauche')}


def placer_trois(pl, shape, x0, y0, gap=120, leg=True):
    """Place face (haut gauche), dessus (dessous), gauche (à droite). Renvoie les bornes px."""
    V = vues(shape)
    s = pl.s
    bf = bornes(V['face'][0]); bd = bornes(V['dessus'][0]); bg = bornes(V['gauche'][0])
    ox = x0 - s * bf[0]
    oy_face = y0 + s * bf[3]
    pl.placer('face', *V['face'], ox, oy_face, 'VUE DE FACE' if leg else None)
    y_bas_face = oy_face - s * bf[1]
    oy_dessus = y_bas_face + gap + s * bd[3]
    pl.placer('dessus', *V['dessus'], ox, oy_dessus, 'VUE DE DESSUS' if leg else None)
    x_droite_face = ox + s * bf[2]
    oxg = x_droite_face + gap - s * bg[0]
    pl.placer('gauche', *V['gauche'], oxg, oy_face, 'VUE DE GAUCHE' if leg else None)
    return dict(face=bf, dessus=bd, gauche=bg, bas=oy_dessus - s * bd[1], droite=oxg + s * bg[2],
                droite_dessus=ox + s * bd[2], bas_gauche=oy_face - s * bg[1], haut_dessus=oy_dessus - s * bd[3])


def iso_auto(pl, b, corps, legende):
    """Vue 3D dans la place libre à droite de la vue de dessus (ou dessous si trop étroit)."""
    x0, y0 = b['droite_dessus'] + 80, max(b['bas_gauche'] + 80, b['haut_dessus'] - 20)
    if pl.W - 30 - x0 >= 300:
        y1 = max(b['bas'] + 40, y0 + 330)
        pl.iso('iso', corps, 0, 0, legende, boite=(x0, y0, pl.W - 30, y1))
        b['bas_iso'] = y1
    else:
        y0 = b['bas'] + 90
        pl.iso('iso', corps, 0, 0, legende, boite=(160, y0, pl.W - 160, y0 + 380))
        b['bas_iso'] = y0 + 380


def notes_auto(pl, b, lignes):
    """Notes sous les vues, à gauche ; renvoie la hauteur totale de la planche."""
    y = max(b['bas'] + 95, b.get('bas_iso', 0) + 20)
    pl.note_libre(40, y, lignes)
    return int(y + 22 * len(lignes) + 140)


def planche_support():
    d = P.support_servo(); s = d['corps'][0][1]
    pl = Planche('Support de servo MG996R', '', 4.2)
    b = placer_trois(pl, s, 90, 70)
    L, l, e, H, pied = d['L'], d['l'], d['e'], d['H'], d['pied']
    # face : x = X, y = Z
    pl.cote_h('face', (-L / 2, H + e), (L / 2, H + e), H + e + 9)
    pl.cote_v('face', (-L / 2, 0), (-L / 2, H + e), -L / 2 - 9)
    pl.cote_v('face', (L / 2, H), (L / 2, H + e), L / 2 + 8)
    # dessus : x = X, y = Y
    pl.cote_h('dessus', (-d['dec_l'] / 2, d['dec_w'] / 2), (d['dec_l'] / 2, d['dec_w'] / 2), l / 2 + pied + 8, '41 (servo 40,3)')
    pl.cote_h('dessus', (-22, -l / 2 - pied / 2), (22, -l / 2 - pied / 2), -l / 2 - pied - 9)
    pl.cote_v('dessus', (-L / 2, -l / 2 - pied), (-L / 2, l / 2 + pied), -L / 2 - 9)
    pl.cote_v('dessus', (d['dec_l'] / 2, -d['dec_w'] / 2), (d['dec_l'] / 2, d['dec_w'] / 2), L / 2 + 9, '20,6')
    pl.repere('dessus', (24.5, 5), (60, -70), '4 oblongs 3,2 × 5,2')
    pl.repere('dessus', (22 + 2.25 * 0.7, -l / 2 - pied / 2 - 2.25 * 0.7), (40, 34), '4 × Ø4,5')
    pl.croix('dessus', (-22, -l / 2 - pied / 2), 2.25); pl.croix('dessus', (22, -l / 2 - pied / 2), 2.25)
    # gauche : x = -Y, y = Z
    pl.cote_h('gauche', (-(l / 2 + pied), 0), (l / 2 + pied, 0), -9)
    pl.cote_h('gauche', (-(l / 2 - e), H), (l / 2 - e, H), H + e + 9, '24 (corps 20)')
    pl.cote_v('gauche', (l / 2 + pied, 0), (l / 2 + pied, e), l / 2 + pied + 8)
    # iso
    iso_auto(pl, b, [(s, MOUT)], 'VUE 3D')
    H_px = notes_auto(pl, b, [
        'Impression : PLA ou PETG, platine à plat sur le plateau, sans support.',
        'Couches 0,2 mm, 4 périmètres, remplissage 40 % (pièce qui travaille).',
        'Jeu de 0,3 mm par côté autour du servo : à ajuster selon votre imprimante.'])
    return pl.svg(H_px, [('Projet', 'M1 vanne, M3 bras robot'), ('Matière', 'PLA ou PETG'), ('Quantité', '1 par servo'),
                         ('Pièce', 'S-01'), ('Masse', f'≈ {s.Volume() * 1.24 / 1000 * 0.6:.0f} g'), ('Vis', 'M4 × 12')],
                  'Plan coté du support de servo MG996R : vues de face, de dessus, de gauche et vue 3D'), d


def planche_boitier():
    d = P.boitier_meteo(); s, c = d['corps'][0][1], d['corps'][1][1]
    pl = Planche('Boîtier de la station météo', '', 4.3)
    b = placer_trois(pl, s, 110, 90, gap=150)
    L, W, H, ep, xcl, xc = d['L'], d['W'], d['H'], d['ep'], d['xcl'], d['xc']
    pl.cote_h('face', (-L / 2, H), (L / 2, H), H + 10)
    pl.cote_v('face', (-L / 2, 0), (-L / 2, H), -L / 2 - 10)
    pl.cote_h('face', (xc - 7, 8), (xc + 7, 8), -10, '14')
    pl.repere('face', (xc - 7, 23), (-70, -28), '4 fentes 14 × 2, pas de 5')
    pl.cote_h('dessus', (-L / 2, -W / 2), (xcl, -W / 2), -W / 2 - 10, '70 (ESP32)')
    pl.cote_h('dessus', (xcl, -W / 2), (L / 2, -W / 2), -W / 2 - 10, '20')
    pl.cote_v('dessus', (L / 2, -W / 2), (L / 2, W / 2), L / 2 + 10)
    pl.repere('dessus', (-30 + 1.2, 1.2), (30, -40), '2 × Ø3,5 (fixation)')
    pl.cote_h('dessus', (-30, 0), (0, 0), -8, '30')
    pl.cote_h('gauche', (-6, 6), (6, 6), -10, '12')
    pl.cote_v('gauche', (6, 6), (6, 13), W / 2 + 10, '7')
    pl.cote_v('gauche', (-W / 2, 0), (-W / 2, 6), -W / 2 - 10, '6')
    pl.repere('gauche', (-6, 13), (-40, -45), 'Passage USB')
    iso_auto(pl, b, [(s, MOUT), (c.translate(cq.Vector(0, 0, H + 26)), GRIS)], 'VUE 3D ÉCLATÉE')
    H_px = notes_auto(pl, b, [
        'Deux compartiments : la chaleur de l\'ESP32 fausserait la température.',
        'Le capteur BME280 est dans le petit compartiment, aéré par 12 fentes',
        'sur les côtés et 3 au fond. Couvercle à emboîter (jeu 0,2 mm).',
        'Impression : PETG ou ASA à l\'extérieur (le PLA ramollit au soleil).'])
    return pl.svg(H_px, [('Projet', 'E1 station météo'), ('Matière', 'PETG ou ASA'), ('Quantité', '1 + couvercle'),
                         ('Pièce', 'B-01'), ('Paroi', '2 mm'), ('Carte', 'ESP32 DevKit')],
                  'Plan coté du boîtier de la station météo : vues de face, de dessus, de gauche et vue 3D éclatée'), d


def planche_vanne():
    d = P.vanne_guillotine(); demi, lame, autre = (x[1] for x in d['corps'])
    pl = Planche('Vanne à guillotine Ø100', '', 3.0)
    b = placer_trois(pl, demi, 90, 90, gap=130)
    A, Hh, Hb, t, Dint, Dext, Lemb = d['A'], d['Hh'], d['Hb'], d['t'], d['Dint'], d['Dext'], d['Lemb']
    pl.cote_h('face', (-A, Hh), (A, Hh), Hh + 12)
    pl.cote_v('face', (-A, -Hb), (-A, Hh), -A - 12)
    pl.cote_h('face', (-63, -61), (63, -61), -Hb - 14, '126')
    pl.cote_v('face', (A, -61), (A, 63), A + 12, '124')
    pl.repere('face', (-Dint / 2 * 0.707, Dint / 2 * 0.707), (40, 60), 'Ø95 (passage d\'air)')
    pl.repere('face', (63 + 1.6, 63 + 1.6), (40, -22), '4 × Ø4,5')
    pl.croix('face', (0, 0), Dint / 2)
    pl.cote_h('dessus', (-Dext / 2, t + Lemb), (Dext / 2, t + Lemb), t + Lemb + 12, 'Ø100')
    pl.cote_h('dessus', (-d['poche_l'] / 2, 0), (d['poche_l'] / 2, 0), -14, '110,4 (logement de lame)')
    pl.cote_h('gauche', (0, Hh), (-t, Hh), Hh + 12, '8')
    pl.cote_h('gauche', (0, -Hb), (-(t + Lemb), -Hb), -Hb - 14, '38')
    pl.repere('gauche', (-0.9, 20), (40, -40), 'Logement de lame, prof. 1,8')
    # vue 3D éclatée : demi-corps, lame, second demi-corps
    corps = [(demi.translate(cq.Vector(0, 70, 0)), MOUT), (lame.translate(cq.Vector(0, 0, 60)), GRIS), (autre.translate(cq.Vector(0, -70, 0)), MOUT)]
    iso_auto(pl, b, corps, 'VUE 3D ÉCLATÉE (2 DEMI-CORPS + LAME)')
    H_px = notes_auto(pl, b, [
        'Deux demi-corps identiques (imprimer 2 fois), serrés par 4 vis M4.',
        'La lame (110 × 175 × 3) coulisse entre eux, jeu total 0,6 mm.',
        'Manchons Ø100 extérieur : ils entrent dans un flexible Ø100.',
        'Impression du demi-corps : face plate sur le plateau, manchon vers le haut,',
        'sans support. Lame : PETG, à plat, 100 % de remplissage.',
        'Le servo du projet M1 tire la lame par le trou Ø3,5 (tringle).'])
    return pl.svg(H_px, [('Projet', 'M1 aspiration'), ('Matière', 'PETG'), ('Quantité', '2 corps + 1 lame'),
                         ('Pièce', 'V-01'), ('Conduit', 'Ø100'), ('Vis', '4 × M4 × 20')],
                  'Plan coté de la vanne à guillotine Ø100 : vues du demi-corps et vue 3D éclatée'), d


def planche_plateau():
    d = P.plateau_balance(); s = d['corps'][0][1]
    pl = Planche('Plateau de balance', '', 2.4)
    b = placer_trois(pl, s, 130, 90, gap=110)
    C, e, hn, xb, hb = d['C'], d['e'], d['hn'], d['xb'], d['hb']
    pl.cote_h('face', (-C / 2, 0), (C / 2, 0), 12)
    pl.cote_v('face', (-C / 2, -e), (-C / 2, 0), -C / 2 - 10, '4')
    pl.cote_v('face', (-C / 2, -e - hn), (-C / 2, -e), -C / 2 - 26, '8')
    pl.cote_v('face', (xb + 11, -e - hn - hb), (xb + 11, -e - hn), C / 2 + 12, '6')
    pl.cote_h('face', (0, -e - hn - hb), (xb, -e - hn - hb), -e - hn - hb - 14, '20')
    pl.cote_h('dessus', (-40, -C / 2), (40, -C / 2), -C / 2 - 14, '80 (nervures)')
    pl.cote_v('dessus', (C / 2, -C / 2), (C / 2, C / 2), C / 2 + 12)
    pl.repere('dessus', (xb - 2.75 * 0.7, 2.75 * 0.7), (-60, -70), 'Ø5,5, lamage Ø9,5 × 3,5')
    pl.croix('dessus', (xb, 0), 4.75)
    pl.cote_h('gauche', (-6.55, -e - hn - hb), (6.55, -e - hn - hb), -e - hn - hb - 14, '13,1')
    pl.repere('gauche', (-6.55, -e - hn - hb + 0.7), (-40, 30), 'Rainure, prof. 1,5')
    iso_auto(pl, b, [(s.rotate(cq.Vector(0, 0, 0), cq.Vector(1, 0, 0), 180), MOUT)], 'VUE 3D (DESSOUS)')
    H_px = notes_auto(pl, b, [
        'Imprimer 2 plateaux : un plateau de pesée et un socle, montés tête-bêche',
        'de part et d\'autre de la cellule TAL220B (un trou M5 à chaque bout, entraxe 40).',
        'Le bossage dépasse de 6 mm : la cellule fléchit sans toucher les nervures.',
        'Impression : face de pesée sur le plateau, nervures vers le haut, sans support.'])
    return pl.svg(H_px, [('Projet', 'M4 balance'), ('Matière', 'PLA ou PETG'), ('Quantité', '2'),
                         ('Pièce', 'P-01'), ('Cellule', 'TAL220B'), ('Vis', '2 × M5 × 25')],
                  'Plan coté du plateau de balance : vues de face, de dessus, de gauche et vue 3D du dessous'), d


PLANCHES = [('boitier-station-meteo', planche_boitier), ('support-servo-mg996r', planche_support),
            ('vanne-guillotine-100', planche_vanne), ('plateau-balance', planche_plateau)]


def main(seulement=None):
    (SORTIE / 'plans').mkdir(parents=True, exist_ok=True)
    (SORTIE / 'fichiers').mkdir(parents=True, exist_ok=True)
    for slug, f in PLANCHES:
        if seulement and slug not in seulement:
            continue
        svg, d = f()
        (SORTIE / 'plans' / f'{slug}.svg').write_text(svg, encoding='utf-8')
        vus = set()
        for nom, solide in d['corps']:
            if '(2e)' in nom:
                continue
            base = slug if len([n for n, _ in d['corps'] if '(2e)' not in n]) == 1 else f'{slug}-{nom.lower().replace(" ", "-").replace("î", "i").replace("é", "e")}'
            if base in vus:
                continue
            vus.add(base)
            cq.exporters.export(solide, str(SORTIE / 'fichiers' / f'{base}.stl'), tolerance=0.05, angularTolerance=0.15)
            cq.exporters.export(solide, str(SORTIE / 'fichiers' / f'{base}.step'))
        print('ok', slug, f'{len(svg) // 1024} Ko')


if __name__ == '__main__':
    import sys
    main(sys.argv[1:] or None)
