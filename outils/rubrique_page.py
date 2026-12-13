#!/usr/bin/env python3
"""Crée la page d'une rubrique (thème) « en préparation » à partir du modèle de la page Stratégie.
Usage : python3 outils/rubrique_page.py architecture-bioclimatique bim-et-plans
Données : rubriques.py (nom, couleurs, description, sujets envisagés, icône), outils/donnees_poles.py (pôle, sujets proposés),
public/data/concepts.json (fiches concepts du thème, voir CONCEPTS_DU_THEME ci-dessous)."""
import re, html, sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); sys.path.insert(0, HERE); os.chdir(ROOT)
from rubriques import R
from donnees_poles import SUJETS, POLES
E = lambda x: html.escape(x, quote=True)
CONCEPTS_DU_THEME = {'architecture-bioclimatique': ['ventilation-naturelle'], 'bim-et-plans': ['bim']}
cs = {c['slug']: c for c in json.load(open('public/data/concepts.json', encoding='utf-8'))}
tpl = open('public/strategie/index.html', encoding='utf-8').read()
for slug in sys.argv[1:]:
    _, nom, c, t, desc, envis, icon = next(r for r in R if r[0] == slug)
    n, pslug, pnom = next((p[0], p[1], p[2]) for p in POLES if slug in p[6])
    s = tpl.replace('--c:#6B4C8A;--ct:#ECE5F2', f'--c:{c};--ct:{t}')
    s = s.replace('Stratégie · Core &amp; Nexus', f'{E(nom)} · Core &amp; Nexus')
    s = s.replace('Marchés, clients, positionnement : prendre du recul sur l&#x27;activité industrielle.', E(desc))
    s = s.replace('core-nexus-tkzi.onrender.com/strategie/', f'core-nexus-tkzi.onrender.com/{slug}/')
    s = re.sub(r'(<header><div class="w"><div class="ic"><svg viewBox="0 0 48 48">).*?(</svg>)', lambda m: m.group(1) + icon + m.group(2), s, 1, flags=re.S)
    s = s.replace('<a href="../poles/management-strategie-et-veille/">Pôle 06 · Management, stratégie et veille</a>', f'<a href="../poles/{pslug}/">Pôle {n:02d} · {E(pnom)}</a>')
    s = s.replace('<h1>Stratégie</h1>', f'<h1>{E(nom)}</h1>')
    cl = ''.join(f'<li><a href="/concepts/{k}/">{E(cs[k]["titre"])}</a></li>' for k in CONCEPTS_DU_THEME.get(slug, []) if k in cs)
    s = re.sub(r'<h2>Les sujets envisagés</h2><ul>.*?</ul>', lambda m: '<h2>Les sujets envisagés</h2><ul>' + ''.join(f'<li>{E(x)}</li>' for x in envis) + '</ul>' + (f'<h2>Les concepts clés</h2><ul>{cl}</ul>' if cl else ''), s, 1, flags=re.S)
    s = re.sub(r'<div class="prop"><h2>Les sujets proposés</h2><ol>.*?</ol>', lambda m: '<div class="prop"><h2>Les sujets proposés</h2><ol>' + ''.join(f'<li>{E(x)}</li>' for x in SUJETS.get(slug, [])) + '</ol>', s, 1, flags=re.S)
    s = re.sub(r'<!--HREFLANG-->.*?<!--/HREFLANG-->', '', s, flags=re.S)
    os.makedirs(f'public/{slug}', exist_ok=True)
    open(f'public/{slug}/index.html', 'w', encoding='utf-8').write(s)
    print('ok', slug)
