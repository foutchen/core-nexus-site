# -*- coding: utf-8 -*-
"""Calcul de contrôle des lots techniques du R+2 (plomberie, climatisation-ventilation, électricité).
Chaque valeur d'hypothèse est signalée comme telle dans les épisodes."""
import math, json
R = {}
# ---------------- Plomberie
app = [('Évier (cuisine)', 0.20, 1), ('Lave-linge', 0.20, 1), ('Lavabo', 0.20, 2), ('Douche', 0.20, 2), ('WC à réservoir', 0.12, 2)]
x = sum(n for _, _, n in app); Sq = sum(q*n for _, q, n in app)
y = 0.8/math.sqrt(x-1); Qp = y*Sq
def diam(Q, v): return math.sqrt(4*Q*1e-3/(math.pi*v))*1000
X3 = 3*x; S3 = 3*Sq; y3 = 0.8/math.sqrt(X3-1); Q3 = y3*S3
pers = 5; conso = 100; jours = 2; nlog = 3
V = pers*conso*nlog*jours/1000
# surpresseur
H_geo = 2*3.06 + 1.20 + 1.0   # du sol de la bâche (-1 m) au point le plus haut (douche R+2, 1,20 m au-dessus du plancher)
P_res = 15.0                   # pression résiduelle visée au robinet (m) : hypothèse
pertes = 0.20*(H_geo + P_res)  # pertes de charge estimées à 20 % : hypothèse
HMT = H_geo + P_res + pertes
# eaux pluviales
S_toit = 15.45*8.25
i_pl = 0.075   # L/s/m2 (valeur DROM du DTU 60.11 P3, prise par analogie tropicale)
Q_pl = S_toit*i_pl
sec_req = S_toit*1.0   # 1 cm2 de descente par m2 de toiture
R['plomberie'] = dict(app=app, x=x, Sq=Sq, y=y, Qp=Qp, D_log_v1=diam(Qp, 1.0), X3=X3, S3=S3, y3=y3, Q3=Q3, D_col_v15=diam(Q3, 1.5),
                      V=V, H_geo=H_geo, P_res=P_res, pertes=pertes, HMT=HMT, Qh=Q3*3.6, S_toit=S_toit, Q_pl=Q_pl, sec_req=sec_req,
                      n_desc=2, sec_desc=2*math.pi*10**2/4)
# ---------------- Climatisation : séjour du R+1 (8,20 x 3,80 m, façade sud vitrée), bilan simplifié
Te, Ti = 32.0, 26.0; dT = Te-Ti
A_sol = 8.20*3.80; H_s = 2.80
U_mur = 2.4; A_mur = 8.20*H_s - 6.0       # façade sud : murs (parpaing 20 enduit, hypothèse U)
U_vit = 5.8; A_vit = 6.0                   # 2 baies de 2,00 x 1,50 m simple vitrage (hypothèse U)
I_sol = 120.0; FS = 0.80; Cm = 0.40        # rayonnement sur la façade (hypothèse), facteur solaire du vitrage, masque du balcon
Q_mur = U_mur*A_mur*dT
Q_vit = U_vit*A_vit*dT
Q_sol = A_vit*I_sol*FS*Cm
n_occ = 5; Q_occ_s = n_occ*72; Q_occ_l = n_occ*45
Q_ecl = 6*A_sol                            # 6 W/m2 éclairage LED (hypothèse)
Q_eq = 300.0                               # télévision, box, divers (hypothèse)
qv = 90.0/3600                             # m3/s : renouvellement d'air (ordre de grandeur arrêté 1982 pour un F3)
rho, cp = 1.2, 1005.0
Q_air_s = rho*cp*qv*dT
w_e, w_i = 0.0242, 0.0116                  # kg/kg : 32 °C 80 % HR et 26 °C 55 % HR (diagramme de l'air humide)
Q_air_l = rho*qv*2.45e6*(w_e-w_i)
Qs = Q_mur + Q_vit + Q_sol + Q_occ_s + Q_ecl + Q_eq + Q_air_s
Ql = Q_occ_l + Q_air_l
Qt = Qs + Ql
Qt_m = Qt*1.10                             # marge 10 % (hypothèse)
btu = Qt_m*3.412
R['clim'] = dict(Te=Te, Ti=Ti, A_sol=A_sol, U_mur=U_mur, A_mur=A_mur, U_vit=U_vit, A_vit=A_vit, I_sol=I_sol, FS=FS, Cm=Cm,
                 Q_mur=Q_mur, Q_vit=Q_vit, Q_sol=Q_sol, Q_occ_s=Q_occ_s, Q_occ_l=Q_occ_l, Q_ecl=Q_ecl, Q_eq=Q_eq,
                 qv=qv*3600, Q_air_s=Q_air_s, Q_air_l=Q_air_l, Qs=Qs, Ql=Ql, Qt=Qt, Qt_m=Qt_m, btu=btu,
                 split=12000 if btu <= 12000 else 18000, ratio_m2=Qt_m/A_sol)
# ---------------- Électricité : un logement (monophasé 230 V)
U = 230.0
charges = [  # (usage, puissance W, ku, ks)
 ('Éclairage LED (12 points)', 12*12, 1.0, 1.0),
 ('Prises de courant (3 circuits)', 3*1500, 1.0, 0.2),
 ('Climatiseur séjour 12 000 BTU/h', 1100, 1.0, 1.0),
 ('Climatiseurs chambres 2 x 9 000 BTU/h', 2*850, 1.0, 1.0),
 ('Chauffe-eau électrique 100 L', 1500, 1.0, 1.0),
 ('Réfrigérateur', 200, 1.0, 1.0),
 ('Lave-linge', 2200, 1.0, 0.5),
 ('Four ou plaque électrique d\'appoint', 2000, 1.0, 0.5),
]
P_inst = sum(p for _, p, _, _ in charges)
P_abs = sum(p*ku*ks for _, p, ku, ks in charges)
cosphi = 0.9
Ib = P_abs/(U*cosphi)
L = 25.0; S = 10.0; rho1 = 0.0237  # Ohm.mm2/m (Schneider, cuivre) ; X = 0,08 mOhm/m
X = 0.08e-3
dU = 2*Ib*(rho1/S*cosphi + X*math.sqrt(1-cosphi**2))*L
dUp = dU/U*100
# circuit climatiseur séjour : 2,5 mm2, 20 A, 18 m
Ib2 = 1100/(U*0.9); L2 = 18; S2 = 2.5
dU2 = 2*Ib2*(rho1/S2*0.9 + X*math.sqrt(1-0.81))*L2
R['elec'] = dict(charges=charges, P_inst=P_inst, P_abs=P_abs, cosphi=cosphi, Ib=Ib, L=L, S=S, rho1=rho1, dU=dU, dUp=dUp,
                 Ib2=Ib2, dU2p=dU2/U*100, RA_max=50/0.03, disj=40 if Ib <= 40 else 63)
json.dump(R, open('resultats_mep.json', 'w'), indent=1, ensure_ascii=False)
for k, v in R.items():
    print(k, {a: (round(b, 3) if isinstance(b, float) else b) for a, b in v.items() if a not in ('app', 'charges')})
