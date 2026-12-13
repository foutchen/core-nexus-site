"""Couche « vivant » du site Core & Nexus : photos du monde réel, animations et jeu.

Lancer depuis la racine du dépôt :  python3 outils/vivant.py
(à relancer après menu.py si une page a été régénérée ; le script est idempotent)

Il écrit :
  - public/vivant.css et public/vivant.js (photos, crédits, animations, jeu « Devine la machine ») ;
  - dans le <head> de chaque page, entre <!--VIVANT--> et <!--/VIVANT-->, les liens vers ces deux fichiers ;
  - sur l'accueil (FR et EN, et home_tpl.html) : la section « Sur le terrain » (entre <!--TERRAIN-DEBUT--> et
    <!--TERRAIN-FIN-->) et le jeu « Devine la machine » (entre <!--DEVINE-DEBUT--> et <!--DEVINE-FIN-->).

Photos : Wikimedia Commons, licences libres (CC0, domaine public, CC BY, CC BY-SA). Elles sont affichées depuis
les serveurs de Wikimedia (vignettes officielles), avec l'auteur, la licence et le lien vers la fiche de chaque
photo dans le bloc « Crédits photos » ajouté en bas de chaque page qui en montre.
"""
import glob
import hashlib
import html
import json
import os
import re

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

W = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/'
C = 'https://commons.wikimedia.org/wiki/File:'

# id: (vignette, fiche Commons, auteur, licence, légende FR, légende EN)
PHOTOS = {
    'turbine': (W + '6/6a/2018._Sotavento._Steam_turbine_rotor_3.jpg/1280px-2018._Sotavento._Steam_turbine_rotor_3.jpg',
                C + '2018._Sotavento._Steam_turbine_rotor_3.jpg', 'Luis Miguel Bugallo Sánchez (Lmbuga)', 'CC BY-SA 4.0',
                'Rotor de turbine à vapeur (Sotavento, Galice)', 'Steam turbine rotor (Sotavento, Galicia)'),
    'turbine2': (W + 'b/ba/Steam_turbine_rotor_1970.jpg/1280px-Steam_turbine_rotor_1970.jpg',
                 C + 'Steam_turbine_rotor_1970.jpg', 'Ka23 13', 'CC BY-SA 4.0',
                 'Rotor de turbine à vapeur des années 1970', 'Steam turbine rotor from the 1970s'),
    'raffinerie': (W + 'e/e1/Snowfall_at_night_over_Brofjorden_and_Preemraff_oil_refinery.jpg/1920px-Snowfall_at_night_over_Brofjorden_and_Preemraff_oil_refinery.jpg',
                   C + 'Snowfall_at_night_over_Brofjorden_and_Preemraff_oil_refinery.jpg', 'W.carter', 'CC0',
                   'La raffinerie de Preemraff, une nuit de neige (Suède)', 'Preemraff oil refinery on a snowy night (Sweden)'),
    'raffinerie2': (W + '0/0c/Moscow_Oil_Refinery_01.jpg/1920px-Moscow_Oil_Refinery_01.jpg',
                    C + 'Moscow_Oil_Refinery_01.jpg', 'MBH', 'CC BY 4.0',
                    'Une raffinerie de pétrole', 'An oil refinery'),
    'transfo': (W + '0/0a/High-voltage_transformer_750_kV_%D0%A2%D1%80%D0%B0%D0%BD%D1%81%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%BE%D1%80_750_%D0%BA%D0%92.jpg/1280px-High-voltage_transformer_750_kV_%D0%A2%D1%80%D0%B0%D0%BD%D1%81%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%BE%D1%80_750_%D0%BA%D0%92.jpg',
                C + 'High-voltage_transformer_750_kV_%D0%A2%D1%80%D0%B0%D0%BD%D1%81%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%82%D0%BE%D1%80_750_%D0%BA%D0%92.jpg',
                'Novoklimov', 'CC0', 'Transformateur haute tension 750 kV', '750 kV high-voltage transformer'),
    'poste': (W + '2/21/Electrical_substation%2C_Parvomaitsi.jpg/1280px-Electrical_substation%2C_Parvomaitsi.jpg',
              C + 'Electrical_substation,_Parvomaitsi.jpg', 'Powerfox', 'CC BY-SA 4.0',
              'Poste électrique (Parvomaïtsi, Bulgarie)', 'Electrical substation (Parvomaitsi, Bulgaria)'),
    'puces': ('https://upload.wikimedia.org/wikipedia/commons/4/4e/Energy_Efficient_Processors.jpg',
              C + 'Energy_Efficient_Processors.jpg', 'Intel Free Press', 'CC BY 2.0',
              'Processeurs pour centres de données', 'Data centre processors'),
    'salle': (W + 'd/db/Control_Room_%28MSA%29_%2820763863759%29.jpg/1280px-Control_Room_%28MSA%29_%2820763863759%29.jpg',
              C + 'Control_Room_(MSA)_(20763863759).jpg', 'Missouri State Archives', 'Sans restriction connue',
              "Une salle de contrôle d'autrefois", 'A control room of the past'),
    'pompiers': (W + '6/63/Preemraff_firefighters_training_in_Gr%C3%B6t%C3%B6_industrial_area_1.jpg/1280px-Preemraff_firefighters_training_in_Gr%C3%B6t%C3%B6_industrial_area_1.jpg',
                 C + 'Preemraff_firefighters_training_in_Gr%C3%B6t%C3%B6_industrial_area_1.jpg', 'W.carter', 'CC0',
                 "Exercice des pompiers de la raffinerie de Preemraff", 'Preemraff refinery firefighters in training'),
    'pompiers2': (W + '1/15/Preemraff_firefighters_training_in_Gr%C3%B6t%C3%B6_industrial_area_4.jpg/1280px-Preemraff_firefighters_training_in_Gr%C3%B6t%C3%B6_industrial_area_4.jpg',
                  C + 'Preemraff_firefighters_training_in_Gr%C3%B6t%C3%B6_industrial_area_4.jpg', 'W.carter', 'CC0',
                  "Pompiers industriels à l'entraînement", 'Industrial firefighters in training'),
    'chantier': (W + '8/8a/Engineers_at_the_Construction_Site_01.jpg/1280px-Engineers_at_the_Construction_Site_01.jpg',
                 C + 'Engineers_at_the_Construction_Site_01.jpg', 'Manu4ster', 'CC BY-SA 4.0',
                 'Des ingénieurs sur un chantier', 'Engineers on a construction site'),
    'chantier2': (W + 'e/e1/Engineers_at_the_Construction_Site_02.jpg/1280px-Engineers_at_the_Construction_Site_02.jpg',
                  C + 'Engineers_at_the_Construction_Site_02.jpg', 'Manu4ster', 'CC BY-SA 4.0',
                  'Réunion de chantier', 'Site meeting'),
    'chantier6': (W + 'd/d5/Engineers_at_the_Construction_Site_06.jpg/1280px-Engineers_at_the_Construction_Site_06.jpg',
                  C + 'Engineers_at_the_Construction_Site_06.jpg', 'Manu4ster', 'CC BY-SA 4.0',
                  'Ingénieurs sur un chantier de bâtiment', 'Engineers on a building site'),
    'chantier8': (W + 'f/f0/Engineers_at_the_Construction_Site_08.jpg/1280px-Engineers_at_the_Construction_Site_08.jpg',
                  C + 'Engineers_at_the_Construction_Site_08.jpg', 'Manu4ster', 'CC BY-SA 4.0',
                  'Du plan au chantier', 'From drawing to site'),
    'chantier13': (W + 'c/c9/Engineers_at_the_Construction_Site_13.jpg/1280px-Engineers_at_the_Construction_Site_13.jpg',
                   C + 'Engineers_at_the_Construction_Site_13.jpg', 'Manu4ster', 'CC BY-SA 4.0',
                   'Un bâtiment en construction', 'A building under construction'),
    'offshore': (W + '4/48/00_3783_Oil_and_gas_platform_in_Norway.jpg/1280px-00_3783_Oil_and_gas_platform_in_Norway.jpg',
                 C + '00_3783_Oil_and_gas_platform_in_Norway.jpg', 'W. Bulach', 'CC BY-SA 4.0',
                 'Plateforme pétrolière et gazière (Norvège)', 'Oil and gas platform (Norway)'),
    'p51': (W + 'a/ab/Oil_platform_P-51_%28Brazil%29.jpg/1280px-Oil_platform_P-51_%28Brazil%29.jpg',
            C + 'Oil_platform_P-51_(Brazil).jpg', 'Divulgação Petrobras / ABr', 'CC BY 3.0 BR',
            'La plateforme P-51 de Petrobras (Brésil)', 'Petrobras P-51 platform (Brazil)'),
}

