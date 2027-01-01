/* Série « Concevoir un R+2 » : films (chapitres, une seule vidéo à la fois) et visionneuse de plans, sans lien vers les fichiers */
(function(){
var en=document.documentElement.lang==='en';
var vs=[].slice.call(document.querySelectorAll('.vids video,.film video'));
vs.forEach(function(a){
  a.addEventListener('play',function(){vs.forEach(function(b){if(b!==a)b.pause()})});
  a.addEventListener('contextmenu',function(e){e.preventDefault()});
});
[].forEach.call(document.querySelectorAll('.film'),function(f){
  var v=f.querySelector('video'),bs=[].slice.call(f.querySelectorAll('[data-t]'));if(!bs.length)return;
  bs.forEach(function(b){b.addEventListener('click',function(){var t=+b.dataset.t;
    function go(){v.currentTime=t}
    if(v.readyState)go();else v.addEventListener('loadedmetadata',go,{once:true});
    v.play().catch(function(){});
    if(matchMedia('(max-width:800px)').matches)v.scrollIntoView({block:'center'})})});
  v.addEventListener('timeupdate',function(){var k=-1;bs.forEach(function(b,i){if(v.currentTime>=+b.dataset.t-.05)k=i});
    bs.forEach(function(b,i){if(i===k)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')})});
});
var zs=[].slice.call(document.querySelectorAll('button.zoom'));if(!zs.length)return;
var d=document.createElement('dialog');d.className='vue';d.setAttribute('aria-label',en?'Drawing':'Plan');
d.innerHTML='<div class="vb"><b></b><button type="button" data-a="z" aria-pressed="false">'+(en?'Enlarge':'Agrandir')+'</button><button type="button" data-a="x">'+(en?'Close':'Fermer')+'</button></div><div class="vi" tabindex="0"><img alt="" draggable="false"></div><div class="vn"><button type="button" data-a="p">'+(en?'Previous':'Précédent')+'</button><span></span><button type="button" data-a="n">'+(en?'Next':'Suivant')+'</button></div>';
document.body.appendChild(d);
var im=d.querySelector('img'),ti=d.querySelector('b'),nb=d.querySelector('span'),bx=d.querySelector('.vi'),bz=d.querySelector('[data-a=z]'),cur=0;
function zoom(on,fx,fy){d.classList.toggle('gros',on);bz.setAttribute('aria-pressed',on);bz.textContent=on?(en?'Fit':'Réduire'):(en?'Enlarge':'Agrandir');
  if(on){bx.scrollLeft=(fx==null?0:fx)*bx.scrollWidth-bx.clientWidth/2;bx.scrollTop=(fy==null?0:fy)*bx.scrollHeight-bx.clientHeight/2}}
function show(i){cur=(i+zs.length)%zs.length;var z=zs[cur],m=z.querySelector('img');zoom(false);im.src=z.dataset.grand;im.alt=m.alt;ti.textContent=z.dataset.titre||m.alt;nb.textContent=(cur+1)+' / '+zs.length}
zs.forEach(function(z,i){z.addEventListener('click',function(){show(i);d.showModal()});z.addEventListener('contextmenu',function(e){e.preventDefault()})});
d.addEventListener('contextmenu',function(e){e.preventDefault()});
im.addEventListener('click',function(e){var r=im.getBoundingClientRect();zoom(!d.classList.contains('gros'),(e.clientX-r.left)/r.width,(e.clientY-r.top)/r.height)});
d.addEventListener('click',function(e){var b=e.target.closest('[data-a]');if(!b){if(e.target===d)d.close();return}
  var a=b.dataset.a;if(a==='x')d.close();else if(a==='z')zoom(!d.classList.contains('gros'));else show(cur+(a==='n'?1:-1))});
d.addEventListener('keydown',function(e){if(d.classList.contains('gros'))return;if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1)});
if(zs.length<2)d.classList.add('seul');
})();
