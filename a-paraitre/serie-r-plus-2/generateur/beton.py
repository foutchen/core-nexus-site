# -*- coding: utf-8 -*-
"""Formules de béton armé utilisées par calc_structure.py : BAEL 91 révisé 99 et Eurocode 2 (NF EN 1992-1-1), jamais mélangés."""
import math, itertools, numpy as np
fck = 25.0; fyk = 500.0; gc = 1.5; gs = 1.15; Es = 200000.0
fcd = fck/gc; fyd = fyk/gs; fctm = .30*fck**(2/3)          # Eurocode 2, alpha_cc = 1
fbu = .85*fck/1.5; ft28 = .6+.06*fck                        # BAEL, theta = 1
BARS = {6: .283, 8: .503, 10: .785, 12: 1.131, 14: 1.539, 16: 2.011, 20: 3.142}
def poutre_continue(L, q, P=None):
    """moments sur appuis (équation des trois moments), charges réparties q[i] par travée, EI constant, rives articulées"""
    n = len(L); A = np.zeros((n-1, n-1)); b = np.zeros(n-1)
    for r in range(n-1):
        if r: A[r, r-1] = L[r]
        A[r, r] = 2*(L[r]+L[r+1])
        if r+1 < n-1: A[r, r+1] = L[r+1]
        b[r] = -(q[r]*L[r]**3+q[r+1]*L[r+1]**3)/4
    return [0.0]+list(np.linalg.solve(A, b))+[0.0]
def travee(L, q, Ml, Mr):
    V = q*L/2+(Mr-Ml)/L; x = min(max(V/q if q else 0, 0), L)
    return Ml+V*x-q*x*x/2, V, q*L-V
def enveloppe(L, g, q, cg=1.0, cq=1.0):
    """enveloppe avec g partout et q sur les travées les plus défavorables"""
    n = len(L); E = dict(Mt=[-1e9]*n, Ma=[0.0]*(n+1), V=[0.0]*n, R=[0.0]*(n+1))
    for pat in itertools.product((0, 1), repeat=n):
        w = [cg*g[i]+cq*q[i]*pat[i] for i in range(n)]; M = poutre_continue(L, w); R = [0.0]*(n+1)
        for i in range(n):
            m, a, b = travee(L[i], w[i], M[i], M[i+1]); E['Mt'][i] = max(E['Mt'][i], m); E['V'][i] = max(E['V'][i], a, b); R[i] += a; R[i+1] += b
        for j in range(n+1): E['Ma'][j] = max(E['Ma'][j], -M[j]); E['R'][j] = max(E['R'][j], R[j])
    return E
def flexion(M, b, d, code):
    """M en kN.m ; renvoie mu, la limite, alpha, z, As (cm2)"""
    fc = fcd if code == 'EC2' else fbu; mu = M*1e-3/(b*d*d*fc)
    if code == 'EC2': lim = .8*.45*(1-.4*.45)
    else: al = .0035/(.0035+fyd/Es); lim = .8*al*(1-.4*al)
    a = 1.25*(1-math.sqrt(1-2*mu)); z = d*(1-.4*a); return dict(mu=mu, lim=lim, alpha=a, z=z, As=M*1e-3/(z*fyd)*1e4)
def as_min(b, d, code): return (max(.26*fctm/fyk, .0013) if code == 'EC2' else .23*ft28/fyk)*b*d*1e4
def choix(As, nmin=2, nmax=3, tailles=(10, 12, 14, 16, 20), amax=None):
    """plus petite section suffisante : n barres égales, ou 2 barres + 1 du diamètre voisin. Renvoie (texte, cm2, liste des diamètres)"""
    C = [([p]*n) for p in tailles for n in range(nmin, nmax+1)]
    if nmin <= 3 <= nmax: C += [[tailles[i+1]]*2+[tailles[i]] for i in range(len(tailles)-1)]
    best = None
    for L in C:
        A = round(sum(BARS[p] for p in L), 2)
        if A >= As-1e-9 and (best is None or A < best[1]-1e-9 or (abs(A-best[1]) < 1e-9 and len(L) < len(best[2]))): best = (L, A, L)
    L, A = best[0], best[1]; d = sorted(set(L), reverse=True)
    return (' + '.join(f'{L.count(p)} HA{p}' for p in d), A, L)
def fissuree(b, d, As_cm2, n=15):
    A = As_cm2*1e-4; x = (-n*A+math.sqrt((n*A)**2+2*b*n*A*d))/b; return x, b*x**3/3+n*A*(d-x)**2
def v_rdc(b, d, As_cm2):
    k = min(1+math.sqrt(200/(d*1000)), 2.0); rho = min(As_cm2*1e-4/(b*d), .02)
    return max(.12*k*(100*rho*fck)**(1/3), .035*k**1.5*math.sqrt(fck))*b*d*1e3
def cadres(V, b, d, code):
    """espacement des cadres HA6 (2 brins), en cm"""
    A = 2*BARS[6]
    if code == 'EC2':
        z = .9*d; cot = 2.5; asw = V/(z*fyd*1e3*cot)*1e4; mini = .08*math.sqrt(fck)/fyk*b*1e4; smax = 75*d
        vmax = b*z*.6*(1-fck/250)*fcd*1e3/(cot+1/cot); r = dict(VRdmax=vmax)
    else:
        tau = V*1e-3/(b*d); asw = max(gs*(tau-.3*ft28)/(.9*fyk)*b, 0)*1e4; mini = .4*b/fyk*1e4; smax = min(90*d, 40); r = dict(tau=tau, tau_lim=min(.2*fck/1.5, 5))
    s = min(A/max(asw, mini)*100, smax); return dict(asw=asw, mini=mini, s=math.floor(s), **r)
def NM(x, A2, d, ds, h, b):
    k = .0035/x if x <= h else .002/(x-(1-.002/.0035)*h); yb = min(.8*x, h); Fc = b*yb*fcd*1e3
    sig = lambda e: max(min(e*Es, fyd), -fyd); F1 = A2*sig(k*(x-ds))*1e3; F2 = A2*sig(k*(x-d))*1e3
    return Fc+F1+F2, Fc*(h/2-yb/2)+F1*(h/2-ds)-F2*(d-h/2)
def MRd(N, As_m2, d, ds, h, b):
    lo, hi = .01*h, 6*h
    for _ in range(200):
        m = (lo+hi)/2
        if NM(m, As_m2/2, d, ds, h, b)[0] < N: lo = m
        else: hi = m
    return NM((lo+hi)/2, As_m2/2, d, ds, h, b)[1]
