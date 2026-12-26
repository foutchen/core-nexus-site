#!/usr/bin/env python3
"""Page « 27 mètres dans le vide » : la galerie de dessins Richard Rogers (Château La Coste), FR et EN.
Lancer depuis la racine du dépôt :  python3 outils/galerie_rogers.py   puis outils/en.py, outils/menu.py et outils/vivant.py.
Écrit public/genie-civil/galerie-richard-rogers/index.html et public/en/genie-civil/galerie-richard-rogers/index.html.
Les scripts (page.js, galerie3d.js) et les images sont dans le dossier français, partagés par les deux langues.
galerie3d.js est fabriqué à partir de outils/galerie-3d/ (voir le LISEZ-MOI de ce dossier)."""
import os, re, hashlib, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
D = 'genie-civil/galerie-richard-rogers'; A = f'/{D}/'; SITE = 'https://core-nexus-tkzi.onrender.com'
JOIN = 'https://chat.whatsapp.com/H6y0mu3HgSd5MqufIbWA4s'
h8 = lambda f: hashlib.sha1(open(f'public/{D}/{f}', 'rb').read()).hexdigest()[:8]
CSS = open('outils/galerie-3d/page.css', encoding='utf-8').read()

def page(L):
    t = lambda fr, en: fr if L == 'fr' else en
    P = '' if L == 'fr' else '/en'
    titre = t("27 mètres dans le vide : comment cette galerie tient-elle ?", "27 metres into thin air: how does this gallery stay up?")
    desc = t("La galerie de dessins Richard Rogers, au Château La Coste, expliquée avec une 3D à manipuler, une coupe qui calcule en direct et le montage étape par étape.",
             "The Richard Rogers Drawing Gallery at Château La Coste, explained with a 3D model you can turn, a section that calculates live and the build, step by step.")
    img = lambda n, alt, sizes='100vw', cls='', lazy=True, pr='': (f'<picture><source type="image/webp" srcset="{A}{n}-800.webp 800w, {A}{n}-1280.webp 1280w, {A}{n}-1920.webp 1920w" sizes="{sizes}">'
        f'<img src="{A}{n}-1280.jpg" width="1920" height="1080" alt="{alt}"{" class=" + chr(34) + cls + chr(34) if cls else ""}{" loading=" + chr(34) + "lazy" + chr(34) if lazy else " fetchpriority=" + chr(34) + "high" + chr(34)} decoding="async"></picture>')
    credit = t("Rendu 3D de Thierry. Sections estimées : ce ne sont pas les valeurs du vrai ouvrage.", "3D render by Thierry. Estimated sections: these are not the real structure's values.")
    chiffres = [("27 m", t("de porte-à-faux, sans aucun poteau", "of cantilever, without a single column")), ("4", t("points d'appui au sol", "points of contact with the ground")), ("120 m²", t("de salle : 24 m sur 5 m", "of gallery: 24 m by 5 m")),
                ("18 m", t("entre le bout de la galerie et le terrain", "between the tip of the gallery and the ground")), ("20 m", t("de profondeur, au plus, pour les micropieux", "deep, at most, for the micropiles")), (t("6 à 8 m", "6 to 8 m"), t("la longueur des tronçons d'acier livrés", "the length of the steel sections delivered"))]
    ch = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in chiffres)
    vues = [('tout', t("L'ensemble", "Overview")), ('pivots', t("Les pivots", "Pivots")), ('tirants', t("Les tirants", "Tie rods")), ('sous', t("Sous terre", "Below ground")), ('dessous', t("D'en dessous", "From below")), ('salle', t("La salle", "Inside"))]
    vb = ''.join(f'<button type="button" data-vue="{k}" aria-pressed="{"true" if k == "tout" else "false"}">{n}</button>' for k, n in vues)
    lab = dict(pivot=t("Pivot", "Pivot"), tirants=t("4 tirants de chaque côté", "4 tie rods on each side"), troncon=t("Tronçons boulonnés", "Bolted sections"), boite=t("Boîte suspendue", "Suspended box"), micro=t("Micropieux, jusqu'à 20 m", "Micropiles, up to 20 m"),
               etais=t("Étais provisoires", "Temporary props"), grue=t("Mini-grue", "Spider crane"), cote="27 m", fp=t("Les pivots poussent vers le haut", "The pivots push up"), ft=t("Les tirants tirent vers le bas", "The tie rods pull down"), fg=t("Le poids", "The weight"))
    etapes = [
     (t("Un terrain presque inaccessible", "An almost inaccessible site"), t("Une pente boisée, une ancienne voie romaine à ne pas toucher, un simple chemin de terre. L'équipe espérait lever la galerie en un seul bloc : l'accès ne le permettait pas.", "A wooded slope, an ancient Roman road that must not be touched, a dirt track. The team had hoped to lift the gallery in one piece: the access did not allow it."), ''),
     (t("Quatre petits massifs, des racines profondes", "Four small blocks, deep roots"), t("En surface, il n'y a presque rien : quatre massifs en béton. Dessous, des micropieux descendent jusqu'à 20 m environ. À l'avant ils portent, à l'arrière ils retiennent.", "On the surface there is almost nothing: four concrete blocks. Below, micropiles go down to about 20 m. At the front they carry, at the back they hold down."), ''),
     (t("L'acier arrive derrière un tracteur", "The steel arrives behind a tractor"), t("Des barres entières étaient trop longues pour le chemin. L'acier est donc livré en tronçons de 6 à 8 m, sur une remorque. Tout a d'abord été monté à blanc en usine, au Portugal, puis démonté et peint.", "Full-length members were too long for the track. So the steel came in 6 to 8 m sections on a trailer. Everything was first trial-assembled in the factory, in Portugal, then taken apart and painted."), ''),
     (t("Tronçon après tronçon", "Section after section"), t("Une mini-grue sur pattes, installée au bas de la pente, lève les pièces. Elles sont boulonnées, sans soudure sur place : les boulons sont logés dans l'épaisseur des tubes et serrés à la main.", "A spider crane at the foot of the slope lifts the pieces. They are bolted, with no welding on site: the bolts sit inside the thickness of the tubes and are tightened by hand."), t("Les étais provisoires sont notre hypothèse : les articles n'en parlent pas.", "The temporary props are our assumption: the articles do not mention them.")),
     (t("Le moment où la balançoire s'équilibre", "The moment the see-saw balances"), t("Les huit tirants sont posés et accrochés aux fondations. Une fois la charpente libérée, son poids pousse sur les pivots et cherche à soulever l'arrière : les tirants le retiennent.", "The eight tie rods are installed and anchored to the foundations. Once the frame is released, its weight pushes on the pivots and tries to lift the back: the tie rods hold it down."), ''),
     (t("Une boîte dans une boîte", "A box inside a box"), t("La salle est une boîte légère, en panneaux de bois isolés habillés d'inox satiné, suspendue dans la charpente. On y entre par une passerelle.", "The room is a light box of insulated timber panels clad in satin steel, hung inside the frame. You enter it across a footbridge."), '')]
    st = ''.join(f'<li class="st"><div><span class="n">{i}</span><h3>{a}</h3><p>{b}</p>{"<p class=hy>" + c + "</p>" if c else ""}</div></li>' for i, (a, b, c) in enumerate(etapes, 1))
    pts = [((42.6, 79.0), t("L'axe du pivot", "The pivot pin"), t("Un gros axe traverse la chape. La structure peut tourner un peu autour de lui : l'appui reçoit une force, pas une torsion.", "A thick pin runs through the bracket. The frame can rotate slightly about it: the support receives a force, not a twist.")),
           ((42.2, 46.2), t("Les boulons cachés", "Hidden bolts"), t("Les petites fenêtres dans les tubes sont les logements des boulons. De loin, l'assemblage disparaît.", "The small windows in the tubes are the bolt pockets. From a distance, the joint disappears.")),
           ((25.5, 38.0), t("La diagonale arrière", "The rear diagonal"), t("Elle est comprimée. Elle ramène vers le pivot l'effort que les tirants exercent tout en haut.", "It is in compression. It brings the force applied by the tie rods at the very top back down to the pivot.")),
           ((83.8, 40.0), t("Des tubes de plus en plus fins", "Thinner and thinner tubes"), t("Vers le bout, il reste moins de poids à porter : les sections s'affinent.", "Towards the tip there is less weight left to carry: the sections get slimmer."))]
    pb = ''.join(f'<button type="button" class="pt" style="left:{x}%;top:{y}%" aria-pressed="false" aria-label="{a}">{i}</button>' for i, ((x, y), a, b) in enumerate(pts, 1))
    pl = ''.join(f'<li><b>{i}</b><div><h3>{a}</h3><p>{b}</p></div></li>' for i, (_, a, b) in enumerate(pts, 1))
    cpt = [('bras-de-levier-et-moment', t("Le bras de levier et le moment", "Lever arm and moment"), t("Pourquoi la distance compte autant que la force ?", "Why does distance matter as much as force?")),
           ('porte-a-faux', t("Le porte-à-faux", "The cantilever"), t("Comment tenir dans le vide avec un seul côté d'appui ?", "How do you reach into thin air with support on one side only?")),
           ('tirants-et-micropieux', t("Les tirants et les micropieux", "Tie rods and micropiles"), t("Comment accrocher un ouvrage au sol ?", "How do you tie a structure to the ground?"))]
    cc = ''.join(f'<a class="cp" href="{P}/concepts/{s}/"><em>{t("Concept clé", "Key concept")}</em><b>{a}</b><span>{b}</span></a>' for s, a, b in cpt)
    src = [("A. Frearson" if False else "Dezeen", "« The Richard Rogers Drawing Gallery »" if False else t("article du 15 février 2021 : 27 m, quatre appuis, deux pivots, deux groupes de tirants, 120 m²", "article of 15 February 2021: 27 m, four footings, two pivots, two sets of tension rods, 120 m²"), "https://www.dezeen.com/2021/02/15/richard-rogers-drawing-gallery-cantilevered-art-gallery-chateau-la-coste-france/"),
           ("Architectural Record", t("T. Abrahams, « Richard Rogers' Final Project », 24 février 2021 : 88 pieds de porte-à-faux, micropieux jusqu'à 65 pieds, image de la balançoire par l'ingénieur Michael Hasson", "T. Abrahams, 'Richard Rogers' Final Project', 24 February 2021: 88 ft cantilever, micropiles up to 65 ft, the see-saw image by engineer Michael Hasson"), "https://www.architecturalrecord.com/articles/15014-richard-rogers-final-project"),
           ("RIBA Journal", t("E. Young, « Château La Coste gallery by RSHP », 6 mai 2021 : tronçons de 6 à 8 m boulonnés, huit tirants, sections qui s'affinent, salle de 24 m sur 5 m", "E. Young, 'Château La Coste gallery by RSHP', 6 May 2021: bolted 6 to 8 m sections, eight ties, tapering members, 24 m by 5 m room"), "https://www.ribaj.com/buildings/chateau-la-coste-gallery-france-richard-rogers/"),
           ("Architects Datafile", t("J. Wooler, « Drawn into nature », 6 juillet 2021, avec les propos de l'architecte Stephen Spence : dimensions de la salle, 18 m au-dessus du terrain, mini-grue, montage à blanc au Portugal", "J. Wooler, 'Drawn into nature', 6 July 2021, quoting architect Stephen Spence: room dimensions, 18 m above the ground, spider crane, trial assembly in Portugal"), "https://www.architectsdatafile.co.uk/news/drawn-into-nature/"),
           (t("Prix Pritzker", "Pritzker Prize"), t("discours de réception de Richard Rogers, 2007 (texte officiel en anglais)", "Richard Rogers's acceptance speech, 2007 (official text)"), "https://www.pritzkerprize.com/sites/default/files/inline-files/2007_Acceptance%20Speech.pdf"),
           (t("Galilée", "Galileo"), t("<i>Discours concernant deux sciences nouvelles</i>, 1638, deuxième journée (traduction anglaise de Crew et de Salvio) : le moment du poids propre croît comme le carré de la longueur", "<i>Two New Sciences</i>, 1638, second day (translated by Crew and de Salvio): the moment of the beam's own weight grows with the square of its length"), "https://galileoandeinstein.phys.virginia.edu/tns_draft/tns_109to152.html")]
    sl = ''.join(f'<li><b>{a}</b> : {b}. <a href="{u}" rel="noopener">{t("Voir la source", "See the source")}</a></li>' for a, b, u in src).replace('</b> :', '</b>:' if L == 'en' else '</b> :')
    alt1 = t("Rendu 3D : la galerie, charpente orange et boîte claire, avancée au-dessus d'une pente couverte de pins", "3D render: the gallery, orange frame and pale box, reaching out over a pine-covered slope")
    alt2 = t("Rendu 3D : le pivot orange boulonné au sol, d'où partent la diagonale arrière, un montant et la membrure basse", "3D render: the orange pivot bolted to the ground, with the rear diagonal, a post and the bottom chord rising from it")
    alt3 = t("Rendu 3D au crépuscule : le bout de la galerie éclairé, au milieu des pins", "3D render at dusk: the lit end of the gallery among the pines")
    poster = lambda n, a: f'<img class="poster" src="{A}{n}.webp" width="1280" height="720" alt="{a}" loading="lazy" decoding="async">'
    html = f'''<!DOCTYPE html>
<html lang="{L}"><head><meta charset="utf-8">
<title>{titre} · Core &amp; Nexus</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="article"><meta property="og:site_name" content="Core &amp; Nexus"><meta property="og:locale" content="{t("fr_FR", "en_GB")}">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{P}/{D}/">
<meta property="og:image" content="{SITE}/{D}/apercu.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#111418">
<link rel="icon" href="/logo.png">
<link rel="preload" as="image" type="image/webp" imagesrcset="{A}pinede-800.webp 800w, {A}pinede-1280.webp 1280w, {A}pinede-1920.webp 1920w" imagesizes="(max-width:820px) 178vw, 100vw">
<style>{CSS}</style></head>
<body>
<header class="hero">
 <div class="ph">{img('pinede', alt1, '(max-width:820px) 178vw, 100vw', '', False)}
  <svg class="cote" viewBox="0 0 1920 1080" preserveAspectRatio="xMaxYMid slice" aria-hidden="true"><path class="l" pathLength="1" d="M628 706L1624 446"/><path class="l k" pathLength="1" d="M620 676l16 60M1616 416l16 60"/><g transform="rotate(-14.6 1140 600)"><rect x="1070" y="538" width="140" height="62" rx="31"/><text x="1140" y="582" text-anchor="middle">27 m</text></g></svg></div>
 <div class="wrap"><div class="tx"><p class="kick"><a href="{P}/genie-civil/">{t("Génie civil et structures", "Civil and structural engineering")}</a> · {t("Étude de cas", "Case study")}</p>
  <h1>{t("27 mètres <br>dans le vide", "27 metres <br>into thin air")}</h1>
  <div class="lr"><p class="lede">{t("Au Château La Coste, en Provence, la galerie de dessins Richard Rogers s'avance au-dessus des arbres. Elle ne touche le sol qu'en quatre points. Comment tient-elle ?", "At Château La Coste, in Provence, the Richard Rogers Drawing Gallery reaches out over the trees. It touches the ground at only four points. How does it stay up?")}</p>
  <p class="bt"><a class="b1" href="#vue3d">{t("Faire tourner la galerie", "Turn the gallery")}</a><a class="b2" href="#coupe">{t("Voir les forces en direct", "See the forces live")}</a></p></div></div></div>
 <p class="cred">{credit}</p>
</header>
<main>
<section class="chif"><div class="wrap"><ul>{ch}</ul><p>{t("Ouverte en 2021, c'est le dernier projet de l'architecte Richard Rogers avant sa retraite.", "Opened in 2021, it is architect Richard Rogers's last project before he retired.")}</p></div></section>

<section class="blk dark" id="vue3d"><div class="wrap">
 <div class="hd"><div><p class="kick">{t("La maquette 3D", "The 3D model")}</p><h2>{t("Prenez-la en main.", "Pick it up.")}</h2></div><p>{t("Faites glisser pour tourner. Choisissez une vue pour aller voir de près ce qui porte, ce qui retient et ce qui descend sous terre.", "Drag to rotate. Pick a view to look closely at what carries, what holds back and what goes below ground.")}</p></div>
 <div class="g3" id="g3">{poster('vue-tout', t("Maquette 3D de la galerie sur sa pente", "3D model of the gallery on its slope"))}<button type="button" id="g3-go" hidden>{t("Charger la 3D (1 Mo environ)", "Load the 3D view (about 1 MB)")}</button><div class="zm"><button type="button" id="g3-in" aria-label="{t("Rapprocher", "Zoom in")}">+</button><button type="button" id="g3-out" aria-label="{t("Éloigner", "Zoom out")}">−</button></div></div>
 <div class="vb" role="group" aria-label="{t("Points de vue", "Viewpoints")}">{vb}</div>
 <p class="cap" id="g3-cap" aria-live="polite">{t("La structure orange porte tout. La boîte claire est suspendue à l'intérieur.", "The orange frame carries everything. The pale box hangs inside it.")}</p>
 <p class="hyp">{t("Maquette dessinée par Core &amp; Nexus d'après des cotes non officielles (axes tous les 6 m, 7 m de haut, 8 m de large). Diamètres, terrain et végétation imaginés.", "Model drawn by Core &amp; Nexus from unofficial dimensions (grid lines every 6 m, 7 m high, 8 m wide). Diameters, terrain and vegetation are imagined.")}</p>
</div></section>

<section class="blk grid" id="balancoire"><div class="wrap">
 <div class="hd"><div><p class="kick">{t("Le principe", "The principle")}</p><h2>{t("Une balançoire, retenue d'un côté.", "A see-saw, held down on one side.")}</h2></div><p>{t("L'image vient de l'ingénieur Michael Hasson, qui a travaillé sur le projet. Faites glisser le poids, puis détachez l'arrière pour voir ce qui se passe.", "The image comes from engineer Michael Hasson, who worked on the project. Slide the weight, then release the back to see what happens.")}</p></div>
 <div class="panel"><svg id="bal" viewBox="0 60 1000 360" role="img" aria-label="{t("Planche posée sur un pivot : 6 m à gauche, retenue par une corde, 27 m à droite avec un poids de 1 kg qu'on déplace", "Plank on a pivot: 6 m on the left, held by a rope, 27 m on the right with a 1 kg weight you can move")}"></svg>
 <div class="ctl"><label for="bal-d">{t("Distance du poids au pivot", "Distance from the weight to the pivot")} <output id="bal-do">27 m</output></label><input id="bal-d" type="range" min="1" max="27" step="1" value="27"></div>
 <div class="read r2"><div><span>{t("Équivaut à, posé à 1 m du pivot", "Equivalent to, placed 1 m from the pivot")}</span><b id="bal-a">27 kg</b></div><div class="o"><span>{t("À retenir à l'arrière, à 6 m", "To hold down at the back, at 6 m")}</span><b id="bal-b">4,5 kg</b></div></div>
 <p class="verdict" id="bal-v" aria-live="polite"></p>
 <div class="bts"><button type="button" id="bal-t" aria-pressed="false">{t("Détacher l'arrière", "Release the back")}</button><button type="button" id="bal-g" aria-pressed="false">{t("Remplacer la planche par la galerie", "Swap the plank for the gallery")}</button></div></div>
</div></section>

<section class="blk" id="coupe"><div class="wrap">
 <div class="hd"><div><p class="kick">{t("La coupe qui calcule", "The section that calculates")}</p><h2>{t("Où passent les forces ?", "Where do the forces go?")}</h2></div><p>{t("Déplacez les visiteurs, rapprochez les tirants, retirez-les. Les efforts dans chaque barre, dans les tirants et sur les pivots sont recalculés à chaque geste.", "Move the visitors, bring the tie rods closer, remove them. The forces in every member, in the tie rods and on the pivots are recalculated with every move.")}</p></div>
 <div class="cg"><div class="panel"><svg id="cou" viewBox="0 0 1000 760" role="img" aria-label="{t("Coupe de la galerie : charpente en treillis, pivot, tirants, micropieux, et diagramme du moment de flexion", "Section of the gallery: truss, pivot, tie rods, micropiles, and bending moment diagram")}"></svg><p class="inf" id="c-i"></p></div>
 <div class="side">
  <div class="ctl"><label for="c-x">{t("Position des visiteurs", "Position of the visitors")} <output id="c-xo"></output></label><input id="c-x" type="range" min="0" max="26" step="1" value="24"></div>
  <div class="ctl"><label for="c-n">{t("Nombre de visiteurs", "Number of visitors")} <output id="c-no"></output></label><input id="c-n" type="range" min="0" max="60" step="5" value="20"></div>
  <div class="ctl"><label for="c-a">{t("Distance entre tirants et pivot", "Distance between tie rods and pivot")} <output id="c-ao"></output></label><input id="c-a" type="range" min="3" max="9" step="1" value="6"></div>
  <div class="read"><div class="o"><span>{t("Traction dans les 8 tirants", "Pull in the 8 tie rods")}</span><b id="c-T"></b><small>{t("soit par tirant", "that is, per rod")} <i id="c-t1"></i></small></div><div><span>{t("Poussée sur les 2 pivots", "Push on the 2 pivots")}</span><b id="c-R"></b></div><div class="k"><span>{t("Moment au droit du pivot", "Moment at the pivot")}</span><b id="c-M"></b></div></div>
  <p class="verdict" id="c-v" aria-live="polite"></p>
  <div class="bts"><button type="button" id="c-k" aria-pressed="false">{t("Retirer les tirants", "Remove the tie rods")}</button></div>
 </div></div>
 <details class="hyd"><summary>{t("Les hypothèses de ce calcul", "The assumptions behind this calculation")}</summary><p>{t("Modèle pédagogique simplifié, pas la note de calcul de l'ouvrage. Poids propre supposé : 12 kN par mètre de galerie, réparti de façon uniforme. Un visiteur : 80 kg, soit 0,8 kN. Treillis plan à barres articulées, deux poutres identiques, tirants verticaux, équilibre statique seul. Le vent, le séisme, la température, la précontrainte des tirants, la flèche et les coefficients de sécurité ne sont pas pris en compte.", "Simplified teaching model, not the structure's design calculation. Assumed self-weight: 12 kN per metre of gallery, evenly spread. One visitor: 80 kg, or 0.8 kN. Plane pin-jointed truss, two identical trusses, vertical tie rods, static equilibrium only. Wind, earthquake, temperature, pre-tension in the rods, deflection and safety factors are not taken into account.")}</p>
 <p>{t("Les deux équations : traction des tirants = (moment des charges à droite du pivot − moment du poids à gauche) ÷ distance tirants-pivot. Poussée sur les pivots = poids total + traction des tirants.", "The two equations: pull in the rods = (moment of the loads to the right of the pivot − moment of the weight to the left) ÷ rod-to-pivot distance. Push on the pivots = total weight + pull in the rods.")}</p></details>
</div></section>

<section class="mt" id="montage" aria-label="{t("Le montage, étape par étape", "The build, step by step")}">
 <div class="mk"><div id="mhost">{poster('etape-0', t("Le terrain avant les travaux", "The site before work starts"))}</div><div class="ttl"><p class="kick">{t("Le chantier", "The build")}</p><h2>{t("Montée pièce par pièce.", "Built piece by piece.")}</h2></div><div class="bar" aria-hidden="true"><i id="mbar"></i></div></div>
 <ol class="sts">{st}</ol>
</section>
<div class="wrap"><p class="hyp ap">{t("Reconstitution pédagogique : les articles donnent les moyens utilisés, pas l'ordre exact des opérations. Le RIBA Journal indique que les huit tirants ont été posés après août 2020, donc assez tard dans le chantier.", "Teaching reconstruction: the articles describe the means used, not the exact order of work. RIBA Journal says the eight ties were installed after August 2020, so fairly late in the build.")}</p></div>

<section class="blk grid" id="longueur"><div class="wrap">
 <div class="hd"><div><p class="kick">{t("Le prix de la longueur", "The price of length")}</p><h2>{t("Chaque mètre coûte plus que le précédent.", "Every metre costs more than the last.")}</h2></div><p>{t("Doublez un porte-à-faux : pour la même poutre, le moment dû à son poids est multiplié par 4, et la flèche par 16. Galilée écrivait déjà la première règle en 1638.", "Double a cantilever: for the same beam, the moment due to its weight is multiplied by 4, and the deflection by 16. Galileo had already written down the first rule in 1638.")}</p></div>
 <div class="panel"><svg id="lon" viewBox="0 0 1000 340" role="img" aria-label="{t("Poutre encastrée dans un mur, qui fléchit sous son poids selon sa longueur", "Beam fixed into a wall, bending under its own weight depending on its length")}"></svg>
 <div class="ctl"><label for="lon-l">{t("Longueur du porte-à-faux", "Length of the cantilever")} <output id="lon-o">27 m</output></label><input id="lon-l" type="range" min="3" max="27" step="1" value="27"></div>
 <div class="brs"><div><span><b>{t("Résistance", "Strength")}</b> {t("moment à l'appui", "moment at the support")}</span><i id="l-m-b"></i><em id="l-m"></em></div><div><span><b>{t("Flèche", "Deflection")}</b> {t("descente du bout", "drop at the tip")}</span><i id="l-f-b"></i><em id="l-f"></em></div><div><span><b>{t("Vibrations", "Vibration")}</b> {t("fréquence propre", "natural frequency")}</span><i id="l-v-b" class="v"></i><em id="l-v"></em></div></div>
 <p class="verdict" id="lon-v" aria-live="polite"></p>
 <p class="note">{t("Poutre de section constante, chargée par son seul poids. Une fréquence basse veut dire une structure plus souple, qui peut réagir aux pas des visiteurs. Déformée exagérée. Une vraie charpente s'adapte : elle est plus haute et plus forte près de l'appui.", "Beam of constant section, loaded by its own weight only. A low frequency means a more flexible structure, one that may respond to visitors' footsteps. Deflection exaggerated. A real frame adapts: it is deeper and stronger near the support.")}</p></div>
</div></section>

<section class="blk" id="details"><div class="wrap">
 <div class="hd"><div><p class="kick">{t("De près", "Close up")}</p><h2>{t("Quatre détails qui comptent.", "Four details that matter.")}</h2></div><p>{t("Touchez un numéro sur l'image.", "Tap a number on the image.")}</p></div>
 <div class="dg"><figure><div class="im">{img('appui', alt2, '(max-width:980px) 100vw, 62vw')}{pb}</div><figcaption>{credit}</figcaption></figure><ol class="pts">{pl}</ol></div>
</div></section>

<section class="blk grid" id="mesures"><div class="wrap two">
 <div><p class="kick">{t("Lire les sources", "Reading the sources")}</p><h2>{t("24 m ou 27 m ?", "24 m or 27 m?")}</h2>
 <p>{t("Les articles donnent les deux chiffres. Ils ne mesurent pas la même chose.", "The articles give both figures. They do not measure the same thing.")}</p>
 <p>{t("<strong>24 m, c'est la salle.</strong> L'architecte Stephen Spence raconte qu'elle fait deux fois le salon londonien de Richard Rogers, mesuré à 12 m. Et 24 m sur 5 m donnent bien les 120 m² annoncés.", "<strong>24 m is the room.</strong> Architect Stephen Spence says it is twice Richard Rogers's London living room, measured at 12 m. And 24 m by 5 m does give the announced 120 m².")}</p>
 <p>{t("<strong>27 m, c'est l'avancée</strong> au-dessus de la pente. Le détail des 3 m d'écart n'est pas publié. Explication probable : le débord de la boîte et la terrasse, au bout.", "<strong>27 m is the reach</strong> over the slope. The breakdown of the 3 m difference is not published. A likely explanation: the overhang of the box and the terrace at the tip.")}</p></div>
 <div class="panel"><svg viewBox="0 0 640 300" role="img" class="ms" aria-label="{t("Schéma : la salle de 24 m à l'intérieur de l'avancée de 27 m", "Diagram: the 24 m room inside the 27 m reach")}"><path class="sol" d="M0 214H112Q190 216 300 262T640 300H0Z"/><path class="dr" fill="none" d="M0 214H112Q190 216 300 262T640 300"/><rect class="box" x="82" y="92" width="486" height="94"/><rect x="110" y="104" width="432" height="66" fill="#F4EAD0" stroke="#8A6200" stroke-width="2"/><path d="M568 172h28" stroke="#111418" stroke-width="7"/><path d="M594 172v-26" stroke="#111418" stroke-width="2"/><path class="tr" d="M110 196V68H542V196H110L2 68H110M110 68L218 196V68L326 196V68L434 196V68L542 196"/><path class="piv" d="M110 198l-16 22h32Z"/><path class="tie" d="M6 72V214M14 80V214"/><text x="326" y="145" text-anchor="middle" class="tx1">{t("salle : 24 m", "room: 24 m")}</text><g class="dim"><path d="M110 24v26M596 24v26M110 37H596"/><rect x="292" y="18" width="122" height="38" fill="#fff"/></g><text x="353" y="46" text-anchor="middle" class="tx2">27 m</text></svg></div>
</div></section>

<section class="cit"><div class="ph">{img('crepuscule', alt3)}</div><div class="wrap"><blockquote><p>{t("« J'ai toujours cru qu'une architecture humaine et progressiste est celle qui crée de la beauté à partir de la fonction. »", "“I have always believed that a humane and progressive architecture is one that creates beauty out of function.”")}</p>
 <footer>Richard Rogers, {t("architecte, discours de réception du prix Pritzker, 2007. Traduit de l'anglais : <span lang=\"en\">“I have always believed that a humane and progressive architecture is one that creates beauty out of function.”</span>", "architect, Pritzker Prize acceptance speech, 2007.")}</footer></blockquote></div><p class="cred">{credit}</p></section>

<section class="blk" id="retenir"><div class="wrap">
 <p class="kick">{t("À retenir", "Take away")}</p><h2>{t("Trois idées à garder.", "Three ideas to keep.")}</h2>
 <ol class="ret"><li>{t("Une force compte deux fois : par son intensité, et par sa distance à l'appui.", "A force counts twice: by its size, and by its distance from the support.")}</li><li>{t("Un porte-à-faux a besoin d'être porté d'un côté et retenu de l'autre. Ici, pivots devant, tirants derrière.", "A cantilever must be carried on one side and held down on the other. Here, pivots in front, tie rods behind.")}</li><li>{t("Le chantier dessine l'ouvrage autant que le calcul : l'accès a imposé des tronçons courts et boulonnés.", "The building site shapes the structure as much as the calculation: access dictated short, bolted sections.")}</li></ol>
 <div class="cps">{cc}</div>
</div></section>

<section class="blk dark" id="question"><div class="wrap"><p class="kick">{t("À vous", "Over to you")}</p><p class="ask">{t("Pour un porte-à-faux comme celui-ci, que faut-il vérifier en premier : la résistance, la flèche ou les vibrations ?", "For a cantilever like this one, what should be checked first: strength, deflection or vibration?")}</p>
 <p class="bt"><a class="b1" href="{JOIN}">{t("Répondre dans le groupe", "Answer in the group")}</a><a class="b2" href="{P}/poles/architecture/">{t("Le pôle Architecture", "The Architecture division")}</a><a class="b2" href="{P}/poles/mecanique-et-structures/">{t("Le pôle Mécanique et structures", "The Mechanics and structures division")}</a></p></div></section>
</main>
<footer class="ft"><div class="wrap"><h2>{t("Sources", "Sources")}</h2><ol>{sl}</ol>
 <h2>{t("Ce que nous ne savons pas", "What we do not know")}</h2><p>{t("Le poids réel, les sections, la nuance d'acier, la traction dans les tirants et le nombre de micropieux ne sont pas publiés dans ces articles. Les calculs de cette page servent à comprendre le principe, jamais à dimensionner.", "The actual weight, member sizes, steel grade, tension in the rods and number of micropiles are not published in these articles. The calculations on this page explain the principle; they must never be used for design.")}</p>
 <p>{t("Conception : Rogers Stirk Harbour + Partners. Ingénierie structure : Lang Engineering Consultancy, avec Hasson Engineering Solutions et ATES. Charpente : Bysteel. Core &amp; Nexus n'est lié à aucun d'eux.", "Design: Rogers Stirk Harbour + Partners. Structural engineering: Lang Engineering Consultancy, with Hasson Engineering Solutions and ATES. Steelwork: Bysteel. Core &amp; Nexus is not connected with any of them.")}</p></div></footer>
<script>window.G3L={json.dumps(lab, ensure_ascii=False)}</script>
<script src="{A}page.js?v={h8('page.js')}" defer></script>
</body></html>
'''
    f = f'public{P}/{D}/index.html'; os.makedirs(os.path.dirname(f), exist_ok=True)
    old = open(f, encoding='utf-8').read() if os.path.isfile(f) else ''   # garde les blocs ajoutés par menu.py, en.py et vivant.py
    keep = ''.join(m.group(0) for k in ('MENU', 'HREFLANG', 'VIVANT') for m in [re.search(f'<!--{k}-->.*?<!--/{k}-->', old, re.S)] if m)
    open(f, 'w', encoding='utf-8').write(html.replace('</style></head>', '</style>' + keep + '</head>', 1)); print('ok', f)

