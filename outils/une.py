#!/usr/bin/env python3
"""Rubrique « À la une » de Core & Nexus.

Source unique : public/data/une.json
Lancer depuis la racine du dépôt :  python3 outils/une.py
Ce script :
  1. crée la page public/actu/<slug>/ de chaque carte de « semaine » (sauf "page_existante": true) ;
  2. réécrit le bloc « À la une » de l'accueil (public/index.html et home_tpl.html, entre <!--UNE-DEBUT--> et <!--UNE-FIN-->) ;
  3. réécrit public/actu/index.html (L'actu) et public/actu/deja-parus/index.html (Déjà parus).
Aucune date n'est affichée, sauf celle de la source citée en bas de chaque article.
"""
import json, os, html, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = "https://core-nexus-tkzi.onrender.com"
POLES = {1: ('Mécanique et structures', '#2F5D8A', '#E3ECF5', 'mecanique-et-structures', 'mecanique'),
         2: ('Énergie et procédés', '#A2492F', '#F6E2DB', 'energie-et-procedes', 'procedes'),
         3: ('Électricité et automatisme', '#8A6200', '#F4EAD0', 'electricite-et-automatisme', 'electricite'),
         4: ('Numérique et IA', '#2A7262', '#DDEFEA', 'numerique-et-ia', 'intelligence-artificielle'),
         5: ('Sécurité et HSE', '#6E6A1F', '#EEEDD8', 'securite-et-hse', 'hse'),
         6: ('Management, stratégie et veille', '#6B4C8A', '#ECE5F2', 'management-strategie-et-veille', 'veille'),
         7: ('Architecture', '#8B3A4E', '#F3E6E9', 'architecture', 'architecture-bioclimatique')}
E = lambda s: html.escape(s, quote=True)
D = json.load(open('public/data/une.json', encoding='utf-8'))
CSS = open('outils/actu.css', encoding='utf-8').read()
def url_of(c): return c.get('url') or f"actu/{c['slug']}/"

