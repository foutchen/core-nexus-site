# -*- coding: utf-8 -*-
"""Lots techniques du R+2 sur le plan 2 : eau, assainissement, pluie, climatisation, ventilation, électricité, éclairage, groupe.
Écrit resultats_lots.json. Les hypothèses sont nommées ; les formules sont celles du skill conception-maison et des sources citées dans les épisodes."""
import math, json, os
import maison as m
R = {}; D = lambda Q, v: math.sqrt(4*Q*1e-3/(math.pi*v))*1000
# ---------- occupants et réserve
occ, conso, jours = 12, 150, 3
R['eau'] = E = dict(occupants=occ, conso=conso, jours=jours, besoin_jour=occ*conso/1000, reserve=occ*conso*jours/1000, bache=6.0)
app = [('Évier de cuisine', .20, 1), ('Lave-linge', .20, 1), ('Bac à laver', .20, 1), ('Lavabo', .20, 2), ('Baignoire', .33, 1), ('Douche', .20, 1), ('WC à réservoir', .12, 2)]
n = sum(a[2] for a in app); S = sum(a[1]*a[2] for a in app); y = .8/math.sqrt(n-1); E.update(appareils=app, n=n, somme=S, y=y, Q=y*S, D15=D(y*S, 1.5), D10=D(y*S, 1.0))
n3, S3 = 3*n, 3*S; y3 = .8/math.sqrt(n3-1); Q3 = y3*S3; E.update(n3=n3, somme3=S3, y3=y3, Q3=Q3, D3=D(Q3, 1.5), Qh=Q3*3.6)
Hg = 1.50+2*m.H+2.10; Pr = 15.0; pc = .20*(Hg+Pr); HMT = Hg+Pr+pc; E.update(Hgeo=Hg, residuelle=Pr, pertes=pc, HMT=HMT, Phyd=9.81*Q3*1e-3*HMT, Pabs=9.81*Q3*1e-3*HMT/.5, moteur=.75)
# ---------- évacuations
fos = (3, 5, 1, 9); Vf = 3+(9-5); Le = 3.5; la = 2.0; ep = .15
he = 1.30; Vutile = (Le-2*ep)*(la-2*ep)*he; Hext = .20+he+.35+.15; Vext = Le*la*Hext; Vint = (Le-2*ep)*(la-2*ep)*(he+.35); P = (Vext-Vint)*25
L = 14.5-3.7+2.0
R['assainissement'] = dict(pieces_principales=9, volume=Vf, utile=Vutile, Hext=Hext, Vext=Vext, Vbeton=Vext-Vint, poids=P, poussee_max=Vext*10, securite_max=P/(Vext*10), nappe_max=P/(1.05*Le*la*10),
    collecteur=L, pente=.02, chute=L*.02, infiltration=11.5*2.75, charge=occ*conso/(11.5*2.75))
toit = 15.45*8.25+(11.525+.125)*1.20; i = 270
R['pluie'] = dict(toit=toit, i=i, Q=toit*i/3600, section=toit, desc=2, D=100, section_desc=2*math.pi*25, trop_pleins=2)
# jusqu'au caniveau de la rue : un tuyau enterré Ø 125 (intérieur 118,6 mm) par côté, 1 %, Manning n = 0,011
R['pluie'].update(Q_cote=toit*i/7200, Q125=math.pi*.1186**2/4*(.1186/4)**(2/3)*.1/.011*1000, trajet_rue=18, descente_rue=.18)
# ---------- climatisation
def h_air(T, w): return 1.006*T+w*(2501+1.86*T)
Te, Ti = 32, 26; we, wi = .0242, .0116; dh = h_air(Te, we)-h_air(Ti, wi)
def bilan(S, pers, air, vit, mur, app, toit=0, Ut=0, sol=38.4):
    """vit : m2 de vitrage ; sol : soleil reçu par m2 de vitrage ombré (120 W/m2 x 0,80 x 0,40), hypothèse"""
    o = {'Air neuf': air*pers*1.16/3600*dh*1000, 'Personnes': 130*pers, 'Éclairage': 6*S, 'Appareils': app, 'Soleil par les vitrages': vit*sol, 'Chaleur par les vitrages': vit*5.8*(Te-Ti), 'Murs de façade': mur*2.4*(Te-Ti), 'Toit': toit*Ut*15}
    t = sum(o.values()); return dict(postes=o, total=t, marge=t*1.10, btu=t*1.10*3.412, W_m2=t*1.1/S)
