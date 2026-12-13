#!/usr/bin/env python3
"""Vérifie qu'une page anglaise a la même structure que la page française.
Usage : python3 outils/verif_en.py public/mecanique/index.html  (compare avec public/en/mecanique/index.html)"""
import sys, re
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.tags=[]; s.urls=[]
    def handle_starttag(s, t, a):
        s.tags.append(t)
        for k, v in a:
            if k in ('href', 'src') and v: s.urls.append(v)
for fr in sys.argv[1:]:
    en = fr.replace('public/', 'public/en/', 1)
    a, b = P(), P()
    a.feed(open(fr, encoding='utf-8').read()); b.feed(open(en, encoding='utf-8').read())
    ok = a.tags == b.tags and a.urls == b.urls
    print(('OK  ' if ok else 'DIFF') + ' ' + en, '' if ok else f'(balises {len(a.tags)} / {len(b.tags)}, adresses identiques : {a.urls == b.urls})')
