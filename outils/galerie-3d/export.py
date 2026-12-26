import sys, random, json, math
sys.argv=['x']; import importlib
import types
# positions identiques à celles de la scène (mêmes tirages) : les ombres peintes au sol tombent sous les bons arbres
import scene as S, geom as G
T = [[round(x, 1), round(y, 1), (int(u * 97) % 4 if u < .62 else 4 + int(u * 97) % 3), round(sc, 2)] for x, y, u, rot, sc in S.tree_positions(None, 230)]
rr = random.Random(5); B = []
for _ in range(420):
    x, y = rr.uniform(-40, 62), rr.uniform(-48, 48)
    if (abs(y) < 6 and -13 < x < 8) or abs(x + 13.5) < 2: continue
    rr.randrange(3); s = rr.uniform(.5, 1.6); rr.uniform(.7, 1.1); rr.uniform(0, 6); B.append([round(x, 1), round(y, 1), round(s, 2)])
Gr = []
for _ in range(9000):
    x, y = rr.gauss(12, 20), rr.gauss(0, 20)
    if abs(x + 13.5) < 1.6 or G.noise(x * 2.3, y * 2.1) < -.25: continue
    rr.randrange(4); s = rr.uniform(.6, 1.6); rr.uniform(0, 6)
    if -20 < x < 45 and abs(y) < 38: Gr.append([round(x, 1), round(y, 1), round(s, 1)])
print(len(T), len(B), len(Gr))
json.dump(dict(m=G.members(), T=T, B=B, G=Gr[:3200]), open('data3d.json', 'w'), separators=(',', ':'))