# numéro de version de la 3D dans page.js
s = open(f'public/{D}/page.js', encoding='utf-8').read(); s2 = re.sub(r"galerie3d\.js\?v=[^']*'", f"galerie3d.js?v={h8('galerie3d.js')}'", s)
if s2 != s: open(f'public/{D}/page.js', 'w', encoding='utf-8').write(s2)
for L in ('fr', 'en'): page(L)

# ---- liens vers la page : carte dans /genie-civil/, cartes des pôles anglais, listes de l'accueil (peut être relancé sans risque)
def lien(f, fn):
    s = open(f, encoding='utf-8').read(); s = re.sub(r'<!--GAL-RR-->.*?<!--/GAL-RR-->', '', s, flags=re.S); n = fn(s)
    if '<!--GAL-RR-->' not in n: print('ATTENTION, lien non posé :', f)
    open(f, 'w', encoding='utf-8').write(n)
B = lambda x: f'<!--GAL-RR-->{x}<!--/GAL-RR-->'
for L, P, k, ti, de in (('fr', '', 'En ligne', '27 mètres dans le vide : la galerie Richard Rogers', "Une 3D à faire tourner, une coupe qui calcule les efforts en direct et le montage étape par étape."),
                        ('en', '/en', 'Online', '27 metres into thin air: the Richard Rogers Drawing Gallery', "A 3D model you can turn, a section that calculates the forces live and the build, step by step.")):
    carte = B(f'<a href="{P}/{D}/" style="display:block;text-decoration:none;color:#fff;background:#111418 linear-gradient(90deg,rgba(17,20,24,.94) 0,rgba(17,20,24,.72) 48%,rgba(17,20,24,.1)),#111418;border:2px solid #111418;border-radius:16px;overflow:hidden;margin:0 0 18px"><img src="{A}pinede-800.webp" width="800" height="450" alt="" loading="lazy" style="display:block;width:100%;height:auto;aspect-ratio:16/7;object-fit:cover"><span style="display:block;padding:14px 18px 18px"><span style="display:inline-block;background:#C99A2E;color:#111418;font-weight:600;font-size:13px;padding:3px 11px;border-radius:999px">{k}</span><b style="display:block;font-size:23px;margin:8px 0 4px">{ti}</b><span style="color:#D5DBE1">{de}</span></span></a>')
    lien(f'public{P}/genie-civil/index.html', lambda s: s.replace('<!--PLANS-GC-->', carte + '<!--PLANS-GC-->', 1))
