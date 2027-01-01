#!/usr/bin/env python3
"""Série « Concevoir un R+2 » (16 épisodes).
Données : a-paraitre/serie-r-plus-2/episodes/epNN.py (un fichier par épisode) ;
fichiers à copier (plans et figures en SVG, rendus) : a-paraitre/serie-r-plus-2/assets/.
Liste des épisodes publiés : a-paraitre/serie-r-plus-2/publies.json  (ex. [1, 2]).
Lancer depuis la racine du dépôt :  python3 outils/serie_r2.py
Écrit : public/serie-r-plus-2/index.html (sommaire), public/serie-r-plus-2/<slug>/index.html pour chaque épisode publié,
et copie les fichiers listés dans « fichiers » de chaque épisode publié vers public/serie-r-plus-2/.
Aucune date n'est affichée. Les épisodes non publiés apparaissent « À venir », sans lien."""
import os, sys, json, html, shutil, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); os.chdir(ROOT)
from donnees_poles import POLES
SRC = 'a-paraitre/serie-r-plus-2'; OUT = os.environ.get('SERIE_OUT', 'public/serie-r-plus-2')  # SERIE_OUT : dossier de test
OUT_EN = OUT.replace('public/', 'public/en/', 1) if OUT.startswith('public/') else OUT + '/en'
BASE = "https://core-nexus-tkzi.onrender.com"
E = lambda s: html.escape(s, quote=True)
P = {n: dict(n=n, slug=s, nom=nm, c=c, ct=t) for n, s, nm, c, t, d, _ in POLES}
SERIE = "Concevoir un R+2"

