#!/usr/bin/env python3
"""Article « Quelles normes pour une structure en mer ? » : génère /genie-civil/normes-offshore/ (FR).
Réponse à une question du groupe. L'exemple est le template de /genie-civil/template-offshore/ (style et images repris de cette page).
Règle : aucun client ni nom de plateforme. Ce que l'étude suit vraiment (API RP 2A-WSD, AISC ASD) porte suivi=1 ; le reste est « à confirmer ».
Ensuite, lancer dans l'ordre : outils/en.py, outils/menu.py, outils/vivant.py. Peut être relancé sans risque."""
import json, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
BASE, U, IM = 'https://core-nexus-tkzi.onrender.com', '/genie-civil/normes-offshore/', '/genie-civil/template-offshore/img/'
CSS = re.search(r'<style>(.*?)</style>', open('public/genie-civil/template-offshore/index.html', encoding='utf-8').read(), re.S).group(1) + """
/* normes */
.rep{font-size:clamp(20px,2.1vw,26px);line-height:1.42;font-weight:500;max-width:36em}.rep b{font-weight:600;background:linear-gradient(transparent 60%,#F0D68C 60%)}
.fa{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}@media(max-width:820px){.fa{grid-template-columns:minmax(0,1fr)}}.fa>div{background:#fff;border:2px solid var(--ink);border-radius:20px;padding:20px 22px}.fa h3{font-size:28px;margin-bottom:4px}.fa .ou{font-weight:500;color:var(--mus);margin-bottom:10px}.fa p{margin:0 0 8px;color:var(--sec)}.fa p:last-child{margin:0;color:var(--ink);font-weight:500}
.qui{list-style:none;counter-reset:q;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px}@media(max-width:980px){.qui{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:560px){.qui{grid-template-columns:minmax(0,1fr)}}.qui li{counter-increment:q;border-top:4px solid var(--gold);padding-top:14px}.qui h3{font-size:22px;margin-bottom:8px}.qui h3::before{content:counter(q) ". "}.qui p{margin:0;color:var(--sec);font-size:16.5px;line-height:1.48}
.zone{margin-top:34px}.zone h3{font-size:23px;margin-bottom:12px}#zt{font-size:18px;min-height:6.4em;margin:14px 0 0;max-width:50em}@media(max-width:820px){#zt{min-height:11em}}
.fil{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 26px}.grp{font-size:27px;margin:44px 0 16px;color:#F0CE7E}.grp:first-of-type{margin-top:0}
.ph10{list-style:none;margin:0;padding:0;display:grid;gap:18px}.ph10>li{display:grid;grid-template-columns:230px minmax(0,1fr);background:#fff;color:var(--ink);border-radius:20px;overflow:hidden;transition:opacity .25s}.ph10>li.off{opacity:.3}.ph10 img{width:100%;height:100%;object-fit:cover}.ph10 .c{padding:20px 24px}.ph10 h4{font-weight:600;font-size:24px;line-height:1.15;margin:0 0 6px;display:flex;gap:10px;align-items:center}.ph10 h4 i{font-style:normal;flex:none;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--gold);font-size:17px}.ph10 .c>p{color:var(--sec);margin:0 0 10px}
.nm{list-style:none;margin:0 0 10px;padding:0;display:grid;gap:0}.nm li{display:grid;grid-template-columns:225px minmax(0,1fr);gap:4px 16px;padding:8px 0;border-top:1px solid var(--line);line-height:1.4}.nm b{font-weight:600}.nm li.s b::after{content:"suivie par l'étude";display:table;background:var(--gold);font-size:13px;padding:1px 9px;border-radius:99px;margin-top:3px}.ph10 .pr{margin:0!important;color:var(--ink)!important;background:var(--gt);border-radius:12px;padding:9px 14px;font-size:16px}.ph10 .pr b{font-weight:600}
@media(max-width:760px){.ph10>li{grid-template-columns:minmax(0,1fr)}.ph10 img{aspect-ratio:16/9;height:auto}.nm li{grid-template-columns:minmax(0,1fr)}.ph10 .c{padding:16px 18px 18px}}
.deux{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px;margin-top:8px}@media(max-width:820px){.deux{grid-template-columns:minmax(0,1fr)}}.deux div{border-top:4px solid var(--ink);padding-top:14px}.deux b{display:block;font-size:clamp(40px,5vw,64px);font-weight:600;line-height:1}.deux span{display:block;color:var(--sec);margin-top:8px;max-width:26em}.hero.t .ph img{object-position:50% 72%}
.cp.ex{background:var(--gt)}"""

