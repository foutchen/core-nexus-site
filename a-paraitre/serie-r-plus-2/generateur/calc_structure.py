# -*- coding: utf-8 -*-
"""Structure du R+2 sur le plan 2 : escalier, poutre P2, poutre palière, descente de charges, poteau, semelle, longrine.
Deux règlements côte à côte : BAEL 91 révisé 99 et Eurocode 2. Écrit resultats_structure.json."""
import json, math, os, itertools
from beton import *
import maison as m
R = {}; LT = [3.8]*4; C = .25; HE = m.H
# ---------- charges (kN/m2)
G_et = dict(plancher_16_4=2.85, chape_carrelage=1.00, enduit=.30, cloisons_10cm=1.00); G_ter = dict(plancher_16_4=2.85, forme_de_pente=1.76, etancheite=.12, gravillons=.80, enduit=.30)
Ge, Gt = sum(G_et.values()), sum(G_ter.values()); Qe, Qt, Qesc, Qbal = 1.5, 1.0, 2.5, 3.5
m20, m15 = 2.70, 2.30                      # murs en parpaings creux enduits, 20 et 15 cm
g20, g15 = m20*(HE-.40), m15*(HE-.40)      # par mètre de mur sous une poutre de 40, portes non déduites
g20c, g15c = m20*(HE-.30), m15*(HE-.30)    # sous un chaînage de 30
pp, pc = .2*.4*25, .2*.3*25
Gdal = .20*25+1.3                          # dalle pleine de 20 cm finie
R['charges'] = dict(etage=G_et, terrasse=G_ter, Ge=Ge, Gt=Gt, Qe=Qe, Qt=Qt, Qesc=Qesc, Qbal=Qbal, mur20=m20, mur15=m15, g20=g20, g15=g15, pp_poutre=pp, pp_chainage=pc, dalle_pleine=Gdal)
# ---------- 1. escalier : paillasse et palier de repos d'un seul tenant, de la façade (y = 0) à la poutre palière (y = 3,585)
yP = m.ST['y2']+.10; ep = .15; cosa = m.ST['g']/math.hypot(m.ST['g'], m.ST['h'])
g_vol = ep*25/cosa+m.ST['h']/2*25+1.3; g_pal = ep*25+1.3; a = m.ST['y1']        # palier sur a, volée sur le reste
def esc(cg, cq):
    q1, q2 = cg*g_pal+cq*Qesc, cg*g_vol+cq*Qesc; b = yP-a
    RH = (q1*a*a/2+q2*b*(a+b/2))/yP; RB = q1*a+q2*b-RH; x = RH/q2; return RH, RB, RH*RH/(2*q2)
ESC = dict(L=yP, ep=ep, cosa=cosa, g_volee=g_vol, g_palier=g_pal, q=Qesc)
ESC['RH_G'], ESC['RB_G'], _ = esc(1, 0); ESC['RH_Q'], ESC['RB_Q'], _ = esc(0, 1)
MEd = esc(1.35, 1.5)[2]; de = .125
for c in ('BAEL', 'EC2'):
    f = flexion(MEd, 1.0, de, c); As = max(f['As'], as_min(1.0, de, c)); e = next(s for s in (20, 18, 15, 12, 10) if BARS[10]*100/s >= As); ESC[c] = dict(M=MEd, **f, Asmin=as_min(1, de, c), As_u=As, esp=e, As_reel=BARS[10]*100/e)
ESC['elancement'] = yP/de
R['escalier'] = ESC
# ---------- 2. poutre palière PH, 20 x 40, de la file D à la file E (3,80 m) ; niveau R+1 : deux volées
# bande de dalle pleine entre la file D et le chevêtre (sol de la gaine) : 1,075 m de large, moitié sur la file D, moitié sur le chevêtre
bd = 12.475-11.4; cG, cQ = (Gdal*bd/2+pc)*yP/2, Qesc*bd/2*yP/2        # réaction du chevêtre sur la poutre palière
fG, fQ = Gdal*bd/2*yP*(yP/2)/4.0, Qesc*bd/2*yP*(yP/2)/4.0              # part de la file D qui va au poteau D2
R['bande_gaine'] = dict(largeur=bd, chevetre_G=cG, chevetre_Q=cQ, fileD_G=fG, fileD_Q=fQ)
def PH(nv):   # charges G et Q : volées de 1,20 m + bande de palier de 0,20 m + poids propre
    ch = [(0, 3.8, pp+Gdal*.20, Qesc*.20)]; x = m.ST['xw'], m.ST['xe']
    ch.append((bd-.10, bd+.10, cG/.20, cQ/.20))
    for (x0, x1) in (x if nv == 2 else x[:1]): ch.append((x0-11.4, x1-11.4, ESC['RH_G'], ESC['RH_Q']))
    return ch
