import sys, os
sys.path.insert(0,'/tmp/nxr')
from render import *
F='/home/user/core-nexus-site/public/fonts/'
OUT='/tmp/nxr/out'; os.makedirs(OUT,exist_ok=True)
INK='#111418'; SEC='#45505B'; MUS='#8A6200'; PAPER='#EEF1F3'
POLES=[
 ('01','Mécanique et structures','#2F5D8A','#E3ECF5','mecanique-structures'),
 ('02','Énergie et procédés','#A2492F','#F6E2DB','energie-procedes'),
 ('03','Électricité et automatisme','#8A6200','#F4EAD0','electricite-automatisme'),
 ('04','Numérique et IA','#2E7D6B','#DDEFEA','numerique-ia'),
 ('05','Sécurité et HSE','#6E6A1F','#EEEDD8','securite-hse'),
 ('06','Management, stratégie et veille','#6B4C8A','#ECE5F2','management-strategie-veille'),
]
GEAR='<path d="M36.69 21.16 L42.81 21.35 L42.81 26.65 L36.69 26.84 L34.98 30.96 L39.18 35.43 L35.43 39.18 L30.96 34.98 L26.84 36.69 L26.65 42.81 L21.35 42.81 L21.16 36.69 L17.04 34.98 L12.57 39.18 L8.82 35.43 L13.02 30.96 L11.31 26.84 L5.19 26.65 L5.19 21.35 L11.31 21.16 L13.02 17.04 L8.82 12.57 L12.57 8.82 L17.04 13.02 L21.16 11.31 L21.35 5.19 L26.65 5.19 L26.84 11.31 L30.96 13.02 L35.43 8.82 L39.18 12.57 L34.98 17.04Z"/><circle cx="24" cy="24" r="6"/>'
BOLT='<path d="M27 4L11 27h11l-3 17 18-25H26Z"/>'
INFO='<rect x="6" y="9" width="36" height="24" rx="3"/><path d="M18 41h12M24 33v8M17 17l-4 4 4 4M31 17l4 4-4 4M26 15l-4 12"/>'
PROC='<path d="M17 42V12a7 7 0 0 1 14 0v30M17 20h14M17 28h14M17 36h14M31 16h8v6M9 42h30"/>'
CHIP='<rect x="14" y="14" width="20" height="20" rx="4"/><path d="M19 8v6M29 8v6M19 34v6M29 34v6M8 19h6M8 29h6M34 19h6M34 29h6"/><circle cx="24" cy="24" r="3" class="f"/>'
HELM='<path d="M8 34h32M10 34a14 14 0 0 1 28 0"/><path d="M20 21v-6h8v6"/><path d="M6 38h36"/>'
TARGET='<circle cx="24" cy="24" r="18"/><circle cx="24" cy="24" r="10"/><circle cx="24" cy="24" r="3" class="f"/><path d="M24 24l14-14M33 9h5v5"/>'
POLE_ICON=[GEAR,PROC,BOLT,CHIP,HELM,TARGET]
import re
def site_icon(slug):
    s=open(f'/home/user/core-nexus-site/public/{slug}/index.html').read()
    return re.search(r'<svg[^>]*viewBox="0 0 48 48"[^>]*>(.*?)</svg>',s,re.S).group(1)
