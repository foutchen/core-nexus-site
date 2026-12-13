#!/usr/bin/env python3
"""Dossier « Dimensionner un échangeur de chaleur » (pôle 02, thème Procédés).
Écrit public/procedes/echangeurs-de-chaleur/index.html (français) et public/en/procedes/echangeurs-de-chaleur/index.html (anglais).
Les chiffres de l'exemple viennent du script de calcul placé à côté de la page
(public/procedes/echangeurs-de-chaleur/calcul_echangeurs_E101_E102.py), le même que celui qu'on télécharge,
et ils sont identiques à ceux du classeur Excel (echangeur-tubes-calandre-kern.xlsx).
Lancer depuis la racine du dépôt :  python3 outils/article_echangeurs.py  puis  python3 outils/en.py  et  python3 outils/menu.py (en dernier)."""
import os, sys, math, html
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); os.chdir(ROOT)
DIR = 'public/procedes/echangeurs-de-chaleur'
sys.path.insert(0, DIR)
from calcul_echangeurs_E101_E102 import CAS, calcul
R = {k: calcul(v) for k, v in CAS.items()}
r1, r2 = R['E-101'], R['E-102']; d1, d2 = CAS['E-101'], CAS['E-102']
BASE = "https://core-nexus-tkzi.onrender.com"
WA = "https://chat.whatsapp.com/H6y0mu3HgSd5MqufIbWA4s"
E = lambda s: html.escape(s, quote=True)

