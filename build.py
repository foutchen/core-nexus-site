import os, re, html, shutil, cairosvg
BASE = "https://core-nexus-tkzi.onrender.com"
OUT = "public"
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
INK, BG, SEC, ACC, G1, G2 = "#111418", "#EEF1F3", "#45505B", "#8A6200", "#E2E7EB", "#D3DAE0"
PAGES = [
 ("mecanique", "../site/meca.html", "Mécanique", "Mécanique : la fatigue des métaux, le Comet et vos retours d'expérience, expliqués simplement."),
 ("electricite", "../site/elec.html", "Électricité", "Électricité : le triphasé, le cos φ, les grands black-out et vos retours d'expérience, expliqués simplement."),
 ("informatique", "../site/info.html", "Informatique", "Informatique : l'automatisme, la cybersécurité industrielle et les bugs célèbres, expliqués simplement."),
 ("procedes", "../site/proc.html", "Procédés", "Procédés : la raffinerie, les P&ID et les accidents industriels célèbres, expliqués simplement."),
]
ART = ("veille-fin-2026", "Veille industrielle : les innovations de fin 2026",
       "Cinq innovations de fin 2026 expliquées simplement : puits pilotés à l'électricité, robots en usine, petits réacteurs, énergie des vagues, impression 3D.")
shutil.copy("../logo_240.png", f"{OUT}/logo.png")
os.makedirs(f"{OUT}/fonts")
for f in ["Fredoka-400","Fredoka-500","Fredoka-600","Fredoka-700","Kalam-400"]:
    shutil.copy(os.path.expanduser(f"~/.local/share/fonts/{f}.ttf"), f"{OUT}/fonts/{f}.ttf")
PREVIEW = os.environ.get("PREVIEW") == "1"
JOIN_URL = os.environ.get("JOIN_URL", "https://chat.whatsapp.com/H6y0mu3HgSd5MqufIbWA4s")
HARMO = """<style>
@font-face{font-family:Fredoka;src:url(../fonts/Fredoka-400.ttf);font-weight:400}@font-face{font-family:Fredoka;src:url(../fonts/Fredoka-600.ttf);font-weight:600 800}
:root,:root[data-theme=dark]{color-scheme:light;--t:TCOL;--on:#fff;--bg:#fff;--card:TTINT}
body{font-family:Fredoka,system-ui,sans-serif}
header.band{background-color:#111418;background-image:linear-gradient(rgba(255,255,255,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.06) 1px,transparent 1px);background-size:24px 24px;--t:THEAD;--on:#EEF1F3}
header.band .art{background:#EEF1F3;color:#111418;--on:#111418;--t:TCOL}
h1,h2,h3,.week h2,article h3{font-weight:600}
.cnbar{display:flex;align-items:center;gap:12px;padding:12px max(5vw,16px);background:#EEF1F3;border-bottom:2px solid #111418;font:600 17px Fredoka,sans-serif}
.cnbar a{color:#111418;text-decoration:none;display:flex;align-items:center;gap:10px}.cnbar img{width:34px;height:34px;border-radius:50%}
.cnbar .j{margin-left:auto;background:#111418;color:#fff;padding:9px 16px;border-radius:999px;font-size:15px}
</style>"""
BAR = '<div class="cnbar"><a href="../"><img src="../logo.png" alt="">Core &amp; Nexus</a><a class="j" href="../#rejoindre">Rejoindre le groupe</a></div>'


def og_png(path, kicker, title):
    lines, cur = [], ""
    for w in title.split():
        if len(cur + " " + w) > 24: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    lines.append(cur); lines = lines[:3]
    fs = 84 if len(lines) == 1 else 70
    y0 = 330 - (len(lines)-1)*fs*0.55
    t = "".join(f'<text x="80" y="{y0+i*fs*1.12:.0f}" font-family="Fredoka Light, Fredoka" font-weight="600" font-size="{fs}" fill="{INK}">{html.escape(l)}</text>' for i,l in enumerate(lines))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="630" viewBox="0 0 1200 630">