# Candidats provisoires, à trier sur la planche /credits-photos/
CANDIDATS = {
    'c_dampf': W + 'd/d7/Dampfturbine_Laeufer01.jpg/1280px-Dampfturbine_Laeufer01.jpg',
    'c_sot2': W + '6/6f/2018._Sotavento._Steam_turbine_rotor._Galiza-2.jpg/1280px-2018._Sotavento._Steam_turbine_rotor._Galiza-2.jpg',
    'c_rot70b': W + '5/58/Steam_turbine_rotor_1970_b.jpg/1280px-Steam_turbine_rotor_1970_b.jpg',
    'c_mina': 'https://upload.wikimedia.org/wikipedia/commons/1/1d/Mina-Al-Ahmadi_oil_refinery_night.jpg',
    'c_blue': W + '7/7d/Blue_hour_fog_over_Preemraff_oil_refinery_by_Brofjorden.jpg/1920px-Blue_hour_fog_over_Preemraff_oil_refinery_by_Brofjorden.jpg',
    'c_mos2': W + '7/7b/Moscow_Oil_Refinery_02.jpg/1920px-Moscow_Oil_Refinery_02.jpg',
    'c_valero': W + '9/96/Night_at_Valero_Refinery_in_Chalmette_Louisiana_02.jpg/1920px-Night_at_Valero_Refinery_in_Chalmette_Louisiana_02.jpg',
    'c_lodz': W + 'f/f0/Electrical_substation_%C5%81%C3%B3d%C5%BA-Retkinia.JPG/1280px-Electrical_substation_%C5%81%C3%B3d%C5%BA-Retkinia.JPG',
    'c_daug': W + '6/6c/Electrical_substation_in_%C4%8Cerepova%2C_Daugavpils.jpg/1280px-Electrical_substation_in_%C4%8Cerepova%2C_Daugavpils.jpg',
    'c_pomp2': W + '6/6c/Preemraff_firefighters_training_in_Gr%C3%B6t%C3%B6_industrial_area_2.jpg/1280px-Preemraff_firefighters_training_in_Gr%C3%B6t%C3%B6_industrial_area_2.jpg',
    'c_pomp3': W + '1/1a/Preemraff_firefighters_training_in_Gr%C3%B6t%C3%B6_industrial_area_3.jpg/1280px-Preemraff_firefighters_training_in_Gr%C3%B6t%C3%B6_industrial_area_3.jpg',
    'c_pomp6': W + '0/0d/Preemraff_firefighters_training_in_Gr%C3%B6t%C3%B6_industrial_area_6.jpg/1280px-Preemraff_firefighters_training_in_Gr%C3%B6t%C3%B6_industrial_area_6.jpg',
    'c_crew': W + '2/27/Oil_Platform_Crew_Transfer.jpg/1280px-Oil_Platform_Crew_Transfer.jpg',
    'c_risers': W + '0/0f/Risers_going_below_a_offshore_oil_platform.jpg/1280px-Risers_going_below_a_offshore_oil_platform.jpg',
    'c_soud': W + 'b/b5/Shower_of_sparks_110524-N-TC501-018.jpg/1280px-Shower_of_sparks_110524-N-TC501-018.jpg',
}

# Bandeau photo des pages (chemin sans /en/) : id de la photo
PAGES = {
    'mecanique/': 'turbine', 'genie-civil/': 'chantier6', 'materiaux/': 'turbine2',
    'procedes/': 'raffinerie', 'thermodynamique/': 'turbine2', 'energies/': 'offshore',
    'electricite/': 'transfo', 'instrumentation/': 'poste',
    'informatique/': 'puces', 'outils-numeriques/': 'salle', 'intelligence-artificielle/': 'puces', 'cybersecurite/': 'salle',
    'hse/': 'pompiers2', 'management/': 'chantier2', 'strategie/': 'p51', 'veille/': 'raffinerie2', 'veille-fin-2026/': 'raffinerie2',
    'architecture-bioclimatique/': 'chantier13', 'bim-et-plans/': 'chantier8',
    'poles/': 'raffinerie', 'poles/mecanique-et-structures/': 'turbine', 'poles/energie-et-procedes/': 'raffinerie',
    'poles/electricite-et-automatisme/': 'transfo', 'poles/numerique-et-ia/': 'puces', 'poles/securite-et-hse/': 'pompiers',
    'poles/management-strategie-et-veille/': 'chantier', 'poles/architecture/': 'chantier13',
}
# Photo de chaque carte pôle de l'accueil, dans l'ordre des pôles 01 à 07
CARTES = ['turbine', 'raffinerie', 'transfo', 'puces', 'pompiers', 'chantier', 'chantier13']

