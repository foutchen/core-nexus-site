import re, math, sys, json
from PIL import Image, ImageDraw, ImageFont

def arc_pts(x1,y1,rx,ry,phi,fa,fs,x2,y2,n=40):
    # SVG arc endpoint -> center parameterization
    phi=math.radians(phi); c,s=math.cos(phi),math.sin(phi)
    dx,dy=(x1-x2)/2,(y1-y2)/2
    x1p=c*dx+s*dy; y1p=-s*dx+c*dy
    rx,ry=abs(rx),abs(ry)
    lam=x1p**2/rx**2+y1p**2/ry**2
    if lam>1: rx*=math.sqrt(lam); ry*=math.sqrt(lam)
    num=rx*rx*ry*ry-rx*rx*y1p*y1p-ry*ry*x1p*x1p
    den=rx*rx*y1p*y1p+ry*ry*x1p*x1p
    co=math.sqrt(max(0,num/den)) if den else 0
    if fa==fs: co=-co
    cxp=co*rx*y1p/ry; cyp=-co*ry*x1p/rx
    cx=c*cxp-s*cyp+(x1+x2)/2; cy=s*cxp+c*cyp+(y1+y2)/2
    def ang(u,v):
        a=math.atan2(v[1],v[0])-math.atan2(u[1],u[0]); return a
    t1=math.atan2((y1p-cyp)/ry,(x1p-cxp)/rx)
    dt=ang(((x1p-cxp)/rx,(y1p-cyp)/ry),((-x1p-cxp)/rx,(-y1p-cyp)/ry))
    if not fs and dt>0: dt-=2*math.pi
    if fs and dt<0: dt+=2*math.pi
    pts=[]
    for i in range(1,n+1):
        t=t1+dt*i/n
        x=rx*math.cos(t); y=ry*math.sin(t)
        pts.append((c*x-s*y+cx, s*x+c*y+cy))
    return pts

def parse_path(d):
    toks=re.findall(r'[MmLlHhVvAaZzCc]|-?\d*\.?\d+(?:e-?\d+)?',d)
    i=0; cmd=None; x=y=0; sx=sy=0; subs=[]; cur=None
    def num():
        nonlocal i; v=float(toks[i]); i+=1; return v
    while i<len(toks):
        t=toks[i]
        if re.match(r'[A-Za-z]',t): cmd=t; i+=1
        if cmd in 'Mm':
            nx,ny=num(),num()
            if cmd=='m': nx+=x; ny+=y
            x,y=nx,ny; sx,sy=x,y; cur=[(x,y)]; subs.append([cur,False])
            cmd='l' if cmd=='m' else 'L'
        elif cmd in 'Ll':
            nx,ny=num(),num()
            if cmd=='l': nx+=x; ny+=y
            x,y=nx,ny; cur.append((x,y))
        elif cmd in 'Hh':
            v=num(); x = v+(x if cmd=='h' else 0); cur.append((x,y))
        elif cmd in 'Vv':
            v=num(); y = v+(y if cmd=='v' else 0); cur.append((x,y))
        elif cmd in 'Aa':
            rx,ry,ph,fa,fs,nx,ny=[num() for _ in range(7)]
            if cmd=='a': nx+=x; ny+=y
            cur.extend(arc_pts(x,y,rx,ry,ph,int(fa),int(fs),nx,ny)); x,y=nx,ny
        elif cmd in 'Cc':
            x1,y1,x2,y2,nx,ny=[num() for _ in range(6)]
            if cmd=='c': x1+=x;y1+=y;x2+=x;y2+=y;nx+=x;ny+=y
            for k in range(1,21):
                t=k/20; mt=1-t
                cur.append((mt**3*x+3*mt*mt*t*x1+3*mt*t*t*x2+t**3*nx, mt**3*y+3*mt*mt*t*y1+3*mt*t*t*y2+t**3*ny))
            x,y=nx,ny
        elif cmd in 'Zz':
            subs[-1][1]=True; x,y=sx,sy
            cur=[(x,y)]; subs.append([cur,False])
    return [s for s in subs if len(s[0])>1]

def hexc(h):
    h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))

def draw_shapes(img, shapes, color, ox, oy, sc, width):
    d=ImageDraw.Draw(img); col=hexc(color)+(255,)
    def tp(p): return (ox+p[0]*sc, oy+p[1]*sc)
    for sh in shapes:
        kind=sh[0]
        if kind=='path':
            for pts,closed in parse_path(sh[1]):
                P=[tp(p) for p in pts]
                if closed: P=P+[P[0]]
                d.line(P,fill=col,width=width,joint='curve')
                r=width/2
                for q in (P[0],P[-1]): d.ellipse([q[0]-r,q[1]-r,q[0]+r,q[1]+r],fill=col)
        elif kind=='circle':
            cx,cy,r,f=sh[1:]
            c=tp((cx,cy)); R=r*sc
            if f: d.ellipse([c[0]-R,c[1]-R,c[0]+R,c[1]+R],fill=col)
            else: d.ellipse([c[0]-R,c[1]-R,c[0]+R,c[1]+R],outline=col,width=width)
        elif kind=='rect':
            x,y,w,h,rx=sh[1:]
            a=tp((x,y)); b=tp((x+w,y+h))
            d.rounded_rectangle([a,b],radius=rx*sc,outline=col,width=width)

def parse_svg(svg):
    shapes=[]
    for m in re.finditer(r'<(path|circle|rect)([^>]*)/?>',svg):
        k,a=m.group(1),m.group(2)
        g=lambda n,dflt=0: float(re.search(n+r'="([^"]+)"',a).group(1)) if re.search(n+r'="',a) else dflt
        if k=='path': shapes.append(('path',re.search(r'\sd="([^"]+)"',a).group(1)))
        elif k=='circle': shapes.append(('circle',g('cx'),g('cy'),g('r'),'class="f"' in a))
        else: shapes.append(('rect',g('x'),g('y'),g('width'),g('height'),g('rx')))
    return shapes