def build(lang):
    fr = lang == 'fr'
    T = lambda a, b: a if fr else b
    def n(x, nd=0):
        s = f"{x:,.{nd}f}"
        if fr:
            s = s.replace(',', '\u202f').replace('.', ',')   # espace fine insécable pour les milliers
        return s

    # ------------------------------------------------------------------ croquis
    hero_svg = f'''<svg viewBox="0 0 640 360" role="img" aria-label="{E(T("Échangeur tubes-calandre de type AES en coupe : boîte de distribution, plaque tubulaire, faisceau de tubes, chicanes, calandre et tête flottante. Le brut circule dans les tubes, le gazole autour des tubes, en zigzag entre les chicanes.", "AES shell-and-tube exchanger in section: channel, tubesheet, tube bundle, baffles, shell and floating head. Crude flows inside the tubes, gas oil around them, zigzagging between the baffles."))}">
<defs><marker id="ha" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="arrow"/></marker>
<marker id="hc" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="var(--c)"/></marker></defs>
<rect x="150" y="110" width="360" height="150" rx="10" class="shell"/>
<path class="dr" d="M70 120h80v130H70a14 14 0 0 1-14-14V134a14 14 0 0 1 14-14z"/>
<path class="dr" d="M70 185h80"/>
<rect x="146" y="104" width="10" height="162" class="ts"/>
<rect x="504" y="112" width="10" height="146" class="ts"/>
<path class="dr" d="M514 118h44a26 26 0 0 1 26 26v82a26 26 0 0 1-26 26h-44"/>
<g class="tubes">{"".join(f'<path d="M156 {y}H504"/>' for y in range(126, 252, 14))}</g>
<g class="baf">{"".join(f'<path d="M{x} {"110V222" if i % 2 == 0 else "148V260"}"/>' for i, x in enumerate(range(200, 500, 60)))}</g>
<path class="flowh" d="M190 94V150Q230 250 260 160Q290 90 320 160Q350 250 380 160Q410 90 440 160Q470 250 478 250V280"/>
<path class="dr" d="M180 110V86M470 260V284" marker-end="url(#ha)"/>
<path class="dr" d="M98 120V82M98 250V288"/>
<text x="100" y="74" class="handc" text-anchor="middle">{T("brut sortie", "crude out")}</text>
<text x="100" y="306" class="handc" text-anchor="middle">{T("brut entrée", "crude in")}</text>
<text x="180" y="76" class="handm" text-anchor="middle">{T("gazole", "gas oil")}</text>
<text x="472" y="304" class="handm" text-anchor="middle">{T("gazole", "gas oil")}</text>
<text x="104" y="160" class="lblb" text-anchor="middle">A</text><text x="330" y="96" class="lblb">E</text><text x="560" y="190" class="lblb">S</text>
<text x="20" y="342" class="lbl">{T("boîte de distribution", "channel")}</text>
<text x="200" y="342" class="lbl">{T("plaque tubulaire", "tubesheet")}</text>
<text x="330" y="342" class="lbl">{T("calandre et chicanes", "shell and baffles")}</text>
<text x="500" y="342" class="lbl">{T("tête flottante", "floating head")}</text>
</svg>'''

    fam = {
     'tc': '<svg viewBox="0 0 220 120" aria-hidden="true"><rect x="40" y="34" width="140" height="52" rx="8" class="shell"/><g class="tubes">' + ''.join(f'<path d="M44 {y}H176"/>' for y in (46, 56, 64, 74)) + '</g><path class="dr" d="M40 34h-18v52h18M180 34h18v52h-18"/><path class="flowh" d="M70 22V40Q90 80 110 44Q130 10 150 80V100"/></svg>',
     'pl': '<svg viewBox="0 0 220 120" aria-hidden="true">' + ''.join(f'<rect x="{x}" y="22" width="8" height="78" rx="2" class="{"plh" if i % 2 else "plc"}"/>' for i, x in enumerate(range(58, 166, 12))) + '<path class="dr" d="M46 16h128M46 106h128M46 16v90M174 16v90"/><circle cx="64" cy="32" r="0" /></svg>',
     'ac': '<svg viewBox="0 0 220 120" aria-hidden="true"><rect x="30" y="30" width="160" height="26" rx="4" class="shell"/><g class="tubes">' + ''.join(f'<path d="M34 {y}H186"/>' for y in (37, 43, 49)) + '</g><path class="dr" d="M110 60V84M80 98h60"/><ellipse cx="110" cy="92" rx="38" ry="6" class="dr"/><path class="flowa" d="M70 112V66M110 112V66M150 112V66"/><path class="dr" d="M40 56V108M180 56V108"/></svg>',
     'dt': '<svg viewBox="0 0 220 120" aria-hidden="true"><rect x="30" y="40" width="160" height="40" rx="20" class="shell"/><path class="dr" d="M20 60H200"/><rect x="30" y="54" width="160" height="12" rx="6" class="tube1"/><path class="flowh" d="M44 46H176"/><path class="flowt2" d="M176 60H44"/></svg>',
    }

    # PFD redessiné
    pfd = f'''<svg viewBox="0 0 980 360" role="img" aria-label="{E(T("Schéma de procédé de l'unité type : bac de brut T-101, pompes P-101 A/B, échangeurs E-101 (chauffé par le gazole) et E-102 (chauffé par le résidu), injection d'eau de lavage, vanne de mélange, dessaleur D-101, puis vers le four.", "Process flow diagram of the typical unit: crude tank T-101, pumps P-101 A/B, exchangers E-101 (heated by gas oil) and E-102 (heated by residue), wash water injection, mixing valve, desalter D-101, then to the furnace."))}">
<defs><marker id="pa" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="arrow"/></marker></defs>
<path class="dr" d="M30 130h110v120H30z"/><path class="thin" d="M34 160h102"/><path class="dr" d="M36 152h98"/>
<text x="85" y="210" class="lblb" text-anchor="middle">T-101</text><text x="85" y="228" class="lbl" text-anchor="middle">{T("bac à toit flottant", "floating-roof tank")}</text>
<text x="85" y="120" class="handc" text-anchor="middle">40 °C</text>
<path class="line" d="M140 240H190" marker-end="url(#pa)"/>
<circle cx="214" cy="240" r="22" class="sym"/><path class="dr" d="M214 218L236 240L214 262"/>
<circle cx="214" cy="300" r="16" class="sym" style="opacity:.55"/>
<text x="214" y="206" class="lblb" text-anchor="middle">P-101 A/B</text>
<text x="214" y="336" class="lbl" text-anchor="middle">66 m³/h · 15 barg</text>
<path class="line" d="M236 240H270V150H312" marker-end="url(#pa)"/>
<g transform="translate(312 120)"><circle cx="40" cy="30" r="30" class="hx"/><path class="dr" d="M14 30h14l8-14l8 28l8-14h10"/></g>
<text x="352" y="204" class="lblb" text-anchor="middle">E-101</text>
<text x="352" y="40" class="handm" text-anchor="middle">{T("gazole", "gas oil")} {n(d1['th1'])} °C</text><path class="lineh" d="M352 50V112" marker-end="url(#pa)"/><path class="lineh" d="M370 175L396 228"/><text x="400" y="246" class="handm">{n(d1['th2'])} °C</text>
<path class="line" d="M392 150H452" marker-end="url(#pa)"/><text x="422" y="140" class="handc" text-anchor="middle">90 °C</text>
<g transform="translate(452 120)"><circle cx="40" cy="30" r="30" class="hx"/><path class="dr" d="M14 30h14l8-14l8 28l8-14h10"/></g>
<text x="492" y="204" class="lblb" text-anchor="middle">E-102</text>
<text x="492" y="40" class="handm" text-anchor="middle">{T("résidu", "residue")} {n(d2['th1'])} °C</text><path class="lineh" d="M492 50V112" marker-end="url(#pa)"/><path class="lineh" d="M510 175L536 228"/><text x="540" y="246" class="handm">{n(d2['th2'])} °C</text>
<path class="line" d="M532 150H600" marker-end="url(#pa)"/><text x="566" y="140" class="handc" text-anchor="middle">130 °C</text>
<path class="line" d="M612 74V140" marker-end="url(#pa)"/><text x="612" y="64" class="lbl" text-anchor="middle">{T("eau de lavage", "wash water")}</text>
<path class="dr" d="M640 140l20 10l-20 10zM680 140l-20 10l20 10z"/><text x="660" y="184" class="lbl" text-anchor="middle">{T("vanne de mélange", "mixing valve")}</text>
<path class="line" d="M680 150H720" marker-end="url(#pa)"/>
<rect x="722" y="118" width="190" height="64" rx="32" class="sym"/><path class="thin" d="M760 130v40M800 130v40M840 130v40M880 130v40"/>
<text x="817" y="104" class="lblb" text-anchor="middle">D-101</text><text x="817" y="206" class="lbl" text-anchor="middle">{T("dessaleur · 130 °C · 10 barg", "desalter · 130 °C · 10 barg")}</text>
<path class="line" d="M912 140H960" marker-end="url(#pa)"/><text x="936" y="128" class="lbl" text-anchor="middle">{T("four", "furnace")}</text>
<path class="line" d="M817 182V250" marker-end="url(#pa)"/><text x="817" y="270" class="lbl" text-anchor="middle">{T("saumure", "brine")}</text>
<text x="352" y="222" class="lbl" text-anchor="middle">14 → 13 barg</text><text x="492" y="222" class="lbl" text-anchor="middle">13 → 12 barg</text>
</svg>'''

    # profil de température E-101 (calcul réel le long de la surface, approximation à contre-courant pour l'image)
    th1, th2, tc1, tc2 = d1['th1'], d1['th2'], d1['tc1'], d1['tc2']
    def X(z): return 60 + 520 * z
    def Y(t): return 300 - (t - 20) * 1.2
    pts_h, pts_c = [], []
    a = (th1 - tc2); b = (th2 - tc1)
    for i in range(0, 21):
        z = i / 20
        dT = a * (b / a) ** z                     # écart exponentiel à contre-courant
        # température chaude linéaire en Q, approximée ici par la répartition de l'écart
        q = (a - dT) / (a - b) if a != b else z   # fraction de puissance
        th = th1 - q * (th1 - th2); tc = th - dT
        pts_h.append(f"{X(z):.1f},{Y(th):.1f}"); pts_c.append(f"{X(z):.1f},{Y(tc):.1f}")
    prof = f'''<svg viewBox="0 0 640 360" role="img" aria-label="{E(T(f"Profil de température de E-101 à contre-courant : le gazole entre à {n(th1)} °C et sort à {n(th2)} °C ; le brut entre à {n(tc1)} °C et sort à {n(tc2)} °C. L'écart vaut {n(a)} K au bout chaud et {n(b)} K au bout froid.", f"E-101 counter-current temperature profile: gas oil enters at {n(th1)} °C and leaves at {n(th2)} °C; crude enters at {n(tc1)} °C and leaves at {n(tc2)} °C. The difference is {n(a)} K at the hot end and {n(b)} K at the cold end."))}">
<defs><marker id="pb" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="arrow"/></marker></defs>
<path class="dr" d="M60 310V40" marker-end="url(#pb)"/><path class="dr" d="M60 310H600" marker-end="url(#pb)"/>
<text x="68" y="44" class="lbl">°C</text><text x="600" y="336" class="lbl" text-anchor="end">{T("longueur de l'échangeur", "exchanger length")}</text>
<polyline pathLength="1" class="hot d" points="{' '.join(pts_h)}"/><polyline pathLength="1" class="cold d" points="{' '.join(pts_c)}"/>
<path class="thin" d="M{X(0)} {Y(th1)}V{Y(tc2)}M{X(1)} {Y(th2)}V{Y(tc1)}"/>
<text x="{X(0)+14}" y="{Y(th1)+30}" class="handm">{T("gazole", "gas oil")} {n(th1)} °C</text>
<text x="{X(1)-8}" y="{Y(th2)-10}" class="handm" text-anchor="end">{n(th2)} °C</text>
<text x="{X(0)+14}" y="{Y(tc2)+34}" class="handc">{T("brut", "crude")} {n(tc2)} °C</text>
<text x="{X(1)-8}" y="{Y(tc1)+22}" class="handc" text-anchor="end">{n(tc1)} °C</text>
<text x="{X(0)+14}" y="{(Y(th1)+Y(tc2))/2+6}" class="lblb">ΔT1 = {n(a)} K</text>
<text x="{X(1)-14}" y="{(Y(th2)+Y(tc1))/2+6}" class="lblb" text-anchor="end">ΔT2 = {n(b)} K</text>
</svg>'''

    resist = f'''<svg viewBox="0 0 640 260" role="img" aria-label="{E(T("Les cinq résistances au passage de la chaleur, en série : film côté calandre, encrassement extérieur, paroi du tube, encrassement intérieur, film côté tubes.", "The five resistances to heat flow, in series: shell-side film, outside fouling, tube wall, inside fouling, tube-side film."))}">
<rect x="40" y="40" width="110" height="140" class="zh"/><rect x="150" y="40" width="40" height="140" class="zf"/><rect x="190" y="40" width="40" height="140" class="zw"/><rect x="230" y="40" width="40" height="140" class="zf"/><rect x="270" y="40" width="110" height="140" class="zc"/>
<text x="95" y="30" class="lblb" text-anchor="middle">{T("gazole", "gas oil")}</text><text x="325" y="30" class="lblb" text-anchor="middle">{T("brut", "crude")}</text>
<path class="hot" d="M48 70C100 70 130 76 150 84L190 96L230 120L270 132C300 140 340 146 372 146"/>
<g class="lbl"><text x="95" y="206" text-anchor="middle">1/ho</text><text x="170" y="206" text-anchor="middle">Rfo</text><text x="210" y="206" text-anchor="middle">Rw</text><text x="250" y="206" text-anchor="middle">Rfi</text><text x="325" y="206" text-anchor="middle">1/hi</text></g>
<text x="400" y="84" class="lblb">1/U = 1/ho + Rfo + Rw</text><text x="400" y="108" class="lblb">+ (do/di)·Rfi + (do/di)/hi</text>
<text x="400" y="150" class="lbl">{T("comme des résistances électriques", "like electrical resistors")}</text><text x="400" y="168" class="lbl">{T("en série : la plus grande commande", "in series: the largest one governs")}</text>
<text x="40" y="236" class="lbl">{T("film · encrassement · paroi · encrassement · film", "film · fouling · wall · fouling · film")}</text>
</svg>'''

    pitch = f'''<svg viewBox="0 0 640 250" role="img" aria-label="{E(T("Pas triangulaire et pas carré : diamètre extérieur des tubes do et pas pt, égal à 1,25 fois do.", "Triangular and square pitch: tube outside diameter do and pitch pt, equal to 1.25 times do."))}">
<g>{"".join(f'<circle cx="{80+i*60+(30 if j%2 else 0)}" cy="{60+j*52}" r="24" class="tubec"/>' for j in range(3) for i in range(3))}</g>
<path class="dim" d="M80 120h60"/><text x="110" y="148" class="lblb" text-anchor="middle">pt</text>
<text x="140" y="232" class="lblb" text-anchor="middle">{T("triangulaire (30°)", "triangular (30°)")}</text>
<g>{"".join(f'<circle cx="{400+i*60}" cy="{60+j*60}" r="24" class="tubec"/>' for j in range(3) for i in range(3))}</g>
<path class="dim" d="M400 150h60"/><text x="430" y="144" class="lblb" text-anchor="middle">pt</text>
<path class="dim" d="M376 60h48"/><text x="400" y="54" class="lbl" text-anchor="middle">do</text>
<text x="460" y="232" class="lblb" text-anchor="middle">{T("carré (90°) : se nettoie entre les rangées", "square (90°): cleanable between rows")}</text>
</svg>'''

    # ------------------------------------------------------------------ texte
    def step(no, titre, defs, formule, appli, vig=''):
        return (f'<li class="st" id="etape-{no}"><div class="sth"><b>{no}</b><h3>{titre}</h3></div>'
                f'<div class="stb"><div class="def"><span>{T("Définitions et mots-clés", "Definitions and keywords")}</span>{defs}</div>'
                f'<div class="fx"><span>{T("Formules", "Formulas")}</span>{formule}</div>'
                f'<div class="app"><span>{T("Application à E-101", "Applied to E-101")}</span>{appli}</div>'
                + (f'<p class="vig"><b>{T("Point de vigilance", "Watch out")} :</b> {vig}</p>' if vig else '') + '</div></li>')

    U0 = 300
    A0 = r1['Q'] / (U0 * r1['F'] * r1['DTLM'])
    k1n1 = {'triangulaire': (0.175, 2.285)}
    steps = [
     step(1, T("Rassembler les données et choisir qui passe où", "Gather the data and decide which fluid goes where"),
      T("<p><b>Fiche de données de procédé</b> (process datasheet) : débits, températures d'entrée et de sortie, pressions, propriétés des fluides, pertes de charge admises. <b>Côté tubes / côté calandre</b> : on met dans les tubes le fluide qui encrasse, qui est corrosif ou à la plus haute pression.</p>",
        "<p><b>Process datasheet</b>: flow rates, inlet and outlet temperatures, pressures, fluid properties, allowable pressure drops. <b>Tube side / shell side</b>: the fluid that fouls, corrodes or has the higher pressure goes in the tubes.</p>"),
      T("<p>Aucune : c'est l'étape des données.</p>", "<p>None: this is the data step.</p>"),
      T(f"<p>Brut côté tubes : {n(d1['mc']*3.6,1)} t/h, {n(d1['tc1'])} → {n(d1['tc2'])} °C, perte de charge admise 1 bar (14 → 13 barg). Il encrasse, et l'intérieur des tubes se nettoie plus facilement que l'extérieur. Gazole côté calandre : {n(d1['th1'])} → {n(d1['th2'])} °C (hypothèse).</p>",
        f"<p>Crude on the tube side: {n(d1['mc']*3.6,1)} t/h, {n(d1['tc1'])} → {n(d1['tc2'])} °C, allowable pressure drop 1 bar (14 → 13 barg). It fouls, and the inside of tubes is easier to clean than the outside. Gas oil on the shell side: {n(d1['th1'])} → {n(d1['th2'])} °C (assumption).</p>"),
      T("les propriétés (cp, μ, k, ρ) se prennent à la température moyenne de chaque fluide ; dans un projet, elles sortent du simulateur de procédé et de l'analyse du brut.",
        "properties (cp, μ, k, ρ) are taken at each fluid's mean temperature; on a project they come from the process simulator and the crude assay.")),
     step(2, T("Faire le bilan thermique", "Do the heat balance"),
      T("<p><b>Puissance thermique Q</b> (W) : chaleur transmise par seconde. <b>Chaleur massique cp</b> (J/kg.K) : énergie pour chauffer 1 kg de 1 K. Ce que le brut gagne, le gazole le perd (pertes vers l'extérieur négligées).</p>",
        "<p><b>Heat duty Q</b> (W): heat transferred per second. <b>Specific heat cp</b> (J/kg.K): energy to heat 1 kg by 1 K. What the crude gains, the gas oil loses (heat losses neglected).</p>"),
      "<p class='eq'>Q = ṁc · cpc · (tc2 − tc1)</p><p class='eq'>ṁh = Q / (cph · (th1 − th2))</p>",
      T(f"<p>Q = {n(d1['mc'],3)} × {n(d1['cpc'])} × ({n(d1['tc2'])} − {n(d1['tc1'])}) = <b>{n(r1['Q']/1e3)} kW</b>. Débit de gazole nécessaire : {n(r1['Q'])} / ({n(d1['cph'])} × {n(d1['th1']-d1['th2'])}) = {n(r1['mh'],2)} kg/s, soit <b>{n(r1['mh']*3.6,1)} t/h</b>.</p>",
        f"<p>Q = {n(d1['mc'],3)} × {n(d1['cpc'])} × ({n(d1['tc2'])} − {n(d1['tc1'])}) = <b>{n(r1['Q']/1e3)} kW</b>. Gas oil flow needed: {n(r1['Q'])} / ({n(d1['cph'])} × {n(d1['th1']-d1['th2'])}) = {n(r1['mh'],2)} kg/s, i.e. <b>{n(r1['mh']*3.6,1)} t/h</b>.</p>")),
     step(3, T("Calculer l'écart moyen de température (DTLM) et le facteur F", "Compute the log mean temperature difference (LMTD) and the F factor"),
      T("<p><b>DTLM</b> : moyenne « logarithmique » des écarts de température aux deux bouts, à contre-courant pur. <b>Facteur F</b> (≤ 1) : correction quand l'écoulement n'est pas à contre-courant pur (ici 1 passe calandre, plusieurs passes tubes). <b>R</b> et <b>P</b> : deux rapports de températures qui donnent F.</p>",
        "<p><b>LMTD</b>: the logarithmic mean of the temperature differences at both ends, in pure counter-current. <b>F factor</b> (≤ 1): correction when the flow is not pure counter-current (here 1 shell pass, several tube passes). <b>R</b> and <b>P</b>: two temperature ratios that give F.</p>"),
      "<p class='eq'>DTLM = (ΔT1 − ΔT2) / ln(ΔT1 / ΔT2)</p><p class='eq'>R = (th1 − th2)/(tc2 − tc1) ; P = (tc2 − tc1)/(th1 − tc1)</p><p class='eq'>F = [√(R²+1)/(R−1)] · ln[(1−P)/(1−PR)] / ln[(2−P(R+1−√(R²+1)))/(2−P(R+1+√(R²+1)))]</p>",
      T(f"<p>ΔT1 = {n(th1)} − {n(tc2)} = {n(a)} K ; ΔT2 = {n(th2)} − {n(tc1)} = {n(b)} K ; DTLM = <b>{n(r1['DTLM'],1)} K</b>. R = {n(r1['R'],2)}, P = {n(r1['P'],3)}, d'où <b>F = {n(r1['F'],3)}</b>.</p>",
        f"<p>ΔT1 = {n(th1)} − {n(tc2)} = {n(a)} K; ΔT2 = {n(th2)} − {n(tc1)} = {n(b)} K; LMTD = <b>{n(r1['DTLM'],1)} K</b>. R = {n(r1['R'],2)}, P = {n(r1['P'],3)}, hence <b>F = {n(r1['F'],3)}</b>.</p>"),
      T("si F descend sous 0,8 environ, l'appareil travaille mal : on passe à deux calandres en série.", "if F drops below about 0.8 the unit performs poorly: use two shells in series.")),
     step(4, T("Estimer U et une première surface", "Estimate U and a first area"),
      T("<p><b>Coefficient global U</b> (W/m².K) : la facilité avec laquelle la chaleur traverse tout l'ensemble (deux films de fluide, deux couches d'encrassement, la paroi). Au départ, on le prend dans des tables d'expérience, puis on le calcule (étapes 6 à 8).</p>",
        "<p><b>Overall coefficient U</b> (W/m².K): how easily heat crosses the whole stack (two fluid films, two fouling layers, the wall). At first it is taken from experience tables, then calculated (steps 6 to 8).</p>"),
      "<p class='eq'>A = Q / (U · F · DTLM)</p>",
      T(f"<p>Avec U ≈ {U0} W/m².K (liquide hydrocarbure des deux côtés, valeur d'expérience prise comme point de départ) : A ≈ {n(r1['Q'])} / ({U0} × {n(r1['F'],3)} × {n(r1['DTLM'],1)}) ≈ <b>{n(A0)} m²</b>.</p>",
        f"<p>With U ≈ {U0} W/m².K (hydrocarbon liquid on both sides, an experience value used as a starting point): A ≈ {n(r1['Q'])} / ({U0} × {n(r1['F'],3)} × {n(r1['DTLM'],1)}) ≈ <b>{n(A0)} m²</b>.</p>")),
     step(5, T("Choisir la géométrie", "Choose the geometry"),
      T("<p><b>Faisceau</b> : l'ensemble des tubes. <b>Passe</b> : un trajet du fluide d'un bout à l'autre de l'appareil. <b>Pas (pt)</b> : distance entre axes de deux tubes voisins. <b>Chicanes</b> : plaques qui obligent le fluide de la calandre à traverser le faisceau en zigzag ; leur <b>espacement B</b> règle la vitesse côté calandre. <b>Calandre</b> : l'enveloppe ; son diamètre Ds suit le diamètre du faisceau Db plus un jeu.</p>",
        "<p><b>Bundle</b>: the set of tubes. <b>Pass</b>: one trip of the fluid from one end of the unit to the other. <b>Pitch (pt)</b>: centre-to-centre distance between two neighbouring tubes. <b>Baffles</b>: plates forcing the shell-side fluid to cross the bundle in a zigzag; their <b>spacing B</b> sets the shell-side velocity. <b>Shell</b>: the outer casing; its diameter Ds follows the bundle diameter Db plus a clearance.</p>"),
      "<p class='eq'>Nt = A / (π · do · L)</p><p class='eq'>Db = do · (Nt / K1)^(1/n1)</p>",
      T(f"<p>Tubes 25,4 × 2,11 mm (1 pouce, 14 BWG), acier au carbone, longueur 6,096 m (20 pieds), pas triangulaire 31,75 mm (1,25 do). Pour {n(A0)} m² plus une marge : <b>{d1['Nt']} tubes</b> en <b>{d1['Np']} passes</b> (environ 34 tubes par passe pour garder une bonne vitesse). Faisceau : K1 = 0,175 et n1 = 2,285 → Db = {n(r1['Db']*1e3)} mm ; avec un jeu d'environ 60 mm pour une tête flottante, <b>Ds = {n(d1['Ds']*1e3)} mm</b>. Chicanes tous les <b>{n(d1['B']*1e3)} mm</b> (0,3 Ds), soit {r1['Nb']} chicanes.</p>",
        f"<p>Tubes 25.4 × 2.11 mm (1 inch, 14 BWG), carbon steel, 6.096 m long (20 ft), triangular pitch 31.75 mm (1.25 do). For {n(A0)} m² plus a margin: <b>{d1['Nt']} tubes</b> in <b>{d1['Np']} passes</b> (about 34 tubes per pass to keep a good velocity). Bundle: K1 = 0.175 and n1 = 2.285 → Db = {n(r1['Db']*1e3)} mm; with about 60 mm clearance for a floating head, <b>Ds = {n(d1['Ds']*1e3)} mm</b>. Baffles every <b>{n(d1['B']*1e3)} mm</b> (0.3 Ds), i.e. {r1['Nb']} baffles.</p>"),
      T("les longueurs de tubes normalisées (6,096 m ; 4,877 m…) et les diamètres de calandre du fabricant évitent des appareils sur mesure, plus chers.", "standard tube lengths (6.096 m, 4.877 m…) and the fabricator's shell sizes avoid costly one-off designs.")),
     step(6, T("Calculer le coefficient d'échange côté tubes (hi)", "Compute the tube-side coefficient (hi)"),
      T("<p><b>Coefficient de film h</b> (W/m².K) : facilité d'échange entre un fluide et la paroi. <b>Reynolds Re</b> : régime d'écoulement (turbulent au-delà d'environ 10 000 en tube). <b>Prandtl Pr</b> : propriété du fluide (comment il transporte la chaleur par rapport à la quantité de mouvement). <b>Nusselt Nu</b> : h sans dimension. La <b>corrélation de Dittus-Boelter</b> relie Nu à Re et Pr.</p>",
        "<p><b>Film coefficient h</b> (W/m².K): how easily heat passes between a fluid and the wall. <b>Reynolds number Re</b>: flow regime (turbulent above about 10,000 in a tube). <b>Prandtl number Pr</b>: a fluid property (heat transport versus momentum transport). <b>Nusselt number Nu</b>: dimensionless h. The <b>Dittus-Boelter correlation</b> links Nu to Re and Pr.</p>"),
      "<p class='eq'>v = ṁ / (ρ · (Nt/Np) · π di²/4)</p><p class='eq'>Re = ρ v di / μ ; Pr = cp μ / k</p><p class='eq'>Nu = 0,023 Re^0,8 Pr^0,4 ; hi = Nu · k / di</p>".replace(',', ',' if fr else '.').replace('0,023', '0,023' if fr else '0.023').replace('0,8', '0,8' if fr else '0.8').replace('0,4', '0,4' if fr else '0.4'),
      T(f"<p>di = {n(r1['di']*1e3,2)} mm ; v = <b>{n(r1['v'],2)} m/s</b> ; Re = {n(r1['Re_t'])} ; Pr = {n(r1['Pr_t'],1)} ; <b>hi = {n(r1['hi'])} W/m².K</b>. Contrôle avec la corrélation de Gnielinski, plus précise dans cette zone : {n(r1['hi_gnielinski'])} W/m².K, soit {n(abs(r1['hi']/r1['hi_gnielinski']-1)*100)} % d'écart.</p>",
        f"<p>di = {n(r1['di']*1e3,2)} mm; v = <b>{n(r1['v'],2)} m/s</b>; Re = {n(r1['Re_t'])}; Pr = {n(r1['Pr_t'],1)}; <b>hi = {n(r1['hi'])} W/m².K</b>. Check with the Gnielinski correlation, more accurate in this range: {n(r1['hi_gnielinski'])} W/m².K, a {n(abs(r1['hi']/r1['hi_gnielinski']-1)*100)} % difference.</p>"),
      T("Dittus-Boelter vaut pour un écoulement turbulent établi (Re au-dessus d'environ 10 000, Pr entre 0,6 et 160) et des écarts de température modérés entre fluide et paroi. Ici Re est juste au-dessus de la limite : d'où le contrôle par Gnielinski. Une vitesse de brut d'au moins 1,5 m/s limite aussi l'encrassement.",
        "Dittus-Boelter applies to fully developed turbulent flow (Re above about 10,000, Pr between 0.6 and 160) with moderate fluid-to-wall temperature differences. Here Re is just above the limit, hence the Gnielinski check. A crude velocity of at least 1.5 m/s also limits fouling.")),
     step(7, T("Calculer le coefficient côté calandre (ho) par la méthode de Kern", "Compute the shell-side coefficient (ho) with Kern's method"),
      T("<p><b>Section de passage As</b> : surface offerte au fluide entre deux chicanes, au milieu de la calandre. <b>Débit surfacique Gs</b> (kg/m².s). <b>Diamètre équivalent De</b> : diamètre d'un tube fictif qui aurait le même rapport surface de passage / périmètre mouillé. <b>Correction de viscosité</b> (μ/μw)^0,14 : le fluide est plus visqueux près de la paroi froide.</p>",
        "<p><b>Flow area As</b>: area offered to the fluid between two baffles, at the shell centreline. <b>Mass flux Gs</b> (kg/m².s). <b>Equivalent diameter De</b>: diameter of a notional tube with the same flow-area to wetted-perimeter ratio. <b>Viscosity correction</b> (μ/μw)^0.14: the fluid is more viscous near the cold wall.</p>"),
      T("<p class='eq'>As = (pt − do) · Ds · B / pt ; Gs = ṁh / As</p><p class='eq'>De = 3,464 pt²/(π do) − do (pas triangulaire)</p><p class='eq'>Re = Gs De / μ ; ho = 0,36 (k/De) Re^0,55 Pr^1/3 (μ/μw)^0,14</p>",
        "<p class='eq'>As = (pt − do) · Ds · B / pt; Gs = ṁh / As</p><p class='eq'>De = 3.464 pt²/(π do) − do (triangular pitch)</p><p class='eq'>Re = Gs De / μ; ho = 0.36 (k/De) Re^0.55 Pr^1/3 (μ/μw)^0.14</p>"),
      T(f"<p>As = {n(r1['As'],4)} m² ; Gs = {n(r1['Gs'])} kg/m².s ; vitesse {n(r1['us'],2)} m/s ; De = {n(r1['De']*1e3,1)} mm ; Re = {n(r1['Re_s'])} ; Pr = {n(d1['cph']*d1['muh']/d1['kh'],1)} ; (μ/μw)^0,14 = {n(r1['phi'],3)} ; <b>ho = {n(r1['ho'])} W/m².K</b>.</p>",
        f"<p>As = {n(r1['As'],4)} m²; Gs = {n(r1['Gs'])} kg/m².s; velocity {n(r1['us'],2)} m/s; De = {n(r1['De']*1e3,1)} mm; Re = {n(r1['Re_s'])}; Pr = {n(d1['cph']*d1['muh']/d1['kh'],1)}; (μ/μw)^0.14 = {n(r1['phi'],3)}; <b>ho = {n(r1['ho'])} W/m².K</b>.</p>"),
      T("la méthode de Kern (1950) vaut pour Re entre 2 000 et 1 000 000 environ et des chicanes coupées à 25 %. Elle ignore les fuites entre chicanes et calandre et le contournement du faisceau : elle reste une méthode de pré-dimensionnement. La méthode de Bell-Delaware et les logiciels (HTRI, Aspen EDR) en tiennent compte.",
        "Kern's method (1950) applies for Re between about 2,000 and 1,000,000 and 25 % cut baffles. It ignores baffle-to-shell leakage and bundle bypass: it remains a pre-sizing method. The Bell-Delaware method and software (HTRI, Aspen EDR) account for them.")),
     step(8, T("Calculer le coefficient global U, encrassement compris", "Compute the overall coefficient U, fouling included"),
      T("<p><b>Encrassement</b> : dépôts (sels, coke, boues, rouille) qui s'accumulent sur les tubes et freinent la chaleur. On l'introduit par une <b>résistance d'encrassement Rf</b> (m².K/W) de chaque côté. <b>U propre</b> : sans dépôt ; <b>U de calcul</b> : avec dépôts, c'est celui qui sert à choisir la surface.</p>",
        "<p><b>Fouling</b>: deposits (salts, coke, sludge, rust) building up on the tubes and slowing heat transfer. It is accounted for by a <b>fouling resistance Rf</b> (m².K/W) on each side. <b>Clean U</b>: without deposits; <b>design U</b>: with deposits, the one used to choose the area.</p>"),
      "<p class='eq'>1/U = 1/ho + Rfo + do·ln(do/di)/(2 kw) + (do/di)·Rfi + (do/di)·(1/hi)</p>",
      T(f"<p>Rfo (gazole) = {n(d1['Rfo'],4)} ; Rfi (brut) = {n(d1['Rfi'],4)} m².K/W (hypothèses) ; paroi : {n(r1['Rw']*1e6,1)} × 10⁻⁶ m².K/W. U propre = {n(r1['U_propre'])} W/m².K ; <b>U de calcul = {n(r1['U'])} W/m².K</b>. Le point de départ de l'étape 4 ({U0}) était bon.</p>",
        f"<p>Rfo (gas oil) = {n(d1['Rfo'],4)}; Rfi (crude) = {n(d1['Rfi'],4)} m².K/W (assumptions); wall: {n(r1['Rw']*1e6,1)} × 10⁻⁶ m².K/W. Clean U = {n(r1['U_propre'])} W/m².K; <b>design U = {n(r1['U'])} W/m².K</b>. The step 4 starting value ({U0}) was right.</p>"),
      T("l'encrassement coûte ici un quart de U. Le surestimer « par sécurité » donne un appareil trop grand, où la vitesse baisse… et l'encrassement augmente.",
        "fouling costs a quarter of U here. Overstating it “to be safe” gives an oversized unit where velocity drops… and fouling increases.")),
     step(9, T("Comparer surface nécessaire et surface installée", "Compare required and installed area"),
      T("<p><b>Surface nécessaire</b> : ce que demande le calcul. <b>Surface installée</b> : celle des tubes choisis. <b>Marge</b> (ou sur-surface) : l'excédent, en pourcentage, qui couvre les incertitudes.</p>",
        "<p><b>Required area</b>: what the calculation asks for. <b>Installed area</b>: that of the chosen tubes. <b>Margin</b> (or excess area): the surplus, in percent, that covers uncertainties.</p>"),
      "<p class='eq'>A = Q / (U · F · DTLM) ; Ainst = Nt · π · do · L</p>".replace(' ; ', '; ' if not fr else ' ; '),
      T(f"<p>A = {n(r1['A_req'],1)} m² ; Ainst = {n(r1['A_inst'],1)} m² ; <b>marge = {n(r1['marge']*100)} %</b>. On vise en général 10 à 25 % : la géométrie est retenue.</p>",
        f"<p>A = {n(r1['A_req'],1)} m²; Ainst = {n(r1['A_inst'],1)} m²; <b>margin = {n(r1['marge']*100)} %</b>. A 10 to 25 % margin is usually targeted: the geometry is kept.</p>"),
      T("si la marge est négative, on ajoute des tubes ou de la longueur ; si elle dépasse 30 %, l'appareil est trop grand. On revient alors à l'étape 5 : c'est une démarche par itérations.",
        "if the margin is negative, add tubes or length; above 30 % the unit is too big. Go back to step 5: the method is iterative.")),
     step(10, T("Vérifier les pertes de charge", "Check the pressure drops"),
      T("<p><b>Perte de charge</b> : baisse de pression due aux frottements et aux changements de direction. Côté tubes : frottement le long des tubes et retournements dans les boîtes (4 « hauteurs dynamiques » ρv²/2 par passe chez Kern). Côté calandre : traversées successives du faisceau entre les chicanes.</p>",
        "<p><b>Pressure drop</b>: loss of pressure due to friction and changes of direction. Tube side: friction along the tubes and turnarounds in the heads (4 “velocity heads” ρv²/2 per pass in Kern). Shell side: successive crossings of the bundle between baffles.</p>"),
      T("<p class='eq'>ΔPt = Np · (f · L/di + 4) · ρ v²/2 ; f = 0,014 + 1,056 Re^−0,42</p><p class='eq'>ΔPs = fs · Gs² · Ds · (Nb + 1) / (2 ρ De (μ/μw)^0,14) ; fs = 1,728 Re^−0,188</p>",
        "<p class='eq'>ΔPt = Np · (f · L/di + 4) · ρ v²/2; f = 0.014 + 1.056 Re^−0.42</p><p class='eq'>ΔPs = fs · Gs² · Ds · (Nb + 1) / (2 ρ De (μ/μw)^0.14); fs = 1.728 Re^−0.188</p>"),
      T(f"<p>Côté tubes (brut) : <b>{n(r1['dP_t']/1e5,2)} bar</b> pour 1 bar admis. Côté calandre (gazole) : <b>{n(r1['dP_s']/1e5,2)} bar</b>. Les deux sont acceptables (tubulures non comptées).</p>",
        f"<p>Tube side (crude): <b>{n(r1['dP_t']/1e5,2)} bar</b> against 1 bar allowed. Shell side (gas oil): <b>{n(r1['dP_s']/1e5,2)} bar</b>. Both acceptable (nozzles not counted).</p>"),
      T("plus de passes donnent plus de vitesse, donc un meilleur hi… mais la perte de charge croît à peu près comme le cube de la vitesse côté tubes (vitesse au carré, longueur parcourue doublée). Avec 6 passes, E-101 dépasserait 1,8 bar.",
        "more passes give more velocity, hence a better hi… but tube-side pressure drop grows roughly as the cube of velocity (velocity squared, path length doubled). With 6 passes, E-101 would exceed 1.8 bar.")),
     step(11, T("Contrôler par la méthode NTU-efficacité", "Check with the NTU-effectiveness method"),
      T("<p><b>Débit de capacité C</b> = ṁ·cp (W/K). <b>Cmin</b> : le plus petit des deux ; <b>Cr</b> = Cmin/Cmax. <b>Efficacité ε</b> : puissance échangée rapportée au maximum possible Cmin·(th1 − tc1). <b>NTU</b> (nombre d'unités de transfert) = U·A/Cmin : la « taille thermique » de l'appareil. Utile quand on connaît l'appareil et qu'on cherche les températures de sortie.</p>",
        "<p><b>Capacity rate C</b> = ṁ·cp (W/K). <b>Cmin</b>: the smaller of the two; <b>Cr</b> = Cmin/Cmax. <b>Effectiveness ε</b>: heat duty over the maximum possible Cmin·(th1 − tc1). <b>NTU</b> (number of transfer units) = U·A/Cmin: the unit's “thermal size”. Useful when the unit is known and the outlet temperatures are sought.</p>"),
      "<p class='eq'>ε = 2 / [1 + Cr + √(1+Cr²) · (1 + e^(−NTU√(1+Cr²))) / (1 − e^(−NTU√(1+Cr²)))]</p>",
      T(f"<p>Cr = {n(r1['Cr'],3)}. Avec la surface nécessaire : NTU = {n(r1['NTU_req'],3)} et ε = {n(r1['eps_req'],3)}, exactement l'efficacité du bilan ({n(r1['eps_bilan'],3)}) : les deux méthodes concordent. Avec la surface installée, encrassée : ε = {n(r1['eps_inst'],3)}, le brut sortirait à <b>{n(r1['tc2_inst'],1)} °C</b> au lieu de 90 °C. Propre, il sortirait plus chaud encore.</p>",
        f"<p>Cr = {n(r1['Cr'],3)}. With the required area: NTU = {n(r1['NTU_req'],3)} and ε = {n(r1['eps_req'],3)}, exactly the heat-balance effectiveness ({n(r1['eps_bilan'],3)}): both methods agree. With the installed area, fouled: ε = {n(r1['eps_inst'],3)}, the crude would leave at <b>{n(r1['tc2_inst'],1)} °C</b> instead of 90 °C. Clean, it would leave hotter still.</p>")),
     step(12, T("Vérifier la tenue mécanique", "Check the mechanical design"),
      T("<p><b>Pression et température de calcul</b> : valeurs de dimensionnement, au-dessus des valeurs de service. <b>Contrainte admissible S</b> : donnée par le code (ASME II-D). <b>Coefficient de soudure E</b> : selon le contrôle radiographique. <b>Surépaisseur de corrosion</b> : métal ajouté pour la durée de vie. <b>Plaque tubulaire</b> : calculée selon TEMA ou ASME VIII (partie UHX).</p>",
        "<p><b>Design pressure and temperature</b>: sizing values above the operating ones. <b>Allowable stress S</b>: from the code (ASME II-D). <b>Joint efficiency E</b>: depends on radiography. <b>Corrosion allowance</b>: metal added for service life. <b>Tubesheet</b>: designed to TEMA or ASME VIII (Part UHX).</p>"),
      T("<p class='eq'>Calandre (ASME VIII Div. 1, UG-27) : t = P·R / (S·E − 0,6·P) + surépaisseur</p><p class='eq'>Rupture de tube (API 521) : à étudier si P calcul côté basse pression &lt; 10/13 × P calcul côté haute pression</p>",
        "<p class='eq'>Shell (ASME VIII Div. 1, UG-27): t = P·R / (S·E − 0.6·P) + corrosion allowance</p><p class='eq'>Tube rupture (API 521): to be studied if low-pressure side design P &lt; 10/13 × high-pressure side design P</p>"),
      T("<p>Hypothèses : côté brut (tubes) 20 barg ; côté gazole (calandre) 10 barg. 10/13 × 20 = 15,4 barg &gt; 10 barg : une rupture de tube mettrait la calandre en surpression. Deux solutions : une soupape côté calandre dimensionnée pour ce cas, ou une pression de calcul calandre portée à 16 barg. Avec 16 barg, acier SA-516 Gr. 70 (S = 138 MPa), E = 0,85 et 3 mm de surépaisseur : t = 1,6 × 268 / (138 × 0,85 − 0,96) + 3 ≈ <b>6,7 mm</b> ; on commande ensuite l'épaisseur commerciale au-dessus, sans descendre sous le minimum de TEMA pour ce diamètre.</p>",
        "<p>Assumptions: crude side (tubes) 20 barg; gas oil side (shell) 10 barg. 10/13 × 20 = 15.4 barg &gt; 10 barg: a tube rupture would overpressure the shell. Two options: a shell-side relief valve sized for this case, or a shell design pressure raised to 16 barg. With 16 barg, SA-516 Gr. 70 steel (S = 138 MPa), E = 0.85 and 3 mm corrosion allowance: t = 1.6 × 268 / (138 × 0.85 − 0.96) + 3 ≈ <b>6.7 mm</b>; then order the next commercial thickness, never below the TEMA minimum for this diameter.</p>"),
      T("la note mécanique complète (plaques tubulaires, brides, tubulures, chicanes, épreuve hydraulique à 1,3 fois la pression maximale admissible corrigée de la température selon UG-99) est faite par le fabricant et vérifiée par l'ingénieur ; c'est ici un simple contrôle d'ordre de grandeur.",
        "the full mechanical calculation (tubesheets, flanges, nozzles, baffles, hydrotest at 1.3 times the MAWP corrected for temperature per UG-99) is done by the fabricator and checked by the engineer; this is only an order-of-magnitude check.")),
     step(13, T("Itérer, puis figer la fiche technique", "Iterate, then freeze the datasheet"),
      T("<p><b>Fiche technique TEMA</b> (datasheet) : le document qui fixe l'appareil pour le fabricant (performances, géométrie, matériaux, pressions). <b>Désignation TEMA</b> : trois lettres pour la tête avant, la calandre, la tête arrière (ici AES).</p>",
        "<p><b>TEMA datasheet</b>: the document that defines the unit for the fabricator (performance, geometry, materials, pressures). <b>TEMA designation</b>: three letters for front head, shell and rear head (here AES).</p>"),
      T("<p>Aucune nouvelle formule : on reprend les étapes 4 à 11 jusqu'à ce que marge, vitesses et pertes de charge soient toutes correctes.</p>", "<p>No new formula: repeat steps 4 to 11 until margin, velocities and pressure drops are all correct.</p>"),
      T(f"<p>E-101 retenu : <b>AES, Ds {n(d1['Ds']*1e3)} mm, {d1['Nt']} tubes 25,4 × 2,11 × 6 096 mm, {d1['Np']} passes, pas triangulaire 31,75 mm, chicanes à {n(d1['B']*1e3)} mm, {n(r1['A_inst'],1)} m² installés pour {n(r1['Q']/1e3)} kW</b>.</p>",
        f"<p>E-101 selected: <b>AES, Ds {n(d1['Ds']*1e3)} mm, {d1['Nt']} tubes 25.4 × 2.11 × 6,096 mm, {d1['Np']} passes, triangular pitch 31.75 mm, baffles at {n(d1['B']*1e3)} mm, {n(r1['A_inst'],1)} m² installed for {n(r1['Q']/1e3)} kW</b>.</p>")),
    ]

    glossary = [
     (T("Échangeur de chaleur", "Heat exchanger"), T("appareil qui fait passer la chaleur d'un fluide chaud à un fluide froid à travers une paroi, sans les mélanger.", "equipment that moves heat from a hot fluid to a cold one through a wall, without mixing them.")),
     (T("Calandre", "Shell"), T("enveloppe cylindrique qui contient le faisceau et le fluide « côté calandre ».", "cylindrical casing holding the bundle and the shell-side fluid.")),
     (T("Faisceau tubulaire", "Tube bundle"), T("ensemble des tubes, tenus par les plaques tubulaires et les chicanes ; il peut être extractible.", "the set of tubes, held by tubesheets and baffles; it can be removable.")),
     (T("Plaque tubulaire", "Tubesheet"), T("plaque épaisse percée où les tubes sont dudgeonnés ou soudés ; elle sépare les deux fluides.", "thick drilled plate where the tubes are expanded or welded; it separates the two fluids.")),
     (T("Boîte de distribution", "Channel"), T("tête qui reçoit le fluide des tubes et le répartit d'une passe à l'autre.", "head that receives the tube-side fluid and routes it from one pass to the next.")),
     (T("Tête flottante", "Floating head"), T("tête arrière libre de glisser : elle laisse les tubes se dilater et permet d'extraire le faisceau.", "rear head free to slide: it lets the tubes expand and allows the bundle to be pulled.")),
     (T("Chicane", "Baffle"), T("plaque qui guide le fluide de la calandre en zigzag et soutient les tubes.", "plate guiding the shell-side fluid in a zigzag and supporting the tubes.")),
     (T("Passe", "Pass"), T("un trajet d'un bout à l'autre de l'appareil ; « 4 passes tubes » = le fluide fait 4 allers-retours partiels.", "one trip from end to end; “4 tube passes” means the fluid travels the length 4 times.")),
     (T("Contre-courant", "Counter-current"), T("les deux fluides circulent en sens inverse : c'est la disposition la plus efficace.", "the two fluids flow in opposite directions: the most effective arrangement.")),
     (T("Puissance thermique Q", "Heat duty Q"), T("chaleur échangée par seconde, en W ou kW.", "heat exchanged per second, in W or kW.")),
     (T("DTLM", "LMTD"), T("écart moyen logarithmique de température entre les deux fluides.", "log mean temperature difference between the two fluids.")),
     (T("Facteur F", "F factor"), T("correction de la DTLM quand l'écoulement n'est pas à contre-courant pur.", "LMTD correction when the flow is not pure counter-current.")),
     (T("Coefficient de film h", "Film coefficient h"), T("facilité d'échange entre un fluide et la paroi, en W/m².K.", "ease of heat transfer between a fluid and the wall, in W/m².K.")),
     (T("Coefficient global U", "Overall coefficient U"), T("facilité d'échange d'un fluide à l'autre, toutes résistances comprises.", "ease of heat transfer from one fluid to the other, all resistances included.")),
     (T("Encrassement", "Fouling"), T("dépôts qui freinent la chaleur ; pris en compte par une résistance Rf en m².K/W.", "deposits that slow heat transfer; accounted for by a resistance Rf in m².K/W.")),
     (T("NTU et efficacité ε", "NTU and effectiveness ε"), T("taille thermique de l'appareil, et part de la puissance maximale qu'il échange.", "the unit's thermal size, and the share of maximum possible duty it achieves.")),
     (T("Reynolds, Prandtl, Nusselt", "Reynolds, Prandtl, Nusselt"), T("nombres sans dimension : régime d'écoulement, nature du fluide, intensité de l'échange.", "dimensionless numbers: flow regime, fluid nature, strength of heat transfer.")),
     (T("Perte de charge", "Pressure drop"), T("baisse de pression du fluide à la traversée de l'appareil.", "loss of pressure as the fluid crosses the unit.")),
     (T("Marge de surface", "Area margin"), T("surface installée en plus de la surface calculée, pour couvrir les incertitudes.", "installed area above the calculated area, covering uncertainties.")),
     (T("TEMA", "TEMA"), T("association américaine des fabricants d'échangeurs tubulaires ; ses normes fixent la construction et la désignation (ex. AES).", "US association of tubular exchanger manufacturers; its standards set construction rules and designations (e.g. AES).")),
    ]
    gl = "".join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a, b in glossary)

    fams = [
     ('tc', T("Tubes et calandre", "Shell and tube"), T("Le plus répandu en raffinerie et sur les sites pétroliers : robuste, il supporte de fortes pressions et températures, et son faisceau se démonte pour le nettoyage. Préchauffe du brut, refroidisseurs, rebouilleurs, condenseurs.", "The most common in refineries and oil and gas sites: rugged, it handles high pressures and temperatures, and its bundle can be pulled for cleaning. Crude preheat, coolers, reboilers, condensers."), "TEMA · API 660"),
     ('pl', T("À plaques", "Plate"), T("Plaques embouties serrées entre deux bâtis : très compact et efficace, mais limité en pression et en température par les joints. Eau de refroidissement, eau de mer sur les plateformes, eau glycolée.", "Pressed plates clamped in a frame: very compact and efficient, but gaskets limit pressure and temperature. Cooling water, seawater on platforms, glycol water."), "API 662"),
     ('ac', T("Aéroréfrigérant", "Air cooler"), T("Des ventilateurs soufflent l'air sur des tubes à ailettes : pas d'eau à traiter, idéal dans les zones sèches ou loin de la mer. Refroidissement des produits, condensation en tête de colonne, refroidissement du gaz comprimé.", "Fans blow air over finned tubes: no water to treat, ideal in dry areas or far from the sea. Product cooling, column overhead condensing, compressed gas cooling."), "API 661"),
     ('dt', T("Double tube", "Double pipe"), T("Un tube dans un tube : simple et bon marché pour les petites puissances, ou quand une très haute pression impose des tubes épais. Échantillonnage, petits services, unités pilotes.", "A pipe inside a pipe: simple and cheap for small duties, or when very high pressure calls for thick tubes. Sampling, small services, pilot units."), "ASME VIII"),
    ]
    famh = "".join(f'<div class="fam">{fam[k]}<h3>{E(t)}</h3><p>{E(x)}</p><span class="nrm">{E(nm)}</span></div>' for k, t, x, nm in fams)

    def row(lab, k, fac=1, nd=0, unit=''):
        return f'<tr><th>{lab}</th><td>{n(r1[k]*fac, nd)}</td><td>{n(r2[k]*fac, nd)}</td><td>{unit}</td></tr>'
    def rowd(lab, v1, v2, unit=''):
        return f'<tr><th>{lab}</th><td>{v1}</td><td>{v2}</td><td>{unit}</td></tr>'
    tab = ('<table class="res"><thead><tr><th></th><th>E-101</th><th>E-102</th><th></th></tr></thead><tbody>'
      + rowd(T("Fluide chaud (calandre)", "Hot fluid (shell)"), T("gazole", "gas oil"), T("résidu", "residue"))
      + rowd(T("Brut (tubes)", "Crude (tubes)"), f"{n(d1['tc1'])} → {n(d1['tc2'])}", f"{n(d2['tc1'])} → {n(d2['tc2'])}", "°C")
      + rowd(T("Côté chaud", "Hot side"), f"{n(d1['th1'])} → {n(d1['th2'])}", f"{n(d2['th1'])} → {n(d2['th2'])}", "°C")
      + row(T("Puissance", "Duty"), 'Q', 1e-3, 0, 'kW') + row(T("Débit côté chaud", "Hot-side flow"), 'mh', 3.6, 1, 't/h')
      + row("DTLM" if fr else "LMTD", 'DTLM', 1, 1, 'K') + row(T("Facteur F", "F factor"), 'F', 1, 3)
      + rowd(T("Géométrie", "Geometry"), f"{d1['Nt']} × {d1['Np']} p · {T('triangle', 'triangular')}", f"{d2['Nt']} × {d2['Np']} p · {T('carré', 'square')}")
      + rowd(T("Diamètre de calandre", "Shell diameter"), n(d1['Ds']*1e3), n(d2['Ds']*1e3), 'mm')
      + row(T("Vitesse du brut", "Crude velocity"), 'v', 1, 2, 'm/s') + row(T("Reynolds tubes", "Tube Reynolds"), 'Re_t')
      + row('hi', 'hi', 1, 0, 'W/m².K') + row(T("Reynolds calandre", "Shell Reynolds"), 'Re_s') + row('ho (Kern)', 'ho', 1, 0, 'W/m².K')
      + row(T("U de calcul", "Design U"), 'U', 1, 0, 'W/m².K') + row(T("Surface nécessaire", "Required area"), 'A_req', 1, 1, 'm²')
      + row(T("Surface installée", "Installed area"), 'A_inst', 1, 1, 'm²') + row(T("Marge", "Margin"), 'marge', 100, 0, '%')
      + row(T("ΔP tubes", "Tube ΔP"), 'dP_t', 1e-5, 2, 'bar') + row(T("ΔP calandre", "Shell ΔP"), 'dP_s', 1e-5, 2, 'bar')
      + row(T("Sortie brut prévue (NTU)", "Predicted crude outlet (NTU)"), 'tc2_inst', 1, 1, '°C') + '</tbody></table>')

    hist = [
     ("1923", T("Richard Seligman invente le premier échangeur à plaques commercialement viable.", "Richard Seligman invents the first commercially viable plate heat exchanger."), 1),
     ("1930", T("F. W. Dittus et L. M. K. Boelter publient leurs mesures sur les radiateurs d'automobile, d'où vient la corrélation qui porte leur nom.", "F. W. Dittus and L. M. K. Boelter publish their measurements on automobile radiators, the origin of the correlation bearing their names."), 2),
     ("1939", T("Création de TEMA, l'association américaine des fabricants d'échangeurs tubulaires. Sa norme en est à sa dixième édition (2019).", "TEMA, the US Tubular Exchanger Manufacturers Association, is founded. Its standard is now in its tenth edition (2019)."), 3),
     ("1940", T("R. A. Bowman, A. C. Mueller et W. M. Nagle publient « Mean Temperature Difference in Design » : les abaques du facteur F.", "R. A. Bowman, A. C. Mueller and W. M. Nagle publish “Mean Temperature Difference in Design”: the F factor charts."), 4),
     ("1950", T("Donald Q. Kern publie Process Heat Transfer : sa méthode de calcul côté calandre devient la base de l'enseignement.", "Donald Q. Kern publishes Process Heat Transfer: his shell-side method becomes the teaching standard."), 5),
     ("1962", T("Douze entreprises fondent HTRI (Heat Transfer Research, Inc.) aux États-Unis pour mener des recherches communes sur les échangeurs ; ses logiciels sont aujourd'hui une référence.", "Twelve companies found HTRI (Heat Transfer Research, Inc.) in the United States for joint research on exchangers; its software is now an industry reference."), 6),
    ]
    histh = "".join(f'<li><b>{d}</b><p>{E(t)} <sup>[{s}]</sup></p></li>' for d, t, s in hist)

    sources = [
     T("D. Q. Kern, <i>Process Heat Transfer</i>, McGraw-Hill, New York, 1950 (méthode côté calandre, pertes de charge).", "D. Q. Kern, <i>Process Heat Transfer</i>, McGraw-Hill, New York, 1950 (shell-side method, pressure drops)."),
     T("F. W. Dittus, L. M. K. Boelter, « Heat transfer in automobile radiators of the tubular type », <i>University of California Publications in Engineering</i>, vol. 2, n° 13, p. 443-461, 1930.", "F. W. Dittus, L. M. K. Boelter, “Heat transfer in automobile radiators of the tubular type”, <i>University of California Publications in Engineering</i>, vol. 2, no. 13, pp. 443-461, 1930."),
     T("TEMA, création en 1939 et 10e édition de la norme (2019) : <a href=\"https://en.wikipedia.org/wiki/Tubular_Exchanger_Manufacturers_Association\">Wikipedia, Tubular Exchanger Manufacturers Association</a>.", "TEMA, founded 1939, 10th edition of the standard (2019): <a href=\"https://en.wikipedia.org/wiki/Tubular_Exchanger_Manufacturers_Association\">Wikipedia, Tubular Exchanger Manufacturers Association</a>."),
     "R. A. Bowman, A. C. Mueller, W. M. Nagle, « Mean Temperature Difference in Design », <i>Transactions of the ASME</i>, 1940.",
     T("R. K. Sinnott, <i>Coulson &amp; Richardson's Chemical Engineering</i>, vol. 6 (<i>Chemical Engineering Design</i>), chapitre 12 : démarche, constantes du diamètre de faisceau, ordres de grandeur d'encrassement.", "R. K. Sinnott, <i>Coulson &amp; Richardson's Chemical Engineering</i>, vol. 6 (<i>Chemical Engineering Design</i>), chapter 12: procedure, bundle diameter constants, typical fouling values."),
     T("HTRI, fondé en 1962 par 12 entreprises : <a href=\"https://htri.net/about\">htri.net, About</a>. Aspen Exchanger Design &amp; Rating : <a href=\"https://www.aspentech.com/en/products/engineering/aspen-exchanger-design-and-rating\">aspentech.com</a>.", "HTRI, founded in 1962 by 12 companies: <a href=\"https://htri.net/about\">htri.net, About</a>. Aspen Exchanger Design &amp; Rating: <a href=\"https://www.aspentech.com/en/products/engineering/aspen-exchanger-design-and-rating\">aspentech.com</a>."),
     T("Échangeur à plaques, Richard Seligman, 1923 : <a href=\"https://en.wikipedia.org/wiki/Plate_heat_exchanger\">Wikipedia, Plate heat exchanger</a>.", "Plate heat exchanger, Richard Seligman, 1923: <a href=\"https://en.wikipedia.org/wiki/Plate_heat_exchanger\">Wikipedia, Plate heat exchanger</a>."),
     T("Formules de Kern en unités SI (frottement calandre fs = 1,728 Re^−0,188, diamètre équivalent) : <a href=\"https://www.ou.edu/class/che-design/Design&amp;Safety-2018/S&amp;T-HEX-Design-Kern-Model.pdf\">University of Oklahoma, Shell &amp; tube heat exchanger design, Kern model</a>.", "Kern's formulas in SI units (shell friction fs = 1.728 Re^−0.188, equivalent diameter): <a href=\"https://www.ou.edu/class/che-design/Design&amp;Safety-2018/S&amp;T-HEX-Design-Kern-Model.pdf\">University of Oklahoma, Shell &amp; tube heat exchanger design, Kern model</a>."),
     "V. Gnielinski, « New equations for heat and mass transfer in turbulent pipe and channel flow », <i>International Chemical Engineering</i>, 16, 1976, p. 359-368.",
     T("Encrassement de l'eau de mer (≈ 0,00009 m².K/W sous 52 °C) : <a href=\"https://engineeringtoolbox.com/fouling-heat-transfer-d_1661.html\">Engineering ToolBox, Fouling and heat transfer</a>.", "Seawater fouling (≈ 0.00009 m².K/W below 52 °C): <a href=\"https://engineeringtoolbox.com/fouling-heat-transfer-d_1661.html\">Engineering ToolBox, Fouling and heat transfer</a>."),
     T("Codes cités : TEMA (10e éd.), API 660 (échangeurs tubes-calandre), API 661 (aéroréfrigérants), API 662 (échangeurs à plaques), API 521 (protection contre les surpressions), ASME Section VIII Division 1 et Section II partie D.", "Codes cited: TEMA (10th ed.), API 660 (shell-and-tube exchangers), API 661 (air-cooled exchangers), API 662 (plate exchangers), API 521 (pressure-relieving systems), ASME Section VIII Division 1 and Section II Part D."),
    ]
    srch = "".join(f'<li>{s}</li>' for s in sources)

    toc = [("phrase", T("En une phrase", "In one sentence")), ("mots", T("Les mots", "Keywords")), ("familles", T("Les familles", "Types")),
           ("exemple", T("L'exemple", "The example")), ("principes", T("Les principes", "Principles")), ("etapes", T("Les 13 étapes", "The 13 steps")),
           ("resultats", T("E-101 et E-102", "E-101 and E-102")), ("securites", T("Sécurités", "Safety")), ("tuyauteur", T("Tuyauteur", "Piping")),
           ("normes", T("Normes et livrables", "Codes and deliverables")), ("histoire", T("Histoire", "History")), ("retenir", T("À retenir", "Key points"))]
    toch = "".join(f'<a href="#{a}">{E(b)}</a>' for a, b in toc)

    title = T("Dimensionner un échangeur de chaleur · Core & Nexus", "Sizing a heat exchanger · Core & Nexus")
    desc = T("Dimensionner un échangeur tubes-calandre pas à pas par la méthode de Kern : bilan, DTLM et facteur F, coefficients d'échange, encrassement, surface, pertes de charge, contrôle NTU et vérification mécanique, sur une unité type de préchauffe de brut. Feuille Excel et script Python à télécharger.",
             "Sizing a shell-and-tube exchanger step by step with Kern's method: heat balance, LMTD and F factor, film coefficients, fouling, area, pressure drops, NTU check and mechanical check, on a typical crude preheat unit. Excel sheet and Python script to download.")

    css = CSS
    page = f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:type" content="article"><meta property="og:site_name" content="Core &amp; Nexus"><meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{BASE}/procedes/echangeurs-de-chaleur/">