# ---------------------------------------------------------------- « Sur le terrain »
TERRAIN = [
    # photo, couleur du pôle, lien, étiquette FR, titre FR, texte FR, étiquette EN, titre EN, texte EN
    ('turbine', '#2F5D8A', 'mecanique/', 'Pôle 01 · Mécanique',
     "Le rotor d'une turbine à vapeur",
     "Chaque rangée d'aubes prend un peu d'énergie à la vapeur. Les aubes grandissent d'un étage à l'autre : en se détendant, la vapeur prend de plus en plus de place.",
     'Hub 01 · Mechanics', 'A steam turbine rotor',
     'Each row of blades takes a little energy from the steam. The blades grow from one stage to the next: as the steam expands, it takes up more and more room.'),
    ('raffinerie', '#A2492F', 'procedes/', 'Pôle 02 · Procédés',
     'Une raffinerie, une nuit de neige',
     'Les grandes colonnes séparent le pétrole brut par distillation : les produits légers montent vers le haut, les lourds restent en bas. Le site tourne jour et nuit.',
     'Hub 02 · Process', 'A refinery on a snowy night',
     'The tall columns separate crude oil by distillation: light products rise to the top, heavy ones stay at the bottom. The site runs day and night.'),
    ('transfo', '#8A6200', 'electricite/', 'Pôle 03 · Électricité',
     'Un transformateur de 750 000 volts',
     "Il élève la tension pour transporter l'électricité loin. À puissance égale, plus de tension veut dire moins de courant, donc des câbles qui chauffent moins.",
     'Hub 03 · Electricity', 'A 750,000-volt transformer',
     'It steps the voltage up to carry electricity over long distances. For the same power, more voltage means less current, so the lines heat up less.'),
    ('puces', '#2A7262', 'informatique/', 'Pôle 04 · Numérique',
     'Le numérique a un poids physique',
     "Chaque watt consommé par une puce finit en chaleur. Dans un centre de données, il faut l'évacuer en permanence : le refroidissement pèse lourd dans la facture.",
     'Hub 04 · Digital', 'Digital has a physical weight',
     'Every watt a chip uses ends up as heat. In a data centre it must be removed all the time: cooling weighs heavily on the bill.'),
    ('pompiers', '#6B6A1E', 'hse/', 'Pôle 05 · Sécurité',
     "L'exercice des pompiers d'une raffinerie",
     "Sur un site industriel, l'équipe d'intervention s'entraîne souvent. C'est la dernière barrière de sécurité : celle qu'on espère ne jamais utiliser.",
     'Hub 05 · Safety', "A refinery fire crew's drill",
     'On an industrial site the response team trains often. It is the last safety barrier: the one you hope never to use.'),
    ('chantier', '#6A4C93', 'management/', 'Pôle 06 · Management',
     'Des ingénieurs sur le chantier',
     'Un projet se gagne ou se perd sur le terrain : le planning, les interfaces entre métiers et les décisions prises vite, casque sur la tête.',
     'Hub 06 · Management', 'Engineers on site',
     'A project is won or lost on site: the schedule, the interfaces between trades and the quick decisions made with a hard hat on.'),
    ('chantier13', '#8B3A4E', 'bim-et-plans/', 'Pôle 07 · Architecture',
     "Du plan d'architecte au béton",
     "Entre le dessin et le bâtiment, il y a le plan d'exécution : chaque armature, chaque gaine et chaque trémie doivent trouver leur place avant de couler.",
     'Hub 07 · Architecture', "From the architect's drawing to concrete",
     'Between the drawing and the building comes the construction drawing: every rebar, duct and opening must find its place before the pour.'),
]

# ---------------------------------------------------------------- « Devine la machine »
DEVINE = [
    # photo, bonne réponse (index), options FR, options EN, explication FR, explication EN
    ('turbine', 0, ['Un rotor de turbine', 'Une vis sans fin', "Une hélice de bateau"],
     ['A turbine rotor', 'A worm screw', "A ship's propeller"],
     "Des centaines d'aubes profilées comme de petites ailes, montées sur un arbre : la vapeur les fait tourner à 3 000 tours par minute en Europe.",
     'Hundreds of blades shaped like small wings on a shaft: in Europe, the steam spins them at 3,000 rpm.'),
    ('transfo', 1, ['Un moteur de locomotive', 'Un transformateur haute tension', 'Une chaudière'],
     ['A locomotive engine', 'A high-voltage transformer', 'A boiler'],
     "Les grandes bornes isolantes laissent sortir les conducteurs sous très haute tension, loin de la cuve remplie d'huile.",
     'The tall insulating bushings bring the very-high-voltage conductors out, far from the oil-filled tank.'),
    ('offshore', 2, ['Un pont suspendu', 'Une grue portuaire', 'Une plateforme en mer'],
     ['A suspension bridge', 'A harbour crane', 'An offshore platform'],
     "Une usine posée sur des jambes d'acier : forage, traitement du pétrole et du gaz, logements et hélistation, au milieu de la mer.",
     'A factory on steel legs: drilling, oil and gas processing, living quarters and a helideck, out at sea.'),
    ('poste', 0, ['Un poste électrique', 'Une antenne relais', 'Une raffinerie'],
     ['An electrical substation', 'A mobile phone mast', 'A refinery'],
     "Disjoncteurs, sectionneurs et jeux de barres : le poste aiguille l'électricité et change sa tension entre les lignes.",
     'Circuit breakers, disconnectors and busbars: the substation routes electricity and changes its voltage between lines.'),
    ('raffinerie2', 1, ['Une centrale nucléaire', 'Une raffinerie', 'Une papeterie'],
     ['A nuclear power plant', 'A refinery', 'A paper mill'],
     'Colonnes de distillation, fours et kilomètres de tuyauteries : on y transforme le pétrole brut en carburants et en bases pour la chimie.',
     'Distillation columns, furnaces and miles of piping: crude oil becomes fuels and feedstocks for chemistry.'),
    ('chantier13', 2, ['Une carrière', 'Un port', 'Un chantier de bâtiment'],
     ['A quarry', 'A harbour', 'A building site'],
     "Poteaux, dalles et coffrages : la structure en béton armé monte étage par étage, selon les plans d'exécution.",
     'Columns, slabs and formwork: the reinforced concrete frame rises floor by floor, following the construction drawings.'),
]

