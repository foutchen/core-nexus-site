# -*- coding: utf-8 -*-
"""Calcul de contrôle, indépendant du classeur Excel : R+2 de Pointe-Noire.
BAEL 91 révisé 99 (fascicule 62 titre I section I) et Eurocode 2 (NF EN 1992-1-1).
Sortie : resultats_structure.json"""
import math, json

# ---------------- Hypothèses communes
fck = 25.0; fyk = 500.0; gc = 1.5; gs = 1.15; Es = 200000.0
fcd = fck/gc            # EC2, alpha_cc = 1
fyd = fyk/gs
fctm = 0.30*fck**(2/3)
fbu = 0.85*fck/(1.0*1.5)  # BAEL, theta = 1
ft28 = 0.6 + 0.06*fck
H = dict(fck=fck, fyk=fyk, fcd=fcd, fyd=fyd, fctm=fctm, fbu=fbu, ft28=ft28)

# géométrie
Lx = 3.80          # travées de la poutre file 2 (axes A..E), 4 travées égales
nX = 4
Ly = 4.00          # portée des poutrelles (2 travées égales, files 1-2-3)
hetage = 3.06
col_a = 0.25       # poteau 25 x 25
bw, hb = 0.20, 0.40  # poutre file 2
d_b = 0.35
sec_b, sec_h = 0.20, 0.30   # poutre secondaire (chaînage) file B
# charges surfaciques (kN/m2)
G_et = dict(plancher=2.85, revetement=1.00, enduit=0.30, cloisons=1.00)
G_ter = dict(plancher=2.85, forme_pente=1.76, etancheite=0.12, protection=0.80, enduit=0.30)
Gf = sum(G_et.values()); Gt = sum(G_ter.values())
Qf = 1.5; Qt = 1.0
psi2_f = 0.3; psi2_t = 0.0
mur = 2.70          # kN/m2 de mur (parpaing creux 20 enduit 2 faces)
gamma_ba = 25.0

# ---------------- Poutre continue : méthode des rigidités (Euler-Bernoulli, EI constant)
def beam_moments(spans, loads):
    """spans: list L, loads: list of uniform q per span. retourne moments sur appuis (Clapeyron)."""
    n = len(spans)
    # équation des trois moments, appuis de rive articulés : M0 = Mn = 0
    N = n-1
    import numpy as np
    A = np.zeros((N, N)); b = np.zeros(N)
    for i in range(1, n):
        L1, L2 = spans[i-1], spans[i]; q1, q2 = loads[i-1], loads[i]
        r = i-1
        if r-1 >= 0: A[r, r-1] = L1
        A[r, r] = 2*(L1+L2)
        if r+1 < N: A[r, r+1] = L2
        b[r] = -(q1*L1**3/4 + q2*L2**3/4)
    M = [0.0] + list(np.linalg.solve(A, b)) + [0.0]
    return M  # négatifs = moments de continuité

def span_max(L, q, Ml, Mr):
    # moment max en travée (positif) et efforts tranchants aux extrémités
    VA = q*L/2 + (Mr - Ml)/L
    x = VA/q if q > 0 else 0
    x = min(max(x, 0), L)
    M = Ml + VA*x - q*x*x/2
    return M, VA, q*L - VA

def envelope(L, n, g, q):
    """coefficients pour g et q (charges unitaires) : enveloppe avec chargement alterné de q."""
    import itertools
    res = {}
    best = dict(Mspan=[-1e9]*n, Msup=[0.0]*(n+1), Vl=[0]*n, Vr=[0]*n, R=[0]*(n+1))
    for pat in itertools.product([0, 1], repeat=n):
        loads = [g + q*p for p in pat]
        M = beam_moments([L]*n, loads)
        R = [0.0]*(n+1)
        for i in range(n):
            Ms, VA, VB = span_max(L, loads[i], M[i], M[i+1])
            best['Mspan'][i] = max(best['Mspan'][i], Ms)
            best['Vl'][i] = max(best['Vl'][i], VA)
            best['Vr'][i] = max(best['Vr'][i], VB)
            R[i] += VA; R[i+1] += VB
        for j in range(n+1):
            best['Msup'][j] = min(best['Msup'][j], M[j])
            best['R'][j] = max(best['R'][j], R[j])
    return best

