#!/usr/bin/env python3
"""Rubrique « L'impression 3D » de la page Mécanique (FR et EN).

Idempotent : remplace le bloc <!--IMPRESSION3D-->…<!--/IMPRESSION3D--> s'il existe,
sinon l'insère avant le pied de page. Ajoute aussi les entrées du sommaire (nav.scroll)
et complète la phrase d'accroche. À lancer avant menu.py et vivant.py (ou à tout moment :
ces deux scripts ne touchent pas au corps de la page).
Usage : python3 outils/impression3d.py
"""
import re
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent / 'public'
DEBUT, FIN = '<!--IMPRESSION3D-->', '<!--/IMPRESSION3D-->'

# Animation de la buse : 6 couches, une par seconde.
N = 6
def css():
    k = []
    for i in range(N):
        a, b = round(100 * i / N, 2), round(100 * (i + 1) / N, 2)
        k.append(f'@keyframes p3l{i}{{0%,{a}%{{transform:scaleX(0)}}{b}%,96%{{transform:scaleX(1)}}100%{{transform:scaleX(0)}}}}'
                 f'.p3d .l{i}{{animation:p3l{i} {N}s linear infinite}}')
    up = ''.join(f'{round(100*i/N,2)}%{{transform:translateY({-14*i}px)}}' for i in range(N))
    return ('<style id="impression3d">'
            '.p3d .lay{fill:var(--t);stroke:var(--ink);stroke-width:1.5;transform-box:fill-box;transform-origin:left center}'
            '.p3d .bed{fill:none;stroke:var(--ink);stroke-width:5}.p3d .noz{fill:#EEF1F3;stroke:var(--ink);stroke-width:3}'
            '.p3d .fil{fill:none;stroke:#C99A2E;stroke-width:4;stroke-linecap:round}.p3d .hotn{fill:#C99A2E}'
            '.p3d .dim{stroke:var(--ink);stroke-width:1.5;fill:none}.p3d .ar{fill:var(--ink)}'
            '.p3d .spec{fill:#fff;stroke:var(--ink);stroke-width:3}.p3d .str{stroke:var(--t);stroke-width:2.5}'
            '.p3d .crk{stroke:#A2492F;stroke-width:4;stroke-linecap:round;animation:p3c 2.4s ease-in-out infinite alternate}'
            '@keyframes p3c{from{stroke-dasharray:0 90}to{stroke-dasharray:90 0}}'
            '.p3d .pc{fill:#fff;stroke:var(--ink);stroke-width:2}.p3d .weld{fill:#C99A2E}'
            '.p3d .one{fill:var(--t);stroke:var(--ink);stroke-width:3}.p3d .chan{fill:none;stroke:#EEF1F3;stroke-width:3;stroke-dasharray:6 6;animation:p3f 1.2s linear infinite}'
            '@keyframes p3f{to{stroke-dashoffset:-24}}'
            f'.p3d .up{{animation:p3u {N}s step-end infinite}}@keyframes p3u{{{up}100%{{transform:translateY(0)}}}}'
            '.p3d .side{animation:p3s 1s linear infinite}@keyframes p3s{from{transform:translateX(0)}to{transform:translateX(200px)}}'
            + ''.join(k) +
            '.ph3d{margin:20px 0;background:#111418;border-radius:18px;overflow:hidden;max-width:820px}'
            '.ph3d img{display:block;width:100%;aspect-ratio:3/2;object-fit:cover;background:#2a303a}'
            '.ph3d figcaption{color:#EEF1F3;font-size:15px;padding:10px 16px 12px;line-height:1.45}'
            '.ph3d .cr{display:block;opacity:.7;font-size:13px}.ph3d .cr a{color:inherit}'
            '.vid3d{border:2px solid #111418;border-radius:16px;padding:14px 18px;margin:18px 0;max-width:780px;background:#EEF1F3}'
            '.vid3d b{display:block;margin-bottom:8px}.vid3d a{display:flex;gap:12px;align-items:center;color:#111418;font-weight:600;text-decoration:none;padding:8px 0;border-top:1px solid #cfd5dc}'
            '.vid3d a span{flex:none;width:34px;height:34px;border-radius:50%;background:#8A6200;color:#fff;display:grid;place-items:center;font-size:14px}'
            '.vid3d p{margin:8px 0 0;font-size:14px;color:var(--mute)}'
            '.at3d{background:#F4EAD0;border-left:6px solid #8A6200;border-radius:12px;padding:12px 18px;margin:18px 0;max-width:68ch}'
            '.at3d .pl3d a{display:inline-block;background:#111418;color:#fff;border-radius:999px;padding:9px 18px;text-decoration:none;margin:4px 0}'
            '.at3d b{color:#8A6200}.at3d p{margin:6px 0}.at3d ul{margin:6px 0}.at3d a{color:#111418;font-weight:600}'
            '@media (max-width:640px){.p3d svg .sm{font-size:18px}.p3d svg .lb{font-size:21px}.p3d svg .wide{display:none}}'
            '@media (prefers-reduced-motion:reduce){.p3d *{animation:none!important}}'
            '</style>')

