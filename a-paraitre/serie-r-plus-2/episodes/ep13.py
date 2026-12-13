# -*- coding: utf-8 -*-
EP = dict(
num=13, slug='13-electricite-du-batiment', pole=3,
titre="L'électricité du R+2 : bilan, câbles, protections",
question="Quelle puissance demander, quel câble pour le branchement, combien de circuits et quelles protections dans un logement climatisé ?",
chapo="Dernier épisode de la série. On fait le bilan de puissance d'un logement, on choisit le câble d'alimentation en vérifiant la chute de tension, on répartit les circuits et les protections, puis on coordonne avec la structure.",
hero_svg='''<svg viewBox="0 0 480 360" role="img" aria-label="Un tableau électrique avec un disjoncteur général, deux interrupteurs différentiels et des circuits vers l'éclairage, les prises et les climatiseurs, relié à une prise de terre en fond de fouille"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<rect x="150" y="50" width="180" height="200" rx="10" class="ln" fill="#fff"/>
<rect x="215" y="70" width="50" height="34" class="bx"/><text x="240" y="92" class="sk sm" text-anchor="middle">40 A</text>
<rect x="170" y="125" width="60" height="30" class="fy"/><rect x="250" y="125" width="60" height="30" class="fy"/>
<text x="200" y="145" class="sk sm" text-anchor="middle">30 mA</text><text x="280" y="145" class="sk sm" text-anchor="middle">30 mA</text>
<path class="ln" d="M175 170V230M190 170V230M205 170V230M220 170V230M260 170V230M275 170V230M290 170V230M305 170V230"/>
<path class="lc" d="M330 190H420" marker-end="url(#ah)"/><text x="345" y="180" class="sk c sm">éclairage, prises</text>
<path class="lc" d="M330 225H420" marker-end="url(#ah)"/><text x="345" y="248" class="sk c sm">climatiseurs</text>
<path class="lc thick" d="M240 10V48" marker-end="url(#ah)"/><text x="252" y="30" class="sk c">230 V</text>
<path class="ln" d="M150 230H100V320H380"/><text x="200" y="345" class="sk sm">boucle de terre en fond de fouille</text>
</svg>''',
sections=[
dict(id='bilan', toc='Le bilan de puissance', titre='Étape 1 : le bilan de puissance d’un logement', html='''<div class="col"><p>On liste les usages, leur puissance, puis on applique un <b>coefficient de simultanéité</b> k<sub>s</sub> : tous les appareils ne fonctionnent pas en même temps. Les coefficients ci-dessous sont des hypothèses de l'exemple.</p></div>
<div class="tbl"><table><tr><th>Usage (un logement)</th><th>Puissance installée (W)</th><th>k<sub>s</sub></th><th>Puissance appelée (W)</th></tr>
<tr><td>Éclairage LED, 12 points</td><td class="n">144</td><td class="n">1</td><td class="n">144</td></tr>
<tr><td>Prises de courant, 3 circuits</td><td class="n">4 500</td><td class="n">0,2</td><td class="n">900</td></tr>
<tr><td>Climatiseur du séjour, 12 000 Btu/h</td><td class="n">1 100</td><td class="n">1</td><td class="n">1 100</td></tr>
<tr><td>Climatiseurs des chambres, 2 × 9 000 Btu/h</td><td class="n">1 700</td><td class="n">1</td><td class="n">1 700</td></tr>
<tr><td>Chauffe-eau électrique 100 L</td><td class="n">1 500</td><td class="n">1</td><td class="n">1 500</td></tr>
<tr><td>Réfrigérateur</td><td class="n">200</td><td class="n">1</td><td class="n">200</td></tr>
<tr><td>Lave-linge</td><td class="n">2 200</td><td class="n">0,5</td><td class="n">1 100</td></tr>
<tr><td>Four ou plaque d'appoint</td><td class="n">2 000</td><td class="n">0,5</td><td class="n">1 000</td></tr>
<tr><td><b>Total</b></td><td class="n"><b>13 344</b></td><td></td><td class="n"><b>7 644</b></td></tr></table></div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>Courant d'emploi en monophasé 230 V, facteur de puissance 0,9 : I<sub>b</sub> = 7 644 / (230 × 0,9) = <b>36,9 A</b>.</li>
<li>Protection de tête du logement : calibre normalisé juste au-dessus, <b>40 A</b>.</li>
<li>Les climatiseurs pèsent 37 % de la puissance appelée : c'est le premier poste à soigner (ombre, isolation, appareils efficaces).</li>
</ol></div>'''),
dict(id='cable', toc='Le câble et la chute de tension', titre="Étape 2 : le câble d'alimentation et la chute de tension", html='''<div class="col"><p>Un câble trop fin chauffe et fait chuter la tension au bout de la ligne : les moteurs des climatiseurs démarrent mal et chauffent. On vérifie la chute de tension avec la formule du guide Schneider Electric pour le monophasé.</p></div>
<div class="eq">ΔU = 2 I<sub>b</sub> (R cos φ + X sin φ) L ; R = ρ / S avec ρ = 0,0237 Ω·mm²/m (cuivre), X = 0,08 mΩ/m</div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>Du compteur au tableau du logement du R+2 : L = 25 m, câble cuivre de 10 mm².</li>
<li>ΔU = 2 × 36,9 × (0,0237/10 × 0,9 + 0,00008 × 0,436) × 25 = <b>4,0 V</b>, soit 4,0/230 = <b>1,7 %</b>.</li>
<li>Circuit du climatiseur du séjour : 2,5 mm², 18 m, 5,3 A : ΔU = <b>0,7 %</b>. Cumul 2,4 %.</li>
<li>Limites recommandées pour une installation alimentée par le réseau public basse tension (CEI 60364-5-52) : <b>3 %</b> pour l'éclairage, <b>5 %</b> pour les autres usages <span class="ok">OK</span>.</li>
<li>La section se vérifie aussi à l'échauffement, selon le mode de pose et la température ambiante (tableaux de la norme) : à faire dans la note de calcul.</li>
</ol></div>'''),
dict(id='circuits', toc='Les circuits', titre='Étape 3 : les circuits et les protections', html='''<div class="col"><p>Faute de texte congolais trouvé sur les installations intérieures, on suit la NF C 15-100 (version applicable depuis 2024), dérivée de la norme internationale CEI 60364.</p></div>
<div class="tbl"><table><tr><th>Circuit</th><th>Section</th><th>Protection</th><th>Règle</th></tr>
<tr><td>Éclairage (2 circuits pour 12 points)</td><td class="n">1,5 mm²</td><td class="n">10 ou 16 A</td><td>8 points au plus par circuit</td></tr>
<tr><td>Prises (3 circuits)</td><td class="n">1,5 ou 2,5 mm²</td><td class="n">16 ou 20 A</td><td>8 prises au plus en 1,5 mm², 12 en 2,5 mm²</td></tr>
<tr><td>Lave-linge, chauffe-eau, four</td><td class="n">2,5 mm²</td><td class="n">20 A</td><td>un circuit dédié chacun</td></tr>
<tr><td>Plaque de cuisson (si installée)</td><td class="n">6 mm²</td><td class="n">32 A</td><td>circuit dédié</td></tr>
<tr><td>Climatiseurs (3)</td><td class="n">2,5 mm²</td><td class="n">20 A</td><td>un circuit dédié par appareil, interrupteur différentiel de type F</td></tr></table></div>
<div class="col"><ul class="lst">
<li><b>Nombre de prises minimal</b> : séjour de plus de 28 m² : 7 ; chaque chambre : 3 ; cuisine de plus de 4 m² : 6.</li>
<li><b>Interrupteurs différentiels 30 mA</b> : au moins deux, dont un de type A, et 8 circuits au plus par différentiel. Avec 11 circuits, il en faut au moins deux.</li>
<li><b>Éclairement</b> conseillé (guide wallon de l'éclairage des logements) : séjour 100 à 250 lux (300 à 400 sur la table), cuisine 150 à 300 lux (400 à 500 sur le plan de travail), chambres 100 à 250, salle de bains 200 à 300.</li>
</ul></div>'''),
dict(id='terre', toc='La terre', titre='Étape 4 : la prise de terre', html='''<div class="col"><p>Le différentiel coupe le courant si une fuite passe par la terre. Pour qu'il protège les personnes, la résistance de la prise de terre doit rester sous R<sub>A</sub> ≤ 50 V / I<sub>Δn</sub>.</p></div>
<div class="calc"><span>Exemple de calcul</span><ol>
<li>Avec des différentiels de 30 mA : R<sub>A</sub> ≤ 50 / 0,030 = <b>1 667 Ω</b>. C'est un maximum théorique : une bonne prise de terre donne beaucoup moins, et une valeur basse protège mieux si un différentiel plus gros est ajouté un jour.</li>
<li>La solution la plus durable est une <b>boucle de terre en fond de fouille</b>, posée sous les longrines et les semelles avant le bétonnage (épisode 9) : c'est un point de coordination à prévoir avant le premier coup de pioche.</li>
</ol></div>'''),
dict(id='immeuble', toc="L'immeuble", titre="À l'échelle de l'immeuble", html='''<div class="col"><ul class="lst">
<li><b>Trois logements et des services communs</b> : éclairage de l'escalier (détecteurs ou minuterie), surpresseur (épisode 11), éclairage extérieur, avec un compteur pour les parties communes.</li>
<li><b>Les compteurs</b> dans le hall du RDC (épisode 3), une gaine verticale dans la cage d'escalier pour les colonnes vers chaque étage.</li>
<li><b>Les coupures du réseau</b> : si le propriétaire veut un groupe électrogène ou des onduleurs, il faut un inverseur de source et une place ventilée pour le groupe, à prévoir dès le plan de masse.</li>
<li><b>Les conduits</b> passent dans les cloisons, les doublages et la dalle de compression, jamais en travers d'une poutre sans accord de l'ingénieur ; une dalle de compression de 4 cm ne laisse passer que de petits conduits, en une seule couche.</li>
<li><b>Tension au Congo</b> : 230 V, 50 Hz d'après les tableaux internationaux (source non officielle) ; les conditions de raccordement et d'abonnement se demandent au distributeur.</li>
</ul></div>'''),
dict(id='ecarts', toc='Les trois zones', titre='Ce qui change selon le pays', html='''<div class="tbl"><table><tr><th></th><th>Congo et Cameroun</th><th>France</th><th>États-Unis</th></tr>
<tr><td>Référence</td><td>pas de texte national trouvé ici ; NF C 15-100 ou CEI 60364 prises comme référence</td><td>NF C 15-100</td><td>National Electrical Code (NFPA 70)</td></tr>
<tr><td>Tension</td><td>230 V, 50 Hz</td><td>230 V, 50 Hz</td><td>120/240 V, 60 Hz</td></tr>
<tr><td>Chute de tension</td><td colspan="2">3 % éclairage, 5 % autres usages (réseau public)</td><td>recommandation : 3 % sur un circuit terminal, 5 % au total</td></tr>
<tr><td>Calcul de la charge d'éclairage</td><td colspan="2">par points et par circuits</td><td>forfait de 3 VA/ft² (NEC 2023, 220.41) ; 2 VA/ft² dans le NEC 2026 (120.41)</td></tr>
<tr><td>Protection des personnes</td><td colspan="2">différentiels 30 mA</td><td>prises protégées par GFCI dans les pièces listées (210.8(A))</td></tr></table></div>
<div class="col"><p><b>Livrables</b> : bilan de puissance, note de calcul des sections et protections, schéma unifilaire du tableau, plans d'implantation par niveau, étude d'éclairage, carnet des réservations. <b>Logiciels</b> : Caneco BT (ETAP), elec calc (Trace Software), CYPELEC ; DIALux evo et ReluxDesktop, gratuits, pour l'éclairage ; Revit pour la maquette.</p></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Le bilan</h3><p>13,3 kW installés, 7,6 kW appelés : 36,9 A, protection de 40 A par logement.</p></li>
<li><b>2</b><h3>Le câble</h3><p>10 mm² sur 25 m : 1,7 % de chute de tension, sous les 5 % recommandés.</p></li>
<li><b>3</b><h3>La sécurité</h3><p>Circuits dédiés, deux différentiels 30 mA au moins, terre en fond de fouille prévue avec la structure.</p></li>
</ol>
<div class="note"><b>Document pédagogique.</b> Les puissances et coefficients de simultanéité sont des hypothèses. Un projet réel est conçu par un bureau d'études électricité et l'installation est réalisée et vérifiée par des professionnels qualifiés.</div>
<div class="col"><p><b>Fin de la série.</b> Treize épisodes pour suivre un même bâtiment de la parcelle aux câbles. Retrouvez-les tous sur le <a href="/serie-r-plus-2/">sommaire de la série</a>.</p></div>'''),
],
sources=[
("Schneider Electric, Electrical Installation Guide : calcul de la chute de tension", "https://www.electrical-installation.org/enwiki/Calculation_of_voltage_drop_in_steady_load_conditions"),
("Schneider Electric, Electrical Installation Guide : limites de chute de tension (CEI 60364-5-52, tableau G.52.1)", "https://www.electrical-installation.org/enwiki/Maximum_voltage_drop_limit"),
("Schneider Electric, Electrical Installation Guide : coefficients de simultanéité", "https://www.electrical-installation.org/enwiki/Diversity_factor"),
("Legrand, guide de la norme NF C 15-100", "https://assets.legrand.com/editorial/legrandfr/outils/documentations-et-guides/legrand-guide-norme-nf-c-15-100.pdf"),
("Legrand, nombre de prises par disjoncteur", "https://www.legrand.fr/questions-frequentes/combien-de-prises-de-courant-par-disjoncteur"),
("Domomat, norme NF C 15-100 (version 2024)", "https://www.domomat.com/norme-nfc-15-100"),
("Éduscol STI, résistance de la prise de terre selon la NF C 15-100", "https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/9930/9930-resistance-de-terre-nfc-15100-2018-05-13.pdf"),
("Service public de Wallonie, l'éclairage efficace dans le logement (2017)", "https://energie.wallonie.be/servlet/Repository/eclairageeffilogement-2017.pdf?ID=47643"),
("EEPower, chute de tension selon le NEC", "https://eepower.com/technical-articles/national-electrical-code-basics-computing-voltage-drop-in-branch-circuits-and-feeders-part-1/"),
("EC&M, changements du calcul des logements dans le NEC 2026", "https://www.ecmweb.com/national-electrical-code/article/55371139/changes-to-dwelling-unit-calculations-in-the-2026-nec"),
("Mike Holt, NEC 2023 article 210.8(A)", "https://www.mikeholt.com/files/PDF/23UNEC1_210.8.pdf"),
("WorldStandards, tension et prises au Congo (source non officielle)", "https://www.worldstandards.eu/?p=10682"),
("ETAP Caneco BT ; Trace Software elec calc ; DIALux ; Relux", "https://dialux.com/en-GB/frequently-asked-questions"),
],
liens=[("Épisode 12 : climatisation et ventilation", "/serie-r-plus-2/12-climatisation-et-ventilation/"), ("Sommaire de la série", "/serie-r-plus-2/"), ("Le pôle Électricité et automatisme", "/poles/electricite-et-automatisme/")],
fichiers=[],
post=dict(citation="Rien n'est trop merveilleux pour être vrai, si cela est conforme aux lois de la nature.", original="Nothing is too wonderful to be true, if it be consistent with the laws of nature.", auteur="Michael Faraday", qualite="physicien et chimiste, pionnier de l'électromagnétisme",
          source="Journal de laboratoire, entrée n° 10 040 (19 mars 1849) ; publié dans The Life and Letters of Faraday, vol. II, 1870, p. 248", url_source="https://en.wikiquote.org/wiki/Michael_Faraday", traduit=True, langue="anglais",
          texte="⚡ *Série · Concevoir un R+2 à Pointe-Noire* (épisode 13 sur 13, le dernier)\n\nUn logement climatisé : quelle puissance, quel câble, combien de circuits ?\n\n✅ bilan : 13,3 kW installés, 7,6 kW appelés, protection 40 A\n✅ câble 10 mm² sur 25 m : 1,7 % de chute de tension\n✅ circuits dédiés pour les clims, 2 différentiels 30 mA, terre en fond de fouille\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/13-electricite-du-batiment/"),
)
