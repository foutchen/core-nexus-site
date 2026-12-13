# -*- coding: utf-8 -*-
"""Classeur pédagogique R+2 : BAEL 91 et Eurocode 2 côte à côte, formules actives."""
import json, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.utils import get_column_letter as L

R = json.load(open('/home/user/r2/resultats_structure.json'))
OUT = sys.argv[1]
wb = Workbook()
INK = '111418'; MOU = 'F5E6B8'; BLEU = 'DCE6F0'; GRIS = 'F1F3F5'
F_IN = PatternFill('solid', fgColor='FFF4C2')
F_H = PatternFill('solid', fgColor=BLEU)
F_T = PatternFill('solid', fgColor=MOU)
B = Font(bold=True); TITLE = Font(bold=True, size=14); IT = Font(italic=True, color='45505B')
thin = Side(style='thin', color='B0B8C0'); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)

def name(ws, ref, nm):
    wb.defined_names[nm] = DefinedName(nm, attr_text=f"'{ws.title}'!${ref[0]}${ref[1:]}" if ref[1:].isdigit() else ref)

class S:
    def __init__(self, title, widths=(46, 16, 12, 62)):
        self.ws = wb.create_sheet(title) if wb.active.title != 'Sheet' else wb.active
        if self.ws.title == 'Sheet': self.ws.title = title
        self.r = 1
        for i, w in enumerate(widths): self.ws.column_dimensions[L(i+1)].width = w
    def title(self, t, sub=None):
        c = self.ws.cell(self.r, 1, t); c.font = TITLE; self.r += 1
        if sub: self.ws.cell(self.r, 1, sub).font = IT; self.r += 1
        self.r += 1
    def head(self, *cols):
        for i, t in enumerate(cols):
            c = self.ws.cell(self.r, i+1, t); c.font = B; c.fill = F_H; c.border = BOX
        self.r += 1
    def sec(self, t):
        self.r += 1
        c = self.ws.cell(self.r, 1, t); c.font = B; c.fill = F_T
        for i in range(2, 5): self.ws.cell(self.r, i).fill = F_T
        self.r += 1
    def row(self, label, val, unit='', note='', nm=None, inp=False, fmt='0.00'):
        ws = self.ws
        ws.cell(self.r, 1, label).border = BOX
        c = ws.cell(self.r, 2, val); c.border = BOX; c.number_format = fmt
        if inp: c.fill = F_IN
        ws.cell(self.r, 3, unit).border = BOX
        ws.cell(self.r, 4, note).alignment = Alignment(wrap_text=True)
        ws.cell(self.r, 4).border = BOX
        if nm: name(ws, f'B{self.r}', nm)
        self.r += 1
        return f'B{self.r-1}'
    def text(self, t, bold=False):
        c = self.ws.cell(self.r, 1, t); c.alignment = Alignment(wrap_text=True, vertical='top')
        if bold: c.font = B
        self.ws.merge_cells(start_row=self.r, start_column=1, end_row=self.r, end_column=4)
        self.ws.row_dimensions[self.r].height = max(15, 15*(len(t)//150+1))
        self.r += 1

# ---------- Lisez-moi
s = S('Lisez-moi', (150, 10, 10, 10))
s.title("Classeur de calcul · Série « Concevoir un R+2 à Pointe-Noire » · Core & Nexus",
        "Document pédagogique : ne pas utiliser pour construire. Un projet réel est calculé et signé par un ingénieur habilité, avec une étude de sol.")
for t in [
 "À quoi sert ce classeur : refaire, pas à pas et avec des formules visibles, tous les calculs de la série : descente de charges, poutre P2, poteau B2, semelle et longrine au BAEL 91 révisé 99 et à l'Eurocode 2 (EN 1992-1-1), puis les lots techniques (plomberie, climatisation, électricité).",
 "Mode d'emploi : les cellules sur fond jaune sont des données que vous pouvez changer (charges, portées, béton, sol, nombre et diamètre des barres choisies). Tout le reste se recalcule. Les colonnes « Note » donnent la formule ou l'article du règlement.",
 "Les noms définis (Formules > Gestionnaire de noms) rendent les formules lisibles : par exemple fcd, fbu, Lx, Gf. Ne les supprimez pas.",
 "Règle d'or : un projet suit un seul règlement, celui du marché. Les deux colonnes BAEL et Eurocode 2 sont ici côte à côte pour comprendre les écarts, pas pour mélanger les deux.",
 "Les coefficients de la poutre continue à 4 travées égales (onglet Coefficients) viennent d'un calcul élastique (équation des trois moments, charges variables placées sur les travées défavorables). Ce sont des valeurs, pas des formules : elles ne valent que pour 4 travées égales.",
 "Hypothèses à confirmer dans un projet réel : contrainte admise du sol 0,20 MPa (étude géotechnique G2), coefficient de fluage (humidité 70 %, chargement à 28 jours), coefficient d'équivalence n = 15 pour les contraintes de service, débits, consommations, conditions climatiques et puissances des lots techniques.",
 "Onglets : Hypothèses · Coefficients · Descente · Poutre · Poteau · Poteau-NM (outil) · Semelle · Longrine · Synthèse · Plomberie · Climatisation · Électricité.",
 "Pages de la série : https://core-nexus-tkzi.onrender.com/serie-r-plus-2/",
]:
    s.text(t); s.r += 1

# ---------- Hypothèses
h = S('Hypothèses')
h.title("Hypothèses : matériaux, géométrie, charges", "Cellules jaunes = données modifiables.")
h.head('Donnée', 'Valeur', 'Unité', 'Note')
h.sec('Matériaux')
h.row('Résistance du béton fck = fc28', 25, 'MPa', 'C25/30', 'fck', True)
h.row('Limite élastique de l\'acier fyk = fe', 500, 'MPa', 'B500 / FeE500', 'fyk', True)
h.row('γc = γb', 1.5, '', '', 'gc', True)
h.row('γs', 1.15, '', '', 'gs', True)
h.row('Module de l\'acier Es', 200000, 'MPa', '', 'Es', True, '0')
h.row('Poids volumique du béton armé', 25, 'kN/m³', '', 'gba', True)
h.row('EC2 : fcd = fck / γc', '=fck/gc', 'MPa', 'αcc = 1', 'fcd')
h.row('EC2 : fctm = 0,30 fck^(2/3)', '=0.3*fck^(2/3)', 'MPa', 'tableau 3.1', 'fctm')
h.row('fyd = fyk / γs', '=fyk/gs', 'MPa', 'EC2 et BAEL (fsu)', 'fyd')
h.row('BAEL : fbu = 0,85 fc28 / (θ γb)', '=0.85*fck/gc', 'MPa', 'θ = 1, A.4.3,41', 'fbu')
h.row('BAEL : ft28 = 0,6 + 0,06 fc28', '=0.6+0.06*fck', 'MPa', 'A.2.1,12', 'ft28_')
h.row('EC2 : μlim (x/d = 0,45)', '=0.8*0.45*(1-0.4*0.45)', '', 'limite sans acier comprimé', 'mulim', fmt='0.000')
h.row('BAEL : μl', '=0.8*(0.0035/(0.0035+fyd/Es))*(1-0.4*(0.0035/(0.0035+fyd/Es)))', '', 'pivot A/B, acier FeE500', 'mul', fmt='0.000')
h.sec('Géométrie')
h.row('Travée de la poutre P2 entre axes Lx', 3.80, 'm', '4 travées égales (axes A à E)', 'Lx', True)
h.row('Portée des poutrelles Ly', 4.00, 'm', 'continues sur 2 travées (files 1-2-3)', 'Ly', True)
h.row("Hauteur d'étage", 3.06, 'm', '', 'het', True)
h.row('Poutre : largeur b', 0.20, 'm', '', 'bw', True)
h.row('Poutre : hauteur h', 0.40, 'm', '', 'hb', True)
h.row('Poutre : hauteur utile d', 0.35, 'm', 'enrobage 30 mm + cadre + demi-barre', 'db', True)
h.row('Chaînage : b × h', 0.20, 'm', 'largeur', 'secb', True)
h.row('Chaînage : hauteur', 0.30, 'm', '', 'sech', True)
h.row('Poteau : côté a', 0.25, 'm', 'section carrée', 'apot', True)
h.sec('Charges (kN/m²)')
h.row('Étage : plancher 16+4', 2.85, 'kN/m²', '', 'Ge_pl', True)
h.row('Étage : carrelage et mortier', 1.00, 'kN/m²', '', 'Ge_rev', True)
h.row('Étage : enduit', 0.30, 'kN/m²', '', 'Ge_end', True)
h.row('Étage : cloisons (forfait)', 1.00, 'kN/m²', 'couvre le mur de la file 2', 'Ge_clo', True)
h.row('G étage', '=Ge_pl+Ge_rev+Ge_end+Ge_clo', 'kN/m²', '', 'Gf')
h.row('Terrasse : plancher 16+4', 2.85, 'kN/m²', '', 'Gt_pl', True)
h.row('Terrasse : forme de pente', 1.76, 'kN/m²', '', 'Gt_fp', True)
h.row('Terrasse : étanchéité', 0.12, 'kN/m²', '', 'Gt_et', True)
h.row('Terrasse : gravillons', 0.80, 'kN/m²', '', 'Gt_gr', True)
h.row('Terrasse : enduit', 0.30, 'kN/m²', '', 'Gt_end', True)
h.row('G terrasse', '=Gt_pl+Gt_fp+Gt_et+Gt_gr+Gt_end', 'kN/m²', '', 'Gt')
h.row('Q étage (logement)', 1.5, 'kN/m²', '', 'Qf', True)
h.row('Q terrasse non accessible', 1.0, 'kN/m²', '', 'Qt', True)
h.row('ψ2 étage (EN 1990)', 0.3, '', 'catégorie A', 'psi2f', True)
h.row('ψ2 terrasse', 0.0, '', 'toiture', 'psi2t', True)
h.row('Mur de façade parpaing 20 enduit', 2.70, 'kN/m² de mur', '', 'mur', True)
h.sec('Transmission plancher → poutre P2')
h.row('EC2 : coefficient de réaction de l\'appui central (poutrelle 2 travées)', 1.25, '', 'réaction élastique 5/4 pL', 'k_EC2', True)
h.row('BAEL : majoration (B.6.2,11)', 1.15, '', '+15 % appui central 2 travées', 'kBAEL', True)
h.row('BAEL : majoration réaction poutre en B (> 2 travées)', 1.10, '', '+10 % appui voisin de rive', 'kB', True)
h.sec('Sol et fondations')
h.row('Contrainte admise à l\'ELS q_adm', 0.20, 'MPa', 'HYPOTHÈSE : étude géotechnique G2 obligatoire', 'qadm', True, '0.000')
h.row('Profondeur du fond de semelle', 1.50, 'm', '', 'zf', True)
h.row('Poids volumique du remblai', 18, 'kN/m³', '', 'gsol', True)
h.row('Enrobage en fondation', 0.05, 'm', '', 'covf', True)

# ---------- Coefficients
c = S('Coefficients')
c.title('Coefficients de la poutre continue à 4 travées égales', 'Moment = coefficient × charge × L² ; effort = coefficient × charge × L. Calcul élastique Core & Nexus (valeurs).')
c.head('Coefficient', 'Valeur', 'Cas', 'Note')
G = R['coef_4travees']['G']; Q = R['coef_4travees']['Q']
c.row('Travée de rive, G sur toutes les travées', G['Mspan'][0], 'G', '', 'cMt1G', fmt='0.0000')
c.row('Travée de rive, Q sur les travées défavorables', Q['Mspan'][0], 'Q', '', 'cMt1Q', fmt='0.0000')
c.row('Travée intermédiaire, G', G['Mspan'][1], 'G', '', 'cMt2G', fmt='0.0000')
c.row('Travée intermédiaire, Q', Q['Mspan'][1], 'Q', '', 'cMt2Q', fmt='0.0000')
c.row('Appui B (valeur absolue), G', -G['Msup'][1], 'G', '', 'cMBG', fmt='0.0000')
c.row('Appui B (valeur absolue), Q', -Q['Msup'][1], 'Q', '', 'cMBQ', fmt='0.0000')
c.row('Appui C (valeur absolue), G', -G['Msup'][2], 'G', '', 'cMCG', fmt='0.0000')
c.row('Appui C (valeur absolue), Q', -Q['Msup'][2], 'Q', '', 'cMCQ', fmt='0.0000')
c.row('Effort tranchant à gauche de B, G', G['Vr'][0], 'G', '', 'cVG', fmt='0.0000')
c.row('Effort tranchant à gauche de B, Q', Q['Vr'][0], 'Q', '', 'cVQ', fmt='0.0000')
c.row('Réaction d\'appui B, G', G['R'][1], 'G', '', 'cRBG', fmt='0.0000')
c.row('Réaction d\'appui B, Q', Q['R'][1], 'Q', '', 'cRBQ', fmt='0.0000')

# ---------- Descente
d = S('Descente', (52, 16, 16, 50))
d.title('Descente de charges sur le poteau B2', 'Colonne B = BAEL 91 ; colonne C = Eurocode 2.')
d.head('Étape', 'BAEL 91', 'Eurocode 2', 'Note')
def dual(sh, label, fb, fe, unit_note, nb=None, ne=None, fmt='0.00'):
    ws = sh.ws; r = sh.r
    ws.cell(r, 1, label).border = BOX
    for col, f, nm in ((2, fb, nb), (3, fe, ne)):
        cc = ws.cell(r, col, f); cc.border = BOX; cc.number_format = fmt
        if nm: name(ws, f'{L(col)}{r}', nm)
    ws.cell(r, 4, unit_note).alignment = Alignment(wrap_text=True); ws.cell(r, 4).border = BOX
    sh.r += 1
dual(d, 'Largeur de plancher reprise par P2 (m)', '=kBAEL*Ly', '=k_EC2*Ly', 'k × Ly', 'larB', 'larE')
dual(d, 'Poids propre de la poutre (kN/m)', '=bw*hb*gba', '=bw*hb*gba', '', 'ppB', 'ppE')
dual(d, 'Étage : g sur P2 (kN/m)', '=Gf*larB+ppB', '=Gf*larE+ppE', '', 'gfB', 'gfE')
dual(d, 'Étage : q sur P2 (kN/m)', '=Qf*larB', '=Qf*larE', '', 'qfB', 'qfE')
dual(d, 'Terrasse : g sur P2 (kN/m)', '=Gt*larB+ppB', '=Gt*larE+ppE', '', 'gtB', 'gtE')
dual(d, 'Terrasse : q sur P2 (kN/m)', '=Qt*larB', '=Qt*larE', '', 'qtB', 'qtE')
d.sec('Réaction de P2 en B, par niveau (kN)')
dual(d, 'Terrasse : G', '=kB*gtB*Lx', '=cRBG*gtE*Lx', 'BAEL 1,10 pL ; EC2 coefficient élastique', 'RtGB', 'RtGE')
dual(d, 'Terrasse : Q', '=kB*qtB*Lx', '=cRBQ*qtE*Lx', '', 'RtQB', 'RtQE')
dual(d, 'Haut R+1 : G', '=kB*gfB*Lx', '=cRBG*gfE*Lx', '', 'RaGB', 'RaGE')
dual(d, 'Haut R+1 : Q', '=kB*qfB*Lx', '=cRBQ*qfE*Lx', '', 'RaQB', 'RaQE')
dual(d, 'Haut RDC : G', '=kB*gfB*Lx', '=cRBG*gfE*Lx', '', 'RbGB', 'RbGE')
dual(d, 'Haut RDC : Q', '=kB*qfB*Lx', '=cRBQ*qfE*Lx', '', 'RbQB', 'RbQE')
dual(d, 'Chaînage axe B, par niveau (kN)', '=secb*sech*gba*Ly', '=secb*sech*gba*Ly', '3 niveaux', 'chB', 'chE')
dual(d, 'Poteau, par niveau (kN)', '=apot^2*het*gba', '=apot^2*het*gba', '3 niveaux', 'potB', 'potE')
dual(d, 'Amorce sous RDC 1,10 m (kN)', '=apot^2*1.1*gba', '=apot^2*1.1*gba', '', 'amoB', 'amoE')
d.sec('Totaux au pied du poteau B2')
dual(d, 'G total (kN)', '=RtGB+RaGB+RbGB+3*chB+3*potB+amoB', '=RtGE+RaGE+RbGE+3*chE+3*potE+amoE', '', 'GB', 'GE')
dual(d, 'Q total (kN)', '=RtQB+RaQB+RbQB', '=RtQE+RaQE+RbQE', '', 'QB', 'QE')
dual(d, 'ELU : 1,35 G + 1,5 Q (kN)', '=1.35*GB+1.5*QB', '=1.35*GE+1.5*QE', 'Nu (BAEL) / NEd (EC2)', 'NuB', 'NuE')
dual(d, 'ELS : G + Q (kN)', '=GB+QB', '=GE+QE', '', 'NsB', 'NsE')
dual(d, 'ELS quasi permanente : G + ψ2 Q (kN)', '', '=GE+psi2f*(RaQE+RbQE)+psi2t*RtQE', 'EC2 seulement', None, 'NqpE')

# ---------- Poutre
p = S('Poutre', (58, 16, 16, 50))
p.title('Poutre P2, plancher d\'étage, section 20 × 40', 'Colonne B = BAEL 91 (méthode forfaitaire) ; colonne C = Eurocode 2 (élastique, sans redistribution).')
p.head('Étape', 'BAEL 91', 'Eurocode 2', 'Note')
p.sec('Charges et moments')
dual(p, 'Portée de calcul (m)', '=Lx-apot', '=Lx', 'BAEL entre nus ; EC2 entre axes', 'LcB', 'LeE')
dual(p, 'Charge ELU (kN/m)', '=1.35*gfB+1.5*qfB', '=1.35*gfE', 'EC2 : g_Ed ; q_Ed à la ligne suivante', 'puB', 'guE')
dual(p, 'EC2 : q_Ed (kN/m)', '', '=1.5*qfE', '', None, 'quE')
dual(p, 'BAEL : α = Q/(G+Q)', '=qfB/(gfB+qfB)', '', 'annexe E.1', 'alB', None, '0.000')
dual(p, 'BAEL : M0 = pu L²/8 (kN·m)', '=puB*LcB^2/8', '', '', 'M0B', None)
dual(p, 'Moment sur appui B (kN·m)', '=0.5*M0B', '=(cMBG*guE+cMBQ*quE)*LeE^2', 'BAEL 0,5 M0 (voisin de rive)', 'MBB', 'MBE')
dual(p, 'Moment en travée de rive (kN·m)', '=MAX(MAX(1+0.3*alB,1.05)*M0B-MBB/2,(1.2+0.3*alB)/2*M0B)', '=(cMt1G*guE+cMt1Q*quE)*LeE^2', '', 'MtB', 'MtE')
dual(p, 'Effort tranchant maximal (kN)', '=1.1*puB*LcB/2', '=(cVG*guE+cVQ*quE)*LeE', 'BAEL +10 % sur B', 'VB', 'VE')
p.sec('Aciers en travée')
dual(p, 'μ', '=MtB/1000/(bw*db^2*fbu)', '=MtE/1000/(bw*db^2*fcd)', 'μ < μl (BAEL) ou μlim (EC2) : pas d\'acier comprimé', 'mutB', 'mutE', '0.000')
dual(p, 'Contrôle μ', '=IF(mutB<mul,"OK","NON")', '=IF(mutE<mulim,"OK","NON")', '', None, None, '@')
dual(p, 'α = 1,25 (1 − √(1 − 2μ))', '=1.25*(1-SQRT(1-2*mutB))', '=1.25*(1-SQRT(1-2*mutE))', '', 'alfB', 'alfE', '0.000')
dual(p, 'z = d (1 − 0,4 α) (m)', '=db*(1-0.4*alfB)', '=db*(1-0.4*alfE)', '', 'ztB', 'ztE', '0.000')
dual(p, 'Acier minimal (cm²)', '=0.23*bw*db*ft28_/fyk*10000', '=MAX(0.26*fctm/fyk,0.0013)*bw*db*10000', 'non-fragilité / As,min', 'AminB', 'AminE')
dual(p, 'Acier nécessaire (cm²)', '=MAX(MtB/1000/(ztB*fyd)*10000,AminB)', '=MAX(MtE/1000/(ztE*fyd)*10000,AminE)', '', 'AtB', 'AtE')
dual(p, 'Nombre de barres choisies', 4, 4, 'donnée', 'ntB', 'ntE', '0')
dual(p, 'Diamètre (mm)', 12, 12, 'donnée', 'ftB', 'ftE', '0')
dual(p, 'Acier mis en place (cm²)', '=ntB*PI()*ftB^2/400', '=ntE*PI()*ftE^2/400', '', 'AptB', 'AptE')
dual(p, 'Contrôle', '=IF(AptB>=AtB,"OK","NON")', '=IF(AptE>=AtE,"OK","NON")', '', None, None, '@')
p.sec('Aciers sur appui B')
dual(p, 'μ', '=MBB/1000/(bw*db^2*fbu)', '=MBE/1000/(bw*db^2*fcd)', '', 'muaB', 'muaE', '0.000')
dual(p, 'z (m)', '=db*(1-0.4*1.25*(1-SQRT(1-2*muaB)))', '=db*(1-0.4*1.25*(1-SQRT(1-2*muaE)))', '', 'zaB', 'zaE', '0.000')
dual(p, 'Acier nécessaire (cm²)', '=MAX(MBB/1000/(zaB*fyd)*10000,AminB)', '=MAX(MBE/1000/(zaE*fyd)*10000,AminE)', '', 'AaB', 'AaE')
dual(p, 'Nombre de barres choisies', 2, 3, 'donnée', 'naB', 'naE', '0')
dual(p, 'Diamètre (mm)', 14, 16, 'donnée', 'faB', 'faE', '0')
dual(p, 'Acier mis en place (cm²)', '=naB*PI()*faB^2/400', '=naE*PI()*faE^2/400', '', 'ApaB', 'ApaE')
dual(p, 'Contrôle', '=IF(ApaB>=AaB,"OK","NON")', '=IF(ApaE>=AaE,"OK","NON")', '', None, None, '@')
p.sec('Effort tranchant (cadres HA6, 2 brins = 0,565 cm²)')
dual(p, 'BAEL : τu = Vu/(b d) (MPa)', '=VB/1000/(bw*db)', '', 'A.5.1', 'tauB', None, '0.000')
dual(p, 'BAEL : τ limite (MPa)', '=MIN(0.2*fck/gc,5)', '', 'fissuration peu préjudiciable', 'taulB', None, '0.000')
dual(p, 'EC2 : k = 1 + √(200/d)', '', '=MIN(1+SQRT(200/(db*1000)),2)', '6.2.2', None, 'kE', '0.000')
dual(p, 'EC2 : ρl (aciers d\'appui)', '', '=MIN(ApaE/10000/(bw*db),0.02)', '', None, 'rhoE', '0.0000')
dual(p, 'EC2 : VRd,c (kN)', '', '=MAX(0.12*kE*(100*rhoE*fck)^(1/3),0.035*kE^1.5*SQRT(fck))*bw*db*1000', '', None, 'VRdcE')
dual(p, 'EC2 : VRd,max (kN), cot θ = 2,5', '', '=bw*0.9*db*0.6*(1-fck/250)*fcd*1000/(2.5+1/2.5)', '', None, 'VRdmE')
dual(p, 'Cadres nécessaires At/s (cm²/m)', '=MAX(gs*(tauB-0.3*ft28_)/(0.9*fyk)*bw*10000,0.4*bw/fyk*10000)', '=MAX(VE/(0.9*db*fyd*1000*2.5)*10000,0.08*SQRT(fck)/fyk*bw*10000)', 'avec les minimums', 'AtsB', 'AtsE')
dual(p, 'Espacement calculé (cm)', '=0.565/AtsB*100', '=0.565/AtsE*100', '', 'scB', 'scE', '0.0')
dual(p, 'Espacement maximal (cm)', '=MIN(0.9*db,0.4)*100', '=0.75*db*100', '', 'smB', 'smE', '0.0')
dual(p, 'Espacement retenu (cm)', '=ROUNDDOWN(MIN(scB,smB),0)', '=ROUNDDOWN(MIN(scE,smE),0)', '', None, None, '0')
p.sec('Service (n = 15, section fissurée)')
dual(p, 'Moment de service en travée (kN·m)', '=MAX(MAX(1+0.3*alB,1.05)*(gfB+qfB)*LcB^2/8-0.5*(gfB+qfB)*LcB^2/8/2,(1.2+0.3*alB)/2*(gfB+qfB)*LcB^2/8)', '=(cMt1G*gfE+cMt1Q*psi2f*qfE)*LeE^2', 'BAEL ELS caractéristique ; EC2 quasi permanente', 'MsB', 'MsE')
dual(p, 'Axe neutre x (m)', '=(-15*AptB/10000+SQRT((15*AptB/10000)^2+2*bw*15*AptB/10000*db))/bw', '=(-15*AptE/10000+SQRT((15*AptE/10000)^2+2*bw*15*AptE/10000*db))/bw', 'b x²/2 = n A (d − x)', 'xB', 'xE', '0.0000')
dual(p, 'Inertie fissurée I (m⁴)', '=bw*xB^3/3+15*AptB/10000*(db-xB)^2', '=bw*xE^3/3+15*AptE/10000*(db-xE)^2', '', 'IB', 'IE', '0.000000')
dual(p, 'BAEL : σbc (MPa) ≤ 0,6 fc28', '=MsB/1000*xB/IB', '', '', 'sbcB', None)
dual(p, 'Contrôle', '=IF(sbcB<=0.6*fck,"OK","NON")', '', '', None, None, '@')
dual(p, 'EC2 : σs sous quasi permanente (MPa)', '', '=15*MsE/1000*(db-xE)/IE', 'à comparer aux tableaux 7.2N et 7.3N', None, 'ssE')
dual(p, 'BAEL : h/l ≥ 1/16', '=IF(hb/LcB>=1/16,"OK","NON")', '', 'B.6.5,1', None, None, '@')
dual(p, 'BAEL : A/(b d) ≤ 4,2/fe', '=IF(AptB/10000/(bw*db)<=4.2/fyk,"OK","NON")', '', '', None, None, '@')
dual(p, 'EC2 : élancement réel l/d', '', '=LeE/db', '7.4.2', None, 'ldE', '0.0')
dual(p, 'EC2 : l/d limite (K = 1,3)', '', '=1.3*IF(AtE/10000/(bw*db)<=SQRT(fck)/1000,11+1.5*SQRT(fck)*(SQRT(fck)/1000)/(AtE/10000/(bw*db))+3.2*SQRT(fck)*((SQRT(fck)/1000)/(AtE/10000/(bw*db))-1)^1.5,11+1.5*SQRT(fck)*(SQRT(fck)/1000)/(AtE/10000/(bw*db)))*MIN(500/(fyk*AtE/AptE),1.5)', 'formule (7.16), facteur 310/σs', None, 'ldlE', '0.0')
dual(p, 'Contrôle', '', '=IF(ldE<=ldlE,"OK","NON")', '', None, None, '@')

# ---------- Poteau-NM (outil)
nm = S('Poteau-NM', (12, 14, 14, 14))
nm.title('Outil : diagramme d\'interaction N-M du poteau (Eurocode 2)', 'Diagramme rectangulaire du béton, εcu = 3,5 ‰, aciers symétriques. Une ligne par position de l\'axe neutre x.')
nm.head('x (m)', 'N (kN)', 'M (kN·m)', 'courbure')
r0 = nm.r
ws = nm.ws
for i in range(118):
    r = r0 + i
    ws.cell(r, 1, f'=0.02+{i}*0.005').number_format = '0.000'
    x = f'A{r}'
    k = f'D{r}'
    ws.cell(r, 4, f'=IF({x}<=apot,0.0035/{x},0.002/({x}-(1-0.002/0.0035)*apot))').number_format = '0.0000'
    yb = f'MIN(0.8*{x},apot)'
    s1 = f'MAX(MIN({k}*({x}-dsE)*Es,fyd),-fyd)'
    s2 = f'MAX(MIN({k}*({x}-dE)*Es,fyd),-fyd)'
    ws.cell(r, 2, f'=apot*{yb}*fcd*1000+AsE/2/10000*{s1}*1000+AsE/2/10000*{s2}*1000').number_format = '0.0'
    ws.cell(r, 3, f'=apot*{yb}*fcd*1000*(apot/2-{yb}/2)+AsE/2/10000*{s1}*1000*(apot/2-dsE)-AsE/2/10000*{s2}*1000*(dE-apot/2)').number_format = '0.00'
r1 = r0 + 117
wb.defined_names['NMx'] = DefinedName('NMx', attr_text=f"'Poteau-NM'!$A${r0}:$A${r1}")
wb.defined_names['NMn'] = DefinedName('NMn', attr_text=f"'Poteau-NM'!$B${r0}:$B${r1}")
wb.defined_names['NMm'] = DefinedName('NMm', attr_text=f"'Poteau-NM'!$C${r0}:$C${r1}")

# ---------- Poteau
q = S('Poteau', (58, 16, 16, 50))
q.title('Poteau B2 (RDC), 25 × 25', 'Colonne B = BAEL 91 ; colonne C = Eurocode 2.')
q.head('Étape', 'BAEL 91', 'Eurocode 2', 'Note')
dual(q, 'Hauteur libre l0 (m)', '=het-hb', '=het-hb', '', 'l0B', 'l0E')
dual(q, 'Longueur de flambement lf = 0,7 l0 (m)', '=0.7*l0B', '=0.7*l0E', 'B.8.3,31 ; même valeur à l\'EC2', 'lfB', 'lfE', '0.000')
dual(q, 'Élancement λ = lf √12 / a', '=lfB*SQRT(12)/apot', '=lfE*SQRT(12)/apot', '', 'lamB', 'lamE', '0.0')
dual(q, 'Effort de calcul (kN)', '=NuB', '=NuE', 'onglet Descente', 'NcB', 'NcE', '0.0')
q.sec('BAEL 91 : B.8.4,1 et A.8.1')
dual(q, 'α', '=IF(lamB<=50,0.85/(1+0.2*(lamB/35)^2),0.6*(50/lamB)^2)', '', '', 'alpB', None, '0.000')
dual(q, 'α / 1,10 (plus de la moitié des charges avant 90 jours)', '=alpB/1.1', '', '', 'alpeB', None, '0.000')
dual(q, 'Br = (a − 0,02)² (m²)', '=(apot-0.02)^2', '', '', 'BrB', None, '0.0000')
dual(q, 'Part du béton Br fc28 / (0,9 γb) (kN)', '=BrB*fck/(0.9*gc)*1000', '', '', 'NbB', None, '0.0')
dual(q, 'Acier théorique (cm²)', '=MAX((NcB/alpeB-NbB)/fyd*10,0)', '', '', None, None)
dual(q, 'Acier minimal max(4 cm²/m de périmètre ; 0,2 %) (cm²)', '=MAX(4*4*apot,0.002*apot^2*10000)', '', '', 'AmB', None)
dual(q, 'Nombre de barres / diamètre (mm)', 4, 4, 'données (aux angles)', 'npB', 'npE', '0')
dual(q, 'Diamètre (mm)', 12, 12, 'données', 'fpB', 'fpE', '0')
dual(q, 'Acier mis en place (cm²)', '=npB*PI()*fpB^2/400', '=npE*PI()*fpE^2/400', '', 'ApB', 'AsE')
dual(q, 'BAEL : Nu,lim = α (Nb + A fsu) (kN)', '=alpeB*(NbB+ApB*fyd/10)', '', '', 'NulB', None, '0.0')
dual(q, 'Contrôle', '=IF(AND(NulB>=NcB,ApB>=AmB),"OK","NON")', '', '', None, None, '@')
dual(q, 'Espacement des cadres (cm)', '=MIN(15*fpB/10,40,apot*100+10)', '=MIN(20*fpE/10,apot*100,40)', 'EC2 : × 0,6 aux extrémités', None, None, '0')
q.sec('Eurocode 2 : second ordre (courbure nominale, 5.8.8)')
dual(q, 'Hauteur utile d (m)', '', '=apot-0.03-0.006-fpE/2000', 'enrobage 30 mm, cadre HA6', None, 'dE', '0.000')
dual(q, 'Distance de l\'acier comprimé ds (m)', '', '=apot-dE', '', None, 'dsE', '0.000')
dual(q, 'n = NEd / (Ac fcd)', '', '=NcE/1000/(apot^2*fcd)', '', None, 'nE', '0.000')
dual(q, 'λlim = 20 A B C / √n (A 0,7 ; B 1,1 ; C 0,7)', '', '=20*0.7*1.1*0.7/SQRT(nE)', '5.8.3.1', None, 'lamlE', '0.0')
dual(q, 'Second ordre à prendre en compte ?', '', '=IF(lamE>lamlE,"oui","non")', '', None, None, '@')
dual(q, 'ω = As fyd / (Ac fcd)', '', '=AsE/10000*fyd/(apot^2*fcd)', '', None, 'omE', '0.000')
dual(q, 'Humidité relative (%)', '', 70, 'HYPOTHÈSE', None, 'RHE', '0')
dual(q, 'h0 = 2 Ac / u (mm)', '', '=2*apot^2/(4*apot)*1000', '', None, 'h0E', '0')
dual(q, 'φ(∞, 28 j) (annexe B)', '', '=(1+(1-RHE/100)/(0.1*h0E^(1/3)))*16.8/SQRT(fck+8)/(0.1+28^0.2)', 'chargement à 28 jours, hypothèse', None, 'phiE', '0.000')
dual(q, 'φef = φ × N_qp / N_Ed', '', '=phiE*NqpE/NcE', '5.8.4', None, 'phefE', '0.000')
dual(q, 'Kφ = 1 + β φef', '', '=MAX(1+(0.35+fck/200-lamE/150)*phefE,1)', '', None, 'KphE', '0.000')
dual(q, 'Kr = (1 + ω − n) / (1 + ω − 0,4)', '', '=MIN((1+omE-nE)/(1+omE-0.4),1)', '', None, 'KrE', '0.000')
dual(q, '1/r = Kr Kφ εyd / (0,45 d) (1/m)', '', '=KrE*KphE*(fyd/Es)/(0.45*dE)', '', None, 'irE', '0.0000')
dual(q, 'e2 = (1/r) l0² / 10 (m)', '', '=irE*lfE^2/10', '', None, 'e2E', '0.0000')
dual(q, 'M0Ed = NEd × l0/400 (kN·m)', '', '=NcE*lfE/400', 'imperfection', None, 'M0E')
dual(q, 'M2 = NEd e2 (kN·m)', '', '=NcE*e2E', '', None, 'M2E')
dual(q, 'MEd = max(M0Ed + M2 ; NEd e0) (kN·m)', '', '=MAX(M0E+M2E,NcE*MAX(apot/30,0.02))', 'e0 = max(h/30 ; 20 mm)', None, 'MEdE')
dual(q, 'MRd sous NEd (kN·m), onglet Poteau-NM', '', '=INDEX(NMm,MATCH(NcE,NMn,1))+(NcE-INDEX(NMn,MATCH(NcE,NMn,1)))*(INDEX(NMm,MATCH(NcE,NMn,1)+1)-INDEX(NMm,MATCH(NcE,NMn,1)))/(INDEX(NMn,MATCH(NcE,NMn,1)+1)-INDEX(NMn,MATCH(NcE,NMn,1)))', 'interpolation linéaire', None, 'MRdE')
dual(q, 'Contrôle', '', '=IF(AND(MRdE>=MEdE,AsE>=MAX(0.1*NcE/fyd*10,0.002*apot^2*10000)),"OK","NON")', 'As,min = max(0,10 NEd/fyd ; 0,002 Ac)', None, None, '@')

# ---------- Semelle
m = S('Semelle', (58, 16, 16, 50))
m.title('Semelle isolée sous B2', 'La taille A est la plus petite valeur du tableau d\'aide (en bas) qui respecte q_adm.')
m.head('Étape', 'BAEL 91', 'Eurocode 2', 'Note')
dual(m, 'Effort de service (kN)', '=NsB', '=NsE', '', 'NsfB', 'NsfE', '0.0')
dual(m, 'Effort ELU (kN)', '=NuB', '=NuE', '', 'NufB', 'NufE', '0.0')
dual(m, 'Côté A retenu (m)', '=MIN(TabB)', '=MIN(TabE)', 'tableau d\'aide', 'AB', 'AE')
dual(m, 'Hauteur h (m)', '=CEILING((MAX((AB-apot)/4,0.15)+covf)*20,1)/20', '=CEILING((MAX((AE-apot)/4,0.15)+covf)*20,1)/20', 'd ≥ (A − a)/4', 'hfB', 'hfE')
dual(m, 'Hauteur utile d (m)', '=hfB-covf', '=hfE-covf', '', 'dfB', 'dfE')
dual(m, 'Semelle et terres (kN)', '=AB^2*hfB*gba+(AB^2-apot^2)*(zf-hfB)*gsol', '=AE^2*hfE*gba+(AE^2-apot^2)*(zf-hfE)*gsol', '', 'ppfB', 'ppfE', '0.0')
dual(m, 'Pression sur le sol (MPa)', '=(NsfB+ppfB)/AB^2/1000', '=(NsfE+ppfE)/AE^2/1000', '', 'qsB', 'qsE', '0.000')
dual(m, 'Contrôle', '=IF(qsB<=qadm,"OK","NON")', '=IF(qsE<=qadm,"OK","NON")', '', None, None, '@')
m.sec('Aciers du fond (par sens)')
dual(m, 'BAEL : ELU, As = Nu (A − a)/(8 d fsu) (cm²)', '=NufB*(AB-apot)/(8*dfB*fyd)*10', '', 'méthode des bielles, B.9.3', 'AsuB', None)
dual(m, 'BAEL : σ limite, fissuration préjudiciable (MPa)', '=MIN(2/3*fyk,MAX(0.5*fyk,110*SQRT(1.6*ft28_)))', '', 'A.4.5,33', 'sgB', None, '0.0')
dual(m, 'BAEL : ELS, As = Ns (A − a)/(8 d σ) (cm²)', '=NsfB*(AB-apot)/(8*dfB*sgB)*10', '', '', 'AssB', None)
dual(m, 'EC2 : ze = A/4 − 0,35 a ; zi = 0,9 d (m)', '', '=AE/4-0.35*apot', '9.8.2.2', None, 'zeE', '0.000')
dual(m, 'EC2 : Fs = (NEd/2) ze / zi (kN)', '', '=NufE/2*zeE/(0.9*dfE)', '', None, 'FsE', '0.0')
dual(m, 'EC2 : As = Fs / fyd (cm²)', '', '=FsE/fyd*10', '', None, 'AstE')
dual(m, 'EC2 : minimum 0,26 fctm/fyk A d (cm²)', '', '=MAX(0.26*fctm/fyk,0.0013)*AE*dfE*10000', '9.2.1.1, choix prudent', None, 'AsmE')
dual(m, 'Acier nécessaire (cm²)', '=MAX(AsuB,AssB)', '=MAX(AstE,AsmE)', '', 'AnB', 'AnE')
dual(m, 'Nombre de barres HA12 choisies', 8, 9, 'donnée', 'nfB', 'nfE', '0')
dual(m, 'Acier mis en place (cm²)', '=nfB*PI()*12^2/400', '=nfE*PI()*12^2/400', '', 'AfpB', 'AfpE')
dual(m, 'Contrôle', '=IF(AfpB>=AnB,"OK","NON")', '=IF(AfpE>=AnE,"OK","NON")', '', None, None, '@')
dual(m, 'Espacement (cm)', '=(AB-2*covf)/(nfB-1)*100', '=(AE-2*covf)/(nfE-1)*100', '', None, None, '0.0')
m.sec('Poinçonnement (EC2, 6.4.4) : le plus défavorable du tableau d\'aide')
dual(m, 'Taux maximal vEd / vRd', '', '=MAX(PoinR)', '< 1 : pas d\'armature de poinçonnement', None, 'pmaxE', '0.000')
dual(m, 'Contrôle', '', '=IF(pmaxE<1,"OK","NON")', '', None, None, '@')
m.sec('Tableau d\'aide 1 : recherche du côté A (pas de 5 cm)')
m.head('A (m)', 'BAEL : q (MPa)', 'EC2 : q (MPa)', 'A si OK (BAEL ; EC2 en colonne E)')
ws = m.ws; ra = m.r
for i in range(41):
    r = ra + i
    ws.cell(r, 1, f'=1+{i}*0.05').number_format = '0.00'
    a = f'A{r}'
    hh = f'(CEILING((MAX(({a}-apot)/4,0.15)+covf)*20,1)/20)'
    for col, N in ((2, 'NsfB'), (3, 'NsfE')):
        ws.cell(r, col, f'=({N}+{a}^2*{hh}*gba+({a}^2-apot^2)*(zf-{hh})*gsol)/{a}^2/1000').number_format = '0.000'
    ws.cell(r, 4, f'=IF(B{r}<=qadm,{a},99)').number_format = '0.00'
    ws.cell(r, 5, f'=IF(C{r}<=qadm,{a},99)').number_format = '0.00'
wb.defined_names['TabB'] = DefinedName('TabB', attr_text=f"'Semelle'!$D${ra}:$D${ra+40}")
wb.defined_names['TabE'] = DefinedName('TabE', attr_text=f"'Semelle'!$E${ra}:$E${ra+40}")
m.r = ra + 42
m.sec('Tableau d\'aide 2 : poinçonnement, contour à la distance a du poteau (a de 0,05 d à 2 d)')
m.head('a (m)', 'vEd (MPa)', 'vRd (MPa)', 'taux')
rp = m.r
for i in range(1, 41):
    r = rp + i - 1
    ws.cell(r, 1, f'=2*dfE*{i}/40').number_format = '0.000'
    a = f'A{r}'
    ain = f'(apot^2+4*apot*{a}+PI()*{a}^2)'
    ws.cell(r, 2, f'=IF(SQRT({ain})>AE,0,(NufE-NufE/AE^2*{ain})/1000/((4*apot+2*PI()*{a})*dfE))').number_format = '0.000'
    kk = 'MIN(1+SQRT(200/(dfE*1000)),2)'
    rho = 'MIN(AfpE/10000/(AE*dfE),0.02)'
    ws.cell(r, 3, f'=MAX(0.12*{kk}*(100*{rho}*fck)^(1/3),0.035*{kk}^1.5*SQRT(fck))*2*dfE/{a}').number_format = '0.000'
    ws.cell(r, 4, f'=B{r}/C{r}').number_format = '0.000'
wb.defined_names['PoinR'] = DefinedName('PoinR', attr_text=f"'Semelle'!$D${rp}:$D${rp+39}")

# ---------- Longrine
g = S('Longrine', (58, 16, 16, 50))
g.title('Longrine de façade L1 (file 1, RDC), 20 × 40', 'Porte le mur de parpaing du RDC ; 4 travées de 3,80 m.')
g.head('Étape', 'BAEL 91', 'Eurocode 2', 'Note')
g.row('Hauteur utile d (m)', 0.33, 'm', 'enrobage 50 mm', 'dl', True)
dual(g, 'Charge permanente g (kN/m)', '=mur*(het-hb)+bw*hb*gba', '=mur*(het-hb)+bw*hb*gba', 'mur + poids propre', 'glB', 'glE')
dual(g, 'Charge ELU (kN/m)', '=1.35*glB', '=1.35*glE', '', 'pluB', 'pluE')
dual(g, 'Moment sur appui B (kN·m)', '=0.5*pluB*(Lx-apot)^2/8', '=cMBG*pluE*Lx^2', '', 'MlaB', 'MlaE')
dual(g, 'Moment en travée de rive (kN·m)', '=MAX(1.05*pluB*(Lx-apot)^2/8-MlaB/2,0.6*pluB*(Lx-apot)^2/8)', '=cMt1G*pluE*Lx^2', '', 'MltB', 'MltE')
dual(g, 'Effort tranchant (kN)', '=1.1*pluB*(Lx-apot)/2', '=cVG*pluE*Lx', '', 'VlB', 'VlE')
dual(g, 'Acier en travée, ELU (cm²)', '=MltB/1000/(dl*(1-0.4*1.25*(1-SQRT(1-2*MltB/1000/(bw*dl^2*fbu))))*fyd)*10000', '=MltE/1000/(dl*(1-0.4*1.25*(1-SQRT(1-2*MltE/1000/(bw*dl^2*fcd))))*fyd)*10000', '', 'AltB', 'AltE')
dual(g, 'Acier sur appui, ELU (cm²)', '=MlaB/1000/(dl*(1-0.4*1.25*(1-SQRT(1-2*MlaB/1000/(bw*dl^2*fbu))))*fyd)*10000', '=MlaE/1000/(dl*(1-0.4*1.25*(1-SQRT(1-2*MlaE/1000/(bw*dl^2*fcd))))*fyd)*10000', '', 'AlaB', 'AlaE')
dual(g, 'BAEL : acier en travée à l\'ELS, σ = 250 MPa (approché, z = 0,9 d) (cm²)', '=MltB/1.35/1000/(0.9*dl*250)*10000', '', 'contrôle approché de la fissuration préjudiciable', None, None)
dual(g, 'EC2 : VRd,c (kN) avec 2 HA12', '', '=MAX(0.12*MIN(1+SQRT(200/(dl*1000)),2)*(100*MIN(2.26/10000/(bw*dl),0.02)*fck)^(1/3),0.035*MIN(1+SQRT(200/(dl*1000)),2)^1.5*SQRT(fck))*bw*dl*1000', 'si < V : cadres', None, None)
g.text("Choix de l'ingénieur : 2 HA12 en haut et 2 HA12 en bas, cadres HA6 tous les 20 cm (robustesse), au-delà du calcul.")

# ---------- Synthèse
y = S('Synthèse', (52, 16, 16, 16))
y.title('Synthèse des écarts BAEL 91 / Eurocode 2')
y.head('Grandeur', 'BAEL 91', 'Eurocode 2', 'Écart EC2 / BAEL')
for lab, b_, e_ in [('Effort ELU au pied de B2 (kN)', 'NuB', 'NuE'), ('Effort ELS au pied de B2 (kN)', 'NsB', 'NsE'),
                    ('Poutre P2 : moment en travée de rive (kN·m)', 'MtB', 'MtE'), ('Poutre P2 : moment sur appui B (kN·m)', 'MBB', 'MBE'),
                    ('Poutre P2 : effort tranchant (kN)', 'VB', 'VE'), ('Poutre P2 : acier sur appui (cm²)', 'AaB', 'AaE'),
                    ('Poteau : acier mis en place (cm²)', 'ApB', 'AsE'), ('Semelle : côté A (m)', 'AB', 'AE'),
                    ('Semelle : acier nécessaire par sens (cm²)', 'AnB', 'AnE'), ('Longrine : moment sur appui (kN·m)', 'MlaB', 'MlaE')]:
    r = y.r
    y.ws.cell(r, 1, lab).border = BOX
    for col, f in ((2, b_), (3, e_)):
        cc = y.ws.cell(r, col, f'={f}'); cc.number_format = '0.00'; cc.border = BOX
    cc = y.ws.cell(r, 4, f'=C{r}/B{r}-1'); cc.number_format = '+0%;-0%'; cc.border = BOX
    y.r += 1

# ---------- Plomberie
pl = S('Plomberie')
pl.title('Plomberie : eau froide, réserve, surpresseur, eaux pluviales', 'Référence : DTU 60.11 (France), faute de texte congolais trouvé.')
pl.head('Donnée', 'Valeur', 'Unité', 'Note')
pl.sec('Appareils d\'un logement (débits de base DTU 60.11)')
for lab, qv, n, nm_ in [('Évier', 0.20, 1, 'p1'), ('Lave-linge', 0.20, 1, 'p2'), ('Lavabo', 0.20, 2, 'p3'), ('Douche', 0.20, 2, 'p4'), ('WC à réservoir', 0.12, 2, 'p5')]:
    pl.row(f'{lab} : débit de base', qv, 'L/s', '', nm_ + 'q', True)
    pl.row(f'{lab} : nombre', n, '', '', nm_ + 'n', True, '0')
pl.row('Nombre d\'appareils x', '=p1n+p2n+p3n+p4n+p5n', '', '', 'xap', fmt='0')
pl.row('Somme des débits de base (L/s)', '=p1q*p1n+p2q*p2n+p3q*p3n+p4q*p4n+p5q*p5n', 'L/s', '', 'Sq')
pl.row('Coefficient y = 0,8/√(x − 1)', '=0.8/SQRT(xap-1)', '', '', 'yap', fmt='0.000')
pl.row('Débit probable du logement', '=yap*Sq', 'L/s', '', 'Qlog', fmt='0.000')
pl.row('Vitesse maximale du branchement', 1.0, 'm/s', '', 'vbr', True)
pl.row('Diamètre intérieur minimal du branchement', '=SQRT(4*Qlog/1000/(PI()*vbr))*1000', 'mm', '', None, fmt='0.0')
pl.row('Nombre de logements', 3, '', '', 'nlog', True, '0')
pl.row('Colonne : y', '=0.8/SQRT(nlog*xap-1)', '', '', 'ycol', fmt='0.000')
pl.row('Colonne : débit probable', '=ycol*nlog*Sq', 'L/s', '', 'Qcol', fmt='0.000')
pl.row('Vitesse maximale de la colonne', 1.5, 'm/s', '', 'vcol', True)
pl.row('Diamètre intérieur minimal de la colonne', '=SQRT(4*Qcol/1000/(PI()*vcol))*1000', 'mm', '', None, fmt='0.0')
pl.sec('Réserve et surpresseur (hypothèses)')
pl.row('Personnes par logement', 5, '', '', 'npers', True, '0')
pl.row('Consommation', 100, 'L/pers/jour', 'OMS : 50 à 100 L pour les besoins essentiels', 'cons', True, '0')
pl.row('Autonomie', 2, 'jours', '', 'jauto', True, '0')
pl.row('Volume de la bâche', '=npers*cons*nlog*jauto/1000', 'm³', '', None, fmt='0.0')
pl.row('Hauteur géométrique', '=2*het+1.2+1', 'm', 'fond de bâche à −1,00 m, douche du R+2', 'Hg')
pl.row('Pression résiduelle visée', 15, 'm', '', 'Pr', True)
pl.row('Pertes de charge (20 %)', '=0.2*(Hg+Pr)', 'm', 'estimation', 'Pdc')
pl.row('Hauteur manométrique totale', '=Hg+Pr+Pdc', 'm', '', None, fmt='0.0')
pl.row('Débit du surpresseur', '=Qcol*3.6', 'm³/h', '', None)
pl.sec('Eaux pluviales')
pl.row('Surface de toiture en plan', '=15.45*8.25', 'm²', '', 'Stoit', fmt='0.0')
pl.row('Intensité de pluie', 0.075, 'L/s/m²', 'valeur DOM du DTU 60.11 P3, par analogie', 'ipl', True, '0.000')
pl.row('Débit à évacuer', '=Stoit*ipl', 'L/s', '', None)
pl.row('Section de descente nécessaire (1 cm²/m²)', '=Stoit', 'cm²', '', 'Sdesc', fmt='0.0')
pl.row('Nombre de descentes', 2, '', '', 'ndesc', True, '0')
pl.row('Diamètre des descentes', 100, 'mm', '', 'Ddesc', True, '0')
pl.row('Section mise en place', '=ndesc*PI()*Ddesc^2/400', 'cm²', '', 'Sprov', fmt='0.0')
pl.row('Contrôle', '=IF(Sprov>=Sdesc,"OK","NON")', '', '', None, fmt='@')

# ---------- Climatisation
cl = S('Climatisation')
cl.title('Climatisation : bilan du séjour du R+1', 'Toutes les données sont des hypothèses pédagogiques.')
cl.head('Donnée', 'Valeur', 'Unité', 'Note')
cl.row('Température extérieure', 32, '°C', 'hypothèse', 'Te', True, '0.0')
cl.row('Température intérieure', 26, '°C', 'hypothèse', 'Ti', True, '0.0')
cl.row('Teneur en eau extérieure (32 °C, 80 %)', 0.0242, 'kg/kg', 'diagramme de l\'air humide', 'we', True, '0.0000')
cl.row('Teneur en eau intérieure (26 °C, 55 %)', 0.0116, 'kg/kg', '', 'wi', True, '0.0000')
cl.row('Surface du séjour', '=8.2*3.8', 'm²', 'entre axes', 'Asej')
cl.row('U mur', 2.4, 'W/(m²·K)', '', 'Um', True)
cl.row('Surface de mur', '=8.2*2.8-6', 'm²', '', 'Am')
cl.row('U vitrage', 5.8, 'W/(m²·K)', 'simple vitrage', 'Uv', True)
cl.row('Surface vitrée', 6, 'm²', '', 'Av', True)
cl.row('Rayonnement sur la baie', 120, 'W/m²', '', 'Isol', True, '0')
cl.row('Facteur solaire du vitrage', 0.8, '', '', 'FSv', True)
cl.row('Coefficient de masque du balcon', 0.4, '', '1 = sans ombre', 'Cm', True)
cl.row('Occupants', 5, '', '', 'nocc', True, '0')
cl.row('Éclairage', 6, 'W/m²', '', 'ecl', True, '0')
cl.row('Appareils', 300, 'W', '', 'appw', True, '0')
cl.row('Air neuf', 90, 'm³/h', '', 'qan', True, '0')
cl.row('Marge', 0.10, '', '', 'marge', True)
cl.sec('Bilan (W)')
cl.row('Murs', '=Um*Am*(Te-Ti)', 'W', '', 'Qm', fmt='0')
cl.row('Vitrages (conduction)', '=Uv*Av*(Te-Ti)', 'W', '', 'Qv', fmt='0')
cl.row('Soleil à travers les vitrages', '=Av*Isol*FSv*Cm', 'W', '', 'Qs', fmt='0')
cl.row('Occupants sensible (72 W)', '=nocc*72', 'W', 'ASHRAE', 'Qos', fmt='0')
cl.row('Occupants latent (45 W)', '=nocc*45', 'W', 'ASHRAE', 'Qol', fmt='0')
cl.row('Éclairage et appareils', '=ecl*Asej+appw', 'W', '', 'Qeq', fmt='0')
cl.row('Air neuf sensible', '=1.2*1005*qan/3600*(Te-Ti)', 'W', '', 'Qas', fmt='0')
cl.row('Air neuf latent', '=1.2*qan/3600*2450000*(we-wi)', 'W', '', 'Qal', fmt='0')
cl.row('Total sensible', '=Qm+Qv+Qs+Qos+Qeq+Qas', 'W', '', 'Qsen', fmt='0')
cl.row('Total latent', '=Qol+Qal', 'W', '', 'Qlat', fmt='0')
cl.row('Total', '=Qsen+Qlat', 'W', '', 'Qtot', fmt='0')
cl.row('Total avec marge', '=Qtot*(1+marge)', 'W', '', 'Qtm', fmt='0')
cl.row('En Btu/h (1 W = 3,412 Btu/h)', '=Qtm*3.412', 'Btu/h', '', 'Qbtu', fmt='0')
cl.row('Part latente', '=Qlat/Qtot', '', '', None, fmt='0%')
cl.row('Appareil commercial', '=IF(Qbtu<=9000,"9 000 Btu/h",IF(Qbtu<=12000,"12 000 Btu/h",IF(Qbtu<=18000,"18 000 Btu/h","24 000 Btu/h ou plus")))', '', '', None, fmt='@')
cl.row('Ventilation ASHRAE 62.2 : 0,15 A + 3,5 (Nch + 1)', '=(0.15*98+3.5*(2+1))*3.6', 'm³/h', 'logement de 98 m², 2 chambres', None, fmt='0')

# ---------- Électricité
el = S('Électricité')
el.title('Électricité : bilan de puissance d\'un logement et chute de tension', 'Coefficients de simultanéité ks = hypothèses.')
el.head('Usage', 'Puissance (W)', 'ks', 'Puissance appelée (W)')
re0 = el.r
for lab, pw, ks in [('Éclairage LED, 12 points', 144, 1), ('Prises de courant, 3 circuits', 4500, 0.2), ('Climatiseur du séjour', 1100, 1),
                    ('Climatiseurs des chambres (2)', 1700, 1), ('Chauffe-eau 100 L', 1500, 1), ('Réfrigérateur', 200, 1),
                    ('Lave-linge', 2200, 0.5), ('Four ou plaque d\'appoint', 2000, 0.5)]:
    r = el.r
    el.ws.cell(r, 1, lab); cb = el.ws.cell(r, 2, pw); cb.fill = F_IN; cc = el.ws.cell(r, 3, ks); cc.fill = F_IN
    el.ws.cell(r, 4, f'=B{r}*C{r}').number_format = '0'
    el.r += 1
re1 = el.r - 1
el.r += 1
el.head('Donnée', 'Valeur', 'Unité', 'Note')
el.row('Puissance installée', f'=SUM(B{re0}:B{re1})', 'W', '', 'Pins', fmt='0')
el.row('Puissance appelée', f'=SUM(D{re0}:D{re1})', 'W', '', 'Pabs', fmt='0')
el.row('Tension', 230, 'V', 'monophasé', 'Ue', True, '0')
el.row('cos φ', 0.9, '', '', 'cphi', True)
el.row('Courant d\'emploi Ib', '=Pabs/(Ue*cphi)', 'A', '', 'Ibe', fmt='0.0')
el.row('Protection de tête', '=IF(Ibe<=32,32,IF(Ibe<=40,40,IF(Ibe<=50,50,63)))', 'A', 'calibre normalisé', None, fmt='0')
el.row('Longueur compteur → tableau', 25, 'm', '', 'Lcab', True, '0')
el.row('Section du câble cuivre', 10, 'mm²', '', 'Sc', True, '0')
el.row('Résistivité ρ', 0.0237, 'Ω·mm²/m', 'Schneider Electric', 'rhoc', True, '0.0000')
el.row('Réactance X', 0.00008, 'Ω/m', '', 'Xc', True, '0.00000')
el.row('Chute de tension ΔU = 2 Ib (R cos φ + X sin φ) L', '=2*Ibe*(rhoc/Sc*cphi+Xc*SQRT(1-cphi^2))*Lcab', 'V', '', 'dUc', fmt='0.00')
el.row('Chute de tension relative', '=dUc/Ue', '', 'limite 5 % (autres usages), 3 % (éclairage)', 'dUp', fmt='0.00%')
el.row('Contrôle', '=IF(dUp<=0.05,"OK","NON")', '', '', None, fmt='@')
el.row('Résistance de terre maximale R ≤ 50 / IΔn (IΔn = 0,030 A)', '=50/0.03', 'Ω', 'maximum théorique', None, fmt='0')

wb.save(OUT)
print('ok', OUT)
