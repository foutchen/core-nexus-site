#!/usr/bin/env python3
"""Études de cas « Projets » : génère /projets/ (la liste) et /projets/<projet>/ en français et en anglais.
Textes : outils/donnees_projets.py. Étapes, chiffres et images : outils/projets_etapes.json. Calculs : public/projets/projets.js.
Le style vient de la page genie-civil/template-offshore. Règle : aucun client ni nom de plateforme sur ces pages.
Ensuite, lancer dans l'ordre : outils/en.py, outils/menu.py, outils/vivant.py. Peut être relancé sans risque."""
import os, re, json, html, hashlib, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.dirname(HERE)); sys.path.insert(0, HERE)
from PIL import Image
from donnees_projets import P, C
BASE = 'https://core-nexus-tkzi.onrender.com'
E = json.load(open('outils/projets_etapes.json', encoding='utf-8'))
MOD = open('public/genie-civil/template-offshore/index.html', encoding='utf-8').read()
CSS = re.search(r'<style>(.*?)</style>', MOD, re.S).group(1)
CSS += """
/* projets */
.chif ul.c4{grid-template-columns:repeat(4,minmax(0,1fr))}.chif ul.c3{grid-template-columns:repeat(3,minmax(0,1fr))}@media(max-width:820px){.chif ul.c4,.chif ul.c3{grid-template-columns:repeat(2,minmax(0,1fr))}}
.et img{aspect-ratio:4/3}.et img.pl{object-fit:contain;background:#fff;padding:8px}.et .f{color:#F0CE7E;font-weight:500;margin-top:8px}.et p+p{margin-top:8px}
@media(min-width:981px){.et.n4{grid-template-columns:repeat(4,minmax(0,1fr))}}.hero.t .ph img{object-position:50% 50%}.panel svg{max-height:640px}
.pjs{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}@media(max-width:980px){.pjs{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:600px){.pjs{grid-template-columns:minmax(0,1fr)}}
.pjs a{display:block;height:100%;text-decoration:none;background:#fff;border:2px solid var(--ink);border-radius:20px;overflow:hidden;transition:background .2s}.pjs a:hover{background:var(--gt)}.pjs img{width:100%;aspect-ratio:16/10;object-fit:cover;border-bottom:2px solid var(--ink)}.pjs div{padding:16px 18px 20px}.pjs h2,.pjs h3{font-size:23px;line-height:1.15;margin-bottom:8px}.pjs p{margin:0;color:var(--sec);font-size:16.5px;line-height:1.45}.tete{padding:clamp(100px,14vh,150px) 0 clamp(28px,5vh,52px)}.tete h1{font-size:clamp(42px,6vw,80px);max-width:12em}.tete .lede{color:var(--sec)}
"""
V = hashlib.md5(open('public/projets/projets.js', 'rb').read()).hexdigest()[:8]
e = lambda s: html.escape(s, quote=False).replace('"', '&quot;')
T = [dict(cas="Étude de cas", theme="Génie civil et structures", tous="Tous les projets", essai="Faire l'essai", etapes="Voir les étapes", cred="Rendu 3D de Thierry.", dem="La démarche", demh="Étape par étape.", demp="Un vrai projet, raconté simplement. Les images viennent de la maquette 3D ou des plans, sans leur cartouche.",
  calc="À vous d'essayer", hyp="Les hypothèses de ce calcul", ret="À retenir", reth="Trois idées à garder.", cc="Concept clé", av="À vous", rep="Répondre dans le groupe", pole="Le pôle Mécanique et structures", src="Sources", lim="Ce que cette page ne dit pas",
  s1="<b>Étude de Thierry</b>, ingénieur piping et structures : maquette 3D, plans et calculs du projet.", s2="<b>Le petit calcul de la page</b> : formules de cours, avec les hypothèses écrites sous le dessin.",
  limt="Le client et le site ne sont pas nommés, et les plans complets ne sont pas publiés. Le petit calcul sert à comprendre le principe, jamais à dimensionner un ouvrage.", autres="D'autres projets", dessin="Dessin du calcul, qui change avec les réglages",
  ht="Des projets réels, expliqués simplement", hh="Neuf projets,<br>neuf essais", hl="Une cage pour un transformateur, un toit qui veut s'envoler, un tuyau au soleil. Chaque page raconte un vrai projet et vous laisse régler un petit calcul.", hd="Neuf projets d'ingénierie expliqués en images, avec un petit calcul à régler sur chaque page.", tpl=("À 36 mètres sous l'eau", "Un template offshore : le film de la démarche, une vague à régler et un goujon à serrer.")),
 dict(cas="Case study", theme="Civil and structural engineering", tous="All projects", essai="Try it", etapes="See the steps", cred="3D render by Thierry.", dem="The approach", demh="Step by step.", demp="A real project, told simply. The images come from the 3D model or the drawings, without their title block.",
  calc="Your turn to try", hyp="The assumptions behind this calculation", ret="Takeaways", reth="Three ideas to keep.", cc="Key concept", av="Your turn", rep="Answer in the group", pole="The Mechanics and structures division", src="Sources", lim="What this page does not say",
  s1="<b>Study by Thierry</b>, piping and structural engineer: 3D model, drawings and analysis for the project.", s2="<b>The small calculation on this page</b>: textbook formulas, with the assumptions written under the drawing.",
  limt="The client and the site are not named, and the full drawings are not published. The small calculation is for understanding the principle, never for design.", autres="More projects", dessin="Drawing of the calculation, which changes with the settings",
  ht="Real projects, simply explained", hh="Nine projects,<br>nine things to try", hl="A cage for a transformer, a roof that wants to fly, a pipe in the sun. Each page tells a real project and lets you adjust a small calculation.", hd="Nine engineering projects explained in pictures, with a small calculation to adjust on each page.", tpl=("36 metres under water", "An offshore template: the film of the approach, a wave to adjust and a stud to tighten."))]