def svg_buse(t):
    couches = ''.join(f'<rect class="lay l{i}" x="160" y="{186-14*i}" width="200" height="14"/>' for i in range(N))
    return f'''<figure class="dg p3d"><svg viewBox="0 0 520 250" role="img" aria-label="{t['buse_aria']}">
<line x1="120" y1="200" x2="400" y2="200" class="bed"/>{couches}
<g transform="translate(160,186)"><g class="up"><g class="side">
<path class="fil" d="M0,-60 C0,-90 -30,-100 -60,-120"/>
<path class="noz" d="M-16,-60 h32 v26 l-10,26 h-12 l-10,-26 z"/><path class="hotn" d="M-6,-8 h12 l-6,8 z"/>
</g></g></g>
<line x1="372" y1="186" x2="372" y2="200" class="dim"/><line x1="366" y1="186" x2="378" y2="186" class="dim"/><line x1="366" y1="200" x2="378" y2="200" class="dim"/>
<text x="384" y="198" class="sm">{t['buse_couche']}</text>
<text x="260" y="225" class="sm" text-anchor="middle">{t['buse_plateau']}</text>
<text x="30" y="34" class="sm">{t['buse_fil']}</text><text x="30" y="56" class="sm wide">{t['buse_chauffe']}</text>
<text x="260" y="246" class="lb" text-anchor="middle">{t['buse_titre']}</text>
</svg><figcaption>{t['buse_leg']}</figcaption></figure>'''

def svg_aniso(t):
    def eprouvette(x, vertical):
        s = f'<rect class="spec" x="{x}" y="50" width="70" height="150" rx="4"/>'
        if vertical:
            s += ''.join(f'<line class="str" x1="{x+10*j}" y1="52" x2="{x+10*j}" y2="198"/>' for j in range(1, 7))
        else:
            s += ''.join(f'<line class="str" x1="{x+2}" y1="{50+15*j}" x2="{x+68}" y2="{50+15*j}"/>' for j in range(1, 10))
            s += f'<line class="crk" x1="{x-10}" y1="125" x2="{x+80}" y2="125"/>'
        cx = x + 35
        s += (f'<line class="dim" x1="{cx}" y1="18" x2="{cx}" y2="46"/><path class="ar" d="M{cx-6},24 l6,-10 l6,10 z"/>'
              f'<line class="dim" x1="{cx}" y1="204" x2="{cx}" y2="230"/><path class="ar" d="M{cx-6},224 l6,10 l6,-10 z"/>')
        return s
    return f'''<figure class="dg p3d"><svg viewBox="0 0 520 280" role="img" aria-label="{t['an_aria']}">
{eprouvette(100, True)}{eprouvette(350, False)}
<text x="135" y="256" class="lb" text-anchor="middle">{t['an_a']}</text><text x="135" y="274" class="sm wide" text-anchor="middle">{t['an_a2']}</text>
<text x="385" y="256" class="lb" text-anchor="middle">{t['an_b']}</text><text x="385" y="274" class="sm hotx wide" text-anchor="middle" style="fill:#A2492F">{t['an_b2']}</text>
<text x="260" y="36" class="sm" text-anchor="middle">{t['an_effort']}</text>
</svg><figcaption>{t['an_leg']}</figcaption></figure>'''