THEMES=[ # slug, title, pole idx, svg
 ('mecanique','Mécanique',0,GEAR),('genie-civil','Génie civil et structures',0,site_icon('genie-civil')),('materiaux','Matériaux et corrosion',0,site_icon('materiaux')),
 ('procedes','Procédés',1,PROC),('thermodynamique','Thermodynamique',1,site_icon('thermodynamique')),('energies','Énergies et transition',1,site_icon('energies')),
 ('electricite','Électricité',2,BOLT),('instrumentation','Instrumentation et automatisme',2,site_icon('instrumentation')),
 ('informatique','Informatique',3,INFO),('outils-numeriques',"Outils numériques de l'ingénieur",3,site_icon('outils-numeriques')),('intelligence-artificielle','Intelligence artificielle',3,site_icon('intelligence-artificielle')),('cybersecurite','Cybersécurité industrielle',3,site_icon('cybersecurite')),
 ('hse','HSE et sécurité des procédés',4,site_icon('hse')),
 ('management',"Management de projet et d'équipe",5,site_icon('management')),('strategie','Stratégie',5,site_icon('strategie')),('veille','Veille industrielle',5,site_icon('veille')),
]
SS=4
def grid(d,W,H,minor,major,step=24):
    for x in range(0,W,step*SS):
        d.line([(x,0),(x,H)],fill=hexc(major if (x//(step*SS))%5==0 else minor),width=SS)
    for y in range(0,H,step*SS):
        d.line([(0,y),(W,y)],fill=hexc(major if (y//(step*SS))%5==0 else minor),width=SS)

def icon(svg,c,ct,name,size=256):
    W=size*SS; img=Image.new('RGBA',(W,W),(0,0,0,0)); d=ImageDraw.Draw(img)
    d.rounded_rectangle([0,0,W-1,W-1],radius=int(W*.22),fill=hexc(ct))
    # soft white grid like the site tiles
    mask=Image.new('L',(W,W),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,W-1,W-1],radius=int(W*.22),fill=255)
    g=Image.new('RGBA',(W,W),(0,0,0,0)); gd=ImageDraw.Draw(g)
    st=W//12
    for k in range(0,W,st):
        gd.line([(k,0),(k,W)],fill=(255,255,255,120),width=SS); gd.line([(0,k),(W,k)],fill=(255,255,255,120),width=SS)
    img.paste(g,(0,0),Image.composite(g,Image.new('RGBA',(W,W)),mask))
    sc=W*0.68/48; off=W*0.16
    draw_shapes(img,parse_svg(svg),c,off,off,sc,int(2.8*sc))
    img.resize((size,size),Image.LANCZOS).save(f'{OUT}/{name}.png')

for i,(no,t,c,ct,slug) in enumerate(POLES): icon(POLE_ICON[i],c,ct,f'pole-{no}')
for slug,t,pi,svg in THEMES: icon(svg,POLES[pi][2],POLES[pi][3],f'theme-{slug}')

def font(w,sz): return ImageFont.truetype(F+f'Fredoka-{w}.ttf',sz*SS)
def cover(name,title,kick,kickc,tint,tiles):
    W,H=1500*SS,500*SS
    img=Image.new('RGBA',(W,H),hexc(tint)+(255,)); d=ImageDraw.Draw(img)
    grid(d,W,H,'#E2E7EB' if tint==PAPER else None or '#FFFFFF','#D3DAE0' if tint==PAPER else '#FFFFFF')
    # text block, vertically centered
    x0=120*SS
    d.text((x0,175*SS),kick,font=font(600,24),fill=hexc(kickc))
    d.text((x0,212*SS),title,font=font(700,64),fill=hexc(INK))
    d.line([(x0,318*SS),(x0+90*SS,318*SS)],fill=hexc(kickc),width=6*SS)
    # tiles on the right
    n=len(tiles); ts=110 if n>1 else 200; gap=18
    tot=n*ts+(n-1)*gap if n<=3 else 3*ts+2*gap
    cols=min(n,3); rows=(n+cols-1)//cols
    bx=1500-120-(cols*ts+(cols-1)*gap); by=(500-(rows*ts+(rows-1)*gap))//2
    for k,(svg,c,ct) in enumerate(tiles):
        r,cc=divmod(k,cols)
        tmp=f'/tmp/nxr/_t.png'; icon(svg,c,ct,'_t',size=ts)
        ti=Image.open(f'{OUT}/_t.png').resize((ts*SS,ts*SS),Image.LANCZOS)
        img.alpha_composite(ti,((bx+cc*(ts+gap))*SS,(by+r*(ts+gap))*SS))
    img=img.resize((1500,500),Image.LANCZOS).convert('RGB'); img.save(f'{OUT}/{name}.png')

cover('cover-accueil','Core & Nexus','ENGINEERING COMMUNITY · 6 PÔLES',MUS,PAPER,[(POLE_ICON[i],p[2],p[3]) for i,p in enumerate(POLES)])
for i,(no,t,c,ct,slug) in enumerate(POLES):
    tt=t
    cover(f'cover-pole-{no}',tt,f'PÔLE {no}',c,PAPER,[(POLE_ICON[i],c,ct)])
os.remove(f'{OUT}/_t.png')
print(sorted(os.listdir(OUT)))
