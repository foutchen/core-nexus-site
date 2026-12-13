#!/usr/bin/env python3
"""Les 4 pièces à imprimer de l'atelier, modélisées avec CadQuery (cotes en mm).

Chaque fonction renvoie un dict : corps (liste de (nom, solide)), et les paramètres utiles aux cotes.
Les cotes des composants viennent de leurs fiches :
- servo MG996R (TowerPro) : corps 40,3 × 20 mm, oreilles 53,6 mm bout à bout, dessus des oreilles à 26,6 mm du fond ;
  entraxe des trous de fixation non donné par la fiche (48 à 50 mm selon les fabricants) : trous oblongs.
- cellule de charge TAL220B (HTC Sensor) : 55 × 12,7 × 12,7 mm, un trou M5 à chaque bout, entraxe 40 mm.
"""
import cadquery as cq


def support_servo():
    """Support en U pour servo MG996R (projets M1 vanne et M3 bras robot)."""
    L, l, e = 64.0, 32.0, 4.0           # platine
    dec_l, dec_w = 41.0, 20.6           # découpe du corps du servo (jeu 0,3 à 0,35 par côté)
    H = 30.0                            # hauteur sous la platine (corps du servo sous les oreilles : 24 mm)
    pied = 12.0
    platine = cq.Workplane('XY').box(L, l, e).translate((0, 0, H + e / 2))
    platine = platine.cut(cq.Workplane('XY').box(dec_l, dec_w, 20).translate((0, 0, H + e / 2)))
    # trous oblongs : entraxe 48 à 50 mm, à ±5 mm de l'axe
    for sx in (-1, 1):
        for sy in (-1, 1):
            fente = (cq.Workplane('XY').slot2D(5.2, 3.2, 0).extrude(20)
                     .translate((sx * 24.5, sy * 5.0, H - 5)))
            platine = platine.cut(fente)
    parois = None
    for sy in (-1, 1):
        p = cq.Workplane('XY').box(L, e, H).translate((0, sy * (l / 2 - e / 2), H / 2))
        f = cq.Workplane('XY').box(L, pied, e).translate((0, sy * (l / 2 + pied / 2 - 0.01), e / 2))
        for sx in (-1, 1):
            f = f.cut(cq.Workplane('XY').circle(2.25).extrude(10).translate((sx * 22, sy * (l / 2 + pied / 2), -2)))
        parois = (p.union(f) if parois is None else parois.union(p).union(f))
    piece = platine.union(parois)
    # congés de renfort à la jonction paroi / pied
    try:
        piece = piece.edges('|X').edges(cq.selectors.BoxSelector((-40, -l / 2 - 0.5, e - 0.5), (40, l / 2 + 0.5, e + 0.5))).fillet(2.0)
    except Exception:
        pass
    return dict(corps=[('Support de servo', piece.val())], L=L, l=l, e=e, H=H, pied=pied, dec_l=dec_l, dec_w=dec_w)


def boitier_meteo():
    """Boîtier de la station météo ESP32 + BME280 (projet E1) : deux compartiments, capteur ventilé."""
    L, W, Hb, ep = 90.0, 44.0, 30.0, 2.0
    x_cloison = 25.0                     # axe de la cloison (repère : centre du boîtier en x = 0)
    boite = cq.Workplane('XY').box(L, W, Hb).translate((0, 0, Hb / 2)).edges('|Z').fillet(3)
    boite = boite.faces('>Z').shell(-ep)
    boite = boite.union(cq.Workplane('XY').box(ep, W - 2 * ep, Hb - ep).translate((x_cloison, 0, ep + (Hb - ep) / 2)))
    # passage des 4 fils du capteur dans la cloison (encoche en haut)
    boite = boite.cut(cq.Workplane('XY').box(6, 8, 6).translate((x_cloison, 0, Hb - 3)))
    # ouverture USB côté ESP32
    boite = boite.cut(cq.Workplane('XY').box(10, 12, 7).translate((-L / 2, 0, ep + 3 + 3.5)))
    # fentes d'aération du compartiment capteur : 4 rangées sur les deux grands côtés et le petit côté
    xc = (x_cloison + ep / 2 + L / 2 - ep) / 2
    for i in range(4):
        z = 8 + i * 5
        for sy in (-1, 1):
            boite = boite.cut(cq.Workplane('XY').box(14, 10, 2).translate((xc, sy * W / 2, z)))
        boite = boite.cut(cq.Workplane('XY').box(10, 24, 2).translate((L / 2, 0, z)))
    # fentes au fond
    for j in (-1, 0, 1):
        boite = boite.cut(cq.Workplane('XY').box(14, 2, 10).translate((xc, j * 7, 0)))
    # deux trous de fixation murale au fond du compartiment ESP32
    for x in (-30, 0):
        boite = boite.cut(cq.Workplane('XY').circle(1.75).extrude(10).translate((x, 0, -2)))
    # couvercle à emboîter (lèvre intérieure, jeu 0,2 mm par côté)
    couv = cq.Workplane('XY').box(L, W, 2).translate((0, 0, 1)).edges('|Z').fillet(3)
    levre = (cq.Workplane('XY').box(L - 2 * ep - 0.4, W - 2 * ep - 0.4, 4).translate((0, 0, -2))
             .cut(cq.Workplane('XY').box(L - 2 * ep - 3.4, W - 2 * ep - 3.4, 6).translate((0, 0, -2))))
    levre = levre.cut(cq.Workplane('XY').box(ep + 3.6, W, 6).translate((x_cloison, 0, -2)))
    couv = couv.union(levre)
    return dict(corps=[('Boîtier', boite.val()), ('Couvercle', couv.val())], L=L, W=W, H=Hb, ep=ep, xcl=x_cloison, xc=xc)


