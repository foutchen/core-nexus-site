#!/usr/bin/env python3
"""Version anglaise de la rubrique « À la une » (Featured).

Données : public/data/une.json (français, pour la structure et les champs communs) et public/data/une_en.json
(textes anglais des cartes de « semaine », mêmes slugs). Les cartes « Déjà parus » reprennent le titre et le chapô
de leur page anglaise existante (public/en/actu/<slug>/).
Lancer après outils/une.py :  python3 outils/une_en.py   puis outils/en.py et outils/menu.py.
Écrit : public/en/actu/<slug>/ (nouveaux articles), public/en/actu/index.html, public/en/actu/deja-parus/index.html,
le bloc « Featured » de public/en/index.html et l'article à la une des pages anglaises des pôles."""
import json, os, re, html, copy
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); os.chdir(ROOT)
FR = json.load(open('public/data/une.json', encoding='utf-8'))
EN = json.load(open('public/data/une_en.json', encoding='utf-8'))
POLES_EN = {1: 'Mechanics and structures', 2: 'Energy and processes', 3: 'Electrical and automation', 4: 'Digital and AI',
            5: 'Safety and HSE', 6: 'Management, strategy and watch', 7: 'Architecture'}

def en_card(c):
    e = EN[c['slug']]; d = copy.deepcopy(c)
    for k in ('etiquette', 'titre', 'chapo', 'chiffre', 'chiffre_legende', 'etapes', 'pourquoi', 'limite', 'question'):
        d[k] = e[k]
    if d.get('video'):
        d['video']['note'] = e['video_note']; d['video']['langue'] = e['video_langue']
    d['source']['media'] = e['source_media']; d['source']['auteur'] = e['source_auteur']
    if d.get('a_lire'): d['a_lire']['texte'] = e['a_lire']
    if d.get('concept'): d['concept']['titre'] = e['concept']
    return d

_OLD = open('public/en/actu/deja-parus/index.html', encoding='utf-8').read()
_PREV = {h: (t, ch) for h, t, ch in re.findall(r'<a class="uc"[^>]*href="([^"]*)">.*?<b>(.*?)</b><span class="c">(.*?)</span>', _OLD, re.S)}
def from_page(c):
    d = dict(c)
    f = f'public/en/actu/{c["slug"]}/index.html'
    if not (c.get('url') or '').startswith('actu/') or not os.path.isfile(f):
        t, ch = _PREV['/en/' + c['url']]
        d['titre'], d['chapo'] = html.unescape(t), html.unescape(ch)
        return d
    s = open(f, encoding='utf-8').read()
    d['titre'] = html.unescape(re.search(r'<h1>(.*?)</h1>', s, re.S).group(1))
    d['chapo'] = html.unescape(re.search(r'<p class="lede">(.*?)</p>', s, re.S).group(1))
    return d

D = {'semaine': [en_card(c) for c in FR['semaine']], 'deja_parus': [from_page(c) for c in FR['deja_parus']]}