def head(title, desc, url, img, c, ct, depth):
    up = '../' * depth
    css = re.sub(r'--c:#[0-9A-Fa-f]{6};--ct:#[0-9A-Fa-f]{6}', f'--c:{c};--ct:{ct}', CSS).replace('url(../../fonts/', f'url({up}fonts/')
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:type" content="article"><meta property="og:site_name" content="Core &amp; Nexus"><meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{BASE}/{url}">
<meta property="og:image" content="{BASE}/{img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="{up}logo.png">
<style>
{css}
.fig{{background:var(--ct);border:2px solid var(--ink);border-radius:22px;box-shadow:12px 12px 0 -2px var(--c);padding:clamp(24px,4vw,40px);text-align:center}}
.fig b{{display:block;font-size:clamp(48px,8vw,88px);line-height:1;color:var(--c);font-weight:600}}
.fig span{{display:block;margin-top:12px;color:var(--ink);font-size:18px}}
.hero.tint{{background-color:var(--ct)}}
.pills{{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 16px}}
.pills a,.pills span{{font-weight:600;font-size:14px;padding:5px 12px;border-radius:999px;background:#fff;color:var(--c);text-decoration:none;border:2px solid var(--c)}}
.unecards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:16px}}
.uc{{display:flex;flex-direction:column;gap:8px;background:var(--pt);border:2px solid var(--ink);border-top:10px solid var(--pc);border-radius:18px;padding:18px 20px;text-decoration:none;color:var(--ink);transition:transform .2s}}
.uc:hover{{transform:translateY(-3px)}}
.uc .th{{width:112px;height:112px;border:2px solid var(--ink);border-radius:12px;object-fit:cover;background:#fff}}
.uc .p{{font-weight:600;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--pc)}}
.uc b{{font-size:20px;line-height:1.25}}.uc span.c{{color:#2c333b;font-size:15.5px}}
.uc .v{{align-self:flex-start;margin-top:auto;font-weight:600;font-size:13px;background:#fff;color:var(--pc);padding:3px 10px;border-radius:999px}}
</style></head><body>
<div class="top"><div class="wrap"><a class="brand" href="{up}"><img src="{up}logo.png" alt="">Core &amp; Nexus</a><a class="crumb" href="{up}actu/">L'actu · À la une</a><a class="join" href="{up}#rejoindre">Rejoindre le groupe</a></div></div>
"""
FOOT = '<footer><div class="wrap">Core &amp; Nexus · Engineering Community · Une communauté dédiée à la collaboration, au partage de connaissances et à l\'innovation.</div></footer>\n</body></html>\n'

def card(c, up, video_flag=True):
    n, pc, pt, _, _ = POLES[c['pole']]
    v = '<span class="v">▶ Vidéo</span>' if video_flag and (c.get('video') or c.get('page_existante')) else ''
    th = f'<img class="th" src="{up}{E(c["image"])}" alt="" width="112" height="112" loading="lazy">' if c.get('image') else ''
    return (f'<a class="uc" style="--pc:{pc};--pt:{pt}" href="{up}{url_of(c)}">{th}<span class="p">{c["pole"]:02d} · {E(n)}</span>'
            f'<b>{E(c["titre"])}</b><span class="c">{E(c["chapo"])}</span>{v}</a>')

def article(c):
    n, pc, pt, pslug, theme = POLES[c['pole']]
    url = f"actu/{c['slug']}/"
    title = f"{c['titre']} · Core & Nexus"
    h = head(title, c['chapo'], url, f"poles/{pslug}/apercu.png", pc, pt, 2)
    steps = ''.join(f'<li><b>{i+1}</b><h3>{E(s["titre"])}</h3><p>{E(s["texte"])}</p></li>' for i, s in enumerate(c['etapes']))
    why = ''.join(f'<p>{E(p)}</p>' for p in c['pourquoi'])
    v = c.get('video')
    vid = ''
    if v:
        comp = ''
        if v.get('complement'):
            comp = f'<p style="margin-top:12px">Pour aller plus loin : <a href="https://www.youtube.com/watch?v={E(v["complement"]["id"])}" rel="noopener">{E(v["complement"]["titre"])}</a>.</p>'
        vid = (f'<section class="blk"><div class="wrap"><div class="col"><h2>La vidéo</h2>'
               f'<div class="vid"><iframe src="https://www.youtube-nocookie.com/embed/{E(v["id"])}" title="{E(v["titre"])}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>'
               f'<div class="vcap"><b>{E(v["titre"])}</b><span>Chaîne {E(v["chaine"])}, {E(v["langue"])} · <a href="https://www.youtube.com/watch?v={E(v["id"])}" rel="noopener">voir sur YouTube</a></span></div>'
               f'<div class="note"><strong>À propos de cette vidéo</strong><p>{E(v["note"])}</p></div>{comp}</div></div></section>')
    s = c['source']
    cpt = (f'<a class="cpt" href="/concepts/{E(c["concept"]["slug"])}/" style="display:inline-flex;align-items:center;gap:8px;margin:18px 0 0;padding:12px 20px;border-radius:999px;background:var(--c);color:#fff;text-decoration:none;font-weight:600">Comprendre le concept : {E(c["concept"]["titre"])}</a>') if c.get('concept') else ''
    others = ''.join(card(o, '../../') for o in D['semaine'] if o['slug'] != c['slug'])
    alire = f'<a href="../../{E(c["a_lire"]["url"])}">{E(c["a_lire"]["texte"])}</a>' if c.get('a_lire') else ''
    body = f"""<header class="hero grid tint"><div class="wrap"><div><div class="pills"><a href="../../poles/{pslug}/">Pôle {c['pole']:02d} · {E(n)}</a><span>À la une · {E(c['etiquette'])}</span></div><h1>{E(c['titre'])}</h1><p class="lede">{E(c['chapo'])}</p></div>
<div class="fig"><b>{E(c['chiffre'])}</b><span>{E(c['chiffre_legende'])}</span></div></div></header>
<main>
<section class="blk"><div class="wrap"><h2>Ce qui s'est passé</h2><ol class="steps">{steps}</ol></div></section>
<section class="blk p"><div class="wrap"><div class="col"><h2>Pourquoi ça compte pour un ingénieur</h2>{why}<div class="note"><strong>Ce que dit la source, et ce qu'elle ne dit pas</strong><p>{E(c['limite'])}</p></div>{cpt}
<div class="ask"><span>La question au groupe</span><p>{E(c['question'])}</p><a href="../../#rejoindre">Répondre dans le groupe WhatsApp</a></div></div></div></section>
{vid}
<section class="blk p"><div class="wrap"><div class="col"><h2>Source</h2>
<a class="src" href="{E(s['url'])}" rel="noopener"><span>{E(s['media'])}</span><b>{E(s['titre'])}</b><span>{E(s['auteur'])}</span><em>Lire l'article original</em></a>
{('<p style="margin-top:18px">À lire aussi sur le site : ' + alire + '</p>') if alire else ''}
</div></div></section>
<section class="blk"><div class="wrap"><h2>Les autres articles à la une</h2><div class="unecards">{others}</div><div class="btns"><a class="b i" href="../">Toute l'actu</a><a class="b" href="../deja-parus/">Déjà parus</a><a class="b" href="../../poles/{pslug}/">Le pôle {E(n)}</a></div></div></section>
</main>
"""
    os.makedirs(f'public/{url}', exist_ok=True)
    open(f'public/{url}index.html', 'w', encoding='utf-8').write(h + body + FOOT)

for c in D['semaine']:
    if not c.get('page_existante'):
        article(c)

# Accueil
UNE = '<!--UNE-DEBUT-->\n  <div class="unecards">' + ''.join(card(c, '') for c in D['semaine']) + \
      '</div>\n  <p class="une-more"><a href="actu/">Toute l\'actu</a> · <a href="actu/deja-parus/">Déjà parus</a></p>\n  <!--UNE-FIN-->'
for p in ['public/index.html', 'home_tpl.html']:
    s = open(p, encoding='utf-8').read()
    s, n = re.subn(r'<!--UNE-DEBUT-->.*?<!--UNE-FIN-->', lambda m: UNE, s, flags=re.S)
    assert n == 1, p
    open(p, 'w', encoding='utf-8').write(s)

# L'actu (index) et Déjà parus
def listing(path, depth, title, kicker, intro, cards_html, extra):
    up = '../' * depth
    h = head(title + ' · Core & Nexus', intro, path, 'apercu.png', '#8A6200', '#F4EAD0', depth)
    body = f"""<header class="hero grid"><div class="wrap" style="grid-template-columns:minmax(0,1fr)"><div><p class="kick">{E(kicker)}</p><h1>{E(title)}</h1><p class="lede">{E(intro)}</p></div></div></header>
<main><section class="blk"><div class="wrap"><div class="unecards">{cards_html}</div>{extra}</div></section></main>
"""
    os.makedirs(f'public/{path}', exist_ok=True)
    open(f'public/{path}index.html', 'w', encoding='utf-8').write(h + body + FOOT)

listing('actu/', 1, "L'actu", 'À la une cette semaine',
        "Une actualité par pôle, choisie chaque semaine : ce qui s'est passé, pourquoi ça compte pour un ingénieur, une vidéo et toujours la source.",
        ''.join(card(c, '../') for c in D['semaine']),
        '<div class="btns"><a class="b i" href="deja-parus/">Déjà parus</a><a class="b" href="../poles/">Les sept pôles</a></div>')
listing('actu/deja-parus/', 2, 'Déjà parus', "L'actu · Archives",
        "Les articles qui ont déjà été à la une. Les plus récents en premier.",
        ''.join(card(c, '../../', False) for c in D['deja_parus']),
        '<div class="btns"><a class="b i" href="../">Retour à l\'actu</a></div>')
print('une ok :', len(D['semaine']), 'cartes,', len(D['deja_parus']), 'déjà parus')