def svg_leap(t):
    import random
    r = random.Random(7)
    pieces = ''
    for i in range(20):
        x, y = 30 + (i % 5) * 34 + r.randint(-4, 4), 40 + (i // 5) * 40 + r.randint(-4, 4)
        w, h = r.randint(16, 28), r.randint(12, 26)
        pieces += f'<rect class="pc" x="{x}" y="{y}" width="{w}" height="{h}" rx="3"/>'
        if i % 3 == 0:
            pieces += f'<circle class="weld" cx="{x+w}" cy="{y+h/2:.0f}" r="4"/>'
    return f'''<figure class="dg p3d"><svg viewBox="0 0 520 250" role="img" aria-label="{t['leap_aria']}">
{pieces}
<line x1="215" y1="110" x2="285" y2="110" class="dim" style="stroke-width:4"/><path class="ar" d="M282,100 l16,10 l-16,10 z"/>
<path class="one" d="M330,70 h90 a14,14 0 0 1 14,14 v20 l40,10 v22 l-40,10 v20 a14,14 0 0 1 -14,14 h-90 a14,14 0 0 1 -14,-14 v-82 a14,14 0 0 1 14,-14 z"/>
<path class="chan" d="M330,100 h80 q20,0 30,20 h30"/><path class="chan" d="M330,150 h80 q20,0 30,-20"/>
<text x="110" y="222" class="lb" text-anchor="middle">{t['leap_avant']}</text><text x="110" y="240" class="sm wide" text-anchor="middle">{t['leap_avant2']}</text>
<text x="395" y="222" class="lb" text-anchor="middle">{t['leap_apres']}</text><text x="395" y="240" class="sm wide" text-anchor="middle">{t['leap_apres2']}</text>
</svg><figcaption>{t['leap_leg']}</figcaption></figure>'''

# Photos réelles (Wikimedia Commons, licences libres), vérifiées à l'œil le 13/12/2026.
TH = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/'
PHOTOS = {
    'ferme': (TH + 'd/d5/3D_printer_farm_at_Hackerspace_Wroc%C5%82aw.jpg/1280px-3D_printer_farm_at_Hackerspace_Wroc%C5%82aw.jpg',
              'https://commons.wikimedia.org/wiki/File:3D_printer_farm_at_Hackerspace_Wroc%C5%82aw.jpg', 'Majabojarska', 'CC BY 4.0'),
    'laser': (TH + '5/55/FZU_3Dprinting_1.jpg/1280px-FZU_3Dprinting_1.jpg',
              'https://commons.wikimedia.org/wiki/File:FZU_3Dprinting_1.jpg', 'René Volfík', 'CC BY-SA 4.0'),
    'turbo': (TH + 'f/f1/Professional_MotorSport_World_Expo_2024%2C_Cologne_%28P1031209%29.jpg/1280px-Professional_MotorSport_World_Expo_2024%2C_Cologne_%28P1031209%29.jpg',
              'https://commons.wikimedia.org/wiki/File:Professional_MotorSport_World_Expo_2024,_Cologne_(P1031209).jpg', 'Matti Blume', 'CC BY-SA 4.0'),
    'eprouvettes': (TH + 'a/ab/FZU_3Dprinting_3.jpg/1280px-FZU_3Dprinting_3.jpg',
              'https://commons.wikimedia.org/wiki/File:FZU_3Dprinting_3.jpg', 'René Volfík', 'CC BY-SA 4.0'),
    'chambre': (TH + '1/1e/CFM56_Combustion_Chamber_Dome_Detail.JPG/1280px-CFM56_Combustion_Chamber_Dome_Detail.JPG',
              'https://commons.wikimedia.org/wiki/File:CFM56_Combustion_Chamber_Dome_Detail.JPG', 'Nubifer', 'CC BY-SA 3.0'),
}
def photo(cle, t):
    src, page, auteur, lic = PHOTOS[cle]
    leg, alt = t['ph_' + cle]
    return (f'<figure class="ph3d"><img src="{src}" alt="{alt}" loading="lazy" decoding="async">'
            f'<figcaption>{leg} <span class="cr">{t["ph_credit"]} <a href="{page}">{auteur}</a>, {lic}</span></figcaption></figure>')

def videos(t):
    return (f'<div class="vid3d"><b>{t["vid_titre"]}</b>'
            f'<a href="https://www.asme.org/engineering-topics/media/aerospace-defense/video-printing-high-performance-fuel-nozzle"><span>▶</span>{t["vid1"]}</a>'
            f'<a href="https://www.additivemanufacturing.media/articles/video-the-additive-nozzles-origin-story"><span>▶</span>{t["vid2"]}</a>'
            f'<p>{t["vid_note"]}</p></div>')

ATELIER = [('station-meteo-esp32', 'E1'), ('aspiration-atelier-automatique', 'M1'), ('bras-robot-smartphone', 'M3'), ('balance-connectee', 'M4')]
def atelier(t):
    liens = ''.join(f'<li><a href="/atelier/{slug}/">{t["at_" + code]}</a></li>' for slug, code in ATELIER)
    return (f'<div class="at3d"><b>{t["at_titre"]}</b><p>{t["at_intro"]}</p><ul>{liens}</ul>'
            f'<p class="pl3d"><a href="/mecanique/plans-impression-3d/">{t["plans"]}</a></p>'
            f'<p class="pl3d"><a href="{t["actu_url"]}">{t["actu"]}</a></p>'
            f'<p><a href="/atelier/">{t["at_tout"]}</a></p></div>')

FR = dict(
    actu="Actualités et salons de l'impression 3D", actu_url="/mecanique/impression-3d-actualites/",
    plans="Voir les plans cotés 2D et 3D des 4 pièces, avec les fichiers STL et STEP",
    nav1="L'impression 3D", nav2="La buse du moteur LEAP", section="L'impression 3D",
    lede_old="les marges de sécurité et les modifications non vérifiées.",
    lede_new="les marges de sécurité, les modifications non vérifiées et l'impression 3D.",
    meta1="Le concept du lundi", meta2="L'étude de cas du jeudi",
    t1="L'impression 3D : fabriquer couche par couche",
    buse_aria="Croquis animé d'une imprimante 3D à fil fondu qui dépose les couches une à une",
    buse_couche="couche 0,2 mm", buse_plateau="Plateau", buse_fil="Fil de plastique", buse_chauffe="poussé dans la buse chauffée",
    buse_titre="Le fil fondu, couche après couche",
    buse_leg="La buse trace une tranche, le plateau descend (ou la buse monte) d'une épaisseur de couche, et on recommence. Une pièce de 5 cm, c'est environ 250 passages.",
    an_aria="Deux éprouvettes imprimées tirées dans le même sens, l'une avec les couches dans le sens de l'effort, l'autre en travers",
    an_a="Couches dans le sens", an_a2="de l'effort : ça tient", an_b="Couches en travers", an_b2="ça s'ouvre entre deux couches",
    an_effort="Effort de traction",
    an_leg="Même matière, même forme, même effort : la pièce imprimée « à plat » ou « debout » ne résiste pas pareil. Le point faible, c'est la soudure entre deux couches.",
    leap_aria="Vingt petites pièces soudées remplacées par une seule pièce imprimée avec ses canaux internes",
    leap_avant="Avant", leap_avant2="20 pièces usinées puis soudées",
    leap_apres="Après", leap_apres2="1 pièce imprimée, canaux intégrés",
    leap_leg="Chaque point jaune est une soudure : autant d'endroits où une fuite ou une fissure peut naître. La pièce imprimée n'en a plus aucune.",
    t2="La buse de carburant du moteur LEAP",
)
FR['corps1'] = f'''<p>Pour fabriquer une pièce, on part en général d'un bloc de métal et on enlève de la matière : on tourne, on fraise, on perce. C'est la fabrication <strong>soustractive</strong>.</p>
<p>L'impression 3D fait l'inverse : elle <strong>ajoute</strong> la matière, couche après couche, à partir d'un fichier 3D. Les ingénieurs parlent de <strong>fabrication additive</strong>.</p>
@@ferme@@<h4><strong>Comment ça se passe ?</strong></h4>
<ol>
<li>On dessine la pièce en 3D sur ordinateur (CAO).</li>
<li>Un logiciel, le « trancheur », la découpe en centaines ou milliers de tranches très fines.</li>
<li>La machine fabrique la première tranche, monte d'un cran, fabrique la suivante… jusqu'à la dernière.</li>
</ol>
{svg_buse(FR)}
<h4><strong>Trois grandes familles</strong></h4>
<p>La norme internationale ISO/ASTM 52900 classe les procédés en sept familles. Trois suffisent pour s'y retrouver :</p>
<ul>
<li><strong>Le fil fondu</strong> : un fil de plastique est fondu et déposé par une buse chauffée, comme un pistolet à colle très précis. C'est l'imprimante de bureau : prototypes, gabarits et outillages d'atelier.</li>
<li><strong>La résine</strong> : une lumière ultraviolette durcit une résine liquide, tranche par tranche. Détails très fins : dentaire, bijouterie, maquettes.</li>
<li><strong>La poudre fondue au laser</strong> : un laser fond une fine couche de poudre (plastique ou métal), puis on étale la couche suivante. C'est celle de l'aéronautique, du médical et des pièces métalliques qui travaillent.</li>
</ul>
@@laser@@<h4><strong>Ce que ça change</strong></h4>
<ul class="ok">
<li>Des formes impossibles à usiner : canaux intérieurs, treillis légers, cavités fermées</li>
<li>Plusieurs pièces regroupées en une seule, donc moins de soudures et de boulons</li>
<li>Une pièce de rechange en quelques heures, sans moule ni outillage</li>
<li>Des petites séries rentables, et des pièces sur mesure</li>
</ul>
@@turbo@@<p class="warn">Le piège : une pièce imprimée n'est pas une pièce usinée dans la masse. Elle est souvent plus faible entre deux couches que le long des couches (on dit qu'elle est <strong>anisotrope</strong>), et elle peut contenir des petits trous (porosités) et une surface rugueuse, qui sont autant de départs de fissures de <a href="#p00">fatigue</a>.</p>
{svg_aniso(FR)}
@@eprouvettes@@
<p><strong>Comment les ingénieurs s'en protègent</strong> : on choisit l'orientation de la pièce dans la machine selon les efforts, on traite les pièces métalliques après impression (traitement thermique, compression à chaud pour refermer les porosités), on usine les surfaces qui travaillent, et on contrôle, par exemple au scanner à rayons X.</p>
@@atelier@@<p class="ask"><strong>Question :</strong> dans votre atelier, quelle pièce de rechange imprimeriez-vous en premier ? Et laquelle ne confieriez-vous jamais à une imprimante ?</p>
<p class="next">Jeudi : <a href="#p21">la petite pièce imprimée</a> qui a changé la fabrication des moteurs d'avion.</p>'''
FR['corps2'] = f'''<h4><strong>L'histoire</strong></h4>
<p>Dans un moteur d'avion, les buses d'injection pulvérisent le carburant dans la chambre de combustion. Le moteur LEAP, de CFM International (coentreprise de GE et Safran), en compte 19, et chacune doit supporter des températures qui peuvent atteindre environ 1 650 °C.</p>
@@chambre@@<h4><strong>Le problème</strong></h4>
<p>Le bout de la buse était un assemblage de 20 pièces fabriquées séparément puis soudées ensemble. Vingt pièces, c'est autant de soudures, de risques de fuite et d'heures de montage, pour une pièce grosse comme une noix.</p>
<h4><strong>La solution</strong></h4>
<p>GE a redessiné ce bout de buse pour l'imprimer d'un seul bloc par fusion laser de poudre métallique : plus de 3 000 couches, chacune de l'épaisseur d'un cheveu environ. Les canaux intérieurs qui guident le carburant sont fabriqués en même temps que la pièce.</p>
{svg_leap(FR)}
<h4><strong>Le résultat</strong></h4>
<ul>
<li>Une seule pièce au lieu de 20.</li>
<li>Environ 25 % plus légère, et cinq fois plus durable selon GE.</li>
<li>Environ 30 % moins chère à produire.</li>
<li>Une usine dédiée à Auburn (Alabama, États-Unis), avec plus de 40 imprimantes : 8 000 buses livrées en 2017, plus de 33 000 fin 2018.</li>
</ul>
<p>Rien de tout ça n'aurait volé sans la certification de l'autorité américaine de l'aviation (FAA) : une pièce imprimée qui part dans un moteur est jugée comme n'importe quelle pièce critique.</p>
<h4><strong>Ce qu'on en a appris</strong></h4>
<ul class="ok">
<li>L'impression 3D vaut le coup quand elle supprime des assemblages ou permet une forme impossible autrement</li>
<li>Moins de pièces, c'est moins de soudures, donc moins d'endroits où une fissure peut démarrer</li>
<li>Une pièce imprimée se qualifie comme les autres : essais, contrôles, certification</li>
</ul>
<p class="ask"><strong>À vous :</strong> dans vos installations, quel assemblage soudé ou boulonné pourrait-on remplacer par une seule pièce ?</p>
@@videos@@<div class="facts"><b>Faits vérifiés</b><ul><li>20 pièces soudées remplacées par une seule pièce imprimée, environ 25 % plus légère, cinq fois plus durable, 30 % moins chère (GE)</li><li>Plus de 3 000 couches de poudre métallique fondue au laser</li><li>19 buses par moteur LEAP, températures jusqu'à 3 000 °F (environ 1 650 °C)</li><li>Usine d'Auburn : plus de 40 imprimantes, 8 000 buses en 2017, plus de 33 000 fin 2018</li></ul>Sources : <a href="https://www.ge.com/news/reports/transformation-3d-walnut-sized-part-changed-way-ge-aviation-builds-jet-engines">GE Reports : la pièce grosse comme une noix</a> · <a href="https://fortune.com/2015/03/05/ge-engine-3d-printing/">Fortune : le moteur LEAP et l'impression 3D</a> · <a href="https://webstore.ansi.org/preview-pages/ISO/preview_ISO+ASTM+52900-2021.pdf">ISO/ASTM 52900 : terminologie de la fabrication additive</a></div>'''

EN = dict(
    actu="3D printing news and trade shows", actu_url="/en/mecanique/impression-3d-actualites/",
    plans="See the dimensioned 2D and 3D drawings of the 4 parts, with STL and STEP files (page in French)",
    nav1="3D printing", nav2="The LEAP engine fuel nozzle", section="3D printing",
    lede_old="safety margins and unchecked modifications.",
    lede_new="safety margins, unchecked modifications and 3D printing.",
    meta1="Monday's concept", meta2="Thursday's case study",
    t1="3D printing: building parts layer by layer",
    buse_aria="Animated sketch of a filament 3D printer laying down layers one by one",
    buse_couche="layer 0.2 mm", buse_plateau="Build plate", buse_fil="Plastic filament", buse_chauffe="pushed into the heated nozzle",
    buse_titre="Melted filament, layer after layer",
    buse_leg="The nozzle traces one slice, the plate drops (or the nozzle rises) by one layer thickness, and it starts again. A 5 cm part takes about 250 passes.",
    an_aria="Two printed test bars pulled in the same direction, one with layers along the load, the other across it",
    an_a="Layers along", an_a2="the load: it holds", an_b="Layers across", an_b2="it opens between two layers",
    an_effort="Tensile load",
    an_leg="Same material, same shape, same load: a part printed lying down or standing up does not have the same strength. The weak point is the bond between two layers.",
    leap_aria="Twenty small welded parts replaced by a single printed part with internal channels",
    leap_avant="Before", leap_avant2="20 machined parts, then welded",
    leap_apres="After", leap_apres2="1 printed part, built-in channels",
    leap_leg="Each yellow dot is a weld: a place where a leak or a crack can start. The printed part has none left.",
    t2="The LEAP engine fuel nozzle",
)
EN['corps1'] = f'''<p>To make a part, we usually start from a block of metal and remove material: turning, milling, drilling. That is <strong>subtractive</strong> manufacturing.</p>
<p>3D printing does the opposite: it <strong>adds</strong> material, layer after layer, from a 3D file. Engineers call it <strong>additive manufacturing</strong>.</p>
@@ferme@@<h4><strong>How does it work?</strong></h4>
<ol>
<li>The part is drawn in 3D on a computer (CAD).</li>
<li>Software called a “slicer” cuts it into hundreds or thousands of very thin slices.</li>
<li>The machine builds the first slice, moves up one step, builds the next… until the last one.</li>
</ol>
{svg_buse(EN)}
<h4><strong>Three main families</strong></h4>
<p>The international standard ISO/ASTM 52900 sorts the processes into seven families. Three are enough to find your way:</p>
<ul>
<li><strong>Melted filament</strong>: a plastic filament is melted and laid down by a heated nozzle, like a very precise glue gun. This is the desktop printer: prototypes, jigs and workshop tooling.</li>
<li><strong>Resin</strong>: ultraviolet light hardens a liquid resin, slice by slice. Very fine detail: dental work, jewellery, models.</li>
<li><strong>Laser-melted powder</strong>: a laser melts a thin layer of powder (plastic or metal), then the next layer is spread. This is the one used in aerospace, medicine and for metal parts under load.</li>
</ul>
@@laser@@<h4><strong>What it changes</strong></h4>
<ul class="ok">
<li>Shapes that cannot be machined: internal channels, light lattices, closed cavities</li>
<li>Several parts merged into one, so fewer welds and bolts</li>
<li>A spare part in a few hours, with no mould or tooling</li>
<li>Small batches that pay off, and custom-made parts</li>
</ul>
@@turbo@@<p class="warn">The trap: a printed part is not a part machined from solid. It is often weaker between two layers than along them (it is <strong>anisotropic</strong>), and it may contain tiny holes (porosity) and a rough surface, all of which are starting points for <a href="#p00">fatigue</a> cracks.</p>
{svg_aniso(EN)}
@@eprouvettes@@
<p><strong>How engineers protect against it</strong>: they choose the part's orientation in the machine according to the loads, treat metal parts after printing (heat treatment, hot pressing to close the pores), machine the working surfaces, and inspect, for example with an X-ray scanner.</p>
@@atelier@@<p class="ask"><strong>Question:</strong> in your workshop, which spare part would you print first? And which one would you never trust to a printer?</p>
<p class="next">Thursday: <a href="#p21">the small printed part</a> that changed the way aircraft engines are built.</p>'''
EN['corps2'] = f'''<h4><strong>The story</strong></h4>
<p>In an aircraft engine, fuel nozzles spray fuel into the combustion chamber. The LEAP engine, made by CFM International (a joint company of GE and Safran), has 19 of them, and each must withstand temperatures of up to about 1,650 °C.</p>
@@chambre@@<h4><strong>The problem</strong></h4>
<p>The nozzle tip was an assembly of 20 parts made separately and then welded together. Twenty parts means as many welds, leak risks and hours of assembly, for a part the size of a walnut.</p>
<h4><strong>The solution</strong></h4>
<p>GE redesigned the nozzle tip to print it in a single piece by laser-melting metal powder: more than 3,000 layers, each roughly the thickness of a human hair. The internal channels that guide the fuel are built at the same time as the part.</p>
{svg_leap(EN)}
<h4><strong>The result</strong></h4>
<ul>
<li>One part instead of 20.</li>
<li>About 25% lighter, and five times more durable according to GE.</li>
<li>About 30% cheaper to produce.</li>
<li>A dedicated plant in Auburn (Alabama, United States) with more than 40 printers: 8,000 nozzles delivered in 2017, more than 33,000 by late 2018.</li>
</ul>
<p>None of this would have flown without certification from the US aviation authority (FAA): a printed part that goes into an engine is judged like any other critical part.</p>
<h4><strong>What we learned</strong></h4>
<ul class="ok">
<li>3D printing pays off when it removes assemblies or makes possible a shape that could not be made otherwise</li>
<li>Fewer parts means fewer welds, so fewer places where a crack can start</li>
<li>A printed part is qualified like any other: tests, inspections, certification</li>
</ul>
<p class="ask"><strong>Your turn:</strong> in your plant, which welded or bolted assembly could be replaced by a single part?</p>
@@videos@@<div class="facts"><b>Verified facts</b><ul><li>20 welded parts replaced by a single printed part, about 25% lighter, five times more durable, 30% cheaper (GE)</li><li>More than 3,000 layers of laser-melted metal powder</li><li>19 nozzles per LEAP engine, temperatures up to 3,000 °F (about 1,650 °C)</li><li>Auburn plant: more than 40 printers, 8,000 nozzles in 2017, more than 33,000 by late 2018</li></ul>Sources: <a href="https://www.ge.com/news/reports/transformation-3d-walnut-sized-part-changed-way-ge-aviation-builds-jet-engines">GE Reports: the walnut-sized part</a> · <a href="https://fortune.com/2015/03/05/ge-engine-3d-printing/">Fortune: the LEAP engine and 3D printing</a> · <a href="https://webstore.ansi.org/preview-pages/ISO/preview_ISO+ASTM+52900-2021.pdf">ISO/ASTM 52900: additive manufacturing terminology</a></div>'''

FR.update(
    ph_credit="Photo :",
    ph_ferme=("Un vrai atelier d'impression à fil fondu : sept imprimantes Prusa alignées sur des étagères, au Hackerspace de Wrocław (Pologne).", "Étagères avec sept imprimantes 3D à fil fondu dans un atelier"),
    ph_laser=("Fusion laser sur lit de poudre en cours, vue par le hublot d'une imprimante métal TRUMPF TruPrint 1000 (Institut de physique de l'Académie des sciences tchèque, Prague).", "Pièces métalliques en cours d'impression vues à travers le hublot vert d'une imprimante laser"),
    ph_turbo=("Des prototypes de turbocompresseurs imprimés par fusion laser, encore sur leur plateau, avec les supports qui les tenaient pendant l'impression (salon Professional MotorSport World Expo, Cologne, 2024).", "Deux carters de turbocompresseur en métal imprimés, posés sur leur plateau de fabrication"),
    ph_eprouvettes=("Des éprouvettes en métal tout juste sorties de l'imprimante, encore dans leur poudre. Ces formes « en os » servent aux essais de traction : on les casse pour mesurer la vraie résistance du métal imprimé.", "Éprouvettes de traction en métal imprimées, debout dans la poudre"),
    ph_chambre=("Le fond de la chambre de combustion d'un CFM56-3, l'ancêtre du LEAP : chaque buse de carburant vient se loger au centre d'une de ces coupelles.", "Coupelles de buses de carburant dans le fond d'une chambre de combustion de réacteur"),
    at_titre="Passer à la pratique : l'atelier",
    at_intro="Plusieurs projets de l'atelier Core & Nexus utilisent des pièces imprimées en 3D, avec leur électronique Arduino ou ESP32 :",
    at_E1="E1 · La station météo ESP32 : le boîtier imprimé",
    at_M1="M1 · L'aspiration d'atelier qui démarre toute seule : supports de servos et raccords de vannes",
    at_M3="M3 · Le bras robot piloté au smartphone : les pièces du bras",
    at_M4="M4 · La balance connectée : le plateau",
    at_tout="Voir les 8 projets de l'atelier",
    vid_titre="À voir (vidéos en anglais)",
    vid1="Imprimer une buse de carburant haute performance : les ingénieurs de GE expliquent leur pièce (ASME, 2013)",
    vid2="L'histoire de la buse imprimée racontée par GE Aviation",
    vid_note="Deux vidéos courtes, avec les ingénieurs qui ont conçu la pièce.",
)
EN.update(
    ph_credit="Photo:",
    ph_ferme=("A real filament printing workshop: seven Prusa printers lined up on shelves at Hackerspace Wrocław (Poland).", "Shelves with seven filament 3D printers in a workshop"),
    ph_laser=("Laser powder bed fusion in progress, seen through the window of a TRUMPF TruPrint 1000 metal printer (Institute of Physics of the Czech Academy of Sciences, Prague).", "Metal parts being printed, seen through the green window of a laser printer"),
    ph_turbo=("Prototype turbochargers made by laser melting, still on their build plate with the supports that held them during printing (Professional MotorSport World Expo, Cologne, 2024).", "Two printed metal turbocharger housings sitting on their build plate"),
    ph_eprouvettes=("Metal test bars fresh out of the printer, still in their powder. These “dog-bone” shapes are used for tensile tests: they are pulled apart to measure the real strength of the printed metal.", "Printed metal tensile test bars standing in powder"),
    ph_chambre=("The dome of a CFM56-3 combustion chamber, the LEAP's predecessor: each fuel nozzle fits into the centre of one of these cups.", "Fuel nozzle cups in the dome of a jet engine combustion chamber"),
    at_titre="Put it into practice: the workshop",
    at_intro="Several Core & Nexus workshop projects use 3D-printed parts together with their Arduino or ESP32 electronics (pages in French):",
    at_E1="E1 · The ESP32 weather station: the printed enclosure",
    at_M1="M1 · The workshop dust extraction that starts by itself: servo mounts and valve fittings",
    at_M3="M3 · The smartphone-controlled robot arm: the arm parts",
    at_M4="M4 · The connected scale: the platform",
    at_tout="See all 8 workshop projects",
    vid_titre="Watch",
    vid1="Printing a high-performance fuel nozzle: GE engineers explain their part (ASME, 2013)",
    vid2="The printed nozzle's origin story, told by GE Aviation",
    vid_note="Two short videos with the engineers who designed the part.",
)

def remplir(html, t):
    html = html.replace('@@videos@@', videos(t)).replace('@@atelier@@', atelier(t))
    return re.sub(r'@@(\w+)@@', lambda m: photo(m.group(1), t), html)

def bloc(t):
    return remplir(f'{DEBUT}{css()}<section class="band" id="s3"><div class="wrap"><div class="week"><h2>{t["section"]}</h2></div><div class="line">'
            f'<article id="p20"><p class="meta">{t["meta1"]}</p><h3>{t["t1"]}</h3>\n{t["corps1"]}</article>'
            f'<article id="p21"><p class="meta">{t["meta2"]}</p><h3>{t["t2"]}</h3>\n{t["corps2"]}</article>'
            f'</div></div></section>{FIN}\n', t)

def insecables(html):
    """Espaces insécables dans le texte (pas dans les balises) : 1 650, 25 %, 650 °C, « ? » et « : »."""
    def txt(m):
        x = re.sub(r'(\d) (?=\d{3}\b|%|°)', '\\1\u00a0', m.group(0))
        return re.sub(r' (?=[?!;:»])', '\u00a0', x)
    return re.sub(r'>[^<]+<', txt, html)

def traiter(chemin, t):
    h = chemin.read_text(encoding='utf-8')
    B = insecables(bloc(t)) if t is FR else bloc(t)
    if DEBUT in h:
        h = re.sub(re.escape(DEBUT) + '.*?' + re.escape(FIN) + r'\n?', lambda m: B, h, flags=re.S)
    else:
        i = h.index('<footer class="band">')
        h = h[:i] + B + h[i:]
    nav = f'<a href="#p20">{t["nav1"]}</a><a href="#p21">{t["nav2"]}</a>'
    if 'href="#p20"' not in h.split('</nav>', 1)[0]:
        j = h.index('</nav>', h.index('<nav class="scroll"'))
        h = h[:j] + nav + h[j:]
    h = h.replace(t['lede_old'], t['lede_new'])
    chemin.write_text(h, encoding='utf-8')
    print('ok', chemin.relative_to(RACINE.parent))

traiter(RACINE / 'mecanique' / 'index.html', FR)
traiter(RACINE / 'en' / 'mecanique' / 'index.html', EN)
