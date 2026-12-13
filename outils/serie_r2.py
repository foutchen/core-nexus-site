#!/usr/bin/env python3
"""Série « Concevoir un R+2 à Pointe-Noire » (13 épisodes, un par semaine).
Données : a-paraitre/serie-r-plus-2/episodes/epNN.py (un fichier par épisode) ;
fichiers à copier (plans PDF/SVG, classeur Excel, figures) : a-paraitre/serie-r-plus-2/assets/.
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
SERIE = "Concevoir un R+2 à Pointe-Noire"

# n, slug, pôle, titre court, question
EPISODES = [
 (1, '01-le-projet-et-la-parcelle', 7, "Le projet et la parcelle", "Que peut-on construire sur une parcelle de 500 m² en ville ?"),
 (2, '02-soleil-vent-et-orientation', 7, "Soleil, vent et orientation", "Comment placer le bâtiment pour qu'il reste frais ?"),
 (3, '03-organiser-l-espace-et-les-plans', 7, "Organiser l'espace : circulations et plans", "Comment passe-t-on d'une liste de pièces à un plan ?"),
 (4, '04-livrables-de-l-architecte', 7, "Les livrables de l'architecte et la réglementation", "Quels documents l'architecte doit-il produire, au Congo, en France et aux États-Unis ?"),
 (5, '05-outils-de-l-architecte', 7, "Les outils numériques de l'architecte et le BIM", "Avec quels logiciels l'architecte dessine-t-il et vérifie-t-il son projet ?"),
 (6, '06-trame-coffrage-descente-de-charges', 1, "De l'architecture à la structure : trame, coffrage et descente de charges", "Comment le poids du bâtiment descend-il jusqu'au sol ?"),
 (7, '07-poutres-bael-eurocode-2', 1, "Les poutres : BAEL 91 et Eurocode 2", "Combien d'acier faut-il dans une poutre, selon les deux règlements ?"),
 (8, '08-poteaux-bael-eurocode-2', 1, "Les poteaux : BAEL 91 et Eurocode 2", "Pourquoi un poteau court peut-il quand même flamber ?"),
 (9, '09-semelles-et-longrines', 1, "Semelles et longrines : BAEL 91 et Eurocode 2", "Comment poser le bâtiment sur le sol ?"),
 (10, '10-livrables-et-outils-structure', 1, "Les livrables et les outils de l'ingénieur structure", "Qu'est-ce qu'une note de calcul, et qui la signe ?"),
 (11, '11-plomberie', 2, "La plomberie du R+2", "Quel diamètre de tuyau pour alimenter trois logements ?"),
 (12, '12-climatisation-et-ventilation', 2, "Climatisation et ventilation", "Quelle puissance de climatiseur pour un séjour à Pointe-Noire ?"),
 (13, '13-electricite-du-batiment', 3, "L'électricité du bâtiment", "Quelle section de câble et quelles protections pour un logement ?"),
]
N = len(EPISODES)
EN_T = {  # titres et questions en anglais (sommaire et navigation de la version /en/)
 1: ("The project and the plot", "What can be built on a 500 m² urban plot?"),
 2: ("Sun, wind and orientation", "How should the building be placed to stay cool?"),
 3: ("Organising space: circulation and drawings", "How do we go from a list of rooms to a floor plan?"),
 4: ("The architect's deliverables and the regulations", "Which documents must the architect produce in Congo, France and the United States?"),
 5: ("The architect's digital tools and BIM", "Which software does the architect use to draw and check the design?"),
 6: ("From architecture to structure: grid, formwork plan and load take-down", "How does the weight of the building reach the ground?"),
 7: ("Beams: BAEL 91 and Eurocode 2", "How much steel does a beam need under each code?"),
 8: ("Columns: BAEL 91 and Eurocode 2", "Why can even a short column buckle?"),
 9: ("Footings and ground beams: BAEL 91 and Eurocode 2", "How do we set the building on the ground?"),
 10: ("The structural engineer's deliverables and tools", "What is a calculation report, and who signs it?"),
 11: ("Plumbing for the three-storey building", "Which pipe diameter supplies three flats?"),
 12: ("Air conditioning and ventilation", "How powerful should the air conditioner of a living room in Pointe-Noire be?"),
 13: ("The building's electrical installation", "Which cable size and which protective devices for a flat?"),
}
POLE_EN = {1: 'Mechanics and structures', 2: 'Energy and processes', 3: 'Electrical and automation', 7: 'Architecture'}
L = {
 'fr': dict(serie=SERIE, ep='épisode', sur='sur', pole='Pôle', srcs='Sources', suite='La suite de la série', prev='Précédent', next='Suivant',
            somm='Sommaire', les=f'Les {N} épisodes', avenir='à venir', AVENIR='À venir', crumb='Série R+2 · épisode {n} sur {N}', tag='Croquis Core &amp; Nexus',
            avert="Document pédagogique : les valeurs de l'exemple illustrent une démarche. Un projet réel doit être conçu, calculé et signé par des professionnels habilités, avec une étude de sol.",
            join='Rejoindre le groupe', foot_home='Accueil', foot_serie='La série R+2', foot_poles='Tous les pôles', foot_cpt='Concepts clés', locale='fr_FR'),
 'en': dict(serie='Designing a three-storey building in Pointe-Noire', ep='episode', sur='of', pole='Division', srcs='Sources', suite='The rest of the series', prev='Previous', next='Next',
            somm='Contents', les=f'The {N} episodes', avenir='coming soon', AVENIR='Coming soon', crumb='Three-storey series · episode {n} of {N}', tag='Core &amp; Nexus sketch',
            avert="Teaching material: the values of the example illustrate a method. A real project must be designed, calculated and signed by qualified professionals, with a soil investigation.",
            join='Join the group', foot_home='Home', foot_serie='The three-storey series', foot_poles='All divisions', foot_cpt='Key concepts', locale='en_GB'),
}
def T(n, lang): return (EPISODES[n-1][3], EPISODES[n-1][4]) if lang == 'fr' else EN_T[n]
def PN(n, lang): return P[n]['nom'] if lang == 'fr' else POLE_EN.get(n, P[n]['nom'])

def load(n):
    f = f'{SRC}/episodes/ep{n:02d}.py'
    spec = importlib.util.spec_from_file_location(f'ep{n:02d}', f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.EP

def head(title, desc, url, img, c, ct, lang='fr'):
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
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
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
            f'<a href="/serie-r-plus-2/">{l["foot_serie"]}</a> · <a href="/poles/">{l["foot_poles"]}</a> · <a href="/concepts/">{l["foot_cpt"]}</a></div></footer>\n</body></html>\n')

def published():
    if os.environ.get('SERIE_PUB'): return sorted(int(x) for x in os.environ['SERIE_PUB'].split(','))
    try: return sorted(set(json.load(open(f'{SRC}/publies.json'))))
    except FileNotFoundError: return [1]

def ep_url(n): return f"/serie-r-plus-2/{EPISODES[n-1][1]}/"

def page(ep0, pub, lang='fr'):
    ep = dict(ep0, **ep0.get('en', {})) if lang == 'en' else ep0
    l = L[lang]
    n = ep['num']; p = P[ep['pole']]
    sec = ep['sections']
    toc = "".join(f'<a href="#{s["id"]}">{E(s["toc"])}</a>' for s in sec) + f'<a href="#sources">{l["srcs"]}</a>'
    title = f"{ep['titre']} · {'Série R+2' if lang == 'fr' else 'Three-storey series'} · Core & Nexus"
    h = head(title, ep['chapo'], f"{'en/' if lang == 'en' else ''}serie-r-plus-2/{ep['slug']}/", f"poles/{p['slug']}/apercu.png", p['c'], p['ct'], lang)
    h += top(l['crumb'].format(n=n, N=N), "/serie-r-plus-2/", lang)
    h += (f'<header class="hero grid"><div class="wrap"><div><a class="serie-tag" href="/serie-r-plus-2/">{E(l["serie"])} · {l["ep"]} {n} {l["sur"]} {N}</a>'
          f'<p class="kick">{l["pole"]} {p["n"]:02d} · {E(PN(p["n"], lang))}</p><h1>{E(ep["titre"])}</h1><p class="q">{E(ep["question"])}</p>'
          f'<p class="lede">{E(ep["chapo"])}</p><nav class="toc" aria-label="{l["somm"]}">{toc}</nav></div>'
          f'<div class="sheet">{ep["hero_svg"]}<span class="tag">{l["tag"]}</span></div></div></header>\n<main>\n')
    alt = False
    for s_ in sec:
        h += f'<section class="blk{" p" if alt else ""}" id="{s_["id"]}"><div class="wrap"><h2>{E(s_["titre"])}</h2>{s_["html"]}</div></section>\n'
        alt = not alt
    li = "".join(f'<li>{E(t)}' + (f' <a href="{E(u)}">{E(u)}</a>' if u else '') + '</li>' for t, u in ep['sources'])
    h += (f'<section class="blk{" p" if alt else ""}" id="sources"><div class="wrap"><div class="col"><h2>{l["srcs"]}</h2><ol class="srcs">{li}</ol>'
          f'<p class="small">{E(l["avert"])}</p></div></div></section>\n')
    alt = not alt
    def card(m, lab):
        if m < 1 or m > N: return '<span><small>&nbsp;</small><b>—</b></span>'
        t = T(m, lang)[0]
        if m in pub: return f'<a href="{ep_url(m)}"><small>{lab} · {l["ep"]} {m}</small><b>{E(t)}</b></a>'
        return f'<span><small>{lab} · {l["ep"]} {m} · {l["avenir"]}</small><b>{E(t)}</b></span>'
    h += (f'<section class="blk{" p" if alt else ""}"><div class="wrap"><h2>{l["suite"]}</h2><div class="epnav">{card(n-1, l["prev"])}'
          f'<a href="/serie-r-plus-2/"><small>{l["somm"]}</small><b>{l["les"]}</b></a>{card(n+1, l["next"])}</div>')
    if ep.get('liens'):
        h += '<div class="btns">' + "".join(f'<a class="b" href="{E(u)}">{E(t)}</a>' for t, u in ep['liens']) + '</div>'
    h += '</div></section>\n</main>\n' + FOOT(lang)
    d = (OUT_EN if lang == 'en' else OUT) + f"/{ep['slug']}"
    os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html', 'w', encoding='utf-8').write(h)

HUB = {
 'fr': dict(
   title=f"{SERIE} · série en {N} épisodes · Core & Nexus", crumb="Série · Concevoir un R+2",
   desc=("Un immeuble R+2 de trois logements sur une parcelle de 500 m², de la conception de l'architecte au calcul de la structure "
         "au BAEL 91 et à l'Eurocode 2, puis la plomberie, la climatisation et l'électricité. Un épisode par semaine."),
   kick=f"Série · {N} épisodes · un par semaine", q="Du plan d'architecte aux calculs de l'ingénieur, sur un seul bâtiment.",
   toc=("Les épisodes", "Le bâtiment", "La méthode"),
   intro=("Les épisodes d'architecture sont rangés dans le pôle 07 Architecture, ceux de structure dans le pôle 01 Mécanique et structures, "
          "la plomberie et la climatisation dans le pôle 02 Énergie et procédés, l'électricité dans le pôle 03 Électricité et automatisme. Un nouvel épisode chaque semaine."),
   bat="Le bâtiment de la série",
   batl=["<b>Lieu :</b> une parcelle de 20 × 25 m (500 m²) en ville, à Pointe-Noire, rue au sud.",
         "<b>Programme :</b> un petit immeuble R+2 de trois logements de type F3 (environ 98 m² habitables chacun), un par niveau, avec un escalier commun.",
         "<b>Structure :</b> ossature en béton armé, trame de 4 travées de 3,80 m sur 2 travées de 4,00 m, poteaux 25 × 25, poutres 20 × 40, planchers à corps creux 16+4, semelles isolées et longrines.",
         "<b>Fil rouge :</b> chaque épisode reprend le même bâtiment, de la parcelle jusqu'au tableau électrique."],
   met="La méthode",
   metl=["Chaque calcul est fait pas à pas, contrôlé par un script indépendant, et repris dans un classeur Excel téléchargeable dont les formules sont actives.",
         "La structure est calculée deux fois, au BAEL 91 révisé 99 et à l'Eurocode 2, avec les mêmes données, pour voir les écarts et les comprendre.",
         "Les règles citées viennent des textes (lois, normes) ou de sources publiques nommées ; ce qui n'a pas pu être vérifié est dit comme tel.",
         "Document pédagogique : un projet réel doit être conçu, calculé et signé par des professionnels habilités."]),
 'en': dict(
   title=f"Designing a three-storey building in Pointe-Noire · {N}-episode series · Core & Nexus", crumb="Series · A three-storey building",
   desc=("A ground-plus-two building with three flats on a 500 m² plot, from the architect's design to the structural calculation "
         "to BAEL 91 and Eurocode 2, then plumbing, air conditioning and electrical work. One episode a week."),
   kick=f"Series · {N} episodes · one a week", q="From the architect's drawings to the engineer's calculations, on a single building.",
   toc=("The episodes", "The building", "The method"),
   intro=("The architecture episodes belong to Division 07 Architecture, the structural ones to Division 01 Mechanics and structures, "
          "plumbing and air conditioning to Division 02 Energy and processes, electrical work to Division 03 Electrical and automation. A new episode every week. The episodes are published in French first."),
   bat="The building of the series",
   batl=["<b>Site:</b> a 20 × 25 m (500 m²) urban plot in Pointe-Noire, Republic of Congo, with the street on the south side.",
         "<b>Brief:</b> a small ground-plus-two building with three two-bedroom flats (about 98 m² of living area each), one per level, with a shared staircase.",
         "<b>Structure:</b> reinforced concrete frame, grid of 4 bays of 3.80 m by 2 bays of 4.00 m, 25 × 25 columns, 20 × 40 beams, 16+4 hollow-block floors, pad footings and ground beams.",
         "<b>Common thread:</b> every episode works on the same building, from the plot to the distribution board."],
   met="The method",
   metl=["Every calculation is done step by step, checked by an independent script, and repeated in a downloadable Excel workbook with live formulas.",
         "The structure is designed twice, to BAEL 91 (revised 1999) and to Eurocode 2, with the same input data, to see the differences and understand them.",
         "The rules quoted come from the texts themselves (laws, standards) or from named public sources; anything that could not be checked is said so.",
         "Teaching material: a real project must be designed, calculated and signed by qualified professionals."]),
}

def hub(pub, eps, lang='fr'):
    p7 = P[7]; H = HUB[lang]; l = L[lang]
    h = head(H['title'], H['desc'], f"{'en/' if lang == 'en' else ''}serie-r-plus-2/", f"poles/{p7['slug']}/apercu.png", p7['c'], p7['ct'], lang)
    h += top(H['crumb'], "/poles/", lang)
    svg = open(f'{SRC}/assets/figures/hub.svg', encoding='utf-8').read() if os.path.exists(f'{SRC}/assets/figures/hub.svg') else ''
    if lang == 'en':
        svg = svg.replace("Croquis d'un petit immeuble de trois niveaux avec balcons au sud, poteaux et poutres en béton armé, tuyaux et câbles", "Sketch of a small three-level building with south balconies, reinforced concrete columns and beams, pipes and cables").replace('>archi<', '>architecture<').replace('>eau, clim,<', '>water, AC,<').replace('>électricité<', '>electrical<').replace('un même bâtiment, 13 épisodes', 'one building, 13 episodes')
    t1, t2, t3 = H['toc']
    h += (f'<header class="hero grid"><div class="wrap"><div><p class="kick">{E(H["kick"])}</p><h1>{E(l["serie"])}</h1>'
          f'<p class="q">{E(H["q"])}</p>'
          f'<p class="lede">{E(H["desc"])}</p><nav class="toc"><a href="#episodes">{t1}</a><a href="#batiment">{t2}</a><a href="#methode">{t3}</a></nav></div>'
          f'<div class="sheet">{svg}<span class="tag">{l["tag"]}</span></div></div></header>\n<main>\n')
    lis = ""
    for n, slug, pole, t, q in EPISODES:
        t, q = T(n, lang)
        pc = P[pole]['c']
        if n in pub:
            lis += (f'<li style="--pc:{pc}"><span class="no">{n:02d}</span><a href="{ep_url(n)}"><b>{E(t)}</b><span>{E(q)}</span></a>'
                    f'<em>{l["pole"]} {pole:02d} · {E(PN(pole, lang))}</em></li>')
        else:
            lis += (f'<li class="soon" style="--pc:{pc}"><span class="no">{n:02d}</span><span><b>{E(t)}</b><span>{E(q)}</span></span>'
                    f'<em>{l["AVENIR"]}</em></li>')
    h += f'<section class="blk" id="episodes"><div class="wrap"><h2>{l["les"]}</h2><p class="intro">{E(H["intro"])}</p><ol class="eplist">{lis}</ol></div></section>\n'
    h += (f'<section class="blk p" id="batiment"><div class="wrap"><div class="col"><h2>{H["bat"]}</h2><ul class="lst">'
          + "".join(f'<li>{x}</li>' for x in H['batl']) + '</ul></div></div></section>\n')
    h += (f'<section class="blk" id="methode"><div class="wrap"><div class="col"><h2>{H["met"]}</h2><ul class="lst">'
          + "".join(f'<li>{E(x)}</li>' for x in H['metl']) + '</ul></div></div></section>\n</main>\n' + FOOT(lang))
    d = OUT_EN if lang == 'en' else OUT
    os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html', 'w', encoding='utf-8').write(h)

def copy_files(ep):
    for rel in ep.get('fichiers', []):
        s = f'{SRC}/assets/{rel}'; d = f'{OUT}/{rel}'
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
    print('Publiés :', pub)