def coef_tables(n):
    """coefficients k*L^2 et k*L pour G (toutes travées) et Q (alterné)."""
    gG = envelope(1.0, n, 1.0, 0.0)
    gQ = envelope(1.0, n, 0.0, 1.0)
    return gG, gQ

# ---------------- Flexion simple EC2 / BAEL (diagramme rectangulaire)
def flexion_ec2(M, b, d):
    mu = M*1e-3/(b*d*d*fcd)
    mulim = 0.8*0.45*(1-0.4*0.45)
    a = 1.25*(1-math.sqrt(1-2*mu)); z = d*(1-0.4*a)
    As = M*1e-3/(z*fyd)*1e4
    return dict(mu=mu, mulim=mulim, alpha=a, z=z, As=As)

def flexion_bael(M, b, d):
    mu = M*1e-3/(b*d*d*fbu)
    el = fyd/Es; al = 0.0035/(0.0035+el); mul = 0.8*al*(1-0.4*al)
    a = 1.25*(1-math.sqrt(1-2*mu)); z = d*(1-0.4*a)
    As = M*1e-3/(z*fyd)*1e4
    return dict(mu=mu, mul=mul, alpha=a, z=z, As=As)

def section_fissuree(b, d, As_cm2, n_eq):
    """position de l'axe neutre et inertie de la section fissurée (béton tendu négligé)"""
    As = As_cm2*1e-4
    # b x^2/2 - n As (d - x) = 0
    A_ = b/2; B_ = n_eq*As; C_ = -n_eq*As*d
    x = (-B_ + math.sqrt(B_*B_ - 4*A_*C_))/(2*A_)
    I = b*x**3/3 + n_eq*As*(d-x)**2
    return x, I

BARS = {8:0.503, 10:0.785, 12:1.131, 14:1.539, 16:2.011, 20:3.142}
def choose(As, nmin=2, sizes=(10,12,14,16,20), nmax=4):
    best = None
    for phi in sizes:
        for nb in range(nmin, nmax+1):
            A = nb*BARS[phi]
            if A >= As - 1e-9:
                if best is None or A < best[2] - 1e-9:
                    best = (nb, phi, A)
                break
    return best

R = {}
R['hyp'] = H
R['charges'] = dict(Gf=Gf, Gt=Gt, Qf=Qf, Qt=Qt, G_et=G_et, G_ter=G_ter)

# ---------------- 1. Charges sur la poutre file 2
pp_b = bw*hb*gamma_ba
k_ec2 = 1.25   # réaction élastique appui central poutrelles 2 travées = 5/4 pL
k_bael = 1.15  # B.6.2,11 : majoration 15 % (poutrelles à 2 travées)
def ligne(G, Q, k):
    larg = k*Ly    # 2 demi-travées de 4,0 m (=4,0 m) majorées
    return G*larg + pp_b, Q*larg, larg
beam = {}
for niv, G, Q in (('etage', Gf, Qf), ('terrasse', Gt, Qt)):
    gE, qE, lE = ligne(G, Q, k_ec2); gB, qB, lB = ligne(G, Q, k_bael)
    beam[niv] = dict(EC2=dict(g=gE, q=qE, larg=lE), BAEL=dict(g=gB, q=qB, larg=lB))
R['poutre_charges'] = beam