# phase : (groupe, titre, image, ce qui se passe, [(norme, rôle, familles, suivi)], preuve)
PH = [
 ("Concevoir", "Fixer les données de départ", "t-releve", "On relève la plateforme au scanner et on fixe la houle, le courant et la durée de vie. Tout ce qui suit dépend de ces chiffres.",
  [("Cahier des charges du client", "Il fixe la liste des normes, leur édition et l'ordre de priorité entre elles.", "", 0), ("DNV-RP-C205", "Comment décrire la houle et le courant, et en tirer des efforts. Pour la houle, l'API a aussi son guide, le RP 2MET.", "DNV API", 0)], "la note des bases de calcul, signée par le client avant le premier calcul."),
 ("Concevoir", "Calculer le cadre", "t-ensemble", "On vérifie que chaque tube et chaque nœud tient sous la houle de calcul.",
  [("API RP 2A-WSD", "Le guide des plateformes fixes, en contraintes admissibles. C'est la colonne vertébrale du calcul.", "API", 1), ("AISC ASD", "Les règles américaines de la charpente en acier, pour les pièces que l'API ne traite pas.", "US", 1), ("DNV-RP-C203", "La fatigue : combien de vagues une soudure supporte, à l'air ou dans l'eau de mer.", "DNV", 0), ("API RP 2SIM", "La plateforme reçoit des efforts nouveaux. Ce guide sert à évaluer une structure déjà en service.", "API", 0)], "la note de calcul, relue par un tiers si le client ou l'organisme le demande."),
 ("Concevoir", "Calculer les clamps et les goujons", "t-clamp", "Le collier ne tient que si le goujon reste tendu. Un M24 est serré ici à 190 N·m, valeur provisoire.",
  [("AISC ASD", "Contraintes admissibles dans les tôles et dans les goujons.", "US", 1), ("ISO 898-1", "Les classes de résistance des vis et goujons en acier.", "ISO", 0), ("DNV-RP-B401", "Attention à l'acier trop dur : sous protection cathodique, l'hydrogène peut le fragiliser.", "DNV", 0)], "la note de calcul des clamps et la procédure de serrage."),
 ("Fabriquer", "Acheter l'acier", "t-piece", "Un tube sans papiers ne vaut rien en mer. On doit pouvoir remonter de la pièce à la coulée.",
  [("EN 10225", "Les aciers soudables pour structures fixes en mer. Les nuances API ou ASTM sont l'autre voie possible.", "ISO", 0), ("EN 10204", "Le type de certificat. 3.1 : signé par le fabricant. 3.2 : contresigné par un contrôleur indépendant.", "ISO", 0)], "les certificats matière, avec le numéro de coulée reporté sur chaque pièce."),
 ("Fabriquer", "Découper et souder", "t-plasma", "Chaque tube est taillé en gueule de loup, puis soudé selon un mode opératoire déjà essayé.",
  [("AWS D1.1", "Le code américain du soudage des structures en acier, tubes compris. Il qualifie les procédés et les soudeurs.", "US", 0), ("NORSOK M-101", "Son équivalent dans un projet norvégien : la fabrication des structures en acier.", "NORSOK", 0)], "les modes opératoires qualifiés et les qualifications des soudeurs."),
 ("Fabriquer", "Contrôler les soudures", "t-cnd", "L'œil d'abord, puis la magnétoscopie pour la surface et les ultrasons pour l'intérieur.",
  [("AWS D1.1", "Les critères d'acceptation : quel défaut passe, quel défaut se répare.", "US", 0), ("API RP 2X", "La magnétoscopie et les ultrasons en fabrication offshore, et la qualification des contrôleurs. L'API précise que ce n'est pas un code.", "API", 0)], "les rapports de contrôle, soudure par soudure."),
 ("Fabriquer", "Peindre et protéger", "t-peinture", "La peinture isole l'acier. Les anodes prennent le relais là où elle s'abîme.",
  [("NORSOK M-501", "Préparation de surface et peinture en mer. Il existe un système dédié aux zones immergées.", "NORSOK", 0), ("ISO 12944-9", "Les systèmes de peinture pour l'offshore et leurs essais en laboratoire.", "ISO", 0), ("DNV-RP-B401", "Le calcul des anodes pour les structures installées en mer de façon permanente.", "DNV", 0)], "les relevés de rugosité et d'épaisseur, et la note de calcul des anodes."),
 ("Installer", "Transporter et lever", "t-levage", "Six tonnes au bout d'une grue, dans la houle. La traversée de la surface est le moment délicat.",
  [("DNV-ST-N001", "Les opérations marines : chargement, transport, levage. Souvent la base du contrôle demandé par l'assureur.", "DNV", 0), ("API RP 2MOP", "Le guide de l'API pour les mêmes opérations.", "API", 0), ("ASME BTH-1 et B30.20", "Les accessoires sous le crochet, comme un palonnier. C'est ici que l'ASME entre en scène.", "ASME", 0)], "la note de levage et, si la police l'exige, le certificat du contrôleur de l'assureur."),
 ("Installer", "Poser avec les plongeurs", "t-plongeurs", "À 36 m, les plongeurs ferment les clamps, puis serrent au couple calculé.",
  [("IMCA D 014", "Le code de bonne pratique de la plongée en mer. Il n'a pas force de loi, mais des clients l'imposent.", "IMCA", 0), ("AWS D3.6M", "Le soudage sous l'eau. Pas utile ici : tout est boulonné. C'est un des intérêts du clamp.", "US", 0)], "la procédure de plongée et le relevé des couples, goujon par goujon."),
 ("Mettre en service", "Recevoir l'ouvrage", "t-affiche", "Un cadre n'a pas de bouton de démarrage. Sa mise en service, c'est la preuve qu'il est posé comme il a été calculé.",
  [("API RP 2SIM", "L'inspection des structures au-dessus et au-dessous de l'eau. La première visite sert de référence pour toutes les autres.", "API", 0), ("DNV-RP-B401", "On mesure le potentiel de l'acier pour vérifier que les anodes protègent vraiment.", "DNV", 0), ("Cahier des charges du client", "Il dit qui signe, et quels documents sont remis avant la première utilisation.", "", 0)], "le dossier final : plans conformes à l'exécution, certificats, rapports, vidéo d'inspection."),
]
def phases():
    o, g = '', None
    for i, (gr, t, im, tx, ns, pr) in enumerate(PH, 1):
        if gr != g: o += ('</ol>' if g else '') + f'<h3 class="grp">{gr}</h3><ol class="ph10">'; g = gr
        fam = ' '.join(sorted({f for n in ns for f in n[2].split()}))
        li = ''.join(f'<li{" class=s" if s else ""}><b>{n}</b><span>{r}</span></li>' for n, r, f, s in ns)
        o += f'<li data-f="{fam}"><img src="{IM}{im}.webp" alt="" loading="lazy" decoding="async"><div class="c"><h4><i>{i}</i>{t}</h4><p>{tx}</p><ul class="nm">{li}</ul><p class="pr"><b>La preuve à fournir :</b> {pr}</p></div></li>'
    return o + '</ol>'
