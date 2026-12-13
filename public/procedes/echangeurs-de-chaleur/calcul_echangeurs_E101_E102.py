#!/usr/bin/env python3
"""Core & Nexus · Dimensionnement d'un échangeur tubes-calandre par la méthode de Kern.
Exemple : unité type de préchauffe de brut (E-101 : brut / gazole ; E-102 : brut / résidu).
Script de vérification indépendant de la feuille Excel : mêmes données, calcul refait ici en Python.
Document pédagogique : un équipement réel est dimensionné et validé par un ingénieur habilité,
avec les logiciels (HTRI, Aspen EDR...) et les normes du projet (TEMA, API 660, ASME VIII).
Lancer : python3 calcul_echangeurs_E101_E102.py
"""
import math

# ------------------------------------------------------------------ données
# Côté tubes : le brut (il encrasse ; l'intérieur des tubes se nettoie plus facilement).
# Côté calandre : le gazole (E-101) ou le résidu (E-102).
# Toutes les propriétés sont des hypothèses pédagogiques, prises à la température moyenne de chaque fluide.
BRUT_KG_S = 56_000 / 3600          # 10 000 barils/jour ≈ 66 m³/h ≈ 56 t/h
CAS = {
 "E-101": dict(
   # brut (froid, côté tubes)
   mc=BRUT_KG_S, tc1=40.0, tc2=90.0, cpc=2000.0, rhoc=835.0, muc=2.5e-3, kc=0.130,
   # gazole (chaud, côté calandre)
   th1=220.0, th2=110.0, cph=2500.0, rhoh=745.0, muh=0.55e-3, muw=1.0e-3, kh=0.120,
   # géométrie retenue
   do=0.0254, e=0.00211, kw=50.0, pas="triangulaire", pt=0.03175,
   Nt=136, Np=4, L=6.096, Ds=0.53, B=0.16,
   # encrassement (m².K/W)
   Rfi=0.0004, Rfo=0.0003),
 "E-102": dict(
   mc=BRUT_KG_S, tc1=90.0, tc2=130.0, cpc=2200.0, rhoc=805.0, muc=1.3e-3, kc=0.125,
   th1=330.0, th2=250.0, cph=2700.0, rhoh=800.0, muh=3.0e-3, muw=9.0e-3, kh=0.110,
   do=0.0254, e=0.00211, kw=50.0, pas="carré", pt=0.03175,
   Nt=82, Np=2, L=6.096, Ds=0.45, B=0.23,
   Rfi=0.0004, Rfo=0.0005),
}
# Constantes du diamètre de faisceau Db = do (Nt/K1)^(1/n1), pas = 1,25 do
# (Coulson & Richardson's Chemical Engineering, vol. 6, Sinnott, tableau 12.4)
K1N1 = {("triangulaire", 1): (0.319, 2.142), ("triangulaire", 2): (0.249, 2.207),
        ("triangulaire", 4): (0.175, 2.285), ("triangulaire", 6): (0.0743, 2.499),
        ("carré", 1): (0.215, 2.207), ("carré", 2): (0.156, 2.291),
        ("carré", 4): (0.158, 2.263), ("carré", 6): (0.0402, 2.617)}