# n, slug, pôle, titre court, question
EPISODES = [
 (1, '01-le-projet-et-la-parcelle', 7, "Le projet, l'équipe et le terrain", 'Que faut-il savoir avant de dessiner le premier trait ?'),
 (2, '02-regles-et-permis-de-construire', 7, 'Les règles et le permis de construire', 'Que peut-on construire sur 500 m² en ville, et qui doit signer ?'),
 (3, '03-soleil-vent-et-pluie', 7, 'Soleil, vent et pluie', "Comment placer la maison pour qu'elle reste fraîche et au sec ?"),
 (4, '04-organiser-les-pieces', 7, 'Organiser les pièces', "Comment passe-t-on d'une liste de pièces à un plan ?"),
 (5, '05-dimensionner-et-meubler', 7, 'Dimensionner et meubler', 'Comment savoir si une pièce est assez grande ?'),
 (6, '06-escalier-portes-et-fenetres', 7, "L'escalier, les portes et les fenêtres", 'Comment monter sans peine, voir clair et pouvoir sortir ?'),
 (7, '07-reseaux-dans-le-plan', 7, 'Les réseaux dans le plan', 'Où placer la fosse, la bâche, le groupe et les gaines ?'),
 (8, '08-trame-et-descente-de-charges', 1, 'La trame et la descente de charges', "Comment le poids de la maison descend-il jusqu'au sol ?"),
 (9, '09-poutres-bael-eurocode-2', 1, 'Les poutres : BAEL 91 et Eurocode 2', "Combien d'acier faut-il dans une poutre, selon les deux règlements ?"),
 (10, '10-poteaux-bael-eurocode-2', 1, 'Les poteaux : BAEL 91 et Eurocode 2', 'Pourquoi un poteau court peut-il quand même flamber ?'),
 (11, '11-fondations', 1, 'Les fondations', 'Comment poser la maison sur le sol ?'),
 (12, '12-plomberie-et-assainissement', 2, 'Plomberie et assainissement', "Comment l'eau arrive-t-elle, et où repart-elle ?"),
 (13, '13-climatisation-et-ventilation', 2, 'Climatisation et ventilation', 'Quelle puissance de climatiseur pour un séjour en climat tropical ?'),
 (14, '14-electricite-et-eclairage', 3, 'Électricité et éclairage', 'Quels circuits, quelles protections et combien de lampes ?'),
 (15, '15-materiaux-et-ambiance', 7, 'Matériaux et ambiance', 'Comment choisir des matières qui durent et des couleurs qui vont ensemble ?'),
 (16, '16-dossier-final', 7, 'Le dossier final', 'Que contient un dossier prêt à construire, et comment le contrôler ?'),
]
N = len(EPISODES)
EN_T = {  # titres et questions en anglais (sommaire et navigation de la version /en/)
 1: ('The project, the team and the plot', 'What must we know before drawing the first line?'),
 2: ('Rules and building permit', 'What can be built on a 500 m² urban plot, and who must sign?'),
 3: ('Sun, wind and rain', 'How should the house be placed to stay cool and dry?'),
 4: ('Organising the rooms', 'How do we go from a list of rooms to a floor plan?'),
 5: ('Sizing and furnishing', 'How do we know whether a room is big enough?'),
 6: ('Staircase, doors and windows', 'How do we climb easily, see clearly and get out safely?'),
 7: ('Services in the plan', 'Where do the septic tank, water tank, generator and shafts go?'),
 8: ('Structural grid and load take-down', 'How does the weight of the house reach the ground?'),
 9: ('Beams: BAEL 91 and Eurocode 2', 'How much steel does a beam need under each code?'),
 10: ('Columns: BAEL 91 and Eurocode 2', 'Why can even a short column buckle?'),
 11: ('Foundations', 'How do we set the house on the ground?'),
 12: ('Plumbing and drainage', 'How does water arrive, and where does it go?'),
 13: ('Air conditioning and ventilation', 'How powerful should a living-room air conditioner be in a tropical climate?'),
 14: ('Electricity and lighting', 'Which circuits, which protective devices and how many lamps?'),
 15: ('Materials and atmosphere', 'How do we choose materials that last and colours that go together?'),
 16: ('The final set of documents', 'What goes into a set of drawings ready to build, and how is it checked?'),
}
POLE_EN = {1: 'Mechanics and structures', 2: 'Energy and processes', 3: 'Electrical and automation', 7: 'Architecture'}
L = {
 'fr': dict(serie=SERIE, ep='épisode', sur='sur', pole='Pôle', srcs='Sources', suite='La suite de la série', prev='Précédent', next='Suivant',
            somm='Sommaire', les=f'Les {N} épisodes', avenir='à venir', AVENIR='À venir', crumb='Série R+2 · épisode {n} sur {N}', tag='Croquis Core &amp; Nexus', zoom='Toucher le dessin pour l’agrandir',
            avert="Document pédagogique : les valeurs de l'exemple illustrent une démarche. Un projet réel doit être conçu, calculé et signé par des professionnels habilités, avec une étude de sol.",
            join='Rejoindre le groupe', foot_home='Accueil', foot_serie='La série R+2', foot_poles='Tous les pôles', foot_cpt='Concepts clés', locale='fr_FR'),
 'en': dict(serie='Designing a three-storey building', ep='episode', sur='of', pole='Division', srcs='Sources', suite='The rest of the series', prev='Previous', next='Next',
            somm='Contents', les=f'The {N} episodes', avenir='coming soon', AVENIR='Coming soon', crumb='Three-storey series · episode {n} of {N}', tag='Core &amp; Nexus sketch', zoom='Tap the drawing to enlarge it',
            avert="Teaching material: the values of the example illustrate a method. A real project must be designed, calculated and signed by qualified professionals, with a soil investigation.",
            join='Join the group', foot_home='Home', foot_serie='The three-storey series', foot_poles='All divisions', foot_cpt='Key concepts', locale='en_GB'),
}
def T(n, lang): return (EPISODES[n-1][3], EPISODES[n-1][4]) if lang == 'fr' else EN_T[n]
def PN(n, lang): return P[n]['nom'] if lang == 'fr' else POLE_EN.get(n, P[n]['nom'])

