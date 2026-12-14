#!/usr/bin/env python3
"""Impression 3D : actualités et salons. Page /mecanique/impression-3d-actualites/ (FR) et /en/... (EN),
bouton dans la rubrique #p20, ligne sur la carte du pôle 01 de l'accueil. Relancer outils/menu.py ensuite.
Pour mettre à jour : modifier ACTUS et SALONS ci-dessous (toujours avec la source), puis relancer."""
import os, re
from html import escape
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
SITE = 'https://core-nexus-tkzi.onrender.com'
URL = {'fr': '/mecanique/impression-3d-actualites/', 'en': '/en/mecanique/impression-3d-actualites/'}
MAJ = {'fr': 'Mis à jour le 14 décembre 2026', 'en': 'Updated 14 December 2026'}

UNE = dict(
    src='https://www.metal-am.com/formnext-2026-welcomes-38477-visitors-and-highlights-industrial-adoption-of-metal-am/',
    fr=dict(k='Salon · 17 au 20 novembre 2026 · Francfort', t="Formnext 2026 : l'impression 3D passe en mode production",
            p=["Le grand salon mondial de la fabrication additive a réuni <b>38 477 visiteurs</b> et <b>765 exposants</b> à Francfort, sur environ 47 000 m². Un peu plus de visiteurs qu'en 2025, mais moins d'exposants : le marché se resserre autour des acteurs solides.",
               "Le message des organisateurs : les nouveautés ne cherchent plus à prouver que « ça marche », mais que ça se met à l'échelle. Les thèmes forts étaient l'automatisation des lignes, l'impression robotisée de grandes pièces (le WAAM, dépôt de fil métallique à l'arc) et les progrès en métal comme en polymère.",
               "Exception à noter : Formnext 2027 aura lieu plus tôt que d'habitude, du <b>26 au 29 octobre 2027</b>, avec la conférence DDMC du Fraunhofer sur place."],
            r="Pour un ingénieur, la question n'est plus « peut-on imprimer cette pièce ? » mais « combien coûte-t-elle, à quelle cadence, et comment la contrôle-t-on ? »."),
    en=dict(k='Trade show · 17 to 20 November 2026 · Frankfurt', t='Formnext 2026: 3D printing shifts into production mode',
            p=["The world's leading additive manufacturing show drew <b>38,477 visitors</b> and <b>765 exhibitors</b> to Frankfurt, over about 47,000 m². Slightly more visitors than in 2025 but fewer exhibitors: the market is consolidating around solid players.",
               "The organisers' message: new products no longer try to prove that \"it works\", but that it scales. Key themes were line automation, robotic printing of large parts (WAAM, wire arc additive manufacturing) and progress in both metal and polymer.",
               "Worth noting: Formnext 2027 moves earlier than usual, <b>26 to 29 October 2027</b>, with Fraunhofer's DDMC conference on site."],
            r="For an engineer, the question is no longer \"can we print this part?\" but \"what does it cost, at what rate, and how do we inspect it?\"."))

