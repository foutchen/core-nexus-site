# -*- coding: utf-8 -*-
"""Arrêt des chapeaux de la poutre P2 (Eurocode 2, 9.2.1.3) : enveloppe des moments décalée de al, ancrage progressif des barres."""
import json, os, itertools, math
from beton import *
R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resultats_structure.json'))); LT = [3.8]*4; d = .354; z = .9*.35; al = z*2.5/2
fbd = 2.25*.7*(.7*fctm/1.5); lb = lambda phi: phi/4*fyd/fbd/1000
mr = lambda A: A*1e-4*fyd*1e3*.94*d
def env(g, q, t, x):
    m = 0
    for p in itertools.product((0, 1), repeat=4):
        for c in (1.0, 1.35):
            w = [c*g[i]+1.5*q[i]*p[i] for i in range(4)]; M = poutre_continue(LT, w); V = travee(3.8, w[t], M[t], M[t+1])[1]; m = min(m, M[t]+V*x-w[t]*x*x/2)
    return -m
def taux(niv, A20, phi, A10, Lc, rec, appui=(1, 2, 3)):
    g, q = R['P2'][niv]['EC2']['g'], R['P2'][niv]['EC2']['q']; pire = (0, 0, 0, 0)
    for n in appui:
        for cote in (-1, 1):
            t = n-1 if cote < 0 else n
            for i in range(0, 301):
                x = .125+i*(1.9-.125)/300; xs = max(x-al, 0); Md = env(g, q, t, 3.8-xs if cote < 0 else xs)
                F = mr(A20)*min(1, max(0, (Lc-x)/lb(phi)))+mr(A10)*min(1, max(0, (x-(Lc-rec))/lb(10)))
                r = Md/F if F > 1e-6 else (0 if Md < 1e-6 else 9)
                if r > pire[0]: pire = (r, 'ABCDE'[n], cote, x, Md, F)
    return pire
if __name__ == '__main__':
    print('al', al, 'fbd', fbd, 'lb20', lb(20), 'lb16', lb(16), 'lb10', lb(10))
    for L_ in (1.6, 1.7, 1.8, 2.0):
        for rec in (.6, .9): print(L_, rec, 'étage', taux('etage', 6.28, 20, 1.57, L_, rec)[:6])
    for L_ in (1.4, 1.6): print('terrasse', L_, taux('terrasse', 6.03, 16, 1.57, L_, .9))
