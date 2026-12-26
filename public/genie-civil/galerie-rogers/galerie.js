/* Page « Galerie Rogers » : levier, treillis calculé, maquette 3D, repères sur l'image. Aucun module externe. */
(function(){
'use strict';
var $=function(i){return document.getElementById(i)},calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
var fs=function(e){return e.clientWidth&&e.clientWidth<520?34:21};
var INK='#111418',SEC='#45505B',TR='#A2492F',CO='#2F5D8A',MU='#8A6200';
var nf=function(v,d){return v.toLocaleString('fr-FR',{maximumFractionDigits:d||0,minimumFractionDigits:d||0})};
function visible(el,cb){var v=false;new IntersectionObserver(function(e){v=e[e.length-1].isIntersecting;if(v)cb()},{rootMargin:'80px'}).observe(el);return function(){return v}}
function fl(x1,y1,x2,y2,c,w){var a=Math.atan2(y2-y1,x2-x1),h=10+w,bx=x2-h*Math.cos(a),by=y2-h*Math.sin(a),n=h*.55;
 return '<path d="M'+x1+' '+y1+'L'+bx+' '+by+'" stroke="'+c+'" stroke-width="'+w+'" fill="none"/><path d="M'+x2+' '+y2+'L'+(bx-n*Math.sin(a))+' '+(by+n*Math.cos(a))+'L'+(bx+n*Math.sin(a))+' '+(by-n*Math.cos(a))+'Z" fill="'+c+'"/>'}

/* ---------- 1. le levier ---------- */
(function(){
 var S=$('lv'),L=$('lvL'),Q=$('lvQ'),D=$('lvD'),cut=$('cut'),ang=0,vit=0,coupe=false,run=false,PX=250,PY=256,K=20;
 function dessin(){
  var l=+L.value,q=+Q.value,d=+D.value,W=q*l,M=q*l*l/2,T=M/d,R=W+T,x2=PX+K*l,xb=PX-K*d,yt=PY-104,g='';
  g+='<path d="M0 290H'+(PX+22)+'C'+(PX+90)+' 292 520 372 900 462V480H0Z" fill="#E2E7EB" stroke="'+INK+'" stroke-width="2.5"/>';
  // tirants (au sol)
  var ep=3+Math.min(9,T/260);
  if(!coupe)for(var i=-1;i<2;i+=2)g+='<path d="M'+(xb+i*7)+' '+yt+'V322" stroke="'+TR+'" stroke-width="'+ep/1.5+'"/>';
  else for(i=-1;i<2;i+=2)g+='<path d="M'+(xb+i*7)+' 322V262l'+(i*9)+' -9" stroke="'+TR+'" stroke-width="3" fill="none"/>';
  g+='<path d="M'+(xb-22)+' 318h44v26h-44z" fill="#C3CBD2" stroke="'+INK+'" stroke-width="2.5"/>';
  // bâtiment
  g+='<g transform="rotate('+ang+' '+PX+' '+PY+')"><rect x="'+(PX+8)+'" y="'+(yt+14)+'" width="'+(K*l-8)+'" height="78" fill="#fff" stroke="'+INK+'" stroke-width="2.5"/>';
  var n=Math.max(1,Math.round(l/6.75)),p=K*l/n,o='M'+xb+' '+yt+'H'+x2+'M'+PX+' '+(PY-4)+'H'+x2+'M'+xb+' '+yt+'L'+PX+' '+(PY-4),f='';
  for(i=0;i<=n;i++){o+='M'+(PX+p*i)+' '+yt+'V'+(PY-4);if(i<n)f+='M'+(PX+p*i)+' '+yt+'L'+(PX+p*(i+1))+' '+(PY-4)}
  g+='<path d="'+f+'" stroke="'+INK+'" stroke-width="3" fill="none"/><path d="'+o+'" stroke="'+INK+'" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" fill="none"/></g>';
  g+='<path d="M'+PX+' '+PY+'l-20 34h40z" fill="#C99A2E" stroke="'+INK+'" stroke-width="2.5"/><circle cx="'+PX+'" cy="'+PY+'" r="7" fill="#fff" stroke="'+INK+'" stroke-width="2.5"/>';
  if(!coupe){
   var xm=PX+K*l/2;
   g+=fl(xm,70,xm,70+40+W/8,INK,6)+'<text x="'+(xm+16)+'" y="84" font-size="'+fs(S)+'" font-weight="600" fill="'+INK+'">Poids : '+nf(W/9.81)+' t</text>';
   g+=fl(xb,yt-62,xb,yt-10,TR,5+Math.min(6,T/400))+'<text x="'+Math.max(8,xb-(fs(S)>30?120:34))+'" y="'+(yt-74)+'" font-size="'+fs(S)+'" font-weight="600" fill="'+TR+'">Tirants : '+nf(T/9.81)+' t</text>';
   g+=fl(PX,412,PX,302,CO,7)+'<text x="'+(PX+18)+'" y="408" font-size="'+fs(S)+'" font-weight="600" fill="'+CO+'">Appui : '+nf(R/9.81)+' t</text>';
   g+='<path d="M'+PX+' 446H'+x2+'M'+PX+' 438v16M'+x2+' 438v16M'+xb+' 446H'+PX+'M'+xb+' 438v16" stroke="'+SEC+'" stroke-width="2"/>';
   g+='<text x="'+((PX+x2)/2)+'" y="472" text-anchor="middle" font-size="'+(fs(S)-1)+'" fill="'+SEC+'" stroke="#E2E7EB" stroke-width="5" paint-order="stroke">'+l+' m</text><text x="'+((PX+xb)/2)+'" y="472" text-anchor="middle" font-size="'+(fs(S)-1)+'" fill="'+SEC+'">'+nf(d,d%1?1:0)+' m</text>';
  }else g+='<text x="'+(PX+60)+'" y="80" font-size="30" class="kal" fill="'+TR+'">Plus rien ne retient l\'arrière</text>';
  S.innerHTML=g;
  $('oL').textContent=l+' m';$('oQ').textContent=q+' kN/m';$('oD').textContent=nf(d,d%1?1:0)+' m';
  $('rT').textContent=coupe?'0':nf(T)+' kN';$('rC').textContent=coupe?'La galerie bascule autour du pivot.':'soit '+nf(T/9.81)+' tonnes, le poids d\'environ '+nf(T/9.81/1.3)+' voitures';
  $('eM').textContent=q+' × '+l+'² ÷ 2 = '+nf(M)+' kN·m';$('eT').textContent=coupe?'rien : 0 kN·m':nf(M)+' ÷ '+nf(d,d%1?1:0)+' = '+nf(T)+' kN';
 }
 function pas(){ // chute amortie, avec un petit rebond contre la pente
  if(coupe){vit+=.028+ang*.004;ang+=vit;if(ang>15.5){ang=15.5;vit=-vit*.28;if(Math.abs(vit)<.09){vit=0;run=false}}}
  else{ang+=(0-ang)*.14;if(ang<.05){ang=0;run=false}}
  dessin();if(run)requestAnimationFrame(pas)}
 cut.onclick=function(){coupe=!coupe;cut.classList.toggle('on',coupe);cut.textContent=coupe?'Remettre les tirants':'Couper les tirants';vit=0;
  if(calme){ang=coupe?15.5:0;dessin()}else if(!run){run=true;requestAnimationFrame(pas)}};
 [L,Q,D].forEach(function(e){e.oninput=dessin});dessin();
})();

/* ---------- 2. le treillis, méthode des déplacements ---------- */
(function(){
 var S=$('tr'),N=$('trN'),X=$('trX'),amp=$('amp'),H=5.2,P=6,n=4,DR=4,K=26,OX=178,OY=290;
 var nd=[],br=[],i;
 for(i=0;i<=n;i++)nd.push([i*P,0]);for(i=0;i<=n;i++)nd.push([i*P,H]);nd.push([-DR,H]);nd.push([-DR,-2.6]); // 0-4 bas, 5-9 haut, 10 arrière, 11 ancrage
 for(i=0;i<n;i++){br.push([i,i+1,'Membrure basse']);br.push([5+i,6+i,'Membrure haute']);br.push([5+i,i+1,'Diagonale'])}
 for(i=0;i<=n;i++)br.push([i,5+i,'Poteau']);
 br.push([10,5,'Membrure haute']);br.push([0,10,'Jambe inclinée']);br.push([10,11,'Tirant']);
 var fixe={0:1,1:1,22:1,23:1},lib=[];for(i=0;i<24;i++)if(!fixe[i])lib.push(i);
 function solve(F){
  var A=[],m=lib.length,k,a,b,c;for(a=0;a<24;a++){A.push([]);for(b=0;b<24;b++)A[a].push(0)}
  br.forEach(function(e){var p=nd[e[0]],q=nd[e[1]],dx=q[0]-p[0],dy=q[1]-p[1],l=Math.hypot(dx,dy),v=[-dx/l,-dy/l,dx/l,dy/l],ix=[2*e[0],2*e[0]+1,2*e[1],2*e[1]+1];
   for(a=0;a<4;a++)for(b=0;b<4;b++)A[ix[a]][ix[b]]+=v[a]*v[b]/l});
  var Z=lib.map(function(r){return lib.map(function(s){return A[r][s]}).concat([F[r]])});
  for(k=0;k<m;k++){var pv=k;for(a=k+1;a<m;a++)if(Math.abs(Z[a][k])>Math.abs(Z[pv][k]))pv=a;var t=Z[k];Z[k]=Z[pv];Z[pv]=t;
   for(a=0;a<m;a++)if(a!==k){var f=Z[a][k]/Z[k][k];if(f)for(c=k;c<=m;c++)Z[a][c]-=f*Z[k][c]}}
  var u=[];for(a=0;a<24;a++)u.push(0);lib.forEach(function(r,j){u[r]=Z[j][m]/Z[j][j]});
  return{u:u,f:br.map(function(e){var p=nd[e[0]],q=nd[e[1]],dx=q[0]-p[0],dy=q[1]-p[1],l=Math.hypot(dx,dy);return((u[2*e[1]]-u[2*e[0]])*dx+(u[2*e[1]+1]-u[2*e[0]+1])*dy)/l/l})}}
 var R,sel=-1,ouv=true;
 function calc(){
  var F=[],q=7.5,x=+X.value,W=+N.value*75*9.81/1000/2,a;for(a=0;a<24;a++)F.push(0);
  [P/2,P,P,P-.75,P/2+3.75].forEach(function(t,j){F[2*j+1]-=q*t}); // les 3 m de terrasse sont reportés sur les deux derniers nœuds, à moment égal
  var j=Math.min(n-1,Math.floor(x/P)),s=(x-j*P)/P;F[2*j+1]-=W*(1-s);F[2*j+3]-=W*s;
  R=solve(F);$('oN').textContent=N.value;$('oX').textContent=nf(x,x%1?1:0)+' m du pivot';info()}
 function info(){var b=$('bN'),f=$('bF'),t=$('bT');
  if(sel<0){var k=(+X.value)/DR*75;b.textContent='Un seul visiteur de 75 kg, à cette place';f.textContent=nf(k)+' kg';t.textContent='de traction en plus dans les tirants. Touchez une barre pour voir son effort.'}
  else{b.textContent=br[sel][2];f.textContent=nf(Math.abs(R.f[sel]))+' kN';t.textContent=Math.abs(R.f[sel])<.5?'presque au repos':R.f[sel]>0?'étirée : elle peut rester fine':'écrasée : elle doit être large pour ne pas flamber'}}
 function dessin(z){
  var pt=function(i){return[OX+K*(nd[i][0]+R.u[2*i]*z),OY-K*(nd[i][1]+R.u[2*i+1]*z)]};
  var g='<path d="M0 336H'+(OX+20)+'C300 340 560 400 900 440V450H0Z" fill="#E2E7EB" stroke="'+INK+'" stroke-width="2.5"/>',a=pt(4),b=pt(9);
  g+='<path d="M'+OX+' '+OY+'l-24 46h48z" fill="#C99A2E" stroke="'+INK+'" stroke-width="2.5"/><path d="M'+(OX-K*DR-22)+' 350h44v26h-44z" fill="#C3CBD2" stroke="'+INK+'" stroke-width="2.5"/>';
  g+='<path d="M'+a[0]+' '+(a[1]-8)+'l'+(3*K)+' '+(z?3:0)+'" stroke="'+INK+'" stroke-width="5"/>';
  var mx=Math.max.apply(null,R.f.map(Math.abs));
  br.forEach(function(e,i){var p=pt(e[0]),q=pt(e[1]),f=R.f[i],w=2.5+15*Math.abs(f)/mx,c=Math.abs(f)<.5?'#7C8791':f>0?TR:CO,d='M'+p[0].toFixed(1)+' '+p[1].toFixed(1)+'L'+q[0].toFixed(1)+' '+q[1].toFixed(1);
   g+='<g class="bar'+(i===sel?' sel':'')+'" data-i="'+i+'"><path d="'+d+'" stroke="transparent" stroke-width="34"/><path class="halo" d="'+d+'" stroke="none" stroke-width="'+(w+12)+'" stroke-linecap="round"/><path d="'+d+'" stroke="'+c+'" stroke-width="'+w.toFixed(1)+'" stroke-linecap="round"/></g>'});
  nd.forEach(function(_,i){if(i<11){var p=pt(i);g+='<circle cx="'+p[0].toFixed(1)+'" cy="'+p[1].toFixed(1)+'" r="6" fill="#fff" stroke="'+INK+'" stroke-width="2.5" pointer-events="none"/>'}});
  // visiteurs
  var x=+X.value,j=Math.min(n-1,Math.floor(x/P)),s=(x-j*P)/P,u=pt(j),v=pt(j+1),px=u[0]+(v[0]-u[0])*s,py=u[1]+(v[1]-u[1])*Math.min(1.2,s)-10,m=Math.ceil(+N.value/10);
  for(i=0;i<m;i++){var h=px+(i-(m-1)/2)*15;g+='<g pointer-events="none"><circle cx="'+h+'" cy="'+(py-33)+'" r="6" fill="'+INK+'"/><path d="M'+h+' '+(py-25)+'v13M'+h+' '+(py-12)+'l-5 12M'+h+' '+(py-12)+'l5 12" stroke="'+INK+'" stroke-width="5" stroke-linecap="round"/></g>'}
  g+='<text x="'+(OX+20)+'" y="'+(OY-K*H-34)+'" font-size="'+(fs(S)+3)+'" class="kal" fill="'+TR+'">le haut est étiré</text><text x="'+(OX+50)+'" y="'+(OY+132)+'" font-size="'+(fs(S)+3)+'" class="kal" fill="'+CO+'">le bas est écrasé</text>';
  S.innerHTML=g}
 var MAX=.0001,z=MAX,t0=0,vis;
 function anim(t){if(!vis())return actif=false;var dz=ouv?MAX*(calme?1:.62+.38*Math.sin((t-t0)/900)):0;z+=(dz-z)*.12;dessin(z);requestAnimationFrame(anim)}
 var actif=false;calc();dessin(z);
 vis=visible(S,function(){if(!actif){actif=true;requestAnimationFrame(anim)}});
 S.addEventListener('pointerdown',function(e){var b=e.target.closest('.bar');sel=b?+b.dataset.i:-1;info()});
 N.oninput=X.oninput=function(){sel=-1;calc()};
 amp.onclick=function(){ouv=!ouv;amp.setAttribute('aria-pressed',ouv)};
 window.__treillis=function(){return br.map(function(e,i){return[e[2],e[0],e[1],Math.round(R.f[i]*10)/10]})};
})();

/* ---------- 3. la maquette 3D ---------- */
(function(){
 var C=$('m3'),c=C.getContext('2d'),ry=-.62,rx=.2,ecl=0,cib=0,sel='os',HW=3.3,H=5.2,seg=[],fac=[];
 var G={os:['Ossature','L\'ossature d\'acier est dehors, bien visible. Elle porte tout, et la galerie est posée dedans, comme une boîte dans une boîte.',[0,0,0]],
  bo:['Boîte','La galerie : des panneaux isolants en bois habillés d\'inox satiné. Elle abrite les dessins, mais ne porte rien d\'autre qu\'elle-même.',[0,0,7.5]],
  ti:['Tirants','Huit tirants, en deux groupes, retiennent l\'arrière et l\'ancrent dans des fondations petites mais profondes.',[-5,0,-1]],
  ap:['Pivots','Deux pivots au bord de la pente. Tout le poids descend par là, et la galerie peut tourner très légèrement autour de l\'axe.',[0,0,-3.2]],
  pa:['Passerelle','On entre par une passerelle légère, qui bouge un peu sous les pas. Les réseaux passent dessous.',[-7,0,0]],
  te:['Terrasse','Tout au bout, une terrasse face au Luberon. C\'est l\'endroit où une charge tire le plus sur les tirants.',[5,0,0]]};
 function tube(g,a,b,w){var l=Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2]),n=Math.max(1,Math.ceil(l/1.5));for(var i=0;i<n;i++){var s=i/n,t=(i+1)/n,m=function(k){return[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k]};seg.push({g:g,p:[m(s),m(t)],w:w})}}
 function face(g,p,f){fac.push({g:g,p:p,f:f})}
 var i,s,k;
 [-HW,HW].forEach(function(y){
  tube('os',[0,y,0],[24,y,0],.42);tube('os',[-4,y,H],[24,y,H],.36);tube('os',[0,y,0],[-4,y,H],.42);
  for(i=0;i<=4;i++){tube('os',[6*i,y,0],[6*i,y,H],.36);if(i<4)tube('os',[6*i,y,H],[6*i+6,y,0],.16)}
  for(i=0;i<4;i++)tube('ti',[-4.35+.23*i,y,H],[-4.35+.23*i,y,-2.4],.09);
  face('ti',[[-4.8,y-.5,-2.2],[-3.2,y-.5,-2.2],[-3.2,y+.5,-2.2],[-4.8,y+.5,-2.2]],'#9AA5AE');
  tube('ap',[0,y,-.2],[-.7,y,-1.4],.3);tube('ap',[0,y,-.2],[.7,y,-1.4],.3);tube('ap',[-1.1,y,-1.45],[1.1,y,-1.45],.26);
 });
 for(i=0;i<=4;i++)tube('os',[6*i,-HW,0],[6*i,HW,0],.2);
 for(i=0;i<4;i++){tube('os',[6*i,-HW,0],[6*i+6,HW,0],.06);tube('os',[6*i,HW,0],[6*i+6,-HW,0],.06)}
 var B0=.5,B1=24.5,Y=2.5,Z0=.55,Z1=4.55;
 for(i=0;i<12;i++){s=B0+2*i;k=s+2;[-Y,Y].forEach(function(y){for(var j=0;j<2;j++)face('bo',[[s,y,Z0+2*j],[k,y,Z0+2*j],[k,y,Z0+2*j+2],[s,y,Z0+2*j+2]],y<0?'#C9D1D8':'#AEB8C1')});
  face('bo',[[s,-Y,Z1],[k,-Y,Z1],[k,Y,Z1],[s,Y,Z1]],'#E4E9ED');face('bo',[[s,-Y,Z0],[k,-Y,Z0],[k,Y,Z0],[s,Y,Z0]],'#5D6871')}
 for(i=0;i<4;i++){s=-Y+1.25*i;face('bo',[[B1,s,Z0],[B1,s+1.25,Z0],[B1,s+1.25,Z1],[B1,s,Z1]],'#F6E3A6');face('bo',[[B0,s,Z0],[B0,s+1.25,Z0],[B0,s+1.25,Z1],[B0,s,Z1]],'#F6E3A6')}
 face('te',[[24.5,-Y,Z0],[27,-Y,Z0],[27,Y,Z0],[24.5,Y,Z0]],'#B48A5A');
 [[24.5,-Y,27,-Y],[27,-Y,27,Y],[27,Y,24.5,Y]].forEach(function(a){tube('te',[a[0],a[1],1.6],[a[2],a[3],1.6],.08);tube('te',[a[2],a[3],Z0],[a[2],a[3],1.6],.08)});
 for(i=0;i<3;i++)face('pa',[[-6+2.1*i,-.8,Z0],[-3.9+2.1*i,-.8,Z0],[-3.9+2.1*i,.8,Z0],[-6+2.1*i,.8,Z0]],'#B48A5A');
 [-.8,.8].forEach(function(y){tube('pa',[-6,y,1.6],[.3,y,1.6],.08);for(i=0;i<4;i++)tube('pa',[-6+2.1*i,y,Z0],[-6+2.1*i,y,1.6],.08)});
 function sol(x){return x<2?-1.55:-1.55-(x-2)*(x-2)/(x+14)*.95}
 var W,HH,dpr,sc,sc0,u;
 function taille(){dpr=Math.min(2,devicePixelRatio||1);W=C.clientWidth;HH=C.clientHeight;C.width=W*dpr;C.height=HH*dpr;sc0=Math.min(W/(W<600?31:35),HH/17)}
 function pr(p,g){var o=G[g]?G[g][2]:[0,0,0],x=p[0]+o[0]*ecl-11.5,y=p[1]+o[1]*ecl,z=p[2]+o[2]*ecl-(-.4+3.4*ecl);
  var a=x*u.cy-y*u.sy,b=x*u.sy+y*u.cy,d=b*u.cx-z*u.sx,v=b*u.sx+z*u.cx,f=62/(62+d);return[W/2+a*sc*f,HH*.47-v*sc*f,d,f]}
 function rendu(){
  sc=sc0*(1-.3*ecl);u={cy:Math.cos(ry),sy:Math.sin(ry),cx:Math.cos(rx),sx:Math.sin(rx)};
  c.setTransform(dpr,0,0,dpr,0,0);c.clearRect(0,0,W,HH);c.lineCap='round';c.lineJoin='round';
  c.strokeStyle='#46525D';c.lineWidth=1;var a,b,p;
  for(a=-10;a<=36;a+=2){c.beginPath();for(b=-10;b<=10;b+=2){p=pr([a,b,sol(a)]);b===-10?c.moveTo(p[0],p[1]):c.lineTo(p[0],p[1])}c.stroke()}
  for(b=-10;b<=10;b+=2){c.beginPath();for(a=-10;a<=36;a+=2){p=pr([a,b,sol(a)]);a===-10?c.moveTo(p[0],p[1]):c.lineTo(p[0],p[1])}c.stroke()}
  var li=seg.map(function(s){var q=s.p.map(function(v){return pr(v,s.g)});return{s:s,q:q,d:(q[0][2]+q[1][2])/2-.25}}).concat(fac.map(function(s){var q=s.p.map(function(v){return pr(v,s.g)});return{s:s,q:q,f:1,d:q.reduce(function(t,v){return t+v[2]},0)/q.length}}));
  li.sort(function(x,y){return y.d-x.d});
  li.forEach(function(o){var q=o.q,on=o.s.g===sel;c.globalAlpha=on?1:.62;
   if(o.f){c.beginPath();q.forEach(function(v,i){i?c.lineTo(v[0],v[1]):c.moveTo(v[0],v[1])});c.closePath();c.fillStyle=o.s.f;c.fill();c.strokeStyle='#5D6871';c.lineWidth=.8;c.stroke()}
   else{var w=Math.max(1.3,o.s.w*sc*(q[0][3]+q[1][3])/2);c.beginPath();c.moveTo(q[0][0],q[0][1]);c.lineTo(q[1][0],q[1][1]);
    c.globalAlpha=1;var cl=o.s.g==='os'?(on?['#7E2F19','#D65A35','#F08A66']:['#57281B','#96482F','#A9644D']):on?['#8A6200','#F0D68C','#FFF3CB']:['#59636C','#8A959F','#A5AFB8'];
    c.strokeStyle=cl[0];c.lineWidth=w;c.stroke();c.strokeStyle=cl[1];c.lineWidth=w*.72;c.stroke();if(w>4){c.strokeStyle=cl[2];c.lineWidth=w*.2;c.stroke()}}});
  c.globalAlpha=1}
 var tir=false,lx,main=calme,actif=false,vis,sale=true;
 function boucle(){if(!vis()){actif=false;return}if(!main&&!tir){ry+=.0022;sale=true}if(Math.abs(cib-ecl)>.002){ecl+=(cib-ecl)*(calme?1:.13);sale=true}if(sale){rendu();sale=false}requestAnimationFrame(boucle)}
 C.addEventListener('pointerdown',function(e){tir=main=true;lx=[e.clientX,e.clientY];C.setPointerCapture(e.pointerId)});
 C.addEventListener('pointermove',function(e){if(!tir)return;ry+=(e.clientX-lx[0])*.009;if(e.pointerType==='mouse')rx=Math.max(-.25,Math.min(1.2,rx+(e.clientY-lx[1])*.006));lx=[e.clientX,e.clientY];sale=true});
 ['pointerup','pointercancel'].forEach(function(n){C.addEventListener(n,function(){tir=false})});
 C.addEventListener('keydown',function(e){var d={ArrowLeft:-.12,ArrowRight:.12}[e.key];if(d){ry+=d;main=sale=true;e.preventDefault()}});
 $('ex').oninput=function(){cib=this.value/100};
 function choix(g){sel=g;$('pd').textContent=G[g][1];[].forEach.call($('pcs').children,function(b){b.setAttribute('aria-pressed',b.dataset.g===g)});sale=true}
 Object.keys(G).forEach(function(g){var b=document.createElement('button');b.type='button';b.dataset.g=g;b.textContent=G[g][0];b.onclick=function(){choix(g)};$('pcs').appendChild(b)});
 choix('os');taille();rendu();new ResizeObserver(function(){taille();rendu()}).observe(C);
 vis=visible(C,function(){if(!actif){actif=true;requestAnimationFrame(boucle)}});
})();