def calcul(d):
    r = {}
    # Étape 1 : bilan thermique
    r["Q"] = d["mc"] * d["cpc"] * (d["tc2"] - d["tc1"])                 # W
    r["mh"] = r["Q"] / (d["cph"] * (d["th1"] - d["th2"]))               # kg/s
    # Étape 2 : DTLM à contre-courant et facteur F (1 passe calandre, 2n passes tubes)
    dt1, dt2 = d["th1"] - d["tc2"], d["th2"] - d["tc1"]
    r["DTLM"] = (dt1 - dt2) / math.log(dt1 / dt2)
    R = (d["th1"] - d["th2"]) / (d["tc2"] - d["tc1"])
    P = (d["tc2"] - d["tc1"]) / (d["th1"] - d["tc1"])
    S = math.sqrt(R * R + 1)
    r["R"], r["P"] = R, P
    r["F"] = S / (R - 1) * math.log((1 - P) / (1 - P * R)) / math.log((2 - P * (R + 1 - S)) / (2 - P * (R + 1 + S)))
    # Étape 4 : côté tubes (Dittus-Boelter, fluide chauffé : n = 0,4)
    di = d["do"] - 2 * d["e"]; r["di"] = di
    at = math.pi * di ** 2 / 4
    r["v"] = d["mc"] / d["rhoc"] / (d["Nt"] / d["Np"] * at)
    r["Re_t"] = d["rhoc"] * r["v"] * di / d["muc"]
    r["Pr_t"] = d["cpc"] * d["muc"] / d["kc"]
    r["hi"] = 0.023 * r["Re_t"] ** 0.8 * r["Pr_t"] ** 0.4 * d["kc"] / di
    # contrôle : Gnielinski (valable 3 000 < Re < 5·10^6)
    f = (0.790 * math.log(r["Re_t"]) - 1.64) ** -2
    nu_g = (f / 8) * (r["Re_t"] - 1000) * r["Pr_t"] / (1 + 12.7 * math.sqrt(f / 8) * (r["Pr_t"] ** (2 / 3) - 1))
    r["hi_gnielinski"] = nu_g * d["kc"] / di
    # Étape 5 : côté calandre (Kern)
    k1, n1 = K1N1[(d["pas"], d["Np"])]
    r["Db"] = d["do"] * (d["Nt"] / k1) ** (1 / n1)
    r["As"] = (d["pt"] - d["do"]) * d["Ds"] * d["B"] / d["pt"]
    r["Gs"] = r["mh"] / r["As"]
    r["us"] = r["Gs"] / d["rhoh"]
    if d["pas"] == "triangulaire":
        r["De"] = 3.464 * d["pt"] ** 2 / (math.pi * d["do"]) - d["do"]
    else:
        r["De"] = 4 * d["pt"] ** 2 / (math.pi * d["do"]) - d["do"]
    r["Re_s"] = r["Gs"] * r["De"] / d["muh"]
    r["Pr_s"] = d["cph"] * d["muh"] / d["kh"]
    r["phi"] = (d["muh"] / d["muw"]) ** 0.14
    r["ho"] = 0.36 * d["kh"] / r["De"] * r["Re_s"] ** 0.55 * r["Pr_s"] ** (1 / 3) * r["phi"]
    # Étape 6 : coefficient global (rapporté à la surface extérieure des tubes)
    r["Rw"] = d["do"] * math.log(d["do"] / di) / (2 * d["kw"])
    r["U_propre"] = 1 / (1 / r["ho"] + r["Rw"] + d["do"] / (di * r["hi"]))
    r["U"] = 1 / (1 / r["ho"] + d["Rfo"] + r["Rw"] + d["do"] / di * d["Rfi"] + d["do"] / (di * r["hi"]))
    # Étape 7 : surface nécessaire, surface installée, marge
    r["A_req"] = r["Q"] / (r["U"] * r["F"] * r["DTLM"])
    r["A_inst"] = d["Nt"] * math.pi * d["do"] * d["L"]
    r["marge"] = r["A_inst"] / r["A_req"] - 1
    # Étape 8 : pertes de charge
    ft = 0.014 + 1.056 * r["Re_t"] ** -0.42                           # Darcy, tubes lisses (Drew, Koo, McAdams)
    r["dP_t"] = d["Np"] * (ft * d["L"] / di + 4) * d["rhoc"] * r["v"] ** 2 / 2   # 4 hauteurs dynamiques par passe (Kern)
    r["Nb"] = round(d["L"] / d["B"]) - 1
    fs = 1.728 * r["Re_s"] ** -0.188                                   # Kern, calandre
    r["dP_s"] = fs * r["Gs"] ** 2 * d["Ds"] * (r["Nb"] + 1) / (2 * d["rhoh"] * r["De"] * r["phi"])
    # Étape 9 : contrôle par la méthode NTU-efficacité
    Cc, Ch = d["mc"] * d["cpc"], r["mh"] * d["cph"]
    Cmin, Cmax = min(Cc, Ch), max(Cc, Ch); Cr = Cmin / Cmax
    def eff(ntu):
        s = math.sqrt(1 + Cr * Cr); x = math.exp(-ntu * s)
        return 2 / (1 + Cr + s * (1 + x) / (1 - x))
    r["Cr"] = Cr
    r["NTU_req"] = r["U"] * r["A_req"] / Cmin
    r["eps_req"] = eff(r["NTU_req"])
    r["eps_bilan"] = r["Q"] / (Cmin * (d["th1"] - d["tc1"]))
    r["NTU_inst"] = r["U"] * r["A_inst"] / Cmin
    r["eps_inst"] = eff(r["NTU_inst"])
    r["Q_inst"] = r["eps_inst"] * Cmin * (d["th1"] - d["tc1"])
    r["tc2_inst"] = d["tc1"] + r["Q_inst"] / Cc
    r["th2_inst"] = d["th1"] - r["Q_inst"] / Ch
    return r