<meta property="og:image" content="{BASE}/procedes/apercu.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#A2492F">
<link rel="icon" href="../../logo.png">
<style>{css}</style></head>
<body>

<header class="top"><div class="wrap">
 <a class="brand" href="../../"><img src="../../logo.png" alt="">Core &amp; Nexus</a>
 <a class="crumb" href="../">{T("← Thème Procédés", "← Processes")}</a>
 <a class="join" href="{WA}">{T("Rejoindre le groupe", "Join the group")}</a>
</div></header>

<section class="hero grid"><div class="wrap">
 <div>
  <p class="kick"><a href="../../poles/energie-et-procedes/" style="text-decoration:none">{T("Pôle 02 · Énergie et procédés", "Division 02 · Energy and processes")}</a>&nbsp;· {T("Dossier", "In depth")}</p>
  <h1>{T("Dimensionner un échangeur de chaleur", "Sizing a heat exchanger")}</h1>
  <p class="lede">{T("La méthode pas à pas, de la fiche de données à la fiche technique, appliquée à deux échangeurs d'une unité de préchauffe de brut. Avec la feuille de calcul et le script pour refaire chaque chiffre.", "The method step by step, from process data to datasheet, applied to two exchangers of a crude preheat unit. With the spreadsheet and the script to redo every number.")}</p>
  <ul class="keys">
   <li><b>1</b>{T("Le bilan fixe la puissance à échanger.", "The heat balance sets the duty.")}</li>
   <li><b>2</b>{T("La DTLM, le facteur F et le coefficient U donnent la surface.", "LMTD, the F factor and U give the area.")}</li>
   <li><b>3</b>{T("Vitesses, pertes de charge et mécanique valident la géométrie.", "Velocities, pressure drops and mechanics validate the geometry.")}</li>
  </ul>
  <div class="dl"><a class="b" href="echangeur-tubes-calandre-kern.xlsx" download>{T("Télécharger la feuille Excel", "Download the Excel sheet")}</a><a class="b o" href="calcul_echangeurs_E101_E102.py" download>{T("Le script Python de vérification", "The Python check script")}</a></div>
 </div>
 <div class="sheet">{hero_svg}<span class="tag l">{T("Échangeur tubes-calandre type AES", "AES shell-and-tube exchanger")}</span><span class="tag">{T("PLANCHE 01", "SHEET 01")}</span></div>