ACTUS = [
 dict(src='https://www.voxelmatters.com/japanese-railway-company-launches-3d-printed-station-platform-project/', dom='gc',
      fr=dict(k='11 décembre 2026 · Génie civil', t='Au Japon, des quais de gare imprimés en 3D',
              p="La compagnie ferroviaire JR West, avec sa filiale JR West Innovations et la société Serendix, étudie l'impression 3D de béton pour construire les structures porteuses des quais. Après une première gare imprimée au Japon en 2025, l'objectif est de construire vite et moins cher, alors que la main-d'œuvre du bâtiment manque. Les quais doivent tenir la foule et les séismes, et l'espacement des poteaux est pensé pour l'entretien.",
              r="Le béton imprimé quitte la maison témoin pour l'ouvrage d'infrastructure, avec ses exigences de charges et de séisme."),
      en=dict(k='11 December 2026 · Civil engineering', t='In Japan, 3D printed railway platforms',
              p="Rail operator JR West, with its subsidiary JR West Innovations and the firm Serendix, is studying concrete 3D printing for platform support structures. After Japan's first printed station in 2025, the aim is faster, cheaper construction as building labour runs short. Platforms must carry crowds and withstand earthquakes, and column spacing is designed for maintenance access.",
              r="Printed concrete moves from show houses to infrastructure, with real load and seismic requirements.")),
 dict(src='https://www.voxelmatters.com/snapmaker-u1-reaches-200000-units-shipped-a-first-for-toolchanger-3d-printers/', dom='meca',
      fr=dict(k='9 décembre 2026 · Imprimantes de bureau', t="200 000 imprimantes à changeur d'outils : le multimatériau se démocratise",
              p="Snapmaker annonce avoir livré 200 000 exemplaires de sa U1, une première pour une imprimante à changeur d'outils. Au lieu de purger la buse à chaque changement de couleur ou de matière, la machine change de tête d'impression : beaucoup moins de déchets en multimatériau. Le prix promotionnel annoncé est de 699 dollars.",
              r="Imprimer une pièce rigide avec des zones souples (TPU) ou un support soluble devient accessible à un atelier ou une école."),
      en=dict(k='9 December 2026 · Desktop printers', t='200,000 toolchanger printers: multi-material goes mainstream',
              p="Snapmaker says it has shipped 200,000 units of its U1, a first for a toolchanger printer. Instead of purging the nozzle at every colour or material change, the machine swaps print heads: far less waste in multi-material printing. The announced holiday price is 699 dollars.",
              r="Printing a rigid part with soft (TPU) zones or soluble supports becomes affordable for a workshop or a school.")),
 dict(src='https://www.voxelmatters.com/nc-state-and-ornl-3d-print-full-size-tungsten-tiles-for-fusion-tokamak/', dom='en',
      fr=dict(k='7 novembre 2026 · Énergie', t='Des tuiles en tungstène imprimées résistent au plasma de fusion',
              p="L'université NC State, le laboratoire national d'Oak Ridge (ORNL) et JEOL ont imprimé des tuiles de divertor en tungstène en taille réelle, par fusion de poudre au faisceau d'électrons. Installées en juillet dans le tokamak DIII-D, elles ont supporté 74 décharges de plasma sans dommage. Le tungstène fond à 3 422 °C et se fissure facilement : l'imprimer était un vrai défi.",
              r="La fabrication additive sert aussi aux matériaux « impossibles » à usiner, là où les conditions sont les plus dures."),
      en=dict(k='7 November 2026 · Energy', t='3D printed tungsten tiles survive fusion plasma',
              p="NC State University, Oak Ridge National Laboratory (ORNL) and JEOL printed full-size tungsten divertor tiles by electron-beam powder bed fusion. Installed in July in the DIII-D tokamak, they withstood 74 plasma discharges without damage. Tungsten melts at 3,422 °C and cracks easily: printing it was a real challenge.",
              r="Additive manufacturing also serves materials that are \"impossible\" to machine, where conditions are harshest.")),
 dict(src='https://www.voxelmatters.com/stuttgart-researchers-develop-am-fuel-injector-for-gas-turbines/', dom='en',
      fr=dict(k='29 septembre 2026 · Énergie', t="Un injecteur imprimé pour des turbines à gaz à l'hydrogène",
              p="L'université de Stuttgart a conçu un injecteur de combustible imprimé en métal pour turbines à gaz, capable de brûler hydrogène, carburants de synthèse et combustibles classiques avec peu d'émissions. Le dessin tolère la rugosité naturelle des pièces imprimées, qui gênait jusqu'ici une injection régulière. Le projet est financé à hauteur de 1,5 million d'euros et vise la modernisation de turbines existantes.",
              r="Sur une turbine, l'impression 3D permet des canaux internes impossibles à percer, et donc une combustion plus propre."),
      en=dict(k='29 September 2026 · Energy', t='A printed injector for hydrogen gas turbines',
              p="The University of Stuttgart designed a metal-printed fuel injector for gas turbines that can burn hydrogen, synthetic fuels and conventional fuels with low emissions. The design tolerates the natural roughness of printed parts, which used to disturb steady injection. The project has 1.5 million euros of funding and targets retrofitting existing turbines.",
              r="On a turbine, 3D printing allows internal channels that cannot be drilled, hence cleaner combustion.")),
]