def load(n):
    f = f'{SRC}/episodes/ep{n:02d}.py'
    spec = importlib.util.spec_from_file_location(f'ep{n:02d}', f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    droites = lambda v: v.replace('\u2019', "'") if isinstance(v, str) else {k: droites(x) for k, x in v.items()} if isinstance(v, dict) else type(v)(droites(x) for x in v) if isinstance(v, (list, tuple)) else v
    return droites(m.EP)

def head(title, desc, url, img, c, ct, lang='fr', dim=(1200, 630)):
    loc = L[lang]['locale']
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="icon" href="/logo.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Core &amp; Nexus">
<meta property="og:locale" content="{loc}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{BASE}/{url}">
<meta property="og:image" content="{BASE}/{img}">
<meta property="og:image:width" content="{dim[0]}">
<meta property="og:image:height" content="{dim[1]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="{c}">
<link rel="stylesheet" href="/concepts/concepts.css"><link rel="stylesheet" href="/concepts/serie.css">
<style>:root{{--c:{c};--ct:{ct}}}</style></head><body>
"""

def top(crumb, url, lang='fr'):
    return (f'<div class="top"><div class="wrap"><a class="brand" href="/"><img src="/logo.png" alt="">Core &amp; Nexus</a>'
            f'<a class="crumb" href="{url}">{E(crumb)}</a><a class="join" href="/#rejoindre">{L[lang]["join"]}</a></div></div>\n')

def FOOT(lang='fr'):
    l = L[lang]
    return (f'<footer><div class="wrap">Core &amp; Nexus · Engineering Community · <a href="/">{l["foot_home"]}</a> · '
            f'<a href="/serie-r-plus-2/">{l["foot_serie"]}</a> · <a href="/poles/">{l["foot_poles"]}</a> · <a href="/concepts/">{l["foot_cpt"]}</a></div></footer>\n<script src="/concepts/serie.js" defer></script>\n</body></html>\n')

def published():
    if os.environ.get('SERIE_PUB'): return sorted(int(x) for x in os.environ['SERIE_PUB'].split(','))
    try: return sorted(set(json.load(open(f'{SRC}/publies.json'))))
    except FileNotFoundError: return [1]

def ep_url(n): return f"/serie-r-plus-2/{EPISODES[n-1][1]}/"

import re
def rendu(nom, alt, leg):
    """rendu réaliste fait par le projet Revit : assets/rendus/<nom>.jpg ; tant qu'il manque, l'emplacement reste vide"""
    if not os.path.exists(f'{SRC}/assets/rendus/{nom}.jpg'): return f'<!-- rendu attendu : {nom}.jpg -->'
    from PIL import Image
    w, h = Image.open(f'{SRC}/assets/rendus/{nom}.jpg').size; u = f'/serie-r-plus-2/rendus/{nom}'
    ss = f' srcset="{u}-800.jpg 800w, {u}.jpg {w}w" sizes="(max-width:1160px) 94vw, 1100px"' if os.path.exists(f'{SRC}/assets/rendus/{nom}-800.jpg') else ''
    return f'<figure class="fig rendu"><img src="{u}.jpg"{ss} alt="{E(alt)}" width="{w}" height="{h}" loading="lazy"><figcaption>{E(leg)}</figcaption></figure>'
def videos(ep, lang):
    """vidéos courtes verticales : ep['videos'] = [(nom, titre, durée, description)], fichiers assets/videos/<nom>.mp4 et .jpg"""
    o = ''
    for nom, t, d, desc in ep['videos']:
        for x in ('mp4', 'jpg'): assert os.path.exists(f'{SRC}/assets/videos/{nom}.{x}'), f'{nom}.{x}'
        u = f'/serie-r-plus-2/videos/{nom}'
        o += (f'<figure><video controls controlslist="nodownload" playsinline preload="none" poster="{u}.jpg" src="{u}.mp4" width="720" height="1280" aria-label="{E(t)}"></video>'
              f'<figcaption><b>{E(t)}</b> <span>{d}</span><br>{E(desc)}</figcaption></figure>')
    return f'<div class="vids">{o}</div>'   # une seule vidéo à la fois : concepts/serie.js
def film(ep, nom):
    """grande vidéo verticale avec son texte et ses chapitres : ep['films'][nom] = (titre, texte HTML, [(seconde, chapitre)]) ;
    fichiers assets/videos/<nom>.mp4, .jpg et .fr.vtt"""
    t, txt, ch = ep['films'][nom]; u = f'/serie-r-plus-2/videos/{nom}'
    for x in ('mp4', 'jpg', 'fr.vtt'): assert os.path.exists(f'{SRC}/assets/videos/{nom}.{x}'), f'{nom}.{x}'
    c = ''.join(f'<li><button type="button" data-t="{s}"><i>{int(s)//60}:{int(s)%60:02d}</i>{E(x)}</button></li>' for s, x in ch)
    return (f'<div class="film"><video controls controlslist="nodownload" playsinline preload="none" poster="{u}.jpg" src="{u}.mp4" width="720" height="1280" aria-label="{E(t)}">'
            f'<track kind="captions" srclang="fr" label="Français" src="{u}.fr.vtt"></video><div>{txt}{f"<ul class=chp>{c}</ul>" if c else ""}</div></div>')
def corps(h, ep, lang):
    if '{{videos}}' in h: h = h.replace('{{videos}}', videos(ep, lang))
    h = re.sub(r'\{\{film:([\w-]+)\}\}', lambda m: film(ep, m[1]), h)
    def r(m):
        alt, leg = ep['rendus'][m[1]]; return rendu(m[1], alt, leg)
    h = re.sub(r'\{\{rendu:([\w-]+)\}\}', r, h)
    if lang == 'en': h = re.sub(r'/serie-r-plus-2/((?:plans|figures)/[\w-]+)\.(svg|pdf)', lambda m: f'/serie-r-plus-2/{m[1]}-en.{m[2]}' if os.path.exists(f'{SRC}/assets/{m[1]}-en.{m[2]}') else m[0], h)
    def z(m):
        src = re.search(r'src="([^"]+)"', m[2])[1]; cl = ' plan' if '/plans/' in src else ''
        return f'<figure class="fig{cl}"><button type="button" class="zoom" data-grand="{src}" title="{L[lang]["zoom"]}">{m[2]}</button>'
    return re.sub(r'<figure class="fig( plan)?">\s*(<img [^>]*src="/serie-r-plus-2/(?:plans|figures)/[^>]*>)', z, h)
def page(ep0, pub, lang='fr'):
    ep = dict(ep0, **ep0.get('en', {})) if lang == 'en' else ep0
    l = L[lang]
    n = ep['num']; p = P[ep['pole']]
    sec = ep['sections']
    toc = "".join(f'<a href="#{s["id"]}">{E(s["toc"])}</a>' for s in sec) + f'<a href="#sources">{l["srcs"]}</a>'
    title = f"{ep['titre']} · {'Série R+2' if lang == 'fr' else 'Three-storey series'} · Core & Nexus"
    ap = [r for r in ep.get('rendus', {}) if os.path.exists(f'{SRC}/assets/rendus/{r}-800.jpg')]   # aperçu du lien : le premier rendu de l'épisode
    h = head(title, ep['chapo'], f"{'en/' if lang == 'en' else ''}serie-r-plus-2/{ep['slug']}/", f"serie-r-plus-2/rendus/{ap[0]}-800.jpg" if ap else f"poles/{p['slug']}/apercu.png", p['c'], p['ct'], lang, (800, 500) if ap else (1200, 630))
    h += top(l['crumb'].format(n=n, N=N), "/serie-r-plus-2/", lang)
    h += (f'<header class="hero grid"><div class="wrap"><div><a class="serie-tag" href="/serie-r-plus-2/">{E(l["serie"])} · {l["ep"]} {n} {l["sur"]} {N}</a>'
          f'<p class="kick">{l["pole"]} {p["n"]:02d} · {E(PN(p["n"], lang))}</p><h1>{E(ep["titre"])}</h1><p class="q">{E(ep["question"])}</p>'
          f'<p class="lede">{E(ep["chapo"])}</p><nav class="toc" aria-label="{l["somm"]}">{toc}</nav></div>'
          f'<div class="sheet">{ep["hero_svg"]}<span class="tag">{l["tag"]}</span></div></div></header>\n<main>\n')
    alt = False
    for s_ in sec:
        h += f'<section class="blk{" p" if alt else ""}" id="{s_["id"]}"><div class="wrap"><h2>{E(s_["titre"])}</h2>{corps(s_["html"], ep, lang)}</div></section>\n'
        alt = not alt
    li = "".join(f'<li>{E(t)}' + (f' <a href="{E(u)}">{E(u)}</a>' if u else '') + '</li>' for t, u in ep['sources'])
    h += (f'<section class="blk{" p" if alt else ""}" id="sources"><div class="wrap"><div class="col"><h2>{l["srcs"]}</h2><ol class="srcs">{li}</ol>'
          f'<p class="small">{E(l["avert"])}</p></div></div></section>\n')
    alt = not alt
    def card(m, lab):
        if m < 1 or m > N: return '<span><small>&nbsp;</small><b>&nbsp;</b></span>'
        t = T(m, lang)[0]
        if m in pub: return f'<a href="{ep_url(m)}"><small>{lab} · {l["ep"]} {m}</small><b>{E(t)}</b></a>'
        return f'<span><small>{lab} · {l["ep"]} {m} · {l["avenir"]}</small><b>{E(t)}</b></span>'
    h += (f'<section class="blk{" p" if alt else ""}"><div class="wrap"><h2>{l["suite"]}</h2><div class="epnav">{card(n-1, l["prev"])}'
          f'<a href="/serie-r-plus-2/"><small>{l["somm"]}</small><b>{l["les"]}</b></a>{card(n+1, l["next"])}</div>')
    liens = [(t, u) for t, u in ep.get('liens', []) if u not in [ep_url(m) for m in range(1, N+1) if m not in pub]]   # pas de lien vers un épisode à venir
    if liens:
        h += '<div class="btns">' + "".join(f'<a class="b" href="{E(u)}">{E(t)}</a>' for t, u in liens) + '</div>'
    h += '</div></section>\n</main>\n' + FOOT(lang)
    d = (OUT_EN if lang == 'en' else OUT) + f"/{ep['slug']}"
    os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html', 'w', encoding='utf-8').write(h)

HUB = {
 'fr': dict(
   title=f"{SERIE} · série en {N} épisodes · Core & Nexus", crumb="Série · Concevoir un R+2",
   desc=("Une maison de trois logements sur un terrain de 500 m², du premier croquis au dossier final : les règles, le climat, les pièces et les meubles, "
         "la structure au BAEL 91 et à l'Eurocode 2, l'eau, le froid, l'électricité, les matières et les couleurs."),
   kick=f"Série · {N} épisodes", q="Du plan d'architecte aux calculs de l'ingénieur, sur un seul bâtiment.",
   toc=("Les épisodes", "Le bâtiment", "La méthode"),
   intro=("On part du terrain et des règles, on organise la maison, on la calcule, on y fait passer l'eau, l'air et le courant, puis on rassemble tout dans un dossier. "
          "L'architecture est rangée dans le pôle 07, la structure dans le pôle 01, l'eau et le froid dans le pôle 02, l'électricité dans le pôle 03."),
   bat="La maison de la série : Le Claustra",
   batl=["<b>Lieu :</b> un terrain de 20 × 25 m (500 m²) en ville, rue au sud.",
         "<b>Programme :</b> trois logements identiques, un par niveau, avec un escalier commun. Chacun a un séjour ouvert sur la cuisine, deux chambres, une salle de bains et une salle d'eau privée, soit environ 93 m².",
         "<b>Façade :</b> des lames de bois devant une chambre, un cadre de pierre devant le séjour, et un grand claustra de terre cuite qui éclaire et ventile l'escalier.",
         "<b>Structure :</b> ossature en béton armé, trame de 4 travées de 3,80 m sur 2 travées de 4,00 m, poteaux 25 × 25, poutres 20 × 40, planchers à corps creux 16+4, semelles isolées et longrines.",
         "<b>Fil rouge :</b> chaque épisode reprend la même maison, avec les mêmes cotes, du terrain jusqu'au dossier final."],
   met="La méthode",
   metl=["Chaque cote a une origine écrite : un livre d'architecture, un texte de loi, une norme, ou l'usage.",
         "Chaque calcul est fait pas à pas, puis contrôlé par un script indépendant.",
         "La structure est calculée deux fois, au BAEL 91 révisé 99 et à l'Eurocode 2, avec les mêmes données, pour voir les écarts et les comprendre.",
         "Les hypothèses sont écrites une fois, puis on avance : sol, climat, coupures d'eau, habitudes de la famille.",
         "Document pédagogique : un projet réel doit être conçu, calculé et signé par des professionnels habilités."]),
 'en': dict(
   title=f"Designing a three-storey building · {N}-episode series · Core & Nexus", crumb="Series · A three-storey building",
   desc=("A house with three flats on a 500 m² plot, from the first sketch to the final set of documents: rules, climate, rooms and furniture, "
         "the structure to BAEL 91 and Eurocode 2, water, cooling, electricity, materials and colours."),
   kick=f"Series · {N} episodes", q="From the architect's drawings to the engineer's calculations, on a single building.",
   toc=("The episodes", "The building", "The method"),
   intro=("We start from the plot and the rules, organise the house, calculate it, bring in water, air and power, then gather everything in one set of documents. "
          "Architecture belongs to Division 07, structure to Division 01, water and cooling to Division 02, electricity to Division 03."),
   bat="The house of the series: Le Claustra",
   batl=["<b>Site:</b> a 20 × 25 m (500 m²) urban plot, with the street on the south side.",
         "<b>Brief:</b> three identical flats, one per level, with a shared staircase. Each has a living room open to the kitchen, two bedrooms, a bathroom and a private shower room, about 93 m².",
         "<b>Front:</b> timber slats in front of a bedroom, a stone frame in front of the living room, and a tall terracotta screen that lights and ventilates the staircase.",
         "<b>Structure:</b> reinforced concrete frame, grid of 4 bays of 3.80 m by 2 bays of 4.00 m, 25 × 25 columns, 20 × 40 beams, 16+4 hollow-block floors, pad footings and ground beams.",
         "<b>Common thread:</b> every episode works on the same house, with the same dimensions, from the plot to the final set of documents."],
   met="The method",
   metl=["Every dimension has a stated origin: an architecture book, a law, a standard, or common practice.",
         "Every calculation is done step by step, then checked by an independent script.",
         "The structure is designed twice, to BAEL 91 (revised 1999) and to Eurocode 2, with the same input data, to see the differences and understand them.",
         "Assumptions are written down once, then we move on: soil, climate, water cuts, family habits.",
         "Teaching material: a real project must be designed, calculated and signed by qualified professionals."]),
}

def hub(pub, eps, lang='fr'):
    p7 = P[7]; H = HUB[lang]; l = L[lang]
    h = head(H['title'], H['desc'], f"{'en/' if lang == 'en' else ''}serie-r-plus-2/", f"poles/{p7['slug']}/apercu.png", p7['c'], p7['ct'], lang)
    h += top(H['crumb'], "/poles/", lang)
    svg = open(f'{SRC}/assets/figures/hub.svg', encoding='utf-8').read() if os.path.exists(f'{SRC}/assets/figures/hub.svg') else ''
    if lang == 'en':
        for a, b in (("Croquis de la maison de trois niveaux : lames de bois, cadre de pierre et claustra de terre cuite, sur ses fondations", "Sketch of the three-storey house: timber slats, stone frame and terracotta screen, on its foundations"), ('>archi<', '>architecture<'), ('>eau, air,<', '>water, air,<'), ('>électricité<', '>power<'), ('>une même maison, 16 épisodes<', '>one house, 16 episodes<')):
            assert a in svg, a
            svg = svg.replace(a, b)
    t1, t2, t3 = H['toc']
    h += (f'<header class="hero grid"><div class="wrap"><div><p class="kick">{E(H["kick"])}</p><h1>{E(l["serie"])}</h1>'
          f'<p class="q">{E(H["q"])}</p>'
          f'<p class="lede">{E(H["desc"])}</p><nav class="toc"><a href="#episodes">{t1}</a><a href="#batiment">{t2}</a><a href="#methode">{t3}</a><a href="{DOSSIER}">{DOS[lang]["lien"]}</a></nav></div>'
          f'<div class="sheet">{svg}<span class="tag">{l["tag"]}</span></div></div></header>\n<main>\n')
    lis = ""
    for n, slug, pole, t, q in EPISODES:
        t, q = T(n, lang)
        pc = P[pole]['c']
        if n in pub:
            v = f'rendus/ep{n:02d}-vignette.jpg'; im = f'<img class="vg" src="/serie-r-plus-2/{v}" alt="" width="96" height="96" loading="lazy">' if os.path.exists(f'{SRC}/assets/{v}') else ''
            lis += (f'<li{" class=vgn" if im else ""} style="--pc:{pc}"><span class="no">{n:02d}</span>{im}<a href="{ep_url(n)}"><b>{E(t)}</b><span>{E(q)}</span></a>'
                    f'<em>{l["pole"]} {pole:02d} · {E(PN(pole, lang))}</em></li>')
        else:
            lis += (f'<li class="soon" style="--pc:{pc}"><span class="no">{n:02d}</span><span><b>{E(t)}</b><span>{E(q)}</span></span>'
                    f'<em>{l["AVENIR"]}</em></li>')
    h += f'<section class="blk" id="episodes"><div class="wrap"><h2>{l["les"]}</h2><p class="intro">{E(H["intro"])}</p><ol class="eplist">{lis}</ol></div></section>\n'
    h += (f'<section class="blk p" id="batiment"><div class="wrap"><div class="col"><h2>{H["bat"]}</h2><ul class="lst">'
          + "".join(f'<li>{x}</li>' for x in H['batl']) + f'</ul><div class="btns"><a class="b i" href="{DOSSIER}">{DOS[lang]["bouton"]}</a></div></div></div></section>\n')
    h += (f'<section class="blk" id="methode"><div class="wrap"><div class="col"><h2>{H["met"]}</h2><ul class="lst">'
          + "".join(f'<li>{E(x)}</li>' for x in H['metl']) + '</ul></div></div></section>\n</main>\n' + FOOT(lang))
    d = OUT_EN if lang == 'en' else OUT
    os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html', 'w', encoding='utf-8').write(h)

DOSSIER = '/serie-r-plus-2/dossier-de-plans/'
DOS = {
 'fr': dict(lien='Les plans', bouton='Voir les plans de la maison', titre='Les plans de la maison', crumb='Série R+2 · Les plans', kick='Dossier de plans · {n} planches A3',
   q="Ce que l'on dessine et calcule avant de construire, planche par planche.",
   lede="Du plan de situation aux notes de calcul, voici le dossier du Claustra. Chaque planche dit à quoi elle sert, qui la prépare et ce qu'on y lit.",
   aide="Touchez une planche pour l'ouvrir, puis touchez-la encore pour lire les détails.",
   avert="Document pédagogique, à regarder en ligne. Le sol, les reculs et les charges sont des hypothèses : un projet réel doit être conçu, calculé et signé par des professionnels habilités.",
   retour="Revenir à la série", planche='Planche'),
 'en': dict(lien='The drawings', bouton='See the drawings of the house', titre='The drawings of the house', crumb='Three-storey series · The drawings', kick='Set of drawings · {n} A3 sheets',
   q="What we draw and calculate before building, sheet by sheet.",
   lede="From the location plan to the calculation notes, here is the set for Le Claustra. Each sheet says what it is for, who prepares it and what it shows. The sheets themselves are in French.",
   aide="Tap a sheet to open it, then tap it again to read the details.",
   avert="Teaching material, to be viewed online. Soil, setbacks and loads are assumptions: a real project must be designed, calculated and signed by qualified professionals.",
   retour="Back to the series", planche='Sheet'),
}
def dossier(lang='fr'):
    """page des planches A3, en images ; données : planches.py"""
    spec = importlib.util.spec_from_file_location('planches', f'{SRC}/planches.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    d = DOS[lang]; p7 = P[7]; en = lang == 'en'
    nb = sum(1 for g in m.GROUPES for x in g[2] if x[0] != '00')
    h = head(f"{d['titre']} · Le Claustra · Core & Nexus", d['lede'], f"{'en/' if en else ''}serie-r-plus-2/dossier-de-plans/", "serie-r-plus-2/rendus/ep01-rue-800.jpg", p7['c'], p7['ct'], lang, (800, 500))
    h += top(d['crumb'], "/serie-r-plus-2/", lang)
    ancre = lambda g: 'g-' + g[2][-1][0].split('-')[0].lower()
    toc = ''.join(f'<a href="#{ancre(g)}">{E(g[1] if en else g[0])}</a>' for g in m.GROUPES)
    h += (f'<header class="hero grid"><div class="wrap"><div><p class="kick">{E(d["kick"].format(n=nb))}</p><h1>{E(d["titre"])}</h1><p class="q">{E(d["q"])}</p><p class="lede">{E(d["lede"])}</p><nav class="toc">{toc}</nav></div>'
          f'<div class="sheet"><img src="/serie-r-plus-2/planches/AR-01-640.webp" alt="" width="640" height="453" style="display:block;width:100%;height:auto"><span class="tag">AR-01</span></div></div></header>\n<main>\n')
    for k, g in enumerate(m.GROUPES):
        h += f'<section class="blk{" p" if k % 2 else ""}" id="{ancre(g)}"><div class="wrap"><h2>{E(g[1] if en else g[0])}</h2>' + (f'<p>{E(d["aide"])}</p>' if not k else '') + '<div class="pls">'
        for r, fr, an in g[2]:
            t = an if en else fr; u = f'/serie-r-plus-2/planches/{r}'; num = '' if r == '00' else r
            h += (f'<button type="button" class="zoom" data-grand="{u}.webp" data-titre="{E((num + " · " if num else "") + t)}"><img src="{u}-640.webp" alt="{E(d["planche"] + " " + num + " : " + t if num else t)}" width="640" height="453" loading="lazy" draggable="false">'
                  f'<b>{num or "&nbsp;"}</b><span>{E(t)}</span></button>')
            for x in ('', '-640'):
                os.makedirs(f'{OUT}/planches', exist_ok=True); shutil.copy2(f'{SRC}/assets/planches/{r}{x}.webp', f'{OUT}/planches/{r}{x}.webp')
        h += '</div></div></section>\n'
    h += f'<section class="blk p"><div class="wrap"><p class="small">{E(d["avert"])}</p><div class="btns"><a class="b i" href="/serie-r-plus-2/">{E(d["retour"])}</a></div></div></section>\n</main>\n' + FOOT(lang)
    o = (OUT_EN if en else OUT) + '/dossier-de-plans'; os.makedirs(o, exist_ok=True)
    open(f'{o}/index.html', 'w', encoding='utf-8').write(h)

def copy_files(ep):
    rels = list(ep.get('fichiers', []))
    for s_ in ep['sections']: rels += re.findall(r'/serie-r-plus-2/((?:plans|figures|calculs)/[\w-]+\.\w+)', s_['html'])
    # règle de la série : aucun document à télécharger sur le site, les plans sont montrés en images
    assert not [r for r in rels if r.endswith(('.pdf', '.xlsx'))], rels
    rels += [re.sub(r'\.(svg|pdf)$', r'-en.\1', r) for r in rels]
    rels += [f'rendus/{r}{x}.jpg' for r in ep.get('rendus', {}) for x in ('', '-800')] + [f"rendus/ep{ep['num']:02d}-vignette.jpg"]
    rels += [f'videos/{v[0]}.{x}' for v in ep.get('videos', []) for x in ('mp4', 'jpg')]
    rels += [f'videos/{v}.{x}' for v in ep.get('films', {}) for x in ('mp4', 'jpg', 'fr.vtt')]
    for rel in dict.fromkeys(rels):
        s = f'{SRC}/assets/{rel}'; d = f'{OUT}/{rel}'
        if not os.path.exists(s):
            assert rel not in ep.get('fichiers', []), s
            continue
        os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy2(s, d)

if __name__ == '__main__':
    pub = published()
    eps = {}
    for n in pub:
        ep = load(n); eps[n] = ep
        assert ep['num'] == n and ep['slug'] == EPISODES[n-1][1]
        copy_files(ep); page(ep, pub)
        if ep.get('en'): page(ep, pub, 'en')
    hub(pub, eps)
    hub(pub, eps, 'en')
    dossier(); dossier('en')
    print('Publiés :', pub)