</div></section>
<nav class="toc wrap" aria-label="{T("Sommaire", "Contents")}">{toch}</nav>

<section class="blk" id="phrase"><div class="wrap two">
 <div class="txt">
  <p class="kick">{T("En une phrase", "In one sentence")}</p>
  <h2>{T("Assez de surface, au bon endroit, sans trop freiner les fluides.", "Enough area, in the right place, without choking the flow.")}</h2>
  <p>{T("Dimensionner un échangeur, c'est trouver la <strong>surface d'échange</strong> qui transmet la puissance voulue entre deux fluides, puis l'organiser (nombre de tubes, longueur, passes, chicanes) pour que les <strong>vitesses</strong> restent bonnes, que les <strong>pertes de charge</strong> restent dans le budget et que l'appareil <strong>tienne la pression</strong>.", "Sizing an exchanger means finding the <strong>heat transfer area</strong> that passes the required duty between two fluids, then arranging it (number of tubes, length, passes, baffles) so that <strong>velocities</strong> stay right, <strong>pressure drops</strong> stay within budget and the unit <strong>withstands the pressure</strong>.")}</p>
  <p>{T("La démarche suivie ici est celle de <strong>Kern</strong> (1950), enseignée dans tous les cours de génie des procédés : simple, faisable à la main ou sur Excel, et suffisante pour un pré-dimensionnement.", "The method used here is <strong>Kern's</strong> (1950), taught in every process engineering course: simple, doable by hand or in Excel, and sufficient for pre-sizing.")}</p>
  <p class="note warn">{T("Document pédagogique. Un équipement réel est dimensionné et validé par un ingénieur habilité, avec les logiciels et les normes du projet (TEMA, API 660, ASME VIII).", "Educational document. A real unit is sized and approved by a qualified engineer, with the project's software and codes (TEMA, API 660, ASME VIII).")}</p>
 </div>
 <div class="panel"><p class="kick" style="margin-bottom:4px">{T("Le résultat pour E-101", "The result for E-101")}</p>
  <div class="read">
   <div><span>{T("Puissance", "Duty")}</span><b>{n(r1['Q']/1e3)} kW</b></div>
   <div><span>{T("Coefficient U", "Coefficient U")}</span><b>{n(r1['U'])} W/m².K</b></div>
   <div><span>{T("Surface installée", "Installed area")}</span><b>{n(r1['A_inst'],1)} m²</b></div>
   <div><span>{T("Marge", "Margin")}</span><b>{n(r1['marge']*100)} %</b></div>
   <div><span>{T("Tubes", "Tubes")}</span><b>{d1['Nt']} × 6,1 m</b></div>
   <div><span>{T("ΔP brut", "Crude ΔP")}</span><b>{n(r1['dP_t']/1e5,2)} bar</b></div>
  </div>
 </div>