# date ISO de début, date lisible FR/EN, nom, lieu FR/EN, à voir FR/EN, source
SALONS = [
 ('2026-12-16', '16 au 18 déc. 2026', '16–18 Dec 2026', 'TCT Japan', 'Tokyo, Japon', 'Tokyo, Japan', "Le rendez-vous japonais du prototypage et de la fabrication additive.", "Japan's prototyping and additive manufacturing show.", 'https://3druck.com/events/tct-japan-2026/'),
 ('2027-01-11', '11 au 13 janv. 2027', '11–13 Jan 2027', '3D PrintXpo India', 'Inde', 'India', "Le salon indien de l'impression 3D, marché en forte croissance.", "India's 3D printing show, a fast-growing market.", 'https://3druck.com/events/3d-printxpo-india-2027/'),
 ('2027-02-23', '23 au 25 févr. 2027', '23–25 Feb 2027', 'ADDITƐD', 'Espagne', 'Spain', "Salon international de la fabrication additive et de l'impression 3D.", "International additive manufacturing and 3D printing fair.", 'https://3druck.com/events/addit%c9%9bd-2027-international-additive-manufacturing-and-3d-printing-fair/'),
 ('2027-03-02', '2 au 4 mars 2027', '2–4 Mar 2027', 'JEC World', 'Paris, France', 'Paris, France', "Le salon mondial des composites, avec l'impression de fibres continues.", "The world composites show, including continuous-fibre printing.", 'https://3druck.com/events/jec-world-2027/'),
 ('2027-03-14', '14 au 18 mars 2027', '14–18 Mar 2027', 'AMUG Conference', 'États-Unis', 'United States', "La conférence des utilisateurs : retours d'expérience concrets.", "The users' conference: hands-on lessons learned.", 'https://www.amug.com/amug-conference/'),
 ('2027-03-15', '15 au 18 mars 2027', '15–18 Mar 2027', 'Global Industrie', 'Lyon, France (Eurexpo)', 'Lyon, France (Eurexpo)', "Le grand salon industriel francophone, avec un espace fabrication additive.", "The major French-speaking industry show, with an additive manufacturing area.", 'https://www.global-industrie.com/en'),
 ('2027-04-05', '5 au 8 avr. 2027', '5–8 Apr 2027', 'Hannover Messe', 'Hanovre, Allemagne', 'Hanover, Germany', "Foire industrielle mondiale, espace allègement et fabrication additive.", "World industrial fair, lightweight and additive manufacturing area.", 'https://3druck.com/events/hannover-messe-2027-lightweight-additive-manufacturing/'),
 ('2027-04-12', '12 au 15 avr. 2027', '12–15 Apr 2027', 'RAPID + TCT', 'Detroit, États-Unis', 'Detroit, United States', "Le grand salon nord-américain, de la première pièce à la production.", "North America's main show, from first print to production.", 'https://www.rapid3devent.com/event/event-overview/'),
 ('2027-05-27', '27 au 29 mai 2027', '27–29 May 2027', 'TCT Asia', 'Chine', 'China', "Le plus grand salon asiatique, très présent sur les machines métal.", "Asia's largest show, strong on metal machines.", 'https://3druck.com/events/tct-asia-2027/'),
 ('2027-10-26', '26 au 29 oct. 2027', '26–29 Oct 2027', 'Formnext', 'Francfort, Allemagne', 'Frankfurt, Germany', "La référence mondiale. Exceptionnellement en octobre en 2027.", "The world reference. Exceptionally in October in 2027.", 'https://formnext.mesago.com/'),
]