# ---------------- 2. Poutre file 2 : EC2 (analyse élastique, chargement alterné)
gG, gQ = coef_tables(nX)
R['coef_4travees'] = dict(G=gG, Q=gQ)
Leff = Lx  # leff = ln + 2 min(h/2, t/2) = (3.80-0.25) + 2*0.125 = 3.80
def poutre_ec2(g, q, niv):
    gu, qu = 1.35*g, 1.5*q
    Mt1 = gG['Mspan'][0]*gu*Leff**2 + gQ['Mspan'][0]*qu*Leff**2  # superposition : enveloppe (conservatif)
    Mt2 = gG['Mspan'][1]*gu*Leff**2 + gQ['Mspan'][1]*qu*Leff**2
    MB = -(gG['Msup'][1]*gu + gQ['Msup'][1]*qu)*Leff**2*-1  # valeur absolue
    MB = abs(gG['Msup'][1])*gu*Leff**2 + abs(gQ['Msup'][1])*qu*Leff**2
    MC = abs(gG['Msup'][2])*gu*Leff**2 + abs(gQ['Msup'][2])*qu*Leff**2
    VB = gG['Vr'][0]*gu*Leff + gQ['Vr'][0]*qu*Leff
    out = dict(gu=gu, qu=qu, Mt1=Mt1, Mt2=Mt2, MB=MB, MC=MC, VEd=VB)
    # flexion
    for k in ('Mt1', 'MB'):
        f = flexion_ec2(out[k], bw, d_b); out[k+'_f'] = f
    Asmin = max(0.26*fctm/fyk*bw*d_b, 0.0013*bw*d_b)*1e4
    out['Asmin'] = Asmin
    out['As_t'] = max(out['Mt1_f']['As'], Asmin); out['As_a'] = max(out['MB_f']['As'], Asmin)
    out['ch_t'] = choose(out['As_t']); out['ch_a'] = choose(out['As_a'])
    # effort tranchant 6.2
    k = min(1+math.sqrt(200/(d_b*1000)), 2.0)
    rho = min(out['ch_a'][2]*1e-4/(bw*d_b), 0.02)
    vmin = 0.035*k**1.5*math.sqrt(fck)
    VRdc = max(0.12*k*(100*rho*fck)**(1/3), vmin)*bw*d_b*1e3
    z = 0.9*d_b; nu1 = 0.6*(1-fck/250)
    cot = 2.5
    VRdmax = bw*z*nu1*fcd*1e3/(cot + 1/cot)
    Asw_s = out['VEd']/(z*fyd*1e3*cot)*1e4  # cm2/m
    Asw_s_min = 0.08*math.sqrt(fck)/fyk*bw*1e4  # cm2/m (alpha=90)
    Asw_s_req = max(Asw_s, Asw_s_min)
    Asw = 2*BARS[6] if 6 in BARS else 2*0.283
    Asw = 2*0.283  # cadre HA6 : 2 brins
    s_calc = Asw/Asw_s_req*100   # cm
    s_max = 0.75*d_b*100
    s = math.floor(min(s_calc, s_max)/1.0)  # cm
    out.update(k=k, rho=rho, VRdc=VRdc, VRdmax=VRdmax, Asw_s=Asw_s, Asw_s_min=Asw_s_min, s_calc=s_calc, s_max=s_max, s=s)
    # ELS : quasi permanente et caractéristique
    psi2 = psi2_f if niv == 'etage' else psi2_t
    Mqp = (gG['Mspan'][0]*g + gQ['Mspan'][0]*psi2*q)*Leff**2
    Mk = (gG['Mspan'][0]*g + gQ['Mspan'][0]*q)*Leff**2
    Ast_prov = out['ch_t'][2]
    # contrainte acier sous qp (section fissurée, n = Es/Ec,eff ; on prend n = 15 comme ordre de grandeur)
    x, I = section_fissuree(bw, d_b, Ast_prov, 15)
    sig_s = 15*Mqp*1e-3*(d_b-x)/I
    out.update(Mqp=Mqp, Mk=Mk, x_els=x, I_els=I, sig_s_qp=sig_s)
    # tableaux 7.2N / 7.3N (wk = 0,3 mm)
    T72 = [(160,32),(200,25),(240,16),(280,12),(320,10),(360,8),(400,6),(450,5)]
    T73 = [(160,300),(200,250),(240,200),(280,150),(320,100),(360,50)]
    def lookup(T, s):
        for sv, v in T:
            if s <= sv: return v
        return 0
    out['phi_max'] = lookup(T72, sig_s); out['esp_max'] = lookup(T73, sig_s)
    # flèche 7.4.2
    rho0 = math.sqrt(fck)*1e-3; rho_l = out['As_t']*1e-4/(bw*d_b)
    K = 1.3
    if rho_l <= rho0:
        ld = K*(11 + 1.5*math.sqrt(fck)*rho0/rho_l + 3.2*math.sqrt(fck)*(rho0/rho_l-1)**1.5)
    else:
        ld = K*(11 + 1.5*math.sqrt(fck)*rho0/rho_l)
    fac = min(500/(fyk*out['As_t']/Ast_prov)*1, 1.5)  # 310/sigma_s ~ 500/(fyk As,req/As,prov), plafonné 1,5
    ld_lim = ld*fac
    out.update(rho0=rho0, rho_l=rho_l, ld=ld, fac=fac, ld_lim=ld_lim, ld_reel=Leff/d_b)
    return out

