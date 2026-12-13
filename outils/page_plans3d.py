#!/usr/bin/env python3
"""Page « Plans à imprimer » : /mecanique/plans-impression-3d/.

Montre, pour chaque pièce imprimée des projets de l'atelier, la planche cotée (outils/plans3d.py),
les cotes clés, les réglages d'impression et les fichiers STL / STEP à télécharger.
Lancer après outils/plans3d.py :  python3 outils/page_plans3d.py   (puis outils/menu.py et outils/vivant.py)
"""
import os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOSSIER = os.path.join(ROOT, 'public', 'mecanique', 'plans-impression-3d')
URL = '/mecanique/plans-impression-3d/'
SITE = 'https://core-nexus-tkzi.onrender.com'

PIECES = [
    dict(slug='support-servo-mg996r', no='S-01', titre='Support de servo MG996R', pc='#2F5D8A',
         projets=[('M1', 'aspiration-atelier-automatique', "L'aspiration d'atelier automatique"),
                  ('M3', 'bras-robot-smartphone', 'Le bras robot piloté au smartphone')],
         role="Il tient un servomoteur MG996R sur une planche ou un profilé. Le servo se glisse par le haut dans la découpe, ses oreilles reposent sur la platine et se vissent dans les trous oblongs.",
         pourquoi="La datasheet donne le corps (40,3 × 20 mm) mais pas l'entraxe des trous de fixation : selon les fabricants, il varie de 48 à 50 mm. D'où des trous oblongs plutôt que ronds : la pièce accepte tous les MG996R du marché.",
         cotes=[('Encombrement', '64 × 56 × 34 mm'), ('Découpe du servo', '41 × 20,6 mm (jeu 0,3 mm par côté)'),
                ('Trous du servo', '4 oblongs 3,2 × 5,2 mm, entraxe 48 à 50 mm'), ('Fixation', '4 × Ø4,5 mm (vis M4), entraxe 44 mm'),
                ('Épaisseur', 'platine 4 mm, parois 4 mm')],
         impression="PLA ou PETG · couches 0,2 mm · 4 périmètres · remplissage 40 % · platine à plat sur le plateau, sans support.",
         fichiers=[('support-servo-mg996r', 'Support')]),
    dict(slug='boitier-station-meteo', no='B-01', titre='Boîtier de la station météo', pc='#2A7262',
         projets=[('E1', 'station-meteo-esp32', 'La station météo connectée')],
         role="Il protège l'ESP32 et le capteur BME280 de la station météo. Deux compartiments séparés par une cloison : l'ESP32 chauffe de quelques degrés en fonctionnement, ce qui fausserait la mesure si le capteur était à côté.",
         pourquoi="Le petit compartiment du capteur est aéré par 12 fentes sur les côtés et 3 au fond : l'air y circule, mais la pluie qui tombe ne rentre pas. Le câble USB passe par une encoche dans la paroi.",
         cotes=[('Encombrement', '90 × 44 × 30 mm'), ('Paroi', '2 mm, angles arrondis R3'),
                ('Compartiment ESP32', '70 mm de long'), ('Compartiment capteur', '20 mm, 15 fentes 14 × 2 mm'),
                ('Passage USB', '12 × 7 mm, à 6 mm du fond'), ('Fixation', '2 × Ø3,5 mm au fond, entraxe 30 mm'),
                ('Couvercle', 'à emboîter, jeu 0,2 mm')],
         impression="PETG ou ASA (le PLA ramollit au soleil) · couches 0,2 mm · 3 périmètres · 20 % · boîtier ouverture en haut, couvercle à plat.",
         fichiers=[('boitier-station-meteo-boitier', 'Boîtier'), ('boitier-station-meteo-couvercle', 'Couvercle')]),
    dict(slug='vanne-guillotine-100', no='V-01', titre='Vanne à guillotine Ø100', pc='#A2492F',
         projets=[('M1', 'aspiration-atelier-automatique', "L'aspiration d'atelier automatique")],
         role="Elle ouvre ou ferme une branche du réseau d'aspiration. Une lame coulisse entre deux demi-corps identiques ; un servo la tire par une tringle quand la machine de la branche démarre.",
         pourquoi="Les deux demi-corps sont la même pièce, imprimée deux fois et retournée : un seul fichier, et le logement de la lame (1,8 mm de profondeur de chaque côté) donne un jeu total de 0,6 mm à une lame de 3 mm.",
         cotes=[('Demi-corps', '140 × 138 × 8 mm, manchon Ø100 sur 30 mm'), ('Passage d\'air', 'Ø95 mm'),
                ('Logement de lame', '110,4 mm de large, 1,8 mm de profondeur'), ('Lame', '110 × 175 × 3 mm, trou Ø3,5 pour la tringle'),
                ('Assemblage', '4 vis M4 × 20, entraxe 126 × 124 mm')],
         impression="PETG · couches 0,2 mm · 4 périmètres · 30 % · demi-corps face plate sur le plateau, manchon vers le haut, sans support. Lame à plat, 100 %.",
         fichiers=[('vanne-guillotine-100-demi-corps', 'Demi-corps (×2)'), ('vanne-guillotine-100-lame', 'Lame')]),
    dict(slug='plateau-balance', no='P-01', titre='Plateau de balance', pc='#8A6200',
         projets=[('M4', 'balance-connectee', 'La balance connectée')],
         role="Deux plateaux identiques prennent la cellule de charge TAL220B en sandwich, montés tête-bêche : l'un vissé au bout gauche de la cellule (le socle), l'autre au bout droit (le plateau de pesée).",
         pourquoi="La cellule doit pouvoir fléchir : le bossage dépasse de 6 mm sous les nervures, si bien que la cellule ne touche que lui. Une rainure de 13,1 mm la centre, et le lamage noie la tête de la vis M5.",
         cotes=[('Plateau', '150 × 150 × 4 mm, nervures de 8 mm'), ('Bossage', '22 × 22 mm, dépasse de 6 mm'),
                ('Rainure de la cellule', '13,1 mm de large (cellule 12,7), 1,5 mm de profondeur'),
                ('Vis', 'Ø5,5 mm, lamage Ø9,5 × 3,5 mm (vis M5)'), ('Cellule', 'TAL220B 5 kg : 55 × 12,7 × 12,7 mm, M5 à chaque bout')],
         impression="PLA ou PETG · couches 0,2 mm · 3 périmètres · 25 % · face de pesée sur le plateau, nervures vers le haut, sans support.",
         fichiers=[('plateau-balance', 'Plateau (×2)')]),
]