TX = dict(
 fr=dict(lang='fr', loc='fr_FR', titre="Impression 3D : actualités et salons", crumb='Mécanique · Impression 3D', home='/', join='Rejoindre le groupe',
         kick='Mécanique · Impression 3D · Veille', q="Ce qui bouge dans la fabrication additive, et où aller la voir",
         lede="Une sélection d'actualités utiles à un ingénieur, expliquées simplement, et le calendrier des principaux salons. Chaque information renvoie à sa source.",
         desc="Actualités de l'impression 3D (Formnext 2026, béton imprimé, tungstène pour la fusion, turbines à hydrogène) et calendrier des salons 2027.",
         une='À la une', actus='Les actualités', retenir='À retenir : ', source='Source', salons='Les salons à venir',
         th=('Dates', 'Salon', 'Lieu', 'Ce qu\'on y voit'), passe='passé',
         conseils='Bien préparer la visite d\'un salon', cl=["Venez avec <b>une pièce réelle</b> (ou son plan) : les exposants répondent mieux à un cas concret qu'à une question générale.",
             "Demandez le <b>coût par pièce</b> et la <b>cadence</b>, pas seulement le prix de la machine. Le post-traitement (support, usinage, traitement thermique) pèse souvent autant que l'impression.",
             "Regardez les <b>contrôles</b> proposés : tomographie, essais mécaniques, traçabilité de la poudre.",
             "Les conférences gratuites et les espaces « start-up » montrent souvent les idées de l'année suivante."],
         retour="L'impression 3D expliquée", plans='Plans à imprimer', foot='Accueil', meca='Mécanique',
         mois=['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.']),
 en=dict(lang='en', loc='en_GB', titre='3D printing: news and trade shows', crumb='Mechanics · 3D printing', home='/en/', join='Join the group',
         kick='Mechanics · 3D printing · Watch', q='What is moving in additive manufacturing, and where to see it',
         lede='A selection of news useful to an engineer, explained simply, and the calendar of the main trade shows. Each item links to its source.',
         desc='3D printing news (Formnext 2026, printed concrete, tungsten for fusion, hydrogen turbines) and the 2027 trade show calendar.',
         une='Featured', actus='News', retenir='Remember: ', source='Source', salons='Upcoming trade shows',
         th=('Dates', 'Show', 'Where', 'What you will see'), passe='past',
         conseils='Preparing a trade show visit', cl=["Bring <b>a real part</b> (or its drawing): exhibitors answer a concrete case better than a general question.",
             "Ask for the <b>cost per part</b> and the <b>throughput</b>, not just the machine price. Post-processing (supports, machining, heat treatment) often weighs as much as printing.",
             "Look at the <b>inspection</b> on offer: CT scanning, mechanical testing, powder traceability.",
             "Free talks and start-up areas often show next year's ideas."],
         retour='3D printing explained', plans='Printable drawings', foot='Home', meca='Mechanics'),
)


