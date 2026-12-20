#!/usr/bin/env python3
"""Rubrique « Concepts clés » de Core & Nexus.
Données : outils/donnees_concepts.py (+ outils/donnees_concept_modele_ia.py).
Lancer depuis la racine du dépôt :  python3 outils/concepts.py
Écrit : public/concepts/index.html, public/concepts/<slug>/index.html, public/data/concepts.json.
Le style commun est dans public/concepts/concepts.css. Aucune date de publication n'est affichée."""
import os, sys, html, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); os.chdir(ROOT)
from donnees_concepts import CONCEPTS
from donnees_concept_modele_ia import CONCEPT as MODELE_IA
from donnees_poles import POLES

ALL = list(CONCEPTS)
# la fiche « Comment choisir un modèle d'IA » se place juste après « L'agent IA »
ALL.insert([c['slug'] for c in ALL].index('agent-ia') + 1, MODELE_IA)
# fiches du dossier « Dimensionner un échangeur de chaleur », rangées après la soupape de sécurité (pôle 02)
from donnees_concepts_echangeurs import CONCEPTS as ECHANGEURS
_i = [c['slug'] for c in ALL].index('soupape-de-securite') + 1
ALL[_i:_i] = ECHANGEURS
# fiches créées par la mise à jour hebdomadaire (outils/donnees_concepts_hebdo.py), rangées à la fin de leur pôle
from donnees_concepts_hebdo import CONCEPTS as HEBDO
for _c in HEBDO:
    _last = max(i for i, c in enumerate(ALL) if c['pole'] == _c['pole'])
    ALL.insert(_last + 1, _c)

BASE = "https://core-nexus-tkzi.onrender.com"
E = lambda s: html.escape(s, quote=True)
P = {n: dict(n=n, slug=s, nom=nm, c=c, ct=t, d=d) for n, s, nm, c, t, d, _ in POLES}

