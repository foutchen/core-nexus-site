#!/usr/bin/env python3
"""Génère la rubrique « Atelier » : public/atelier/ (sommaire) et une page par projet pratique Arduino / ESP32.
Données : outils/donnees_atelier.py. Lancer depuis la racine :  python3 outils/atelier.py
puis outils/poles.py (liens depuis les pôles), outils/en.py, outils/menu.py et, en dernier, outils/vivant.py.
Les pages réutilisent la feuille de style des concepts clés (public/concepts/concepts.css) plus public/atelier/atelier.css.
Besoin : pip install cairosvg, et les polices de public/fonts installées (images d'aperçu)."""
import os, sys, html, cairosvg
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); os.chdir(ROOT)
from donnees_atelier import PROJETS, POLE, PARTIES, IMPRESSION_3D
from donnees_atelier_af import AF, ILLUS, PHOTOS, src, fiche

BASE = "https://core-nexus-tkzi.onrender.com"
E = lambda s: html.escape(s, quote=True)
INK, BG, SEC, G1, G2 = "#111418", "#EEF1F3", "#45505B", "#E2E7EB", "#D3DAE0"
LOGO = os.path.abspath('public/logo.png')
PAR = {p['code']: p for p in PROJETS}
url = lambda p: f"/atelier/{p['slug']}/"