def page(L):
    t = TX[L]; u = UNE[L]
    une = (f'<article class="ua"><p class="ak">{u["k"]}</p><h3>{u["t"]}</h3>' + ''.join(f'<p>{x}</p>' for x in u['p']) +
           f'<p class="rt"><b>{t["retenir"]}</b>{u["r"]}</p><p class="src">{t["source"]} : <a href="{UNE["src"]}" rel="noopener">Metal AM, 26/11/2026</a></p></article>')
    acts = ''.join(f'<article class="ac {a["dom"]}"><p class="ak">{a[L]["k"]}</p><h3>{a[L]["t"]}</h3><p>{a[L]["p"]}</p>'
                   f'<p class="rt"><b>{t["retenir"]}</b>{a[L]["r"]}</p><p class="src">{t["source"]} : <a href="{a["src"]}" rel="noopener">VoxelMatters</a></p></article>' for a in ACTUS)
    rows = ''.join(f'<tr data-d="{d}"><td>{dfr if L == "fr" else den}</td><td><a href="{s}" rel="noopener"><b>{escape(n)}</b></a></td><td>{lfr if L == "fr" else len_}</td><td>{vfr if L == "fr" else ven}</td></tr>'
                   for d, dfr, den, n, lfr, len_, vfr, ven, s in SALONS)
    cl = ''.join(f'<li>{x}</li>' for x in t['cl'])
    pre = '' if L == 'fr' else '/en'
    return f'''<!DOCTYPE html><html lang="{t['lang']}"><head><meta charset="utf-8"><title>{t['titre']} · Core &amp; Nexus</title>
<meta name="description" content="{escape(t['desc'])}">
<link rel="icon" href="/logo.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Core &amp; Nexus">
<meta property="og:locale" content="{t['loc']}">
<meta property="og:title" content="{t['titre']} · Core &amp; Nexus">
<meta property="og:description" content="{escape(t['desc'])}">
<meta property="og:url" content="{SITE}{URL[L]}">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#8A6200">
<link rel="stylesheet" href="/concepts/concepts.css">
<link rel="alternate" hreflang="fr" href="{SITE}{URL['fr']}"><link rel="alternate" hreflang="en" href="{SITE}{URL['en']}">
<style>:root{{--c:#8A6200;--ct:#F4EAD0}}
.ua{{background:#fff;border:2px solid var(--ink);border-left:12px solid var(--c);border-radius:20px;padding:clamp(18px,3vw,30px);box-shadow:6px 6px 0 #E9DDBA}}
.ua h3{{font-size:clamp(23px,2.8vw,30px);margin:4px 0 12px}}
.ak{{font-weight:600;font-size:13px;letter-spacing:.07em;text-transform:uppercase;color:var(--c);margin:0}}
.acs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,460px),1fr));gap:18px}}
.ac{{background:#fff;border:2px solid var(--ink);border-top:8px solid var(--c);border-radius:18px;padding:18px 20px}}
.ac.gc{{border-top-color:#2F5D8A}}.ac.en{{border-top-color:#A2492F}}.ac.meca{{border-top-color:#8A6200}}
.ac h3{{margin:4px 0 10px}}
.rt{{background:var(--ct);border-radius:12px;padding:9px 13px;font-size:16px}}
.src{{font-size:14px;color:var(--sec);margin:0}}
.tb{{overflow-x:auto;border:2px solid var(--ink);border-radius:16px;background:#fff}}
.tb table{{border-collapse:collapse;width:100%;min-width:640px;font-size:16px}}
.tb th,.tb td{{text-align:left;padding:11px 14px;border-bottom:1.5px solid var(--g2);vertical-align:top}}
.tb th{{background:#FBF6E8;font-weight:600}}.tb tr:last-child td{{border-bottom:0}}
.tb td:first-child{{white-space:nowrap;font-weight:600;color:var(--c)}}
.tb tr.passe{{opacity:.45}}.tb tr.passe td:first-child::after{{content:" · {t['passe']}";font-weight:400}}
.maj{{font-size:14px;color:var(--sec)}}.lire{{padding-left:20px}}.lire li{{margin-bottom:6px}}
.btns{{display:flex;flex-wrap:wrap;gap:12px;margin-top:18px}}.btns a{{border:2px solid var(--ink);border-radius:999px;padding:10px 20px;text-decoration:none;font-weight:600;background:#fff}}.btns a.i{{background:var(--ink);color:#fff}}</style>
</head><body>
<div class="top"><div class="wrap"><a class="brand" href="{t['home']}"><img src="/logo.png" alt="">Core &amp; Nexus</a><a class="crumb" href="{pre}/mecanique/#p20">{t['crumb']}</a><a class="join" href="{t['home']}#rejoindre">{t['join']}</a></div></div>
<header class="hero grid"><div class="wrap"><div><p class="kick">{t['kick']}</p><h1>{t['titre']}</h1><p class="q">{t['q']}</p><p class="lede">{t['lede']}</p><p class="maj">{MAJ[L]}</p></div></div></header>
<main>
<section class="blk"><div class="wrap"><h2>{t['une']}</h2>{une}</div></section>
<section class="blk p"><div class="wrap"><h2>{t['actus']}</h2><div class="acs">{acts}</div></div></section>
<section class="blk" id="salons"><div class="wrap"><h2>{t['salons']}</h2><div class="tb"><table><thead><tr>{''.join(f'<th>{h}</th>' for h in t['th'])}</tr></thead><tbody>{rows}</tbody></table></div>
<script>(function(){{var n=new Date().toISOString().slice(0,10);document.querySelectorAll('tr[data-d]').forEach(function(r){{if(r.getAttribute('data-d')<n)r.classList.add('passe')}})}})()</script></div></section>
<section class="blk p"><div class="wrap"><div class="col"><h2>{t['conseils']}</h2><ul class="lire">{cl}</ul>
<div class="btns"><a class="i" href="{pre}/mecanique/#p20">{t['retour']}</a><a href="/mecanique/plans-impression-3d/">{t['plans']}</a></div></div></div></section>
</main>
<footer><div class="wrap">Core &amp; Nexus · Engineering Community · <a href="{t['home']}">{t['foot']}</a> · <a href="{pre}/mecanique/">{t['meca']}</a></div></footer>
</body></html>'''


