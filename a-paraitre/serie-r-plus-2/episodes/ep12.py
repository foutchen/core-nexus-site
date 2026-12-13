# -*- coding: utf-8 -*-
EP = dict(
num=12, slug='12-climatisation-et-ventilation', pole=2,
titre="Climatisation et ventilation du R+2",
question="Quelle puissance de climatiseur pour le séjour, quel air neuf, et pourquoi l'humidité compte autant que la chaleur à Pointe-Noire ?",
chapo="L'architecture a déjà fait le plus gros : orientation, ombres, ventilation traversante (épisode 2). On calcule maintenant ce qui reste : le bilan thermique du séjour du R+1, la puissance du climatiseur et les débits de ventilation des pièces humides.",
hero_svg='''<svg viewBox="0 0 480 360" role="img" aria-label="Un séjour vu en coupe avec les apports de chaleur : soleil sur la baie, murs chauds, occupants, éclairage, air extérieur humide, et un climatiseur qui retire la chaleur et l'eau"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk"/></marker></defs>
<rect x="110" y="80" width="280" height="200" class="ln" fill="#fff"/>
<rect x="60" y="76" width="50" height="8" class="fy"/>
<circle cx="50" cy="40" r="18" class="fy"/><path class="lc dash" d="M62 52L120 150" marker-end="url(#ah)"/>
<rect x="300" y="96" width="70" height="26" rx="6" class="bx"/><text x="335" y="114" class="sk sm" text-anchor="middle">split</text>
<path class="ln" d="M335 128V150" marker-end="url(#ah)"/>
<circle cx="200" cy="220" r="10" class="ln"/><path class="ln" d="M200 230V262M188 244H212"/><circle cx="240" cy="220" r="10" class="ln"/><path class="ln" d="M240 230V262M228 244H252"/>
<path class="lc" d="M20 200H105" marker-end="url(#ah)"/><text x="12" y="226" class="sk c sm">air chaud</text><text x="12" y="244" class="sk c sm">et humide</text>
<text x="150" y="300" class="sk sm">sensible : la température</text><text x="150" y="322" class="sk sm">latent : l'humidité à retirer</text>
<path class="ln thin" d="M400 140H450V300"/><text x="400" y="320" class="sk sm">condensats</text>
</svg>''',
sections=[
dict(id='principe', toc='Le principe', titre='Chaleur sensible et chaleur latente', html='''<div class="col def">
<p>Un climatiseur fait deux choses : il <b>refroidit</b> l'air (chaleur dite <b>sensible</b>, celle que lit le thermomètre) et il <b>sèche</b> l'air en condensant la vapeur d'eau (chaleur dite <b>latente</b>). À Pointe-Noire, où l'humidité relative moyenne tourne autour de 82 à 86 %, la part latente est grande : un appareil qui ne sèche pas laisse une sensation de moiteur même à 26 °C.</p>
<ol class="meth">
<li><b>Réduire les besoins d'abord</b><p>Ombre sur les vitrages, toiture protégée, appareils économes (épisode 2). Chaque watt évité n'est pas à climatiser.</p></li>
<li><b>Faire le bilan de la pièce</b><p>Additionner tout ce qui chauffe ou humidifie l'air de la pièce à l'heure la plus chaude.</p></li>
<li><b>Choisir l'appareil</b><p>Puissance commerciale juste au-dessus du besoin, avec une marge raisonnable.</p></li>
<li><b>Ventiler les pièces humides</b><p>Extraire la vapeur de la cuisine et des salles d'eau, et apporter l'air neuf.</p></li>
</ol>
</div>'''),
dict(id='hypotheses', toc='Les hypothèses', titre='Les hypothèses du bilan', html='''<div class="tbl"><table><tr><th>Donnée</th><th>Valeur</th><th>Origine</th></tr>
<tr><td>Air extérieur</td><td class="n">32 °C, 80 % HR</td><td>hypothèse ; maximum moyen de mars 31,3 °C (station de Pointe-Noire)</td></tr>
<tr><td>Consigne intérieure</td><td class="n">26 °C, 55 % HR</td><td>hypothèse d'usage courant</td></tr>
<tr><td>Séjour du R+1</td><td class="n">8,20 × 3,80 m, soit 31,2 m² entre axes</td><td>plans A03</td></tr>
<tr><td>Mur de façade (parpaing 20 enduit)</td><td class="n">U = 2,4 W/(m²·K), 17,0 m²</td><td>hypothèse</td></tr>
<tr><td>Baies (simple vitrage)</td><td class="n">U = 5,8 W/(m²·K), 6,0 m²</td><td>hypothèse</td></tr>
<tr><td>Soleil sur la baie</td><td class="n">120 W/m², facteur solaire 0,8, masque du balcon 0,4</td><td>hypothèses (méthode du facteur solaire avec masque, comme dans la réglementation des DOM)</td></tr>
<tr><td>Occupants</td><td class="n">5 personnes : 72 W sensible + 45 W latent chacune</td><td>valeurs ASHRAE, activité assise légère</td></tr>
<tr><td>Éclairage et appareils</td><td class="n">6 W/m² + 300 W</td><td>hypothèses</td></tr>
<tr><td>Air neuf</td><td class="n">90 m³/h</td><td>ordre de grandeur pour un F3 (voir la ventilation)</td></tr></table></div>'''),
dict(id='bilan', toc='Le bilan', titre='Le bilan thermique du séjour, pas à pas', html='''<div class="calc"><span>Exemple de calcul (écart de température 32 − 26 = 6 °C)</span><ol>
<li>Murs : 2,4 × 17,0 × 6 = <b>244 W</b>.</li>
<li>Vitrages, par conduction : 5,8 × 6,0 × 6 = <b>209 W</b>.</li>
<li>Soleil à travers les vitrages : 6,0 × 120 × 0,8 × 0,4 = <b>230 W</b>. Sans l'ombre du balcon (masque 1), ce serait 576 W.</li>
<li>Occupants : 5 × 72 = <b>360 W</b> sensibles et 5 × 45 = <b>225 W</b> latents.</li>
<li>Éclairage et appareils : 6 × 31,2 + 300 = <b>487 W</b>.</li>
<li>Air neuf, sensible : 1,2 × 1 005 × (90/3 600) × 6 = <b>181 W</b>.</li>
<li>Air neuf, latent : 1,2 × (90/3 600) × 2 450 000 × (0,0242 − 0,0116) = <b>926 W</b> (teneurs en eau lues sur le diagramme de l'air humide).</li>
<li>Total sensible 1 711 W + latent 1 151 W = <b>2 862 W</b> ; avec 10 % de marge : <b>3 149 W</b>.</li>
<li>Conversion : 3 149 × 3,412 = <b>10 743 Btu/h</b> → on choisit un split de <b>12 000 Btu/h</b> (3,5 kW froid).</li>
</ol></div>
<div class="img"><span>L'image à retenir</span><p>Dans le séjour, 40 % de la charge est de l'humidité, dont la plus grande part vient de l'air extérieur. L'ombre du balcon, elle, divise par 2,5 le soleil qui entre par les baies.</p></div>
<div class="note"><b>Ratio de contrôle :</b> 3 149 W pour 31,2 m², soit environ 100 W/m². Les « règles du pouce » au mètre carré servent à vérifier un ordre de grandeur, jamais à dimensionner.</div>'''),
dict(id='ventilation', toc='La ventilation', titre='La ventilation des logements', html='''<div class="col"><p>Même climatisé, un logement doit renouveler son air et évacuer la vapeur des pièces humides. Les références diffèrent selon le pays ; elles donnent ici des ordres de grandeur concordants.</p></div>
<div class="duo"><div><h3><span class="tg">France</span> arrêté du 24 mars 1982</h3>
<ul class="lst"><li>Pour un logement de 3 pièces principales (notre F3 : séjour et deux chambres), débits extraits : cuisine 105 m³/h, salle de bains 30, autre salle d'eau 15, WC 15 m³/h.</li>
<li>Débit total minimal : 75 m³/h.</li></ul></div>
<div><h3><span class="tg">États-Unis</span> ASHRAE 62.2</h3>
<ul class="lst"><li>Q = 0,03 A + 7,5 (N<sub>ch</sub> + 1) en cfm, soit environ 0,15 A + 3,5 (N<sub>ch</sub> + 1) en L/s, A en m² et N<sub>ch</sub> le nombre de chambres.</li>
<li>Notre F3 : 0,15 × 98 + 3,5 × 3 = 25,2 L/s ≈ <b>91 m³/h</b>.</li></ul></div></div>
<div class="col"><ul class="lst">
<li><b>Pour notre R+2</b> : un extracteur dans chaque pièce humide (ou une ventilation mécanique simple flux), des entrées d'air dans le séjour et les chambres, et la ventilation naturelle traversante quand la climatisation est arrêtée.</li>
<li><b>Au Congo et au Cameroun</b>, nous n'avons pas trouvé de texte national sur les débits de ventilation des logements : ces références étrangères servent de guide.</li>
</ul></div>'''),
dict(id='installation', toc="L'installation", titre="L'installation et la coordination", html='''<div class="col"><ul class="lst">
<li><b>Unités extérieures</b> à l'ombre, ventilées, accessibles pour l'entretien (balcon ou façade nord), jamais enfermées dans un local sans air.</li>
<li><b>Évacuation des condensats</b> : un split de séjour produit de l'eau en continu dans un climat aussi humide. Elle rejoint une chute d'eaux usées par un siphon, jamais une façade.</li>
<li><b>Liaisons frigorifiques</b> : traversées de murs prévues, fourreaux, pas de traversée de poutre sans accord de l'ingénieur (épisode 10).</li>
<li><b>Électricité</b> : un circuit dédié par climatiseur (épisode 13).</li>
</ul></div>'''),
dict(id='ecarts', toc='Les outils', titre='Méthodes et logiciels selon les pays', html='''<div class="tbl"><table><tr><th></th><th>Congo et Cameroun</th><th>France</th><th>États-Unis</th></tr>
<tr><td>Méthode de bilan</td><td>méthodes ASHRAE ou françaises, selon le bureau d'études</td><td>méthodes normalisées des bureaux d'études</td><td>ACCA Manual J (logements), ASHRAE</td></tr>
<tr><td>Ventilation</td><td>pas de texte trouvé</td><td>arrêté du 24 mars 1982</td><td>ASHRAE 62.2</td></tr>
<tr><td>Logiciels</td><td colspan="3">HAP (Carrier), TRACE 3D Plus (Trane), logiciels approuvés par l'ACCA, CYPEHVAC et CYPETHERM (CYPE), Revit pour la maquette et la détection des conflits</td></tr></table></div>
<div class="col"><p><b>Livrables</b> : note de bilan thermique par pièce, plans d'implantation des unités et des réseaux, schéma de ventilation, liste des réservations remise à l'ingénieur structure.</p></div>'''),
dict(id='retenir', toc='À retenir', titre='À retenir', html='''<ol class="steps">
<li><b>1</b><h3>Sensible et latent</h3><p>À Pointe-Noire, l'humidité pèse 40 % de la charge du séjour.</p></li>
<li><b>2</b><h3>Le bilan, pas le ratio</h3><p>2 862 W calculés, 3 149 W avec marge : un split de 12 000 Btu/h.</p></li>
<li><b>3</b><h3>De l'air neuf</h3><p>Extraction dans les pièces humides, environ 90 m³/h pour le logement, et ventilation naturelle quand on peut.</p></li>
</ol>
<div class="note"><b>Document pédagogique.</b> Les conditions de base (32 °C, 80 %) et les coefficients U sont des hypothèses. Un projet réel s'appuie sur des données climatiques de dimensionnement et sur un bureau d'études thermiques.</div>'''),
],
sources=[
("Tutiempo, climat de Pointe-Noire, station OMS 644000", "https://en.tutiempo.net/climate/ws-644000.html"),
("Climate to Travel, climat de Pointe-Noire (températures, humidité relative)", "https://www.climatestotravel.com/climate/congo/pointe-noire"),
("Autodesk, aide Revit : gains des occupants selon l'ASHRAE Fundamentals", "https://help.autodesk.com/cloudhelp/2014/ENU/Revit/files/GUID-7668C78B-7B33-4D60-B838-57D2656D8AD5.htm"),
("Ministère de la Transition écologique, RTAA DOM 2016 : protection solaire (facteur solaire et masques)", "https://rt-re-batiment.developpement-durable.gouv.fr/IMG/pdf/rtaa2016_protection_solaire_v2.0.pdf"),
("U.S. Energy Information Administration, 1 kWh = 3 412 Btu", "https://www.eia.gov/tools/glossary/index.php?id=kilowatthour"),
("Arrêté du 24 mars 1982 relatif à l'aération des logements (France)", "https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000862344"),
("ACCA, ASHRAE 62.2-2016 : débit de ventilation des logements", "https://hvac-blog.acca.org/2016-update-ashrae-62-2/"),
("Carrier HAP ; Trane TRACE 3D Plus ; ACCA approved software ; CYPE MEP", "https://www.acca.org/approved-software"),
],
liens=[("Épisode 2 : soleil, vent et orientation", "/serie-r-plus-2/02-soleil-vent-et-orientation/"), ("Concept clé : la ventilation naturelle", "/concepts/ventilation-naturelle/"), ("Le pôle Énergie et procédés", "/poles/energie-et-procedes/")],
fichiers=[],
post=dict(citation="Développer cette puissance, l'approprier à notre usage, tel est l'objet des machines à feu.", original="", auteur="Sadi Carnot", qualite="ingénieur et physicien français, fondateur de la thermodynamique",
          source="Réflexions sur la puissance motrice du feu et sur les machines propres à développer cette puissance, 1824", url_source="https://inters.org/files/carnot1872_french.pdf", traduit=False, langue="français",
          texte="❄️ *Série · Concevoir un R+2 à Pointe-Noire* (épisode 12 sur 13)\n\nQuelle puissance de clim pour un séjour de 31 m² à Pointe-Noire ?\n\n✅ bilan pas à pas : 2 862 W, dont 40 % d'humidité\n✅ l'ombre du balcon divise par 2,5 le soleil qui entre\n✅ un split de 12 000 Btu/h, pas plus\n✅ ventilation des pièces humides : environ 90 m³/h\n\n👉 https://core-nexus-tkzi.onrender.com/serie-r-plus-2/12-climatisation-et-ventilation/"),
)