ZONES = [("Golfe de Guinée", "<b>API RP 2A-WSD en premier, avec AISC et AWS D1.1.</b> Les textes de la Guinée équatoriale et du Nigeria citent l'API RP 2A. Au Congo, le code des hydrocarbures de 2016 parle des « règles de l'art » de l'industrie internationale, sans nommer de norme dans les articles que nous avons lus : c'est donc le contrat qui tranche."),
 ("États-Unis", "<b>API RP 2A-WSD, AISC 360 et AWS D1.1, par la loi.</b> Le règlement fédéral 30 CFR 250.901 les cite, avec d'autres guides API et l'AWS D3.6M pour le soudage sous l'eau. Une autre norme reste possible, avec l'accord de l'administration."),
 ("Norvège", "<b>NORSOK N-001, N-003 et N-004 pour les structures.</b> L'autorité norvégienne les recommande dans le guide de son règlement. Pour les conduites sous-marines en acier, le même guide renvoie à DNV-ST-F101."),
 ("Ailleurs", "<b>Le contrat décide.</b> L'ISO 19902 traite, elle aussi, des structures fixes en acier en mer. Elle sert souvent de terrain neutre entre les habitudes américaines et norvégiennes.")]
S = [("ASME", "« Codes and Standards FAQ » : une norme est volontaire, sauf si un contrat ou un règlement l'impose.", "https://www.asme.org/codes-standards/publications-information/faq"),
 ("États-Unis, eCFR", "30 CFR 250.901, normes applicables aux plateformes.", "https://www.ecfr.gov/current/title-30/chapter-II/subchapter-B/part-250/subpart-I/subject-group-ECFR02237cde39821db/section-250.901"),
 ("Havtil, autorité norvégienne", "guide du règlement sur les installations, article 11.", "https://www.havtil.no/en/regulations/all-acts/the-facilities-regulations3/III/11/"),
 ("API", "« International Usage Report », 2025 : où les normes API sont citées dans les règlements. Le rapport vient de l'API elle-même.", "https://api.org/-/media/apiwebsite/products-and-services/2025_intnl-usage_report_web-final.pdf"),
 ("République du Congo", "loi n° 28-2016 du 12 octobre 2016 portant code des hydrocarbures.", "https://hydrocarbures.gouv.cg/wp-content/uploads/2023/10/Loi-n%C2%B0-28-2016-du-12-octobre-2016-portant-code-des-hydrocarbures.pdf"),
 ("DNV pour l'administration américaine", "comparaison des normes API, ISO et NORSOK pour les structures fixes, étude TA&amp;R 677, 2012.", "https://www.bsee.gov/sites/bsee.gov/files/research-reports//677aa.pdf"),
 ("API RP 2A-WSD", "22<sup>e</sup> édition, 2014 : domaine d'application et renvois vers les autres guides API.", "https://standards.globalspec.com/std/14362789/api-rp-2a-wsd"),
 ("API RP 2SIM", "2014 : structures existantes, inspection au-dessus et au-dessous de l'eau.", "https://standards.globalspec.com/std/14364931/api-rp-2sim"),
 ("API RP 2X", "2004 : magnétoscopie et ultrasons en fabrication offshore.", "https://standards.globalspec.com/std/14365202/api-rp-2x"),
 ("DNV-ST-N001", "opérations marines et contrôle pour l'assureur.", "https://www.dnv.com/energy/standards-guidelines/dnv-st-n001-marine-operations-and-marine-warranty/"),
 ("DNV-RP-C203", "fatigue des structures en acier en mer.", "https://dnv.com/energy/standards-guidelines/dnv-rp-c203-fatigue-design-of-offshore-steel-structures"),
 ("DNV-RP-B401", "protection cathodique, édition d'octobre 2010 amendée en 2011 (une édition de 2021 existe).", "https://payeshco.com/files/standards/cathodic-protection/DNV-RP-B401-2011.pdf"),
 ("American Welding Society", "présentation du code D1.1, édition 2025.", "https://aws.org/standards-and-publications/codes-and-standards/d1-1"),
 ("EN 10225-3", "profils creux pour structures fixes en mer, aperçu de la norme.", "https://webstore.ansi.org/preview-pages/BSI/preview_30450076.pdf"),
 ("ANSI", "présentation de l'ASME BTH-1, accessoires de levage sous le crochet.", "https://blog.ansi.org/ansi/asme-bth-1-2023-design-below-hook-lifting-devices/"),
 ("Skuld, assureur maritime", "le rôle du contrôleur mandaté pour l'assurance (marine warranty surveyor).", "https://www.skuld.com/topics/ship/safety/the-marine-warranty-surveyor/"),
 ("IMCA D 014", "code de bonne pratique international pour la plongée en mer.", "https://www.trauma-training.org/wp-content/uploads/2020/09/IMCA-D014-Publication-120-IMCA-international-code-of-practice-for-offshore-diving.pdf"),
 ("Chevron", "exigences de plongée pour ses sous-traitants, avec renvoi au code IMCA D 014 : un exemple de norme imposée par un client.", "https://jopcontractors.chevron.com/EHS/Cow/Commercial%20Diving%20CoW%20Technical%20Standard.pdf"),
 ("J. Whitworth", "« A Paper on an Uniform System of Screw Threads », Institution of Civil Engineers, 1841.", "https://en.wikisource.org/wiki/Miscellaneous_Papers_on_Mechanical_Subjects/A_Paper_on_an_Uniform_System_of_Screw_Threads")]