def iso(ch, L, cg, cq):
    RE = sum((cg*g+cq*q)*(b-a)*(a+b)/2 for a, b, g, q in ch)/L; RD = sum((cg*g+cq*q)*(b-a) for a, b, g, q in ch)-RE
    M = max(RD*x-sum((cg*g+cq*q)*(min(x, b)-a)*(x-(a+min(x, b))/2) for a, b, g, q in ch if x > a) for x in [i*L/400 for i in range(401)]); return RD, RE, M
ph = dict(); RD, RE, M = iso(PH(2), 3.8, 1.35, 1.5); ph.update(RD_u=RD, RE_u=RE, M=M)
ph['RD_G2'], ph['RE_G2'], _ = iso(PH(2), 3.8, 1, 0); ph['RD_Q2'], ph['RE_Q2'], _ = iso(PH(2), 3.8, 0, 1); ph['RD_G1'], ph['RE_G1'], _ = iso(PH(1), 3.8, 1, 0); ph['RD_Q1'], ph['RE_Q1'], _ = iso(PH(1), 3.8, 0, 1)
for c in ('BAEL', 'EC2'):
    f = flexion(M, .2, .35, c); ph[c] = dict(**f, ch=choix(max(f['As'], as_min(.2, .35, c))), cadres=cadres(max(RD, RE), .2, .35, c))
R['poutre_paliere'] = ph
# ---------- 3. poutre P2 (file 2), 4 travées de 3,80 m, 20 x 40
def lignes(niv, k):
    """charges g et q par travée ; k : majoration de la réaction centrale des poutrelles (1,25 élastique ; 1,15 BAEL)"""
    if niv == 'terrasse': return [Gt*4*k+pp]*4, [Qt*4*k]*4
    nord = 2.0; pal = .20                    # travée D-E : plancher au nord seulement, bande de palier au sud
    return [Ge*4*k+pp+g15, Ge*4*k+pp, Ge*4*k+pp+g15, Ge*nord+pp+Gdal*pal], [Qe*4*k, Qe*4*k, Qe*4*k, Qe*nord+Qesc*pal]