def vanne_guillotine():
    """Vanne à guillotine pour conduit d'aspiration Ø100 (projet M1) : deux demi-corps identiques et une lame."""
    A, Hh, Hb = 70.0, 70.0, 68.0         # demi-largeur, haut et bas du corps (repère : axe du conduit en 0)
    t = 8.0                              # épaisseur d'un demi-corps
    Dint, Dext, Lemb = 95.0, 100.0, 30.0
    poche_l, poche_p = 110.4, 1.8        # logement de la lame (lame 110 × 3 : jeu total 0,6 mm)
    demi = cq.Workplane('XZ').center(0, (Hh - Hb) / 2).rect(2 * A, Hh + Hb).extrude(-t)     # y de 0 à t
    demi = demi.edges('|Y').fillet(6)
    demi = demi.cut(cq.Workplane('XZ').center(0, (Hh - 56.2) / 2).rect(poche_l, Hh + 56.2).extrude(-poche_p))
    emb = cq.Workplane('XZ').circle(Dext / 2).extrude(-(t + Lemb))
    demi = demi.union(emb)
    demi = demi.cut(cq.Workplane('XZ').circle(Dint / 2).extrude(-(t + Lemb + 1)).translate((0, -0.5, 0)))
    for x in (-63, 63):
        for z in (-61, 63):
            demi = demi.cut(cq.Workplane('XZ').center(x, z).circle(2.25).extrude(-(t + 2)).translate((0, -1, 0)))
    lame = (cq.Workplane('XZ').center(0, (119 - 56) / 2).rect(110, 175).extrude(1.5, both=True)
            .edges('|Y').fillet(4))
    lame = lame.cut(cq.Workplane('XZ').center(0, 111).circle(1.75).extrude(5, both=True))
    lame = lame.cut(cq.Workplane('XZ').center(0, 96).rect(40, 8).extrude(5, both=True).edges('|Y').fillet(3.9))
    autre = demi.mirror('XZ')
    return dict(corps=[('Demi-corps', demi.val()), ('Lame', lame.val()), ('Demi-corps (2e)', autre.val())],
                A=A, Hh=Hh, Hb=Hb, t=t, Dint=Dint, Dext=Dext, Lemb=Lemb, poche_l=poche_l, poche_p=poche_p)


def plateau_balance():
    """Plateau de balance pour cellule TAL220B (projet M4). On en imprime deux : plateau et socle."""
    C, e, hn = 150.0, 4.0, 8.0           # côté, épaisseur, hauteur des nervures
    xb = 20.0                            # axe du bossage : moitié de l'entraxe de la cellule (40/2)
    hb = 6.0                             # dépassement du bossage sous les nervures : la cellule peut fléchir
    p = cq.Workplane('XY').box(C, C, e).translate((0, 0, -e / 2)).edges('|Z').fillet(8)    # dessus en z = 0
    cadre = (cq.Workplane('XY').box(C, C, hn).edges('|Z').fillet(8)
             .cut(cq.Workplane('XY').box(C - 6, C - 6, hn + 1).edges('|Z').fillet(5)))
    p = p.union(cadre.translate((0, 0, -e - hn / 2)))
    for k in (-40, 40):
        p = p.union(cq.Workplane('XY').box(C - 4, 3, hn).translate((0, k, -e - hn / 2)))
        p = p.union(cq.Workplane('XY').box(3, C - 4, hn).translate((k, 0, -e - hn / 2)))
    boss = cq.Workplane('XY').box(22, 22, hn + hb).translate((xb, 0, -e - (hn + hb) / 2))
    boss = boss.cut(cq.Workplane('XY').box(22.5, 13.1, 1.5).translate((xb, 0, -e - hn - hb + 0.75)))   # rainure de la cellule
    p = p.union(boss)
    p = p.cut(cq.Workplane('XY').circle(2.75).extrude(40).translate((xb, 0, -30)))                 # passage M5
    p = p.cut(cq.Workplane('XY').circle(4.75).extrude(4.5).translate((xb, 0, -3.5)))                # lamage tête de vis
    return dict(corps=[('Plateau', p.val())], C=C, e=e, hn=hn, xb=xb, hb=hb)