TI, DE = "DNV, NORSOK, ASME, API : quelles normes pour une structure en mer ?", "Qui impose les normes offshore, laquelle revient le plus souvent, et lesquelles s'appliquent à un template, de la conception à la mise en service."
# film : secondes de début des chapitres (rendu dans /mnt/project-files/publications/video-normes-offshore/)
CH = [(0, "La question"), (16.6, "La réponse courte"), (39.5, "Quatre familles"), (69.4, "Qui impose ?"), (93.8, "Concevoir"), (125, "Fabriquer"), (154.5, "Installer"), (177.4, "Mettre en service"), (198.3, "Le piège"), (225.6, "À retenir")]
WG, WC = "https://chat.whatsapp.com/H6y0mu3HgSd5MqufIbWA4s", "https://whatsapp.com/channel/0029VbESdPp6hENwFUFRR147"
def fam(n, ou, a, b): return f'<div><h3>{n}</h3><p class="ou">{ou}</p><p>{a}</p><p>{b}</p></div>'
H = f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<title>{TI} · Core &amp; Nexus</title>
<meta name="description" content="{DE}">
<meta property="og:url" content="{BASE}{U}"><meta property="og:locale" content="fr_FR"><meta property="og:image" content="{BASE}{U}apercu.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta property="og:type" content="article"><meta property="og:site_name" content="Core &amp; Nexus"><meta property="og:title" content="{TI}"><meta property="og:description" content="{DE}">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#111418"><link rel="icon" href="/logo.png">
<style>{CSS}</style></head>
<body>
<header class="hero t">
 <div class="ph"><img src="{IM}t-navire-v.webp" width="720" height="1280" alt="Rendu 3D : un navire de travaux près d'une plateforme fixe" fetchpriority="high"></div>
 <div class="wrap"><div class="tx"><p class="kick"><a href="/genie-civil/">Génie civil et structures</a> · Question du groupe</p>
  <h1>Quelle norme <br>commande <br>en mer ?</h1>
  <p class="lede">DNV, NORSOK, ASME, API : laquelle le client impose-t-il le plus souvent ? La réponse courte, puis un cas réel suivi de la conception à la mise en service.</p>
  <p class="bt"><a class="b1" href="#film">Voir le film</a><a class="b2" href="#reponse">La réponse</a><a class="b2" href="#phases">Les 10 phases</a></p></div></div>
 <p class="cred">Rendu 3D de Thierry.</p>