</div></section>

<section class="blk grid" id="mots"><div class="wrap">
 <p class="kick">{T("Les mots à connaître", "Words to know")}</p>
 <h2>{T("Vingt définitions pour lire la suite.", "Twenty definitions to read on.")}</h2>
 <dl class="gl">{gl}</dl>
</div></section>

<section class="blk" id="familles"><div class="wrap">
 <p class="kick">{T("Les familles d'échangeurs", "Exchanger types")}</p>
 <h2>{T("Quatre familles, quatre usages.", "Four types, four uses.")}</h2>
 <div class="fams">{famh}</div>
 <div class="two" style="margin-top:clamp(30px,4vw,48px)">
  <div class="txt"><h3 class="h3">{T("Lire une désignation TEMA : AES", "Reading a TEMA designation: AES")}</h3>
   <p>{T("TEMA désigne un tubes-calandre par trois lettres. <strong>A</strong> : boîte de distribution avec couvercle démontable (on inspecte les tubes sans toucher aux tuyauteries). <strong>E</strong> : calandre à une passe. <strong>S</strong> : tête flottante avec bride d'appui (le faisceau se dilate librement et s'extrait). C'est la configuration classique des trains de préchauffe de brut, qui encrassent.", "TEMA designates a shell-and-tube unit with three letters. <strong>A</strong>: channel with removable cover (tubes can be inspected without disturbing the piping). <strong>E</strong>: one-pass shell. <strong>S</strong>: floating head with backing device (the bundle expands freely and can be pulled). This is the classic choice for crude preheat trains, which foul.")}</p>
   <p>{T("Autres choix courants : <strong>BEM</strong> (plaques tubulaires fixes, pour un fluide propre côté calandre et peu de dilatation), <strong>BEU</strong> (tubes en U, faisceau extractible et bon marché, mais intérieur des coudes difficile à nettoyer).", "Other common choices: <strong>BEM</strong> (fixed tubesheets, for a clean shell-side fluid and little expansion), <strong>BEU</strong> (U-tubes, removable and cheap bundle, but the bends are hard to clean inside).")}</p></div>
  <div class="panel">{pitch}</div>
 </div>
