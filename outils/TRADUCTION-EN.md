# Version anglaise du site Core & Nexus : règles de traduction

Les pages anglaises sont des copies traduites des pages françaises, à la même adresse précédée de /en/ :
public/mecanique/index.html → public/en/mecanique/index.html.

## Ce qu'on traduit
- Tout le texte visible : titres, paragraphes, listes, boutons, légendes, textes des croquis SVG (balises <text>), notes.
- Les attributs lus par les gens ou les moteurs : <title>, meta description, og:title, og:description, og:image:alt, alt, title, aria-label, aria-roledescription.
- Les textes affichés par les scripts de la page (libellés, messages, données des mini-jeux, carrousels, etc.). Ne pas toucher à la logique du code.

## Ce qu'on garde tel quel
- Tout le balisage HTML, les classes, les identifiants, les styles, la structure : seul le texte change.
- Toutes les adresses (href, src, url(...)) exactement comme dans la page française : un script les adapte ensuite.
- La ligne entre <!--MENU--> et <!--/MENU-->.
- Les noms propres, les noms d'entreprises, de normes (ASME B31.3, IEC 61511…), de logiciels.
- Les titres des sources (articles, livres, normes) dans leur langue d'origine. Le nom du média peut être suivi de sa description traduite.
- Les images avec du texte en français (planches) : on ne les change pas, on traduit seulement leur texte alt.

## Citations
- Si la citation existe en anglais à l'origine (Turing, Wiener, Moore, Faraday…), on remet le texte anglais original exact, pas une retraduction.
- Si elle est d'origine française (ou autre), on la traduit fidèlement et on l'indique : « (translated from French) », « (translated from Ancient Greek) », etc. On ne présente jamais une traduction comme le texte authentique.

## Style
- Anglais technique soigné, vocabulaire exact de l'ingénierie et de l'Oil & Gas (relief valve / pressure safety valve, set pressure, MAWP, NPSH available/required, buckling, yield strength, pipe rack, skid, DCS, SIS, PLC, LOPA, HAZOP, flare, blowdown, FEED, FID, turnaround…). Pas de mot à mot.
- Même ton simple et pédagogique que le français. Phrases courtes.
- Nombres à l'anglaise : 2,4 → 2.4 ; 10 000 → 10,000 ; 1,5 m → 1.5 m. Unités inchangées (bar, barg, MPa, kN, °C).
- Dates à l'anglaise (17 November 2026).
- « Pôle » se traduit par « Division » (Division 01 · Mechanics and structures). Noms des pôles : 01 Mechanics and structures, 02 Energy and processes, 03 Electrical and automation, 04 Digital and AI, 05 Safety and HSE, 06 Management, strategy and watch, 07 Architecture. « Concepts clés » = « Key concepts ». « À la une » = « Featured ». « L'actu » = « News ». « Déjà parus » = « Past news ». « Le défi » = « The challenge ». « Rejoindre le groupe » = « Join the group ». « Le groupe WhatsApp » = « the WhatsApp group » (le groupe échange en français : on peut l'indiquer une fois sur l'accueil : « discussions are in French »).
- Noms des thèmes : Mechanics, Civil and structural engineering, Materials and corrosion, Processes, Thermodynamics, Energy and transition, Electricity, Instrumentation and automation, Computing, Digital tools for engineers, Artificial intelligence, Industrial cybersecurity, HSE and process safety, Project and team management, Strategy, Industry watch, Bioclimatic architecture and tropical comfort, From architect's drawings to construction drawings (BIM).

## Après la traduction
Lancer `python3 outils/en.py` (adapte les adresses, la langue, les liens hreflang) puis `python3 outils/menu.py`.
Pour une nouvelle page française (routine du samedi), créer aussi sa version anglaise avec ces règles.