</header>
<main>
<section class="blk" id="reponse"><div class="wrap"><p class="kick">La réponse courte</p>
 <p class="rep">Pour une structure fixe en acier, comme notre template, c'est le plus souvent <b>l'API RP 2A</b>, accompagnée de l'AISC pour l'acier et de l'AWS D1.1 pour les soudures. <b>DNV</b> la complète, surtout pour la fatigue, les anodes et les opérations en mer. <b>NORSOK</b> domine en Norvège. <b>L'ASME</b> ne concerne pas le cadre : elle s'occupe du levage, des tuyauteries et de la pression.</p>
 <p class="note">« Le plus souvent » est notre lecture des règlements et de la pratique dans le golfe de Guinée et aux États-Unis. Il n'existe pas, à notre connaissance, de statistique publique sur les contrats.</p></div></section>

<section class="blk dark" id="film"><div class="wrap fm">
 <video id="vf" controls playsinline preload="metadata" poster="{U}video/affiche.jpg" src="{U}video/normes-offshore.mp4" aria-label="Film : quelles normes pour une structure en mer"><track kind="captions" srclang="fr" label="Français" src="{U}video/normes-offshore.fr.vtt"></video>
 <div><p class="kick">Le film</p><h2>La réponse en images.</h2><p>En 4 min 18, Léo présente les quatre familles de normes, puis suit le template de la conception à la mise en service. Choisissez un chapitre pour y aller directement.</p><ul class="chp">{"".join(f'<li><button type="button" data-t="{t}"><i>{int(t)//60}:{int(t)%60:02d}</i>{n}</button></li>' for t, n in CH)}</ul>
 <p class="bt" style="margin-top:26px"><a class="b1" href="{WG}">Le groupe WhatsApp</a><a class="b2" href="{WC}">La chaîne WhatsApp</a></p><p class="note">Léo est un présentateur virtuel, sa voix est une voix de synthèse. Images : rendus 3D de Thierry.</p></div>
</div></section>