T = {
    'fr': dict(kick='Sur le terrain', h2="L'ingénierie,<br>en vrai.",
               lede="Derrière chaque concept, des machines et des gens. Sept photos du monde réel, une par pôle : faites défiler, survolez, cliquez.",
               lire='Lire le thème', stamp='Vu sur le terrain', hint='glissez pour voir la suite',
               gk='Le jeu de la semaine', gh='Devine la machine', gl="On zoome très fort sur une photo. À vous de deviner ce que c'est. Moins vous demandez d'indices, plus vous marquez de points.",
               indice='Un indice (dézoomer)', suiv='Photo suivante', score='Score', manche='Photo',
               fin='Partie terminée', rejouer='Rejouer', partager='Défier le groupe sur WhatsApp',
               bravo='Bien vu !', rate='Raté !', cetait="C'était :", pts='points',
               share="J'ai fait {s} sur {m} au jeu « Devine la machine » de Core & Nexus. À vous ! https://core-nexus-tkzi.onrender.com/#devine"),
    'en': dict(kick='On site', h2='Engineering,<br>for real.',
               lede='Behind every concept there are machines and people. Seven real-world photos, one per hub: scroll, hover, click.',
               lire='Read the topic', stamp='Seen on site', hint='swipe to see more',
               gk="This week's game", gh='Guess the machine', gl='We zoom right into a photo. Guess what it is. The fewer hints you ask for, the more points you score.',
               indice='A hint (zoom out)', suiv='Next photo', score='Score', manche='Photo',
               fin='Game over', rejouer='Play again', partager='Challenge the group on WhatsApp',
               bravo='Well spotted!', rate='Missed!', cetait='It was:', pts='points',
               share='I scored {s} out of {m} at Core & Nexus "Guess the machine". Your turn! https://core-nexus-tkzi.onrender.com/en/#devine'),
}


def e(s):
    return html.escape(s, quote=True)


def bloc_terrain(lang):
    t = T[lang]
    pre = '' if lang == 'fr' else ''
    cards = []
    for i, (pid, col, href, ef, tf, xf, ee, te, xe) in enumerate(TERRAIN):
        p = PHOTOS[pid]
        et, ti, tx = (ef, tf, xf) if lang == 'fr' else (ee, te, xe)
        cards.append(
            f'<figure class="vv-tc" style="--pc:{col};--rot:{(-1.6, 1.2, -0.8, 1.5, -1.2, 0.9, -1.4)[i]}deg" data-photo="{pid}">'
            f'<div class="vv-ph"><img src="{e(p[0])}" alt="{e(p[4] if lang == "fr" else p[5])}" loading="lazy" decoding="async" referrerpolicy="no-referrer">'
            f'<svg class="vv-cote" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M3 4H97M3 2V6M97 2V6"/><path pathLength="1" d="M96 8V96M94 8H98M94 96H98"/></svg>'
            f'<span class="vv-tape"></span><span class="vv-no">{i + 1:02d}</span></div>'
            f'<figcaption><span class="vv-et">{e(et)}</span><b>{e(ti)}</b><span class="vv-tx">{e(tx)}</span>'
            f'<a href="{pre}{href}">{e(t["lire"])} <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></figcaption></figure>')
    return ('<!--TERRAIN-DEBUT-->\n<section class="blk vv-terrain" id="terrain" aria-label="' + e(t['kick']) + '">'
            '<div class="vv-ruban" aria-hidden="true"></div><div class="wrap">'
            f'<div class="head rv"><div><p class="kick">{e(t["kick"])}</p><h2>{t["h2"]}</h2></div><p>{e(t["lede"])}</p></div>'
            f'<span class="vv-stamp" aria-hidden="true">{e(t["stamp"])}</span>'
            f'<div class="vv-reel" tabindex="0" role="region" aria-label="{e(t["kick"])}">' + ''.join(cards) + '</div>'
            f'<p class="vv-hint hand" aria-hidden="true">↔ {e(t["hint"])}</p>'
            '</div></section>\n<!--TERRAIN-FIN-->\n')


def bloc_devine(lang):
    t = T[lang]
    return ('<!--DEVINE-DEBUT-->\n<section class="blk vv-devine" id="devine"><div class="wrap">'
            f'<div class="vv-game rv" data-lang="{lang}">'
            f'<div class="vv-gtxt"><p class="kick">{e(t["gk"])}</p><h2>{e(t["gh"])}</h2><p>{e(t["gl"])}</p>'
            f'<div class="vv-hud"><span>{e(t["manche"])} <b class="vv-r">1</b>/<b class="vv-n">{len(DEVINE)}</b></span><span>{e(t["score"])} <b class="vv-s">0</b></span></div></div>'
            '<div class="vv-gplay"><div class="vv-lens"><img alt="" referrerpolicy="no-referrer"><span class="vv-cross" aria-hidden="true"></span><span class="vv-zoom" aria-hidden="true">×4</span></div>'
            '<div class="vv-opts" role="group"></div>'
            f'<p class="vv-msg" aria-live="polite"></p>'
            f'<div class="vv-gbtn"><button type="button" class="vv-hintb">{e(t["indice"])}</button><button type="button" class="vv-next" hidden>{e(t["suiv"])} →</button></div>'
            '</div></div></div></section>\n<!--DEVINE-FIN-->\n')


