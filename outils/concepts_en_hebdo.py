#!/usr/bin/env python3
"""Version anglaise des fiches Concepts clés de la mise à jour hebdomadaire (outils/donnees_concepts_hebdo.py, CONCEPTS_EN).
Lancer après outils/concepts.py, puis en.py et menu.py. Peut être relancé sans risque.
  1. crée public/en/concepts/<slug>/index.html pour chaque fiche de CONCEPTS_EN ;
  2. ajoute ces fiches, sur les pages anglaises existantes, dans : « Other concepts in this division » des fiches du même pôle,
     la page Key concepts (/en/concepts/), le bloc Key concepts de l'accueil anglais et la section « Key concepts in this division »
     de la page anglaise du pôle ;
  3. reporte dans les pages anglaises des fiches enrichies (ENRICHIS ci-dessous) les exemples, repères, sources et liens ajoutés."""
import os, sys, re, io, html, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE); os.chdir(ROOT)
with contextlib.redirect_stdout(io.StringIO()):
    import concepts as C
from donnees_concepts_hebdo import CONCEPTS as FR, CONCEPTS_EN as EN
POLE_EN = {1: 'Mechanics and structures', 2: 'Energy and processes', 3: 'Electrical and automation', 4: 'Digital and AI',
           5: 'Safety and HSE', 6: 'Management, strategy and watch', 7: 'Architecture'}
POLE_SLUG = {1: 'mecanique-et-structures', 2: 'energie-et-procedes', 3: 'electricite-et-automatisme', 4: 'numerique-et-ia',
             5: 'securite-et-hse', 6: 'management-strategie-et-veille', 7: 'architecture'}
# libellés communs à toutes les fiches (repris de outils/concepts_en_echangeurs.py)
LAB_COMMUN = [('>Rejoindre le groupe<', '>Join the group<'),
 ('aria-label="Sommaire"', 'aria-label="Contents"'), ('>Définition<', '>Definition<'), ('>Exemples<', '>Examples<'), ('>Sur le terrain<', '>In the field<'),
 ('href="#choix">Dimensionnement<', 'href="#choix">Sizing<'), ('href="#choix">Méthode<', 'href="#choix">Method<'), ('>Histoire<', '>History<'),
 ('<h2>La définition</h2>', '<h2>Definition</h2>'), ('<h2>Des exemples concrets</h2>', '<h2>Real-world examples</h2>'),
 ("<h2>Comment c'est utilisé sur le terrain</h2>", '<h2>How it is used in the field</h2>'), ("<h2>Un peu d'histoire</h2>", '<h2>A little history</h2>'),
 ('<h2>Pour aller plus loin sur le site</h2>', '<h2>Further reading on the site</h2>'), ('<h2>Les autres concepts du pôle</h2>', '<h2>Other concepts in this division</h2>'),
 ("L'image à retenir", 'The picture to remember'), ('Exemple de calcul pas à pas', 'Worked example, step by step'), ('Références utiles :', 'Useful references:'),
 ('Les repères historiques viennent de ces références. Les chiffres des exemples servent à montrer la méthode : pour un vrai projet, le code ou la norme applicable fait foi.',
  'The historical milestones come from these references. The figures in the examples are there to show the method: on a real project, the applicable code or standard prevails.'),
 ('Une question sur ce concept, ou un exemple de votre terrain à partager ?', 'A question about this concept, or an example from your own work to share?'),
 ('En parler dans le groupe WhatsApp', 'Discuss it in the WhatsApp group'), ('>Tous les concepts clés<', '>All key concepts<'),
 ('>Accueil<', '>Home<'), ('>Concepts clés<', '>Key concepts<'), ('>Tous les pôles<', '>All divisions<'),
 ('<span class="t">Sur le site', '<span class="t">On the site'), ('<span class="t">Concept clé', '<span class="t">Key concept'), ('<span class="t">Dimensionnement', '<span class="t">Sizing'),
 ('<span class="t">Méthode de choix', '<span class="t">Selection method'), ("<span class=\"t\">L&#x27;actu", '<span class="t">News'),
 ('>Lire sur le site<', '>Read on the site<'), ('>Voir la source<', '>See the source<'), ('Croquis Core &amp; Nexus', 'Core &amp; Nexus sketch'),
 ('· Concepts clés · Core &amp; Nexus</title>', '· Key concepts · Core &amp; Nexus</title>'), ('<html lang="fr">', '<html lang="en">'),
 ('Exemple de calcul', 'Worked example'), ('Exemple pas à pas', 'Step-by-step example')]
