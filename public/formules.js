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

F.ohm={d:'elec',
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

F.traction={d:'rdm',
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

F.fleche={d:'rdm',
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

F.euler={d:'rdm',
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

F.debit={d:'fluides',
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

F.pompe={d:'energie',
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

F.paroi={d:'thermique',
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

F.moment={d:'meca',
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

F.engrenage={d:'meca',
 t:{fr:'Engrenages : vitesse et couple',en:'Gears: speed and torque'},
 eq:'<b>i</b> = '+fr('Z₂','Z₁')+'&nbsp;&nbsp; <b>N₂</b> = '+fr('N₁','i')+'&nbsp;&nbsp; <b>C₂</b> = C₁ · i',
 intro:{fr:"Un pignon de Z₁ dents entraîne une roue de Z₂ dents. La roue tourne moins vite, mais avec plus de couple : la puissance se conserve (aux pertes près).",en:"A pinion with Z₁ teeth drives a wheel with Z₂ teeth. The wheel turns slower but with more torque: power is conserved (minus losses)."},
 note:{fr:"C'est le principe du réducteur : un moteur rapide et peu puissant en couple devient lent et fort en sortie.",en:"This is how a gearbox works: a fast, low-torque motor becomes slow and strong at the output."},
 p:[{k:'N',l:{fr:'Vitesse moteur N₁',en:'Motor speed N₁'},u:'tr/min',min:100,max:3000,st:50,v:1500},{k:'Z1',l:{fr:'Dents du pignon Z₁',en:'Pinion teeth Z₁'},u:'',min:10,max:40,st:1,v:15},
    {k:'Z2',l:{fr:'Dents de la roue Z₂',en:'Wheel teeth Z₂'},u:'',min:20,max:80,st:1,v:45},{k:'C',l:{fr:'Couple moteur C₁',en:'Motor torque C₁'},u:'N·m',min:1,max:50,st:1,v:10}],
 calc:function(p){var i=p.Z2/p.Z1,N2=p.N/i,C2=p.C*i,P=p.C*2*Math.PI*p.N/60;
  return{i:i,N2:N2,C2:C2,lines:['i = '+p.Z2+' / '+p.Z1+' = <b>'+num(i,2)+'</b>','N₂ = '+num(p.N,0)+' / '+num(i,2)+' = <b>'+num(N2,0)+' tr/min</b>','C₂ = '+num(p.C,0)+' × '+num(i,2)+' = <b>'+num(C2,1)+' N·m</b>','P = C·ω = '+num(P/1000,2)+' kW '+(EN?'(same in and out)':'(identique en entrée et en sortie)')]}},
 draw:function(c,t,p,s){var kk=Math.min(2.6,380/(p.Z1+p.Z2),128/p.Z2),r1=p.Z1*kk,r2=p.Z2*kk,y=172,x1=(W-(2*r1+2*r2+6))/2+r1,x2=x1+r1+r2+6,a1=RM?0:t/1000*p.N/60*2*Math.PI/25,a2=-a1*p.Z1/p.Z2+Math.PI/p.Z2;
  function gear(x,r,z,a,col){c.save();c.translate(x,y);c.rotate(a);c.fillStyle='#fff';c.strokeStyle=INK;c.lineWidth=2.2;c.beginPath();
   for(var k=0;k<z;k++){var b=k*2*Math.PI/z,w=Math.PI/z*.5;c.lineTo((r-4)*Math.cos(b-w*1.4),(r-4)*Math.sin(b-w*1.4));c.lineTo((r+5)*Math.cos(b-w*.7),(r+5)*Math.sin(b-w*.7));c.lineTo((r+5)*Math.cos(b+w*.7),(r+5)*Math.sin(b+w*.7));c.lineTo((r-4)*Math.cos(b+w*1.4),(r-4)*Math.sin(b+w*1.4))}
   c.closePath();c.fill();c.stroke();c.beginPath();c.arc(0,0,r*.55,0,7);c.strokeStyle=SEC;c.lineWidth=1.2;c.setLineDash([5,4]);c.stroke();c.setLineDash([]);
   c.fillStyle=col;c.beginPath();c.arc(r*.7,0,6,0,7);c.fill();c.beginPath();c.arc(0,0,7,0,7);c.fillStyle=INK;c.fill();c.restore()}
  gear(x1,r1,p.Z1,a1,MUS);gear(x2,r2,p.Z2,a2,BLUE);
  tx(c,'N₁ = '+num(p.N,0)+' tr/min',x1,y-r1-26,{s:14,w:600,c:MUS,a:'center',bg:'#fff'});tx(c,'N₂ = '+num(s.N2,0)+' tr/min',Math.min(x2,W-80),Math.min(H-14,y+r2+24),{s:14,w:600,c:BLUE,a:'center',bg:'#fff'});
  tx(c,'i = '+num(s.i,2),24,30,{s:16,w:600})}};

F.ordre1={d:'auto',
 t:{fr:'Système du premier ordre : la réponse à un échelon',en:'First-order system: step response'},
 eq:'<b>y(t)</b> = K · e · (1 − e<sup>−t/τ</sup>)',
 intro:{fr:"On applique d'un coup une consigne e (un échelon) à un four, un moteur ou une cuve. La sortie y monte progressivement : K dit jusqu'où, τ dit à quelle vitesse.",en:"A step input e is applied to an oven, a motor or a tank. The output y rises gradually: K says how far, τ says how fast."},
 note:{fr:"Au bout de τ, la sortie a fait 63 % du chemin ; au bout de 3τ, 95 %. C'est la base du réglage des régulateurs.",en:"After τ, the output has covered 63% of the way; after 3τ, 95%. This is the basis for tuning controllers."},
 p:[{k:'e',l:{fr:'Échelon e',en:'Step e'},u:'',min:1,max:10,st:.5,v:5},{k:'K',l:{fr:'Gain statique K',en:'Static gain K'},u:'',min:.5,max:3,st:.1,v:1.5},{k:'tau',l:{fr:'Constante de temps τ',en:'Time constant τ'},u:'s',min:.5,max:8,st:.1,v:3}],
 calc:function(p){var yf=p.K*p.e;return{yf:yf,lines:['y∞ = K · e = <b>'+num(yf,2)+'</b>','t(63 %) = τ = <b>'+num(p.tau,1)+' s</b>','t(95 %) = 3τ = <b>'+num(3*p.tau,1)+' s</b>']}},
 draw:function(c,t,p,s){var x0=60,x1=530,y0=290,y1=50,Tw=30,ym=Math.max(s.yf,p.e)*1.15;function X(tt){return x0+(x1-x0)*tt/Tw}function Y(v){return y0-(y0-y1)*v/ym}
  arrow(c,x0,y0,x1+8,y0,INK,2);arrow(c,x0,y0,x0,y1-14,INK,2);tx(c,'t (s)',x1+6,y0-14,{s:13,c:SEC,a:'right'});
  for(var k=5;k<=Tw;k+=5){ln(c,[X(k),y0,X(k),y0+5],INK,1.5);tx(c,''+k,X(k),y0+16,{s:12,c:SEC,a:'center'})}
  ln(c,[x0,Y(p.e),x1,Y(p.e)],SEC,1.6,[7,5]);tx(c,'e',x1,Y(p.e)-10,{s:13,c:SEC,a:'right'});
  var tc=RM?Tw:((t/1000)*4)%(Tw+6);if(tc>Tw)tc=Tw;var pts=[];for(var u=0;u<=tc;u+=.2)pts.push(X(u),Y(s.yf*(1-Math.exp(-u/p.tau))));if(pts.length>2)ln(c,pts,MUS,3.4);
  var y63=Y(.632*s.yf);ln(c,[x0,y63,X(p.tau),y63,X(p.tau),y0],RED,1.4,[4,4]);tx(c,'63 %',x0+6,y63-10,{s:12,c:RED});tx(c,'τ',X(p.tau),y0+30,{s:14,w:600,c:RED,a:'center'});
  if(3*p.tau<Tw){var y95=Y(.95*s.yf);ln(c,[X(3*p.tau),y95,X(3*p.tau),y0],RED,1.2,[3,4]);tx(c,'3τ',X(3*p.tau),y0+30,{s:14,w:600,c:RED,a:'center'})}
  ln(c,[x0,Y(s.yf),x1,Y(s.yf)],MUS,1.2,[2,4]);tx(c,'y∞ = '+num(s.yf,2),x1-4,Y(s.yf)-12,{s:14,w:600,c:MUS,a:'right',bg:'#fff'});
  if(pts.length>2){c.fillStyle=MUS;c.beginPath();c.arc(pts[pts.length-2],pts[pts.length-1],5,0,7);c.fill()}}};

var BIT=[{fr:'0 : contact ouvert',en:'0: contact open'},{fr:'1 : contact fermé',en:'1: contact closed'}];
F.logique={d:'autom',
 t:{fr:'Logique à contacts : ET, OU',en:'Ladder logic: AND, OR'},
 eq:'<b>S</b> = (A · B) + C',
 intro:{fr:"Le schéma à contacts (langage « ladder » des automates) : A et B en série font un ET, C en parallèle fait un OU. La bobine S s'allume si le courant trouve un chemin.",en:"The ladder diagram used by PLCs: A and B in series make an AND, C in parallel makes an OR. Coil S energises if current finds a path."},
 note:{fr:"Série = ET, parallèle = OU. Exemple : une presse démarre si les deux mains appuient (A ET B) ou si le régleur force la marche (C).",en:"Series = AND, parallel = OR. Example: a press starts if both hands press (A AND B) or if the setter forces it (C)."},
 p:[{k:'A',l:{fr:'Entrée A',en:'Input A'},ch:BIT,v:1},{k:'B',l:{fr:'Entrée B',en:'Input B'},ch:BIT,v:0},{k:'C',l:{fr:'Entrée C',en:'Input C'},ch:BIT,v:0}],
 calc:function(p){var ab=p.A&&p.B,S=(ab||p.C)?1:0;return{S:S,ab:ab?1:0,lines:['A · B = '+p.A+' · '+p.B+' = <b>'+(ab?1:0)+'</b>','S = (A · B) + C = '+(ab?1:0)+' + '+p.C+' = <b>'+S+'</b>',S?'<span class="ok">'+(EN?'Coil S energised':'Bobine S alimentée')+'</span>':'<span class="ko">'+(EN?'No path: S off':'Aucun chemin : S éteinte')+'</span>']}},
 draw:function(c,t,p,s){var xl=50,xr=510,y1=130,y2=230;ln(c,[xl,50,xl,300],INK,4);ln(c,[xr,50,xr,300],INK,4);tx(c,'+24 V',xl,36,{s:13,c:SEC,a:'center'});tx(c,'0 V',xr,36,{s:13,c:SEC,a:'center'});
  function contact(x,y,on,lab){ln(c,[x-14,y-16,x-14,y+16],INK,3);ln(c,[x+14,y-16,x+14,y+16],INK,3);if(on){c.fillStyle=GOLD;c.fillRect(x-11,y-3,22,6)}tx(c,lab,x,y-30,{s:16,w:600,a:'center'});tx(c,on?'1':'0',x,y+32,{s:14,c:on?MUS:SEC,a:'center'})}
  var xa=150,xb=260,xn=340,xc=420;
  ln(c,[xl,y1,xa-14,y1],INK,2.4);ln(c,[xa+14,y1,xb-14,y1],INK,2.4);ln(c,[xb+14,y1,xc-24,y1],INK,2.4);ln(c,[xc+24,y1,xr,y1],INK,2.4);
  ln(c,[xl,y2,xa+30,y2],INK,2.4);ln(c,[xa+58,y2,xn,y2,xn,y1],INK,2.4);
  contact(xa,y1,p.A,'A');contact(xb,y1,p.B,'B');contact(xa+44,y2,p.C,'C');
  c.beginPath();c.arc(xc,y1,22,0,7);c.fillStyle=s.S?'#F2DFA6':'#fff';c.fill();c.strokeStyle=INK;c.lineWidth=2.6;c.stroke();tx(c,'S',xc,y1,{s:17,w:600,a:'center'});
  // courant
  var segs=[];if(s.ab)segs.push([xl,y1,xn,y1]);if(p.C)segs.push([xl,y2,xn,y2],[xn,y2,xn,y1]);if(s.S)segs.push([xn,y1,xr,y1]);
  segs.forEach(function(g){var L=Math.hypot(g[2]-g[0],g[3]-g[1]);for(var d=((RM?0:t/12)%24);d<L;d+=24){var u=d/L;c.fillStyle=MUS;c.beginPath();c.arc(lerp(g[0],g[2],u),lerp(g[1],g[3],u),3.6,0,7);c.fill()}});
  tx(c,s.S?(EN?'S = 1: machine runs':'S = 1 : la machine tourne'):(EN?'S = 0':'S = 0'),W/2,300,{s:16,w:600,c:s.S?MUS:SEC,a:'center'})}};

var LEDS=[{fr:'LED rouge (Uf ≈ 2,0 V)',en:'Red LED (Vf ≈ 2.0 V)',Uf:2.0,c:'#C0504D'},{fr:'LED verte (Uf ≈ 2,2 V)',en:'Green LED (Vf ≈ 2.2 V)',Uf:2.2,c:'#4E9A6E'},{fr:'LED bleue (Uf ≈ 3,0 V)',en:'Blue LED (Vf ≈ 3.0 V)',Uf:3.0,c:'#4A6FB5'},{fr:'LED blanche (Uf ≈ 3,1 V)',en:'White LED (Vf ≈ 3.1 V)',Uf:3.1,c:'#C9A227'}];
function e12(r){var S=[1,1.2,1.5,1.8,2.2,2.7,3.3,3.9,4.7,5.6,6.8,8.2],d=Math.pow(10,Math.floor(Math.log10(r)));for(var i=0;i<S.length;i++)if(S[i]*d>=r-1e-9)return S[i]*d;return 10*d}
F.led={d:'electronique',
 t:{fr:"La résistance d'une LED",en:'Choosing an LED resistor'},
 eq:'<b>R</b> = '+fr('U<sub>alim</sub> − U<sub>f</sub>','I'),
 intro:{fr:"Une LED ne se branche jamais seule : la résistance en série absorbe l'excédent de tension et fixe le courant. C'est le premier calcul de tout montage Arduino.",en:"An LED is never connected alone: the series resistor drops the extra voltage and sets the current. It is the first calculation of any Arduino circuit."},
 note:{fr:"On prend la valeur normalisée juste au-dessus (série E12). Sans résistance, le courant n'est limité par rien et la LED grille.",en:"Take the next standard value up (E12 series). Without a resistor nothing limits the current and the LED burns out."},
 p:[{k:'U',l:{fr:'Alimentation',en:'Supply'},u:'V',min:3,max:24,st:.1,v:5},{k:'c',l:{fr:'Couleur',en:'Colour'},ch:LEDS,v:0},{k:'I',l:{fr:'Courant voulu I',en:'Target current I'},u:'mA',min:2,max:30,st:1,v:15}],
 calc:function(p){var L=LEDS[p.c],du=p.U-L.Uf;if(du<=0)return{ok:0,I:0,lines:['<span class="ko">'+(EN?'Supply below the LED voltage: it stays off':"Alimentation trop faible : la LED reste éteinte")+'</span>']};
  var R=du/(p.I/1000),Rn=e12(R),In=du/Rn*1000,P=du*In/1000;
  return{ok:1,I:In,col:L.c,lines:['R = ('+num(p.U,1)+' − '+num(L.Uf,1)+') / '+num(p.I/1000,3)+' = <b>'+num(R,0)+' Ω</b>',(EN?'Standard value: ':'Valeur normalisée : ')+'<b>'+num(Rn,0)+' Ω</b> → I = '+num(In,1)+' mA','P<sub>R</sub> = '+num(P*1000,0)+' mW'+(P>.25?' <span class="ko">'+(EN?'(use a 0.5 W resistor)':'(prendre une résistance 0,5 W)')+'</span>':' (¼ W '+(EN?'is enough':'suffit')+')')]}},
 draw:function(c,t,p,s){var x0=90,y0=80,x1=470,y1=270;ln(c,[x0,y0,x1,y0,x1,y1,x0,y1,x0,y0],INK,3);
  if(s.ok){var per=2*(x1-x0+y1-y0),n=22,sp=10+s.I*8;for(var j=0;j<n;j++){var d=((RM?0:t*sp/1000)+j*per/n)%per,x,y;
   if(d<x1-x0){x=x0+d;y=y0}else if(d<x1-x0+y1-y0){x=x1;y=y0+d-(x1-x0)}else if(d<2*(x1-x0)+y1-y0){x=x1-(d-(x1-x0)-(y1-y0));y=y1}else{x=x0;y=y1-(d-2*(x1-x0)-(y1-y0))}c.fillStyle=BLUE;c.beginPath();c.arc(x,y,3.6,0,7);c.fill()}}
  c.fillStyle='#fff';c.fillRect(x0-20,150,40,40);ln(c,[x0-22,160,x0+22,160],INK,3.4);ln(c,[x0-12,176,x0+12,176],INK,5);tx(c,num(p.U,1)+' V',x0+30,170,{s:15,w:600,c:MUS});
  c.fillStyle='#fff';c.fillRect(230,y0-14,100,28);c.strokeStyle=INK;c.lineWidth=2.6;c.strokeRect(235,y0-11,90,22);tx(c,'R',280,y0-30,{s:16,w:600,a:'center'});
  var ly=175,col=LEDS[p.c].c;if(s.ok){var k=Math.min(1,s.I/25),g=c.createRadialGradient(x1,ly,4,x1,ly,30+50*k);g.addColorStop(0,col+'AA');g.addColorStop(1,col+'00');c.fillStyle=g;c.beginPath();c.arc(x1,ly,30+50*k,0,7);c.fill()}
  c.fillStyle='#fff';c.fillRect(x1-18,ly-24,36,48);c.beginPath();c.moveTo(x1-16,ly-16);c.lineTo(x1+16,ly-16);c.lineTo(x1,ly+12);c.closePath();c.fillStyle=s.ok?col:'#fff';c.fill();c.strokeStyle=INK;c.lineWidth=2.4;c.stroke();ln(c,[x1-16,ly+12,x1+16,ly+12],INK,2.6);
  arrow(c,x1+20,ly-6,x1+40,ly-22,SEC,1.6);arrow(c,x1+22,ly+6,x1+42,ly-10,SEC,1.6);
  tx(c,s.ok?'I = '+num(s.I,1)+' mA':(EN?'off':'éteinte'),x1-30,ly+52,{s:15,w:600,c:BLUE,a:'right'})}};

F.triphase={d:'elec',
 t:{fr:'La puissance en triphasé',en:'Three-phase power'},
 eq:'<b>P</b> = √3 · U · I · cos φ',
 intro:{fr:"Les moteurs industriels sont alimentés en triphasé : trois tensions décalées de 120°. Le cos φ dit quelle part de la puissance apparente devient vraiment du travail.",en:"Industrial motors run on three-phase power: three voltages 120° apart. The power factor cos φ says what share of apparent power really does work."},
 note:{fr:"Un mauvais cos φ fait circuler plus de courant pour la même puissance utile : câbles plus gros et pénalités du fournisseur. On le corrige avec des condensateurs.",en:"A poor power factor means more current for the same useful power: bigger cables and utility penalties. Capacitors correct it."},
 p:[{k:'U',l:{fr:'Tension entre phases U',en:'Line voltage U'},u:'V',min:230,max:690,st:10,v:400},{k:'I',l:{fr:'Courant de ligne I',en:'Line current I'},u:'A',min:1,max:100,st:1,v:20},{k:'cp',l:{fr:'Facteur de puissance cos φ',en:'Power factor cos φ'},u:'',min:.5,max:1,st:.01,v:.85}],
 calc:function(p){var S=Math.sqrt(3)*p.U*p.I,P=S*p.cp,Q=S*Math.sin(Math.acos(p.cp));return{S:S,P:P,Q:Q,phi:Math.acos(p.cp),lines:['S = √3 · U · I = <b>'+num(S/1000,1)+' kVA</b>','P = S · cos φ = <b>'+num(P/1000,1)+' kW</b>','Q = S · sin φ = '+num(Q/1000,1)+' kvar','φ = '+num(Math.acos(p.cp)*180/Math.PI,0)+'°']}},
 draw:function(c,t,p,s){var cx=150,cy=170,R=105,w=RM?0:t/1000*1.2,cols=[INK,MUS,BLUE];c.beginPath();c.arc(cx,cy,R,0,7);c.strokeStyle=G2;c.lineWidth=1.4;c.stroke();
  for(var k=0;k<3;k++){var a=w-k*2*Math.PI/3;arrow(c,cx,cy,cx+R*Math.cos(a),cy-R*Math.sin(a),cols[k],3);var ai=a-s.phi,ri=R*.62;ln(c,[cx,cy,cx+ri*Math.cos(ai),cy-ri*Math.sin(ai)],cols[k],2,[5,4])}
  tx(c,EN?'voltages (solid), currents (dashed)':'tensions (traits pleins), courants (tirets)',cx,cy+R+26,{s:12,c:SEC,a:'center'});
  var px=310,py=260,sc=200/Math.max(s.S,1);var Pw=s.P*sc,Qh=s.Q*sc;c.fillStyle='rgba(201,154,46,.12)';c.beginPath();c.moveTo(px,py);c.lineTo(px+Pw,py);c.lineTo(px+Pw,py-Qh);c.closePath();c.fill();
  arrow(c,px,py,px+Pw,py,MUS,3.4);arrow(c,px+Pw,py,px+Pw,py-Qh,BLUE,2.6);arrow(c,px,py,px+Pw,py-Qh,INK,2.6);
  tx(c,'P = '+num(s.P/1000,1)+' kW',px+Pw/2,py+20,{s:14,w:600,c:MUS,a:'center'});tx(c,'Q',px+Pw+10,py-Qh/2,{s:14,w:600,c:BLUE});tx(c,'S = '+num(s.S/1000,1)+' kVA',px+Pw/2-10,py-Qh/2-16,{s:14,w:600,a:'right',bg:'#fff'});
  c.beginPath();c.arc(px,py,34,-s.phi,0);c.strokeStyle=RED;c.lineWidth=2;c.stroke();tx(c,'φ',px+42,py-10,{s:15,w:600,c:RED})}};

F.eolienne={d:'energie',
 t:{fr:"La puissance d'une éolienne",en:'Wind turbine power'},
 eq:'<b>P</b> = ½ · ρ · S · v³ · C<sub>p</sub>',
 intro:{fr:"Le vent qui traverse le disque des pales transporte une énergie qui croît avec le cube de sa vitesse. Le coefficient Cp dit quelle part l'éolienne récupère.",en:"Wind crossing the rotor disc carries energy that grows with the cube of its speed. The coefficient Cp says what share the turbine captures."},
 note:{fr:"Vent × 2 donne puissance × 8. La limite de Betz interdit de dépasser Cp = 0,59 ; les bonnes machines atteignent 0,45 à 0,50.",en:"Wind × 2 gives power × 8. Betz's limit caps Cp at 0.59; good machines reach 0.45 to 0.50."},
 p:[{k:'v',l:{fr:'Vitesse du vent v',en:'Wind speed v'},u:'m/s',min:3,max:20,st:.5,v:10},{k:'D',l:{fr:'Diamètre du rotor D',en:'Rotor diameter D'},u:'m',min:20,max:160,st:1,v:100},{k:'cp',l:{fr:'Coefficient Cp',en:'Coefficient Cp'},u:'',min:.2,max:.59,st:.01,v:.42}],
 calc:function(p){var S=Math.PI*p.D*p.D/4,P=.5*1.225*S*Math.pow(p.v,3)*p.cp;return{P:P,lines:['S = π·D²/4 = <b>'+num(S,0)+' m²</b>','P = ½ × 1,225 × '+num(S,0)+' × '+num(p.v,1)+'³ × '+num(p.cp,2),'P = <b>'+num(P/1e6,2)+' MW</b>']}},
 draw:function(c,t,p,s){var hx=330,hy=120,L=25+p.D*.55,a=RM?0:t/1000*p.v/p.D*12;
  ln(c,[hx-7,330,hx-3,hy+10],INK,3);ln(c,[hx+7,330,hx+3,hy+10],INK,3);c.fillStyle='#fff';c.fillRect(hx-4,hy-9,40,18);c.strokeStyle=INK;c.lineWidth=2.4;c.strokeRect(hx-4,hy-9,40,18);
  for(var k=0;k<3;k++){var b=a+k*2*Math.PI/3;c.save();c.translate(hx,hy);c.rotate(b);c.beginPath();c.moveTo(0,-5);c.quadraticCurveTo(L*.3,-12,L,-2);c.lineTo(L,2);c.quadraticCurveTo(L*.3,6,0,5);c.closePath();c.fillStyle='#EEF1F3';c.fill();c.stroke();c.restore()}
  c.beginPath();c.arc(hx,hy,8,0,7);c.fillStyle=INK;c.fill();
  for(var j=0;j<9;j++){var y=40+j*32,x=((RM?0:t*p.v*6/1000)+j*67)%300-40;ln(c,[x,y,x+40,y],'#9DBBD8',2.4);arrow(c,x+30,y,x+48,y,'#9DBBD8',2)}
  tx(c,'v = '+num(p.v,1)+' m/s',20,24,{s:15,w:600,c:BLUE});tx(c,'P = '+num(s.P/1e6,2)+' MW',W-20,300,{s:17,w:600,c:MUS,a:'right',bg:'#fff'});tx(c,'D = '+num(p.D,0)+' m',W-20,326,{s:14,c:SEC,a:'right'})}};

F.gaz={d:'thermo',
 t:{fr:'La loi des gaz parfaits',en:'The ideal gas law'},
 eq:'<b>P</b> · V = n · R · T',
 intro:{fr:"Des molécules enfermées sous un piston. Plus elles sont chaudes, plus elles vont vite et frappent fort les parois : la pression monte. Moins de volume, plus de chocs.",en:"Molecules trapped under a piston. The hotter they are, the faster they move and the harder they hit the walls: pressure rises. Less volume, more impacts."},
 note:{fr:"Les températures s'écrivent en kelvins (T en K = T en °C + 273). Doubler T à volume constant double la pression : c'est pourquoi une bouteille de gaz au soleil est dangereuse.",en:"Temperatures are in kelvin (K = °C + 273). Doubling T at constant volume doubles the pressure: that is why a gas bottle in the sun is dangerous."},
 p:[{k:'T',l:{fr:'Température T',en:'Temperature T'},u:'K',min:200,max:900,st:10,v:300},{k:'V',l:{fr:'Volume V',en:'Volume V'},u:'L',min:2,max:20,st:.5,v:10},{k:'n',l:{fr:'Quantité n',en:'Amount n'},u:'mol',min:.1,max:2,st:.05,v:.5}],
 calc:function(p){var P=p.n*8.314*p.T/(p.V/1000);return{P:P,lines:['T = '+num(p.T,0)+' K = '+num(p.T-273,0)+' °C','P = n·R·T / V = '+num(p.n,2)+' × 8,314 × '+num(p.T,0)+' / '+num(p.V/1000,4),'P = <b>'+num(P/1e5,2)+' bar</b>']}},
 draw:function(c,t,p,s){var bx=60,by=60,bh=240,bw=60+p.V*14;c.fillStyle='#F7F2E4';c.fillRect(bx,by,bw,bh);ln(c,[bx+bw+30,by,bx,by,bx,by+bh,bx+bw+30,by+bh],INK,3);
  c.fillStyle='#D3DAE0';c.fillRect(bx+bw,by-6,14,bh+12);c.strokeStyle=INK;c.lineWidth=2.4;c.strokeRect(bx+bw,by-6,14,bh+12);ln(c,[bx+bw+14,by+bh/2,bx+bw+60,by+bh/2],INK,5);
  var N=Math.round(p.n*40),sp=Math.sqrt(p.T)*9;if(!s.pp||s.pp.length!==N)s.pp=Array.from({length:N},function(){var a=Math.random()*7;return{x:Math.random(),y:Math.random(),a:a}});
  var dt=Math.min(50,t-(s.lt||t));s.lt=t;s.pp.forEach(function(q){if(!RM){q.x+=Math.cos(q.a)*sp*dt/1000/bw;q.y+=Math.sin(q.a)*sp*dt/1000/bh;if(q.x<0||q.x>1){q.a=Math.PI-q.a;q.x=Math.max(0,Math.min(1,q.x))}if(q.y<0||q.y>1){q.a=-q.a;q.y=Math.max(0,Math.min(1,q.y))}}
   c.fillStyle=p.T>600?RED:p.T>350?MUS:BLUE;c.beginPath();c.arc(bx+6+q.x*(bw-12),by+6+q.y*(bh-12),4,0,7);c.fill()});
  var gx=470,gy=120,gr=55,f=Math.min(1,s.P/1e6);c.beginPath();c.arc(gx,gy,gr,0,7);c.fillStyle='#fff';c.fill();c.strokeStyle=INK;c.lineWidth=2.6;c.stroke();
  for(var k=0;k<=10;k++){var b=Math.PI*.75+k/10*Math.PI*1.5;ln(c,[gx+(gr-8)*Math.cos(b),gy+(gr-8)*Math.sin(b),gx+(gr-2)*Math.cos(b),gy+(gr-2)*Math.sin(b)],INK,1.6)}
  var b=Math.PI*.75+f*Math.PI*1.5;arrow(c,gx,gy,gx+(gr-12)*Math.cos(b),gy+(gr-12)*Math.sin(b),RED,2.6);tx(c,'0',gx-34,gy+44,{s:11,c:SEC});tx(c,'10 bar',gx+16,gy+44,{s:11,c:SEC});
  tx(c,'P = '+num(s.P/1e5,2)+' bar',gx,gy+gr+30,{s:16,w:600,c:RED,a:'center'});tx(c,'T = '+num(p.T,0)+' K',gx,gy+gr+56,{s:14,w:600,c:MUS,a:'center'})}};

var FLU=[{fr:'Eau à 20 °C',en:'Water at 20 °C',nu:1.0e-6},{fr:'Air à 20 °C',en:'Air at 20 °C',nu:1.5e-5},{fr:'Huile hydraulique',en:'Hydraulic oil',nu:4.6e-5},{fr:'Huile lourde',en:'Heavy oil',nu:5e-4}];
F.reynolds={d:'fluides',
 t:{fr:"Le nombre de Reynolds : laminaire ou turbulent ?",en:'Reynolds number: laminar or turbulent?'},
 eq:'<b>Re</b> = '+fr('V · D','ν'),
 intro:{fr:"Le même tuyau, deux écoulements : en filets bien rangés (laminaire) ou en tourbillons (turbulent). Le nombre de Reynolds compare l'inertie du fluide à sa viscosité.",en:"Same pipe, two flows: neat layers (laminar) or eddies (turbulent). The Reynolds number compares the fluid's inertia with its viscosity."},
 note:{fr:"Re < 2 000 : laminaire. Re > 4 000 : turbulent. Entre les deux, transition. Le régime change tout : pertes de charge, échanges de chaleur, mélange.",en:"Re < 2,000: laminar. Re > 4,000: turbulent. In between, transition. The regime changes everything: pressure losses, heat transfer, mixing."},
 p:[{k:'V',l:{fr:'Vitesse V',en:'Velocity V'},u:'m/s',min:.01,max:3,st:.01,v:.2},{k:'D',l:{fr:'Diamètre D',en:'Diameter D'},u:'mm',min:5,max:200,st:1,v:25},{k:'f',l:{fr:'Fluide',en:'Fluid'},ch:FLU,v:0}],
 calc:function(p){var Re=p.V*p.D/1000/FLU[p.f].nu,rg=Re<2000?0:Re<4000?1:2,N=EN?['laminar','transition','turbulent']:['laminaire','transition','turbulent'];
  return{Re:Re,rg:rg,lines:['ν = '+FLU[p.f].nu.toExponential(1).replace('.',EN?'.':',')+' m²/s','Re = '+num(p.V,2)+' × '+num(p.D/1000,3)+' / ν = <b>'+num(Re,0)+'</b>','<span class="'+(rg===0?'ok':rg===2?'ko':'')+'">'+(EN?'Regime: ':'Régime : ')+N[rg]+'</span>']}},
 draw:function(c,t,p,s){var y0=110,y1=250,yc=(y0+y1)/2,hr=(y1-y0)/2,tu=s.Re<2000?0:Math.min(1,(s.Re-2000)/4000);
  c.fillStyle='#E3ECF5';c.fillRect(20,y0,520,y1-y0);ln(c,[20,y0,540,y0],INK,3);ln(c,[20,y1,540,y1],INK,3);
  var sp=RM?0:t/1000*60;for(var k=1;k<10;k++){var yy=y0+k*(y1-y0)/10,eta=(yy-yc)/hr,vl=1-eta*eta,pts=[];
   for(var x=20;x<=540;x+=6){var n=tu*(Math.sin(x*.07+k*1.7+sp*.09)*8+Math.sin(x*.023-sp*.05+k)*10);pts.push(x,Math.max(y0+3,Math.min(y1-3,yy+n)))}
   ln(c,pts,k===5?RED:'#7E9DBE',k===5?2.6:1.6);var vel=tu>.5?1:vl;var xd=20+((sp*vel*3+k*40)%520);c.fillStyle=BLUE;c.beginPath();c.arc(xd,yy,3.4,0,7);c.fill()}
  var px=470;for(var k=1;k<10;k++){var yy=y0+k*(y1-y0)/10,eta=(yy-yc)/hr,v=tu>.5?.9-.15*eta*eta:1-eta*eta;arrow(c,px,yy,px+8+50*v,yy,MUS,1.8)}
  tx(c,'Re = '+num(s.Re,0),24,60,{s:18,w:600});tx(c,[EN?'LAMINAR':'LAMINAIRE','TRANSITION','TURBULENT'][s.rg],24,86,{s:15,w:600,c:s.rg===2?RED:s.rg===1?MUS:'#2A7262'});
  tx(c,EN?'velocity profile':'profil de vitesse',W-20,y1+24,{s:13,c:SEC,a:'right'})}};

F.transfert={d:'info',
 t:{fr:"Le temps de transfert d'un fichier",en:'File transfer time'},
 eq:'<b>t</b> = '+fr('taille × 8','débit'),
 intro:{fr:"Les fichiers se mesurent en octets, les réseaux en bits par seconde. Un octet vaut 8 bits : c'est le piège classique quand on estime un téléchargement.",en:"Files are measured in bytes, networks in bits per second. One byte is 8 bits: the classic trap when estimating a download."},
 note:{fr:"Une box à 100 Mbit/s télécharge au mieux 12,5 Mo par seconde. En pratique, comptez 10 à 20 % de moins (protocoles, partage de la ligne).",en:"A 100 Mbit/s connection downloads at best 12.5 MB per second. In practice expect 10 to 20% less (protocols, shared line)."},
 p:[{k:'M',l:{fr:'Taille du fichier',en:'File size'},u:'Mo',min:1,max:5000,st:1,v:700},{k:'d',l:{fr:'Débit du réseau',en:'Network speed'},u:'Mbit/s',min:1,max:1000,st:1,v:20},{k:'e',l:{fr:'Efficacité',en:'Efficiency'},u:'%',min:50,max:100,st:1,v:85}],
 calc:function(p){var t=p.M*8/(p.d*p.e/100);function hms(x){if(x<60)return num(x,1)+' s';if(x<3600)return Math.floor(x/60)+' min '+Math.round(x%60)+' s';return Math.floor(x/3600)+' h '+Math.round(x%3600/60)+' min'}
  return{t:t,lines:[num(p.M,0)+' Mo × 8 = <b>'+num(p.M*8,0)+' Mbit</b>',(EN?'Useful speed: ':'Débit utile : ')+num(p.d*p.e/100,1)+' Mbit/s','t = <b>'+hms(t)+'</b>']}},
 draw:function(c,t,p,s){function pc(x,y,lab){c.fillStyle='#fff';c.fillRect(x,y,110,76);c.strokeStyle=INK;c.lineWidth=2.6;c.strokeRect(x,y,110,76);c.fillStyle='#E3ECF5';c.fillRect(x+8,y+8,94,52);ln(c,[x+35,y+76,x+30,y+96,x+80,y+96,x+75,y+76],INK,2.4);tx(c,lab,x+55,y+118,{s:14,w:600,a:'center'})}
  pc(30,70,EN?'Server':'Serveur');pc(420,70,EN?'Your PC':'Ton PC');ln(c,[140,120,420,120],INK,3);
  var n=Math.max(2,Math.min(12,Math.round(Math.log10(p.d)*4))),sp=40+Math.log10(p.d)*70;for(var k=0;k<n;k++){var x=150+((RM?0:t*sp/1000)+k*260/n)%260;c.fillStyle=MUS;c.fillRect(x,112,14,16);c.strokeStyle=INK;c.lineWidth=1.2;c.strokeRect(x,112,14,16)}
  var vis=Math.min(8,Math.max(1.5,Math.log10(s.t+1)*3)),f=RM?1:((t/1000)%(vis+1.2))/vis;f=Math.min(1,f);
  c.strokeStyle=INK;c.lineWidth=2.4;c.strokeRect(60,250,440,26);c.fillStyle=GOLD;c.fillRect(63,253,434*f,20);tx(c,Math.round(f*100)+' %',280,263,{s:14,w:600,a:'center'});
  tx(c,EN?'(progress bar sped up)':'(barre accélérée)',280,296,{s:12,c:SEC,a:'center'});tx(c,num(p.d,0)+' Mbit/s',280,96,{s:15,w:600,c:MUS,a:'center'})}};

/* ---------- formules complémentaires (formules-plus.js) : carte à courbe animée ---------- */
function sci(y){if(!isFinite(y))return '∞';if(y===0)return '0';var a=Math.abs(y);if(a!==0&&(a>=1e7||a<1e-3)){var e=Math.floor(Math.log10(a)),m=y/Math.pow(10,e);return num(m,2)+' × 10<sup>'+e+'</sup>'}
 return num(y,a>=1000?0:undefined)}
function sciT(y){return sci(y).replace(/<sup>(-?\d+)<\/sup>/,'^$1')}
function plus(s){var k0=s.v[0][0];
 var m={d:s.d,gen:1,t:{fr:s.t[0],en:s.t[1]},eq:s.eq,note:{fr:s.n[0],en:s.n[1]},
  p:s.v.map(function(a){return {k:a[0],l:{fr:a[1],en:a[2]},u:a[3],min:a[4],max:a[5],st:a[6],v:a[7]}}),
  calc:function(p){var y=s.f(p),l=[(s.r[0]?s.r[0]+' = ':'')+'<b>'+sci(y)+' '+s.r[1]+'</b>'];if(s.x)try{l=l.concat(s.x(p,y))}catch(e){}return {y:y,lines:l}},
  draw:function(c,t,p,st){var q=m.p[0],lo=q.min,hi=q.max,lg=lo>0&&hi/lo>=1000,X0=78,X1=530,Y0=44,Y1=282,N=80,xs=[],ys=[],i,pp={};
   for(var kk in p)pp[kk]=p[kk];
   for(i=0;i<=N;i++){var u=i/N,x=lg?lo*Math.pow(hi/lo,u):lo+(hi-lo)*u;pp[k0]=x;var y=s.f(pp);xs.push(x);ys.push(isFinite(y)?y:NaN)}
   var mn=0,mx=0;ys.forEach(function(y){if(y===y){mn=Math.min(mn,y);mx=Math.max(mx,y)}});if(mx===mn)mx=mn+1;var pad=(mx-mn)*.08;mx+=pad;if(mn<0)mn-=pad;
   function sx(x){return X0+(X1-X0)*(lg?Math.log(x/lo)/Math.log(hi/lo):(x-lo)/(hi-lo))}function sy(y){return Y1-(Y1-Y0)*(y-mn)/(mx-mn)}
   c.fillStyle=SOFT;c.beginPath();c.moveTo(sx(xs[0]),sy(Math.max(mn,0)));for(i=0;i<=N;i++)if(ys[i]===ys[i])c.lineTo(sx(xs[i]),sy(ys[i]));c.lineTo(sx(xs[N]),sy(Math.max(mn,0)));c.closePath();c.globalAlpha=.7;c.fill();c.globalAlpha=1;
   arrow(c,X0,Y1+6,X1+18,Y1+6,INK,2);arrow(c,X0,Y1+6,X0,Y0-24,INK,2);if(mn<0)ln(c,[X0,sy(0),X1,sy(0)],SEC,1,[4,4]);
   c.strokeStyle=GOLD;c.lineWidth=3.4;c.lineJoin='round';c.beginPath();var on=0;for(i=0;i<=N;i++){if(ys[i]!==ys[i]){on=0;continue}var X=sx(xs[i]),Y=sy(ys[i]);if(on)c.lineTo(X,Y);else c.moveTo(X,Y);on=1}c.stroke();
   tx(c,num(lo,dec(q.st)),X0,Y1+24,{s:12,c:SEC,a:'center'});tx(c,num(hi,dec(q.st)),X1,Y1+24,{s:12,c:SEC,a:'center'});
   tx(c,T(q.l)+(q.u?' ('+q.u+')':'')+(lg?(EN?' · log scale':' · échelle log'):''),(X0+X1)/2,Y1+40,{s:13,w:600,a:'center'});
   tx(c,(s.r[0]||'')+' ('+s.r[1]+')',X0+8,Y0-20,{s:13,w:600});tx(c,sciT(mx-pad),X0-8,sy(mx-pad),{s:11,c:SEC,a:'right'});tx(c,sciT(Math.max(mn,0)===0&&mn>=0?0:mn),X0-8,sy(mn<0?mn:0),{s:11,c:SEC,a:'right'});
   if(!RM){var v=(t/4200)%1,j=Math.min(N,Math.floor(v*N));if(ys[j]===ys[j]){c.fillStyle=INK;c.globalAlpha=.55;c.beginPath();c.arc(sx(xs[j]),sy(ys[j]),4.5,0,7);c.fill();c.globalAlpha=1}}
   var cy=st.y;if(isFinite(cy)){var cx=sx(Math.min(hi,Math.max(lo,p[k0]))),Y=sy(cy);ln(c,[cx,Y1+6,cx,Y],RED,1.3,[5,4]);ln(c,[X0,Y,cx,Y],RED,1.3,[5,4]);
    var r=7+(RM?0:Math.sin(t/260)*1.6);c.fillStyle='#fff';c.strokeStyle=RED;c.lineWidth=3;c.beginPath();c.arc(cx,Y,r,0,7);c.fill();c.stroke();
    tx(c,sciT(cy)+' '+s.r[1],cx>X1-120?cx-14:cx+14,Math.max(Y0,Y-18),{s:14,w:600,c:RED,a:cx>X1-120?'right':'left',bg:'#fff'})}}};
 return m}
var PLUS=(window.CNPlus&&window.CNPlus.formules)||[],UN=(window.CNPlus&&window.CNPlus.unites)||{},UD=(window.CNPlus&&window.CNPlus.unitesDomaine)||{};
PLUS.forEach(function(s){if(!F[s.id])F[s.id]=plus(s)});

/* ---------- convertisseur d'unités ---------- */
function toBase(g,i,v){if(!g.t)return v*g.u[i][1];return i===0?v+273.15:i===1?v:(v-32)*5/9+273.15}
function fromBase(g,i,b){if(!g.t)return b/g.u[i][1];return i===0?b-273.15:i===1?b:(b-273.15)*9/5+32}
function cf(v){var a=Math.abs(v);if(a<1e-12)return '0';if(a>=1e7||a<1e-3)return sci(v);return (+v.toPrecision(5)).toLocaleString(EN?'en-GB':'fr-FR',{maximumFractionDigits:6})}
function convHTML(gs){return '<div class="fx-conv"><h3>'+(EN?'Unit converter':'Convertisseur d\'unités')+'</h3><p class="fx-cvh">'+(EN?'Pick a quantity, type a value: the table gives it in every unit.':'Choisissez une grandeur, tapez une valeur : le tableau la donne dans toutes les unités usuelles.')+'</p>'+
 '<div class="fx-cvr"><label class="fx-c"><span>'+(EN?'Quantity':'Grandeur')+'</span><select data-r="g">'+gs.map(function(k){return '<option value="'+k+'">'+T(UN[k])+'</option>'}).join('')+'</select></label>'+
 '<label class="fx-c"><span>'+(EN?'Value':'Valeur')+'</span><input type="number" data-r="v" value="1" step="any"></label><label class="fx-c"><span>'+(EN?'Unit':'Unité')+'</span><select data-r="u"></select></label></div>'+
 '<table class="fx-tab"><thead><tr><th>'+(EN?'Unit':'Unité')+'</th><th>'+(EN?'Value':'Valeur')+'</th></tr></thead><tbody></tbody></table></div>'}
function convInit(el){var sg=el.querySelector('[data-r=g]'),sv=el.querySelector('[data-r=v]'),su=el.querySelector('[data-r=u]'),tb=el.querySelector('tbody');
 function fill(){var g=UN[sg.value];su.innerHTML=g.u.map(function(u,i){return '<option value="'+i+'">'+u[0]+'</option>'}).join('');sv.value=g.t?20:1;calc()}
 function calc(){var g=UN[sg.value],i=+su.value,v=parseFloat(String(sv.value).replace(',','.'));if(!isFinite(v)){tb.innerHTML='';return}var b=toBase(g,i,v);
  tb.innerHTML=g.u.map(function(u,j){return '<tr'+(j===i?' class="on"':'')+'><td>'+u[0]+'</td><td>'+cf(fromBase(g,j,b))+'</td></tr>'}).join('')}
 sg.addEventListener('change',fill);su.addEventListener('change',calc);sv.addEventListener('input',calc);fill()}

var DOM=[['meca',{fr:'Mécanique',en:'Mechanics'}],['auto',{fr:'Automatique',en:'Control engineering'}],['autom',{fr:'Automatisme',en:'Automation'}],['elec',{fr:'Électricité',en:'Electrical'}],['electronique',{fr:'Électronique',en:'Electronics'}],['thermique',{fr:'Thermique',en:'Heat transfer'}],['energie',{fr:'Énergie',en:'Energy'}],['thermo',{fr:'Thermodynamique',en:'Thermodynamics'}],['rdm',{fr:'Résistance des matériaux',en:'Strength of materials'}],['fluides',{fr:'Mécanique des fluides',en:'Fluid mechanics'}],['info',{fr:'Informatique',en:'Computing'}]];
var DN={};DOM.forEach(function(x){DN[x[0]]=x[1]});
/* ---------- construction des cartes ---------- */
var ORDER=[];DOM.forEach(function(d){Object.keys(F).forEach(function(k){if(F[k].d===d[0]&&!F[k].gen)ORDER.push(k)});PLUS.forEach(function(x){if(x.d===d[0])ORDER.push(x.id)})});
function build(el){var id=el.getAttribute('data-f'),m=F[id];if(!m||el._fx)return;el._fx=1;
 var p={};m.p.forEach(function(q){p[q.k]=q.v});
 var ctl=m.p.map(function(q,i){if(q.ch)return '<label class="fx-c"><span>'+T(q.l)+'</span><select data-k="'+q.k+'">'+q.ch.map(function(o,j){return '<option value="'+j+'"'+(j===q.v?' selected':'')+'>'+T(o)+'</option>'}).join('')+'</select></label>';
  return '<label class="fx-c"><span>'+T(q.l)+' <output>'+num(q.v,dec(q.st))+'</output> '+q.u+'</span><input type="range" data-k="'+q.k+'" min="'+q.min+'" max="'+q.max+'" step="'+q.st+'" value="'+q.v+'"></label>'}).join('');
 var short=el.hasAttribute('data-court');
 el.innerHTML='<div class="fx-card'+(m.gen?' fx-gen':'')+'"><div class="fx-h"><span class="fx-k">'+T(DN[m.d])+'</span><h3>'+T(m.t)+'</h3>'+(short||!m.intro?'':'<p>'+T(m.intro)+'</p>')+'</div>'+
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
 document.querySelectorAll('.fx-all').forEach(function(box){if(box._fx)return;box._fx=1;
  var nav='<nav class="fx-dom"><button type="button" class="on" data-d="">'+(EN?'All':'Toutes')+' ('+ORDER.length+')</button>'+DOM.map(function(d){var n=ORDER.filter(function(k){return F[k].d===d[0]}).length;return n?'<button type="button" data-d="'+d[0]+'">'+T(d[1])+' ('+n+')</button>':''}).join('')+'</nav>';
  box.innerHTML=nav+DOM.map(function(d){var ks=ORDER.filter(function(k){return F[k].d===d[0]});function cell(k){return '<div class="fx" id="'+k+'" data-f="'+k+'"></div>'}var a=ks.filter(function(k){return !F[k].gen}),b=ks.filter(function(k){return F[k].gen}),gs=UD[d[0]]||[];return ks.length?'<section class="fx-sec" id="d-'+d[0]+'" data-d="'+d[0]+'"><h2 class="fx-sh">'+T(d[1])+' <small>'+ks.length+' '+(EN?'formulas':'formules')+'</small></h2>'+a.map(cell).join('')+(b.length?'<div class="fx-grid">'+b.map(cell).join('')+'</div>':'')+(gs.length?convHTML(gs):'')+'</section>':''}).join('');
  box.querySelectorAll('.fx').forEach(build);box.querySelectorAll('.fx-conv').forEach(convInit);
  box.querySelectorAll('.fx-dom button').forEach(function(b){b.addEventListener('click',function(){var d=b.getAttribute('data-d');box.querySelectorAll('.fx-dom button').forEach(function(x){x.classList.toggle('on',x===b)});
   box.querySelectorAll('.fx-sec').forEach(function(sec){sec.hidden=!!d&&sec.getAttribute('data-d')!==d});window.dispatchEvent(new Event('resize'))})});
  function fromHash(){var h=location.hash.slice(1);if(h.indexOf('d-')===0){var b=box.querySelector('.fx-dom button[data-d="'+h.slice(2)+'"]');if(b){b.click();setTimeout(function(){box.scrollIntoView({block:'start'})},30)}}}
  fromHash();window.addEventListener('hashchange',fromHash)})}
window.CNFormules={liste:ORDER,data:F,domaines:DOM,unites:UN};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