src = open(os.path.join(HERE, 'une.py'), encoding='utf-8').read()
src = src.replace("D = json.load(open('public/data/une.json', encoding='utf-8'))", "D = __D_EN__")
src = src.replace("f'public/{url}", "f'public/en/{url}").replace("f'public/{path}", "f'public/en/{path}")
src = src.replace("for p in ['public/index.html', 'home_tpl.html']:", "for p in ['public/en/index.html']:")
REPL = [
 ("L'actu · À la une", 'News · Featured'), ('>Rejoindre le groupe<', '>Join the group<'),
 ("<h2>Ce qui s'est passé</h2>", '<h2>What happened</h2>'), ('<h2>Pourquoi ça compte pour un ingénieur</h2>', '<h2>Why it matters for an engineer</h2>'),
 ("<strong>Ce que dit la source, et ce qu'elle ne dit pas</strong>", "<strong>What the source says, and what it doesn't</strong>"),
 ('<span>La question au groupe</span>', '<span>The question to the group</span>'), ('>Répondre dans le groupe WhatsApp<', '>Answer in the WhatsApp group<'),
 ('<h2>La vidéo</h2>', '<h2>The video</h2>'), ('<span>Chaîne {E(v["chaine"])}, {E(v["langue"])} · ', '<span>{E(v["chaine"])} channel, {E(v["langue"])} · '),
 ('>voir sur YouTube<', '>watch on YouTube<'), ('<strong>À propos de cette vidéo</strong>', '<strong>About this video</strong>'),
 ('Pour aller plus loin : ', 'To go further: '), ("<em>Lire l'article original</em>", '<em>Read the original article</em>'),
 ("'<p style=\"margin-top:18px\">À lire aussi sur le site : '", "'<p style=\"margin-top:18px\">Also on the site: '"),
 ('<h2>Les autres articles à la une</h2>', '<h2>Other featured articles</h2>'), (">Toute l'actu<", '>All the news<'), ('>Déjà parus<', '>Past news<'),
 ('>Le pôle {E(n)}<', '>The {E(n)} division<'), ("Pôle {c['pole']:02d} · {E(n)}</a><span>À la une · ", "Division {c['pole']:02d} · {E(n)}</a><span>Featured · "),
 ('Comprendre le concept : ', 'Understand the concept: '), ('▶ Vidéo', '▶ Video'),
 ("Core &amp; Nexus · Engineering Community · Une communauté dédiée à la collaboration, au partage de connaissances et à l\\'innovation.",
  'Core &amp; Nexus · Engineering Community · A community dedicated to collaboration, knowledge sharing and innovation.'),
 ("\">Toute l\\'actu</a>", "\">All news</a>"),
 ("listing('actu/', 1, \"L'actu\", 'À la une cette semaine',", "listing('actu/', 1, 'News', 'Featured this week',"),
 ("\"Une actualité par pôle, choisie chaque semaine : ce qui s'est passé, pourquoi ça compte pour un ingénieur, une vidéo et toujours la source.\"",
  "'One news story per division, chosen every week: what happened, why it matters to an engineer, a video and always the source.'"),
 ('>Les sept pôles<', '>The seven divisions<'),
 ("listing('actu/deja-parus/', 2, 'Déjà parus', \"L'actu · Archives\",", "listing('actu/deja-parus/', 2, 'Past news', 'News · Archives',"),
 ('"Les articles qui ont déjà été à la une. Les plus récents en premier."', "'Articles that have already been featured. Most recent first.'"),
 (">Retour à l\\'actu<", '>Back to news<'),
]
for a, b in REPL:
    assert a in src, a
    src = src.replace(a, b)
src = src.replace("print('une ok :'", "print('une EN ok :'")
POLES_BLOCK = re.search(r'POLES = \{.*?\}\n', src, re.S).group(0)
new = POLES_BLOCK
for n, fr in [(1, 'Mécanique et structures'), (2, 'Énergie et procédés'), (3, 'Électricité et automatisme'), (4, 'Numérique et IA'),
              (5, 'Sécurité et HSE'), (6, 'Management, stratégie et veille'), (7, 'Architecture')]:
    new = new.replace(f"{n}: ('{fr}',", f"{n}: ('{POLES_EN[n]}',")
src = src.replace(POLES_BLOCK, new)
exec(compile(src, 'une_en', 'exec'), {'__D_EN__': D, '__name__': '__une_en__', '__file__': os.path.join(HERE, 'une.py')})

# l'article à la une sur les pages anglaises des pôles
SLUGS = {1: 'mecanique-et-structures', 2: 'energie-et-procedes', 3: 'electricite-et-automatisme', 4: 'numerique-et-ia',
         5: 'securite-et-hse', 6: 'management-strategie-et-veille', 7: 'architecture'}
for n, slug in SLUGS.items():
    f = f'public/en/poles/{slug}/index.html'
    if not os.path.isfile(f): continue
    s = open(f, encoding='utf-8').read()
    li = ''.join(f'<li><a href="/en/actu/{c["slug"]}/"><span class="d">Featured</span><span>{html.escape(c["titre"])}</span><span class="t">This week\'s news</span></a></li>'
                 for c in D['semaine'] if c['pole'] == n)
    s2 = re.sub(r'<li><a href="/en/actu/[^"]*/"><span class="d">Featured</span>.*?</li>', '', s, flags=re.S)
    s2 = s2.replace('<section class="cal"><h2>Articles in this division</h2><ol>', '<section class="cal"><h2>Articles in this division</h2><ol>' + li, 1)
    if s2 != s: open(f, 'w', encoding='utf-8').write(s2)
print('pôles EN : article à la une mis à jour')
