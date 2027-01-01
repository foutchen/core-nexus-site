# -*- coding: utf-8 -*-
"""Classeur Excel de la série (formules actives) : les calculs des épisodes 2, 3 et 8 à 14, sur la maison du plan 2.
python3 classeur.py  ->  ../assets/calculs/r-plus-2-calculs.xlsx ; controle() recalcule avec LibreOffice et compare aux résultats du script."""
import json, os, subprocess, sys, tempfile
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.utils import get_column_letter as L
ICI = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(ICI, '..', 'assets', 'calculs', 'r-plus-2-calculs.xlsx')
R = json.load(open(f'{ICI}/resultats_structure.json')); K = json.load(open(f'{ICI}/resultats_lots.json'))
wb = Workbook(); wb.remove(wb.active)
JAUNE, BLEU, MOU = (PatternFill('solid', fgColor=c) for c in ('FFF4C2', 'DCE6F0', 'F5E6B8')); B = Font(bold=True); th = Side(style='thin', color='B0B8C0'); BOX = Border(left=th, right=th, top=th, bottom=th); W = Alignment(wrap_text=True, vertical='top')
CTRL = []                     # (nom, valeur attendue)
def nomme(ws, ref, nm): assert nm.lower() not in {x.lower() for x in wb.defined_names}, nm; wb.defined_names[nm] = DefinedName(nm, attr_text=f"'{ws.title}'!${ref[0]}${ref[1:]}")
class F:
    def __init__(s, t, titre, sous='', larg=(58, 16, 16, 58), tete=None):
        s.ws = wb.create_sheet(t); s.r = 1
        for i, w in enumerate(larg): s.ws.column_dimensions[L(i+1)].width = w
        s.ws.cell(1, 1, titre).font = Font(bold=True, size=14); s.ws.cell(2, 1, sous).font = Font(italic=True, color='45505B'); s.r = 4
        if tete: s.tete(*tete)
        s.ws.page_setup.orientation = 'landscape'; s.ws.page_setup.fitToWidth = 1; s.ws.page_setup.fitToHeight = 0; s.ws.sheet_properties.pageSetUpPr.fitToPage = True
    def tete(s, *c):
        for i, t in enumerate(c): x = s.ws.cell(s.r, i+1, t); x.font = B; x.fill = BLEU; x.border = BOX; x.alignment = W
        s.r += 1
    def sec(s, t):
        s.r += 1
        for i in range(1, 5): s.ws.cell(s.r, i).fill = MOU
        s.ws.cell(s.r, 1, t).font = B; s.r += 1
    def un(s, lab, v, u='', note='', nm=None, inp=False, fmt='0.00', att=None):
        for i, x in enumerate((lab, v, u, note)): c = s.ws.cell(s.r, i+1, x); c.border = BOX; c.alignment = W if i in (0, 3) else Alignment(vertical='top')
        s.ws.cell(s.r, 2).number_format = fmt
        if inp: s.ws.cell(s.r, 2).fill = JAUNE
        if nm: nomme(s.ws, f'B{s.r}', nm)
        if att is not None: CTRL.append((s.ws.title, f'B{s.r}', lab, att))
        s.r += 1
    def deux(s, lab, b, e, note='', nb=None, ne=None, fmt='0.00', inp=False, ab=None, ae=None):
        s.ws.cell(s.r, 1, lab).border = BOX; s.ws.cell(s.r, 1).alignment = W
        for col, f, nm, a in ((2, b, nb, ab), (3, e, ne, ae)):
            c = s.ws.cell(s.r, col, f); c.border = BOX; c.number_format = fmt
            if inp and f != '': c.fill = JAUNE
            if nm: nomme(s.ws, f'{L(col)}{s.r}', nm)
            if a is not None: CTRL.append((s.ws.title, f'{L(col)}{s.r}', lab, a))
        c = s.ws.cell(s.r, 4, note); c.border = BOX; c.alignment = W; s.r += 1
    def texte(s, t):
        s.ws.merge_cells(start_row=s.r, start_column=1, end_row=s.r, end_column=4); c = s.ws.cell(s.r, 1, t); c.alignment = W; s.ws.row_dimensions[s.r].height = 15*(len(t)//135+1); s.r += 1
DBL = ('Étape', 'BAEL 91', 'Eurocode 2', 'Note'); UNE = ('Donnée', 'Valeur', 'Unité', 'Note')
# ------------------------------------------------------------------ Lisez-moi
s = F('Lisez-moi', 'Classeur de calcul · Série « Concevoir un R+2 » · Core & Nexus', 'Document pédagogique. Un projet réel est calculé et signé par un ingénieur habilité, avec une étude de sol.')
for t in ("Ce classeur refait, avec des formules visibles, les calculs de la maison « Le Claustra » : descente de charges, escalier, poutre P2, poteau D2, semelle, longrine, puis l'eau, le froid et l'électricité.",
          "Cellules jaunes : les données, que vous pouvez changer. Tout le reste se recalcule. Essayez par exemple 0,10 MPa pour le sol, ou 4,50 m de travée.",
          "Un projet suit un seul règlement. Le BAEL 91 et l'Eurocode 2 sont ici côte à côte pour voir les écarts, jamais pour les mélanger.",
          "La dernière colonne donne la formule ou l'article. Les noms (fcd, Lx, NuB...) rendent les formules lisibles : ne les supprimez pas.",
          "Nos hypothèses : sol à 0,20 MPa, charges d'exploitation d'un logement, béton C25/30, acier B500. Les pages du site montrent des valeurs arrondies.",
          "Onglets : Données · Escalier · Poutre continue · Descente D2 · Poutre P2 · Poteau D2 · Courbe N-M · Semelle D2 · Longrine · Soleil et règles · Eau · Climatisation · Électricité · Synthèse."): s.texte(t); s.r += 1
# ------------------------------------------------------------------ Données
s = F('Données', 'Les données de la maison', 'Cellules jaunes : à changer pour voir ce qui se passe.', tete=UNE)
s.sec('Matériaux')
for a in (('Béton fck = fc28', 25, 'MPa', 'C25/30', 'fck', True), ('Acier fyk = fe', 500, 'MPa', 'B500', 'fyk', True), ('γ béton', 1.5, '', '', 'gamc', True), ('γ acier', 1.15, '', '', 'gams', True), ('Module de l’acier', 200000, 'MPa', '', 'Es', True, '0'), ('Poids du béton armé', 25, 'kN/m³', '', 'gba', True),
          ('fcd = fck / γ', '=fck/gamc', 'MPa', 'Eurocode 2, αcc = 1', 'fcd'), ('fctm = 0,30 fck^(2/3)', '=0.3*fck^(2/3)', 'MPa', 'Eurocode 2', 'fctm'), ('fyd = fyk / γ', '=fyk/gams', 'MPa', 'les deux règlements', 'fyd'), ('fbu = 0,85 fc28 / γ', '=0.85*fck/gamc', 'MPa', 'BAEL A.4.3,41', 'fbu'), ('ft28 = 0,6 + 0,06 fc28', '=0.6+0.06*fck', 'MPa', 'BAEL A.2.1,12', 'ftj')): s.un(*a)
s.un('μ limite, Eurocode 2', '=0.8*0.45*(1-0.4*0.45)', '', 'sans acier comprimé', 'mulE', fmt='0.000'); s.un('μ limite, BAEL', '=0.8*(0.0035/(0.0035+fyd/Es))*(1-0.4*(0.0035/(0.0035+fyd/Es)))', '', '', 'mulB', fmt='0.000')
s.sec('Géométrie')
for a in (('Travée de P2, entre axes', 3.80, 'm', '4 travées, axes A à E', 'Lx', True), ('Travée des poutrelles', 4.00, 'm', '2 travées, files 1 à 3', 'Ly', True), ("Hauteur d'étage", 3.06, 'm', '18 marches de 17 cm', 'het', True), ('Poutre : largeur', .20, 'm', '', 'bw', True), ('Poutre : hauteur', .40, 'm', '', 'hb', True), ('Poutre : hauteur utile d', .35, 'm', '', 'db', True), ('Chaînage : hauteur', .30, 'm', 'largeur 0,20 m', 'hch', True), ('Poteau : côté', .25, 'm', '', 'cot', True)): s.un(*a)
s.sec('Charges')
for a in (('Étage : plancher 16 + 4', 2.85, 'kN/m²', '', 'ga', True), ('Étage : chape et carrelage', 1.0, 'kN/m²', '', 'gb_', True), ('Étage : enduit', .30, 'kN/m²', '', 'gc_', True), ('Étage : cloisons légères', 1.0, 'kN/m²', '', 'gd_', True), ('G étage', '=ga+gb_+gc_+gd_', 'kN/m²', '', 'Get'),
          ('Toit : plancher 16 + 4', 2.85, 'kN/m²', '', 'ta', True), ('Toit : forme de pente', 1.76, 'kN/m²', '', 'tb', True), ('Toit : étanchéité', .12, 'kN/m²', '', 'tc_', True), ('Toit : gravillons', .80, 'kN/m²', '', 'td_', True), ('Toit : enduit', .30, 'kN/m²', '', 'te_', True), ('G toit', '=ta+tb+tc_+td_+te_', 'kN/m²', '', 'Gto'),
          ('Q étage', 1.5, 'kN/m²', 'logement', 'Qet', True), ('Q toit', 1.0, 'kN/m²', 'entretien', 'Qto', True), ('Q escalier et palier', 2.5, 'kN/m²', '', 'Qes', True), ('Mur de 20 cm enduit', 2.70, 'kN/m² de mur', '', 'mur20', True), ('Mur de 15 cm enduit', 2.30, 'kN/m² de mur', '', 'mur15', True), ('Dalle pleine de 20 cm, finie', '=0.2*gba+1.3', 'kN/m²', 'palier et sol de la gaine', 'Gda')): s.un(*a)
s.sec('Transmission et sol')
for a in (('Poutrelle à 2 travées, Eurocode 2', 1.25, '', 'réaction élastique de l’appui central', 'kE', True), ('Poutrelle à 2 travées, BAEL', 1.15, '', 'B.6.2,11', 'kB', True), ('Poutre, appui voisin de rive, BAEL', 1.10, '', 'B.6.2,11', 'kP', True), ('Le sol porte', .20, 'MPa', 'HYPOTHÈSE : l’étude de sol tranche', 'qadm', True), ('Fond des semelles', 1.50, 'm', '', 'zf', True), ('Poids de la terre', 18, 'kN/m³', '', 'gso', True), ('Enrobage en fondation', .05, 'm', '', 'cf', True)): s.un(*a)
# ------------------------------------------------------------------ Escalier
E = R['escalier']; P = R['poutre_paliere']; G_ = R['bande_gaine']; s = F('Escalier', 'Escalier, sol de la gaine et poutre palière PH', 'Épisode 8. Pour 1 m de large : palier de repos puis volée, d’un seul tenant.', tete=UNE)
for a in (('Hauteur de marche', .17, 'm', '', 'hm', True), ('Giron', .27, 'm', '', 'gir', True), ('Épaisseur de la paillasse', .15, 'm', '', 'epa', True), ('Palier de repos, a', 1.325, 'm', '', 'apa', True), ('Portée totale', 3.585, 'm', 'de la façade à PH', 'yP', True)): s.un(*a)
s.un('Blondel : 2 h + g', '=2*hm+gir', 'm', 'entre 0,60 et 0,64', att=.61)
s.un('G de la volée', '=epa*gba/(gir/SQRT(gir^2+hm^2))+hm/2*gba+1.3', 'kN/m²', 'paillasse, marches, revêtement', 'gvo', att=E['g_volee']); s.un('G du palier', '=epa*gba+1.3', 'kN/m²', '', 'gpa', att=E['g_palier'])
for n, c1, c2, lab in (('u', 1.35, 1.5, 'à la rupture'), ('g', 1, 0, 'G seul'), ('q', 0, 1, 'Q seul')):
    s.un(f'Réaction sur PH, {lab}', f'=(({c1}*gpa+{c2}*Qes)*apa^2/2+({c1}*gvo+{c2}*Qes)*(yP-apa)*(apa+(yP-apa)/2))/yP', 'kN/m', '', 'RH'+n, att=None if n == 'u' else E['RH_G' if n == 'g' else 'RH_Q'])
s.un('Moment le plus fort', '=RHu^2/(2*(1.35*gvo+1.5*Qes))', 'kN·m', 'R² / 2p', 'Mes', att=E['BAEL']['M'])
for n, f in (('BAEL', 'fbu'), ('Eurocode 2', 'fcd')): s.un(f'Acier, {n}', f'=Mes/1000/(0.125*(1-0.4*1.25*(1-SQRT(1-2*Mes/1000/(0.125^2*{f}))))*fyd)*10000', 'cm²/m', 'd = 12,5 cm ; HA10 tous les 18 cm donne 4,36', att=E['BAEL' if n == 'BAEL' else 'EC2']['As'])
s.sec('Bande de dalle au sol de la gaine, 1,075 m de large')
s.un('Largeur', 1.075, 'm', '', 'bga', True, '0.000'); s.un('Chevêtre sur PH : G', '=(Gda*bga/2+0.2*hch*gba)*yP/2', 'kN', '', 'cheG', att=G_['chevetre_G']); s.un('Chevêtre sur PH : Q', '=Qes*bga/2*yP/2', 'kN', '', 'cheQ', att=G_['chevetre_Q'])
s.un('Part de la file D vers D2 : G', '=Gda*bga/2*yP*(yP/2)/Ly', 'kN', '', 'filG', att=G_['fileD_G']); s.un('Part de la file D vers D2 : Q', '=Qes*bga/2*yP*(yP/2)/Ly', 'kN', '', 'filQ', att=G_['fileD_Q'])
s.sec('Poutre PH : réaction du côté de D (distances depuis D)')
s.un('Volée ouest, milieu', 1.725, 'm', '1,20 m de large', 'xo', True, '0.000'); s.un('Volée est, milieu', 3.075, 'm', '1,20 m de large', 'xe', True, '0.000')
for n, pp, che, rh, k in (('G', '(bw*hb*gba+Gda*0.2)', 'cheG', 'RHg', 'G'), ('Q', '(Qes*0.2)', 'cheQ', 'RHq', 'Q')):
    s.un(f'Réaction en D, une volée : {n}', f'={pp}*Lx/2+{che}*(Lx-bga)/Lx+{rh}*1.2*(Lx-xo)/Lx', 'kN', 'sous le R+2', 'RD1'+n+'_', att=P['RD_'+k+'1']); s.un(f'Réaction en D, deux volées : {n}', f'=RD1{n}_+{rh}*1.2*(Lx-xe)/Lx', 'kN', 'sous le R+1', 'RD2'+n+'_', att=P['RD_'+k+'2'])
# ------------------------------------------------------------------ Poutre continue
g, q = R['P2']['etage']['EC2']['g'], R['P2']['etage']['EC2']['q']; s = F('Poutre continue', 'Poutre P2 : quatre travées, équation des trois moments', 'Eurocode 2. Chaque ligne est un cas de charge : Q est posé sur les travées qui font le plus de mal.', (40, 12, 12, 12), None); ws = s.ws
for i in range(5, 15): ws.column_dimensions[L(i)].width = 12
s.tete('Charges par travée (kN/m)', 'A-B', 'B-C', 'C-D', 'D-E')
rg = s.r
for lab, v in (('Étage : g', ['=Get*Ly*kE+bw*hb*gba+mur15*(het-hb)', '=Get*Ly*kE+bw*hb*gba', '=Get*Ly*kE+bw*hb*gba+mur15*(het-hb)', '=Get*Ly/2+bw*hb*gba+Gda*0.2']), ('Étage : q', ['=Qet*Ly*kE']*3+['=Qet*Ly/2+Qes*0.2']), ('Toit : g', ['=Gto*Ly*kE+bw*hb*gba']*4), ('Toit : q', ['=Qto*Ly*kE']*4)):
    ws.cell(s.r, 1, lab).border = BOX
    for i, f in enumerate(v): c = ws.cell(s.r, 2+i, f); c.number_format = '0.00'; c.border = BOX
    s.r += 1
for i in range(4): CTRL.append((ws.title, f'{L(2+i)}{rg}', 'g étage', g[i])); CTRL.append((ws.title, f'{L(2+i)}{rg+1}', 'q étage', q[i]))
s.r += 1; s.tete('Cas de charge', 'p A-B', 'p B-C', 'p C-D', 'p D-E', 'M en B', 'M en C', 'M en D', 'V à gauche de B', 'M travée A-B', 'Réaction en D')
def cas(lab, lg, cg, cq, pat, noms):
    r = s.r; ws.cell(r, 1, lab).border = BOX
    for i in range(4): ws.cell(r, 2+i, f'={cg}*{L(2+i)}{lg}+{cq*pat[i]}*{L(2+i)}{lg+1}')
    a, b, c = (f'({x}{r}+{y}{r})' for x, y in ('BC', 'CD', 'DE')); k = '*Lx^2/4/56'
    for col, f in ((6, f'=(15*{a}-4*{b}+{c}){k}'), (7, f'=(-4*{a}+16*{b}-4*{c}){k}'), (8, f'=({a}-4*{b}+15*{c}){k}'), (9, f'=B{r}*Lx/2+F{r}/Lx'), (10, f'=(B{r}*Lx/2-F{r}/Lx)^2/(2*B{r})' if cg else None), (11, f'=D{r}*Lx/2+(H{r}-G{r})/Lx+E{r}*Lx/2+H{r}/Lx')): ws.cell(r, col, f)
    for i in range(2, 12): ws.cell(r, i).number_format = '0.00'; ws.cell(r, i).border = BOX
    for nm, col, att in noms: nomme(ws, f'{col}{r}', nm); CTRL.append((ws.title, f'{col}{r}', lab, att))
    s.r += 1
e = R['P2']['etage']['EC2']; D2 = R['descente']['EC2']['D2']['rows']
cas('Étage, rupture : Q sur A-B, B-C et D-E', rg, 1.35, 1.5, (1, 1, 0, 1), (('MBE', 'F', e['MA']), ('VBE', 'I', e['VEd']))); cas('Étage, rupture : Q sur A-B et C-D', rg, 1.35, 1.5, (1, 0, 1, 0), (('MtE', 'J', e['MT']),))
cas('Étage : G seul', rg, 1, 0, (0, 0, 0, 0), (('RDgE', 'K', D2[1]['P2_G']),)); cas('Étage : Q seul sur A-B, C-D et D-E', rg, 0, 1, (1, 0, 1, 1), (('RDqE', 'K', D2[1]['P2_Q']),))
cas('Toit : G seul', rg+2, 1, 0, (0, 0, 0, 0), (('RTgE', 'K', D2[0]['P2_G']),)); cas('Toit : Q seul sur A-B, C-D et D-E', rg+2, 0, 1, (1, 0, 1, 1), (('RTqE', 'K', D2[0]['P2_Q']),))
cas('Étage, presque permanent : G + 0,3 Q sur A-B et C-D', rg, 1, .3, (1, 0, 1, 0), (('MqE', 'J', e['Mqp']),))
s.r += 1; ws.cell(s.r, 1, 'Moments en kN·m, comptés positifs sur appui ; efforts en kN. Système : 4 MB + MC = (p1 + p2) L²/4 ; MB + 4 MC + MD = (p2 + p3) L²/4 ; MC + 4 MD = (p3 + p4) L²/4.')
# ------------------------------------------------------------------ Descente D2
b2 = R['descente']['BAEL']['D2']; e2 = R['descente']['EC2']['D2']; s = F('Descente D2', 'Descente de charges du poteau D2', 'Épisode 8. Le poteau le plus chargé, à côté de l’escalier.', tete=DBL)
s.sec('Réaction de P2 en D (kN)')
s.deux('Toit : G', '=kP*(Gto*Ly*kB+bw*hb*gba)*Lx', '=RTgE', 'BAEL : 1,10 × charge × demi-travées', 'RTgB', 'x1E', ab=b2['rows'][0]['P2_G']); s.deux('Toit : Q', '=kP*Qto*Ly*kB*Lx', '=RTqE', '', 'RTqB', 'x2E', ab=b2['rows'][0]['P2_Q'])
s.deux('Étage : G', '=kP*((Get*Ly*kB+bw*hb*gba+mur15*(het-hb))+(Get*Ly/2+bw*hb*gba+Gda*0.2))*Lx/2', '=RDgE', 'travées C-D et D-E', 'RDgB', 'x3E', ab=b2['rows'][1]['P2_G']); s.deux('Étage : Q', '=kP*(Qet*Ly*kB+Qet*Ly/2+Qes*0.2)*Lx/2', '=RDqE', '', 'RDqB', 'x4E', ab=b2['rows'][1]['P2_Q'])
s.sec('Le reste, par niveau (kN), identique dans les deux règlements')
for lab, f, nm, a in (('Chaînage nord-sud', '=0.2*hch*gba*Ly', 'cha', 6.0), ('Poteau', '=cot^2*het*gba', 'pot', 4.78125), ('Murs de l’axe D, par étage', '=(mur20+mur15)*(het-hch)*Ly/2', 'mux', 27.6), ('Escalier et gaine, sous le R+2 : G', '=RD1G_*yP/Ly+filG', 'es1G_', b2['rows'][1]['esc_G']), ('Escalier et gaine, sous le R+2 : Q', '=RD1Q_*yP/Ly+filQ', 'es1Q_', b2['rows'][1]['esc_Q']), ('Escalier et gaine, sous le R+1 : G', '=RD2G_*yP/Ly+filG', 'es2G_', b2['rows'][2]['esc_G']), ('Escalier et gaine, sous le R+1 : Q', '=RD2Q_*yP/Ly+filQ', 'es2Q_', b2['rows'][2]['esc_Q'])): s.deux(lab, f, '', '', nm, ab=a)
s.sec('Au pied du poteau')
for lab, fb, fe, nb, ne, a, c in (('G total', '=RTgB+2*RDgB+3*(cha+pot)+2*mux+es1G_+es2G_', '=RTgE+2*RDgE+3*(cha+pot)+2*mux+es1G_+es2G_', 'GtB', 'GtE', b2['G'], e2['G']), ('Q total', '=RTqB+2*RDqB+es1Q_+es2Q_', '=RTqE+2*RDqE+es1Q_+es2Q_', 'QtB', 'QtE', b2['Q'], e2['Q']), ('Rupture : 1,35 G + 1,5 Q', '=1.35*GtB+1.5*QtB', '=1.35*GtE+1.5*QtE', 'NuB', 'NuE', b2['Nu'], e2['Nu']), ('Service : G + Q', '=GtB+QtB', '=GtE+QtE', 'NsB', 'NsE', b2['Ns'], e2['Ns'])): s.deux(lab+' (kN)', fb, fe, '', nb, ne, ab=a, ae=c)
s.deux('Presque permanent : G + 0,3 Q des étages (kN)', '', '=GtE+0.3*(QtE-RTqE)', 'pour le fluage', None, 'NqE', ae=e2['Nqp'])
# ------------------------------------------------------------------ Poutre P2
ba = R['P2']['etage']['BAEL']; s = F('Poutre P2', 'Poutre P2, travée A-B, 20 × 40', 'Épisode 9. BAEL : méthode forfaitaire entre faces des poteaux. Eurocode 2 : calcul élastique entre axes.', tete=DBL)
s.deux('Portée (m)', '=Lx-cot', '=Lx', '', 'LcB'); s.deux('BAEL : charge à la rupture pu (kN/m)', '=1.35*(Get*Ly*kB+bw*hb*gba+mur15*(het-hb))+1.5*Qet*Ly*kB', '', '', 'puB', ab=53.2908)
s.deux('BAEL : α = Q / (G + Q)', '=Qet*Ly*kB/(Get*Ly*kB+bw*hb*gba+mur15*(het-hb)+Qet*Ly*kB)', '', 'annexe E.1', 'alB', fmt='0.000', ab=ba['alpha'][0]); s.deux('BAEL : M0 = pu L² / 8 (kN·m)', '=puB*LcB^2/8', '', '', 'M0B', ab=ba['M0'][0])
s.deux('Moment sur l’appui B (kN·m)', '=0.5*M0B', '=MBE', '', 'MBB', ab=ba['MA'], ae=e['MA']); s.deux('Moment en travée (kN·m)', '=MAX(MAX(1+0.3*alB,1.05)*M0B-MBB/2,(1.2+0.3*alB)/2*M0B)', '=MtE', '', 'MtB', ab=ba['MT'], ae=e['MT']); s.deux('Effort tranchant (kN)', '=1.1*puB*LcB/2', '=VBE', '', 'VB', ab=ba['Vu'], ae=e['VEd'])
s.deux('Acier minimal (cm²)', '=0.23*ftj/fyk*bw*db*10000', '=MAX(0.26*fctm/fyk,0.0013)*bw*db*10000', '', 'AmB', 'AmE', ab=ba['Asmin'], ae=e['Asmin'])
for z, M, lab, bars in (('t', 'Mt', 'en travée', ((2, 16, 1, 14), (2, 16, 1, 14))), ('a', 'MB', 'sur l’appui', ((2, 12, 1, 10), (2, 20, 0, 0)))):
    s.sec(f'Acier {lab}'); K2 = 'MT_f' if z == 't' else 'MA_f'
    s.deux('μ = M / (b d² f)', f'={M}B/1000/(bw*db^2*fbu)', f'={M}E/1000/(bw*db^2*fcd)', '', f'mu{z}B', f'mu{z}E', '0.000', ab=ba[K2]['mu'], ae=e[K2]['mu']); s.deux('Sous la limite ?', f'=IF(mu{z}B<mulB,"OK","NON")', f'=IF(mu{z}E<mulE,"OK","NON")', '', fmt='@')
    s.deux('z = d (1 − 0,4 α), α = 1,25 (1 − √(1 − 2 μ)) (m)', f'=db*(1-0.5*(1-SQRT(1-2*mu{z}B)))', f'=db*(1-0.5*(1-SQRT(1-2*mu{z}E)))', '', f'z{z}B', f'z{z}E', '0.000', ab=ba[K2]['z'], ae=e[K2]['z'])
    s.deux('Acier nécessaire (cm²)', f'=MAX({M}B/1000/(z{z}B*fyd)*10000,AmB)', f'=MAX({M}E/1000/(z{z}E*fyd)*10000,AmE)', '', f'An{z}B', f'An{z}E', ab=ba[K2]['As'], ae=e[K2]['As'])
    for i, t in enumerate(('Barres : nombre', 'Barres : diamètre (mm)', 'Barre en plus : nombre', 'Barre en plus : diamètre (mm)')): s.deux(t, bars[0][i], bars[1][i], 'à choisir', f'n{z}{i}B', f'n{z}{i}E', '0', inp=True)
    s.deux('Acier posé (cm²)', *(f'=(n{z}0{c}*n{z}1{c}^2+n{z}2{c}*n{z}3{c}^2)*PI()/400' for c in 'BE'), '', f'Ap{z}B', f'Ap{z}E'); s.deux('Assez ?', *(f'=IF(Ap{z}{c}>=An{z}{c},"OK","NON")' for c in 'BE'), fmt='@')
s.sec('Cadres HA6 à deux brins : 0,566 cm²')
s.deux('BAEL : τu = Vu / (b d) (MPa)', '=VB/1000/(bw*db)', '', 'limite : 3,33 MPa (A.5.1)', 'tau', ab=ba['cadres']['tau']); s.deux('EC2 : ce que tiennent les bielles (kN)', '', '=bw*0.9*db*0.6*(1-fck/250)*fcd*1000/2.9', 'cot θ = 2,5', ae=e['cadres']['VRdmax'])
s.deux('Cadres nécessaires (cm²/m)', '=MAX(gams*(tau-0.3*ftj)/(0.9*fyk)*bw*10000,0.4*bw/fyk*10000)', '=MAX(VBE/(0.9*db*fyd*1000*2.5)*10000,0.08*SQRT(fck)/fyk*bw*10000)', '', 'swB', 'swE', ab=ba['cadres']['asw'], ae=e['cadres']['asw']); s.deux('Un cadre tous les (cm)', '=ROUNDDOWN(MIN(0.566/swB*100,90*db,40),0)', '=ROUNDDOWN(MIN(0.566/swE*100,75*db),0)', '', fmt='0', ab=12, ae=14)
s.sec('En service'); s.deux('Axe neutre x (m), n = 15', *(f'=(-15*Apt{c}/10000+SQRT((15*Apt{c}/10000)^2+2*bw*15*Apt{c}/10000*db))/bw' for c in 'BE'), '', 'xnB', 'xnE', '0.000'); s.deux('Inertie fissurée (m⁴)', *(f'=bw*xn{c}^3/3+15*Apt{c}/10000*(db-xn{c})^2' for c in 'BE'), '', 'InB', 'InE', '0.000000')
s.deux('BAEL : béton (MPa), limite 15', '=MtB*((Get*Ly*kB+bw*hb*gba+mur15*(het-hb)+Qet*Ly*kB)/puB)/1000*xnB/InB', '', '', ab=ba['sig_bc']); s.deux('EC2 : acier (MPa), tableaux 7.2N et 7.3N', '', '=15*MqE/1000*(db-xnE)/InE', '', ae=e['sig_s']); s.deux('EC2 : portée / d, limite 23', '', '=Lx/db', '7.4.2', ae=e['ld'])
# ------------------------------------------------------------------ Courbe N-M
s = F('Courbe N-M', 'Ce que tient la section 25 × 25 avec 4 barres, Eurocode 2', 'Une ligne par position de l’axe neutre x. La première colonne descend la section, N et M en sortent.', (14, 14, 14, 16), ('x (m)', 'N (kN)', 'M (kN·m)', 'courbure')); ws = s.ws; r0 = s.r
for i in range(118):
    r = r0+i; x = f'A{r}'; k = f'D{r}'; y = f'MIN(0.8*{x},cot)'; s1, s2 = (f'MAX(MIN({k}*({x}-{d})*Es,fyd),-fyd)' for d in ('(cot-dpo)', 'dpo'))
    for c, f, fm in ((1, f'=0.02+{i}*0.005', '0.000'), (2, f'=(cot*{y}*fcd+AspE/20000*({s1}+{s2}))*1000', '0.0'), (3, f'=(cot*{y}*fcd*(cot/2-{y}/2)+AspE/20000*({s1}-{s2})*(dpo-cot/2))*1000', '0.00'), (4, f'=IF({x}<=cot,0.0035/{x},0.002/({x}-(1-0.002/0.0035)*cot))', '0.0000')): ws.cell(r, c, f).number_format = fm
for nm, c in (('NMn', 'B'), ('NMm', 'C')): wb.defined_names[nm] = DefinedName(nm, attr_text=f"'Courbe N-M'!${c}${r0}:${c}${r0+117}")
# ------------------------------------------------------------------ Poteau D2
pb, pe = R['poteau']['BAEL'], R['poteau']['EC2']; s = F('Poteau D2', 'Poteau D2 au rez-de-chaussée', 'Épisode 10.', tete=DBL)
s.deux('Hauteur du poteau (m)', '=het', '=het-hb', 'BAEL de plancher à plancher ; EC2 sous la poutre', 'hoB', 'hoE'); s.deux('Longueur de flambement : 0,7 × hauteur (m)', '=0.7*hoB', '=0.7*hoE', 'B.8.3,31', 'lfB', 'lfE', '0.000'); s.deux('Élancement λ = lf √12 / côté', '=lfB*SQRT(12)/cot', '=lfE*SQRT(12)/cot', '', 'laB', 'laE', '0.0', ab=R['poteau']['BAEL_hauteur']['lam'], ae=R['poteau']['lam'])
s.deux('Barres : nombre', 4, 4, 'à choisir', 'npB', 'npE', '0', True); s.deux('Barres : diamètre (mm)', 12, 12, 'à choisir', 'fpB', 'fpE', '0', True); s.deux('Acier posé (cm²)', '=npB*fpB^2*PI()/400', '=npE*fpE^2*PI()/400', '', 'AspB', 'AspE')
s.sec('BAEL 91 : un coefficient (B.8.4,1)')
s.deux('α', '=IF(laB<=50,0.85/(1+0.2*(laB/35)^2),0.6*(50/laB)^2)', '', '', 'alpB', fmt='0.000', ab=pb['alpha']); s.deux('α / 1,10', '=alpB/1.1', '', 'charge avant 90 jours', 'aleB', fmt='0.000', ab=pb['alpha_eff']); s.deux('Part du béton (kN)', '=(cot-0.02)^2*fck/(0.9*gamc)*1000', '', '', 'NbB', fmt='0.0', ab=pb['Nb'])
s.deux('Acier calculé (cm²)', '=MAX((NuB/aleB-NbB)/fyd*10,0)', '', '', ab=pb['A_th']); s.deux('Acier minimal (cm²)', '=MAX(16*cot,0.002*cot^2*10000)', '=MAX(0.1*NuE/fyd*10,0.002*cot^2*10000)', 'A.8.1 ; 9.5.2', 'AmpB', 'AmpE', ab=4, ae=pe['Asmin']); s.deux('Le poteau peut porter (kN)', '=aleB*(NbB+AspB*fyd/10)', '', '', 'NliB', fmt='0.0', ab=pb['NuLim']); s.deux('Assez ?', '=IF(AND(NliB>=NuB,AspB>=AmpB),"OK","NON")', '', '', fmt='@'); s.deux('Utilisé à', '=NuB/NliB', '', '', fmt='0%')
s.sec('Eurocode 2 : des décalages (5.8.8)')
for lab, f, nm, fm, a, nt in (('d (m)', '=cot-0.036-fpE/2000', 'dpo', '0.000', pe['d'], 'enrobage 3 cm, cadre HA6'), ('n = NEd / (Ac fcd)', '=NuE/1000/(cot^2*fcd)', 'nnE', '0.00', pe['n'], ''), ('Élancement limite', '=20*0.7*1.1*0.7/SQRT(nnE)', 'lalE', '0.0', pe['lam_lim'], '5.8.3.1'), ('ω', '=AspE/10000*fyd/(cot^2*fcd)', 'omE', '0.000', pe['omega'], ''), ('Fluage φ (28 jours, 70 % d’humidité)', '=(1+(1-0.7)/(0.1*(cot*500)^(1/3)))*16.8/SQRT(fck+8)/(0.1+28^0.2)', 'phE', '0.00', pe['phi_inf'], 'annexe B'), ('φ efficace', '=phE*NqE/NuE', 'pefE', '0.00', pe['phief'], ''), ('Kφ', '=MAX(1+(0.35+fck/200-laE/150)*pefE,1)', 'KpE', '0.00', pe['Kphi'], ''), ('Kr', '=MIN((1+omE-nnE)/(0.6+omE),1)', 'KrE', '0.00', pe['Kr'], ''), ('Décalage de pose l0 / 400 (mm)', '=lfE/400*1000', 'eiE', '0.0', pe['ei']*1000, ''), ('Décalage de courbure e2 (mm)', '=KrE*KpE*fyd/Es/(0.45*dpo)*lfE^2/10*1000', 'e2E_', '0.0', pe['e2']*1000, ''), ('Décalage retenu (mm)', '=MAX(eiE+e2E_,20,cot/30*1000)', 'erE', '0.0', 20, '20 mm au moins (6.1)'), ('MEd (kN·m)', '=NuE*erE/1000', 'MEd', '0.0', pe['MEd'], '')): s.deux(lab, '', f, nt, None, nm, fm, ae=a)
i = 'MATCH(NuE,NMn,1)'; s.deux('MRd, lu sur la courbe N-M (kN·m)', '', f'=INDEX(NMm,{i})+(NuE-INDEX(NMn,{i}))*(INDEX(NMm,{i}+1)-INDEX(NMm,{i}))/(INDEX(NMn,{i}+1)-INDEX(NMn,{i}))', '', None, 'MRd', '0.0', ae=pe['MRd']); s.deux('Assez ?', '', '=IF(AND(MRd>=MEd,AspE>=AmpE),"OK","NON")', '', fmt='@')
s.deux('Cadres, un tous les (cm)', '=MIN(1.5*fpB,40,cot*100+10)', '=MIN(2*fpE,cot*100,40)', 'EC2 : × 0,6 aux extrémités', fmt='0', ab=18, ae=24)
# ------------------------------------------------------------------ Semelle D2
sb, se = R['semelles']['BAEL'], R['semelles']['EC2']; s = F('Semelle D2', 'Semelle du poteau D2', 'Épisode 11. Le côté est la plus petite taille du tableau du bas qui respecte le sol. Changez la valeur du sol dans Données.', tete=DBL)
s.deux('Longrines et murs du rez-de-chaussée (kN)', '=(mur15*(het-hb)+2*bw*hb*gba)*Lx/2+Ly*((mur20+mur15)/2*(het-hch)+bw*hb*gba)', '=(mur15*(het-hb)+2*bw*hb*gba)*Lx/2+Ly*((mur20+mur15)/2*(het-hch)+bw*hb*gba)', 'files 2 et D', 'loB', 'loE', ab=R['semelles']['longrines']['D2'], ae=R['semelles']['longrines']['D2'])
s.deux('Bas du poteau (kN)', '=cot^2*1.1*gba', '=cot^2*1.1*gba', '', 'bpB', 'bpE'); s.deux('Service (kN)', '=NsB+loB+bpB', '=NsE+loE+bpE', '', 'NfB', 'NfE', ab=sb['Ns'], ae=se['Ns']); s.deux('Rupture (kN)', '=NuB+1.35*(loB+bpB)', '=NuE+1.35*(loE+bpE)', '', 'NgB', 'NgE', ab=sb['Nu'], ae=se['Nu'])
s.deux('Côté A (m)', '=MIN(TabB)', '=MIN(TabE)', 'tableau du bas', 'AsB', 'AsE', ab=sb['A'], ae=se['A']); H = lambda a: f'CEILING((MAX(({a}-cot)/4,0.2)+cf)*100,5)/100'; s.deux('Hauteur (m)', '='+H('AsB'), '='+H('AsE'), 'un quart du débord, plus l’enrobage', 'hsB', 'hsE', ab=sb['h'], ae=se['h']); s.deux('d (m)', '=hsB-cf', '=hsE-cf', '', 'dsB', 'dsE')
s.deux('Semelle et terre (kN)', *(f'=As{c}^2*hs{c}*gba+(As{c}^2-cot^2)*(zf-hs{c})*gso' for c in 'BE'), '', 'ptB', 'ptE', ab=sb['pp'], ae=se['pp']); s.deux('Pression sur le sol (MPa)', *(f'=(Nf{c}+pt{c})/As{c}^2/1000' for c in 'BE'), '', 'qqB', 'qqE', '0.000', ab=sb['q_els'], ae=se['q_els']); s.deux('Le sol suit ?', *(f'=IF(qq{c}<=qadm,"OK","NON")' for c in 'BE'), fmt='@')
s.sec('Acier du fond, dans chaque sens'); s.deux('BAEL : limite de l’acier en service (MPa)', '=MIN(2/3*fyk,MAX(0.5*fyk,110*SQRT(1.6*ftj)))', '', 'A.4.5,33', 'sgs', ab=sb['sig_ser']); s.deux('BAEL : bielles (cm²)', '=MAX(NgB*(AsB-cot)/(8*dsB*fyd),NfB*(AsB-cot)/(8*dsB*sgs))*10', '', 'rupture et service', 'AbB', ab=sb['As'])
s.deux('EC2 : calcul (cm²)', '', '=NgE/2*(AsE/4-0.35*cot)/(0.9*dsE)/fyd*10', '9.8.2.2', None, 'AcE', ae=se['As_t']); s.deux('EC2 : minimum (cm²)', '', '=MAX(0.26*fctm/fyk,0.0013)*AsE*dsE*10000', '9.2.1.1', None, 'AiE', ae=se['Asmin'])
s.deux('Nombre de HA12', '=ROUNDUP(AbB/1.131,0)', '=ROUNDUP(MAX(AcE,AiE)/1.131,0)', '', 'nhaB', 'nhaE', '0', ab=10, ae=11); s.deux('Un tous les (cm)', *(f'=(As{c}-2*cf)/(nha{c}-1)*100' for c in 'BE'), fmt='0.0', ab=sb['esp'], ae=se['esp'])
s.sec('Poinçonnement, Eurocode 2 (6.4.4)'); s.deux('Taux le plus défavorable', '', '=MAX(Poi)', 'sous 1 : aucun acier de plus', None, 'ppp', ae=se['poinconnement']['ratio']); s.deux('Assez ?', '', '=IF(ppp<1,"OK","NON")', '', fmt='@')
s.sec('Tableau 1 : pression selon le côté A'); s.tete('A (m)', 'BAEL (MPa)', 'Eurocode 2 (MPa)', 'A si le sol suit : BAEL ; Eurocode 2 en colonne E'); ws = s.ws; r0 = s.r
for i in range(61):
    r = r0+i; a = f'A{r}'; h = H(a); ws.cell(r, 1, f'=1+{i}*0.05').number_format = '0.00'
    for c, N in ((2, 'NfB'), (3, 'NfE')): ws.cell(r, c, f'=({N}+{a}^2*{h}*gba+({a}^2-cot^2)*(zf-{h})*gso)/{a}^2/1000').number_format = '0.000'
    for c, k in ((4, 'B'), (5, 'C')): ws.cell(r, c, f'=IF({k}{r}<=qadm,{a},99)').number_format = '0.00'
for nm, c in (('TabB', 'D'), ('TabE', 'E')): wb.defined_names[nm] = DefinedName(nm, attr_text=f"'Semelle D2'!${c}${r0}:${c}${r0+60}")
s.r = r0+61; s.sec('Tableau 2 : poinçonnement à la distance a du poteau'); s.tete('a (m)', 'vEd (MPa)', 'vRd (MPa)', 'taux'); r0 = s.r
for i in range(1, 41):
    r = r0+i-1; a = f'A{r}'; ain = f'(cot^2+4*cot*{a}+PI()*{a}^2)'; k = 'MIN(1+SQRT(200/(dsE*1000)),2)'; ro = 'MIN(nhaE*1.131/10000/(AsE*dsE),0.02)'
    for c, f in ((1, f'=2*dsE*{i}/40'), (2, f'=IF(cot+2*{a}>AsE,0,(NgE-NgE/AsE^2*{ain})/1000/((4*cot+2*PI()*{a})*dsE))'), (3, f'=MAX(0.12*{k}*(100*{ro}*fck)^(1/3),0.035*{k}^1.5*SQRT(fck))*2*dsE/{a}'), (4, f'=B{r}/C{r}')): ws.cell(r, c, f).number_format = '0.000'
wb.defined_names['Poi'] = DefinedName('Poi', attr_text=f"'Semelle D2'!$D${r0}:$D${r0+39}")
# ------------------------------------------------------------------ Longrine
lo = R['longrine']; s = F('Longrine', 'Longrine sous un mur de 20 cm', 'Épisode 11. Façade : 4 travées de 3,80 m. Axes A, D et E : 2 travées de 4,00 m.', tete=('Étape', 'Façade', 'Axes A, D, E', 'Note'))
s.deux('Charge (kN/m)', '=mur20*(het-hb)+bw*hb*gba', '=mur20*(het-hch)+bw*hb*gba', 'mur et poids propre', 'gl1_', 'gl2_', ab=lo['g'], ae=lo['files_A_D_E']['g']); s.deux('Eurocode 2 : moment sur appui (kN·m)', '=1.35*gl1_*Lx^2*6/56', '=1.35*gl2_*Ly^2/8', 'poutres continues', 'ml1_', 'ml2_', ab=lo['EC2']['MA'], ae=lo['files_A_D_E']['M'])
s.deux('Acier (cm²), d = 33 cm', *(f'=ml{i}_/1000/(0.33*(1-0.5*(1-SQRT(1-2*ml{i}_/1000/(bw*0.33^2*fcd))))*fyd)*10000' for i in (1, 2)), '', 'al1_', 'al2_', ab=lo['EC2']['MA_f']['As'], ae=lo['files_A_D_E']['As']); s.deux('Barres, en haut et en bas', '=IF(al1_<=1.57,"2 HA10",IF(al1_<=2.26,"2 HA12","2 HA14"))', '=IF(al2_<=1.57,"2 HA10",IF(al2_<=2.26,"2 HA12","2 HA14"))', 'cadres HA6 tous les 24 cm', fmt='@')
# ------------------------------------------------------------------ Soleil et règles
so = K['soleil']; s = F('Soleil et règles', 'Terrain, recul, ombre et rampe', 'Épisodes 1 à 6.', tete=UNE)
for a in (('Terrain : largeur', 20, 'm', '', 'tl', True), ('Terrain : profondeur', 25, 'm', '', 'tp', True), ('Recul sur la rue', 4, 'm', 'loi n° 6-2019, article 6', 'rr', True), ('Recul sur les voisins', 2, 'm', 'même article', 'rv', True), ('Maison : longueur', 15.45, 'm', '', 'mL', True), ('Maison : largeur', 8.25, 'm', '', 'ml_', True), ('Maison : recul choisi sur la rue', 6, 'm', '', 'rm', True)): s.un(*a)
s.un('Zone constructible', '=(tl-2*rv)*(tp-rr-rv)', 'm²', '', att=304); s.un('Emprise au sol', '=mL*ml_', 'm²', '', 'emp', fmt='0.0', att=127.4625); s.un('Emprise / terrain', '=emp/(tl*tp)', '', '', fmt='0.0%'); s.un('Plancher, trois niveaux', '=3*emp', 'm²', '', fmt='0', att=382.3875)
s.un('Largeur de la bande d’infiltration', 2.75, 'm', '', 'lbi', True); s.un('Cour disponible', '=tp-rm-ml_', 'm', '', 'cour', att=10.75); s.un('Cour nécessaire : 5 + bande + 3', '=5+lbi+3', 'm', 'DTU 64.1', 'cne'); s.un('La cour suffit ?', '=IF(cour>=cne,"OK","NON")', fmt='@')
s.sec('Ombre : saillie × tangente'); s.un('Latitude sud', 4.8, '°', '', 'lat', True, '0.0'); s.un('Hauteur du soleil à midi, 21 juin (nord)', '=90-(lat+23.44)', '°', '', 'sj', fmt='0.0', att=so['juin']); s.un('Hauteur du soleil à midi, 21 décembre (sud)', '=90-(23.44-lat)', '°', '', 'sd', fmt='0.0', att=so['dec'])
s.un('Balcon au sud', 1.20, 'm', '', 'bal', True); s.un('Casquette au nord', .80, 'm', '', 'cas', True); s.un('Hauteur ombrée au sud, décembre', '=bal*TAN(RADIANS(sd))', 'm', 'la baie fait 2,40 m', att=3.557); s.un('Vitrage ombré au nord, juin', '=cas*TAN(RADIANS(sj))-0.1', 'm', '10 cm sous la casquette', 'vio', att=so['nord_080']); s.un('Baie de la cuisine à l’ombre', '=MIN(vio/2.4,1)', '', '', fmt='0%', att=.579); s.un('Rampe de 5 % pour 15 cm', '=0.15/0.05', 'm', '', att=3)
# ------------------------------------------------------------------ Eau
ea, pl, ass = K['eau'], K['pluie'], K['assainissement']; s = F('Eau', 'Eau froide, réserve, pompe, pluie et fosse', 'Épisode 12.', tete=('Appareil (un logement)', 'Nombre', 'Débit (L/s)', 'Total (L/s)')); r0 = s.r
for n_, d_, k in ea['appareils']:
    for c, v in ((1, n_), (2, k), (3, d_), (4, f'=B{s.r}*C{s.r}')): x = s.ws.cell(s.r, c, v); x.border = BOX; x.number_format = '0.00' if c > 2 else '0'; x.fill = JAUNE if c in (2, 3) else PatternFill()
    s.r += 1
r1 = s.r-1; s.r += 1; s.tete(*UNE)
s.un('Appareils d’un logement', f'=SUM(B{r0}:B{r1})', '', '', 'nap', fmt='0', att=9); s.un('Débit total d’un logement', f'=SUM(D{r0}:D{r1})', 'L/s', '', 'dto', att=ea['somme']); s.un('Logements', 3, '', '', 'nlo', True, '0')
s.un('Débit probable d’un logement', '=0.8/SQRT(nap-1)*dto', 'L/s', 'y = 0,8 / √(n − 1)', 'dlo', att=ea['Q']); s.un('Diamètre intérieur à 1 m/s', '=SQRT(4*dlo/1000/PI())*1000', 'mm', '', fmt='0.0', att=ea['D10']); s.un('Débit probable des trois logements', '=0.8/SQRT(nlo*nap-1)*nlo*dto', 'L/s', '', 'dco', att=ea['Q3']); s.un('Diamètre intérieur à 1,5 m/s', '=SQRT(4*dco/1000/(PI()*1.5))*1000', 'mm', '', fmt='0.0', att=ea['D3'])
s.sec('Bâche et pompe'); s.un('Habitants', 12, '', '', 'hab', True, '0'); s.un('Litres par personne et par jour', 150, 'L', 'hypothèse', 'lpj', True, '0'); s.un('Jours de coupure', 3, '', 'demandez aux voisins', 'jco', True, '0'); s.un('Réserve', '=hab*lpj*jco/1000', 'm³', 'on prend 6 m³', att=5.4)
s.un('Hauteur à monter', '=1.5+2*het+2.1', 'm', '', 'hge', att=ea['Hgeo']); s.un('Pression au robinet', 15, 'm d’eau', '', 'pro', True); s.un('Hauteur totale de la pompe', '=(hge+pro)*1.2', 'm', 'frottements 20 %', 'hmt', fmt='0.0', att=ea['HMT']); s.un('Débit de la pompe', '=dco*3.6', 'm³/h', '', att=ea['Qh']); s.un('Puissance, rendement 0,5', '=9.81*dco/1000*hmt/0.5', 'kW', 'moteur courant : 0,75 kW', att=ea['Pabs'])
s.sec('Pluie'); s.un('Toit et petit toit du balcon', '=emp+11.65*1.2', 'm²', '', 'toi', fmt='0.0', att=pl['toit']); s.un('Intensité de la pluie', 270, 'mm/h', 'hypothèse', 'ipl', True, '0'); s.un('Débit', '=toi*ipl/3600', 'L/s', '', att=pl['Q']); s.un('Section, entrée en cône', '=toi*0.7*1.5', 'cm²', 'droite : 1 cm² par m²', 'sco', fmt='0', att=148.51); s.un('Section de deux Ø 100', '=2*PI()*25', 'cm²', '', 'sde', fmt='0', att=pl['section_desc']); s.un('Assez ?', '=IF(sde>=sco,"OK","NON")', fmt='@')
s.un('Débit de chaque côté de la maison', '=toi*ipl/3600/2', 'L/s', 'vers le caniveau de la rue', 'qco', att=pl['Q_cote']); s.un('Ø 125 enterré à 1 %, plein', '=PI()*0.1186^2/4*(0.1186/4)^(2/3)*SQRT(0.01)/0.011*1000', 'L/s', 'Manning, n = 0,011', 'qmx', att=pl['Q125']); s.un('Assez ? ', '=IF(qmx>=qco,"OK","NON")', fmt='@'); s.un('Descente sur 18 m à 1 %', '=18*0.01', 'm', 'le caniveau doit être plus bas', att=pl['descente_rue'])
s.sec('Fosse'); s.un('Pièces principales', 9, '', '', 'pip', True, '0'); s.un('Volume', '=3+MAX(pip-5,0)', 'm³', 'DTU 64.1', fmt='0', att=7); s.un('Poids de la fosse vide', '=(3.5*2*2-3.2*1.7*1.65)*gba', 'kN', '3,50 × 2,00 × 2,00 m', 'pfo', fmt='0', att=ass['poids']); s.un('Poussée, eau du sol jusqu’en haut', '=3.5*2*2*10', 'kN', '', 'pou', fmt='0', att=ass['poussee_max']); s.un('Vide, elle', '=IF(pfo>=pou,"tient","flotte")', '', 'la remplir aussitôt vidée', fmt='@'); s.un('Pente du collecteur : 2 % sur 12,8 m', '=12.8*0.02', 'm', '', att=ass['chute'])
# ------------------------------------------------------------------ Climatisation
cl = K['clim']; s = F('Climatisation', 'Le froid, poste par poste', 'Épisode 13.', tete=UNE)
for a in (('Air dehors', 32, '°C', 'hypothèse', 'Tde', True, '0'), ('Air dedans', 26, '°C', '', 'Tda', True, '0'), ('Eau dans l’air dehors', .0242, 'kg/kg', '', 'wde', True, '0.0000'), ('Eau dans l’air dedans', .0116, 'kg/kg', '', 'wda', True, '0.0000'), ('Air neuf', 25, 'm³/h par personne', '', 'aip', True, '0')): s.un(*a)
s.un('Écart d’enthalpie', '=1.006*(Tde-Tda)+wde*(2501+1.86*Tde)-wda*(2501+1.86*Tda)', 'kJ/kg', '', 'dhh', att=cl['dh'])
ro, rc = cl['sejour_toit_isole']['postes'], cl['chambre']['postes']; mu_ = cl['sejour']['postes']['Murs de façade']/(2.4*6); mc = rc['Murs de façade']/(2.4*6)
s.r += 1; s.tete('Poste', 'Séjour et cuisine', 'Chambre 1', 'Note')
s.deux('Surface (m²)', cl['S_ouvert'], 13.965, '', 'sS', 'sC', '0.0', True); s.deux('Personnes', 6, 2, '', 'pS', 'pC', '0', True); s.deux('Vitrage (m²)', 20.16, 2.61, '', 'vS', 'vC', '0.00', True); s.deux('Mur de façade (m²)', round(mu_, 3), round(mc, 3), '', 'mS', 'mC', '0.00', True); s.deux('Appareils (W)', 800, 100, '', 'aS', 'aC', '0', True)
s.deux('Toit : W par m² et par degré', 0, 0, '0 à l’étage ; 0,6 toit isolé ; 3,3 toit nu', 'uS', 'uC', '0.0', True)
for lab, f, k in (('Air neuf (W)', '=p{0}*aip*1.16/3600*dhh*1000', 'Air neuf'), ('Personnes (W)', '=130*p{0}', 'Personnes'), ('Éclairage (W)', '=6*s{0}', 'Éclairage'), ('Soleil (W)', '=v{0}*38.4', 'Soleil par les vitrages'), ('Vitres (W)', '=v{0}*5.8*(Tde-Tda)', 'Chaleur par les vitrages'), ('Murs (W)', '=m{0}*2.4*(Tde-Tda)', 'Murs de façade'), ('Toit (W)', '=s{0}*u{0}*15', 'Toit')):
    i = {'Air neuf (W)': 'q1', 'Personnes (W)': 'q2', 'Éclairage (W)': 'q3', 'Soleil (W)': 'q4', 'Vitres (W)': 'q5', 'Murs (W)': 'q6', 'Toit (W)': 'q7'}[lab]; s.deux(lab, f.format('S'), f.format('C'), 'écart de 15 °C sous un toit au soleil' if k == 'Toit' else '', i+'S', i+'C', '0', ab=cl['sejour']['postes'][k], ae=rc[k])
s.deux('Total (W)', *('='+'+'.join(f'q{i}{c}' for i in range(1, 8))+f'+a{c}' for c in 'SC'), '', 'toS', 'toC', '0', ab=cl['sejour']['total'], ae=cl['chambre']['total']); s.deux('Avec 10 % de marge (kW)', '=toS*1.1/1000', '=toC*1.1/1000', '', 'kwS', 'kwC', '0.0', ab=cl['sejour']['marge']/1000, ae=cl['chambre']['marge']/1000); s.deux('En BTU/h', '=kwS*3412', '=kwC*3412', '', fmt='0', ab=cl['sejour']['btu'], ae=cl['chambre']['btu'])
# ------------------------------------------------------------------ Électricité
el, gr = K['elec'], K['groupe']; s = F('Électricité', 'Puissance, câble, groupe et lampes', 'Épisode 14.', tete=('Appareils d’un logement', 'Installé (W)', 'Coefficient', 'Utilisé (W)'))
def table(rows, f):
    a = s.r
    for row in rows:
        for c, v in enumerate(list(row)+[f.format(r=s.r)]): x = s.ws.cell(s.r, c+1, v); x.border = BOX; x.number_format = '0.0' if (c == 2 and isinstance(v, float)) else '0'; x.fill = JAUNE if c and not str(v).startswith('=') else PatternFill()
        s.r += 1
    return a, s.r-1
a, b = table(el['charges'], '=B{r}*C{r}'); s.r += 1; s.tete(*UNE); s.un('Installé', f'=SUM(B{a}:B{b})', 'W', '', 'pin', fmt='0', att=el['installee']); s.un('Utilisé', f'=SUM(D{a}:D{b})', 'W', '', 'put', fmt='0', att=el['utilisee']); s.un('Courant', '=put/(230*0.9)', 'A', 'facteur de puissance 0,9', 'ibe', fmt='0.0', att=el['Ib'])
s.un('Longueur du câble', 20, 'm', 'du compteur au tableau', 'lca', True, '0'); s.un('Section', 16, 'mm²', '', 'sca', True, '0'); s.un('Chute de tension', '=2*ibe*(0.0237/sca*0.9+0.00008*SQRT(1-0.9^2))*lca/230', '', '', fmt='0.00%', att=el['sections']['16']/100); s.un('Terre maximale, différentiel 30 mA', '=50/0.03', 'Ω', '', fmt='0', att=el['RA'])
s.r += 1; s.tete('À garder pendant une coupure', 'Puissance (W)'); a = s.r
for n_, v in gr['charges']: s.un(n_, v, 'W', '', inp=True, fmt='0')
s.un('Total', f'=SUM(B{a}:B{s.r-1})', 'W', '', 'pgr', fmt='0', att=gr['P']); s.un('En marche', '=pgr/1000/0.8', 'kVA', '', fmt='0.0', att=gr['S']); s.un('Au démarrage de la pompe', f'=(pgr-B{s.r-3})/1000/0.8+3*B{s.r-3}/1000/0.8', 'kVA', 'on choisit 12 kVA', fmt='0.0', att=gr['demarrage'])
s.r += 1; s.tete('Pièce', 'Surface (m²)', 'Lux voulus', 'Lampes de 800 lm'); 
for z in K['eclairage']:
    for c, v in enumerate((z['piece'], round(z['S'], 2), z['lux'], f'=MAX(1,ROUND(B{s.r}*C{s.r}/(0.5*0.8*800)+0.2,0))')): x = s.ws.cell(s.r, c+1, v); x.border = BOX; x.fill = JAUNE if c in (1, 2) else PatternFill(); x.number_format = '0.0' if c == 1 else '0'
    CTRL.append((s.ws.title, f'D{s.r}', z['piece'], z['nb'])); s.r += 1
# ------------------------------------------------------------------ Synthèse
s = F('Synthèse', 'BAEL 91 et Eurocode 2, côte à côte', 'Les écarts viennent de la méthode, pas d’une erreur : épisodes 8 à 11.', tete=('Grandeur', 'BAEL 91', 'Eurocode 2', 'Écart'))
for lab, b_, e_ in (('Charge du poteau D2 à la rupture (kN)', 'NuB', 'NuE'), ('P2 : moment en travée (kN·m)', 'MtB', 'MtE'), ('P2 : moment sur l’appui B (kN·m)', 'MBB', 'MBE'), ('P2 : effort tranchant (kN)', 'VB', 'VBE'), ('P2 : acier sur l’appui (cm²)', 'AnaB', 'AnaE'), ('Semelle D2 : côté (m)', 'AsB', 'AsE'), ('Semelle D2 : nombre de HA12', 'nhaB', 'nhaE')): s.deux(lab, '='+b_, '='+e_, f'=C{s.r}/B{s.r}-1'); s.ws.cell(s.r-1, 4).number_format = '+0%;-0%;0%'
for w in wb: w.freeze_panes = 'A4'
def controle():
    """recalcule avec LibreOffice, compare à resultats_*.json, liste les erreurs"""
    t = tempfile.mkdtemp(); subprocess.run(['soffice', '--headless', '--convert-to', 'xlsx', '--outdir', t, OUT], check=True, capture_output=True); v = load_workbook(f'{t}/{os.path.basename(OUT)}', data_only=True); ko = 0
    for f, ref, lab, a in CTRL:
        x = v[f][ref].value
        if not isinstance(x, (int, float)) or abs(x-a) > max(.006*abs(a), .006): ko += 1; print('ÉCART', f, ref, lab, x, a)
    for w in v:
        for row in w.iter_rows():
            for c in row:
                if isinstance(c.value, str) and (c.value.startswith('#') or c.value.startswith('Err') or c.value == 'NON'): print('À VOIR', w.title, c.coordinate, c.value, w.cell(c.row, 1).value)
    print(len(CTRL), 'valeurs comparées,', ko, 'écarts'); return t
if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT), exist_ok=True); wb.save(OUT); t = controle()
    import shutil; shutil.copy(f'{t}/{os.path.basename(OUT)}', OUT)   # version recalculée : les valeurs s'affichent aussi dans un aperçu