E = lambda s: html.escape(s, quote=True)

def en_title(slug):
    s = open(f'public/en/concepts/{slug}/index.html', encoding='utf-8').read()
    return html.unescape(re.search(r'<h1>(.*?)</h1>', s).group(1)), html.unescape(re.search(r'<p class="q">(.*?)</p>', s).group(1))

saved = list(C.ALL)
enmap = {c['slug']: c for c in EN}
for i, c in enumerate(C.ALL):
    if c['slug'] in enmap: C.ALL[i] = enmap[c['slug']]
    elif os.path.isfile(f'public/en/concepts/{c["slug"]}/index.html'):
        t, q = en_title(c['slug']); C.ALL[i] = dict(c, titre=t, sous=q)
for c in EN:
    n = c['pole']; nom_fr = C.P[n]['nom']
    C.page(c)
    s = open(f"public/concepts/{c['slug']}/index.html", encoding='utf-8').read()
    lab = [(f'<p class="kick">Concept clé · Pôle {n:02d} · {E(nom_fr)}</p>', f'<p class="kick">Key concept · Division {n:02d} · {E(POLE_EN[n])}</p>'),
           (f'Concepts clés · {E(nom_fr)}</a>', f'Key concepts · {E(POLE_EN[n])}</a>'),
           (f'>Le pôle {E(nom_fr)}<', f'>The {E(POLE_EN[n])} division<')] + LAB_COMMUN
    for a, b in lab: s = s.replace(a, b)
    os.makedirs(f"public/en/concepts/{c['slug']}", exist_ok=True)
    open(f"public/en/concepts/{c['slug']}/index.html", 'w', encoding='utf-8').write(s)
C.ALL[:] = saved
for c in FR: C.page(c)          # remet les pages françaises

def card(c): return f'<a class="card" href="/concepts/{c["slug"]}/"><span class="t">Sizing</span><b>{E(c["titre"])}</b><span>{E(c["sous"])}</span></a>'
def strip(body, slug): return re.sub(r'<a [^>]*href="/(?:en/)?concepts/' + re.escape(slug) + r'/">.*?</a>', '', body, flags=re.S)
for c in EN:
    n = c['pole']
    for o in saved:
        if o['pole'] != n or o['slug'] == c['slug']: continue
        f = f'public/en/concepts/{o["slug"]}/index.html'
        if not os.path.isfile(f): continue
        s = open(f, encoding='utf-8').read()
        m = re.search(r'(<h2>Other concepts in this division</h2><div class="more">)(.*?)(</div><div class="btns">)', s, re.S)
        if not m: continue
        s = s[:m.start(2)] + strip(m.group(2), c['slug']) + card(c) + s[m.end(2):]
        open(f, 'w', encoding='utf-8').write(s)
    f = 'public/en/concepts/index.html'; s = open(f, encoding='utf-8').read()
    m = re.search(r'(<section class="pole" id="pole-%02d".*?<div class="cc">)(.*?)(</div></section>)' % n, s, re.S)
    add = f'<a href="/concepts/{c["slug"]}/"><span class="th">{c["svg"]}</span><span><b>{E(c["titre"])}</b><span>{E(c["sous"])}</span><em>Sizing</em></span></a>'
    s = s[:m.start(2)] + strip(m.group(2), c['slug']) + add + s[m.end(2):]
    open(f, 'w', encoding='utf-8').write(s)
    f = 'public/en/index.html'; s = open(f, encoding='utf-8').read()
    m = re.search(r'(<div class="ck rv"[^>]*><span>Division %02d · [^<]*</span>)(.*?)(</div>)' % n, s, re.S)
    if m:
        s = s[:m.start(2)] + strip(m.group(2), c['slug']) + f'<a href="concepts/{c["slug"]}/">{E(c["titre"])}</a>' + s[m.end(2):]
        open(f, 'w', encoding='utf-8').write(s)
    f = f'public/en/poles/{POLE_SLUG[n]}/index.html'
    if os.path.isfile(f):
        s = open(f, encoding='utf-8').read()
        m = re.search(r'(<section><h2>Key concepts in this division</h2><div class="themes">)(.*?)(</div>)', s, re.S)
        if m:
            th = f'<a class="th" href="/concepts/{c["slug"]}/"><em class="on">Sizing</em><b>{E(c["titre"])}</b><span>{E(c["sous"])}</span></a>'
            s = s[:m.start(2)] + strip(m.group(2), c['slug']) + th + s[m.end(2):]
            open(f, 'w', encoding='utf-8').write(s)

