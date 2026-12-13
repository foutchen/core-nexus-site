#!/usr/bin/env python3
"""Version anglaise du site : à lancer après la traduction d'une page (voir outils/TRADUCTION-EN.md), puis lancer outils/menu.py.
Pour chaque page public/en/<chemin>/index.html :
  - adapte les adresses : un lien vers une page mène à sa version anglaise si elle existe, sinon à la page française ;
    une image, une police ou un fichier reste le fichier français (adresse absolue), sauf s'il existe une version sous /en/ ;
  - met lang="en", og:locale en_GB, og:url en /en/… ;
  - ajoute dans l'en-tête des deux versions (française et anglaise) les liens hreflang qui relient les deux langues.
Peut être relancé sans risque."""
import os, re, glob
from urllib.parse import urljoin, urlsplit
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
os.chdir(ROOT)
BASE = "https://core-nexus-tkzi.onrender.com"

def page_exists(path):  # path absolu côté site, ex. /mecanique/
    p = 'public' + path
    return os.path.isfile(p) or os.path.isfile(os.path.join(p, 'index.html'))

def is_page(path):
    last = path.rstrip('/').rsplit('/', 1)[-1]
    return path.endswith('/') or path.endswith('.html') or '.' not in last

def fix(val, fr_dir):
    v = val.strip()
    if not v or v.startswith(('#', 'http:', 'https:', 'mailto:', 'tel:', 'data:', 'javascript:', '//')):
        return val
    if v.startswith('/en/') or v == '/en' or any(ch in v for ch in "'+{}$<>\\ "):
        return val
    u = urlsplit(urljoin('https://x' + fr_dir, v))
    path, frag, q = u.path, ('#' + u.fragment if u.fragment else ''), ('?' + u.query if u.query else '')
    if is_page(path):
        if not path.endswith('/') and not path.endswith('.html'): path += '/'
        en = '/en' + path
        return (en if page_exists(en) else path) + q + frag
    en = '/en' + path
    return (en if os.path.isfile('public' + en) else path) + q + frag

def hreflang(rel):
    fr, en = f'{BASE}/{rel}', f'{BASE}/en/{rel}'
    return (f'<!--HREFLANG--><link rel="alternate" hreflang="fr" href="{fr}"><link rel="alternate" hreflang="en" href="{en}">'
            f'<link rel="alternate" hreflang="x-default" href="{fr}"><!--/HREFLANG-->')

def put_hreflang(s, rel):
    tag = hreflang(rel)
    if '<!--HREFLANG-->' in s:
        return re.sub(r'<!--HREFLANG-->.*?<!--/HREFLANG-->', lambda m: tag, s, flags=re.S)
    return s.replace('</head>', tag + '</head>', 1)

n = 0
for enf in sorted(glob.glob('public/en/**/index.html', recursive=True)):
    rel = os.path.relpath(os.path.dirname(enf), 'public/en').replace(os.sep, '/')
    rel = '' if rel == '.' else rel + '/'
    frf = 'public/' + rel + 'index.html'
    fr_dir = '/' + rel
    s = open(enf, encoding='utf-8').read()
    s = re.sub(r'(\s(?:href|src|poster)=")([^"]*)(")', lambda m: m.group(1) + fix(m.group(2), fr_dir) + m.group(3), s)
    s = re.sub(r"(\s(?:href|src)=')([^']*)(')", lambda m: m.group(1) + fix(m.group(2), fr_dir) + m.group(3), s)
    s = re.sub(r'url\((["\']?)([^)"\']+)\1\)', lambda m: 'url(' + m.group(1) + fix(m.group(2), fr_dir) + m.group(1) + ')', s)
    s = re.sub(r'<html lang="[^"]*"', '<html lang="en"', s, count=1)
    s = re.sub(r'<meta property="og:locale" content="[^"]*">', '<meta property="og:locale" content="en_GB">', s)
    s = re.sub(r'<meta property="og:url" content="' + re.escape(BASE) + r'/(?!en/)', f'<meta property="og:url" content="{BASE}/en/', s)
    if os.path.isfile(frf):
        s = put_hreflang(s, rel)
        fs = open(frf, encoding='utf-8').read()
        fs2 = put_hreflang(fs, rel)
        if fs2 != fs: open(frf, 'w', encoding='utf-8').write(fs2)
    open(enf, 'w', encoding='utf-8').write(s); n += 1
print('pages anglaises traitées :', n)