</div></section>

<section class="blk grid" id="exemple"><div class="wrap">
 <p class="kick">{T("L'exemple fil rouge", "The worked example")}</p>
 <h2>{T("Une unité type de préchauffe et de dessalage de brut.", "A typical crude preheat and desalting unit.")}</h2>
 <div class="two">
  <div class="txt">
   <p>{T("Le brut arrive dans un bac, des pompes le mettent en pression, puis <strong>deux échangeurs</strong> le réchauffent avec la chaleur de produits qui sortent chauds de la colonne de distillation et doivent de toute façon être refroidis : c'est de la <strong>récupération de chaleur</strong>, et le four brûlera moins de combustible. On chauffe d'abord avec le moins chaud (le gazole, dans <strong>E-101</strong>), puis avec le plus chaud (le résidu, dans <strong>E-102</strong>). À 130 °C, le brut est lavé et dessalé.", "Crude arrives in a tank, pumps raise its pressure, then <strong>two exchangers</strong> heat it with products leaving the distillation column hot that must be cooled anyway: this is <strong>heat recovery</strong>, and the furnace will burn less fuel. The cooler stream heats first (gas oil, in <strong>E-101</strong>), then the hotter one (residue, in <strong>E-102</strong>). At 130 °C the crude is washed and desalted.")}</p>
   <p>{T("Les valeurs côté brut sont celles d'une unité type de 10 000 barils par jour. <strong>Les débits et températures côté gazole et résidu, les propriétés des fluides et les encrassements sont des hypothèses pédagogiques</strong>, réalistes mais pas issues d'un projet réel.", "Crude-side values are those of a typical 10,000 barrels per day unit. <strong>Gas oil and residue flows and temperatures, fluid properties and fouling resistances are teaching assumptions</strong>, realistic but not from a real project.")}</p>
  </div>
  <table class="res dat"><tbody>
   <tr><th>{T("Brut", "Crude")}</th><td colspan="2">10 000 b/j · ≈ 66 m³/h · ≈ 56 t/h · ρ ≈ 850 kg/m³</td></tr>
   <tr><th>P-101 A/B</th><td colspan="2">{T("refoulement", "discharge")} 15 barg</td></tr>
   <tr><th>E-101</th><td colspan="2">{T("brut", "crude")} 40 → 90 °C · 14 → 13 barg · {T("gazole", "gas oil")} {n(d1['th1'])} → {n(d1['th2'])} °C *</td></tr>
   <tr><th>E-102</th><td colspan="2">{T("brut", "crude")} 90 → 130 °C · 13 → 12 barg · {T("résidu", "residue")} {n(d2['th1'])} → {n(d2['th2'])} °C *</td></tr>
   <tr><th>D-101</th><td colspan="2">130 °C · 10 barg</td></tr>
   <tr><th>{T("Tuyauterie", "Piping")}</th><td colspan="2">ASME B31.3 · {T("acier au carbone · classe 300 · surépaisseur 3 mm", "carbon steel · class 300 · 3 mm corrosion allowance")}</td></tr>
   <tr><td colspan="3" class="small">* {T("hypothèses pédagogiques", "teaching assumptions")}</td></tr>
  </tbody></table>
 </div>
 <div class="panel wide">{pfd}<p class="small" style="margin:6px 4px 0">{T("Schéma de procédé simplifié, redessiné par Core &amp; Nexus.", "Simplified process flow diagram, drawn by Core &amp; Nexus.")}</p></div>
</div></section>

<section class="blk" id="principes"><div class="wrap">
 <p class="kick">{T("Les principes à comprendre", "Principles")}</p>
 <h2>{T("Trois idées avant les formules.", "Three ideas before the formulas.")}</h2>
 <div class="two">
  <div class="txt">
   <h3 class="h3">{T("1. L'écart de température est le moteur", "1. Temperature difference is the driving force")}</h3>
   <p>{T("La chaleur ne passe que s'il y a un écart de température. À contre-courant, le brut froid rencontre le gazole déjà refroidi, et le brut réchauffé rencontre le gazole le plus chaud : l'écart reste fort tout du long. C'est pourquoi on utilise une moyenne logarithmique, la <strong>DTLM</strong>.", "Heat only flows where there is a temperature difference. In counter-current, cold crude meets gas oil that is already cooled, and warm crude meets the hottest gas oil: the difference stays large all along. This is why a logarithmic mean, the <strong>LMTD</strong>, is used.")}</p>
   <h3 class="h3">{T("2. La chaleur traverse cinq obstacles en série", "2. Heat crosses five obstacles in series")}</h3>
   <p>{T("Film de gazole, dépôt extérieur, acier du tube, dépôt intérieur, film de brut. Comme des résistances électriques en série, elles s'additionnent : c'est le <strong>coefficient global U</strong>. Le plus faible des deux films commande, d'où l'intérêt d'une bonne vitesse de chaque côté.", "Gas oil film, outside deposit, tube steel, inside deposit, crude film. Like electrical resistors in series, they add up: this is the <strong>overall coefficient U</strong>. The weaker film governs, hence the value of a good velocity on each side.")}</p>
   <h3 class="h3">{T("3. Vitesse : un compromis", "3. Velocity: a trade-off")}</h3>
   <p>{T("Plus le fluide va vite, mieux il échange et moins il encrasse ; mais la perte de charge grimpe, et à l'excès l'érosion use les tubes. Tout le dimensionnement est la recherche de ce compromis.", "The faster the fluid, the better it transfers heat and the less it fouls; but pressure drop rises, and too much velocity erodes the tubes. The whole sizing exercise is a search for this compromise.")}</p>
  </div>
  <div style="display:grid;gap:18px"><div class="panel">{prof}</div><div class="panel">{resist}</div></div>
 </div>
</div></section>

<section class="blk grid" id="etapes"><div class="wrap">
 <p class="kick">{T("La procédure de base", "The basic procedure")}</p>
 <h2>{T("Les 13 étapes, appliquées à E-101.", "The 13 steps, applied to E-101.")}</h2>
 <p class="intro">{T("Chaque étape donne les mots-clés, les formules, puis le calcul de E-101. Les mêmes calculs sont dans la feuille Excel (onglet « Kern-DTLM ») et dans le script Python : les trois donnent les mêmes chiffres.", "Each step gives the keywords, the formulas, then the E-101 calculation. The same calculations are in the Excel sheet (“Kern-DTLM” tab) and in the Python script: all three give the same numbers.")}</p>
 <ol class="stl">{"".join(steps)}</ol>
</div></section>