P = {}; b, d = .20, .35
for niv in ('etage', 'terrasse'):
    # Eurocode 2 : calcul élastique, q sur les travées défavorables
    g, q = lignes(niv, 1.25); E = enveloppe(LT, g, q, 1.35, 1.5); i = max(range(4), key=lambda j: E['Mt'][j]); j = max(range(5), key=lambda j: E['Ma'][j])
    o = dict(g=g, q=q, Mt=E['Mt'], Ma=E['Ma'], V=E['V'], i=i, j=j, MT=E['Mt'][i], MA=E['Ma'][j], VEd=max(E['V']))
    for n in ('MT', 'MA'):
        f = flexion(o[n], b, d, 'EC2'); o[n+'_f'] = f; o[n+'_ch'] = choix(max(f['As'], as_min(b, d, 'EC2')))
    o['Asmin'] = as_min(b, d, 'EC2'); o['VRdc'] = v_rdc(b, d, o['MA_ch'][1]); o['cadres'] = cadres(o['VEd'], b, d, 'EC2')
    psi = .3 if niv == 'etage' else 0; Eq = enveloppe(LT, g, q, 1, psi); x, I = fissuree(b, d, o['MT_ch'][1]); o['Mqp'] = Eq['Mt'][i]; o['sig_s'] = 15*o['Mqp']*1e-3*(d-x)/I
    r0, rl = math.sqrt(fck)*1e-3, max(o['MT_f']['As'], o['Asmin'])*1e-4/(b*d); K = 1.3
    ld = K*(11+1.5*math.sqrt(fck)*r0/rl+(3.2*math.sqrt(fck)*(r0/rl-1)**1.5 if rl <= r0 else 0)); o.update(ld=3.8/d, ld_lim=ld*min(o['MT_ch'][1]/max(o['MT_f']['As'], o['Asmin']), 1.5))
    # BAEL : méthode forfaitaire, portée entre nus
    gb, qb = lignes(niv, 1.15); Lc = 3.8-C; M0 = [(1.35*gb[t]+1.5*qb[t])*Lc**2/8 for t in range(4)]; al = [qb[t]/(gb[t]+qb[t]) for t in range(4)]
    Ma = [0, .5*max(M0[0], M0[1]), .4*max(M0[1], M0[2]), .5*max(M0[2], M0[3]), 0]
    Mt = [max(max(1+.3*al[t], 1.05)*M0[t]-(Ma[t]+Ma[t+1])/2, ((1.2 if t in (0, 3) else 1)+.3*al[t])/2*M0[t]) for t in range(4)]
    V = [1.10*(1.35*gb[t]+1.5*qb[t])*Lc/2 for t in range(4)]; ib, jb = max(range(4), key=lambda t: Mt[t]), max(range(5), key=lambda t: Ma[t])
    B = dict(g=gb, q=qb, Lc=Lc, M0=M0, alpha=al, Mt=Mt, Ma=Ma, V=V, i=ib, j=jb, MT=Mt[ib], MA=Ma[jb], Vu=max(V))
    for n in ('MT', 'MA'):
        f = flexion(B[n], b, d, 'BAEL'); B[n+'_f'] = f; B[n+'_ch'] = choix(max(f['As'], as_min(b, d, 'BAEL')))
    B['Asmin'] = as_min(b, d, 'BAEL'); B['cadres'] = cadres(B['Vu'], b, d, 'BAEL'); M0s = (gb[ib]+qb[ib])*Lc**2/8; Mts = B['MT']*M0s/M0[ib]; x, I = fissuree(b, d, B['MT_ch'][1])
    B.update(Mser=Mts, sig_bc=Mts*1e-3*x/I, sig_bc_lim=.6*fck, f1=.4/Lc, f1_lim=1/16, f2_lim=Mts/(10*M0s), f3=B['MT_ch'][1]*1e-4/(b*d), f3_lim=4.2/fyk)
    P[niv] = dict(EC2=o, BAEL=B)
R['P2'] = P
# ---------- 4. descente de charges, les 15 poteaux
RP = {c: {n: {} for n in P} for c in ('EC2', 'BAEL')}
for n in P:
    g, q = P[n]['EC2']['g'], P[n]['EC2']['q']; RP['EC2'][n] = (enveloppe(LT, g, [0]*4)['R'], enveloppe(LT, [0]*4, q)['R'])
    g, q = P[n]['BAEL']['g'], P[n]['BAEL']['q']; maj = [1, 1.1, 1, 1.1, 1]
    RP['BAEL'][n] = tuple([maj[j]*sum(w[t]*1.9 for t in (j-1, j) if 0 <= t < 4) for j in range(5)] for w in (g, q))
noms = 'ABCDE'
def poteau2(j, code):
    """charges du poteau de la file 2, axe j, niveau par niveau (G, Q)"""
    rows = []
    for k, niv in enumerate(('terrasse', 'etage', 'etage')):     # haut R+2, haut R+1, haut RDC
        Gp, Qp = RP[code][niv][0][j], RP[code][niv][1][j]; lc = 4.0    # chaînage nord-sud : 2 demi-travées
        ch = pc*lc; mur = 0.0
        if niv == 'etage':
            if j in (0, 4): mur = g20c*lc
            if j == 3: mur = g20c*2+g15c*2          # mur de 20 côté escalier, mur de 15 côté nuit
        esc_g = esc_q = 0.0
        if j in (3, 4) and k:
            nv = 2 if k == 2 else 1; s = 'D' if j == 3 else 'E'; fr = yP/4.0    # la poutre palière s'appuie à 3,585 m sur 4,00 m
            esc_g, esc_q = ph[f'R{s}_G{nv}']*fr+(fG if j == 3 else 0), ph[f'R{s}_Q{nv}']*fr+(fQ if j == 3 else 0)
        rows.append(dict(niveau=('haut du R+2 (toit)', 'haut du R+1', 'haut du rez-de-chaussée')[k], P2_G=Gp, P2_Q=Qp, chainage=ch, mur=mur, esc_G=esc_g, esc_Q=esc_q, poteau=C*C*HE*25))
    G = sum(r['P2_G']+r['chainage']+r['mur']+r['esc_G']+r['poteau'] for r in rows); Q = sum(r['P2_Q']+r['esc_Q'] for r in rows); Qter = rows[0]['P2_Q']
    return dict(rows=rows, G=G, Q=Q, Nu=1.35*G+1.5*Q, Ns=G+Q, Nqp=G+.3*(Q-Qter))