CSS = """/* Rubrique Atelier : compléments à /concepts/concepts.css. Fichier généré par outils/atelier.py. */
.meta{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 0}
.meta span{font-weight:600;font-size:14px;padding:5px 12px;border-radius:999px;background:var(--ct);color:var(--c);border:1.5px solid var(--c)}
.warn{border:2px solid #A2492F;border-left-width:10px;background:#F6E2DB;border-radius:14px;padding:16px 18px;margin:0 0 22px;color:#3a1d14}
.warn b{color:#A2492F}
.tbl{width:100%;border-collapse:separate;border-spacing:0;border:2px solid var(--ink);border-radius:16px;overflow:hidden;background:#fff;margin:14px 0 6px;font-size:16px}
.tbl th{background:var(--ink);color:#fff;font-weight:600;text-align:left;padding:10px 14px}
.tbl td{padding:10px 14px;border-top:1px solid var(--line);vertical-align:top}
.tbl td:first-child{font-weight:600}
.tbl td.v{color:var(--c);font-weight:600}
.tw{overflow-x:auto}
@media(max-width:640px){.tbl{font-size:15px}.tbl th,.tbl td{padding:8px 10px}}
.fx{border:2.5px solid var(--ink);border-radius:14px;background:#fff;box-shadow:6px 6px 0 -1px var(--c);padding:16px 18px;margin:20px 0 6px}
.fx span{display:block;font-weight:600;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--c);margin-bottom:6px}
.fx b{font-weight:600;font-size:19px;line-height:1.4}
pre.code{background:#111418;color:#EEF1F3;border-radius:16px;padding:18px 20px;overflow-x:auto;font:14.5px/1.55 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;margin:14px 0 6px;tab-size:2}
.mat{list-style:none;padding:0;margin:0;display:grid;gap:8px}
.mat li{background:#fff;border:1.5px solid var(--line);border-radius:12px;padding:10px 14px 10px 40px;position:relative}
.mat li::before{content:"";position:absolute;left:14px;top:16px;width:14px;height:14px;border:2.5px solid var(--c);border-radius:4px}
.lk{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin-top:8px}
.lk a{display:block;text-decoration:none;background:#fff;border:2px solid var(--ink);border-radius:16px;padding:14px 16px;border-left:10px solid var(--lc,var(--c))}
.lk a:hover{box-shadow:6px 6px 0 -1px var(--ink)}
.lk .t{display:block;font-weight:600;font-size:13px;letter-spacing:.05em;text-transform:uppercase;color:var(--lc,var(--c))}
.lk b{display:block;font-weight:600;font-size:18px;line-height:1.25;margin:2px 0 4px}
.lk span.d{display:block;color:var(--sec);font-size:15.5px;line-height:1.45}
.part{border-top:8px solid var(--pc);background:#fff;border-radius:20px;border-left:2px solid var(--ink);border-right:2px solid var(--ink);border-bottom:2px solid var(--ink);padding:22px 22px 26px;margin:0 0 30px}
.part .kick{color:var(--pc)}
.part>p{max-width:46em}
.pj{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px;margin-top:18px}
.pj a{display:flex;flex-direction:column;gap:6px;text-decoration:none;background:var(--paper);border:2px solid var(--ink);border-radius:18px;padding:16px 18px}
.pj a:hover{box-shadow:8px 8px 0 -1px var(--pc)}
.pj .n{font-weight:600;font-size:14px;color:#fff;background:var(--pc);border-radius:999px;padding:2px 12px;align-self:flex-start}
.pj b{font-weight:600;font-size:21px;line-height:1.2}
.pj span.d{color:var(--sec);font-size:16px;line-height:1.45}
.pj small{font-weight:600;font-size:14px;color:var(--pc);margin-top:auto}
.note{font-size:15.5px;color:var(--sec)}

/* analyse fonctionnelle et photos */
.af3{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:18px 0}.af3 div{border:2px solid var(--ink,#111418);border-radius:10px;padding:14px 16px;background:#fff}.af3 span{display:block;font-size:.78rem;letter-spacing:.06em;text-transform:uppercase;color:#5A6570;font-weight:600}.af3 b{display:block;margin-top:6px;line-height:1.3}
.chn{display:flex;flex-wrap:wrap;align-items:stretch;gap:8px;margin:10px 0 22px}.chn div{flex:1 1 150px;border:2px solid var(--ink,#111418);border-radius:10px;padding:10px 12px;background:#fff;position:relative}.chn div b{display:block;font-size:.8rem;letter-spacing:.05em;text-transform:uppercase;color:var(--pc,#8A6200)}.chn div span{display:block;margin-top:4px;line-height:1.3}.chn i{align-self:center;font-style:normal;font-weight:700;color:#5A6570}
.chn.en div{background:#FBF6E6}
.ph{margin:22px 0 0}.ph img{display:block;width:100%;max-height:520px;object-fit:cover;border-radius:12px;border:2px solid var(--ink,#111418);background:#E7ECEF}.ph figcaption,.phs figcaption{font-size:.86rem;color:#5A6570;margin-top:8px;line-height:1.4}.ph figcaption a,.phs figcaption a{color:inherit}
.phs{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:16px;margin-top:22px}.phs figure{margin:0}.phs img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:10px;border:2px solid var(--ink,#111418);background:#E7ECEF}
@media(max-width:640px){.af3{grid-template-columns:1fr}.chn i{display:none}}
"""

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
<text x="80" y="580" font-family="Fredoka Light, Fredoka" font-weight="500" font-size="26" fill="{SEC}">L'atelier : des projets à réaliser de bout en bout</text>
</svg>'''
    cairosvg.svg2png(bytestring=svg.encode(), write_to=path, unsafe=True)

def head(slug, title, desc, col, tint, typ='article'):
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="icon" href="/logo.png">
<meta property="og:type" content="{typ}">
<meta property="og:site_name" content="Core &amp; Nexus">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{BASE}/{slug}/">
<meta property="og:image" content="{BASE}/{slug}/apercu.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{E(title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="{col}">
<link rel="stylesheet" href="/concepts/concepts.css">
<link rel="stylesheet" href="/atelier/atelier.css">
<style>:root{{--c:{col};--ct:{tint}}}</style></head><body>
"""

def top(crumb, href):
    return (f'<div class="top"><div class="wrap"><a class="brand" href="/"><img src="/logo.png" alt="">Core &amp; Nexus</a>'
            f'<a class="crumb" href="{href}">{E(crumb)}</a><a class="join" href="/#rejoindre">Rejoindre le groupe</a></div></div>\n')

FOOT = ('<footer><div class="wrap">Core &amp; Nexus · Engineering Community · <a href="/">Accueil</a> · '
        '<a href="/atelier/">L\'atelier</a> · <a href="/poles/">Tous les pôles</a></div></footer>\n</body></html>')

def croquis(c, aria):
    """Croquis en trois blocs reliés par deux flèches (même trait que les croquis des concepts clés)."""
    xs = [20, 180, 340]; s = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                             '<path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>')
    for i, (a, b) in enumerate(c['blocs']):
        x = xs[i]; cls = 'bx' if i == 1 else 'ln wbg'
        s += f'<rect x="{x}" y="120" width="120" height="96" rx="12" class="{cls}"/>'
        s += f'<text x="{x+60}" y="162" text-anchor="middle" class="lb s">{E(a)}</text><text x="{x+60}" y="190" text-anchor="middle" class="sk">{E(b)}</text>'
    for i, l in enumerate(c['liens']):
        x = xs[i] + 124
        s += f'<path class="lc" d="M{x} 168H{x+30}" marker-end="url(#ah)"/><text x="{x+16}" y="104" text-anchor="middle" class="sk c">{E(l)}</text><path class="ln dash" d="M{x+16} 110V152"/>'
    s += f'<path class="lc thick" d="M60 286l10 10 20-22"/><text x="102" y="294" class="sk">{E(c["note"])}</text>'
    return f'<div class="sheet"><svg viewBox="0 0 480 340" role="img" aria-label="{E(aria)}">{s}</svg><span class="tag">Croquis Core &amp; Nexus</span></div>'

def photo(k, leg, cls=''):
    a, lic = PHOTOS[k][1], PHOTOS[k][2]
    return (f'<figure{cls}><img src="{E(src(k))}" alt="{E(leg)}" loading="lazy" referrerpolicy="no-referrer">'
            f'<figcaption>{E(leg)} <a href="{E(fiche(k))}" rel="noopener">Photo : {E(a)}, {E(lic)}, Wikimedia Commons</a></figcaption></figure>')

def chaine(blocs, cls=''):
    return f'<div class="chn{cls}">' + '<i>→</i>'.join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in blocs) + '</div>'

def bloc_af(p):
    a = AF[p['code']]; il = ILLUS[p['code']]
    fini = (f'<h3>À quoi ça ressemble</h3>' + photo(il['fini'][0], il['fini'][1], ' class="ph"')
            + '<p class="note">Photo d\'une réalisation comparable, pour donner l\'idée du résultat. Ce n\'est pas le montage exact de ce projet.</p>') if il['fini'] else ''
    en = (f'<h3>La chaîne d\'énergie</h3><p>Elle fournit la puissance, de la source jusqu\'à l\'action.</p>' + chaine(a['energie'], ' en')) if a['energie'] else ''
    return (f'<section class="blk p" id="af"><div class="wrap"><div class="col"><h2>L\'analyse fonctionnelle</h2>'
            f'<p>Avant de choisir un composant, l\'ingénieur écrit ce que le produit doit <b>faire</b>. Trois questions suffisent pour poser le besoin.</p>'
            f'<div class="af3"><div><span>À qui rend-il service ?</span><b>{E(a["qui"])}</b></div><div><span>Sur quoi agit-il ?</span><b>{E(a["quoi"])}</b></div><div><span>Dans quel but ?</span><b>{E(a["but"])}</b></div></div>'
            f'<h3>Les fonctions à remplir</h3><p>FP : fonction principale, la raison d\'être du produit. FC : fonction contrainte, ce que le produit doit respecter.</p>'
            + table(("Repère", "Fonction", "Critère de réussite"), [(E(x), E(y), E(z)) for x, y, z in a['fonctions']])
            + f'<h3>La chaîne d\'information</h3><p>Chaque fonction est confiée à un composant : c\'est ce qui justifie la liste du matériel.</p>' + chaine(a['info'])
            + en + fini + '</div></div></section>\n')

def bloc_comp(p):
    il = ILLUS[p['code']]
    return '<div class="phs">' + ''.join(photo(k, l) for k, l in il['comp']) + '</div><p class="note">Photos réelles de composants du même type. Votre exemplaire peut différer légèrement selon le vendeur.</p>'

def lien(code, txt):
    if code == '3D':
        return (f'<a href="{IMPRESSION_3D}" style="--lc:#2F5D8A"><span class="t">Pôle Mécanique · impression 3D</span>'
                f'<b>Imprimer les pièces en 3D</b><span class="d">{txt}</span></a>')
    if code.startswith('PLAN#'):
        return (f'<a href="/mecanique/plans-impression-3d/{code[4:]}" style="--lc:#2F5D8A"><span class="t">Pôle Mécanique · plans cotés</span>'
                f'<b>Le plan de la pièce à imprimer</b><span class="d">{txt}</span></a>')
    q = PAR[code]; col = POLE[q['pole']][2]
    return (f'<a href="{url(q)}" style="--lc:{col}"><span class="t">Atelier {code} · {E(PARTIES[q["partie"]][1])}</span>'
            f'<b>{E(q["titre"])}</b><span class="d">{txt}</span></a>')

def table(tetes, lignes, val=False):
    th = "".join(f'<th scope="col">{E(t)}</th>' for t in tetes)
    tr = "".join('<tr>' + "".join(f'<td{" class=v" if val and i == 1 else ""}>{c}</td>' for i, c in enumerate(l)) + '</tr>' for l in lignes)
    return f'<div class="tw"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

os.makedirs('public/atelier', exist_ok=True)
open('public/atelier/atelier.css', 'w', encoding='utf-8').write(CSS)

for p in PROJETS:
    pslug, pnom, col, tint = POLE[p['pole']]
    part = PARTIES[p['partie']]
    slug = f"atelier/{p['slug']}"
    os.makedirs(f'public/{slug}', exist_ok=True)
    title = f"{p['titre']} · Atelier · Core & Nexus"
    og_png(f'public/{slug}/apercu.png', f"Atelier {p['code']} · {part[1]}", p['titre'], col)
    toc = [('concept', 'Le concept'), ('af', 'Analyse fonctionnelle'), ('datasheet', 'La datasheet'), ('materiel', 'Matériel'), ('cablage', 'Câblage'), ('etapes', 'Étapes')]
    if p['code_titre']: toc.append(('code', 'Code'))
    toc += [('pieges', 'Pièges'), ('liens', 'Projets liés'), ('sources', 'Sources')]
    nav = "".join(f'<a href="#{a}">{b}</a>' for a, b in toc)
    warn = f'<div class="warn"><b>Sécurité d\'abord.</b> {p["danger"]}</div>' if p.get('danger') else ''
    fx = f'<div class="fx"><span>{E(p["formule"][0])}</span><b>{E(p["formule"][1])}</b></div>' if p['formule'] else ''
    code = (f'<section class="blk p" id="code"><div class="wrap"><div class="col"><h2>{E(p["code_titre"])}</h2>'
            f'<pre class="code"><code>{E(p["prog"])}</code></pre><p class="note">Code de départ, volontairement court, à adapter à votre matériel. '
            f'Le code complet et commenté se trouve dans le tutoriel de référence cité en sources.</p></div></div></section>\n') if p['code_titre'] else ''
    autres = [q for q in PROJETS if q['partie'] == p['partie'] and q is not p]
    pg = head(slug, title, p['lede'], col, tint) + top(f"Atelier · {part[1]}", '/atelier/') + f"""<header class="hero grid"><div class="wrap"><div><p class="kick">Atelier {p['code']} · {E(part[1])} · Pôle {p['pole']:02d}</p><h1>{E(p['titre'])}</h1><p class="q">{E(p['sous'])}</p><p class="lede">{E(p['lede'])}</p><div class="meta"><span>Niveau : {E(p['niveau'])}</span><span>Durée : {E(p['duree'])}</span></div><nav class="toc" aria-label="Sommaire">{nav}</nav></div>{croquis(p['croquis'], p['carte'])}</div></header>
<main>
<section class="blk" id="concept"><div class="wrap"><div class="col def">{warn}<h2>{E(p['concept_titre'])}</h2>{"".join(f"<p>{x}</p>" for x in p['concept'])}{fx}<div class="img"><span>L'image à retenir</span><p>{E(p['image'])}</p></div></div></div></section>
{bloc_af(p)}<section class="blk" id="datasheet"><div class="wrap"><div class="col"><h2>La datasheet de la semaine : {E(p['ds_nom'])}</h2><p>{E(p['ds_intro'])}</p>{table(("Ligne de la fiche", "Valeur", "Ce que ça veut dire pour le montage"), [(E(a), E(b), E(c)) for a, b, c in p['ds']], val=True)}<p class="note">Valeurs relevées dans la fiche du fabricant, citée en sources. Avant d'acheter ou de câbler, relire la fiche de votre exemplaire : les modules varient d'un vendeur à l'autre.</p></div></div></section>
<section class="blk p" id="materiel"><div class="wrap"><div class="col"><h2>Le matériel</h2><ul class="mat">{"".join(f"<li>{E(x)}</li>" for x in p['materiel'])}</ul>{bloc_comp(p)}</div></div></section>
<section class="blk" id="cablage"><div class="wrap"><div class="col"><h2>Le câblage</h2>{table(p['cablage_tetes'], [(E(a), E(b), E(c)) for a, b, c in p['cablage']])}<p class="note">Toujours câbler hors tension, puis vérifier l'alimentation et la masse avant de brancher.</p></div></div></section>
<section class="blk p" id="etapes"><div class="wrap"><h2>Le projet, étape par étape</h2><ol class="steps">{"".join(f"<li><b>{i}</b><h3>{E(a)}</h3><p>{E(b)}</p></li>" for i, (a, b) in enumerate(p['etapes'], 1))}</ol></div></section>
{code}<section class="blk{'' if p['code_titre'] else ' p'}" id="pieges"><div class="wrap"><div class="col"><h2>Les pièges à éviter</h2><ul class="lst">{"".join(f"<li>{x}</li>" for x in p['pieges'])}</ul></div></div></section>
<section class="blk{' p' if p['code_titre'] else ''}" id="liens"><div class="wrap"><h2>Ce projet est lié à…</h2><p>L'atelier sépare l'électronique et la mécanique, mais les projets se répondent : voici ce que celui-ci partage avec les autres.</p><div class="lk">{"".join(lien(c, E(t)) for c, t in p['liens'])}</div></div></section>
<section class="blk{'' if p['code_titre'] else ' p'}" id="sources"><div class="wrap"><div class="col"><h2>Sources et tutoriels de référence</h2><ol class="srcs">{"".join(f'<li>{E(a)}. <a href="{E(u)}" rel="noopener">Voir la source</a></li>' for a, u in p['sources'])}</ol><p class="small">Ce projet s'appuie sur les tutoriels et les fiches techniques ci-dessus (consultés en décembre 2026). Les calculs servent à montrer la méthode : pour un montage réel, la fiche technique de vos composants fait foi.</p><div class="ask"><p>{E(p['question'])}</p><a href="/#rejoindre">En parler dans le groupe WhatsApp</a></div></div></div></section>
<section class="blk{' p' if p['code_titre'] else ''}"><div class="wrap"><h2>Les autres projets de la partie « {E(part[1])} »</h2><div class="more">{"".join(f'<a class="card" href="{url(q)}"><span class="t">Atelier {q["code"]} · {E(q["niveau"])}</span><b>{E(q["titre"])}</b><span>{E(q["carte"])}</span></a>' for q in autres)}</div><div class="btns"><a class="b i" href="/atelier/">Tous les projets de l'atelier</a><a class="b" href="/poles/{pslug}/">Le pôle {E(pnom)}</a></div></div></section>
</main>
""" + FOOT
    open(f'public/{slug}/index.html', 'w', encoding='utf-8').write(pg)

# ---------- sommaire de l'atelier ----------
def partie(k):
    kick, nom, desc = PARTIES[k]
    col = '#8A6200' if k == 'elec' else '#2F5D8A'
    cards = "".join(f'<a href="{url(p)}"><span class="n">{p["code"]}</span><b>{E(p["titre"])}</b><span class="d">{E(p["carte"])}</span>'
                    f'<small>{E(p["niveau"])} · {E(p["duree"])} · datasheet : {E(p["ds_nom"].split(" (")[0])}</small></a>' for p in PROJETS if p['partie'] == k)
    return (f'<div class="part" id="{k}" style="--pc:{col}"><p class="kick">{kick}</p><h2>{E(nom)}</h2><p>{E(desc)}</p><div class="pj">{cards}</div></div>')

rel = [(p['code'] + ' · ' + p['titre'],
        " · ".join(f'<a href="{url(PAR[c])}">{c} {E(PAR[c]["titre"])}</a>' for c, _ in p['liens'] if c != '3D' and PAR[c]['partie'] == 'elec'),
        next((E(t) for c, t in p['liens'] if c == '3D'), '')) for p in PROJETS if p['partie'] == 'meca']
title = "L'atelier : projets pratiques Arduino et ESP32 · Core & Nexus"
desc = "Huit projets à réaliser de bout en bout avec un Arduino ou un ESP32 : électronique, domotique, IA embarquée, menuiserie, robotique. Avec la datasheet expliquée, le câblage, le code et les sources."
og_png('public/atelier/apercu.png', "L'atelier · Arduino et ESP32", "Huit projets à réaliser de bout en bout", '#8A6200')
pg = head('atelier', title, desc, '#8A6200', '#F4EAD0', 'website') + top("L'atelier", '/poles/') + f"""<header class="hero grid"><div class="wrap"><div><p class="kick">L'atelier · projets pratiques</p><h1>Arduino et ESP32 : huit projets à réaliser de bout en bout</h1><p class="q">On apprend mieux un concept quand on le fabrique</p><p class="lede">Chaque projet part d'un concept d'ingénierie, passe par la fiche technique du composant clé, et se termine par un objet qui fonctionne. Deux parties séparées, l'électronique et la mécanique, mais reliées entre elles.</p><nav class="toc" aria-label="Sommaire"><a href="#elec">Électronique</a><a href="#meca">Mécanique</a><a href="#liens">Ce qui relie les deux</a><a href="#parcours">Par où commencer</a><a href="#securite">Sécurité</a></nav></div>{croquis(dict(blocs=[('Concept', 'lundi'), ('Datasheet', 'composant'), ('Projet', 'jeudi')], liens=['comprendre', 'fabriquer'], note="un thème = trois articles"), "Chaque thème de l'atelier : le concept, la datasheet du composant, puis le projet")}</div></header>
<main>
<section class="blk"><div class="wrap">{partie('elec')}{partie('meca')}</div></section>
<section class="blk p" id="liens"><div class="wrap"><div class="col"><h2>Ce qui relie les deux parties</h2><p>Trois fils courent d'un projet à l'autre.</p><ul class="lst"><li><b>La datasheet.</b> La méthode de lecture apprise avec <a href="{url(PAR['E1'])}">la station météo (E1)</a> sert ensuite pour chaque composant : capteur de courant, pilote de moteur, servomoteur, amplificateur de balance.</li><li><b>Le circuit imprimé.</b> Avec <a href="{url(PAR['E2'])}">KiCad (E2)</a>, chaque projet mécanique peut recevoir une carte propre, cotée pour entrer dans son boîtier.</li><li><b>Les pièces mécaniques.</b> Boîtiers, supports et châssis s'impriment en 3D (voir <a href="{IMPRESSION_3D}">la rubrique impression 3D du pôle Mécanique</a>) ou se découpent à <a href="{url(PAR['M2'])}">la CNC (M2)</a>.</li></ul>{table(("Projet mécanique", "S'appuie sur (électronique)", "Pièces à fabriquer"), rel)}</div></div></section>
<section class="blk" id="parcours"><div class="wrap"><h2>Par où commencer</h2><ol class="steps"><li><b>1</b><h3>Débuter</h3><p><a href="{url(PAR['E1'])}">E1, la station météo</a>, puis <a href="{url(PAR['M4'])}">M4, la balance</a> : deux projets d'une journée, avec le même ESP32.</p></li><li><b>2</b><h3>Progresser</h3><p><a href="{url(PAR['E2'])}">E2, le circuit imprimé</a>, puis <a href="{url(PAR['E3'])}">E3</a>, <a href="{url(PAR['E4'])}">E4</a>, <a href="{url(PAR['M1'])}">M1</a> ou <a href="{url(PAR['M3'])}">M3</a> selon vos envies : domotique, IA, atelier bois ou robotique.</p></li><li><b>3</b><h3>Se lancer dans un grand projet</h3><p><a href="{url(PAR['M2'])}">M2, la CNC</a> : plusieurs semaines, mais une machine qui fabrique ensuite les pièces des autres projets.</p></li></ol></div></section>
<section class="blk p" id="securite"><div class="wrap"><div class="col"><h2>Sécurité</h2><div class="warn"><b>Deux règles pour tout l'atelier.</b> Tant qu'on reste en très basse tension (USB, piles, 5 ou 12 V), on peut expérimenter sans danger pour soi. Dès qu'un projet touche au secteur (230 V) ou à une machine tournante, on câble hors tension, dans un boîtier fermé, et on fait vérifier par une personne habilitée.</div><p class="small">Les projets de l'atelier s'appuient sur des tutoriels publiés par leurs auteurs, cités en bas de chaque page. Ce sont des guides de méthode : la fiche technique de vos composants et les règles de sécurité électrique de votre pays font foi.</p><div class="ask"><p>Vous avez réalisé un de ces projets, ou vous en proposez un autre ?</p><a href="/#rejoindre">En parler dans le groupe WhatsApp</a></div></div></div></section>
</main>
""" + FOOT
open('public/atelier/index.html', 'w', encoding='utf-8').write(pg)
print('atelier ok :', len(PROJETS), 'projets')

# ---------- planche des photos de l'atelier (crédits) ----------
os.makedirs('public/atelier/photos', exist_ok=True)
cells = ''.join(f'<figure><img src="{E(src(k))}" alt="{E(k)}" loading="lazy" referrerpolicy="no-referrer"><figcaption><b>{E(k)}</b> · <a href="{E(fiche(k))}">{E(PHOTOS[k][1])}, {E(PHOTOS[k][2])}</a></figcaption></figure>' for k in PHOTOS)
open('public/atelier/photos/index.html', 'w', encoding='utf-8').write(
    head('atelier/photos', "Crédits photos de l'atelier · Core & Nexus", "Les photos de la rubrique Atelier, leurs auteurs et leurs licences (Wikimedia Commons).", '#8A6200', '#FBF6E6')
    + top('Atelier · Crédits photos', '/atelier/') + f'<main><section class="blk"><div class="wrap"><h1>Crédits photos de l\'atelier</h1><p>Toutes ces photos viennent de Wikimedia Commons, sous licence libre. Un clic sur le crédit ouvre la fiche de la photo.</p><div class="phs">{cells}</div></div></section></main>' + FOOT)