def head(title, desc, url, img, c, ct):
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="icon" href="/logo.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Core &amp; Nexus">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{BASE}/{url}">
<meta property="og:image" content="{BASE}/{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="{c}">
<link rel="stylesheet" href="/concepts/concepts.css">
<style>:root{{--c:{c};--ct:{ct}}}</style></head><body>
"""

def top(crumb, crumb_url):
    return (f'<div class="top"><div class="wrap"><a class="brand" href="/"><img src="/logo.png" alt="">Core &amp; Nexus</a>'
            f'<a class="crumb" href="{crumb_url}">{E(crumb)}</a><a class="join" href="/#rejoindre">Rejoindre le groupe</a></div></div>\n')

FOOT = ('<footer><div class="wrap">Core &amp; Nexus · Engineering Community · <a href="/">Accueil</a> · <a href="/concepts/">Concepts clés</a> · '
        '<a href="/poles/">Tous les pôles</a></div></footer>\n</body></html>\n')

def mode_label(c):
    return 'Dimensionnement' if c['choix']['mode'] == 'dim' else 'Méthode de choix'

def page(c):
    p = P[c['pole']]; ch = c['choix']
    sid = [('definition', 'Définition')]
    if c.get('extra'): sid += [('lexique', 'Les mots'), ('arbre', 'Arbre de décision'), ('familles', 'Les familles')]
    if c['exemples']: sid.append(('exemples', 'Exemples'))
    sid += [('terrain', 'Sur le terrain'), ('choix', 'Dimensionnement' if ch['mode'] == 'dim' else 'Méthode'), ('histoire', 'Histoire'), ('sources', 'Sources')]
    toc = "".join(f'<a href="#{a}">{E(b)}</a>' for a, b in sid)
    title = f"{c['titre']} · Concepts clés · Core & Nexus"
    h = head(title, c['chapo'], f"concepts/{c['slug']}/", f"poles/{p['slug']}/apercu.png", p['c'], p['ct'])
    h += top(f"Concepts clés · {p['nom']}", "/concepts/")
    h += (f'<header class="hero grid"><div class="wrap"><div><p class="kick">Concept clé · Pôle {p["n"]:02d} · {E(p["nom"])}</p>'
          f'<h1>{E(c["titre"])}</h1><p class="q">{E(c["sous"])}</p><p class="lede">{E(c["chapo"])}</p><nav class="toc" aria-label="Sommaire">{toc}</nav></div>'
          f'<div class="sheet">{c["svg"]}<span class="tag">Croquis Core &amp; Nexus</span></div></div></header>\n<main>\n')
    defs = "".join(f'<p>{x}</p>' for x in c['definition'])
    h += (f'<section class="blk" id="definition"><div class="wrap"><div class="col def"><h2>La définition</h2>{defs}'
          f'<div class="img"><span>L\'image à retenir</span><p>{E(c["image"])}</p></div></div></div></section>\n')
    alt = True
    if c.get('extra'):
        h += c['extra'](E) + '\n'
        alt = False
    if c['exemples']:
        ex = "".join(f'<li><b>{i}</b><h3>{E(t)}</h3><p>{E(x)}</p></li>' for i, (t, x) in enumerate(c['exemples'], 1))
        h += f'<section class="blk{" p" if alt else ""}" id="exemples"><div class="wrap"><h2>Des exemples concrets</h2><ol class="steps">{ex}</ol></div></section>\n'
        alt = not alt
    te = "".join(f'<li>{E(x)}</li>' for x in c['terrain'])
    h += f'<section class="blk{" p" if alt else ""}" id="terrain"><div class="wrap"><div class="col"><h2>Comment c\'est utilisé sur le terrain</h2><ul class="lst">{te}</ul></div></div></section>\n'
    alt = not alt
    if ch['mode'] == 'dim':
        body = '<ul class="lst">' + "".join(f'<li>{x}</li>' for x in ch['criteres']) + '</ul>'
    else:
        body = '<ol class="meth">' + "".join(f'<li><b>{E(t)}</b><p>{E(x)}</p></li>' for t, x in ch['etapes']) + '</ol>'
    calc = ''
    if ch.get('calcul'):
        cl = ch['calcul']
        calc = (f'<div class="calc"><span>{"Exemple de calcul pas à pas" if ch["mode"] == "dim" else "Exemple pas à pas"}</span><h3>{E(cl["titre"])}</h3>'
                '<ol>' + "".join(f'<li>{E(x)}</li>' for x in cl['etapes']) + '</ol></div>')
    h += (f'<section class="blk{" p" if alt else ""}" id="choix"><div class="wrap"><div class="col"><h2>{E(ch["titre"])}</h2><p>{E(ch["intro"])}</p>{body}{calc}'
          f'<p class="ref"><b>Références utiles :</b> {ch["normes"]}</p></div></div></section>\n')
    alt = not alt
    tl = "".join(f'<li><b>{E(d)}</b><p>{x}</p></li>' for d, x in c['histoire'])
    h += f'<section class="blk{" p" if alt else ""}" id="histoire"><div class="wrap"><div class="col"><h2>Un peu d\'histoire</h2><ol class="tl">{tl}</ol></div></div></section>\n'
    alt = not alt
    li = "".join(f'<a class="card" href="{u}"><span class="t">{"Concept clé" if u.startswith("/concepts/") else ("L&#x27;actu" if u.startswith("/actu/") else "Sur le site")}</span><b>{E(t)}</b></a>' for t, u in c['liens'])
    h += f'<section class="blk{" p" if alt else ""}" id="site"><div class="wrap"><h2>Pour aller plus loin sur le site</h2><div class="more">{li}</div></div></section>\n'
    alt = not alt
    src = "".join(f'<li>{t}' + (f' <a href="{E(u)}"{"" if u.startswith("/") else " rel=\"noopener\""}>{"Lire sur le site" if u.startswith("/") else "Voir la source"}</a>' if u else '') + '</li>' for t, u in c['sources'])
    h += (f'<section class="blk{" p" if alt else ""}" id="sources"><div class="wrap"><div class="col"><h2>Sources</h2><ol class="srcs">{src}</ol>'
          '<p class="small">Les repères historiques viennent de ces références. Les chiffres des exemples servent à montrer la méthode : pour un vrai projet, le code ou la norme applicable fait foi.</p>'
          '<div class="ask"><p>Une question sur ce concept, ou un exemple de votre terrain à partager ?</p><a href="/#rejoindre">En parler dans le groupe WhatsApp</a></div></div></div></section>\n')
    alt = not alt
    others = [o for o in ALL if o['pole'] == c['pole'] and o['slug'] != c['slug']]
    oc = "".join(f'<a class="card" href="/concepts/{o["slug"]}/"><span class="t">{mode_label(o)}</span><b>{E(o["titre"])}</b><span>{E(o["sous"])}</span></a>' for o in others)
    h += (f'<section class="blk{" p" if alt else ""}"><div class="wrap"><h2>Les autres concepts du pôle</h2><div class="more">{oc}</div>'
          f'<div class="btns"><a class="b i" href="/concepts/">Tous les concepts clés</a><a class="b" href="/poles/{p["slug"]}/">Le pôle {E(p["nom"])}</a></div></div></section>\n</main>\n')
    h += FOOT
    os.makedirs(f"public/concepts/{c['slug']}", exist_ok=True)
    open(f"public/concepts/{c['slug']}/index.html", 'w', encoding='utf-8').write(h)

for c in ALL: page(c)

# page d'accueil de la rubrique
blocks = ""
for n in sorted(P):
    p = P[n]; cs = [c for c in ALL if c['pole'] == n]
    cards = "".join(f'<a href="/concepts/{c["slug"]}/"><span class="th">{c["svg"]}</span><span><b>{E(c["titre"])}</b><span>{E(c["sous"])}</span><em>{mode_label(c)}</em></span></a>' for c in cs)
    blocks += (f'<section class="pole" id="pole-{n:02d}" style="--c:{p["c"]};--ct:{p["ct"]}"><span class="no">Pôle {n:02d}</span><h2>{E(p["nom"])}</h2>'
               f'<p>{E(p["d"])} <a href="/poles/{p["slug"]}/">Voir le pôle</a></p><div class="cc">{cards}</div></section>')
chips = "".join(f'<a style="--oc:{P[n]["c"]}" href="#pole-{n:02d}">{n:02d} · {E(P[n]["nom"])}</a>' for n in sorted(P))
title = "Concepts clés · Core & Nexus"
desc = "Les concepts clés de l'ingénierie expliqués simplement, pôle par pôle : définition, exemples, usage sur le terrain, dimensionnement ou méthode de choix, et un peu d'histoire."
h = head(title, desc, "concepts/", "poles/apercu.png", "#8A6200", "#F4EAD0") + top("Concepts clés", "/concepts/")
h += (f'<header class="hero grid"><div class="wrap"><div><p class="kick">Concepts clés</p><h1>L\'ingénierie, concept par concept.</h1>'
      f'<p class="lede">Une fiche par concept, rangée par pôle. Dans chacune : une définition simple, des exemples tirés du pétrole, du gaz et de l\'industrie, '
      f'comment c\'est utilisé sur le terrain, comment dimensionner et choisir les composants (ou, en informatique et en IA, une méthode de choix pas à pas), et un peu d\'histoire, avec ses sources.</p>'
      f'<div class="chips">{chips}</div></div><div class="sheet">{CONCEPTS[0]["svg"]}<span class="tag">Un croquis dans chaque fiche</span></div></div></header>\n'
      f'<main><section class="blk"><div class="wrap">{blocks}'
      f'<div class="ask"><p>Un concept que vous aimeriez voir expliqué ici ?</p><a href="/#rejoindre">Le proposer dans le groupe WhatsApp</a></div>'
      f'<div class="btns"><a class="b i" href="/">Retour à l\'accueil</a><a class="b" href="/poles/">Les sept pôles</a></div></div></section></main>\n') + FOOT
open('public/concepts/index.html', 'w', encoding='utf-8').write(h)

json.dump([{'slug': c['slug'], 'pole': c['pole'], 'titre': c['titre'], 'sous': c['sous'], 'mode': c['choix']['mode']} for c in ALL],
          open('public/data/concepts.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(ALL), 'fiches concepts ok')

# bloc « Concepts clés » de l'accueil (public/index.html et home_tpl.html, entre les marqueurs)
tiles = ""
for n in sorted(P):
    p = P[n]; cs = [c for c in ALL if c['pole'] == n]
    links = "".join(f'<a href="concepts/{c["slug"]}/">{E(c["titre"])}</a>' for c in cs)
    tiles += f'<div class="ck rv" style="--c:{p["c"]};--ct:{p["ct"]}"><span>Pôle {n:02d} · {E(p["nom"])}</span>{links}</div>'
CSSK = ('<style>#concepts{border-top:2px solid var(--ink)}#concepts .ckgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:16px;margin:8px 0 26px}'
        '#concepts .ck{background:#fff;border:2px solid var(--ink);border-top:8px solid var(--c);border-radius:18px;padding:16px 18px;display:flex;flex-direction:column;gap:8px}'
        '#concepts .ck span{font-weight:600;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--c)}'
        '#concepts .ck a{display:block;background:var(--ct);border-radius:12px;padding:10px 14px;text-decoration:none;color:var(--ink);font-weight:600;line-height:1.3}'
        '#concepts .ck a:hover{background:var(--c);color:#fff}</style>')
bloc = (f'<!--CONCEPTS-DEBUT-->\n<section class="blk" id="concepts">{CSSK}\n <div class="wrap">\n'
        f'  <div class="head rv"><div><p class="kick">Concepts clés</p><h2>Les concepts,<br>expliqués simplement.</h2></div>'
        f'<p>Une fiche par concept : une définition simple, des exemples de terrain, comment dimensionner et choisir (ou, en informatique et en IA, une méthode de choix), et un peu d\'histoire.</p></div>\n'
        f'  <div class="ckgrid">{tiles}</div>\n  <a class="btn btn-ink" href="concepts/">Voir tous les concepts clés</a>\n </div>\n</section>\n<!--CONCEPTS-FIN-->\n')
import re as _re
for f in ['public/index.html', 'home_tpl.html']:
    s = open(f, encoding='utf-8').read()
    if '<!--CONCEPTS-DEBUT-->' in s:
        s = _re.sub(r'<!--CONCEPTS-DEBUT-->.*?<!--CONCEPTS-FIN-->\n', lambda m: bloc, s, flags=_re.S)
    else:
        s = s.replace('<section class="blk grid" id="semaine"', bloc + '\n<section class="blk grid" id="semaine"', 1)
    if 'href="concepts/">Concepts clés</a>' not in s:
        s = s.replace('<a href="#poles">Les pôles</a>', '<a href="#poles">Les pôles</a><a href="concepts/">Concepts clés</a>', 1)
    open(f, 'w', encoding='utf-8').write(s)
print('accueil ok')