SOURCES = [
    ('Tower Pro : fiche du servomoteur MG996R', 'https://www.towerpro.com.tw/product/mg996r/'),
    ('SparkFun : datasheet de la cellule de charge TAL220B', 'https://cdn.sparkfun.com/assets/9/9/a/f/3/TAL220B.pdf'),
    ('Espressif : guide de la carte ESP32-DevKitC', 'https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html'),
    ('ISO 128 : principes de représentation des dessins techniques (projection européenne)', 'https://www.iso.org/standard/69129.html'),
]


def taille(f):
    n = os.path.getsize(os.path.join(DOSSIER, f))
    return f'{n / 1024:.0f} Ko' if n < 1024 * 1024 else f'{n / 1024 / 1024:.1f} Mo'


def piece(p):
    liens = ''.join(f'<a href="/atelier/{s}/"><span class="t">Atelier {c}</span><b>{escape(t)}</b></a>' for c, s, t in p['projets'])
    cotes = ''.join(f'<tr><td>{escape(k)}</td><td class="v">{escape(v)}</td></tr>' for k, v in p['cotes'])
    dl = [f'<a class="b i" href="plans/{p["slug"]}.svg" download>Plan coté (SVG, {taille("plans/" + p["slug"] + ".svg")})</a>']
    for base, nom in p['fichiers']:
        dl.append(f'<a class="b" href="fichiers/{base}.stl" download>{escape(nom)} · STL ({taille("fichiers/" + base + ".stl")})</a>')
        dl.append(f'<a class="b" href="fichiers/{base}.step" download>{escape(nom)} · STEP ({taille("fichiers/" + base + ".step")})</a>')
    return f'''<article class="part" id="{p['slug']}" style="--pc:{p['pc']}"><p class="kick">Pièce {p['no']}</p><h2>{escape(p['titre'])}</h2>
<p>{escape(p['role'])}</p>
<figure class="plan"><a href="plans/{p['slug']}.svg" target="_blank" rel="noopener"><img src="plans/{p['slug']}.svg" alt="Plan coté : {escape(p['titre'])}, vues de face, de dessus, de gauche et vue 3D" loading="lazy" decoding="async"></a>
<figcaption>Vues de face, de dessus et de gauche (projection européenne), et vue 3D. Touchez le plan pour l'ouvrir en grand.</figcaption></figure>
<div class="fx"><span>Le détail qui compte</span><b>{escape(p['pourquoi'])}</b></div>
<h3>Les cotes clés</h3><div class="tw"><table class="tbl"><tbody>{cotes}</tbody></table></div>
<h3>Impression</h3><p>{escape(p['impression'])}</p>
<h3>Fichiers</h3><div class="dl">{''.join(dl)}</div>
<h3>Le projet qui l'utilise</h3><div class="lk">{liens}</div></article>'''