def poutre_bael(g, q, niv):
    Lc = Lx - col_a     # portée libre
    gu, qu = 1.35*g, 1.5*q
    pu = gu+qu; ps = g+q
    alpha = q/(g+q)
    M0 = pu*Lc**2/8; M0s = ps*Lc**2/8
    Ma_B = 0.5*M0          # appui voisin de rive (poutre > 2 travées)
    Ma_C = 0.4*M0          # autres appuis intermédiaires (> 3 travées)
    Ma_A = 0.0
    c1 = max(1+0.3*alpha, 1.05)
    # travée de rive : Mt >= c1 M0 - (Mw+Me)/2 et Mt >= (1.2+0.3a)/2 M0
    Mt1 = max(c1*M0 - (Ma_A+Ma_B)/2, (1.2+0.3*alpha)/2*M0)
    Mt2 = max(c1*M0 - (Ma_B+Ma_C)/2, (1+0.3*alpha)/2*M0)
    Mt1s = max(c1*M0s - (0+0.5*M0s)/2, (1.2+0.3*alpha)/2*M0s)
    Vu = 1.10*pu*Lc/2      # majoration 10 % au 1er appui intermédiaire
    out = dict(Lc=Lc, gu=gu, qu=qu, pu=pu, alpha=alpha, M0=M0, Mt1=Mt1, Mt2=Mt2, MB=Ma_B, MC=Ma_C, Vu=Vu, M0s=M0s, Mt1s=Mt1s, c1=c1)
    for k in ('Mt1', 'MB'):
        out[k+'_f'] = flexion_bael(out[k], bw, d_b)
    Asmin = 0.23*bw*d_b*ft28/fyk*1e4
    out['Asmin'] = Asmin
    out['As_t'] = max(out['Mt1_f']['As'], Asmin); out['As_a'] = max(out['MB_f']['As'], Asmin)
    out['ch_t'] = choose(out['As_t']); out['ch_a'] = choose(out['As_a'])
    tau = Vu*1e-3/(bw*d_b)
    tau_lim = min(0.2*fck/1.5, 5.0)
    At_st = max(gs*(tau - 0.3*ft28*1)/(0.9*fyk)*bw, 0)*1e4  # cm2/m
    At_st_min = 0.4*bw/fyk*1e4
    At_req = max(At_st, At_st_min)
    s_calc = 2*0.283/At_req*100
    s_max = min(0.9*d_b, 0.40)*100
    out.update(tau=tau, tau_lim=tau_lim, At_st=At_st, At_st_min=At_st_min, s_calc=s_calc, s_max=s_max, s=math.floor(min(s_calc, s_max)))
    # ELS : sigma_bc <= 0,6 fc28 (fissuration peu préjudiciable)
    x, I = section_fissuree(bw, d_b, out['ch_t'][2], 15)
    sbc = Mt1s*1e-3*x/I
    out.update(x_els=x, I_els=I, sig_bc=sbc, sig_bc_lim=0.6*fck)
    # flèche : conditions B.6.5,1
    out['f1'] = hb/Lc; out['f1_lim'] = 1/16
    out['f2_lim'] = Mt1s/(10*M0s)
    out['f3'] = out['ch_t'][2]*1e-4/(bw*d_b); out['f3_lim'] = 4.2/fyk
    return out

R['poutre'] = {}
for niv in ('etage', 'terrasse'):
    e = poutre_ec2(beam[niv]['EC2']['g'], beam[niv]['EC2']['q'], niv)
    b_ = poutre_bael(beam[niv]['BAEL']['g'], beam[niv]['BAEL']['q'], niv)
    R['poutre'][niv] = dict(EC2=e, BAEL=b_)