<section class="blk" id="resultats"><div class="wrap two">
 <div class="txt">
  <p class="kick">{T("Les deux échangeurs côte à côte", "Both exchangers side by side")}</p>
  <h2>{T("E-102 : même méthode, autre leçon.", "E-102: same method, another lesson.")}</h2>
  <p>{T(f"Le résidu est chaud ({n(d2['th1'])} °C) : l'écart de température est grand (DTLM {n(r2['DTLM'])} K) et la surface reste modeste. Mais le résidu est <strong>visqueux et encrassant</strong> : on le met en pas carré, qui se nettoie entre les rangées, avec un encrassement plus fort.", f"Residue is hot ({n(d2['th1'])} °C): the temperature difference is large (LMTD {n(r2['DTLM'])} K) and the area stays modest. But residue is <strong>viscous and fouling</strong>: it gets a square pitch, cleanable between rows, and a higher fouling resistance.")}</p>
  <p>{T(f"Son Reynolds côté calandre ({n(r2['Re_s'])}) est tout près de la limite basse de Kern (2 000) : le résultat est à confirmer par une méthode plus fine (Bell-Delaware, HTRI ou Aspen EDR). Savoir où une méthode s'arrête fait partie du dimensionnement.", f"Its shell-side Reynolds number ({n(r2['Re_s'])}) is close to Kern's lower limit (2,000): the result must be confirmed by a finer method (Bell-Delaware, HTRI or Aspen EDR). Knowing where a method stops is part of sizing.")}</p>
  <div class="dl"><a class="b" href="echangeur-tubes-calandre-kern.xlsx" download>{T("Feuille Excel (E-101 et E-102)", "Excel sheet (E-101 and E-102)")}</a><a class="b o" href="calcul_echangeurs_E101_E102.py" download>{T("Script Python", "Python script")}</a></div>
  <p class="small">{T("La feuille a quatre onglets : mode d'emploi, calcul Kern-DTLM, contrôle NTU, tables. Changez les cellules jaunes : tout se recalcule, avec un verdict en bas.", "The sheet has four tabs: user guide, Kern-LMTD calculation, NTU check, tables. Change the yellow cells: everything recalculates, with a verdict at the bottom.")}</p>
 </div>
 <div class="panel">{tab}</div>
</div></section>

<section class="blk grid" id="securites"><div class="wrap two">
 <div class="txt">
  <p class="kick">{T("Les sécurités", "Safety")}</p>
  <h2>{T("Ce qui protège l'appareil et les personnes.", "What protects the unit and people.")}</h2>
  <ul class="lst">
   <li>{T("<strong>Rupture de tube</strong> : le côté haute pression peut se vider dans l'autre. On applique la règle des 10/13 de l'API 521 (étape 12) : soupape côté basse pression ou pression de calcul relevée.", "<strong>Tube rupture</strong>: the high-pressure side can empty into the other. Apply the API 521 10/13 rule (step 12): a relief valve on the low-pressure side or a raised design pressure.")}</li>
   <li>{T("<strong>Dilatation thermique d'un liquide enfermé</strong> : un côté isolé par ses vannes et chauffé par l'autre fluide peut monter en pression ; une petite soupape d'expansion thermique le protège.", "<strong>Thermal expansion of blocked-in liquid</strong>: a side isolated by its valves and heated by the other fluid can build pressure; a small thermal relief valve protects it.")}</li>
   <li>{T("<strong>Température de calcul</strong> prise sur la plus chaude des deux entrées pour les pièces exposées aux deux fluides (plaques tubulaires, tubes).", "<strong>Design temperature</strong> taken from the hotter of the two inlets for parts exposed to both fluids (tubesheets, tubes).")}</li>
   <li>{T("<strong>Suivi de l'encrassement</strong> : températures et pertes de charge mesurées à l'entrée et à la sortie ; quand U baisse trop, on programme le nettoyage pendant un arrêt.", "<strong>Fouling monitoring</strong>: temperatures and pressure drops measured at inlet and outlet; when U drops too far, cleaning is planned for a shutdown.")}</li>
   <li>{T("<strong>Feu</strong> : un fluide chaud au-dessus de son point d'auto-inflammation (le résidu) impose des joints et une boulonnerie soignés et un serrage contrôlé des brides.", "<strong>Fire</strong>: a hot fluid above its autoignition point (residue) calls for careful gaskets and bolting and controlled flange tightening.")}</li>
  </ul>
 </div>
 <div class="txt" id="tuyauteur">
  <p class="kick">{T("Ce qui intéresse le tuyauteur", "What the piping engineer needs")}</p>
  <h2>{T("Un échangeur se raccorde, se démonte, se dilate.", "An exchanger is connected, dismantled and expands.")}</h2>
  <ul class="lst">
   <li>{T("<strong>Place pour extraire le faisceau</strong> : au moins la longueur des tubes dégagée devant la tête, plus un accès pour l'engin de levage ou l'extracteur.", "<strong>Bundle pulling space</strong>: at least the tube length kept clear in front of the head, plus access for the crane or extractor.")}</li>
   <li>{T("<strong>Manchettes démontables</strong> sur les tubulures de la boîte, pour ouvrir le couvercle et la boîte sans couper les lignes.", "<strong>Removable spools</strong> on the channel nozzles, to open the cover and channel without cutting lines.")}</li>
   <li>{T("<strong>Efforts sur les tubulures</strong> : les charges de la tuyauterie chaude doivent rester sous les valeurs admises par l'API 660 ou le fabricant ; le calcul de flexibilité le vérifie.", "<strong>Nozzle loads</strong>: hot piping loads must stay below the allowables of API 660 or the fabricator; the flexibility analysis checks it.")}</li>
   <li>{T("<strong>Berceaux</strong> : un fixe, un glissant, pour laisser la calandre se dilater.", "<strong>Saddles</strong>: one fixed, one sliding, to let the shell expand.")}</li>
   <li>{T("<strong>Vannes d'isolement et by-pass</strong> pour sortir l'échangeur sans arrêter l'unité, <strong>évents</strong> en point haut et <strong>purges</strong> en point bas.", "<strong>Isolation valves and bypass</strong> to take the exchanger out without stopping the unit, <strong>vents</strong> at high points and <strong>drains</strong> at low points.")}</li>
  </ul>
 </div>
</div></section>

<section class="blk" id="normes"><div class="wrap">
 <p class="kick">{T("Normes, livrables et logiciels", "Codes, deliverables and software")}</p>
 <h2>{T("Ce que produit un bureau d'études.", "What an engineering office delivers.")}</h2>
 <div class="cols3">
  <div class="card"><h3>{T("Normes", "Codes")}</h3><ul class="lst">
   <li><strong>TEMA</strong> : {T("construction des tubes-calandre, classes R (raffinerie), C et B, désignations.", "shell-and-tube construction, classes R (refinery), C and B, designations.")}</li>
   <li><strong>API 660</strong> : {T("tubes-calandre pour le pétrole, la pétrochimie et le gaz.", "shell-and-tube exchangers for petroleum, petrochemical and gas industries.")}</li>
   <li><strong>API 661</strong> : {T("aéroréfrigérants.", "air-cooled exchangers.")} <strong>API 662</strong> : {T("échangeurs à plaques.", "plate exchangers.")}</li>
   <li><strong>ASME VIII Div. 1</strong> {T("et", "and")} <strong>II-D</strong> : {T("calcul sous pression et contraintes admissibles.", "pressure design and allowable stresses.")}</li>
   <li><strong>API 521</strong> : {T("protection contre les surpressions, dont la rupture de tube.", "overpressure protection, including tube rupture.")}</li></ul></div>
  <div class="card"><h3>{T("Livrables", "Deliverables")}</h3><ul class="lst">
   <li>{T("Fiche de données de procédé (débits, températures, propriétés).", "Process datasheet (flows, temperatures, properties).")}</li>
   <li>{T("Note de calcul thermique et hydraulique (sortie du logiciel).", "Thermal and hydraulic calculation (software output).")}</li>
   <li>{T("Fiche technique TEMA, signée à la commande.", "TEMA datasheet, signed at order.")}</li>
   <li>{T("Note de calcul mécanique et plan d'ensemble (fabricant), plan de disposition des tubes.", "Mechanical calculation and general arrangement drawing (fabricator), tube layout drawing.")}</li>
   <li>{T("Dossier de fin de fabrication : certificats matière, épreuve hydraulique, contrôles.", "Manufacturer's data report: material certificates, hydrotest, inspections.")}</li></ul></div>
  <div class="card"><h3>{T("Logiciels", "Software")}</h3><ul class="lst">
   <li><strong>HTRI Xchanger Suite</strong> (HTRI, {T("fondé en 1962", "founded 1962")}) : {T("thermique et hydraulique, méthode d'analyse des courants.", "thermal and hydraulic design, stream analysis method.")}</li>
   <li><strong>Aspen Exchanger Design &amp; Rating</strong> (AspenTech) : {T("tubes-calandre, plaques, aéroréfrigérants…, et calcul mécanique selon ASME VIII.", "shell-and-tube, plate, air-cooled…, and mechanical design to ASME VIII.")}</li>
   <li><strong>Excel</strong> : {T("pré-dimensionnement et contrôle rapide, comme la feuille de ce dossier.", "pre-sizing and quick checks, like this article's sheet.")}</li></ul></div>
 </div>
</div></section>

<section class="blk grid" id="histoire"><div class="wrap two">
 <div class="txt"><p class="kick">{T("Un peu d'histoire", "A bit of history")}</p><h2>{T("Un siècle de méthodes.", "A century of methods.")}</h2>
  <ol class="tl">{histh}</ol></div>
 <div class="txt" id="retenir"><p class="kick">{T("À retenir", "Key points")}</p><h2>{T("Cinq réflexes.", "Five reflexes.")}</h2>
  <ul class="keys">
   <li><b>1</b>{T("Le fluide qui encrasse ou qui est sous la plus forte pression va dans les tubes.", "The fouling or higher-pressure fluid goes in the tubes.")}</li>
   <li><b>2</b>{T("F au-dessus de 0,8, sinon deux calandres en série.", "F above 0.8, otherwise two shells in series.")}</li>
   <li><b>3</b>{T("Une marge de 10 à 25 %, pas plus : un appareil trop grand encrasse.", "A 10 to 25 % margin, no more: an oversized unit fouls.")}</li>
   <li><b>4</b>{T("Vitesse et perte de charge se règlent ensemble, par les passes et les chicanes.", "Velocity and pressure drop are set together, through passes and baffles.")}</li>
   <li><b>5</b>{T("Kern pour comprendre et pré-dimensionner ; logiciel et ingénieur habilité pour construire.", "Kern to understand and pre-size; software and a qualified engineer to build.")}</li>
  </ul></div>
</div></section>

<section class="blk"><div class="wrap">
 <p class="kick">{T("Comprendre les concepts", "Understand the concepts")}</p>
 <div class="more">
  <a class="card c" href="/concepts/echangeur-de-chaleur/"><span>{T("Concept clé", "Key concept")}</span><b>{T("Comprendre le concept : l'échangeur de chaleur", "Understand the concept: the heat exchanger")}</b></a>
  <a class="card c" href="/concepts/dtlm/"><span>{T("Concept clé", "Key concept")}</span><b>{T("Comprendre le concept : la DTLM et le facteur F", "Understand the concept: LMTD and the F factor")}</b></a>
  <a class="card c" href="/concepts/coefficient-d-echange-global/"><span>{T("Concept clé", "Key concept")}</span><b>{T("Comprendre le concept : le coefficient d'échange global U", "Understand the concept: the overall coefficient U")}</b></a>
  <a class="card c" href="/concepts/cavitation-et-npsh/"><span>{T("Concept clé", "Key concept")}</span><b>{T("La cavitation et le NPSH (les pompes P-101)", "Cavitation and NPSH (pumps P-101)")}</b></a>
 </div>
</div></section>

<section class="blk dark"><div class="wrap">
 <p class="kick">{T("À vous", "Over to you")}</p>
 <p class="ask">{T("Sur votre site, quel échangeur encrasse le plus vite, et comment le nettoyez-vous ? Hydrocurage, produits chimiques, extraction du faisceau ?", "On your site, which exchanger fouls fastest, and how do you clean it? Hydrojetting, chemicals, bundle pulling?")}</p>
 <a class="cta" href="{WA}">{T("Répondre dans le groupe", "Answer in the group")}</a> <a class="cta" style="background:transparent;color:#fff;border:2px solid #fff;box-shadow:none;margin-left:8px" href="../">{T("Retour au thème Procédés", "Back to Processes")}</a>
</div></section>

<footer><div class="wrap">
 <h2>Sources</h2>
 <ol>{srch}</ol>
 <p>{T("Les chiffres de l'exemple sont calculés par le script Python joint et la feuille Excel, qui donnent des résultats identiques. Les données côté gazole et résidu, les propriétés des fluides et les encrassements sont des hypothèses pédagogiques. Document pédagogique : un équipement réel est dimensionné et validé par un ingénieur habilité, avec les logiciels et les normes du projet.", "The example's numbers are computed by the attached Python script and the Excel sheet, which give identical results. Gas oil and residue data, fluid properties and fouling resistances are teaching assumptions. Educational document: a real unit is sized and approved by a qualified engineer, with the project's software and codes.")}</p>
 <p>Core &amp; Nexus · Engineering Community · <a href="../../">{T("Accueil", "Home")}</a> · <a href="../">{T("Procédés", "Processes")}</a> · <a href="/concepts/">{T("Concepts clés", "Key concepts")}</a></p>