CSS = r"""
/* ===== Core & Nexus · couche vivante (outils/vivant.py) ===== */
:root{--vv-ink:#111418;--vv-mus:#8A6200;--vv-gold:#C99A2E}
/* grain de papier, discret, sur tout le site */
html.vv body::after{content:"";position:fixed;inset:0;pointer-events:none;z-index:9998;opacity:.07;mix-blend-mode:multiply;
 background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .9 0'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E")}
/* barre de progression de lecture */
.vv-prog{position:fixed;left:0;top:0;height:4px;width:100%;transform-origin:0 50%;transform:scaleX(0);background:repeating-linear-gradient(-45deg,var(--vv-ink) 0 8px,var(--vv-gold) 8px 16px);z-index:9999;pointer-events:none}
/* ruban de chantier */
.vv-ruban{height:18px;background:repeating-linear-gradient(-45deg,var(--vv-ink) 0 16px,var(--vv-gold) 16px 32px);border-block:2px solid var(--vv-ink);background-size:45px 45px;animation:vvRub 2.4s linear infinite}
@keyframes vvRub{to{background-position:45px 0}}
/* photo épinglée */
.vv-ph{position:relative;overflow:hidden;border:2px solid var(--vv-ink);border-radius:14px;background:#d9dee2 linear-gradient(110deg,#d9dee2 30%,#eef1f3 50%,#d9dee2 70%) 0 0/300% 100%;animation:vvShim 1.6s linear infinite}
.vv-ph.ok{animation:none;background:#1b1f24}
@keyframes vvShim{to{background-position:-300% 0}}
.vv-ph img{display:block;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .6s,transform 1.2s cubic-bezier(.2,.7,.2,1),filter .5s;filter:saturate(.92) contrast(1.04)}
.vv-ph.ok img{opacity:1}
.vv-ph.ko img{display:none}
.vv-ph.ko::after{content:"Photo indisponible";position:absolute;inset:0;display:grid;place-items:center;font:500 14px Fredoka,sans-serif;color:#45505B}
.vv-tape{position:absolute;top:-8px;left:50%;width:90px;height:26px;margin-left:-45px;background:rgba(201,154,46,.78);transform:rotate(-4deg);box-shadow:0 2px 4px rgba(0,0,0,.18);z-index:2;
 -webkit-mask:linear-gradient(90deg,transparent 0 3px,#000 3px calc(100% - 3px),transparent 0);mask:linear-gradient(90deg,transparent 0 3px,#000 3px calc(100% - 3px),transparent 0)}
/* ---- Sur le terrain ---- */
.vv-terrain{position:relative;padding-top:0!important;background:#16191d;color:#fff;overflow:hidden}
.vv-terrain .wrap{position:relative;padding-top:clamp(40px,6vw,72px)}
.vv-terrain .head h2,.vv-terrain .head p{color:#fff}.vv-terrain .head p{opacity:.82}
.vv-terrain .kick{color:var(--vv-gold)}.vv-terrain .kick::before{background:var(--vv-gold)!important}
.vv-terrain::before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:28px 28px;pointer-events:none}
.vv-stamp{position:absolute;right:clamp(10px,4vw,40px);top:clamp(30px,5vw,60px);font:700 15px Fredoka,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--vv-gold);border:3px double var(--vv-gold);padding:8px 14px;border-radius:8px;transform:rotate(8deg) scale(2.2);opacity:0;transition:transform .45s cubic-bezier(.3,1.6,.5,1),opacity .2s}
.vv-terrain.in .vv-stamp{opacity:.9;transform:rotate(8deg) scale(1)}
@media (max-width:640px){.vv-stamp{display:none}}
.vv-reel{display:flex;gap:clamp(18px,3vw,34px);overflow-x:auto;scroll-snap-type:x mandatory;padding:26px 6px 30px;margin:8px -6px 0;scrollbar-width:thin;scrollbar-color:var(--vv-gold) transparent;outline:none}
.vv-tc{flex:0 0 min(84vw,430px);margin:0;scroll-snap-align:center;background:#fff;color:var(--vv-ink);border-radius:18px;padding:12px 12px 18px;transform:rotate(var(--rot));box-shadow:0 18px 30px -12px rgba(0,0,0,.6);transition:transform .45s cubic-bezier(.2,.7,.2,1),box-shadow .45s;opacity:0;translate:0 40px}
.vv-tc.in{opacity:1;translate:0 0;transition:transform .45s cubic-bezier(.2,.7,.2,1),box-shadow .45s,opacity .6s,translate .7s cubic-bezier(.2,.7,.2,1)}
.vv-tc:hover,.vv-tc:focus-within{transform:rotate(0) translateY(-8px) scale(1.02);box-shadow:0 30px 40px -14px rgba(0,0,0,.7)}
.vv-tc .vv-ph{aspect-ratio:4/3}
.vv-tc.in .vv-ph img{animation:vvKen 16s ease-in-out infinite alternate}
.vv-tc:hover .vv-ph img{filter:saturate(1.15) contrast(1.08)}
@keyframes vvKen{from{transform:scale(1.02) translate(0,0)}to{transform:scale(1.14) translate(-2%,-2%)}}
.vv-cote{position:absolute;inset:0;width:100%;height:100%;z-index:1;pointer-events:none}
.vv-cote path{fill:none;stroke:#fff;stroke-width:.6;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.2s .3s ease;filter:drop-shadow(0 0 2px rgba(0,0,0,.8))}
.vv-cote path{stroke-width:2}
.vv-tc.in .vv-cote path{stroke-dashoffset:0}
.vv-no{position:absolute;left:10px;bottom:10px;z-index:2;font:700 13px Fredoka,sans-serif;background:var(--pc);color:#fff;border:2px solid #fff;border-radius:999px;padding:4px 10px}
.vv-tc figcaption{display:flex;flex-direction:column;gap:6px;padding:14px 6px 0}
.vv-et{font:600 12px Fredoka,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--pc)}
.vv-tc b{font:600 21px/1.2 Fredoka,sans-serif}
.vv-tx{font-size:15.5px;line-height:1.55;color:#45505B}
.vv-tc a{align-self:flex-start;margin-top:6px;display:inline-flex;align-items:center;gap:8px;font:600 15px Fredoka,sans-serif;color:var(--vv-ink);text-decoration:none;border-bottom:3px solid var(--pc);padding-bottom:2px}
.vv-tc a svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;transition:transform .25s}
.vv-tc a:hover svg{transform:translateX(4px)}
.vv-hint{margin:0 0 clamp(30px,5vw,60px);text-align:center;color:var(--vv-gold);font-size:20px}
/* ---- cartes pôle de l'accueil : photo réelle + pictogramme ---- */
.card .ic.vv-ic{position:relative;height:150px!important;background:#1b1f24!important;padding:0;border:2px solid var(--vv-ink)}
.card .ic.vv-ic img.vv-cimg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .6s,transform .9s cubic-bezier(.2,.7,.2,1),filter .5s;filter:grayscale(.55) contrast(1.05)}
.card .ic.vv-ic img.vv-cimg.ok{opacity:1}
.card:hover .ic.vv-ic img.vv-cimg{transform:scale(1.08);filter:none}
.card .ic.vv-ic::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 40%,color-mix(in srgb,var(--c) 75%,transparent));pointer-events:none}
.card .ic.vv-ic svg{position:absolute;right:8px;bottom:8px;width:70px!important;height:56px!important;z-index:1;background:#fff;border-radius:12px;border:2px solid var(--vv-ink);padding:2px;transition:transform .35s cubic-bezier(.3,1.6,.5,1)}
.card:hover .ic.vv-ic svg{transform:rotate(-6deg) scale(1.08)}
/* ---- bandeau photo des pages thème et pôle ---- */
.vv-banner{position:relative;max-width:1180px;margin:clamp(18px,3vw,32px) auto;padding:0 clamp(16px,4vw,40px)}
.vv-banner figure{margin:0;position:relative}
.vv-banner .vv-ph{height:clamp(200px,34vw,400px);border-radius:20px;box-shadow:10px 10px 0 -2px var(--vv-ink)}
.vv-banner .vv-ph img{transform:scale(1.12);will-change:transform}
.vv-banner figcaption{position:absolute;left:clamp(14px,2vw,24px);bottom:clamp(14px,2vw,24px);z-index:2;background:#fff;border:2px solid var(--vv-ink);border-radius:12px;padding:8px 14px;font:500 14.5px/1.35 Fredoka,sans-serif;max-width:min(80%,520px);box-shadow:4px 4px 0 var(--vv-gold)}
.vv-banner figcaption small{display:block;color:#45505B;font-size:12.5px}
.vv-banner .vv-tape{left:auto;right:40px;margin:0;transform:rotate(5deg)}
/* ---- Devine la machine ---- */
.vv-devine{background:repeating-linear-gradient(0deg,transparent 0 27px,rgba(17,20,24,.06) 27px 28px),#F4EAD0;border-block:2px solid var(--vv-ink)}
.vv-game{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(24px,4vw,56px);align-items:center}
@media (max-width:860px){.vv-game{grid-template-columns:1fr}}
.vv-game h2{font-size:clamp(34px,5vw,58px);line-height:1.02;margin:8px 0 14px}
.vv-hud{display:flex;gap:12px;flex-wrap:wrap;margin-top:18px}
.vv-hud span{font:600 16px Fredoka,sans-serif;background:#fff;border:2px solid var(--vv-ink);border-radius:999px;padding:8px 16px}
.vv-hud b{font-variant-numeric:tabular-nums}
.vv-s.pop{display:inline-block;animation:vvPop .5s cubic-bezier(.3,1.8,.5,1)}
@keyframes vvPop{40%{transform:scale(1.7);color:var(--vv-mus)}}
.vv-lens{position:relative;aspect-ratio:1/1;border-radius:50%;overflow:hidden;border:10px solid var(--vv-ink);box-shadow:0 0 0 4px var(--vv-gold),14px 14px 0 2px rgba(17,20,24,.85);background:#1b1f24;max-width:440px;margin:0 auto}
.vv-lens img{width:100%;height:100%;object-fit:cover;transform:scale(var(--z,4));transition:transform .9s cubic-bezier(.2,.7,.2,1),filter .6s;filter:blur(calc((var(--z,4) - 1) * 1.2px))}
.vv-cross{position:absolute;inset:0;pointer-events:none;background:linear-gradient(rgba(255,255,255,.55),rgba(255,255,255,.55)) 50% 0/1.5px 100% no-repeat,linear-gradient(rgba(255,255,255,.55),rgba(255,255,255,.55)) 0 50%/100% 1.5px no-repeat}
.vv-lens.done .vv-cross{opacity:0;transition:opacity .4s}
.vv-zoom{position:absolute;top:14px;left:50%;transform:translateX(-50%);font:700 14px Fredoka,sans-serif;background:var(--vv-gold);color:var(--vv-ink);border-radius:999px;padding:3px 12px}
.vv-opts{display:grid;gap:10px;margin:18px auto 0;max-width:520px}
.vv-opts button,.vv-gbtn button{font:600 16.5px Fredoka,sans-serif;min-height:50px;padding:10px 18px;border-radius:14px;border:2px solid var(--vv-ink);background:#fff;color:var(--vv-ink);cursor:pointer;text-align:left;transition:transform .2s cubic-bezier(.3,1.6,.5,1),background .2s,box-shadow .2s;box-shadow:0 4px 0 var(--vv-ink)}
.vv-opts button:hover:not(:disabled){transform:translateY(-2px);box-shadow:0 6px 0 var(--vv-ink)}
.vv-opts button:active:not(:disabled){transform:translateY(3px);box-shadow:0 1px 0 var(--vv-ink)}
.vv-opts button.good{background:#DCEFE6;border-color:#2A7262;box-shadow:0 4px 0 #2A7262}
.vv-opts button.bad{background:#F6E2DB;border-color:#A2492F;box-shadow:0 4px 0 #A2492F;animation:vvShake .4s}
@keyframes vvShake{25%{transform:translateX(-6px)}75%{transform:translateX(6px)}}
.vv-opts button:disabled{cursor:default}
.vv-msg{min-height:3.2em;margin:14px auto 0;max-width:520px;font-size:16px;line-height:1.5}
.vv-gbtn{display:flex;gap:10px;flex-wrap:wrap;max-width:520px;margin:6px auto 0}
.vv-gbtn button{text-align:center}
.vv-gbtn .vv-next{background:var(--vv-ink);color:#fff}
.vv-hintb:disabled{opacity:.45;cursor:default}
.vv-share{display:inline-flex;align-items:center;gap:8px;font:600 16px Fredoka,sans-serif;background:#25D366;color:#0b2e17;border:2px solid var(--vv-ink);border-radius:999px;padding:12px 20px;text-decoration:none;box-shadow:0 4px 0 var(--vv-ink)}
.vv-burst{position:absolute;pointer-events:none;width:14px;height:14px;z-index:5;animation:vvB .9s ease-out forwards}
@keyframes vvB{to{transform:translate(var(--dx),var(--dy)) rotate(var(--dr));opacity:0}}
/* ---- crédits photos ---- */
.vv-credits{max-width:1180px;margin:0 auto;padding:10px clamp(16px,4vw,40px) 26px;font:400 13px/1.5 Fredoka,sans-serif;color:#45505B}
.vv-credits summary{cursor:pointer;font-weight:600;color:var(--vv-ink)}
.vv-credits ul{margin:8px 0 0;padding-left:18px}
.vv-credits a{color:inherit}
@media (prefers-reduced-motion:reduce){
 .vv-ruban,.vv-tc.in .vv-ph img,.vv-ph{animation:none!important}
 .vv-tc{opacity:1;translate:none}.vv-cote path{stroke-dashoffset:0}
 .vv-banner .vv-ph img{transform:none}.vv-stamp{transition:none}
}
"""