# ---------------- 3. Descente de charges sur le poteau B2 (RDC)
# poutre file 2 -> appui B (1er appui intermédiaire)
rB_ec2_G = gG['R'][1]; rB_ec2_Q = gQ['R'][1]   # coefficient * qL  (enveloppe Q alternée)
dc = {}
pp_sec = sec_b*sec_h*gamma_ba*Ly   # poutre secondaire file B (2 demi-travées de 4,00 m -> 4,00 m)
pp_pot = col_a*col_a*hetage*gamma_ba
pp_amorce = col_a*col_a*1.10*gamma_ba   # avant-poteau de 1,10 m (semelle -> longrine)
for meth in ('EC2', 'BAEL'):
    rows = []
    for niv, label in (('terrasse', 'Plancher terrasse (haut R+2)'), ('etage', 'Plancher haut R+1'), ('etage', 'Plancher haut RDC')):
        gl = beam[niv][meth]['g']; ql = beam[niv][meth]['q']
        if meth == 'EC2':
            RG = rB_ec2_G*gl*Lx; RQ = rB_ec2_Q*ql*Lx
        else:
            RG = 1.10*gl*Lx; RQ = 1.10*ql*Lx
        rows.append(dict(niveau=label, poutre_G=RG, poutre_Q=RQ, secondaire=pp_sec, poteau=pp_pot))
    G = sum(r['poutre_G']+r['secondaire']+r['poteau'] for r in rows) + pp_amorce
    Q = sum(r['poutre_Q'] for r in rows)
    Qf_ = rows[1]['poutre_Q'] + rows[2]['poutre_Q']; Qt_ = rows[0]['poutre_Q']
    Nu = 1.35*G + 1.5*Q; Ns = G + Q
    Nqp = G + psi2_f*Qf_ + psi2_t*Qt_
    dc[meth] = dict(rows=rows, G=G, Q=Q, Nu=Nu, Ns=Ns, Nqp=Nqp, amorce=pp_amorce, rB_G=rB_ec2_G if meth=='EC2' else 1.10, rB_Q=rB_ec2_Q if meth=='EC2' else 1.10)
R['descente'] = dc

# ---------------- 4. Poteau B2 (RDC) 25 x 25
l0_libre = hetage - hb   # longueur libre RDC : longrine (±0) -> sous-face poutre
lf = 0.7*l0_libre
i_g = col_a/math.sqrt(12)
lam = lf/i_g
pot = {}
# BAEL B.8.4,1
Nu = dc['BAEL']['Nu']
alphaB = 0.85/(1+0.2*(lam/35)**2) if lam <= 50 else 0.6*(50/lam)**2
alphaB_eff = alphaB/1.10   # plus de la moitié des charges avant 90 jours
Br = (col_a-0.02)**2
Nb = Br*fck/(0.9*1.5)*1e3
A_th = max((Nu/alphaB_eff - Nb)/fyd*10, 0)   # cm2  (kN / MPa -> cm2 : *10)
A_min = max(4*(4*col_a), 0.002*col_a*col_a*1e4)
A_max = 0.05*col_a*col_a*1e4
A_req = max(A_th, A_min)
chB = choose(A_req, nmin=4, sizes=(12,14,16,20), nmax=4)
NuLim = alphaB_eff*(Nb + chB[2]*fyd/10)
phi_t = 6; st = min(15*chB[1]/10, 40, col_a*100+10)
pot['BAEL'] = dict(l0=l0_libre, lf=lf, lam=lam, alpha=alphaB, alpha_eff=alphaB_eff, Br=Br, Nb=Nb, Nu=Nu, A_th=A_th, A_min=A_min, A_max=A_max, ch=chB, NuLim=NuLim, st=st)

# EC2
NEd = dc['EC2']['Nu']
Ac = col_a*col_a
n = NEd*1e-3/(Ac*fcd)
lam_lim = 20*0.7*1.1*0.7/math.sqrt(n)
cov = 0.030; phit = 0.006
def ec2_col(phi, nb=4):
    As = nb*BARS[phi]*1e-4
    d = col_a - cov - phit - phi/2000
    ds = col_a - d
    omega = As*fyd/(Ac*fcd)
    # imperfections et excentricité minimale
    ei = lf/400
    e0 = max(col_a/30, 0.020)
    # fluage EC2 annexe B : RH 70 %, t0 = 28 j, h0 = 2Ac/u
    RH = 70.0; h0 = 2*Ac/(4*col_a)*1000; fcm = fck+8
    phiRH = 1 + (1-RH/100)/(0.1*h0**(1/3))
    bfcm = 16.8/math.sqrt(fcm); bt0 = 1/(0.1+28**0.20)
    phi_inf = phiRH*bfcm*bt0
    ratio = dc['EC2']['Nqp']/NEd
    phief = phi_inf*ratio
    beta = 0.35 + fck/200 - lam/150
    Kphi = max(1 + beta*phief, 1.0)
    nu_ = 1+omega; nbal = 0.4
    Kr = min((nu_-n)/(nu_-nbal), 1.0)
    eyd = fyd/Es
    inv_r0 = eyd/(0.45*d)
    inv_r = Kr*Kphi*inv_r0
    e2 = inv_r*lf**2/10
    M0Ed = NEd*ei
    M2 = NEd*e2
    MEd = max(M0Ed + M2, NEd*e0)
    MRd = mrd_at(NEd, As, d, ds)
    return dict(phi=phi, As=As*1e4, d=d, omega=omega, ei=ei, e0=e0, RH=RH, h0=h0, phi_inf=phi_inf, ratio=ratio, phief=phief,
                beta=beta, Kphi=Kphi, Kr=Kr, inv_r0=inv_r0, inv_r=inv_r, e2=e2, M0Ed=M0Ed, M2=M2, MEd=MEd, MRd=MRd)