</div></footer>
</body></html>
'''
    if not fr:
        page = page.replace('<html lang="fr">', '<html lang="en">').replace('content="fr_FR"', 'content="en_GB"')
    return page

CSS = r'''
@font-face{font-family:Fredoka;src:url(../../fonts/Fredoka-400.ttf) format("truetype");font-weight:400;font-display:swap}
@font-face{font-family:Fredoka;src:url(../../fonts/Fredoka-500.ttf) format("truetype");font-weight:500;font-display:swap}
@font-face{font-family:Fredoka;src:url(../../fonts/Fredoka-600.ttf) format("truetype");font-weight:600 700;font-display:swap}
@font-face{font-family:Kalam;src:url(../../fonts/Kalam-400.ttf) format("truetype");font-weight:400;font-display:swap}
:root{--c:#A2492F;--ct:#F6E2DB;--paper:#F3EFEA;--ink:#111418;--sec:#45505B;--mus:#8A6200;--gold:#C99A2E;--blue:#2F5D8A;--g1:#E8E2DB;--g2:#DCD3CA;--line:#CFC6BC;--ease:cubic-bezier(.2,.7,.2,1);color-scheme:light}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:80px}
body{margin:0;background:#fff;color:var(--ink);font:400 17px/1.6 Fredoka,system-ui,sans-serif;overflow-x:clip;-webkit-font-smoothing:antialiased}
svg{display:block;max-width:100%;height:auto}
a{color:inherit}
h1,h2,h3{font-weight:600;line-height:1.08;margin:0;letter-spacing:-.01em}
h2{font-size:clamp(28px,4vw,44px);margin-bottom:16px}
.h3{font-size:21px;margin:18px 0 6px}
p{margin:0 0 12px}
.wrap{max-width:1180px;margin:0 auto;padding:0 max(18px,4vw)}
.grid{background-color:var(--paper);background-image:linear-gradient(var(--g2) 1.2px,transparent 1.2px),linear-gradient(90deg,var(--g2) 1.2px,transparent 1.2px),linear-gradient(var(--g1) 1px,transparent 1px),linear-gradient(90deg,var(--g1) 1px,transparent 1px);background-size:120px 120px,120px 120px,24px 24px,24px 24px}
.kick{font-weight:600;font-size:15px;color:var(--c);margin:0 0 12px;display:flex;align-items:center;gap:10px}
.kick::before{content:"";width:28px;height:3px;border-radius:3px;background:currentColor}
:focus-visible{outline:3px solid var(--mus);outline-offset:3px}
.top{position:sticky;top:0;z-index:20;background:#F3EFEA;border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;gap:14px;height:64px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;margin-right:auto;font-weight:600;font-size:18px}
.brand img{width:38px;height:38px;border-radius:50%}
.crumb{color:var(--sec);font-weight:500;font-size:15px;text-decoration:none}
.join{background:var(--ink);color:#fff;text-decoration:none;font-weight:600;font-size:15px;padding:10px 16px;border-radius:999px}
@media(max-width:560px){.crumb{display:none}}
.hero{padding:clamp(36px,6vw,80px) 0 clamp(40px,6vw,72px);border-bottom:2px solid var(--ink)}
.hero .wrap{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(24px,4vw,56px);align-items:center}
@media(max-width:900px){.hero .wrap{grid-template-columns:minmax(0,1fr)}}
.hero h1{font-size:clamp(40px,6vw,72px);line-height:1.02}
.lede{font-size:clamp(18px,1.9vw,21px);color:var(--sec);margin:20px 0}
.keys{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.keys li{display:flex;gap:12px;align-items:baseline;font-weight:500}
.keys b{flex:none;display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--c);color:#fff;font-size:14px;transform:translateY(-2px)}
.dl{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
.b{display:inline-flex;align-items:center;min-height:44px;padding:10px 18px;border-radius:999px;background:var(--c);color:#fff;text-decoration:none;font-weight:600;border:2px solid var(--c)}
.b.o{background:#fff;color:var(--c)}
.sheet{position:relative;background:#fff;border-radius:22px;border:2px solid var(--ink);box-shadow:12px 12px 0 -2px var(--ink);padding:12px 12px 34px}
.sheet .tag{position:absolute;right:16px;bottom:10px;font:600 11px Fredoka;letter-spacing:.14em;color:var(--sec)}
.sheet .tag.l{left:16px;right:auto;color:var(--c);letter-spacing:.04em;font-size:13px}
.toc{display:flex;flex-wrap:wrap;gap:8px;padding-top:18px;padding-bottom:18px}
.toc a{text-decoration:none;font-weight:600;font-size:14px;padding:7px 13px;border-radius:999px;background:var(--ct);color:var(--ink)}
.toc a:hover{background:var(--c);color:#fff}
.blk{padding:clamp(52px,7vw,96px) 0;border-bottom:2px solid var(--ink)}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:start}
@media(max-width:900px){.two{grid-template-columns:minmax(0,1fr)}}
.txt p,.intro{color:var(--sec);max-width:36em}
.txt strong{color:var(--ink);font-weight:600}
.note{font-size:15px;color:var(--sec);border-left:3px solid var(--gold);padding:2px 0 2px 12px;margin-top:16px}
.note.warn{border-color:var(--c)}
.panel{background:#fff;border:2px solid var(--ink);border-radius:20px;padding:clamp(12px,2vw,20px)}
.panel.wide{margin-top:26px;overflow-x:auto}
.panel.wide svg{min-width:720px}
.read{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:10px}
.read div{background:var(--ct);border-radius:14px;padding:10px 14px}
.read span{display:block;font-size:14px;color:var(--sec)}
.read b{display:block;font-size:clamp(21px,2.6vw,28px);font-weight:600;line-height:1.15}
.gl{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,270px),1fr));gap:12px;margin:22px 0 0}
.gl div{background:#fff;border:2px solid var(--ink);border-radius:16px;padding:12px 14px}
.gl dt{font-weight:600;color:var(--c)}
.gl dd{margin:4px 0 0;color:var(--sec);font-size:15.5px;line-height:1.45}
.fams{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:24px}
@media(max-width:980px){.fams{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:520px){.fams{grid-template-columns:minmax(0,1fr)}}
.fam{background:#fff;border:2px solid var(--ink);border-radius:18px;padding:16px;display:flex;flex-direction:column}
.fam svg{width:100%;max-width:240px;margin:0 auto 8px}
.fam h3{font-size:20px;margin-bottom:6px}.fam p{color:var(--sec);font-size:15.5px;flex:1}
.nrm{align-self:flex-start;font-size:13px;font-weight:600;color:var(--c);background:var(--ct);border-radius:999px;padding:3px 10px}
table.res{width:100%;border-collapse:collapse;font-size:15.5px}
table.res th,table.res td{padding:7px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
table.res td{font-variant-numeric:tabular-nums}
table.res thead th{background:var(--c);color:#fff}
table.res.dat{background:#fff;border:2px solid var(--ink);border-radius:16px;overflow:hidden;border-collapse:separate;border-spacing:0}
.small{font-size:13.5px;color:var(--sec)}
.stl{list-style:none;margin:28px 0 0;padding:0;display:grid;gap:18px}
.st{background:#fff;border:2px solid var(--ink);border-radius:20px;overflow:hidden}
.sth{display:flex;align-items:center;gap:14px;padding:14px 18px;background:var(--ct);border-bottom:2px solid var(--ink)}
.sth b{flex:none;display:inline-grid;place-items:center;width:40px;height:40px;border-radius:50%;background:var(--c);color:#fff;font-size:18px}
.sth h3{font-size:clamp(19px,2.2vw,24px)}
.stb{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0}
@media(max-width:980px){.stb{grid-template-columns:minmax(0,1fr)}}
.stb>div{padding:14px 18px;border-right:1px solid var(--line)}
.stb>div:last-of-type{border-right:0}
@media(max-width:980px){.stb>div{border-right:0;border-bottom:1px solid var(--line)}}
.stb span{display:block;font-size:12.5px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--c);margin-bottom:6px}
.stb p{font-size:15.5px;color:var(--sec);margin:0 0 8px}
.stb b{color:var(--ink)}
.eq{font:500 15px/1.5 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace!important;color:var(--ink)!important;background:#FAF7F3;border:1px solid var(--line);border-radius:10px;padding:7px 10px;overflow-x:auto}
.app{background:#FBF5F2}
.vig{grid-column:1/-1;margin:0;padding:10px 18px 14px;font-size:15px;color:var(--sec);border-top:1px dashed var(--line)}
.vig b{color:var(--c)}
.lst{padding-left:1.1em;margin:0;color:var(--sec)}.lst li{margin:6px 0}.lst strong{color:var(--ink)}
.cols3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:20px}
@media(max-width:900px){.cols3{grid-template-columns:minmax(0,1fr)}}
.card{background:#fff;border:2px solid var(--ink);border-radius:18px;padding:16px 18px}
.card h3{font-size:20px;margin-bottom:8px;color:var(--c)}
.tl{list-style:none;padding:0;margin:0;border-left:3px solid var(--c)}
.tl li{padding:0 0 12px 16px;position:relative}
.tl li::before{content:"";position:absolute;left:-8px;top:7px;width:13px;height:13px;border-radius:50%;background:var(--c)}
.tl b{color:var(--c)}.tl p{margin:2px 0 0}
.tl sup{font-size:11px}
.more{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:14px;margin-top:10px}
.card.c{text-decoration:none;border-top:8px solid var(--c)}
.card.c span{display:block;font-size:13px;font-weight:600;color:var(--c);text-transform:uppercase;letter-spacing:.06em}
.card.c:hover{background:var(--ct)}
.dark{background:var(--ink);color:#EEF1F3}
.dark .kick{color:#E8A58F}
.ask{font-size:clamp(20px,2.4vw,26px);font-weight:500;max-width:34em;color:#EEF1F3}
.cta{display:inline-flex;margin-top:14px;background:#fff;color:var(--ink);text-decoration:none;font-weight:600;padding:14px 22px;border-radius:999px;box-shadow:0 6px 0 -2px var(--gold)}
footer{padding:40px 0 56px;color:var(--sec);font-size:15px}
footer h2{font-size:22px;color:var(--ink);margin-bottom:12px}
footer ol{padding-left:1.2em;margin:0 0 18px;max-width:64em}
footer li{margin:5px 0}
/* dessin */
.dr{fill:none;stroke:var(--ink);stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.thin{fill:none;stroke:var(--sec);stroke-width:1.2}
.arrow{fill:var(--ink)}
.shell{fill:#FBF7F3;stroke:var(--ink);stroke-width:2.4}
.ts{fill:var(--sec);stroke:var(--ink);stroke-width:1.5}
.tubes path{stroke:var(--blue);stroke-width:3;fill:none;stroke-linecap:round}
.baf path{stroke:var(--ink);stroke-width:3;fill:none}
.flowh{fill:none;stroke:var(--c);stroke-width:3;stroke-linecap:round;stroke-dasharray:10 10;animation:flow 1.6s linear infinite}
.flowt2{fill:none;stroke:var(--blue);stroke-width:3;stroke-linecap:round;stroke-dasharray:10 10;animation:flow 1.6s linear infinite reverse}
.flowa{fill:none;stroke:var(--sec);stroke-width:2;stroke-dasharray:6 8;animation:flow 1.2s linear infinite reverse}
.tube1{fill:#E3ECF5;stroke:var(--blue);stroke-width:2}
.plc{fill:#E3ECF5;stroke:var(--blue);stroke-width:1.5}.plh{fill:var(--ct);stroke:var(--c);stroke-width:1.5}
@keyframes flow{to{stroke-dashoffset:-40}}
.hand{font:400 19px Kalam,cursive;fill:var(--ink)}
.handc{font:400 18px Kalam,cursive;fill:var(--blue)}
.handm{font:400 18px Kalam,cursive;fill:var(--c)}
.lbl{font:500 13px Fredoka,sans-serif;fill:var(--sec)}
.lblb{font:600 14px Fredoka,sans-serif;fill:var(--ink)}
.line{fill:none;stroke:var(--blue);stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.lineh{fill:none;stroke:var(--c);stroke-width:2.6}
.sym{fill:#fff;stroke:var(--ink);stroke-width:2.4}
.hx{fill:#fff;stroke:var(--ink);stroke-width:2.4}
.hot{fill:none;stroke:var(--c);stroke-width:3.2;stroke-linecap:round}
.cold{fill:none;stroke:var(--blue);stroke-width:3.2;stroke-linecap:round}
.d{stroke-dasharray:1;stroke-dashoffset:1;animation:draw 1.6s var(--ease) forwards}
@keyframes draw{to{stroke-dashoffset:0}}
.zh{fill:var(--ct)}.zc{fill:#E3ECF5}.zf{fill:#D9CBB8}.zw{fill:#9AA4AE}
.tubec{fill:#E3ECF5;stroke:var(--ink);stroke-width:2}
.dim{fill:none;stroke:var(--c);stroke-width:2}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.d{stroke-dashoffset:0}}
'''

if __name__ == '__main__':
    os.makedirs(DIR, exist_ok=True); os.makedirs('public/en/procedes/echangeurs-de-chaleur', exist_ok=True)
    open(f'{DIR}/index.html', 'w', encoding='utf-8').write(build('fr'))
    open('public/en/procedes/echangeurs-de-chaleur/index.html', 'w', encoding='utf-8').write(build('en'))
    print('ok : page française et page anglaise écrites')