JS = r"""
(()=>{
const P=__PHOTOS__, PAGES=__PAGES__, CARTES=__CARTES__, DEV=__DEVINE__, TT=__T__;
const D=document, H=D.documentElement; H.classList.add('vv');
const lang=(H.lang||'fr').slice(0,2)==='en'?'en':'fr', t=TT[lang];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const used=new Set();
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function load(img,box){const ok=()=>{box&&box.classList.add('ok');img.classList.add('ok')};
 if(img.complete&&img.naturalWidth)ok();else{img.addEventListener('load',ok,{once:true});img.addEventListener('error',()=>{box&&box.classList.add('ko')},{once:true})}}
function photo(id,alt){const p=P[id];used.add(id);const i=new Image();i.src=p[0];i.alt=alt==null?(lang==='en'?p[5]:p[4]):alt;i.loading='lazy';i.decoding='async';i.referrerPolicy='no-referrer';return i}
// barre de progression
const bar=D.createElement('div');bar.className='vv-prog';bar.setAttribute('aria-hidden','true');
D.addEventListener('DOMContentLoaded',()=>{
 D.body.appendChild(bar);
 let tick=false;const onS=()=>{if(tick)return;tick=true;requestAnimationFrame(()=>{const h=D.documentElement.scrollHeight-innerHeight;bar.style.transform=`scaleX(${h>0?scrollY/h:0})`;
  D.querySelectorAll('.vv-banner .vv-ph img').forEach(im=>{if(RM)return;const r=im.parentNode.getBoundingClientRect();const k=(r.top+r.height/2-innerHeight/2)/innerHeight;im.style.transform=`scale(1.12) translateY(${(-k*6).toFixed(2)}%)`});tick=false})};
 addEventListener('scroll',onS,{passive:true});onS();
 // apparitions
 const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}}),{threshold:.2});
 D.querySelectorAll('.vv-tc,.vv-terrain,.vv-game').forEach(el=>io.observe(el));
 // photos déjà écrites dans la page (Sur le terrain)
 D.querySelectorAll('.vv-tc').forEach(f=>{used.add(f.dataset.photo);load(f.querySelector('img'),f.querySelector('.vv-ph'))});
 // défilement du ruban photo à la molette horizontale + glisser à la souris
 const reel=D.querySelector('.vv-reel');
 if(reel){let down=false,sx=0,sl=0,moved=false;
  reel.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse')return;down=true;moved=false;sx=e.clientX;sl=reel.scrollLeft;reel.style.scrollSnapType='none'});
  addEventListener('pointermove',e=>{if(!down)return;const dx=e.clientX-sx;if(Math.abs(dx)>4)moved=true;reel.scrollLeft=sl-dx});
  addEventListener('pointerup',()=>{if(!down)return;down=false;reel.style.scrollSnapType=''});
  reel.addEventListener('click',e=>{if(moved){e.preventDefault();e.stopPropagation()}},true);
  reel.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();reel.scrollBy({left:(e.key==='ArrowRight'?1:-1)*reel.clientWidth*.8,behavior:RM?'auto':'smooth'})}});
 }
 // cartes pôle de l'accueil
 D.querySelectorAll('#poles .card').forEach(c=>{const m=(c.querySelector('.no')||{}).textContent;const n=m&&parseInt(m.replace(/\D/g,''),10);const id=CARTES[(n||0)-1];const ic=c.querySelector('.ic');
  if(!id||!ic||ic.classList.contains('vv-ic'))return;const im=photo(id,'');im.className='vv-cimg';ic.classList.add('vv-ic');ic.prepend(im);load(im,null)});
 // bandeau photo des pages thème et pôle
 let path=location.pathname.replace(/index\.html$/,'').replace(/^\/+/,'').replace(/^en\//,'');
 const id=PAGES[path];
 if(id&&!D.querySelector('.vv-banner')){const hd=D.querySelector('body > header, header.band, header');
  if(hd){const p=P[id];const s=D.createElement('div');s.className='vv-banner';
   const fig=D.createElement('figure');const box=D.createElement('div');box.className='vv-ph';const im=photo(id);box.appendChild(im);
   box.insertAdjacentHTML('beforeend','<span class="vv-tape"></span>');fig.appendChild(box);
   fig.insertAdjacentHTML('beforeend',`<figcaption>${esc(lang==='en'?p[5]:p[4])}<small>${lang==='en'?'Photo':'Photo'} : ${esc(p[2])} · ${esc(p[3])}</small></figcaption>`);
   s.appendChild(fig);hd.after(s);load(im,box)}}
 // jeu
 const g=D.querySelector('.vv-game');if(g)game(g);
 // crédits photos
 if(used.size){const d=D.createElement('details');d.className='vv-credits';
  d.innerHTML=`<summary>${lang==='en'?'Photo credits':'Crédits photos'}</summary><ul>`+[...used].map(k=>{const p=P[k];return `<li><a href="${esc(p[1])}" target="_blank" rel="noopener">${esc(lang==='en'?p[5]:p[4])}</a> : ${esc(p[2])}, ${esc(p[3])}, Wikimedia Commons</li>`}).join('')+'</ul>';
  const f=D.querySelector('footer');f?f.after(d):D.body.appendChild(d)}
});
function game(g){
 const lens=g.querySelector('.vv-lens'),img=lens.querySelector('img'),zl=lens.querySelector('.vv-zoom'),opts=g.querySelector('.vv-opts'),msg=g.querySelector('.vv-msg'),
  hb=g.querySelector('.vv-hintb'),nb=g.querySelector('.vv-next'),rE=g.querySelector('.vv-r'),sE=g.querySelector('.vv-s');
 const Z=[4,2.6,1.7,1];let order=[],k=0,z=0,score=0,done=false;
 DEV.forEach(d=>used.add(d[0]));
 const shuffle=a=>{for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
 function setZ(){lens.style.setProperty('--z',Z[z]);img.style.setProperty('--z',Z[z]);zl.textContent=Z[z]===1?'×1':'×'+String(Z[z]).replace('.',lang==='en'?'.':',');hb.disabled=z>=Z.length-2||done}
 function start(){order=shuffle(DEV.map((_,i)=>i));k=0;score=0;sE.textContent='0';round()}
 function round(){done=false;z=0;const d=DEV[order[k]],p=P[d[0]];rE.textContent=k+1;lens.classList.remove('done');
  img.style.transition='none';img.src=p[0];img.alt='';setZ();void img.offsetWidth;img.style.transition='';
  const lab=lang==='en'?d[3]:d[2];opts.innerHTML='';shuffle(lab.map((l,i)=>i)).forEach(i=>{const b=D.createElement('button');b.type='button';b.textContent=lab[i];b.dataset.i=i;b.onclick=()=>answer(b,i);opts.appendChild(b)});
  msg.textContent='';nb.hidden=true;hb.hidden=false}
 function answer(b,i){if(done)return;done=true;const d=DEV[order[k]],ok=i===d[1];const pts=ok?Math.max(1,3-z):0;score+=pts;
  opts.querySelectorAll('button').forEach(x=>{x.disabled=true;if(+x.dataset.i===d[1])x.classList.add('good')});if(!ok)b.classList.add('bad');
  z=Z.length-1;setZ();lens.classList.add('done');sE.textContent=score;sE.classList.remove('pop');void sE.offsetWidth;sE.classList.add('pop');
  const lab=lang==='en'?d[3]:d[2];const ex=lang==='en'?d[5]:d[4];
  msg.innerHTML=`<b>${ok?t.bravo+' +'+pts+' '+t.pts:t.rate+' '+t.cetait+' '+esc(lab[d[1]].toLowerCase())+'.'}</b> ${esc(ex)}`;
  if(ok&&!RM)burst(b);hb.hidden=true;nb.hidden=false;nb.textContent=k<DEV.length-1?t.suiv+' →':t.fin+' →';nb.focus({preventScroll:true})}
 function end(){const m=DEV.length*3;const s=t.share.replace('{s}',score).replace('{m}',m);
  opts.innerHTML='';msg.innerHTML=`<b>${t.fin} : ${score} / ${m} ${t.pts}.</b><br><br><a class="vv-share" href="https://wa.me/?text=${encodeURIComponent(s)}" target="_blank" rel="noopener">${t.partager}</a>`;
  nb.textContent=t.rejouer+' ↺';nb.hidden=false;hb.hidden=true;k=-1}
 hb.onclick=()=>{if(z<Z.length-2){z++;setZ()}};
 nb.onclick=()=>{if(k===-1){start();return}k++;if(k>=DEV.length)end();else round()};
 function burst(b){const r=b.getBoundingClientRect(),gr=g.getBoundingClientRect();g.style.position='relative';
  for(let i=0;i<14;i++){const s=D.createElementNS('http://www.w3.org/2000/svg','svg');s.setAttribute('viewBox','0 0 20 20');s.setAttribute('class','vv-burst');
   s.innerHTML=i%2?'<path d="M10 1l2 4 4-1-1 4 4 2-4 2 1 4-4-1-2 4-2-4-4 1 1-4-4-2 4-2-1-4 4 1z" fill="#C99A2E" stroke="#111418" stroke-width="1"/><circle cx="10" cy="10" r="2.5" fill="#fff" stroke="#111418"/>':'<path d="M11 1L4 11h5l-1 8 8-11h-5z" fill="#111418"/>';
   const a=Math.random()*Math.PI*2,dist=60+Math.random()*90;s.style.left=(r.left-gr.left+r.width/2)+'px';s.style.top=(r.top-gr.top+r.height/2)+'px';
   s.style.setProperty('--dx',Math.cos(a)*dist+'px');s.style.setProperty('--dy',Math.sin(a)*dist-40+'px');s.style.setProperty('--dr',(Math.random()*540-270)+'deg');g.appendChild(s);setTimeout(()=>s.remove(),950)}}
 start();
}
})();
"""