DC = {c: {noms[j]+'2': poteau2(j, c) for j in range(5)} for c in ('BAEL', 'EC2')}
# façades : surfaces d'influence, majoration 1,10 aux axes B et D (ordre de grandeur pour les semelles)
# casquettes nord : dalles de 10 cm en porte-à-faux de 0,80 m, sous-face à +2,50 du sol fini ; largeur reprise par chaque poteau (m)
CASQ = dict(l=.80, e=.10, g=.10*25+.5, q=1.0, debord=.15, sous_face=2.50, larg=[.55, .55+1.35, 1.35+1.05, 1.05+.55, .55])
def facade(j, sud):
    l = 1.9 if j in (0, 4) else 3.8; mj = 1.1 if j in (1, 3) else 1.0; G = Q = 0
    for niv in ('terrasse', 'etage', 'etage'):
        g, q = (Gt, Qt) if niv == 'terrasse' else (Ge, Qe); pl = l*2.0; trou = sud and niv == 'etage' and j in (3, 4)
        if trou: pl -= 1.9*2.0
        gi = g*pl+pp*l+pc*2; qi = q*pl
        if sud and j < 4:
            lb = l if j < 3 else 1.9
            gi += (.18*25+1.3)*1.2*lb*(1+1.325/8)+1.5*lb; qi += (Qbal if niv == 'etage' else Qt)*1.2*lb*(1+1.325/8)
            if j in (2, 3) and niv == 'etage': gi += 6.0       # cadre de pierre mince sur ossature légère
        if niv == 'etage': gi += g20*l+(g20c*2 if j in (0, 4) else 0)+(g20c*2 if (j == 3 and sud) else 0)+(g15c*2 if (j == 3 and not sud) else 0)
        else: gi += 1.35*l                                       # acrotère
        if not sud: gi += CASQ['g']*CASQ['l']*CASQ['larg'][j]; qi += CASQ['q']*CASQ['l']*CASQ['larg'][j]   # casquettes nord
        if trou: gi += ESC['RB_G']*1.2; qi += ESC['RB_Q']*1.2    # palier de repos porté par la façade
        G += mj*gi+C*C*HE*25; Q += mj*qi
    return dict(G=G, Q=Q, Nu=1.35*G+1.5*Q, Ns=G+Q)
for j in range(5): DC['BAEL'][noms[j]+'1'] = facade(j, True); DC['BAEL'][noms[j]+'3'] = facade(j, False)
R['descente'] = DC
pire = max((n for n in DC['BAEL'] if n[1] == '2'), key=lambda n: DC['BAEL'][n]['Nu']); R['poteau_le_plus_charge'] = pire
# ---------- 5. poteau le plus chargé, 25 x 25, au rez-de-chaussée
l0 = HE-.40; lf = .7*l0; lam = lf/(C/math.sqrt(12)); pot = dict(l0=l0, lf=lf, lam=lam)
l0B = HE; lfB = .7*l0B; lamB = lfB/(C/math.sqrt(12)); pot['BAEL_hauteur'] = dict(l0=l0B, lf=lfB, lam=lamB)   # BAEL B.8.3,1 : de plancher à plancher
Nu = DC['BAEL'][pire]['Nu']; al = .85/(1+.2*(lamB/35)**2); ae = al/1.10; Br = (C-.02)**2; Nb = Br*fck/(.9*1.5)*1e3
Ath = max((Nu/ae-Nb)/fyd*10, 0); Amin = max(4*4*C, .002*C*C*1e4); ch = choix(max(Ath, Amin), 4, 4, (12, 14, 16, 20)); fi = ch[2][0]
pot['BAEL'] = dict(Nu=Nu, alpha=al, alpha_eff=ae, Br=Br, Nb=Nb, A_th=Ath, A_min=Amin, A_max=.05*C*C*1e4, ch=ch, NuLim=ae*(Nb+ch[1]*fyd/10), st=min(15*fi/10, 40, C*100+10))
N = DC['EC2'][pire]['Nu']; Ac = C*C; n = N*1e-3/(Ac*fcd)
for phi in (12, 14, 16, 20):
    As = 4*BARS[phi]*1e-4; dd = C-.030-.006-phi/2000; om = As*fyd/(Ac*fcd); ei = lf/400; e0 = max(C/30, .020); h0 = 2*Ac/(4*C)*1000
    pinf = (1+(1-.70)/(.1*h0**(1/3)))*16.8/math.sqrt(fck+8)/(.1+28**.2); pe = pinf*DC['EC2'][pire]['Nqp']/N; be = .35+fck/200-lam/150
    Kp = max(1+be*pe, 1); Kr = min((1+om-n)/(1+om-.4), 1); ir = Kr*Kp*fyd/Es/(.45*dd); e2 = ir*lf**2/10; Me = max(N*(ei+e2), N*e0); Mr = MRd(N, As, dd, C-dd, C, C)
    if Mr >= Me: break
