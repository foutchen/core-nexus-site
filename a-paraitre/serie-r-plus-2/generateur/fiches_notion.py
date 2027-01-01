# -*- coding: utf-8 -*-
"""Contenu des 16 fiches Notion (citation, image, texte, page). python3 fiches_notion.py <identifiant du commit des images> -> /tmp/fiches.json"""
import importlib.util, json, os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(ICI, '..'); sha = sys.argv[1]; sys.path.insert(0, os.path.join(SRC, '..', '..', 'outils')); sys.dont_write_bytecode = True
from donnees_poles import POLES
def mod(p):
    s = importlib.util.spec_from_file_location('m', p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
E = [mod(f'{SRC}/episodes/ep{n:02d}.py').EP for n in range(1, 17)]
S = {e[0]: e for e in mod(f'{SRC}/../../outils/serie_r2.py').EPISODES}; P = {n: nm for n, s, nm, c, t, d, _ in POLES}; TH = {7: 'Général', 1: 'Mécanique', 2: 'Procédés', 3: 'Électricité'}
TR = {'anglais': ", traduit de l'anglais", 'italien': ", traduit de l'italien", 'latin': ', traduit du latin'}
F = []
for e in E:
    n = e['num']; p = e['post']; _, slug, pole, t, q = S[n]; url = f'https://core-nexus-tkzi.onrender.com/serie-r-plus-2/{slug}/'; assert p['texte'].rstrip().endswith(url), n
    tr = TR.get(p['langue'], '') if p['traduit'] else ''
    cit = f"💬 _« {p['citation']} »_ — {p['auteur']}, {p['qualite']} ({p['source']}{tr})"
    if p['traduit'] and not tr: assert 'trad' in p['source'], n
    F.append(dict(n=n, titre=f"Série R+2 · Épisode {n} sur 16 : {e['titre']}", sujet=q, pole=P[pole], theme=TH[pole], auteur=p['auteur'], contenu=f'''<callout icon="🔒" color="blue_bg">
<b>Texte et image prêts. À ne pas publier avant que la page soit en ligne.</b>

Nouvelle série de 16 épisodes, maison « Le Claustra », plan 2. La date est à choisir par Thierry.
</callout>

## Post WhatsApp prêt à copier

Ordre d'envoi : 1. la citation ; 2. l'image ; 3. le texte.

### 1. Citation d'ouverture

```txt
{cit}
```

### 2. Image illustrative

![Image du post, épisode {n}](https://raw.githubusercontent.com/foutchen/core-nexus-site/{sha}/a-paraitre/serie-r-plus-2/posts/ep{n:02d}.png)

### 3. Texte

```txt
{p['texte']}
```

## La page du site

Adresse, une fois la page en ligne : {url}

<b>Question de l'épisode :</b> {q}

<b>Pôle :</b> {P[pole]}'''))
json.dump(F, open('/tmp/fiches.json', 'w'), ensure_ascii=False, indent=1)