/* ---------- 4. repères sur l'appui ---------- */
(function(){
 var H=[[825,845,'L\'axe du pivot','Une articulation, comme une charnière. Elle laisse la structure tourner d\'un rien au lieu de forcer sur le béton. Résultat : l\'appui reçoit une poussée, mais aucun effort de flexion.'],
  [800,985,'La platine boulonnée','Elle étale l\'effort sur le béton et l\'empêche de glisser. Les raidisseurs triangulaires évitent que la tôle se plie.'],
  [470,345,'La jambe inclinée','Elle relie le pivot au sommet arrière, là où les tirants tirent vers le bas. Elle est écrasée, donc large.'],
  [805,250,'Le poteau','Écrasé lui aussi. Un gros tube creux résiste bien mieux au flambement qu\'une barre pleine du même poids.'],
  [805,498,'Les fenêtres à boulons','L\'assemblage est caché dans le tube. Dans le vrai bâtiment, les boulons sont serrés à la main par ces ouvertures.'],
  [1140,290,'La diagonale','Étirée comme une corde. Elle n\'a pas besoin d\'être large, et la finesse du dessin vient de là.']],box=$('hs'),im=box.parentNode.querySelector('img');
 function va(i){$('hc').innerHTML='<h3>'+(i+1)+'. '+H[i][2]+'</h3><p>'+H[i][3]+'</p>';[].forEach.call(box.children,function(b,j){b.setAttribute('aria-pressed',i===j)})}
 H.forEach(function(h,i){var b=document.createElement('button');b.type='button';b.textContent=i+1;b.setAttribute('aria-label',h[2]);b.onclick=function(){va(i)};box.appendChild(b)});
 function place(){var w=im.clientWidth,h=im.clientHeight,s=Math.max(w/1920,h/1080),ox=(w-1920*s)*(innerWidth<=700?.4:.5),oy=(h-1080*s)/2;H.forEach(function(p,i){box.children[i].style.left=ox+p[0]*s+'px';box.children[i].style.top=oy+p[1]*s+'px'})}
 new ResizeObserver(place).observe(im);place();va(0);
})();
})();
