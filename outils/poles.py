"""Génère les pages des pôles (public/poles/). Lancer depuis la racine : python3 outils/poles.py
Données : outils/donnees_poles.py (pôles, thèmes, sujets Notion, articles) et public/data/une.json (article à la une).
Besoin : pip install cairosvg, et les polices de public/fonts installées (images d'aperçu)."""
import os, sys, html, cairosvg
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, ROOT)
from donnees_poles import POLES, THEMES, SUJETS, CAL
from rubriques import R as RUBS
os.chdir(ROOT)
BASE = "https://core-nexus-tkzi.onrender.com"
E = lambda s: html.escape(s, quote=True)
ICON = {r[0]: r[6] for r in RUBS}
ICON.update({'mecanique': ICON['genie-civil'], 'procedes': ICON['thermodynamique'], 'electricite': ICON['instrumentation'], 'informatique': ICON['outils-numeriques']})
POLE_ICON = {1: 'genie-civil', 2: 'thermodynamique', 3: 'instrumentation', 4: 'intelligence-artificielle', 5: 'hse', 6: 'strategie', 7: 'architecture-bioclimatique'}
INK, BG, SEC, G1, G2 = "#111418", "#EEF1F3", "#45505B", "#E2E7EB", "#D3DAE0"
LOGO = os.path.abspath('public/logo.png')
def og_png(path, kicker, title, col):
    lines, cur = [], ""
    for w in title.split():
        if len(cur + " " + w) > 24: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    lines.append(cur); lines = lines[:3]
    fs = 84 if len(lines) == 1 else 70
    y0 = 330 - (len(lines)-1)*fs*0.55
    t = "".join(f'<text x="80" y="{y0+i*fs*1.12:.0f}" font-family="Fredoka Light, Fredoka" font-weight="600" font-size="{fs}" fill="{INK}">{html.escape(l)}</text>' for i, l in enumerate(lines))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="630" viewBox="0 0 1200 630">
