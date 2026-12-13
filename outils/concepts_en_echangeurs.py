#!/usr/bin/env python3
"""Version anglaise des 3 fiches du dossier échangeurs (public/en/concepts/<slug>/index.html),
à partir de outils/donnees_concepts_echangeurs.py (CONCEPTS_EN). Lancer après outils/concepts.py, puis en.py et menu.py.
Met aussi à jour, sur les pages anglaises déjà existantes, la liste des fiches du pôle 02 (page Key concepts, fiches cavitation et soupape)."""
import os, sys, re, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE); os.chdir(ROOT)
with contextlib.redirect_stdout(io.StringIO()):
    import concepts as C          # régénère les pages françaises (sans effet de bord si rien n'a changé)
from donnees_concepts_echangeurs import CONCEPTS as FR, CONCEPTS_EN as EN
LAB = [('<p class="kick">Concept clé · Pôle 02 · Énergie et procédés</p>', '<p class="kick">Key concept · Division 02 · Energy and processes</p>'),
 ('Concepts clés · Énergie et procédés</a>', 'Key concepts · Energy and processes</a>'), ('>Rejoindre le groupe<', '>Join the group<'),
 ('aria-label="Sommaire"', 'aria-label="Contents"'), ('>Définition<', '>Definition<'), ('>Exemples<', '>Examples<'), ('>Sur le terrain<', '>In the field<'),
 ('href="#choix">Dimensionnement<', 'href="#choix">Sizing<'), ('>Histoire<', '>History<'),
 ('<h2>La définition</h2>', '<h2>Definition</h2>'), ('<h2>Des exemples concrets</h2>', '<h2>Real-world examples</h2>'),
 ("<h2>Comment c'est utilisé sur le terrain</h2>", '<h2>How it is used in the field</h2>'), ("<h2>Un peu d'histoire</h2>", '<h2>A little history</h2>'),
 ('<h2>Pour aller plus loin sur le site</h2>', '<h2>Further reading on the site</h2>'), ('<h2>Les autres concepts du pôle</h2>', '<h2>Other concepts in this division</h2>'),
 ("L'image à retenir", 'The picture to remember'), ('Exemple de calcul pas à pas', 'Worked example, step by step'), ('Références utiles :', 'Useful references:'),
 ('Les repères historiques viennent de ces références. Les chiffres des exemples servent à montrer la méthode : pour un vrai projet, le code ou la norme applicable fait foi.',
  'The historical milestones come from these references. The figures in the examples are there to show the method: on a real project, the applicable code or standard prevails.'),
 ('Une question sur ce concept, ou un exemple de votre terrain à partager ?', 'A question about this concept, or an example from your own work to share?'),
 ('En parler dans le groupe WhatsApp', 'Discuss it in the WhatsApp group'), ('>Tous les concepts clés<', '>All key concepts<'),
 ('>Le pôle Énergie et procédés<', '>The Energy and processes division<'), ('>Accueil<', '>Home<'), ('>Concepts clés<', '>Key concepts<'), ('>Tous les pôles<', '>All divisions<'),
 ('<span class="t">Sur le site', '<span class="t">On the site'), ('<span class="t">Concept clé', '<span class="t">Key concept'), ('<span class="t">Dimensionnement', '<span class="t">Sizing'),
 ('>Lire sur le site<', '>Read on the site<'), ('>Voir la source<', '>See the source<'), ('Croquis Core &amp; Nexus', 'Core &amp; Nexus sketch'),
 ('· Concepts clés · Core &amp; Nexus</title>', '· Key concepts · Core &amp; Nexus</title>'), ('<html lang="fr">', '<html lang="en">'),
 ('Exemple de calcul', 'Worked example')]
def en_title(slug):
    s = open(f'public/en/concepts/{slug}/index.html', encoding='utf-8').read()
    return re.search(r'<h1>(.*?)</h1>', s).group(1), re.search(r'<p class="q">(.*?)</p>', s).group(1)
import html
saved = list(C.ALL)
# titres anglais des autres fiches du pôle 02
enmap = {c['slug']: c for c in EN}
for i, c in enumerate(C.ALL):
    if c['pole'] == 2 and c['slug'] not in enmap:
        t, q = en_title(c['slug']); C.ALL[i] = dict(c, titre=html.unescape(t), sous=html.unescape(q))
    elif c['slug'] in enmap:
        C.ALL[i] = enmap[c['slug']]
for c in EN:
    C.page(c)
    s = open(f"public/concepts/{c['slug']}/index.html", encoding='utf-8').read()
    for a, b in LAB: s = s.replace(a, b)
    os.makedirs(f"public/en/concepts/{c['slug']}", exist_ok=True)
    open(f"public/en/concepts/{c['slug']}/index.html", 'w', encoding='utf-8').write(s)
C.ALL[:] = saved
for c in FR: C.page(c)    # remet les pages françaises
# pages anglaises existantes : bloc « Other concepts » des fiches cavitation et soupape, et page Key concepts
E = lambda s: html.escape(s, quote=True)
def card(c): return f'<a class="card" href="/concepts/{c["slug"]}/"><span class="t">Sizing</span><b>{E(c["titre"])}</b><span>{E(c["sous"])}</span></a>'
for slug in ('cavitation-et-npsh', 'soupape-de-securite'):
    f = f'public/en/concepts/{slug}/index.html'; s = open(f, encoding='utf-8').read()
    m = re.search(r'(<h2>Other concepts in this division</h2><div class="more">)(.*?)(</div><div class="btns">)', s, re.S)
    body = m.group(2)
    body = re.sub(r'<a class="card" href="/en/concepts/(echangeur-de-chaleur|dtlm|coefficient-d-echange-global)/">.*?</a>', '', body, flags=re.S)
    body = re.sub(r'<a class="card" href="/concepts/(echangeur-de-chaleur|dtlm|coefficient-d-echange-global)/">.*?</a>', '', body, flags=re.S)
    s = s[:m.start(2)] + body + ''.join(card(c) for c in EN) + s[m.end(2):]
    open(f, 'w', encoding='utf-8').write(s)
f = 'public/en/concepts/index.html'; s = open(f, encoding='utf-8').read()
m = re.search(r'(<section class="pole" id="pole-02".*?<div class="cc">)(.*?)(</div></section>)', s, re.S)
body = re.sub(r'<a href="/(?:en/)?concepts/(echangeur-de-chaleur|dtlm|coefficient-d-echange-global)/">.*?</a>', '', m.group(2), flags=re.S)
add = ''.join(f'<a href="/concepts/{c["slug"]}/"><span class="th">{c["svg"]}</span><span><b>{E(c["titre"])}</b><span>{E(c["sous"])}</span><em>Sizing</em></span></a>' for c in EN)
s = s[:m.start(2)] + body + add + s[m.end(2):]
open(f, 'w', encoding='utf-8').write(s)
print('fiches anglaises ok')