def main():
    data_t = {k: {kk: vv for kk, vv in v.items()} for k, v in T.items()}
    js = (JS.replace('__PHOTOS__', json.dumps(PHOTOS, ensure_ascii=False))
            .replace('__PAGES__', json.dumps(PAGES, ensure_ascii=False))
            .replace('__CARTES__', json.dumps(CARTES))
            .replace('__DEVINE__', json.dumps(DEVINE, ensure_ascii=False))
            .replace('__T__', json.dumps(data_t, ensure_ascii=False)))
    open('public/vivant.js', 'w', encoding='utf-8').write(js)
    open('public/vivant.css', 'w', encoding='utf-8').write(CSS)
    v = hashlib.sha1((js + CSS).encode()).hexdigest()[:8]
    snip = (f'<!--VIVANT--><link rel="preconnect" href="https://thumb.wikimedia.org" crossorigin>'
            f'<link rel="stylesheet" href="/vivant.css?v={v}"><script src="/vivant.js?v={v}" defer></script><!--/VIVANT-->')
    n = 0
    for f in glob.glob('public/**/*.html', recursive=True) + ['home_tpl.html']:
        s = open(f, encoding='utf-8').read()
        if '</head>' not in s:
            continue
        s2 = re.sub(r'<!--VIVANT-->.*?<!--/VIVANT-->', '', s, flags=re.S).replace('</head>', snip + '</head>', 1)
        if f in ('public/index.html', 'home_tpl.html', 'public/en/index.html'):
            lang = 'en' if '/en/' in f else 'fr'
            for tag, fn, anchor in (('TERRAIN', bloc_terrain, '<section class="blk" id="serie-r2"'),
                                    ('DEVINE', bloc_devine, '<section class="blk grid" id="semaine"')):
                bloc = fn(lang)
                if f'<!--{tag}-DEBUT-->' in s2:
                    s2 = re.sub(rf'<!--{tag}-DEBUT-->.*?<!--{tag}-FIN-->\n', lambda m: bloc, s2, flags=re.S)
                else:
                    assert anchor in s2, (f, anchor)
                    s2 = s2.replace(anchor, bloc + anchor, 1)
        if s2 != s:
            open(f, 'w', encoding='utf-8').write(s2)
            n += 1
    # planche de toutes les photos, avec leurs crédits
    cells = ''.join(f'<figure><img src="{e(p[0])}" alt="{e(p[4])}" loading="lazy" referrerpolicy="no-referrer"><figcaption><b>{k}</b> · <a href="{e(p[1])}">{e(p[4])}</a><br>{e(p[2])}, {e(p[3])}</figcaption></figure>' for k, p in PHOTOS.items())
    cells += ''.join(f'<figure><img src="{e(u)}" alt="" referrerpolicy="no-referrer"><figcaption><b>{k}</b></figcaption></figure>' for k, u in CANDIDATS.items())
    os.makedirs('public/credits-photos', exist_ok=True)
    open('public/credits-photos/index.html', 'w', encoding='utf-8').write(
        '<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">'
        '<title>Crédits photos · Core &amp; Nexus</title><link rel="icon" href="/logo.png"><style>'
        '@font-face{font-family:Fredoka;src:url(/fonts/Fredoka-500.ttf) format("truetype")}body{margin:0;background:#EEF1F3;color:#111418;font:500 15px/1.4 Fredoka,system-ui,sans-serif;padding:24px}'
        'h1{margin:0 0 6px}main{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin-top:18px}figure{margin:0;background:#fff;border:2px solid #111418;border-radius:14px;overflow:hidden}'
        'img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover}figcaption{padding:8px 10px;font-size:13px}a{color:inherit}</style></head><body>'
        '<h1>Crédits photos</h1><p>Toutes les photos du site viennent de Wikimedia Commons, sous licence libre. <a href="/">Retour au site</a></p><main>' + cells + '</main></body></html>')
    print(f'vivant : {n} fichiers mis à jour (version {v})')


if __name__ == '__main__':
    main()