def NM_rect(x, As_half, d, ds, h=None, b=None):
    """effort normal et moment résistants (diagramme rectangulaire, pivots B/C), aciers symétriques"""
    h = h or col_a; b = b or col_a
    ecu, ec2_ = 0.0035, 0.0020
    if x <= h:
        kappa = ecu/x
    else:
        kappa = ec2_/(x - (1-ec2_/ecu)*h)
    def eps(y): return kappa*(x - y)   # compression positive, y depuis la fibre comprimée
    yb = min(0.8*x, h)
    Fc = b*yb*fcd*1e3
    def sig(e): return max(min(e*Es, fyd), -fyd)
    F1 = As_half*sig(eps(ds))*1e3   # acier comprimé
    F2 = As_half*sig(eps(d))*1e3    # acier tendu (signe)
    N = Fc + F1 + F2
    M = Fc*(h/2 - yb/2) + F1*(h/2-ds) - F2*(d-h/2)
    return N, M

def mrd_at(N, As, d, ds):
    lo, hi = 0.01*col_a, 6*col_a
    for _ in range(200):
        mid = (lo+hi)/2
        Nm, _ = NM_rect(mid, As/2, d, ds)
        if Nm < N: lo = mid
        else: hi = mid
    return NM_rect((lo+hi)/2, As/2, d, ds)[1]

for phi in (12, 14, 16, 20):
    r = ec2_col(phi)
    if r['MRd'] >= r['MEd']:
        break
Asmin_ec2 = max(0.10*NEd/fyd*10, 0.002*Ac*1e4)
pot['EC2'] = dict(l0=l0_libre, lf=lf, lam=lam, n=n, lam_lim=lam_lim, NEd=NEd, Asmin=Asmin_ec2, Asmax=0.04*Ac*1e4, **r,
                  st=min(20*r['phi']/10, col_a*100, 40))
R['poteau'] = pot