pot['EC2'] = dict(NEd=N, n=n, lam_lim=20*.7*1.1*.7/math.sqrt(n), phi=phi, As=As*1e4, d=dd, omega=om, ei=ei, e0=e0, phi_inf=pinf, phief=pe, Kphi=Kp, Kr=Kr, e2=e2, MEd=Me, MRd=Mr, Asmin=max(.1*N/fyd*10, .002*Ac*1e4), Asmax=.04*Ac*1e4, st=min(20*phi/10, C*100, 40), secondordre=lam > 20*.7*1.1*.7/math.sqrt(n))
R['poteau'] = pot
# ---------- 6. longrines et semelles
gl = {  # charge des longrines sur chaque semelle : murs du rez-de-chaussée + poids propre (kN)
 n+k: 0 for n in noms for k in '123'}
for j, nn in enumerate(noms):
    for k in '123':
        t = [x for x in (j-1, j) if 0 <= x < 4]; s = 0
        for x in t:
            mur = g20 if k in '13' else (g15 if x in (0, 2) else 0); s += (mur+pp)*1.9
        ns = 1 if k in '13' else 2
        mn = {0: g20c, 4: g20c, 3: (g20c if k == '1' else g15c if k == '3' else (g20c+g15c)/2)}.get(j, 0); s += ns*2*(mn+pp); gl[nn+k] = s
qadm = .20; cf = .05; prof = 1.50
def semelle(Ns, Nu, code):
    A = math.ceil(math.sqrt(Ns/(qadm*1e3))*20)/20
    while True:
        h = math.ceil((max((A-C)/4, .20)+cf)*20)/20; d = h-cf; po = A*A*h*25+(A*A-C*C)*(prof-h)*18; qe = (Ns+po)/(A*A)*1e-3
        if qe <= qadm: break
        A = round(A+.05, 2)
    o = dict(A=A, h=h, d=d, pp=po, q_els=qe, Ns=Ns, Nu=Nu)
    if code == 'BAEL':
        sb = min(2/3*fyk, max(.5*fyk, 110*math.sqrt(1.6*ft28))); o.update(As_u=Nu*(A-C)/(8*d*fyd)*10, sig_ser=sb, As_s=Ns*(A-C)/(8*d*sb)*10); As = max(o['As_u'], o['As_s'])
    else:
        ze = A/4-.35*C; Fs = Nu/2*ze/(.9*d); mini = as_min(A, d, 'EC2'); As = max(Fs/fyd*10, mini); o.update(Fs=Fs, As_t=Fs/fyd*10, Asmin=mini)
    nb = max(4, math.ceil(As/BARS[12]), math.ceil((A-2*cf)/.25-1e-6)+1); c = (f'{nb} HA12', round(nb*BARS[12], 2), [12]*nb); o.update(As=As, ch=c, nb=nb, esp=(A-2*cf)/(nb-1)*100)
    if code == 'EC2':
        k = min(1+math.sqrt(200/(d*1000)), 2); w = None
        for i in range(1, 41):
            a_ = 2*d*i/40; u = 4*C+2*math.pi*a_; Ai = C*C+4*C*a_+math.pi*a_*a_
            if C+2*a_ > A: break
            ve = (Nu-Nu/(A*A)*Ai)*1e-3/(u*d); rho = min(c[1]*1e-4/(A*d), .02); vr = max(.12*k*(100*rho*fck)**(1/3), .035*k**1.5*math.sqrt(fck))*2*d/a_; 
            if w is None or ve/vr > w['ratio']: w = dict(a=a_, u=u, vEd=ve, vRd=vr, ratio=ve/vr)
        o['poinconnement'] = w
    return o