So = m.surf('Séjour et repas')+m.surf('Entrée')+m.surf('Cuisine'); vit = 14.4+5.76; mu = (7.45*m.HSP-14.4)+(3.7*m.HSP-5.76)
Sc = m.surf('Chambre 1'); muc = 3.675*m.HSP-2.61
C = dict(Te=Te, Ti=Ti, we=we, wi=wi, he=h_air(Te, we), hi=h_air(Ti, wi), dh=dh, S_ouvert=So, volume=So*m.HSP,
    sejour=bilan(So, 6, 25, vit, mu, 800), sejour_toit_nu=bilan(So, 6, 25, vit, mu, 800, So, 3.3), sejour_toit_isole=bilan(So, 6, 25, vit, mu, 800, So, .6), chambre=bilan(Sc, 2, 25, 2.61, muc, 100))
C['condensats'] = 25*6*1.16*(we-wi)  # L/h environ (air neuf seul)
R['clim'] = C
R['ventilation'] = dict(extraits=[('Cuisine', 105), ('Salle de bains', 30), ("Salle d'eau", 15)], total=150, air_neuf_pers=25)
# ---------- électricité d'un logement
ch = [('Éclairage LED', 470, 1.0), ('Prises de courant (3 circuits)', 4500, .2), ('Climatiseur du séjour', 2000, 1.0), ('Climatiseurs des chambres (2)', 1700, 1.0), ('Chauffe-eau 100 L', 1500, 1.0), ('Réfrigérateur', 200, 1.0), ('Lave-linge', 2200, .5), ('Plaque et four', 6000, .4)]
Pi, Pu = sum(c[1] for c in ch), sum(c[1]*c[2] for c in ch); U, cf = 230.0, .9; Ib = Pu/(U*cf); rho, X = .0237, .08e-3; sf = math.sqrt(1-cf*cf)
dU = lambda I, L, S: 2*I*(rho/S*cf+X*sf)*L/U*100
R['elec'] = dict(charges=ch, installee=Pi, utilisee=Pu, Ib=Ib, disj=60, L=20, sections={str(s): dU(Ib, 20, s) for s in (10, 16, 25)}, clim=dict(I=2000/(U*cf), dU=dU(2000/(U*cf), 15, 2.5)), plaque=dict(I=6000/U, dU=dU(6000/U, 12, 6)), RA=50/.03)
ge = [('Éclairage des 3 logements et des parties communes', 3*470+100), ('Réfrigérateurs', 600), ('Prises, moitié du foisonnement', 3*450), ('Un climatiseur de chambre par logement', 3*850), ('Surpresseur', 750/.75)]
Pg = sum(c[1] for c in ge); R['groupe'] = dict(charges=ge, P=Pg, S=Pg/1000/.8, demarrage=(Pg-1000)/1000/.8+1.0/.8*3, choix=12, tout=3*Pu/1000/.9)
# ---------- éclairage : nombre de luminaires = E x S / (utilance x 0,8 x flux)
ec = []
for nom, lux, flux in (('Séjour et repas', 150, 800), ('Cuisine', 350, 800), ('Chambre 1', 150, 800), ('Chambre 2', 150, 800), ('Salle de bains', 250, 800), ("Salle d'eau", 250, 800), ('Buanderie', 200, 800), ('Entrée', 100, 800), ('Dégagement', 100, 800), ('Dressing', 150, 800)):
    s = m.surf(nom); nb = lux*s/(.5*.8*flux); k = max(1, round(nb+.2)); ec.append(dict(piece=nom, S=s, lux=lux, calcul=nb, nb=k, obtenu=k*.5*.8*flux/s))
R['eclairage'] = ec
# ---------- soleil : ombre d'un débord horizontal sur une baie
def ombre(debord, h_haut, h_baie, alt): return max(0, min(h_baie, debord*math.tan(math.radians(alt))-h_haut))
a6, a12 = m.soleil(23.44, 12)[0], m.soleil(-23.44, 12)[0]
R['soleil'] = dict(juin=a6, dec=a12, equinoxe=m.soleil(0, 12)[0],
    balcon_sud_dec=ombre(1.20, H0 := m.H-.24-2.4, 2.4, a12), jeu_sud=H0,
    nord_050=ombre(.50, .10, 1.45, a6), nord_080=ombre(.80, .10, 1.45, a6), nord_080_cuisine=ombre(.80, .10, 2.40, a6), nord_100_cuisine=ombre(1.0, .10, 2.4, a6), necessaire_chambre=(1.45+.10)/math.tan(math.radians(a6)), necessaire_cuisine=(2.4+.10)/math.tan(math.radians(a6)),
    heures={h: [tuple(round(v, 1) for v in m.soleil(d, h)) for d in (23.44, 0, -23.44)] for h in range(7, 18)})
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resultats_lots.json'), 'w'), indent=1, ensure_ascii=False)
if __name__ == '__main__': print(json.dumps(R, indent=0, ensure_ascii=False))
