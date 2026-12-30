(function(){'use strict';
var $=function(i){return document.getElementById(i)},fr=function(v,d){return v.toLocaleString('fr-FR',{minimumFractionDigits:d||0,maximumFractionDigits:d||0})};
var calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* film */
document.querySelectorAll('[data-t]').forEach(function(b){b.addEventListener('click',function(){var v=$('vf');v.currentTime=+b.dataset.t;var p=v.play();if(p)p.catch(function(){});if(innerWidth<821)v.scrollIntoView({block:'center'})})});
/* vague : houle d'Airy, profondeur finie */
var d=110.9,g=9.81,Y=function(z){return 130+z*5.2},phi=0;
function onde(T){var w=2*Math.PI/T,k=w*w/g;for(var i=0;i<60;i++)k=0.5*(k+w*w/(g*Math.tanh(k*d)));return k}
function amp(H,T,k,z){return Math.PI*H/T*Math.cosh(k*(d-z))/Math.sinh(k*d)}
function vague(){
 var H=+$('v-h').value,T=+$('v-t').value,z=+$('v-z').value,k=onde(T),u=amp(H,T,k,z),V=u+1,F=0.5*1025*1.05*0.424*V*V,s='',x,i;
 $('v-ho').textContent=fr(H,H%1?1:0)+' m';$('v-to').textContent=T+' s';$('v-zo').textContent=z+' m';
 $('v-u').textContent=fr(V,1)+' m/s';$('v-f').textContent=fr(Math.round(F/10)*10)+' N';$('v-k').textContent='comme '+fr(F/g)+' kg posés sur chaque mètre. Houle : '+fr(u,1)+' m/s, courant : 1 m/s';
 $('v-v').textContent=u<0.15?'À cette profondeur, la houle ne se sent presque plus. Il reste le courant.':u<0.6?'La houle est affaiblie, mais elle s\'ajoute au courant.':'La houle agit autant, ou presque, que le courant. C\'est le cas à calculer.';
 dessin(H,T,z,k,u);
}
var der=null;
function dessin(H,T,z,k,u){der=[H,T,z,k,u];var s='',x,i,a=H/2*9,lx=2*Math.PI/k*2.4,p='M0 '+(Y(0)-a*Math.cos(-phi)).toFixed(1);
 for(x=10;x<=1000;x+=10)p+='L'+x+' '+(Y(0)-a*Math.cos(2*Math.PI*x/lx-phi)).toFixed(1);
 s+='<path d="'+p+'L1000 700L0 700Z" fill="#DCE8EE"/><path d="'+p+'" fill="none" stroke="#2F5D8A" stroke-width="4"/>';
 for(i=0;i<5;i++){var zz=[6,20,36,54,76][i],r=amp(H,T,k,zz)*T/(2*Math.PI)*9;for(x=150;x<=850;x+=175){var an=2*Math.PI*x/lx-phi,rv=r*Math.tanh(k*(d-zz)),cy=Y(zz);s+='<ellipse cx="'+x+'" cy="'+cy+'" rx="'+Math.max(r,.8).toFixed(1)+'" ry="'+Math.max(rv,.8).toFixed(1)+'" fill="none" stroke="#7E9BB3" stroke-width="1.6"/><circle cx="'+(x+r*Math.sin(-an)*-1).toFixed(1)+'" cy="'+(cy-rv*Math.cos(an)).toFixed(1)+'" r="6" fill="#2F5D8A"/>'}}
 var y=Y(z),L=Math.min(230,40+48*(u+1));s+='<rect x="140" y="'+(y-9)+'" width="560" height="18" rx="9" fill="#C99A2E" stroke="#111418" stroke-width="2.4"/>';
 [210,340,470,600].forEach(function(c){s+='<circle cx="'+c+'" cy="'+y+'" r="19" fill="#F4EAD0" stroke="#111418" stroke-width="2.4"/>'});
 s+='<path d="M712 '+y+'h'+L+'" stroke="#A2492F" stroke-width="9"/><path d="M'+(712+L)+' '+(y-17)+'l28 17l-28 17z" fill="#A2492F"/>';
 s+='<path d="M60 '+Y(0)+'V'+y+'M48 '+Y(0)+'h24M48 '+y+'h24" stroke="#111418" stroke-width="2.4" fill="none"/><rect x="24" y="'+((Y(0)+y)/2-21)+'" width="78" height="42" rx="21" fill="#fff" stroke="#111418" stroke-width="2"/><text x="63" y="'+((Y(0)+y)/2+9)+'" text-anchor="middle" font-size="25">'+z+' m</text>';
 $('sv').innerHTML=s}
['v-h','v-t','v-z'].forEach(function(i){$(i).addEventListener('input',vague)});vague();
if(!calme&&'IntersectionObserver' in window){var on=false,t0=0;var tour=function(t){if(!on)return;if(t-t0>40){phi=(phi+Math.min(t-t0,100)/1000*2*Math.PI/der[1]*2.2)%(2*Math.PI);t0=t;dessin.apply(null,der)}requestAnimationFrame(tour)};new IntersectionObserver(function(e){var v=e[0].isIntersecting;if(v&&!on){on=true;requestAnimationFrame(tour)}else if(!v)on=false}).observe($('sv'))}
/* clamp */
var J=[['Contrainte dans la coquille, prise comme référence','1','La coquille touche le tube partout. Elle le serre sans se déformer.'],['Contrainte dans la coquille','× 1,8','Avec 1 mm de jeu, la coquille plie avant de serrer. L\'alésage a été repris au diamètre du tube, et les anneaux renforcés.'],['Limite admise dans le tube, vis seules','dépassée','Trois vis dans le même plan écrasent le tube qu\'elles doivent bloquer. Un calage en résine répartirait l\'effort. Il reste à valider.']];
function clamp(n){var s='',cx=500,cy=280,j=n==1?14:0,R=150;
 document.querySelectorAll('[data-j]').forEach(function(b){b.setAttribute('aria-pressed',+b.dataset.j==n)});$('j-l').textContent=J[n][0];$('j-b').textContent=J[n][1];$('j-v').textContent=J[n][2];$('j-v').className='verdict'+(n?' risk':'');
 if(n<2){[-1,1].forEach(function(q){s+='<rect x="'+(q<0?cx-R-j-118:cx+R+j+14)+'" y="'+(cy-30)+'" width="104" height="22" fill="#C99A2E" stroke="#111418" stroke-width="2.6"/><rect x="'+(q<0?cx-R-j-118:cx+R+j+14)+'" y="'+(cy+8)+'" width="104" height="22" fill="#C99A2E" stroke="#111418" stroke-width="2.6"/><rect x="'+(q<0?cx-R-j-84:cx+R+j+58)+'" y="'+(cy-64)+'" width="26" height="128" fill="#7D878F" stroke="#111418" stroke-width="2.4"/>'});
  s+='<circle cx="'+cx+'" cy="'+cy+'" r="'+(R+j+14)+'" fill="none" stroke="#111418" stroke-width="33"/><circle cx="'+cx+'" cy="'+cy+'" r="'+(R+j+14)+'" fill="none" stroke="#C99A2E" stroke-width="28"/>';
  if(j)s+='<circle cx="'+cx+'" cy="'+cy+'" r="'+(R+j/2)+'" fill="none" stroke="#D98C78" stroke-width="'+j+'"/>';
  s+='<circle cx="'+cx+'" cy="'+cy+'" r="'+(R-12)+'" fill="none" stroke="#111418" stroke-width="25"/><circle cx="'+cx+'" cy="'+cy+'" r="'+(R-12)+'" fill="none" stroke="#C6CBCF" stroke-width="20"/><text x="500" y="289" text-anchor="middle" font-size="28" fill="#45505B">tube</text>';
  if(j)s+='<path d="M632 170L716 82" stroke="#A2492F" stroke-width="2.6"/><text x="724" y="76" font-size="30" fill="#A2492F">1 mm de jeu</text>'}
 else{s+='<circle cx="500" cy="280" r="200" fill="none" stroke="#111418" stroke-width="35"/><circle cx="500" cy="280" r="200" fill="none" stroke="#C99A2E" stroke-width="30"/>';
  var p='';for(var a=0;a<=360;a+=3){var m=0;[270,30,150].forEach(function(b){var e=Math.abs((a-b+540)%360-180);m=Math.max(m,Math.exp(-e*e/260))});var r=134-26*m,q=a*Math.PI/180;p+=(a?'L':'M')+(500+r*Math.cos(q)).toFixed(1)+' '+(280+r*Math.sin(q)).toFixed(1)}
  s+='<path d="'+p+'Z" fill="none" stroke="#111418" stroke-width="24" stroke-linejoin="round"/><path d="'+p+'Z" fill="none" stroke="#C6CBCF" stroke-width="19" stroke-linejoin="round"/>';
  [0,120,240].forEach(function(o){s+='<g transform="rotate('+o+' 500 280)"><rect x="485" y="24" width="30" height="136" fill="#7D878F" stroke="#111418" stroke-width="2.4"/><rect x="466" y="4" width="68" height="28" fill="#5C6771" stroke="#111418" stroke-width="2.4"/><circle cx="500" cy="162" r="11" fill="#A2492F"/></g>'})}
 $('jeu').innerHTML=s}
document.querySelectorAll('[data-j]').forEach(function(b){b.addEventListener('click',function(){clamp(+b.dataset.j)})});clamp(1);
/* goujon */
var K=.12;
function gj(){var C=+$('g-c').value,F=C/(K*.024)/1000,e=Math.min(F,125)*.36,s='',X=function(f){return 520+Math.min(f,130)/130*420};
 $('g-co').textContent=C+' N·m';$('g-f').textContent=fr(F)+' kN';
 var n=F<37?0:F<58?1:F<76?2:3;$('g-v').textContent=['Trop peu. Le frottement ne suffit pas : le clamp glisse.','Le clamp tient, mais la marge est trop faible.','Le clamp serre, avec une sécurité d\'environ 2 contre le glissement.','Trop fort pour ce clamp : la coquille risque de plier.'][n];$('g-v').className='verdict'+(n==2?'':' risk');
 s+='<g transform="translate(230 210)"><rect x="-19" y="'+(-128-e/2)+'" width="38" height="'+(256+e)+'" fill="#9AA5AF" stroke="#111418" stroke-width="2.6"/>';
 for(var y=-120-e/2;y<128+e/2;y+=(13+e/18))s+='<path d="M-19 '+y.toFixed(1)+'l38 7" stroke="#5C6771" stroke-width="2"/>';
 s+='<rect x="-150" y="-66" width="300" height="56" fill="#C99A2E" stroke="#111418" stroke-width="2.6"/><rect x="-150" y="10" width="300" height="56" fill="#C99A2E" stroke="#111418" stroke-width="2.6"/><rect x="-42" y="-106" width="84" height="40" fill="#5C6771" stroke="#111418" stroke-width="2.6"/><rect x="-42" y="66" width="84" height="40" fill="#5C6771" stroke="#111418" stroke-width="2.6"/></g>';
 s+='<rect x="520" y="190" width="420" height="34" rx="10" fill="#E2E7EB"/><rect x="'+X(58)+'" y="190" width="'+(X(76)-X(58))+'" height="34" fill="#C99A2E"/><rect x="520" y="190" width="420" height="34" rx="10" fill="none" stroke="#111418" stroke-width="2.4"/><path d="M'+X(F)+' 236l-15 28h30z" fill="#111418"/><path d="M'+X(F)+' 182v50" stroke="#111418" stroke-width="5"/><text x="'+Math.max(560,Math.min(X(F),900))+'" y="298" text-anchor="middle" font-size="30">'+fr(F)+' kN</text><text x="520" y="166" font-size="24" fill="#45505B">glisse</text><text x="'+X(67)+'" y="166" text-anchor="middle" font-size="24" fill="#8A6200">tient</text><text x="940" y="166" text-anchor="end" font-size="24" fill="#45505B">plie</text>';
 $('gj').innerHTML=s}
$('g-c').addEventListener('input',gj);document.querySelectorAll('[data-k]').forEach(function(b){b.addEventListener('click',function(){K=+b.dataset.k;document.querySelectorAll('[data-k]').forEach(function(c){c.setAttribute('aria-pressed',c==b)});gj()})});gj();
})();