LIGNES = [("Q", "Puissance échangée", 1e-3, "kW", 1), ("mh", "Débit côté chaud", 3.6, "t/h", 1),
          ("DTLM", "DTLM contre-courant", 1, "K", 1), ("R", "R", 1, "", 3), ("P", "P", 1, "", 3), ("F", "Facteur F", 1, "", 3),
          ("v", "Vitesse dans les tubes", 1, "m/s", 2), ("Re_t", "Reynolds tubes", 1, "", 0), ("Pr_t", "Prandtl tubes", 1, "", 1),
          ("hi", "hi (Dittus-Boelter)", 1, "W/m².K", 0), ("hi_gnielinski", "hi (contrôle Gnielinski)", 1, "W/m².K", 0),
          ("Db", "Diamètre du faisceau", 1e3, "mm", 0), ("Gs", "Débit massique surfacique calandre", 1, "kg/m².s", 0),
          ("us", "Vitesse calandre", 1, "m/s", 2), ("De", "Diamètre équivalent", 1e3, "mm", 1), ("Re_s", "Reynolds calandre", 1, "", 0),
          ("ho", "ho (Kern)", 1, "W/m².K", 0), ("U_propre", "U propre", 1, "W/m².K", 0), ("U", "U encrassé (de calcul)", 1, "W/m².K", 0),
          ("A_req", "Surface nécessaire", 1, "m²", 1), ("A_inst", "Surface installée", 1, "m²", 1), ("marge", "Marge de surface", 100, "%", 1),
          ("dP_t", "Perte de charge tubes", 1e-5, "bar", 2), ("Nb", "Nombre de chicanes", 1, "", 0), ("dP_s", "Perte de charge calandre", 1e-5, "bar", 2),
          ("NTU_req", "NTU nécessaire", 1, "", 3), ("eps_req", "Efficacité (formule NTU)", 1, "", 3), ("eps_bilan", "Efficacité (bilan)", 1, "", 3),
          ("eps_inst", "Efficacité avec la surface installée", 1, "", 3), ("tc2_inst", "Sortie brut, surface installée", 1, "°C", 1),
          ("th2_inst", "Sortie côté chaud, surface installée", 1, "°C", 1)]

if __name__ == "__main__":
    res = {k: calcul(v) for k, v in CAS.items()}
    print(f"{'Grandeur':40s}{'E-101':>12s}{'E-102':>12s}  unité")
    for k, lib, fac, u, nd in LIGNES:
        print(f"{lib:40s}" + "".join(f"{res[c][k] * fac:12.{nd}f}" for c in CAS) + f"  {u}")
    for c, r in res.items():
        assert abs(r["eps_req"] - r["eps_bilan"]) < 1e-9, "les méthodes DTLM et NTU doivent coïncider"
    print("\nContrôle : la méthode NTU-efficacité redonne exactement le bilan de la méthode DTLM (écart < 1e-9).")