def accueil():
    for path, txt, href in (('public/index.html', 'Impression 3D : actus et salons', 'mecanique/impression-3d-actualites/'),
                            ('home_tpl.html', 'Impression 3D : actus et salons', 'mecanique/impression-3d-actualites/'),
                            ('public/en/index.html', '3D printing: news and shows', 'mecanique/impression-3d-actualites/')):
        s = open(path, encoding='utf-8').read()
        if 'impression-3d-actualites' in s:
            continue
        m = re.search(r'(<li><a href="(?:\.\./|/en/|/)?mecanique/#p20"><span>[^<]*</span><em class="on">[^<]*</em></a></li>)', s)
        if not m:
            print('!! ligne Impression 3D absente', path); continue
        pref = '/en/' if path.startswith('public/en') and '/en/mecanique' in m.group(1) else ''
        on = re.search(r'<em class="on">([^<]*)</em>', m.group(1)).group(1)
        li = f'<li><a href="{pref}{href}"><span>{txt}</span><em class="on">{on}</em></a></li>'
        s = s.replace(m.group(1), m.group(1) + li, 1)
        open(path, 'w', encoding='utf-8').write(s)


def bouton():
    p = 'outils/impression3d.py'; s = open(p, encoding='utf-8').read()
    if 'impression-3d-actualites' in s:
        return
    s = s.replace("f'<p class=\"pl3d\"><a href=\"/mecanique/plans-impression-3d/\">{t[\"plans\"]}</a></p>'",
                  "f'<p class=\"pl3d\"><a href=\"/mecanique/plans-impression-3d/\">{t[\"plans\"]}</a></p>'\n            f'<p class=\"pl3d\"><a href=\"{t[\"actu_url\"]}\">{t[\"actu\"]}</a></p>'")
    s = s.replace('FR = dict(\n', 'FR = dict(\n    actu="Actualités et salons de l\'impression 3D", actu_url="/mecanique/impression-3d-actualites/",\n', 1)
    s = s.replace('EN = dict(\n', 'EN = dict(\n    actu="3D printing news and trade shows", actu_url="/en/mecanique/impression-3d-actualites/",\n', 1)
    open(p, 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    for L in ('fr', 'en'):
        d = 'public' + URL[L]; os.makedirs(d, exist_ok=True)
        open(d + 'index.html', 'w', encoding='utf-8').write(page(L))
    accueil(); bouton(); print('ok')