CSS = '''.plan{margin:18px 0 8px;background:#fff;border:2px solid var(--ink);border-radius:16px;padding:10px;overflow:hidden}
.plan img{display:block;width:100%;height:auto}
.plan figcaption{font-size:14px;color:var(--sec);padding:8px 6px 2px}
.dl{display:flex;flex-wrap:wrap;gap:10px;margin:10px 0 4px}
.dl .b{font-size:15px}
.part h3{margin:22px 0 4px;font-size:19px}
.idx{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin-top:20px}
.idx a{display:flex;flex-direction:column;gap:4px;text-decoration:none;background:#fff;border:2px solid var(--ink);border-top:8px solid var(--pc);border-radius:16px;padding:14px 16px}
.idx a:hover{box-shadow:6px 6px 0 -1px var(--ink)}
.idx .t{font-weight:600;font-size:13px;letter-spacing:.05em;text-transform:uppercase;color:var(--pc)}
.idx b{font-size:18px;line-height:1.25}
.idx span.d{color:var(--sec);font-size:15px}
.lire{max-width:800px}
.lire li{margin:6px 0}'''


def page():
    titre = 'Plans à imprimer : les pièces 3D des projets de l\'atelier'
    desc = "Plans cotés en 2D et vues 3D des pièces imprimées des projets de l'atelier Core & Nexus, avec les fichiers STL et STEP à télécharger et les réglages d'impression."
    idx = ''.join(f'<a href="#{p["slug"]}" style="--pc:{p["pc"]}"><span class="t">Pièce {p["no"]}</span><b>{escape(p["titre"])}</b>'
                  f'<span class="d">{escape(", ".join("Atelier " + c for c, _, _ in p["projets"]))}</span></a>' for p in PIECES)
    sources = ''.join(f'<li><a href="{u}" rel="noopener">{escape(t)}</a></li>' for t, u in SOURCES)
    return f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{escape(titre)} · Core &amp; Nexus</title>
<meta name="description" content="{escape(desc)}">
<link rel="icon" href="/logo.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Core &amp; Nexus">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{escape(titre)} · Core &amp; Nexus">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{SITE}{URL}">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#8A6200">
<link rel="stylesheet" href="/concepts/concepts.css">
<link rel="stylesheet" href="/atelier/atelier.css">
<style>:root{{--c:#8A6200;--ct:#F4EAD0}}
{CSS}</style></head><body>
<div class="top"><div class="wrap"><a class="brand" href="/"><img src="/logo.png" alt="">Core &amp; Nexus</a><a class="crumb" href="/mecanique/#p20">Mécanique · Impression 3D</a><a class="join" href="/#rejoindre">Rejoindre le groupe</a></div></div>
<header class="hero"><div class="wrap"><div><p class="kick">Mécanique · Impression 3D · Pôle 01</p><h1>Plans à imprimer</h1><p class="q">Avant d'imprimer, on dessine : chaque cote a une raison</p>
<p class="lede">Quatre pièces des projets de l'atelier, dessinées comme en bureau d'études : trois vues cotées, une vue 3D, les réglages d'impression et les fichiers à télécharger. Le fichier STL s'ouvre dans n'importe quel trancheur (Cura, PrusaSlicer, Bambu Studio) ; le fichier STEP se modifie dans un logiciel de CAO (FreeCAD, Fusion, Onshape).</p>
<div class="idx">{idx}</div></div></div></header>
<main>
<section class="blk"><div class="wrap"><div class="col"><h2>Lire un plan coté</h2>
<ul class="lire"><li><b>Trois vues</b> : face, dessus, gauche. En projection européenne, la vue de dessus est placée sous la vue de face, et la vue de gauche à sa droite.</li>
<li><b>Traits pleins</b> pour les arêtes visibles, <b>tirets</b> pour les arêtes cachées, <b>traits mixtes</b> pour les axes.</li>
<li><b>Toutes les cotes sont en millimètres.</b> Une cote entre parenthèses rappelle la dimension du composant que la pièce reçoit, par exemple « 41 (servo 40,3) » : la différence est le jeu.</li>
<li>Le <b>cartouche</b>, en bas à droite, donne le nom de la pièce, son projet, sa matière et sa visserie.</li></ul></div></div></section>
<section class="blk p"><div class="wrap">{''.join(piece(p) for p in PIECES)}</div></section>
<section class="blk"><div class="wrap"><div class="col"><h2>Sources</h2><ul class="lire">{sources}</ul>
<p>Pièces conçues par Core &amp; Nexus avec CadQuery, à partir des dimensions des datasheets. Imprimez une pièce d'essai avant la série : chaque imprimante a ses jeux.</p></div>
<div class="btns"><a class="b i" href="/mecanique/#p20">L'impression 3D expliquée</a><a class="b" href="/atelier/">Tous les projets de l'atelier</a></div></div></section>
</main>
<footer><div class="wrap">Core &amp; Nexus · Engineering Community · <a href="/">Accueil</a> · <a href="/mecanique/">Mécanique</a> · <a href="/atelier/">L'atelier</a></div></footer>
</body></html>'''


if __name__ == '__main__':
    open(os.path.join(DOSSIER, 'index.html'), 'w', encoding='utf-8').write(page())
    print('ok', URL)