def concept(k, L):
    f = f"public/{'en/' if L else ''}concepts/{C[k]}/index.html"
    s = open(f, encoding='utf-8').read()
    h = re.sub(r'<[^>]+>', '', re.search(r'<h1>(.*?)</h1>', s, re.S).group(1)).strip()
    d = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    d = re.split(r'(?<=[.?!])\s', d)[0]
    return f'<a class="cp" href="/concepts/{C[k]}/"><em>{T[L]["cc"]}</em><b>{h}</b><span>{d}</span></a>'

def dim(f): return Image.open('public/projets/img/' + f).size
def img(f, alt='', x='loading="lazy" decoding="async"'):
    w, h = dim(f); return f'<img src="/projets/img/{f}" width="{w}" height="{h}" alt="{e(alt)}" {x}>'

def tete(L, u, titre, desc, og):
    ti, de = e(titre), e(desc)
    return (f'<!DOCTYPE html>\n<html lang="{"en" if L else "fr"}"><head><meta charset="utf-8">\n<title>{ti} · Core &amp; Nexus</title>\n<meta name="description" content="{de}">\n'
      f'<meta property="og:url" content="{BASE}{"/en" if L else ""}{u}"><meta property="og:locale" content="{"en_GB" if L else "fr_FR"}"><meta property="og:image" content="{BASE}/projets/img/{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta property="og:type" content="article"><meta property="og:site_name" content="Core &amp; Nexus"><meta property="og:title" content="{ti}"><meta property="og:description" content="{de}">\n'
      f'<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#111418"><link rel="icon" href="/logo.png">\n<style>{CSS}</style></head>\n<body>\n')

def carte(p, L, h='h3'):
    return f'<li><a href="/projets/{p["slug"]}/">{img("h-" + p["slug"] + "-s.webp")}<div><{h}>{p["h1"][L].replace("<br>", " ")}</{h}><p>{e(p["court"][L])}</p></div></a></li>'

