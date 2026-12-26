"""Géométrie simplifiée de la galerie (maquette pédagogique). x = vers le vide, y = travers, z = haut. Mètres.
Trame d'après des cotes non officielles : axes tous les 6 m, hauteur 7 m, largeur 8 m. Diamètres : choisis pour le dessin."""
import math, json
ZB, H, W = 1.5, 7.0, 4.0
ZT = ZB + H
AX = [-6, 0, 6, 12, 18, 24]
def lerp(a, b, t): return a + (b - a) * t
def taper(x, r0, r1): return lerp(r0, r1, max(0, min(1, x / 24)))
def members():
    M = []
    def add(i, a, b, r, g, seg): M.append(dict(id=i, a=[round(v, 3) for v in a], b=[round(v, 3) for v in b], r=round(r, 3), g=g, seg=seg))
    for s in (-1, 1):
        y = W * s; n = 'G' if s < 0 else 'D'
        for k in range(5):                                   # membrure haute
            x0, x1 = AX[k], AX[k + 1]
            add(f'MH{k+1}{n}', (x0, y, ZT), (x1, y, ZT), taper(x0, .23, .15), 'chord', k)
        for k in range(1, 5):                                # membrure basse
            x0, x1 = AX[k], AX[k + 1]
            add(f'MB{k+1}{n}', (x0, y, ZB), (x1, y, ZB), taper(x0, .24, .16), 'chord', k)
        for k in range(1, 6):                                # montants
            x = AX[k]; add(f'V{k+1}{n}', (x, y, ZB), (x, y, ZT), taper(x, .20, .13), 'post', max(k - 1, 0) if k > 1 else 0)
        add(f'D1{n}', (0, y, ZB), (-6, y, ZT), .21, 'diag', 0)   # diagonale arrière (comprimée)
        for k in range(1, 5):                                # diagonales qui montent vers l'appui
            add(f'D{k+1}{n}', (AX[k + 1], y, ZB), (AX[k], y, ZT), taper(AX[k], .17, .10), 'diag', k)
    for k in range(0, 6):                                    # traverses
        x = AX[k]; sg = max(k - 1, 0)
        add(f'TH{k+1}', (x, -W, ZT), (x, W, ZT), .11 if k else .14, 'cross', sg)
        if k: add(f'TB{k+1}', (x, -W, ZB), (x, W, ZB), .15 if k > 1 else .2, 'cross', sg)
    for k in range(1, 5):                                    # contreventement fin (croix) sous la boîte et au-dessus
        for z, r in ((ZB, .035), (ZT, .03)):
            add(f'X{k}a{z}', (AX[k], -W, z), (AX[k + 1], W, z), r, 'brace', k)
            add(f'X{k}b{z}', (AX[k], W, z), (AX[k + 1], -W, z), r, 'brace', k)
    add('X0a', (-6, -W, ZT), (0, W, ZT), .035, 'brace', 0); add('X0b', (-6, W, ZT), (0, -W, ZT), .035, 'brace', 0)
    for k in range(1, 6):                                    # suspentes et consoles qui portent la boîte
        x = AX[k]; sg = max(k - 1, 0)
        for s in (-1, 1):
            add(f'S{k}{s}', (x, s * 2.2, ZB), (x, s * 2.2, ZB + .75), .08, 'hang', sg)
    return M
BOX = dict(x0=-1.5, x1=25.5, y=2.75, z0=ZB + .75, z1=ZB + 6.0, floor=ZB + 1.35, g0=0.0, g1=24.0)
def noise(x, y):
    return (math.sin(x * .31 + 1.7) * math.cos(y * .27 + .4) + .5 * math.sin(x * .73 + y * .41) + .3 * math.sin(y * .9 - x * .6 + 2)) / 1.8
def smooth(a, b, x):
    t = max(0, min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def ground(x, y):
    """terrain : plateau et chemin derrière, rupture de pente à x = 2, bout du porte-à-faux 18 m au-dessus"""
    xs = x - .012 * y * y * (1 if abs(y) < 40 else 40 * 40 / (y * y)) * .35        # crête légèrement courbe
    pl = 2.62
    if xs < 2: z = lerp(pl, .15, smooth(-11, 0.5, xs))
    else:
        d = xs - 2; z = .15 - 17.2 * smooth(-3, 34, d) + 17.2 * smooth(-3, 34, 0)
        if d > 20: z -= 9 * smooth(20, 75, d)
    far = smooth(6, 26, abs(y)) + smooth(6, 30, x) + smooth(12, 30, -x)
    z += noise(x, y) * (.12 + .55 * min(1, far))
    return z
TIES = [(-6 + dx, s * W + dy) for s in (-1, 1) for dx, dy in ((-.28, -.28), (.28, -.28), (.28, .28), (-.28, .28))]
if __name__ == '__main__':
    json.dump(dict(ZB=ZB, ZT=ZT, W=W, AX=AX, members=members(), box=BOX, ties=TIES), open('geom.json', 'w'))
    print(len(members()), [round(ground(x, 0), 2) for x in (-20, -10, -6, 0, 3, 6, 12, 18, 24, 27, 40, 80)])