# ---------------------------------------------------------------- fiches enrichies (texte anglais des ajouts)
ENRICHIS = {
 'automate-programmable': dict(
  ex=("TurnTag: PLCs rewritten remotely", "In late July 2026, scripts known as TurnTag rewrote the internal values of hundreds of internet-reachable Rockwell PLCs, without exploiting any vulnerability or using credentials: alarm timers lengthened, bypass and shutdown settings forced, alarms silenced. According to Dragos, PLCs with CIP Security enabled resisted (December 2026 news)."),
  hist=("2026", "Dragos describes TurnTag, the tenth known malware targeting industrial control systems: it writes to PLCs just like legitimate software. The first line of defence is still not to expose PLCs to the internet."),
  src=("E. Kovacs, '10th Known ICS Malware 'Turntag' Hit Hundreds of PLCs', SecurityWeek, 10 December 2026.", "https://securityweek.com/10th-known-ics-malware-turntag-hit-hundreds-of-plcs"),
  lien=("TurnTag: PLCs rewritten remotely", "/actu/turntag-automates/")),
 'barrieres-de-securite': dict(
  ex=("The Port Talbot emergency procedure", "In 2022, at the Tata Steel works in Port Talbot, an emergency procedure added around 2008 without a management of change assessment released blast furnace gas where people were working: fifteen people were exposed. An emergency procedure is a barrier too: changed without assessment, it can move the hazard (December 2026 news)."),
  hist=None,
  src=("HSE, 'Tata Steel UK Limited fined £750,000 after workers exposed to toxic blast furnace gas at Port Talbot', press release, 8 December 2026.", "https://press.hse.gov.uk/2026/12/08/tata-steel-uk-limited-fined-750000-after-workers-exposed-to-toxic-blast-furnace-gas-at-port-talbot/"),
  lien=("Port Talbot: the emergency procedure that was never assessed", "/actu/tata-steel-gaz-haut-fourneau/")),
 'chemin-critique': dict(
  ex=("Mounda gas, in Gabon", "First production from the Mounda gas block is targeted for late 2028 in an accelerated scenario, subject to regulatory and environmental procedures and the final investment decision, before a pipeline of about 20 km is laid: every link in this chain is on the critical path to first production (December 2026 news)."),
  hist=None,
  src=("T. Yabangoye, 'Relance du bloc gazier Mounda : le Gabon signe un contrat de 15 millions de dollars d'investissement avec Frazoil', Gabonreview, 10 December 2026.", "https://www.gabonreview.com/relance-du-bloc-gazier-mounda-le-gabon-signe-un-contrat-de-15-millions-de-dollars-dinvestissement-avec-oilserv/"),
  lien=("Gabon: Mounda gas for six power plants", "/actu/gabon-gaz-mounda/")),
 'ventilation-naturelle': dict(
  ex=("The Baobab campus, in Dakar", "Nine levels wrapped in perforated terracotta screens, open walkways and a strategy that uses Dakar's prevailing winds: the ISM campus, completed in 2025, operates without a centralised air conditioning system. According to the design team, the screens and deep terraces cut annual direct solar gains by around 60% (December 2026 news)."),
  hist=None,
  src=("K. Barandy, 'perforated terracotta wraps bechu & associés' vertical university campus in senegal', designboom, 11 December 2026.", "https://www.designboom.com/architecture/perforated-terracotta-bechu-associes-university-campus-senegal-dakar-baobab/"),
  lien=("Dakar: the Baobab campus without central air conditioning", "/actu/campus-baobab-dakar/")),
}
# une fiche peut être enrichie plusieurs fois : ajouter ici (slug, ajout), à la suite, sans toucher aux précédents
ENRICHIS_SUITE = [
 ('agent-ia', dict(
  ex=("The benchmark of 50 mechanical engineering jobs", "The company Handshake AI gave 16 AI models 50 design, simulation and manufacturing jobs. In a human review of one of these models, 6 results out of 50 were fit to send without changes. More than half of the mistakes came down to engineering judgment: a load applied wrongly, poorly chosen supports. AI prepares, the engineer checks and signs."),
  hist=None,
  src=("D. Edwards, 'AI models still fall short of professional mechanical engineering standards, study finds', <i>Robotics & Automation News</i>, 21 December 2026.", "https://roboticsandautomationnews.com/2026/12/21/ai-models-still-fall-short-of-professional-mechanical-engineering-standards-study-finds/109191/"),
  lien=("AI faces 50 mechanical engineering jobs", "/actu/ia-genie-mecanique-atlas/"))),
 ('barrieres-de-securite', dict(
  ex=("The grating that was reported but never repaired", "In the United Kingdom, at a wastewater treatment works in Widnes, missing clips on a walkway had been reported three times within a few months. The area was not cordoned off and the grating gave way in September 2024: a contractor fell about four metres. A degraded barrier that nobody repairs or isolates exists on paper only."),
  hist=None,
  src=("HSE, 'United Utilities fined £600,000 after man fell into storage tank and raised alarm with smart watch', press release, 23 December 2026.", "https://press.hse.gov.uk/2026/12/23/united-utilities-fined-600000-after-man-fell-into-storage-tank-and-raised-alarm-with-smart-watch/"),
  lien=("Widnes: the grating reported but never repaired", "/actu/caillebotis-united-utilities/"))),
 ('chemin-critique', dict(
  ex=("The UTM floating plant, in Nigeria", "The final investment decision was taken only once three conditions were met: a 15-year gas contract, a buyer for 80% of the liquefied gas and financing led by 11 banks. One late condition would have pushed back the decision, and so the construction work. Production is targeted for 2031."),
  hist=None,
  src=("Oil & Gas Journal, 'Partners take FID on 1.5-million tpy UTM FLNG offshore Nigeria', December 2026.", "https://www.ogj.com/pipelines-transportation/lng/news/55427038/partners-take-fid-on-15-million-tpy-utm-flng-offshore-nigeria"),
  lien=("Nigeria: the final decision for UTM FLNG", "/actu/utm-flng-decision-finale/"))),
]
AJOUTS = list(ENRICHIS.items()) + ENRICHIS_SUITE
for slug, e in AJOUTS:
    f = f'public/en/concepts/{slug}/index.html'; s = open(f, encoding='utf-8').read()
    if e['lien'][1] in s or ('/en' + e['lien'][1]) in s: continue          # déjà fait
    m = re.search(r'(<section class="blk[^"]*" id="exemples">.*?<ol class="steps">)(.*?)(</ol>)', s, re.S)
    k = len(re.findall(r'<li>', m.group(2))) + 1
    s = s[:m.end(2)] + f'<li><b>{k}</b><h3>{E(e["ex"][0])}</h3><p>{E(e["ex"][1])}</p></li>' + s[m.end(2):]
    if e['hist']:
        m = re.search(r'(id="histoire">.*?<ol class="tl">)(.*?)(</ol>)', s, re.S)
        s = s[:m.end(2)] + f'<li><b>{E(e["hist"][0])}</b><p>{e["hist"][1]}</p></li>' + s[m.end(2):]
    m = re.search(r'(id="sources">.*?<ol class="srcs">)(.*?)(</ol>)', s, re.S)
    s = s[:m.end(2)] + f'<li>{e["src"][0]} <a href="{E(e["src"][1])}" rel="noopener">See the source</a></li>' + s[m.end(2):]
    m = re.search(r'(id="site">.*?<div class="more">)(.*?)(</div></div></section>)', s, re.S)
    s = s[:m.end(2)] + f'<a class="card" href="{e["lien"][1]}"><span class="t">News</span><b>{E(e["lien"][0])}</b></a>' + s[m.end(2):]
    open(f, 'w', encoding='utf-8').write(s)
print('fiches anglaises (hebdo) ok :', len(EN), 'créées,', len({a for a, _ in AJOUTS}), 'enrichies')