<section class="blk grid" id="familles"><div class="wrap">
 <div class="hd"><div><p class="kick">Les quatre familles</p><h2>Chacune a son métier.</h2></div><p>Elles ne sont pas quatre versions de la même règle. Elles ne parlent ni des mêmes objets, ni aux mêmes pays.</p></div>
 <div class="fa">{fam("API", "Institut américain du pétrole", "Son guide RP 2A décrit comment concevoir et construire une plateforme fixe. Le RP 2SIM prend la suite quand elle est en service.", "Pour le template : la base du calcul.")}{fam("DNV", "Société de classification norvégienne, active partout", "Elle écrit des normes et certifie aussi des ouvrages. Ses guides sur la fatigue, la houle, les anodes et les opérations marines sont utilisés bien au-delà de la Norvège.", "Pour le template : le complément, phase par phase.")}{fam("NORSOK", "Industrie pétrolière norvégienne", "Des normes écrites pour la mer du Nord. La série N traite des structures, la série M des matériaux et de la peinture.", "Pour le template : la peinture, et le reste si le contrat le demande.")}{fam("ASME", "Ingénieurs mécaniciens américains", "Chaudières, appareils à pression, tuyauteries (B31), accessoires de levage (BTH-1, B30.20).", "Pour le template : le palonnier, pas le cadre.")}</div>
</div></section>

<section class="blk" id="qui"><div class="wrap">
 <div class="hd"><div><p class="kick">Qui impose ?</p><h2>Une norme seule n'oblige personne.</h2></div><p>L'ASME l'écrit elle-même : une norme est volontaire. Elle devient obligatoire quand un contrat ou un règlement la cite. Quatre voix peuvent le faire, et on les écoute dans cet ordre.</p></div>
 <ol class="qui"><li><h3>La loi du pays</h3><p>Elle passe avant tout le reste. Certains pays nomment les normes, d'autres parlent seulement des « règles de l'art ».</p></li><li><h3>Le client</h3><p>C'est lui qui impose le plus au quotidien, par le contrat et ses spécifications internes. Elles sont souvent plus sévères que la norme.</p></li><li><h3>L'organisme de certification</h3><p>Il vérifie l'ouvrage par rapport à la base convenue. Il ne choisit pas la norme à votre place, mais il peut refuser un mélange.</p></li><li><h3>L'assureur</h3><p>Pour un levage ou une pose en mer, la police peut exiger l'accord d'un contrôleur indépendant. Il regarde l'opération, pas la tenue de l'ouvrage pendant vingt ans.</p></li></ol>
 <div class="zone panel"><h3>Où se trouve votre projet ?</h3><div class="bts" id="zb">{"".join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}">{z[0]}</button>' for i, z in enumerate(ZONES))}</div><p id="zt" aria-live="polite">{ZONES[0][1]}</p></div>
</div></section>

<section class="blk dark" id="phases"><div class="wrap">
 <div class="hd"><div><p class="kick">Le cas réel</p><h2>Le template, phase par phase.</h2></div><p>Un cadre de six tonnes, à accrocher à une plateforme, 36 m sous l'eau. Voici les normes qui s'appliquent à chaque étape. L'étude suit déjà celles qui portent l'étiquette dorée. Les autres sont les références habituelles, à confirmer avec le client.</p></div>
 <div class="vb fil" id="fb"><button type="button" aria-pressed="true" data-k="">Toutes</button><button type="button" aria-pressed="false" data-k="API">API</button><button type="button" aria-pressed="false" data-k="DNV">DNV</button><button type="button" aria-pressed="false" data-k="NORSOK">NORSOK</button><button type="button" aria-pressed="false" data-k="ASME">ASME</button></div>
 {phases()}
 <p class="hyp">La fabrication et la pose n'ont pas encore eu lieu : ces phases sont décrites telles qu'elles sont prévues. Images : rendus 3D de Thierry.</p>
</div></section>

<section class="blk" id="piege"><div class="wrap">
 <div class="hd"><div><p class="kick">Le piège</p><h2>Ne prenez pas le meilleur de chaque norme.</h2></div><p>Chaque norme forme un tout : sa houle, ses coefficients, ses résistances. Prendre la houle de l'une et les coefficients de l'autre, c'est perdre la marge de sécurité sans le voir.</p></div>
 <div class="deux"><div><b>53 %</b><span>d'écart, au maximum, sur le taux de travail d'une même barre selon qu'on la vérifie avec l'API, l'ISO ou NORSOK.</span></div><div><b>29 %</b><span>d'écart, au maximum, pour les nœuds soudés. Aucune des trois normes n'est toujours la plus sévère.</span></div></div>
 <p class="note">Chiffres de l'étude confiée à DNV par l'administration américaine en 2012. Les éditions ont changé depuis, la leçon reste.</p>