<defs><pattern id="a" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{G1}"/></pattern>
<pattern id="b" width="120" height="120" patternUnits="userSpaceOnUse"><path d="M120 0H0V120" fill="none" stroke="{G2}" stroke-width="1.4"/></pattern></defs>
<rect width="1200" height="630" fill="{BG}"/><rect width="1200" height="630" fill="url(#a)"/><rect width="1200" height="630" fill="url(#b)"/>
<rect x="28" y="28" width="1144" height="574" fill="none" stroke="{INK}" stroke-opacity=".55" stroke-width="2.6" stroke-dasharray="2 9" stroke-linecap="round"/>
<image x="80" y="66" width="76" height="76" xlink:href="file://{os.path.abspath('../logo_240.png')}"/>
<text x="176" y="104" font-family="Fredoka Light, Fredoka" font-weight="700" font-size="34" fill="{INK}">Core &amp; Nexus</text>
<text x="176" y="134" font-family="Fredoka Light, Fredoka" font-weight="600" font-size="18" letter-spacing="2" fill="{SEC}">ENGINEERING COMMUNITY</text>
<text x="80" y="{y0-fs*0.95:.0f}" font-family="Fredoka Light, Fredoka" font-weight="600" font-size="28" letter-spacing="3" fill="{ACC}">{html.escape(kicker.upper())}</text>
{t}
<path d="M80 540H1120" stroke="#C3CBD2" stroke-width="2"/>
<text x="80" y="580" font-family="Fredoka Light, Fredoka" font-weight="500" font-size="26" fill="{SEC}">L'ingénierie expliquée simplement</text>
</svg>'''
    cairosvg.svg2png(bytestring=svg.encode(), write_to=path, unsafe=True)

def meta(slug, title, desc, img):
    url = f"{BASE}/{slug}/" if slug else f"{BASE}/"
    e = lambda s: html.escape(s, quote=True)
    return (f'<meta name="description" content="{e(desc)}">\n<link rel="icon" href="/logo.png">\n'
            f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="Core &amp; Nexus">\n'
            f'<meta property="og:locale" content="fr_FR">\n<meta property="og:title" content="{e(title)}">\n'
            f'<meta property="og:description" content="{e(desc)}">\n<meta property="og:url" content="{url}">\n'
            f'<meta property="og:image" content="{BASE}/{img}">\n<meta property="og:image:width" content="1200">\n'
            f'<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="{e(title)}">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n')

for slug, src, name, desc in PAGES:
    os.makedirs(f"{OUT}/{slug}")
    og_png(f"{OUT}/{slug}/apercu.png", "Comprendre simplement", name)
    h = open(src, encoding="utf-8").read()
    h = re.sub(r'<meta name="claude:search"[^>]*>\n?', '', h)
    h = h.replace('<meta name="viewport"', meta(slug, f"{name} · Core & Nexus", desc, f"{slug}/apercu.png") + '<meta name="viewport"', 1)
    col, tint = {"mecanique":("#2F5D8A","#E3ECF5"),"electricite":("#8A6200","#F4EAD0"),"informatique":("#2E7D6B","#DDEFEA"),"procedes":("#A2492F","#F6E2DB")}[slug]
    head = {"mecanique":"#8FB1D3","electricite":"#C99A2E","informatique":"#7CC0AE","procedes":"#D99A82"}[slug]
    h = h.replace("</head>", HARMO.replace("TCOL", col).replace("TTINT", tint).replace("THEAD", head) + "</head>", 1).replace("<body>", "<body>" + BAR, 1)
    open(f"{OUT}/{slug}/index.html", "w", encoding="utf-8").write(h)

# article
slug, title, desc = ART
os.makedirs(f"{OUT}/{slug}")
og_png(f"{OUT}/{slug}/apercu.png", "Veille industrielle", "Les innovations de fin 2026")
body = open("art_body.html", encoding="utf-8").read()
body = re.sub(r' · <span data-atom="mention"[^<]*</span>', ' · Core &amp; Nexus', body)
CSS = f"""*{{box-sizing:border-box}}body{{margin:0;background:{BG};color:{INK};font:17px/1.65 Fredoka,system-ui,sans-serif;
background-image:linear-gradient({G1} 1px,transparent 1px),linear-gradient(90deg,{G1} 1px,transparent 1px);background-size:24px 24px}}
main{{max-width:820px;margin:0 auto;padding:28px 18px 60px}}header.top{{display:flex;align-items:center;gap:12px;margin-bottom:24px}}
header.top img{{width:48px;height:48px;border-radius:50%}}header.top a{{color:{INK};text-decoration:none;font-weight:700;font-size:20px}}
h1{{font-size:clamp(30px,5vw,44px);line-height:1.1}}h2{{margin-top:34px;border-bottom:3px solid {ACC};display:inline-block}}
a{{color:{ACC}}}table{{border-collapse:collapse;width:100%;background:#fff}}td,th{{border:1px solid #C3CBD2;padding:8px;text-align:left;vertical-align:top}}
pre{{white-space:pre-wrap;background:#fff;border:2px dashed #9AA5AF;padding:14px;border-radius:10px;font:15px/1.5 ui-monospace,monospace}}
.card{{display:block;background:#fff;border:2px solid {INK};border-radius:14px;padding:16px 18px;margin:12px 0;color:{INK};text-decoration:none}}
.card b{{font-size:21px}}.card span{{display:block;color:{SEC}}}footer{{margin-top:40px;color:{SEC};font-size:15px}}"""
def page(slug, title, desc, img, inner):
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{html.escape(title)}</title>
{meta(slug, title, desc, img)}<meta name="viewport" content="width=device-width, initial-scale=1">
<style>{CSS}</style></head><body><main><header class="top"><img src="/logo.png" alt=""><a href="/">Core &amp; Nexus</a></header>
{inner}<footer>Core &amp; Nexus · Engineering Community · Une communauté dédiée à la collaboration, au partage de connaissances et à l'innovation.</footer></main></body></html>"""
open(f"{OUT}/{slug}/index.html","w",encoding="utf-8").write(page(slug, title + " · Core & Nexus", desc, f"{slug}/apercu.png", body))


# rubriques en préparation
from rubriques import R as RUBS, POLE_OF, POLES
RCSS = """@font-face{font-family:Fredoka;src:url(../fonts/Fredoka-400.ttf);font-weight:400}@font-face{font-family:Fredoka;src:url(../fonts/Fredoka-600.ttf);font-weight:600}
*{box-sizing:border-box}body{margin:0;background:#fff;color:#111418;font:17px/1.6 Fredoka,system-ui,sans-serif}
.cnbar{display:flex;align-items:center;gap:12px;padding:12px max(5vw,16px);background:#EEF1F3;border-bottom:2px solid #111418;font-weight:600}
.cnbar a{color:#111418;text-decoration:none;display:flex;align-items:center;gap:10px}.cnbar img{width:34px;height:34px;border-radius:50%}
.cnbar .j{margin-left:auto;background:#111418;color:#fff;padding:9px 16px;border-radius:999px;font-size:15px}
header{background:#111418;color:#EEF1F3;background-image:linear-gradient(rgba(255,255,255,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.06) 1px,transparent 1px);background-size:24px 24px;padding:clamp(40px,7vw,90px) max(5vw,16px)}
.w{max-width:900px;margin:0 auto}.ic{width:84px;height:84px;border-radius:20px;background:var(--ct);display:grid;place-items:center;margin-bottom:22px}
.ic svg{width:50px;height:50px;fill:none;stroke:var(--c);stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}.ic .f{fill:var(--c)}
.k{display:inline-block;font-weight:600;font-size:13px;letter-spacing:.1em;text-transform:uppercase;padding:5px 12px;border-radius:999px;background:var(--ct);color:var(--c)}
h1{font-weight:600;font-size:clamp(36px,6vw,60px);line-height:1.05;margin:16px 0 14px}header p{font-size:20px;color:#C9D0D7;margin:0;max-width:34em}
main{padding:clamp(36px,6vw,70px) max(5vw,16px)}h2{font-weight:600;font-size:28px;margin:0 0 16px}
ul{list-style:none;padding:0;margin:0 0 34px;display:grid;gap:10px}li{display:flex;gap:12px;align-items:center;background:var(--ct);border-radius:14px;padding:14px 16px;font-weight:500}
li::before{content:"";flex:none;width:10px;height:10px;border-radius:50%;background:var(--c)}
.note{color:#45505B}.b{display:inline-flex;margin:8px 12px 0 0;padding:14px 22px;border-radius:999px;border:2px solid #111418;text-decoration:none;font-weight:600;color:#111418}
.b.i{background:#111418;color:#fff}.b:hover{border-color:var(--c)}"""
for s_, n_, c_, t_, d_, subj, ic in RUBS:
    os.makedirs(f"{OUT}/{s_}")
    og_png(f"{OUT}/{s_}/apercu.png", "Bientôt", n_)
    li = "".join(f"<li>{html.escape(x)}</li>" for x in subj)
    extra = '<h2>Déjà en ligne</h2><p><a class="b" href="../veille-fin-2026/">Les innovations de fin 2026</a></p>' if s_ == "veille" else ""
    pg = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{html.escape(n_)} · Core &amp; Nexus</title>
{meta(s_, n_ + " · Core & Nexus", d_ + " Rubrique en préparation.", f"{s_}/apercu.png")}<meta name="viewport" content="width=device-width, initial-scale=1">
<style>:root{{--c:{c_};--ct:{t_}}}{RCSS}</style></head><body>
<div class="cnbar"><a href="../"><img src="../logo.png" alt="">Core &amp; Nexus</a><a class="j" href="../#rejoindre">Rejoindre le groupe</a></div>
<header><div class="w"><div class="ic"><svg viewBox="0 0 48 48">{ic}</svg></div><span class="k">Pôle {POLES[POLE_OF[s_]][0]} · {"Rubrique ouverte" if s_ == "veille" else "Rubrique en préparation"}</span><h1>{html.escape(n_)}</h1><p>{html.escape(d_)}</p></div></header>
<main><div class="w"><h2>Les sujets envisagés</h2><ul>{li}</ul>
{extra}<p class="note">Cette rubrique ouvrira bientôt dans le groupe. Vous avez un sujet ou un retour d'expérience à proposer ? Partagez-le dans le groupe WhatsApp.</p>
<a class="b i" href="../#rejoindre">Rejoindre le groupe</a><a class="b" href="../">Retour à l'accueil</a></div></main>
</body></html>"""
    open(f"{OUT}/{s_}/index.html", "w", encoding="utf-8").write(pg)
# home
og_png(f"{OUT}/apercu.png", "Engineering Community", "L'ingénierie expliquée simplement")
home = open("home_tpl.html", encoding="utf-8").read()
home = home.replace("<!--META-->", meta("", "Core & Nexus · L'ingénierie expliquée simplement",
  "Communauté d'ingénieurs et de professionnels de l'industrie : concepts, études de cas et veille technique expliqués simplement.", "apercu.png").rstrip())
if JOIN_URL:
    home = home.replace('id="joinbtn" href="#rejoindre"', f'id="joinbtn" href="{html.escape(JOIN_URL, quote=True)}" target="_blank" rel="noopener"')
    home = home.replace('<a class="btn btn-ink" href="#rejoindre">Rejoindre le groupe WhatsApp', f'<a class="btn btn-ink" href="{html.escape(JOIN_URL, quote=True)}" target="_blank" rel="noopener">Rejoindre le groupe WhatsApp', 1)
    home = home.replace("<!--JOINNOTE-->", "")
else:
    home = home.replace("<!--JOINNOTE-->", '<p class="tiny">Lien d\'invitation à ajouter avant la mise en ligne.</p>' if PREVIEW else "")
if PREVIEW:
    for sl in ["mecanique", "electricite", "informatique", "procedes", "veille-fin-2026"] + [r[0] for r in RUBS]:
        home = home.replace(f'href="{sl}/', f'href="{sl}/index.html')
open(f"{OUT}/index.html","w",encoding="utf-8").write(home)
open(f"{OUT}/robots.txt","w").write("User-agent: *\nAllow: /\n")
print("ok")