# ---------------- 5. Semelle isolée sous B2 (sol : contrainte ELS admise 0,20 MPa, hypothèse)
qadm = 0.20  # MPa
cov_f = 0.05
sem = {}
for meth in ('BAEL', 'EC2'):
    Ns = dc[meth]['Ns']; Nu = dc[meth]['Nu']
    # poids propre semelle + terres estimé à 5 % de Ns puis vérifié
    A = math.ceil(math.sqrt(Ns/(qadm*1e3))*20)/20
    while True:   # on agrandit par pas de 5 cm jusqu'à q_ELS <= q_adm (poids propre + terres compris)
        d = max((A-col_a)/4, 0.15)
        h = math.ceil((d + cov_f)*20)/20
        d = h - cov_f
        pp = A*A*h*gamma_ba + (A*A - col_a**2)*(1.50 - h)*18.0   # semelle + terres (fond à -1,50, 18 kN/m3)
        q_els = (Ns + pp)/(A*A)*1e-3
        if q_els <= qadm: break
        A = round(A + 0.05, 2)
    out = dict(A=A, h=h, d=d, pp=pp, q_els=q_els, Ns=Ns, Nu=Nu)
    if meth == 'BAEL':
        As_u = Nu*(A-col_a)/(8*d*fyd)*10    # cm2 (kN.m / (m.MPa) -> *10)
        sig_ser = min(2/3*fyk, max(0.5*fyk, 110*math.sqrt(1.6*ft28)))   # fissuration préjudiciable
        As_s = Ns*(A-col_a)/(8*d*sig_ser)*10
        As = max(As_u, As_s)
        out.update(As_u=As_u, sig_ser=sig_ser, As_s=As_s, As=As, cond_d=((A-col_a)/4, A-col_a))
    else:
        ze = A/4 - 0.35*col_a; zi = 0.9*d
        Fs = (Nu/2)*ze/zi
        As_t = Fs/fyd*10
        Asmin = max(0.26*fctm/fyk*A*d, 0.0013*A*d)*1e4
        As = max(As_t, Asmin)
        # poinçonnement 6.4.4 : balayage a de 0,1d à 2d
        k = min(1+math.sqrt(200/(d*1000)), 2.0)
        sig_net = Nu/(A*A)  # kPa
        worst = None
        for i in range(1, 41):
            a = 2*d*i/40
            u = 4*col_a + 2*math.pi*a
            Ain = col_a**2 + 4*col_a*a + math.pi*a*a
            if math.sqrt(Ain) > A:  # contour hors semelle
                break
            Vred = Nu - sig_net*Ain
            vEd = Vred*1e-3/(u*d)
            nb_ = choose(As, nmin=4, sizes=(10,12,14), nmax=12)
            rho = min(nb_[2]*1e-4/(A*d), 0.02)
            vmin = 0.035*k**1.5*math.sqrt(fck)
            vRd = max(0.12*k*(100*rho*fck)**(1/3), vmin)*2*d/a
            r_ = vEd/vRd
            if worst is None or r_ > worst['ratio']:
                worst = dict(a=a, u=u, Vred=Vred, vEd=vEd, vRd=vRd, ratio=r_)
        out.update(ze=ze, zi=zi, Fs=Fs, As_t=As_t, Asmin=Asmin, As=As, poinc=worst, k=k)
    out["ch"] = choose(out["As"], nmin=4, sizes=(12,), nmax=14)
    out['esp'] = (A - 2*cov_f)/(out['ch'][0]-1)*100
    sem[meth] = out
R['semelle'] = sem

# ---------------- 6. Longrine A1-B1 (façade sud, RDC) 20 x 40
bl, hl = 0.20, 0.40
dl = hl - 0.05 - 0.006 - 0.006   # enrobage 50 mm (contact terre)
dl = 0.33
g_mur = mur*(hetage - hb)
g_l = g_mur + bl*hl*gamma_ba
lon = {}
# EC2 : élastique, G seul (pas de Q), coefficients 4 travées
gu = 1.35*g_l
MB = abs(gG['Msup'][1])*gu*Lx**2; Mt = gG['Mspan'][0]*gu*Lx**2
V = gG['Vr'][0]*gu*Lx
fB = flexion_ec2(MB, bl, dl); fT = flexion_ec2(Mt, bl, dl)
Asmin = max(0.26*fctm/fyk*bl*dl, 0.0013*bl*dl)*1e4
As_a = max(fB['As'], Asmin); As_t = max(fT['As'], Asmin)
k = min(1+math.sqrt(200/(dl*1000)), 2.0)
ch_a = choose(As_a); ch_t = choose(As_t)
rho = min(ch_a[2]*1e-4/(bl*dl), 0.02)
VRdc = max(0.12*k*(100*rho*fck)**(1/3), 0.035*k**1.5*math.sqrt(fck))*bl*dl*1e3
# fissuration XC2 : contrôle sous quasi-permanente (= G)
Mqp = abs(gG['Msup'][1])*g_l*Lx**2
x, I = section_fissuree(bl, dl, ch_a[2], 15)
sig_s = 15*Mqp*1e-3*(dl-x)/I
lon['EC2'] = dict(g=g_l, g_mur=g_mur, gu=gu, MB=MB, Mt=Mt, V=V, fB=fB, fT=fT, Asmin=Asmin, As_a=As_a, As_t=As_t, ch_a=ch_a, ch_t=ch_t, VRdc=VRdc,
                  Mqp=Mqp, sig_s=sig_s, s_cadres=min(0.75*dl*100, 0.75*dl*100))