gal = B('<a class="th" href="/en/genie-civil/galerie-richard-rogers/"><span class="ti"><svg viewBox="0 0 48 48"><path d="M4 12h38v12H12zM12 24V12M12 24l10-12v12l10-12v12l10-12M12 24l-4 10h8zM4 12v24M2 36h16c10 0 16 4 28 8"/></svg></span><b>27 metres into thin air</b><em class="on">Online</em><span>The Richard Rogers Drawing Gallery in 3D, a section that calculates the forces live and the build, step by step.</span><small>Case study · Civil engineering and architecture</small></a>')
for p in ('mecanique-et-structures', 'architecture'): lien(f'public/en/poles/{p}/index.html', lambda s: s.replace('<div class="themes">', '<div class="themes">' + gal, 1))
for f, P, a, k in (('public/index.html', '', 'La galerie Richard Rogers : 27 m dans le vide', 'En ligne'), ('home_tpl.html', '', 'La galerie Richard Rogers : 27 m dans le vide', 'En ligne'), ('public/en/index.html', '/en', 'Richard Rogers Drawing Gallery: 27 m into thin air', 'Online')):
    li = B(f'<li><a href="{P}/{D}/"><span>{a}</span><em class="on">{k}</em></a></li>')
    def pose(s):
        s = re.sub(r'(<li><a href="[^"]*genie-civil/plans-cotes/">.*?</li>)', lambda m: m.group(1) + li, s, count=1, flags=re.S)
        return re.sub(r'(<ul class="subs">)(<li><a href="[^"]*architecture-bioclimatique/">)', lambda m: m.group(1) + li + m.group(2), s, count=1)
    lien(f, pose)