def page(i, p, L):
    t, d = T[L], E[p['slug']]; g = 'en' if L else 'fr'; u = f'/projets/{p["slug"]}/'
    m = ''.join(f'<li><b>{e(a[g][0])}</b><span>{e(a[g][1])}</span></li>' for a in d['chiffres'])
    st = ''.join(f'<li><img class="pl" src="/projets/img/{s["img"]}" width="{dim(s["img"])[0]}" height="{dim(s["img"])[1]}" alt="" loading="lazy" decoding="async">'.replace('class="pl" ', '' if s['img'].startswith('m-') else 'class="pl" ') +
        f'<h3>{e(s[g][0])}</h3><p>{e(s[g][1])}</p><p>{e(s[g][2])}</p><p class="f">{e(s[g][3])}</p></li>' for s in d['etapes'])
    nom, regl, ct, ci, ch = p['calc']
    ctl = ''.join(f'<div class="ctl"><label for="c-{r[0]}">{e(r[1 + L])} <output for="c-{r[0]}"></output></label><input id="c-{r[0]}" name="{r[0]}" type="range" min="{r[3]}" max="{r[4]}" step="{r[5]}" value="{r[6]}" data-u="{r[7]}"></div>' for r in regl)
    aut = ''.join(carte(P[(i + k) % len(P)], L) for k in (1, 2, 3))
    return tete(L, u, p['titre'][L], p['lede'][L], f'h-{p["slug"]}-og.jpg') + f'''<header class="hero t">
 <div class="ph">{img("h-" + p["slug"] + ".webp", ("3D render: " if L else "Rendu 3D : ") + d['alt'][g], 'fetchpriority="high"')}</div>
 <div class="wrap"><div class="tx"><p class="kick"><a href="/projets/">{t["tous"]}</a> · {t["cas"]}</p>
  <h1>{p["h1"][L]}</h1>
  <p class="lede">{e(p["lede"][L])}</p>
  <p class="bt"><a class="b1" href="#essai">{t["essai"]}</a><a class="b2" href="#etapes">{t["etapes"]}</a></p></div></div>
 <p class="cred">{t["cred"]}</p>
</header>
<main>
<section class="chif"><div class="wrap"><ul class="c{len(d["chiffres"])}">{m}</ul></div></section>

<section class="blk grid" id="essai"><div class="wrap">
 <div class="hd"><div><p class="kick">{t["calc"]}</p><h2>{e(ct[L])}</h2></div><p>{e(ci[L])}</p></div>
 <div class="cg" data-calc="{nom}"><div class="panel"><svg viewBox="0 0 1000 700" role="img" aria-label="{t["dessin"]}"></svg></div>
 <div class="side">{ctl}
  <div class="read"><div></div><div class="o"></div></div>
  <p class="verdict" aria-live="polite"></p>
 </div></div>
 <details class="hyd"><summary>{t["hyp"]}</summary><p>{e(ch[L])}</p></details>
</div></section>

<section class="blk dark" id="etapes"><div class="wrap">
 <div class="hd"><div><p class="kick">{t["dem"]}</p><h2>{t["demh"]}</h2></div><p>{t["demp"]}</p></div>
 <ol class="et n{len(d["etapes"])}">{st}</ol>
</div></section>

<section class="blk" id="retenir"><div class="wrap">
 <p class="kick">{t["ret"]}</p><h2>{t["reth"]}</h2>
 <ol class="ret">{"".join(f"<li>{e(x)}</li>" for x in p["ret"][L])}</ol>
 <div class="cps">{"".join(concept(k, L) for k in p["cc"])}</div>
</div></section>

<section class="blk dark" id="question"><div class="wrap"><p class="kick">{t["av"]}</p><p class="ask">{e(p["q"][L])}</p>
 <p class="bt"><a class="b1" href="https://chat.whatsapp.com/H6y0mu3HgSd5MqufIbWA4s">{t["rep"]}</a><a class="b2" href="/poles/mecanique-et-structures/">{t["pole"]}</a></p></div></section>

<section class="blk grid"><div class="wrap"><div class="hd"><div><p class="kick">{t["autres"]}</p></div></div><ul class="pjs">{aut}</ul></div></section>
</main>
<footer class="ft"><div class="wrap"><h2>{t["src"]}</h2><ol><li>{t["s1"]}</li><li>{t["s2"]}</li></ol>
<h2>{t["lim"]}</h2><p>{t["limt"]}</p>
</div></footer>
<script src="/projets/projets.js?v={V}" defer></script>
</body></html>
'''

def liste(L):
    t = T[L]
    tpl = f'<li><a href="/genie-civil/template-offshore/"><img src="/genie-civil/template-offshore/apercu.jpg" width="1200" height="630" alt="" loading="lazy" decoding="async"><div><h2>{t["tpl"][0]}</h2><p>{t["tpl"][1]}</p></div></a></li>'
    return tete(L, '/projets/', t['ht'], t['hd'], 'h-forage-og.jpg') + f'''<main class="grid"><div class="wrap"><header class="tete"><p class="kick">{t["cas"]}</p><h1>{t["hh"]}</h1><p class="lede">{t["hl"]}</p></header>
<ul class="pjs">{"".join(carte(p, L, "h2") for p in P)}{tpl}</ul></div><div class="blk" style="border:0;padding-top:0"></div></main>
<footer class="ft"><div class="wrap"><h2>{t["lim"]}</h2><p>{t["limt"]}</p></div></footer>
</body></html>
'''

def ecrire(L, u, s):
    d = f"public/{'en/' if L else ''}{u}"; os.makedirs(d, exist_ok=True); open(d + '/index.html', 'w', encoding='utf-8').write(s)
for L in (0, 1):
    ecrire(L, 'projets', liste(L))
    for i, p in enumerate(P): ecrire(L, 'projets/' + p['slug'], page(i, p, L))
tout = ''.join(open(f'public/{x}projets/{p["slug"]}/index.html', encoding='utf-8').read() for x in ('', 'en/') for p in P) + json.dumps(E, ensure_ascii=False)
for mot in 'PERENCO,Perenco,Total,TEPC,GNCAC,Mwafi,Yombo,Likouf,Djeno,Alima,Romeo,Victor,Emeraude,Émeraude,Novembre,Engilog,Draw Concept,Ponticelli,SOCAPALM,OGP,MEDIOR,BTDC,Icam,ICAM,Inde,consul,LIF1'.split(','):
    if re.search(r'\b' + mot + r'\b', tout): print('ATTENTION, nom à retirer :', mot)
print('OK', 2 * len(P) + 2, 'pages')