# BAEL : méthode forfaitaire (Q = 0 -> alpha = 0), fissuration préjudiciable
Lc = Lx - col_a
pu = 1.35*g_l; M0 = pu*Lc**2/8; M0s = g_l*Lc**2/8
MBb = 0.5*M0; Mtb = max(1.05*M0 - (0+MBb)/2, 1.2/2*M0)
fBb = flexion_bael(MBb, bl, dl); fTb = flexion_bael(Mtb, bl, dl)
sig_bar = min(2/3*fyk, max(0.5*fyk, 110*math.sqrt(1.6*ft28)))
MBs = 0.5*M0s
# section d'acier ELS : on augmente jusqu'à sigma_s <= sigma_bar
def As_els(M, b, d):
    A = 1.0
    while True:
        x_, I_ = section_fissuree(b, d, A, 15)
        s_ = 15*M*1e-3*(d-x_)/I_
        if s_ <= sig_bar: return A, s_
        A += 0.01
As_s_a, sa = As_els(MBs, bl, dl)
Asmin_b = 0.23*bl*dl*ft28/fyk*1e4
As_ab = max(fBb['As'], As_s_a, Asmin_b)
Mtbs = max(1.05*M0s - MBs/2, 0.6*M0s)
As_s_t, st_ = As_els(Mtbs, bl, dl)
As_tb = max(fTb['As'], As_s_t, Asmin_b)
Vu = 1.10*pu*Lc/2
lon['BAEL'] = dict(g=g_l, Lc=Lc, pu=pu, M0=M0, MB=MBb, Mt=Mtb, fB=fBb, fT=fTb, sig_bar=sig_bar, MBs=MBs, Mts=Mtbs,
                   As_s_a=As_s_a, As_s_t=As_s_t, Asmin=Asmin_b, As_a=As_ab, As_t=As_tb, ch_a=choose(As_ab), ch_t=choose(As_tb), Vu=Vu,
                   tau=Vu*1e-3/(bl*dl), tau_lim=min(0.15*fck/1.5, 4.0))
R['longrine'] = lon

json.dump(R, open('/home/user/r2/resultats_structure.json', 'w'), indent=1, default=float)

def p(*a): print(*a)
p('Gf', Gf, 'Gt', Gt)
for niv in ('etage','terrasse'):
    e = R['poutre'][niv]['EC2']; b = R['poutre'][niv]['BAEL']
    p(niv, 'EC2 g q', beam[niv]['EC2'], 'BAEL', beam[niv]['BAEL'])
    p(' EC2 Mt1 %.1f MB %.1f VEd %.1f As_t %.2f %s As_a %.2f %s s %d VRdc %.1f VRdmax %.1f sig_s %.0f phi %d esp %d l/d %.1f lim %.1f' % (e['Mt1'], e['MB'], e['VEd'], e['As_t'], e['ch_t'], e['As_a'], e['ch_a'], e['s'], e['VRdc'], e['VRdmax'], e['sig_s_qp'], e['phi_max'], e['esp_max'], e['ld_reel'], e['ld_lim']))
    p(' BAEL M0 %.1f Mt1 %.1f MB %.1f Vu %.1f As_t %.2f %s As_a %.2f %s tau %.2f s %d sbc %.1f f1 %.3f f2 %.3f f3 %.4f/%.4f' % (b['M0'], b['Mt1'], b['MB'], b['Vu'], b['As_t'], b['ch_t'], b['As_a'], b['ch_a'], b['tau'], b['s'], b['sig_bc'], b['f1'], b['f2_lim'], b['f3'], b['f3_lim']))
p('coefs G', {k: [round(x,4) for x in v] for k, v in gG.items()})
p('coefs Q', {k: [round(x,4) for x in v] for k, v in gQ.items()})
for m in ('EC2','BAEL'):
    p(m, 'G %.1f Q %.1f Nu %.1f Ns %.1f Nqp %.1f' % (dc[m]['G'], dc[m]['Q'], dc[m]['Nu'], dc[m]['Ns'], dc[m]['Nqp']))
p('poteau BAEL', {k: (round(v,4) if isinstance(v,float) else v) for k,v in pot['BAEL'].items()})
p('poteau EC2', {k: (round(v,4) if isinstance(v,float) else v) for k,v in pot['EC2'].items()})
for m in ('BAEL','EC2'):
    p('semelle', m, {k: (round(v,4) if isinstance(v,float) else v) for k,v in sem[m].items()})
for m in ('BAEL','EC2'):
    p('longrine', m, {k: (round(v,3) if isinstance(v,float) else v) for k,v in lon[m].items() if not isinstance(v, dict)})
