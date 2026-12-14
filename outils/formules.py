#!/usr/bin/env python3
"""Formules animées : page /formules/ (FR) et /en/formules/ (EN), encart sur l'accueil (FR, EN, home_tpl.html)
et encart dans les fiches concepts liées. Les animations elles-mêmes sont dans public/formules.js et public/formules.css.
Lancer depuis la racine du dépôt, puis outils/menu.py :  python3 outils/formules.py"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
SITE = 'https://core-nexus-tkzi.onrender.com'
V = __import__('hashlib').sha1(open('public/formules.js', 'rb').read() + open('public/formules.css', 'rb').read() + open('public/formules-plus.js', 'rb').read()).hexdigest()[:8]
ASSETS = f'<link rel="stylesheet" href="/formules.css?v={V}"><script src="/formules.js?v={V}" defer></script>'
# la page complète charge aussi la bibliothèque complémentaire (93 formules à courbe + tables d'unités), avant formules.js
ASSETS_PAGE = f'<link rel="stylesheet" href="/formules.css?v={V}"><script src="/formules-plus.js?v={V}" defer></script><script src="/formules.js?v={V}" defer></script>'

LISTE = [('meca', 'Mécanique', 'Mechanics'), ('auto', 'Automatique', 'Control engineering'), ('autom', 'Automatisme', 'Automation'),
         ('elec', 'Électricité', 'Electrical'), ('electronique', 'Électronique', 'Electronics'), ('thermique', 'Thermique', 'Heat transfer'), ('energie', 'Énergie', 'Energy'),
         ('thermo', 'Thermodynamique', 'Thermodynamics'), ('rdm', 'Résistance des matériaux', 'Strength of materials'),
         ('fluides', 'Mécanique des fluides', 'Fluid mechanics'), ('info', 'Informatique', 'Computing')]
N = 110

TX = {
 'fr': dict(lang='fr', loc='fr_FR', url='/formules/', home='/', titre="Les formules d'ingénierie, animées",
            desc="110 formules d'ingénierie à manipuler, 10 par domaine, de la mécanique à l'informatique, avec un convertisseur d'unités dans chaque domaine : engrenages, réponse d'un système, logique à contacts, triphasé, LED, éolienne, gaz parfaits, Reynolds, flambement… Bougez les curseurs, le schéma réagit.",
            kick='Formules animées · Tous les pôles', q='Bougez les curseurs, regardez la formule travailler',
            lede="Chaque formule est posée comme au bureau d'études : le schéma, la formule encadrée, les valeurs de départ. Changez une valeur et le schéma, le calcul et le verdict se mettent à jour. Elles sont rangées par domaine, 10 par domaine : choisissez le vôtre dans la barre de filtres. Chaque domaine finit par un convertisseur d'unités avec son tableau. Les valeurs sont réalistes (profilés IPE, tubes, pompes, LED, moteurs), les déformations sont exagérées pour être visibles.",
            lire='Comment lire', lire_l=["Les <b>curseurs</b> changent les données. Le résultat en gras est recalculé à chaque mouvement.",
                                         "Les <b>flèches jaune moutarde</b> sont les efforts ou les flux ; le <b>bordeaux</b> signale un dépassement (plastification, flambement, flèche trop grande).",
                                         "Le bouton <b>❚❚</b> en haut à droite du schéma met l'animation en pause.",
                                         "Sur les cartes à <b>courbe</b>, le point bordeaux est votre calcul ; la courbe montre comment le résultat varie avec la première donnée.",
                                         "Le <b>convertisseur</b> en bas de chaque domaine : choisissez la grandeur, tapez une valeur, le tableau la donne dans toutes les unités usuelles.",
                                         "Ces calculs sont pédagogiques : un vrai dimensionnement suit les normes (Eurocodes, BAEL, NF EN) et prend des coefficients de sécurité."],
            fin="Une formule à ajouter ? Proposez-la dans le groupe WhatsApp.", b1='Les concepts clés', b2='Rejoindre le groupe',
            crumb='Formules animées', foot='Accueil', cpt='/concepts/',
            hk='Formules animées', hh="Les formules,<br>en mouvement.", hp="110 formules d'ingénierie, 10 par domaine, avec un convertisseur d'unités (mécanique, automatique, automatisme, électricité, électronique, thermique, énergie, thermodynamique, RDM, mécanique des fluides, informatique). Bougez un curseur, le schéma et le calcul réagissent. Essayez ici la flèche d'une poutre.",
            hb="Voir les 110 formules et le convertisseur", box_k='Formule animée', box_h='Manipulez la formule', box_a='Toutes les formules animées'),
 'en': dict(lang='en', loc='en_GB', url='/en/formules/', home='/en/', titre='Engineering formulas, animated',
            desc="110 engineering formulas to play with, 10 per field, from mechanics to computing, with a unit converter in each field: gears, step response, ladder logic, three-phase, LEDs, wind turbines, ideal gas, Reynolds, buckling… Move the sliders, the drawing responds.",
            kick='Animated formulas · All divisions', q='Move the sliders, watch the formula at work',
            lede="Each formula is laid out as in a design office: the drawing, the boxed formula, starting values. Change a value and the drawing, the calculation and the verdict update. They are grouped by field, 10 per field: pick yours in the filter bar. Each field ends with a unit converter and its table. Values are realistic (IPE sections, tubes, pumps, LEDs, motors); deformations are exaggerated so you can see them.",
            lire='How to read', lire_l=["The <b>sliders</b> change the inputs. The bold result is recalculated as you move.",
                                        "<b>Mustard arrows</b> are forces or flows; <b>burgundy</b> flags a limit exceeded (yielding, buckling, excessive deflection).",
                                        "The <b>❚❚</b> button at the top right of the drawing pauses the animation.",
                                        "On <b>curve</b> cards, the burgundy dot is your calculation; the curve shows how the result changes with the first input.",
                                        "The <b>converter</b> at the end of each field: pick a quantity, type a value, the table gives it in every usual unit.",
                                        "These calculations are for learning: real design follows the codes (Eurocodes, EN standards) and uses safety factors."],
            fin="A formula to add? Suggest it in the WhatsApp group.", b1='Key concepts', b2='Join the group',
            crumb='Animated formulas', foot='Home', cpt='/en/concepts/',
            hk='Animated formulas', hh="Formulas,<br>in motion.", hp="110 engineering formulas, 10 per field, with a unit converter (mechanics, control, automation, electrical, electronics, heat, energy, thermodynamics, strength of materials, fluids, computing). Move a slider, the drawing and the calculation respond. Try a beam deflection here.",
            hb="See the 110 formulas and the converter", box_k='Animated formula', box_h='Play with the formula', box_a='All animated formulas'),
}


def page(L):
    t = TX[L]
    idx = ''.join(f'<a href="#d-{k}">{fr if L == "fr" else en}</a>' for k, fr, en in LISTE)
    alt_fr, alt_en = SITE + TX['fr']['url'], SITE + TX['en']['url']
    lire = ''.join(f'<li>{x}</li>' for x in t['lire_l'])
    return f'''<!DOCTYPE html><html lang="{t['lang']}"><head><meta charset="utf-8"><title>{t['titre']} · Core &amp; Nexus</title>
<meta name="description" content="{t['desc']}">
<link rel="icon" href="/logo.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Core &amp; Nexus">
<meta property="og:locale" content="{t['loc']}">
<meta property="og:title" content="{t['titre']} · Core &amp; Nexus">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{SITE}{t['url']}">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#8A6200">
<link rel="stylesheet" href="/concepts/concepts.css">
<style>:root{{--c:#8A6200;--ct:#F4EAD0}}.fx-all{{margin-top:8px}}.lire{{padding-left:20px}}.lire li{{margin-bottom:6px}}.btns{{display:flex;flex-wrap:wrap;gap:12px;margin-top:18px}}.btns a{{border:2px solid var(--ink);border-radius:999px;padding:10px 20px;text-decoration:none;font-weight:600;background:#fff}}.btns a.i{{background:var(--ink);color:#fff}}</style>
<link rel="alternate" hreflang="fr" href="{alt_fr}"><link rel="alternate" hreflang="en" href="{alt_en}">
{ASSETS_PAGE}</head><body>
<div class="top"><div class="wrap"><a class="brand" href="{t['home']}"><img src="/logo.png" alt="">Core &amp; Nexus</a><a class="crumb" href="{t['url']}">{t['crumb']}</a><a class="join" href="{t['home']}#rejoindre">{t['b2']}</a></div></div>
<header class="hero grid"><div class="wrap"><div><p class="kick">{t['kick']}</p><h1>{t['titre']}</h1><p class="q">{t['q']}</p>
<p class="lede">{t['lede']}</p><nav class="fx-idx">{idx}</nav></div></div></header>
<main>
<section class="blk"><div class="wrap"><div class="col"><h2>{t['lire']}</h2><ul class="lire">{lire}</ul></div></div></section>
<section class="blk p"><div class="wrap"><div class="fx-all"></div></div></section>
<section class="blk"><div class="wrap"><div class="col"><p>{t['fin']}</p><div class="btns"><a class="i" href="{t['cpt']}">{t['b1']}</a><a href="{t['home']}#rejoindre">{t['b2']}</a></div></div></div></section>
</main>
<footer><div class="wrap">Core &amp; Nexus · Engineering Community · <a href="{t['home']}">{t['foot']}</a> · <a href="{t['cpt']}">{t['b1']}</a></div></footer>
</body></html>'''


def bloc_accueil(L):
    t = TX[L]
    chips = ''.join(f'<a href="{t["url"]}#d-{k}">{x[0] if L == "fr" else x[1]}</a>' for k, *x in LISTE)
    return (f'<!--FORMULES--><section class="blk" id="formules" style="border-top:2px solid var(--ink)">{ASSETS}'
            f'<div class="wrap"><div class="head rv"><div><p class="kick">{t["hk"]}</p><h2>{t["hh"]}</h2></div><p>{t["hp"]}</p></div>'
            f'<div class="fx" data-f="fleche" data-court></div><nav class="fx-idx" style="margin-bottom:22px">{chips}</nav>'
            f'<a class="btn btn-ink" href="{t["url"]}">{t["hb"]}</a></div></section><!--/FORMULES-->')


def bloc_concept(L, f):
    t = TX[L]
    return (f'<!--FX--><section class="blk p" id="formule-animee">{ASSETS}<div class="wrap"><h2>{t["box_h"]}</h2>'
            f'<div class="fx" data-f="{f}"></div><p><a href="{t["url"]}">{t["box_a"]} →</a></p></div></section><!--/FX-->')


def poser(path, bloc, marque_ouv, marque_fer, avant):
    s = open(path, encoding='utf-8').read()
    s = re.sub(re.escape(marque_ouv) + '.*?' + re.escape(marque_fer), '', s, flags=re.S)
    if avant not in s:
        print('!! repère absent', path); return
    s = s.replace(avant, bloc + avant, 1)
    open(path, 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    for L in ('fr', 'en'):
        d = 'public' + TX[L]['url']; os.makedirs(d, exist_ok=True)
        open(d + 'index.html', 'w', encoding='utf-8').write(page(L))
    for path, L in (('public/index.html', 'fr'), ('home_tpl.html', 'fr'), ('public/en/index.html', 'en')):
        poser(path, bloc_accueil(L), '<!--FORMULES-->', '<!--/FORMULES-->', '<!--DEVINE-DEBUT-->')
    for slug, f in (('contrainte-et-limite-elastique', 'traction'), ('flambement', 'euler'), ('coefficient-d-echange-global', 'paroi'), ('cavitation-et-npsh', 'pompe')):
        for pre, L in (('public/concepts/', 'fr'), ('public/en/concepts/', 'en')):
            p = f'{pre}{slug}/index.html'
            if os.path.exists(p):
                poser(p, bloc_concept(L, f), '<!--FX-->', '<!--/FX-->', '<section class="blk p" id="exemples">')
    print('ok', V)