am = C*C*1.10*25
S = {c: semelle(DC[c][pire]['Ns']+gl[pire]+am, DC[c][pire]['Nu']+1.35*(gl[pire]+am), c) for c in ('BAEL', 'EC2')}
S['longrines'] = gl; S['amorce'] = am
TYPES = dict(S1=('B2', 'C2', 'D2'), S2=('B1', 'C1', 'D1'), S3=('A2', 'E2', 'B3', 'C3', 'D3'), S4=('A1', 'A3', 'E1', 'E3'))
S['toutes'] = {n: semelle(DC['BAEL'][n]['Ns']+gl[n]+am, DC['BAEL'][n]['Nu']+1.35*(gl[n]+am), 'BAEL') for n in gl}
S['types'] = {k: dict(poteaux=v, A=max([S['toutes'][n]['A'] for n in v]+([S['EC2']['A']] if k == 'S1' else [])), h=max([S['toutes'][n]['h'] for n in v]+([S['EC2']['h']] if k == 'S1' else []))) for k, v in TYPES.items()}
R['semelles'] = S
g = g20+pp; dl = .33; LO = dict(g=g, mur=g20)
E = enveloppe(LT, [g]*4, [0]*4, 1.35, 1.5); o = dict(MA=E['Ma'][1], MT=E['Mt'][0], V=max(E['V']))
for q_ in ('MA', 'MT'): f = flexion(o[q_], .2, dl, 'EC2'); o[q_+'_f'] = f; o[q_+'_ch'] = choix(max(f['As'], as_min(.2, dl, 'EC2')))
o['VRdc'] = v_rdc(.2, dl, o['MA_ch'][1]); o['cadres'] = cadres(o['V'], .2, dl, 'EC2'); o['Asmin'] = as_min(.2, dl, 'EC2'); Mq = enveloppe(LT, [g]*4, [0]*4)['Ma'][1]; x, I = fissuree(.2, dl, o['MA_ch'][1]); o['Mqp'] = Mq; o['sig_s'] = 15*Mq*1e-3*(dl-x)/I; LO['EC2'] = o
Lc = 3.8-C; M0 = 1.35*g*Lc**2/8; sb = S['BAEL']['sig_ser']; o = dict(M0=M0, MA=.5*M0, MT=max(1.05*M0-.25*M0, .6*M0), V=1.1*1.35*g*Lc/2, sig_ser=sb)
for q_ in ('MA', 'MT'):
    f = flexion(o[q_], .2, dl, 'BAEL'); A = f['As']
    while True:
        x, I = fissuree(.2, dl, A); s_ = 15*o[q_]/1.35*1e-3*(dl-x)/I
        if s_ <= sb: break
        A += .01
    o[q_+'_f'] = f; o[q_+'_els'] = A; o[q_+'_ch'] = choix(max(A, as_min(.2, dl, 'BAEL')))