<defs><pattern id="a" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{G1}"/></pattern>
<pattern id="b" width="120" height="120" patternUnits="userSpaceOnUse"><path d="M120 0H0V120" fill="none" stroke="{G2}" stroke-width="1.4"/></pattern></defs>
<rect width="1200" height="630" fill="{BG}"/><rect width="1200" height="630" fill="url(#a)"/><rect width="1200" height="630" fill="url(#b)"/>
<rect x="0" y="0" width="1200" height="14" fill="{col}"/>
<rect x="28" y="28" width="1144" height="574" fill="none" stroke="{INK}" stroke-opacity=".55" stroke-width="2.6" stroke-dasharray="2 9" stroke-linecap="round"/>
<image x="80" y="66" width="76" height="76" xlink:href="file://{LOGO}"/>
<text x="176" y="104" font-family="Fredoka Light, Fredoka" font-weight="700" font-size="34" fill="{INK}">Core &amp; Nexus</text>
<text x="176" y="134" font-family="Fredoka Light, Fredoka" font-weight="600" font-size="18" letter-spacing="2" fill="{SEC}">ENGINEERING COMMUNITY</text>
<text x="80" y="{y0-fs*0.95:.0f}" font-family="Fredoka Light, Fredoka" font-weight="600" font-size="28" letter-spacing="3" fill="{col}">{html.escape(kicker.upper())}</text>
{t}
<path d="M80 540H1120" stroke="#C3CBD2" stroke-width="2"/>
<text x="80" y="580" font-family="Fredoka Light, Fredoka" font-weight="500" font-size="26" fill="{SEC}">L'ingénierie expliquée simplement</text>
</svg>'''
    cairosvg.svg2png(bytestring=svg.encode(), write_to=path, unsafe=True)

def meta(slug, title, desc):
    return (f'<meta name="description" content="{E(desc)}">\n<link rel="icon" href="/logo.png">\n'
            f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="Core &amp; Nexus">\n'
            f'<meta property="og:locale" content="fr_FR">\n<meta property="og:title" content="{E(title)}">\n'
            f'<meta property="og:description" content="{E(desc)}">\n<meta property="og:url" content="{BASE}/{slug}/">\n'
            f'<meta property="og:image" content="{BASE}/{slug}/apercu.png">\n<meta property="og:image:width" content="1200">\n'
            f'<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="{E(title)}">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n')

CSS = """@font-face{font-family:Fredoka;src:url(/fonts/Fredoka-400.ttf);font-weight:400}@font-face{font-family:Fredoka;src:url(/fonts/Fredoka-600.ttf);font-weight:600}
*{box-sizing:border-box}body{margin:0;background:#fff;color:#111418;font:17px/1.6 Fredoka,system-ui,sans-serif}
a:focus-visible{outline:3px solid var(--c);outline-offset:2px}
.cnbar{display:flex;align-items:center;gap:12px;padding:12px max(5vw,16px);background:#EEF1F3;border-bottom:2px solid #111418;font-weight:600}
.cnbar a{color:#111418;text-decoration:none;display:flex;align-items:center;gap:10px}.cnbar img{width:34px;height:34px;border-radius:50%}
.cnbar .j{margin-left:auto;background:#111418;color:#fff;padding:9px 16px;border-radius:999px;font-size:15px}
.w{max-width:1000px;margin:0 auto}
header{background-color:var(--ct);background-image:linear-gradient(rgba(17,20,24,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(17,20,24,.06) 1px,transparent 1px);background-size:24px 24px;padding:clamp(40px,7vw,84px) max(5vw,16px);border-bottom:8px solid var(--c)}
.ic{width:84px;height:84px;border-radius:20px;background:var(--c);display:grid;place-items:center;margin-bottom:20px}
.ic svg{width:50px;height:50px;fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}.ic .f{fill:#fff}
.k{display:inline-block;font-weight:600;font-size:13px;letter-spacing:.1em;text-transform:uppercase;padding:5px 12px;border-radius:999px;background:#fff;color:var(--c)}
h1{font-weight:600;font-size:clamp(36px,6vw,60px);line-height:1.05;margin:16px 0 12px}header p{font-size:20px;color:#2c333b;margin:0;max-width:34em}
main{padding:clamp(36px,6vw,70px) max(5vw,16px)}h2{font-weight:600;font-size:28px;margin:0 0 18px}
section{margin:0 0 44px}
.themes{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.th{display:flex;flex-direction:column;gap:8px;border:2px solid #111418;border-radius:18px;padding:18px;text-decoration:none;color:#111418;background:#fff;transition:transform .25s,box-shadow .25s}
.th:hover{transform:translateY(-4px);box-shadow:0 8px 0 -2px var(--c)}
.th .ti{width:52px;height:52px;border-radius:14px;background:var(--ct);display:grid;place-items:center}
.th .ti svg{width:32px;height:32px;fill:none;stroke:var(--c);stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}.th .ti .f{fill:var(--c)}
.th b{font-size:21px;line-height:1.2}.th span{color:#45505B;font-size:15.5px}
.th em{align-self:flex-start;font-style:normal;font-weight:600;font-size:12px;letter-spacing:.06em;text-transform:uppercase;padding:3px 10px;border-radius:999px;background:var(--ct);color:var(--c)}
.th em.on{background:var(--c);color:#fff}.th small{color:#45505B;font-size:14px;margin-top:auto}
.cal{background:var(--ct);border-radius:22px;padding:22px clamp(18px,3vw,30px)}
.cal ol{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.cal li a{display:grid;grid-template-columns:130px 1fr;gap:4px 14px;align-items:baseline;background:#fff;border-radius:14px;padding:12px 16px;text-decoration:none;color:#111418;border-left:6px solid var(--c)}
.cal li a:hover{box-shadow:0 4px 0 -1px var(--c)}
.cal .d{font-weight:600;color:var(--c)}.cal .t{font-size:14px;color:#45505B;grid-column:2}
@media(max-width:560px){.cal li a{grid-template-columns:1fr}.cal .t{grid-column:1}}
.cal p{margin:12px 0 0;color:#45505B;font-size:15px}
.others{display:flex;flex-wrap:wrap;gap:10px}
.others a{padding:9px 16px;border-radius:999px;text-decoration:none;font-weight:600;font-size:15px;color:#111418;border:2px solid var(--oc);background:#fff}
.others a:hover{background:var(--oc);color:#fff}
.b{display:inline-flex;margin:8px 12px 0 0;padding:14px 22px;border-radius:999px;border:2px solid #111418;text-decoration:none;font-weight:600;color:#111418}
.b.i{background:#111418;color:#fff}.b:hover{border-color:var(--c)}
footer{border-top:6px solid transparent;border-image:linear-gradient(90deg,#2F5D8A 0 16.6%,#A2492F 0 33.3%,#8A6200 0 50%,#2A7262 0 66.6%,#6E6A1F 0 83.3%,#6B4C8A 0) 1;padding:26px max(5vw,16px);color:#45505B;font-size:15px}"""
BAR = '<div class="cnbar"><a href="/"><img src="/logo.png" alt="">Core &amp; Nexus</a><a class="j" href="/#rejoindre">Rejoindre le groupe</a></div>'
FOOT = '<footer><div class="w"><b>Core &amp; Nexus</b> · Engineering Community · <a href="/" style="color:inherit">Accueil</a> · <a href="/poles/" style="color:inherit">Tous les pôles</a></div></footer>'

# rubrique « L'impression 3D » de la page Mécanique : carte visible dans la page du pôle 01
CARTE_3D = ('<a class="th" href="/mecanique/#p20"><span class="ti"><svg viewBox="0 0 48 48"><path d="M8 8h32M12 8v28M36 8v28M8 40h32M18 14h12l-3 6h-6zM24 20v4M16 34h16M18 30h12"/></svg></span>'
            '<b>Impression 3D</b><em class="on">En ligne</em><span>Fabriquer couche par couche : les procédés, la buse du moteur LEAP, et des pièces à imprimer pour les projets de l\'atelier.</span>'
            '<small>Rubrique de la page Mécanique</small></a>')

CARTE_GC = ('<a class="th" href="/genie-civil/plans-cotes/"><span class="ti"><svg viewBox="0 0 48 48"><path d="M6 40h36M10 40V14h28v26M10 22h28M18 14v26M30 14v26M6 8h36"/></svg></span>'
            '<b>Plans cotés de génie civil</b><em class="on">En ligne</em><span>Coffrage et ferraillage du R+2 : poutre, poteau, semelle et plancher, en 2D et en 3D.</span>'
            '<small>Rubrique Génie civil et structures</small></a>')
CARTE_ROGERS = ('<a class="th" href="/genie-civil/galerie-rogers/"><span class="ti"><svg viewBox="0 0 48 48"><path d="M3 14h42v9H3zM3 23l7-9 7 9 7-9 7 9 7-9 7 9M17 23v17M5 23v17M2 40h20"/></svg></span><b>Galerie Rogers : 27 m dans le vide</b><em class="on">En ligne</em><span>Pourquoi ce bâtiment suspendu ne bascule pas : simulateur, treillis animé et maquette 3D à faire tourner.</span><small>Étude de cas · Génie civil et structures</small></a>')

# étude de cas « 27 mètres dans le vide » (outils/galerie_rogers.py) : carte visible dans les pôles 01 et 07
CARTE_GAL = ('<a class="th" href="/genie-civil/galerie-richard-rogers/"><span class="ti"><svg viewBox="0 0 48 48"><path d="M4 12h38v12H12zM12 24V12M12 24l10-12v12l10-12v12l10-12M12 24l-4 10h8zM4 12v24M2 36h16c10 0 16 4 28 8"/></svg></span>'
            '<b>La galerie Rogers en 3D, pas à pas</b><em class="on">En ligne</em><span>Une 3D complète à faire tourner, une coupe qui calcule les efforts en direct et le montage étape par étape.</span>'
            '<small>Étude de cas · Génie civil et architecture</small></a>')

# étude de cas « À 36 mètres sous l'eau » (page écrite à la main, FR et EN) : carte visible dans le pôle 01
CARTE_TPL = ('<a class="th" href="/genie-civil/template-offshore/"><span class="ti"><svg viewBox="0 0 48 48"><path d="M4 8c4 0 4 3 8 3s4-3 8-3 4 3 8 3 4-3 8-3 4 3 8 3M12 16v26M36 16v26M6 28h36M6 34h36M12 28l12 6 12-6"/></svg></span>'
            '<b>À 36 mètres sous l\'eau</b><em class="on">En ligne</em><span>Un template offshore : le film de la démarche, une vague à régler et un goujon à serrer.</span>'
            '<small>Étude de cas · Génie civil et structures</small></a>')

# réponse à une question du groupe (outils/normes_offshore.py, FR) : carte visible dans le pôle 01
CARTE_NORMES = ('<a class="th" href="/genie-civil/normes-offshore/"><span class="ti"><svg viewBox="0 0 48 48"><path d="M10 6h20l8 8v28H10zM30 6v8h8M16 22h16M16 29h16M16 36h9"/></svg></span>'
            '<b>Quelles normes pour une structure en mer ?</b><em class="on">En ligne</em><span>API, DNV, NORSOK, ASME : qui les impose, et lesquelles s\'appliquent à un template, phase par phase.</span>'
            '<small>Question du groupe · Génie civil et structures</small></a>')

# dix études de cas (outils/projets.py) : carte visible dans le pôle 01
CARTE_PRJ = ('<a class="th" href="/projets/"><span class="ti"><svg viewBox="0 0 48 48"><path d="M6 10h14v12H6zM28 10h14v12H28zM6 28h14v12H6zM28 28h14v12H28z"/></svg></span>'
            '<b>Dix projets expliqués</b><em class="on">En ligne</em><span>Un transformateur à lever, un toit qui veut s\'envoler, un tuyau au soleil : un petit calcul à régler sur chaque page.</span>'
            '<small>Études de cas · Génie civil et structures</small></a>')

def themecard(t):
    name, desc, st = THEMES[t]
    n = len(SUJETS.get(t, []))
    on = 'on' if st != 'Bientôt' else ''
    sub = f'<small>{n} sujet{"s" if n > 1 else ""} proposé{"s" if n > 1 else ""} au catalogue</small>' if n else ''
    extra = ''
    return (f'<a class="th" href="/{t}/"><span class="ti"><svg viewBox="0 0 48 48">{ICON[t]}</svg></span>'
            f'<b>{html.escape(name)}</b><em class="{on}">{st}</em><span>{html.escape(desc)}</span>{sub}</a>')

os.makedirs('public/poles', exist_ok=True)
for n, slug, name, c, t, d, ths in POLES:
    os.makedirs(f'public/poles/{slug}', exist_ok=True)
    if not os.path.exists(f'public/poles/{slug}/apercu.png'): og_png(f'public/poles/{slug}/apercu.png', f'Pôle {n:02d}', name, c)
    cards = "".join(themecard(x) + (CARTE_3D if x == 'mecanique' else '') + (CARTE_PRJ + CARTE_TPL + CARTE_NORMES + CARTE_GC + CARTE_ROGERS + CARTE_GAL if x == 'genie-civil' else '') for x in ths)
    if n == 7: cards = CARTE_GAL + cards
    import json as _jc
    _cs = [x for x in _jc.load(open('public/data/concepts.json', encoding='utf-8')) if x['pole'] == n]
    ccards = "".join(f'<a class="th" href="/concepts/{x["slug"]}/"><em class="on">{"Dimensionnement" if x["mode"] == "dim" else "Méthode de choix"}</em><b>{html.escape(x["titre"])}</b><span>{html.escape(x["sous"])}</span></a>' for x in _cs)
    csec = f'<section><h2>Les concepts clés du pôle</h2><div class="themes">{ccards}</div><p style="margin:14px 0 0"><a href="/concepts/" style="color:var(--c);font-weight:600">Tous les concepts clés</a></p></section>' if _cs else ''
    import json as _j
    une=[c for c in _j.load(open('public/data/une.json',encoding='utf-8'))['semaine'] if c['pole']==n]
    items = [x for x in CAL if x[3] == n]
    li = "".join(f'<li><a href="/actu/{c["slug"]}/"><span class="d">À la une</span><span>{html.escape(c["titre"])}</span><span class="t">L\'actu de la semaine</span></a></li>' for c in une)
    li += "".join(f'<li><a href="/{u}"><span class="d">{html.escape(typ)}</span><span>{html.escape(title)}</span></a></li>' for _, dl, typ, _, title, u in items)
    # série « Concevoir un R+2 » : épisodes publiés du pôle (outils/serie_r2.py)
    if n in (1, 2, 3, 7):  # sommaire de la série, visible dans les pôles concernés
        li += '<li><a href="/serie-r-plus-2/"><span class="d">Série R+2</span><span>Concevoir un R+2 : le sommaire de la série</span><span class="t">Un épisode par semaine</span></a></li>'
    # rubrique « Atelier » : projets pratiques Arduino / ESP32 du pôle (outils/atelier.py)
    from donnees_atelier import PROJETS as _AT, PARTIES as _AP
    li += "".join(f'<li><a href="/atelier/{a["slug"]}/"><span class="d">Atelier {a["code"]}</span><span>{html.escape(a["titre"])}</span><span class="t">Projet pratique · {html.escape(a["niveau"])}</span></a></li>' for a in _AT if a['pole'] == n)
    if any(a['pole'] == n for a in _AT):
        li += '<li><a href="/atelier/"><span class="d">L\'atelier</span><span>Tous les projets pratiques Arduino et ESP32</span><span class="t">Électronique et mécanique</span></a></li>'
    try:
        from serie_r2 import EPISODES as _SE
        _pub = _j.load(open('a-paraitre/serie-r-plus-2/publies.json', encoding='utf-8'))
        li += "".join(f'<li><a href="/serie-r-plus-2/{sl}/"><span class="d">Série R+2 · épisode {k}</span><span>{html.escape(tt)}</span></a></li>' for k, sl, pp, tt, _q in _SE if pp == n and k in _pub)
    except FileNotFoundError:
        pass
    cal = f'<section class="cal"><h2>Les articles du pôle</h2><ol>{li}</ol><p>L\'actu de la semaine, puis les concepts et les études de cas déjà sur le site.</p></section>' if li else '<section class="cal"><h2>Les articles du pôle</h2><p style="margin:0">Les sujets proposés arriveront au fil des semaines.</p></section>'
    others = "".join(f'<a style="--oc:{o[3]}" href="/poles/{o[1]}/">{o[0]:02d} · {html.escape(o[2])}</a>' for o in POLES if o[0] != n)
    title = f"{name} · Core & Nexus"
    desc = f"Pôle {n:02d} de Core & Nexus : {d}"
    pg = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{E(title)}</title>
{meta('poles/'+slug, title, desc)}<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="{c}">
<style>:root{{--c:{c};--ct:{t}}}{CSS}</style></head><body>
{BAR}
<header><div class="w"><div class="ic"><svg viewBox="0 0 48 48">{ICON[POLE_ICON[n]]}</svg></div><span class="k">Pôle {n:02d}</span><h1>{html.escape(name)}</h1><p>{html.escape(d)}</p></div></header>
<main><div class="w">
<section><h2>Les thèmes du pôle</h2><div class="themes">{cards}</div></section>
{csec}
{cal}
<section><h2>Les autres pôles</h2><div class="others">{others}</div></section>
<a class="b i" href="/#rejoindre">Rejoindre le groupe</a><a class="b" href="/">Retour à l'accueil</a>
</div></main>
{FOOT}
</body></html>"""
    open(f'public/poles/{slug}/index.html', 'w', encoding='utf-8').write(pg)

# index des pôles
if not os.path.exists('public/poles/apercu.png'): og_png('public/poles/apercu.png', 'Les sept pôles', 'Sept pôles, une même curiosité', '#8A6200')
tiles = "".join(f'<a class="th" style="--c:{c};--ct:{t}" href="/poles/{s}/"><span class="ti"><svg viewBox="0 0 48 48">{ICON[POLE_ICON[n]]}</svg></span><em class="on">Pôle {n:02d}</em><b>{html.escape(nm)}</b><span>{html.escape(d)}</span><small>{len(ths)} thème{"s" if len(ths)>1 else ""} : {html.escape(", ".join(THEMES[x][0] for x in ths))}</small></a>' for n, s, nm, c, t, d, ths in POLES)
title = "Les sept pôles · Core & Nexus"; desc = "Les sept pôles de Core & Nexus et leurs dix-huit thèmes : mécanique, énergie, électricité, numérique, sécurité, management, architecture."
pg = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{E(title)}</title>
{meta('poles', title, desc)}<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#111418">
<style>:root{{--c:#8A6200;--ct:#F4EAD0}}{CSS}</style></head><body>
{BAR}
<header><div class="w"><span class="k">Sept pôles, dix-huit thèmes</span><h1>Les pôles de Core &amp; Nexus</h1><p>Chaque pôle regroupe des thèmes proches. Les thèmes déjà en ligne ont leur page complète, les autres ouvrent bientôt.</p></div></header>
<main><div class="w"><section><div class="themes">{tiles}</div></section>
<a class="b i" href="/#rejoindre">Rejoindre le groupe</a><a class="b" href="/">Retour à l'accueil</a></div></main>
{FOOT}
</body></html>"""
open('public/poles/index.html', 'w', encoding='utf-8').write(pg)
print('poles ok')