</div></section>

<section class="cit t"><div class="ph"><img src="{IM}t-clamp.webp" width="720" height="720" alt="Rendu 3D : un clamp jaune boulonné autour d'un tube, sous l'eau" loading="lazy"></div><div class="wrap"><blockquote><p>« De grands inconvénients naissent de la diversité des filetages adoptés par les différents fabricants. »</p>
 <footer>Joseph Whitworth, ingénieur, devant l'Institution of Civil Engineers, 1841. Il proposait un filetage commun à toute l'industrie. Traduit de l'anglais : <span lang="en">“Great inconvenience is found to arise from the variety of threads adopted by different manufacturers.”</span></footer></blockquote></div></section>

<section class="blk" id="retenir"><div class="wrap">
 <p class="kick">À retenir</p><h2>Trois idées à garder.</h2>
 <ol class="ret"><li>Lisez le contrat avant la norme. C'est lui qui dit laquelle s'applique, et dans quelle édition.</li><li>Une norme principale pour la structure, puis des normes de métier : soudage, peinture, levage, plongée.</li><li>À chaque phase, une preuve écrite. Sans elle, l'ouvrage peut être solide et rester refusé.</li></ol>
 <div class="cps"><a class="cp ex" href="/genie-civil/template-offshore/"><em>Étude de cas</em><b>À 36 mètres sous l'eau</b><span>Le film du template, une vague à régler, un goujon à serrer.</span></a><a class="cp" href="/concepts/contrainte-et-limite-elastique/"><em>Concept clé</em><b>La contrainte et la limite élastique</b><span>Jusqu'où peut-on tirer sur l'acier ?</span></a><a class="cp" href="/concepts/corrosion-et-revetements/"><em>Concept clé</em><b>La corrosion et les revêtements</b><span>Comment protéger l'acier dans l'eau salée ?</span></a></div>
</div></section>

<section class="blk dark" id="question"><div class="wrap"><p class="kick">À vous</p><p class="ask">Sur votre dernier projet, quelle norme le client a-t-il imposée, et à quelle phase vous a-t-elle donné le plus de travail ?</p>
 <p class="bt"><a class="b1" href="https://chat.whatsapp.com/H6y0mu3HgSd5MqufIbWA4s">Répondre dans le groupe</a><a class="b2" href="/poles/mecanique-et-structures/">Le pôle Mécanique et structures</a></p></div></section>
</main>
<footer class="ft"><div class="wrap"><h2>Sources</h2><ol>
<li><b>Étude de Thierry</b>, ingénieur piping et structures, 2026. Règles suivies : API RP 2A-WSD et AISC ASD. Résultats provisoires.</li>
{"".join(f'<li><b>{a}</b> : {b} <a href="{c}" rel="noopener">Voir la source</a></li>' for a, b, c in S)}</ol>
<h2>Ce que cette page ne dit pas</h2><p>Les normes sont des documents payants : nous avons lu leur domaine d'application, leurs présentations officielles et des extraits, pas chaque texte en entier. Les décrets d'application du code congolais n'ont pas été vérifiés. Les éditions changent : vérifiez toujours celle que cite votre contrat. Cette page aide à s'orienter, elle ne remplace ni le contrat, ni l'avis de l'organisme de certification.</p>
</div></footer>
<script>(()=>{{const Z={json.dumps([z[1] for z in ZONES], ensure_ascii=False)},q=(s)=>[...document.querySelectorAll(s)],on=(a,b)=>a.forEach(x=>x.setAttribute('aria-pressed',x===b));
const z=q('#zb button');z.forEach((b,i)=>b.onclick=()=>{{on(z,b);document.getElementById('zt').innerHTML=Z[i]}});
const f=q('#fb button');f.forEach(b=>b.onclick=()=>{{on(f,b);const k=b.dataset.k;q('.ph10>li').forEach(l=>l.classList.toggle('off',!!k&&!l.dataset.f.split(' ').includes(k)))}});
q('[data-t]').forEach(b=>b.onclick=()=>{{const v=document.getElementById('vf');v.currentTime=+b.dataset.t;const p=v.play();if(p)p.catch(()=>{{}});if(innerWidth<821)v.scrollIntoView({{block:'center'}})}})}})()</script>
</body></html>
'''
os.makedirs('public' + U, exist_ok=True)
open('public' + U + 'index.html', 'w', encoding='utf-8').write(H)
print('ok', len(H))