o['cadres'] = cadres(o['V'], .2, dl, 'BAEL'); o['Asmin'] = as_min(.2, dl, 'BAEL'); LO['BAEL'] = o; gx = g20c+pp; Mx = 1.35*gx*16/8; fx = flexion(Mx, .2, dl, 'EC2'); LO['files_A_D_E'] = dict(g=gx, M=Mx, As=fx['As'], ch=choix(max(fx['As'], as_min(.2, dl, 'EC2')))); R['longrine'] = LO
Lp = 3.8; gp = ESC['RB_G']*2.4/3.8+pp; qp = ESC['RB_Q']*2.4/3.8; Mp = (1.35*gp+1.5*qp)*Lp**2/8; fp = flexion(Mp, .2, .35, 'EC2'); R['poutre_repos'] = dict(g=gp, q=qp, M=Mp, As=fp['As'], ch=choix(fp['As']), V=(1.35*gp+1.5*qp)*Lp/2)
# ---------- 7. balcon en porte-à-faux de 1,20 m (dalle de 18 cm)
gb_ = .18*25+1.3; Lb = 1.20+.125; Mb = 1.35*(gb_*Lb**2/2+1.5*Lb)+1.5*Qbal*Lb**2/2; db = .145
R['balcon'] = dict(g=gb_, q=Qbal, bord=1.5, L=Lb, M=Mb, **{c: dict(**flexion(Mb, 1, db, c), Asmin=as_min(1, db, c)) for c in ('BAEL', 'EC2')})
# ---------- 8. casquettes nord
Mc = 1.35*CASQ['g']*CASQ['l']**2/2+1.5*max(CASQ['q']*CASQ['l']**2/2, 1.0*CASQ['l']); dc = CASQ['e']-.035
R['casquette'] = dict(**CASQ, M=Mc, **{c: dict(**flexion(Mc, 1, dc, c), Asmin=as_min(1, dc, c)) for c in ('BAEL', 'EC2')}, ch='HA8 tous les 20 cm', As_reel=BARS[8]*5)
# ---------- 9. longueur des chapeaux : point où le moment négatif s'annule, toutes combinaisons
def zeros(niv):
    g, q = lignes(niv, 1.25); D = [0.0]*8
    for pat in itertools.product((0, 1), repeat=4):
        for cg in (1.0, 1.35):
            w = [cg*g[i]+1.5*q[i]*pat[i] for i in range(4)]; M = poutre_continue(LT, w)
            for t in range(4):
                xs = [k*3.8/760 for k in range(761)]; f = [travee(3.8, w[t], M[t], M[t+1])[1]*x+M[t]-w[t]*x*x/2 for x in xs]
                if max(f) <= 0: D[2*t] = D[2*t+1] = 9; continue
                pos = [x for x, v in zip(xs, f) if v > 0]; D[2*t] = max(D[2*t], pos[0]); D[2*t+1] = max(D[2*t+1], 3.8-pos[-1])
    return D
R['zeros_moment'] = {n: zeros(n) for n in P}
R['types_ferraillage'] = {}
for k, v in S['types'].items():
    o = {}
    for c in ('BAEL', 'EC2'):
        nb = 0
        for n in v['poteaux']:
            Ns, Nu_ = DC['BAEL'][n]['Ns']+gl[n]+am, DC['BAEL'][n]['Nu']+1.35*(gl[n]+am)
            if c == 'EC2' and n in DC['EC2']: Ns, Nu_ = DC['EC2'][n]['Ns']+gl[n]+am, DC['EC2'][n]['Nu']+1.35*(gl[n]+am)
            A, d_ = v['A'], v['h']-cf; Fs = Nu_/2*(A/4-.35*C)/(.9*d_)
            As = max(Nu_*(A-C)/(8*d_*fyd)*10, Ns*(A-C)/(8*d_*S['BAEL']['sig_ser'])*10) if c == 'BAEL' else max(Fs/fyd*10, as_min(A, d_, 'EC2'))
            nb = max(nb, math.ceil(As/BARS[12]), 4, math.ceil((A-2*cf)/.25-1e-6)+1)
        o[c] = nb
    R['types_ferraillage'][k] = o
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resultats_structure.json'), 'w'), indent=1, ensure_ascii=False, default=float)
if __name__ == '__main__':
    def show(o, ind=0, mx=4):
        for k, v in o.items():
            if isinstance(v, dict) and ind < mx: print(' '*ind*2+str(k)); show(v, ind+1, mx)
            elif isinstance(v, list) and v and isinstance(v[0], dict):
                print(' '*ind*2+k); [print(' '*ind*2+'  ', {a: (round(b, 1) if isinstance(b, float) else b) for a, b in r.items()}) for r in v]
            else: print(' '*ind*2+str(k), [round(x, 3) if isinstance(x, float) else x for x in v] if isinstance(v, (list, tuple)) else round(v, 4) if isinstance(v, float) else v)
    show(R)
