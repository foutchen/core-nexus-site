/* Formules animées Core & Nexus : chaque <div class="fx" data-f="..."></div> devient une formule interactive.
   Source : ce fichier (écrit à la main). Styles : /formules.css. Page : /formules/ (outils/formules.py). */
(function(){
'use strict';
var EN=(document.documentElement.lang||'fr').slice(0,2)==='en';
var INK='#111418',SEC='#45505B',MUS='#8A6200',GOLD='#C99A2E',SOFT='#F4EAD0',RED='#8B3A4E',BLUE='#2F5D8A',G1='#E6EAEE',G2='#D3DAE0';
var W=560,H=340;
var FS=1;
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;

function num(x,d){if(!isFinite(x))return '∞';var a=Math.abs(x);if(d==null)d=a>=100?0:a>=10?1:a>=1?2:3;
 return x.toLocaleString(EN?'en-GB':'fr-FR',{minimumFractionDigits:d,maximumFractionDigits:d})}
function dec(st){return st>=1?0:st>=.1?1:2}
function fr(a,b){return '<span class="fq"><span>'+a+'</span><span>'+b+'</span></span>'}
function T(o){return EN?o.en:o.fr}

/* ---------- dessin ---------- */
function grid(c){c.fillStyle='#fff';c.fillRect(0,0,W,H);c.lineWidth=1;
 for(var x=0;x<=W;x+=20){c.strokeStyle=x%100?G1:G2;c.beginPath();c.moveTo(x+.5,0);c.lineTo(x+.5,H);c.stroke()}
 for(var y=0;y<=H;y+=20){c.strokeStyle=y%100?G1:G2;c.beginPath();c.moveTo(0,y+.5);c.lineTo(W,y+.5);c.stroke()}}
function ln(c,pts,col,w,dash){c.strokeStyle=col||INK;c.lineWidth=w||2.4;c.lineCap='round';c.lineJoin='round';c.setLineDash(dash||[]);
 c.beginPath();c.moveTo(pts[0],pts[1]);for(var i=2;i<pts.length;i+=2)c.lineTo(pts[i],pts[i+1]);c.stroke();c.setLineDash([])}
function arrow(c,x1,y1,x2,y2,col,w){var a=Math.atan2(y2-y1,x2-x1),h=10+(w||2.4)*1.6;ln(c,[x1,y1,x2-Math.cos(a)*h*.6,y2-Math.sin(a)*h*.6],col,w);
 c.fillStyle=col||INK;c.beginPath();c.moveTo(x2,y2);c.lineTo(x2-h*Math.cos(a-.42),y2-h*Math.sin(a-.42));c.lineTo(x2-h*Math.cos(a+.42),y2-h*Math.sin(a+.42));c.closePath();c.fill()}
function tx(c,s,x,y,o){o=o||{};var z=(o.s||15)*FS;c.font=(o.w||500)+' '+z+'px Fredoka,system-ui,sans-serif';c.fillStyle=o.c||INK;c.textAlign=o.a||'left';c.textBaseline=o.b||'middle';
 if(o.bg){var m=c.measureText(s).width,px=o.a==='center'?x-m/2:o.a==='right'?x-m:x;c.save();c.fillStyle=o.bg;c.fillRect(px-5,y-z*.75,m+10,z*1.5);c.restore();c.fillStyle=o.c||INK}
 c.fillText(s,x,y)}
function cote(c,x1,y1,x2,y2,s,side){ln(c,[x1,y1,x2,y2],SEC,1.4);var a=Math.atan2(y2-y1,x2-x1);
 [[x1,y1,a+Math.PI],[x2,y2,a]].forEach(function(p){c.fillStyle=SEC;c.beginPath();c.moveTo(p[0],p[1]);c.lineTo(p[0]-8*Math.cos(p[2]-.4),p[1]-8*Math.sin(p[2]-.4));c.lineTo(p[0]-8*Math.cos(p[2]+.4),p[1]-8*Math.sin(p[2]+.4));c.fill()});
 tx(c,s,(x1+x2)/2+(side||0),(y1+y2)/2,{s:14,c:SEC,a:side?'left':'center',bg:'#fff'})}
function hatch(c,x,y,w,h){c.save();c.beginPath();c.rect(x,y,w,h);c.clip();ln(c,[x,y,x+w,y],INK,2.4);
 for(var i=-h;i<w;i+=9)ln(c,[x+i,y+h,x+i+h,y],SEC,1.2);c.restore()}
function pinS(c,x,y){c.fillStyle='#fff';c.strokeStyle=INK;c.lineWidth=2.4;c.beginPath();c.moveTo(x,y);c.lineTo(x-14,y+22);c.lineTo(x+14,y+22);c.closePath();c.fill();c.stroke();hatch(c,x-22,y+22,44,8)}
function rollS(c,x,y){c.fillStyle='#fff';c.strokeStyle=INK;c.lineWidth=2.4;c.beginPath();c.moveTo(x,y);c.lineTo(x-14,y+16);c.lineTo(x+14,y+16);c.closePath();c.fill();c.stroke();
 [-8,8].forEach(function(d){c.beginPath();c.arc(x+d,y+20,4,0,7);c.stroke()});hatch(c,x-22,y+25,44,7)}
function lerp(a,b,k){return a+(b-a)*k}

/* ---------- les formules ---------- */
var F={};

F.ohm={pole:{fr:'Électricité',en:'Electricity'},href:'/electricite/',
 t:{fr:"La loi d'Ohm et la puissance",en:"Ohm's law and power"},
 eq:'<b>U</b> = <b>R</b> · <b>I</b><br><b>P</b> = <b>U</b> · <b>I</b>',
 intro:{fr:"La tension pousse, la résistance freine, le courant en résulte. La puissance dissipée dans la lampe suit.",en:"Voltage pushes, resistance holds back, current is the result. The power in the lamp follows."},
 note:{fr:"À tension égale, diviser la résistance par deux double le courant et la puissance : c'est pourquoi un court-circuit fait fondre les câbles.",en:"At the same voltage, halving the resistance doubles the current and the power: that is why a short circuit melts cables."},
 p:[{k:'U',l:{fr:'Tension U',en:'Voltage U'},u:'V',min:1,max:24,st:.5,v:12},{k:'R',l:{fr:'Résistance R',en:'Resistance R'},u:'Ω',min:2,max:100,st:1,v:24}],
 calc:function(p){var I=p.U/p.R,P=p.U*I;return{I:I,P:P,lines:['I = U / R = '+num(p.U)+' / '+num(p.R,0)+' = <b>'+num(I)+' A</b>','P = U × I = '+num(p.U)+' × '+num(I)+' = <b>'+num(P)+' W</b>']}},
 draw:function(c,t,p,s){var x0=90,y0=70,x1=470,y1=270;ln(c,[x0,y0,x1,y0,x1,y1,x0,y1,x0,y0],INK,3);
  // électrons (sens conventionnel du courant)
  var per=2*(x1-x0+y1-y0),n=26,sp=Math.min(260,18+30*s.I);
  for(var j=0;j<n;j++){var d=((t*sp/1000)+j*per/n)%per,x,y;
   if(d<x1-x0){x=x0+d;y=y0}else if(d<x1-x0+y1-y0){x=x1;y=y0+d-(x1-x0)}else if(d<2*(x1-x0)+y1-y0){x=x1-(d-(x1-x0)-(y1-y0));y=y1}else{x=x0;y=y1-(d-2*(x1-x0)-(y1-y0))}
   c.fillStyle=BLUE;c.beginPath();c.arc(x,y,4.2,0,7);c.fill()}
  // pile
  c.fillStyle='#fff';c.fillRect(x0-20,150,40,40);ln(c,[x0-22,160,x0+22,160],INK,3.4);ln(c,[x0-12,176,x0+12,176],INK,5);tx(c,'+',x0-34,158,{s:16,w:600});tx(c,'U = '+num(p.U)+' V',x0+30,170,{s:15,w:600,c:MUS});
  // résistance
  c.fillStyle='#fff';c.fillRect(220,y0-16,120,32);var z=[220,y0];for(var i=1;i<=8;i++)z.push(220+i*15,y0+(i%2?-12:12));z.push(345,y0);ln(c,z,INK,2.6);tx(c,'R = '+num(p.R,0)+' Ω',280,y0-30,{s:15,w:600,a:'center'});
  // lampe
  var k=Math.min(1,Math.log(1+s.P)/Math.log(1+120));var g=c.createRadialGradient(x1,170,4,x1,170,24+70*k);g.addColorStop(0,'rgba(233,196,106,'+(.25+.7*k)+')');g.addColorStop(1,'rgba(233,196,106,0)');
  c.fillStyle=g;c.beginPath();c.arc(x1,170,24+70*k,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(x1,170,20,0,7);c.fill();ln(c,[x1-14,156,x1+14,184],INK,2.4);ln(c,[x1+14,156,x1-14,184],INK,2.4);
  c.beginPath();c.arc(x1,170,20,0,7);c.strokeStyle=INK;c.lineWidth=2.6;c.stroke();tx(c,'P = '+num(s.P)+' W',x1-30,220,{s:15,w:600,a:'right',c:MUS});
  arrow(c,200,y1+26,300,y1+26,BLUE,2.4);tx(c,'I = '+num(s.I)+' A',310,y1+27,{s:15,w:600,c:BLUE})}};

F.traction={pole:{fr:'Mécanique',en:'Mechanics'},href:'/concepts/contrainte-et-limite-elastique/',
 t:{fr:'Contrainte et allongement (loi de Hooke)',en:"Stress and elongation (Hooke's law)"},
 eq:'<b>σ</b> = '+fr('F','S')+'&nbsp;&nbsp; <b>ε</b> = '+fr('σ','E')+'&nbsp;&nbsp; <b>ΔL</b> = ε · L',
 intro:{fr:"Une barre ronde de 1 m tirée par une force F. La contrainte σ compare la force à la section ; si elle dépasse la limite d'élasticité Re, l'allongement devient permanent.",en:"A 1 m round bar pulled by a force F. Stress σ compares the force with the section; above the yield strength Re, the stretch becomes permanent."},
 note:{fr:"Doubler le diamètre multiplie la section par quatre : la contrainte est divisée par quatre.",en:"Doubling the diameter multiplies the section by four: the stress is divided by four."},
 p:[{k:'F',l:{fr:'Force F',en:'Force F'},u:'kN',min:1,max:120,st:1,v:40},{k:'d',l:{fr:'Diamètre d',en:'Diameter d'},u:'mm',min:8,max:40,st:1,v:16},
    {k:'m',l:{fr:'Matériau',en:'Material'},ch:[{fr:'Acier S235',en:'S235 steel',E:210000,Re:235},{fr:'Alu 6061-T6',en:'6061-T6 alu',E:69000,Re:240},{fr:'Acier S355',en:'S355 steel',E:210000,Re:355}],v:0}],
 calc:function(p){var m=this.p[2].ch[p.m],S=Math.PI*p.d*p.d/4,sg=p.F*1000/S,e=sg/m.E,dL=e*1000;
  return{S:S,sg:sg,dL:dL,Re:m.Re,r:sg/m.Re,lines:['S = π·d²/4 = <b>'+num(S,0)+' mm²</b>','σ = F / S = '+num(p.F*1000,0)+' / '+num(S,0)+' = <b>'+num(sg,0)+' MPa</b>',
   'ΔL = σ/E × L = <b>'+num(dL,2)+' mm</b>',(sg>m.Re?'<span class="ko">σ &gt; Re = '+m.Re+' MPa : '+(EN?'the bar yields':'la barre plastifie')+'</span>':'<span class="ok">σ ≤ Re = '+m.Re+' MPa : '+(EN?'elastic, it springs back':'élastique, elle revient')+'</span>')]}},
 draw:function(c,t,p,s){var cx=200,top=40;hatch(c,cx-70,top-14,140,14);var w=8+p.d*1.1,L0=180;
  s.vis=lerp(s.vis||0,Math.min(70,s.dL*30),.08);var L=L0+s.vis,col=s.r>1?RED:INK;
  c.fillStyle=s.r>1?'#F3E3E7':'#EEF1F3';c.fillRect(cx-w/2,top,w,L);c.strokeStyle=col;c.lineWidth=2.6;c.strokeRect(cx-w/2,top,w,L);
  if(!RM)for(var i=0;i<6;i++){var yy=top+((t/12+i*L/6)%L);ln(c,[cx-w/2+3,yy,cx+w/2-3,yy],s.r>1?RED:GOLD,1.6,[4,4])}
  ln(c,[cx-80,top+L0,cx-40,top+L0],SEC,1.2,[5,4]);if(s.vis>6)cote(c,cx-60,top+L0,cx-60,top+L,'',0);tx(c,'ΔL = '+num(s.dL,2)+' mm',cx-70,top+L0+s.vis/2+22,{s:14,c:SEC,a:'right'});
  var fl=30+p.F*.6;arrow(c,cx,top+L+4,cx,top+L+4+fl,MUS,3.4);tx(c,'F = '+num(p.F,0)+' kN',cx+14,top+L+fl/2+10,{s:15,w:600,c:MUS});
  tx(c,'d = '+num(p.d,0)+' mm',cx+w/2+10,top+40,{s:14,c:SEC});
  // jauge sigma / Re
  var gx=400,gy=60,gh=220;c.strokeStyle=INK;c.lineWidth=2.4;c.strokeRect(gx,gy,34,gh);var f=Math.min(1.4,s.r)/1.4;c.fillStyle=s.r>1?RED:GOLD;c.fillRect(gx+3,gy+gh-3-(gh-6)*f,28,(gh-6)*f);
  var yRe=gy+gh-gh/1.4;ln(c,[gx-10,yRe,gx+46,yRe],RED,2,[6,4]);tx(c,'Re',gx+52,yRe,{s:15,w:600,c:RED});tx(c,'σ = '+num(s.sg,0)+' MPa',gx+17,gy+gh+20,{s:14,w:600,a:'center'})}};

F.fleche={pole:{fr:'Génie civil',en:'Civil engineering'},href:'/genie-civil/',
 t:{fr:"La flèche d'une poutre",en:'Beam deflection'},
 eq:'<b>f</b> = '+fr('5 · q · L⁴','384 · E · I'),
 intro:{fr:"Une poutre en acier IPE sur deux appuis, chargée uniformément. La flèche grandit avec la puissance 4 de la portée.",en:"A steel IPE beam on two supports with a uniform load. Deflection grows with the fourth power of the span."},
 note:{fr:"Portée × 2 donne une flèche × 16. On vérifie souvent f ≤ L/300 pour une poutre de plancher.",en:"Span × 2 gives deflection × 16. A floor beam is often checked against f ≤ L/300."},
 p:[{k:'q',l:{fr:'Charge q',en:'Load q'},u:'kN/m',min:1,max:30,st:.5,v:10},{k:'L',l:{fr:'Portée L',en:'Span L'},u:'m',min:2,max:10,st:.1,v:6},
    {k:'s',l:{fr:'Profilé',en:'Section'},ch:[{fr:'IPE 160',en:'IPE 160',I:869},{fr:'IPE 200',en:'IPE 200',I:1943},{fr:'IPE 240',en:'IPE 240',I:3892},{fr:'IPE 300',en:'IPE 300',I:8356},{fr:'IPE 360',en:'IPE 360',I:16270}],v:2}],
 calc:function(p){var I=this.p[2].ch[p.s].I*1e4,Lm=p.L*1000,f=5*p.q*Math.pow(Lm,4)/(384*210000*I),lim=Lm/300;
  return{f:f,lim:lim,r:f/lim,lines:['E = 210 000 MPa, I = '+num(this.p[2].ch[p.s].I,0)+' cm⁴','f = <b>'+num(f,1)+' mm</b>','L/300 = '+num(lim,1)+' mm',
   f>lim?'<span class="ko">'+(EN?'Too flexible: take a bigger section':'Trop souple : prendre un profilé plus haut')+'</span>':'<span class="ok">'+(EN?'Deflection OK':'Flèche admissible')+'</span>']}},
 draw:function(c,t,p,s){var xa=70,xb=490,y=150;s.vis=lerp(s.vis||0,Math.min(110,s.r*42),.08);var A=s.vis;
  ln(c,[xa,y,xb,y],SEC,1.2,[6,5]);var pts=[];for(var i=0;i<=60;i++){var u=i/60;pts.push(lerp(xa,xb,u),y+A*16/5*(u-2*u*u*u+u*u*u*u))}
  ln(c,pts,s.r>1?RED:INK,7);pinS(c,xa,y+4);rollS(c,xb,y+4);
  // charge répartie animée
  var n=13,ph=RM?0:(t/900)%1;ln(c,[xa,y-70,xb,y-70],MUS,2.2);for(var j=0;j<n;j++){var u=(j+.5)/n,x=lerp(xa,xb,u),yb=y+A*16/5*(u-2*u*u*u+u*u*u*u)-6,ya=y-68;var yo=ya+(yb-ya)*.35*ph;arrow(c,x,yo,x,yb,MUS,2)}
  tx(c,'q = '+num(p.q)+' kN/m',(xa+xb)/2,y-88,{s:15,w:600,c:MUS,a:'center'});
  var xm=(xa+xb)/2;tx(c,'f = '+num(s.f,1)+' mm',xm,y+A+26,{s:15,w:600,c:s.r>1?RED:INK,a:'center',bg:'#fff'});
  cote(c,xa,Math.max(y+70,y+A+56),xb,Math.max(y+70,y+A+56),'L = '+num(p.L,1)+' m');tx(c,this.p[2].ch[p.s][EN?'en':'fr'],xa,Math.max(y+100,y+A+84),{s:14,c:SEC})}};

F.euler={pole:{fr:'Mécanique',en:'Mechanics'},href:'/concepts/flambement/',
 t:{fr:"Le flambement d'un poteau (Euler)",en:'Column buckling (Euler)'},
 eq:'<b>F<sub>cr</sub></b> = '+fr('π² · E · I','(K · L)²'),
 intro:{fr:"Un tube en acier comprimé. Tant que F reste sous la charge critique, il reste droit ; au-delà, il se dérobe sur le côté.",en:"A compressed steel tube. Below the critical load it stays straight; above it, it gives way sideways."},
 note:{fr:"La longueur compte au carré : un poteau deux fois plus long supporte quatre fois moins. Bloquer les extrémités (K plus petit) l'aide beaucoup.",en:"Length counts squared: a column twice as long carries four times less. Fixing the ends (smaller K) helps a lot."},
 p:[{k:'F',l:{fr:'Charge F',en:'Load F'},u:'kN',min:5,max:400,st:5,v:80},{k:'L',l:{fr:'Hauteur L',en:'Height L'},u:'m',min:1,max:6,st:.1,v:3},
    {k:'s',l:{fr:'Tube',en:'Tube'},ch:[{fr:'Ø 60,3 × 4',en:'Ø 60.3 × 4',D:60.3,e:4},{fr:'Ø 88,9 × 4',en:'Ø 88.9 × 4',D:88.9,e:4},{fr:'Ø 114,3 × 5',en:'Ø 114.3 × 5',D:114.3,e:5}],v:1},
    {k:'K',l:{fr:'Appuis',en:'Ends'},ch:[{fr:'Articulé-articulé, K = 1',en:'Pinned-pinned, K = 1',K:1},{fr:'Encastré-libre, K = 2',en:'Fixed-free, K = 2',K:2},{fr:'Encastré-articulé, K = 0,7',en:'Fixed-pinned, K = 0.7',K:.7},{fr:'Encastré-encastré, K = 0,5',en:'Fixed-fixed, K = 0.5',K:.5}],v:0}],
 calc:function(p){var s=this.p[2].ch[p.s],K=this.p[3].ch[p.K].K,d=s.D-2*s.e,I=Math.PI/64*(Math.pow(s.D,4)-Math.pow(d,4)),Lk=K*p.L*1000,Fcr=Math.PI*Math.PI*210000*I/(Lk*Lk)/1000;
  return{I:I,Fcr:Fcr,K:K,r:p.F/Fcr,lines:['I = '+num(I/1e4,1)+' cm⁴, K·L = '+num(Lk/1000,2)+' m','F<sub>cr</sub> = <b>'+num(Fcr,0)+' kN</b>','F / F<sub>cr</sub> = '+num(p.F/Fcr,2),
   p.F>=Fcr?'<span class="ko">'+(EN?'The column buckles':'Le poteau flambe')+'</span>':'<span class="ok">'+(EN?'Stable (keep a margin, ideally F < Fcr/2)':'Stable (garder une marge, idéalement F < Fcr/2)')+'</span>']}},
 draw:function(c,t,p,s){var cx=180,yt=96,yb=300,h=yb-yt;var tgt=s.r>=1?70:Math.pow(s.r,3)*10;s.vis=lerp(s.vis||0,tgt,.06);
  var A=s.vis*(1+(s.r<1&&!RM?.15*Math.sin(t/180):0)),K=s.K,pts=[],col=s.r>=1?RED:INK;
  for(var i=0;i<=40;i++){var u=i/40,dx;
   if(K===2)dx=1-Math.cos(Math.PI*u/2);else if(K===.5)dx=(1-Math.cos(2*Math.PI*u))/2;else if(K===.7)dx=Math.sin(Math.PI*Math.pow(u,.8))*.9;else dx=Math.sin(Math.PI*u);
   pts.push(cx+A*dx,yb-u*h)}
  ln(c,[cx,yt,cx,yb],SEC,1.2,[6,5]);ln(c,pts,col,9);
  var top=pts[pts.length-2];hatch(c,cx-40,yb,80,10);if(K===1||K===.7){}
  if(K!==2){c.fillStyle='#fff';c.strokeStyle=INK;c.lineWidth=2.4;c.beginPath();c.arc(top,yt,6,0,7);c.fill();c.stroke();ln(c,[top-30,yt-8,top+30,yt-8],INK,2.4)}
  arrow(c,top,yt-70,top,yt-12,MUS,3.6);tx(c,'F = '+num(p.F,0)+' kN',top+14,yt-46,{s:15,w:600,c:MUS});
  cote(c,cx-60,yt,cx-60,yb,'L = '+num(p.L,1)+' m',8);
  var gx=380,gy=70,gw=150;tx(c,'F / Fcr',gx,gy-14,{s:14,c:SEC});c.strokeStyle=INK;c.lineWidth=2.4;c.strokeRect(gx,gy,gw,24);c.fillStyle=s.r>=1?RED:s.r>.5?GOLD:'#B9D3C8';c.fillRect(gx+2,gy+2,(gw-4)*Math.min(1,s.r/1.5),20);
  var x1=gx+(gw-4)/1.5;ln(c,[x1,gy-6,x1,gy+30],RED,2,[4,3]);tx(c,'1',x1,gy+42,{s:13,c:RED,a:'center'});
  tx(c,'Fcr = '+num(s.Fcr,0)+' kN',gx,gy+80,{s:16,w:600});tx(c,this.p[3].ch[p.K][EN?'en':'fr'],gx,gy+106,{s:13,c:SEC});
  if(s.r>=1)tx(c,EN?'BUCKLED':'FLAMBÉ',gx,gy+150,{s:22,w:600,c:RED})}};

F.debit={pole:{fr:'Procédés',en:'Processes'},href:'/procedes/',
 t:{fr:'Débit, vitesse et pression (Bernoulli)',en:'Flow, velocity and pressure (Bernoulli)'},
 eq:'<b>Q</b> = V₁·S₁ = V₂·S₂<br><b>Δp</b> = ½ · ρ · (V₂² − V₁²)',
 intro:{fr:"De l'eau traverse un rétrécissement. Le même débit passe dans un tuyau plus étroit : l'eau accélère et sa pression baisse (tubes piézométriques).",en:"Water flows through a narrowing. The same flow passes through a smaller pipe: it speeds up and its pressure drops (piezometer tubes)."},
 note:{fr:"C'est le principe du venturi, du débitmètre à diaphragme et de la cavitation quand la pression locale descend trop bas.",en:"This is the principle of the venturi, the orifice flowmeter and cavitation when local pressure falls too low."},
 p:[{k:'Q',l:{fr:'Débit Q',en:'Flow Q'},u:'m³/h',min:5,max:100,st:1,v:40},{k:'D',l:{fr:'Diamètre étroit D₂',en:'Narrow diameter D₂'},u:'mm',min:35,max:100,st:1,v:55}],
 calc:function(p){var S1=Math.PI*.1*.1/4,S2=Math.PI*Math.pow(p.D/1000,2)/4,q=p.Q/3600,V1=q/S1,V2=q/S2,dp=.5*1000*(V2*V2-V1*V1);
  return{V1:V1,V2:V2,dp:dp,lines:['D₁ = 100 mm : V₁ = <b>'+num(V1,2)+' m/s</b>','D₂ = '+num(p.D,0)+' mm : V₂ = <b>'+num(V2,2)+' m/s</b>','Δp = <b>'+num(dp/1000,1)+' kPa</b> ('+num(dp/9810,2)+' m '+(EN?'of water':"d'eau")+')']}},
 draw:function(c,t,p,s){var yc=210,R1=60,R2=60*p.D/100;function r(x){if(x<200)return R1;if(x>360)return R2;if(x<260)return lerp(R1,R2,(1-Math.cos(Math.PI*(x-200)/60))/2);if(x>300)return R2;return R2}
  function rr(x){if(x<170)return R1;if(x<240)return lerp(R1,R2,(1-Math.cos(Math.PI*(x-170)/70))/2);if(x<330)return R2;if(x<400)return lerp(R2,R1,(1-Math.cos(Math.PI*(x-330)/70))/2);return R1}
  var top=[],bot=[];for(var x=20;x<=540;x+=5){top.push(x,yc-rr(x));bot.push(x,yc+rr(x))}
  c.fillStyle='#E3ECF5';c.beginPath();c.moveTo(20,yc-R1);for(var i=0;i<top.length;i+=2)c.lineTo(top[i],top[i+1]);for(i=bot.length-2;i>=0;i-=2)c.lineTo(bot[i],bot[i+1]);c.fill();ln(c,top,INK,3);ln(c,bot,INK,3);
  // particules
  s.pp=s.pp||Array.from({length:70},function(_,k){return{x:20+Math.random()*520,f:Math.random()*1.8-.9}});var dt=Math.min(50,t-(s.lt||t));s.lt=t;var v0=10+s.V1*25;
  s.pp.forEach(function(q){var R=rr(q.x);if(!RM)q.x+=v0*(R1*R1)/(R*R)*dt/1000;if(q.x>540){q.x=20;q.f=Math.random()*1.8-.9}c.fillStyle=BLUE;c.beginPath();c.arc(q.x,yc+q.f*(R-6),2.8,0,7);c.fill()});
  // piézomètres
  var hk=Math.min(100,s.dp/9810*24),h1=110,h2=Math.max(6,h1-hk);[[100,h1,R1],[285,h2,R2]].forEach(function(z){var x=z[0],y0=yc-z[2];c.fillStyle='#fff';c.fillRect(x-7,y0-128,14,128);c.fillStyle='#9DBBD8';c.fillRect(x-6,y0-z[1],12,z[1]);ln(c,[x-7,y0-128,x-7,y0],INK,2);ln(c,[x+7,y0-128,x+7,y0],INK,2)});
  tx(c,'V₁ = '+num(s.V1,2)+' m/s',40,yc+R1+22,{s:14,w:600,c:BLUE});tx(c,'V₂ = '+num(s.V2,2)+' m/s',285,yc+R2+22,{s:14,w:600,c:BLUE,a:'center'});
  tx(c,'Δp = '+num(s.dp/1000,1)+' kPa',380,70,{s:16,w:600,c:MUS})}};

F.pompe={pole:{fr:'Énergie',en:'Energy'},href:'/concepts/cavitation-et-npsh/',
 t:{fr:"La puissance d'une pompe",en:'Pump power'},
 eq:'<b>P</b> = '+fr('ρ · g · Q · H','η'),
 intro:{fr:"Pour monter un débit Q d'eau à une hauteur H, il faut une puissance hydraulique ρgQH. Le rendement η dit combien le moteur doit fournir en plus.",en:"Lifting a flow Q of water to a height H takes hydraulic power ρgQH. Efficiency η tells how much more the motor must supply."},
 note:{fr:"Un rendement de 50 % au lieu de 80 % : le moteur consomme 60 % de plus pour le même travail.",en:"50% efficiency instead of 80%: the motor uses 60% more for the same job."},
 p:[{k:'Q',l:{fr:'Débit Q',en:'Flow Q'},u:'m³/h',min:5,max:200,st:1,v:50},{k:'H',l:{fr:'Hauteur H',en:'Head H'},u:'m',min:5,max:80,st:1,v:30},{k:'e',l:{fr:'Rendement η',en:'Efficiency η'},u:'%',min:40,max:85,st:1,v:70}],
 calc:function(p){var Ph=1000*9.81*p.Q/3600*p.H,P=Ph/(p.e/100);return{Ph:Ph,P:P,lines:['P<sub>hyd</sub> = 1000 × 9,81 × '+num(p.Q/3600,4)+' × '+num(p.H,0)+' = <b>'+num(Ph/1000,2)+' kW</b>','P = P<sub>hyd</sub> / η = <b>'+num(P/1000,2)+' kW</b>',(EN?'Over 24 h: ':'Sur 24 h : ')+num(P/1000*24,0)+' kWh']}},
 draw:function(c,t,p,s){var yb=300,hh=40+p.H*2.6,yt=yb-hh;
  c.fillStyle='#E3ECF5';c.fillRect(30,yb-40,120,36);ln(c,[30,yb-60,30,yb-4,150,yb-4,150,yb-60],INK,2.6);
  c.fillStyle='#E3ECF5';c.fillRect(410,yt-6,120,30);ln(c,[410,yt-30,410,yt+24,530,yt+24,530,yt-30],INK,2.6);
  var px=210,py=yb-30,path=[110,yb-20,110,py,px-26,py,px+26,py-20,px+26,yt-30,470,yt-30,470,yt-6];ln(c,path,INK,9);ln(c,path,'#9DBBD8',5);
  var segs=[],L=0;for(var i=0;i<path.length-2;i+=2){var dl=Math.hypot(path[i+2]-path[i],path[i+3]-path[i+1]);segs.push(dl);L+=dl}
  var sp=20+p.Q*1.4;for(var k=0;k<22;k++){var d=((RM?0:t*sp/1000)+k*L/22)%L,j=0;while(d>segs[j]){d-=segs[j];j++}var u=d/segs[j];c.fillStyle=BLUE;c.beginPath();c.arc(lerp(path[2*j],path[2*j+2],u),lerp(path[2*j+1],path[2*j+3],u),3,0,7);c.fill()}
  c.fillStyle='#fff';c.beginPath();c.arc(px,py,30,0,7);c.fill();c.strokeStyle=INK;c.lineWidth=2.8;c.stroke();var a0=RM?0:t*p.Q/4000;
  for(var b=0;b<6;b++){var a=a0+b*Math.PI/3;c.beginPath();c.moveTo(px,py);c.quadraticCurveTo(px+16*Math.cos(a+.5),py+16*Math.sin(a+.5),px+24*Math.cos(a),py+24*Math.sin(a));c.strokeStyle=MUS;c.lineWidth=3;c.stroke()}
  cote(c,370,yb-22,370,yt+6,'H = '+num(p.H,0)+' m',8);
  tx(c,'P = '+num(s.P/1000,1)+' kW',px,py+56,{s:16,w:600,c:MUS,a:'center'});tx(c,'Q = '+num(p.Q,0)+' m³/h',40,yb-76,{s:14,w:600,c:BLUE})}};

F.paroi={pole:{fr:'Thermique',en:'Heat transfer'},href:'/concepts/coefficient-d-echange-global/',
 t:{fr:'La chaleur qui traverse une paroi',en:'Heat flowing through a wall'},
 eq:'<b>Φ</b> = U · A · ΔT',
 intro:{fr:"Le flux de chaleur Φ traverse un mur ou une vitre du côté chaud vers le côté froid. U dit si la paroi isole (U petit) ou laisse passer (U grand).",en:"Heat flow Φ crosses a wall or a window from the warm side to the cool side. U tells whether the wall insulates (small U) or lets heat through (large U)."},
 note:{fr:"Un simple vitrage (U ≈ 5,8) laisse passer environ 20 fois plus de chaleur qu'un mur bien isolé (U ≈ 0,3).",en:"Single glazing (U ≈ 5.8) lets through about 20 times more heat than a well insulated wall (U ≈ 0.3)."},
 p:[{k:'U',l:{fr:'Coefficient U',en:'U value'},u:'W/m²·K',min:.3,max:6,st:.1,v:2},{k:'A',l:{fr:'Surface A',en:'Area A'},u:'m²',min:1,max:50,st:1,v:20},{k:'dT',l:{fr:'Écart ΔT',en:'Difference ΔT'},u:'K',min:1,max:30,st:1,v:8}],
 calc:function(p){var Ph=p.U*p.A*p.dT;return{Ph:Ph,lines:['Φ = '+num(p.U,1)+' × '+num(p.A,0)+' × '+num(p.dT,0)+' = <b>'+num(Ph,0)+' W</b>',(EN?'Over 24 h: ':'Sur 24 h : ')+'<b>'+num(Ph*24/1000,1)+' kWh</b>']}},
 draw:function(c,t,p,s){var xw=250,ww=Math.max(16,90-p.U*12);
  var g=c.createLinearGradient(0,0,xw,0);g.addColorStop(0,'rgba(201,154,46,'+(.15+p.dT/60)+')');g.addColorStop(1,'rgba(201,154,46,.05)');c.fillStyle=g;c.fillRect(0,30,xw,280);
  c.fillStyle='#E3ECF5';c.fillRect(xw+ww,30,W-xw-ww,280);c.fillStyle='#F2F0EA';c.fillRect(xw,30,ww,280);c.save();c.beginPath();c.rect(xw,30,ww,280);c.clip();for(var i=-300;i<ww;i+=10)ln(c,[xw+i,310,xw+i+280,30],'#B7AE9A',1.1);c.restore();
  ln(c,[xw,30,xw,310],INK,2.6);ln(c,[xw+ww,30,xw+ww,310],INK,2.6);
  var n=Math.max(2,Math.min(14,Math.round(Math.sqrt(s.Ph)/3))),sp=40+Math.min(200,s.Ph/8);
  for(var k=0;k<n;k++){var y=50+k*(240/(n-1||1)),ph=((RM?0:t*sp/1000)+k*53)%380,x=60+ph;var path=[];for(var j=0;j<6;j++)path.push(x+j*10,y+(j%2?-6:6));ln(c,path,MUS,2.6);var e=path.length-2;arrow(c,path[e-2],path[e-1],path[e]+8,path[e+1],MUS,2.4)}
  tx(c,EN?'warm side':'côté chaud',30,50,{s:15,w:600,c:MUS});tx(c,EN?'cool side':'côté froid',W-30,50,{s:15,w:600,c:BLUE,a:'right'});
  tx(c,'ΔT = '+num(p.dT,0)+' K',30,290,{s:15,w:600});tx(c,'Φ = '+num(s.Ph,0)+' W',W-30,290,{s:16,w:600,c:MUS,a:'right',bg:'#E3ECF5'});tx(c,'U = '+num(p.U,1),xw+ww/2,320,{s:14,c:SEC,a:'center'})}};

F.moment={pole:{fr:'Mécanique',en:'Mechanics'},href:'/mecanique/',
 t:{fr:'Le moment d\'une force (couple de serrage)',en:'Moment of a force (tightening torque)'},
 eq:'<b>M</b> = F · d',
 intro:{fr:"Une clé serre un écrou. Le couple dépend de la force et du bras de levier : une clé plus longue demande moins d'effort pour le même serrage.",en:"A wrench tightens a nut. Torque depends on the force and the lever arm: a longer wrench needs less effort for the same tightness."},
 note:{fr:"Une vis M10 classe 8.8 se serre autour de 50 N·m : 200 N au bout d'une clé de 25 cm.",en:"An M10 class 8.8 bolt is tightened to about 50 N·m: 200 N at the end of a 25 cm wrench."},
 p:[{k:'F',l:{fr:'Force F',en:'Force F'},u:'N',min:10,max:500,st:5,v:200},{k:'d',l:{fr:'Bras de levier d',en:'Lever arm d'},u:'cm',min:5,max:60,st:1,v:25}],
 calc:function(p){var M=p.F*p.d/100;return{M:M,lines:['M = '+num(p.F,0)+' × '+num(p.d/100,2)+' = <b>'+num(M,1)+' N·m</b>']}},
 draw:function(c,t,p,s){var ox=150,oy=190,len=60+p.d*6.2,a=RM?0:-.12*Math.sin(t/700)-.1;
  c.save();c.translate(ox,oy);c.rotate(a);c.fillStyle='#EEF1F3';c.strokeStyle=INK;c.lineWidth=2.6;c.beginPath();c.roundRect?c.roundRect(0,-11,len,22,11):c.rect(0,-11,len,22);c.fill();c.stroke();
  c.beginPath();for(var i=0;i<6;i++){var b=i*Math.PI/3;c.lineTo(30*Math.cos(b),30*Math.sin(b))}c.closePath();c.fillStyle='#fff';c.fill();c.stroke();c.beginPath();c.arc(0,0,11,0,7);c.stroke();
  var fl=20+p.F*.22;arrow(c,len-10,-fl-14,len-10,-14,MUS,3.6);c.restore();
  var ex=ox+(len-10)*Math.cos(a),ey=oy+(len-10)*Math.sin(a);tx(c,'F = '+num(p.F,0)+' N',ex+16,ey-p.F*.12-24,{s:15,w:600,c:MUS});
  cote(c,ox,oy+50,ox+(len-10),oy+50,'d = '+num(p.d,0)+' cm');
  c.beginPath();c.arc(ox,oy,58,-2.4,-1.0);c.strokeStyle=RED;c.lineWidth=2.4;c.stroke();arrow(c,ox+58*Math.cos(-1.1),oy+58*Math.sin(-1.1),ox+58*Math.cos(-1.0),oy+58*Math.sin(-1.0),RED,2.4);
  tx(c,'M = '+num(s.M,1)+' N·m',ox-60,oy-80,{s:17,w:600,c:RED})}};

/* ---------- construction des cartes ---------- */
var ORDER=['ohm','traction','fleche','euler','debit','pompe','paroi','moment'];
function build(el){var id=el.getAttribute('data-f'),m=F[id];if(!m||el._fx)return;el._fx=1;
 var p={};m.p.forEach(function(q){p[q.k]=q.v});
 var ctl=m.p.map(function(q,i){if(q.ch)return '<label class="fx-c"><span>'+T(q.l)+'</span><select data-k="'+q.k+'">'+q.ch.map(function(o,j){return '<option value="'+j+'"'+(j===q.v?' selected':'')+'>'+T(o)+'</option>'}).join('')+'</select></label>';
  return '<label class="fx-c"><span>'+T(q.l)+' <output>'+num(q.v,dec(q.st))+'</output> '+q.u+'</span><input type="range" data-k="'+q.k+'" min="'+q.min+'" max="'+q.max+'" step="'+q.st+'" value="'+q.v+'"></label>'}).join('');
 var short=el.hasAttribute('data-court');
 el.innerHTML='<div class="fx-card"><div class="fx-h"><span class="fx-k">'+T(m.pole)+'</span><h3>'+T(m.t)+'</h3>'+(short?'':'<p>'+T(m.intro)+'</p>')+'</div>'+
  '<div class="fx-b"><div class="fx-cv"><canvas role="img" aria-label="'+T(m.t)+'"></canvas><button type="button" class="fx-pl" aria-label="Pause">❚❚</button></div><div class="fx-s"><div class="fx-eq">'+m.eq+'</div><div class="fx-ctl">'+ctl+'</div><div class="fx-out" aria-live="polite"></div></div></div>'+
  '<p class="fx-n"><b>'+(EN?'Remember: ':'À retenir : ')+'</b>'+T(m.note)+'</p></div>';
 var cv=el.querySelector('canvas'),c=cv.getContext('2d'),out=el.querySelector('.fx-out'),st={},vis=false,run=!RM,raf=0;
 function upd(){var r=m.calc(p);for(var k in r)if(k!=='lines')st[k]=r[k];out.innerHTML=r.lines.map(function(l){return '<p>'+l+'</p>'}).join('')}
 function size(){var w=cv.clientWidth||W,d=window.devicePixelRatio||1;cv.width=Math.round(w*d);cv.height=Math.round(w*d*H/W);c.setTransform(cv.width/W,0,0,cv.width/W,0,0)}
 function frame(t){raf=0;FS=Math.min(1.45,Math.max(1,380/(cv.clientWidth||W)));grid(c);try{m.draw(c,t,p,st)}catch(e){}if(vis&&run)raf=requestAnimationFrame(frame)}
 function kick(){if(!raf)raf=requestAnimationFrame(frame)}
 el.querySelectorAll('input,select').forEach(function(inp){inp.addEventListener('input',function(){var k=inp.getAttribute('data-k');p[k]=+inp.value;var o=inp.parentNode.querySelector('output');if(o)o.textContent=num(+inp.value,dec(+inp.step));upd();kick()})});
 var pl=el.querySelector('.fx-pl');pl.addEventListener('click',function(){run=!run;pl.textContent=run?'❚❚':'▶';pl.setAttribute('aria-label',run?'Pause':'Lecture');kick()});if(!run)pl.textContent='▶';
 upd();size();kick();window.addEventListener('resize',function(){size();kick()});
 if('IntersectionObserver'in window)new IntersectionObserver(function(e){vis=e[0].isIntersecting;if(vis)kick()},{rootMargin:'80px'}).observe(cv);else{vis=true;kick()}}
function init(){document.querySelectorAll('.fx[data-f]').forEach(build);
 document.querySelectorAll('.fx-all').forEach(function(box){if(box._fx)return;box._fx=1;box.innerHTML=ORDER.map(function(k){return '<div class="fx" id="'+k+'" data-f="'+k+'"></div>'}).join('');box.querySelectorAll('.fx').forEach(build)})}
window.CNFormules={liste:ORDER,data:F};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
