#!/usr/bin/env python3
"""Menu de navigation commun à toutes les pages du site Core & Nexus (français et anglais).
Source unique : ce fichier (structure) + outils/donnees_poles.py (pôles, thèmes) + public/data/concepts.json (fiches).
Lancer depuis la racine du dépôt, APRÈS tout autre générateur :  python3 outils/menu.py
Il écrit public/menu.js et public/menu.css, puis ajoute (ou remet à jour) dans le <head> de chaque page
public/**/index.html la ligne qui charge le menu (entre <!--MENU--> et <!--/MENU-->).
Pour ajouter une page au menu : l'ajouter ici (ou dans les données des pôles et des concepts) et relancer."""
import os, sys, json, glob, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); os.chdir(ROOT)
from donnees_poles import POLES, THEMES

# noms anglais (traduction des noms de pôles, thèmes et fiches)
POLE_EN = {1: "Mechanics and structures", 2: "Energy and processes", 3: "Electrical and automation",
           4: "Digital and AI", 5: "Safety and HSE", 6: "Management, strategy and watch", 7: "Architecture"}
THEME_EN = {'mecanique': "Mechanics", 'genie-civil': "Civil and structural engineering", 'materiaux': "Materials and corrosion",
            'procedes': "Processes", 'thermodynamique': "Thermodynamics", 'energies': "Energy and transition",
            'electricite': "Electricity", 'instrumentation': "Instrumentation and automation",
            'informatique': "Computing", 'outils-numeriques': "Digital tools for engineers",
            'intelligence-artificielle': "Artificial intelligence", 'cybersecurite': "Industrial cybersecurity",
            'hse': "HSE and process safety", 'management': "Project and team management", 'strategie': "Strategy",
            'veille': "Industry watch", 'architecture-bioclimatique': "Bioclimatic architecture and tropical comfort",
            'bim-et-plans': "From architect's drawings to construction drawings (BIM)"}
CONCEPT_EN = {'contrainte-et-limite-elastique': "Stress and yield strength", 'flambement': "Buckling",
              'cavitation-et-npsh': "Cavitation and NPSH", 'soupape-de-securite': "The pressure safety valve",
              'capteur-intelligent': "The smart sensor", 'automate-programmable': "The programmable logic controller",
              'intelligence-artificielle': "What is artificial intelligence?", 'agent-ia': "The AI agent",
              'choisir-un-modele-d-ia': "How to choose an AI model", 'atmosphere-explosive-atex': "Explosive atmospheres (ATEX)",
              'barrieres-de-securite': "Safety barriers", 'chemin-critique': "The critical path",
              'loi-de-pareto': "The Pareto principle (80/20 rule)", 'ventilation-naturelle': "Natural ventilation",
              'bim': "BIM, the digital building model"}

concepts = json.load(open('public/data/concepts.json', encoding='utf-8'))
# titre anglais : celui de la page anglaise quand elle existe
for k in concepts:
    f = f"public/en/concepts/{k['slug']}/index.html"
    if os.path.isfile(f):
        m = re.search(r'<h1>(.*?)</h1>', open(f, encoding='utf-8').read(), re.S)
        if m: CONCEPT_EN[k['slug']] = re.sub(r'<[^>]+>', '', m.group(1)).replace('&#x27;', "'").replace('&amp;', '&').strip()
# pages qui existent en anglais (sous /en/), pour que le sélecteur de langue mène à la bonne page
en_pages = sorted('/' + os.path.relpath(os.path.dirname(f), 'public').replace(os.sep, '/') + '/'
                  for f in glob.glob('public/en/**/index.html', recursive=True))
en_pages = [p.replace('/./', '/') for p in en_pages]

# rubriques à montrer dans le menu en plus des thèmes (lien direct vers une section d'une page)
EXTRA = {1: [dict(slug='mecanique', u='/mecanique/#p20', fr="Impression 3D", en="3D printing"),
             dict(slug='mecanique', u='/mecanique/impression-3d-actualites/', fr="Impression 3D : actus et salons", en="3D printing: news and shows"),
             dict(slug='genie-civil', u='/genie-civil/plans-cotes/', fr="Plans cotés de génie civil", en="Civil engineering drawings"),
             dict(slug='genie-civil', u='/genie-civil/galerie-rogers/', fr="Galerie Rogers : 27 m dans le vide", en="Rogers gallery: 27 m cantilever (in French)"),
             dict(slug='genie-civil', u='/genie-civil/galerie-richard-rogers/', fr="La galerie Rogers en 3D, pas à pas", en="The Rogers gallery in 3D, step by step"),
             dict(slug='genie-civil', u='/genie-civil/template-offshore/', fr="À 36 mètres sous l'eau : un template offshore", en="36 metres under water: an offshore template"),
             dict(slug='genie-civil', u='/genie-civil/normes-offshore/', fr="Quelles normes pour une structure en mer ?", en="Which standards for an offshore structure? (in French)"),
             dict(slug='genie-civil', u='/projets/', fr="Projets expliqués, avec un essai à régler", en="Projects explained, with something to try")],
         7: [dict(slug='genie-civil', u='/genie-civil/galerie-richard-rogers/', fr="La galerie Rogers en 3D, pas à pas", en="The Rogers gallery in 3D, step by step")]}

poles = []
for n, slug, nom, c, t, d, ths in POLES:
    poles.append(dict(n=n, slug=slug, fr=nom, en=POLE_EN[n], c=c,
                      themes=[dict(slug=x, fr=THEMES[x][0], en=THEME_EN[x]) for x in ths] + EXTRA.get(n, []),
                      concepts=[dict(slug=k['slug'], fr=k['titre'], en=CONCEPT_EN.get(k['slug'], k['titre'])) for k in concepts if k['pole'] == n]))

DATA = dict(poles=poles, en=en_pages)

JS = r"""/* Menu commun Core & Nexus : fichier généré par outils/menu.py, ne pas modifier à la main. */
(function(){
var D=__DATA__;
var path=location.pathname.replace(/index\.html$/,'');
var en=path==='/en/'||path.indexOf('/en/')===0;
try{var want=localStorage.getItem('cn-lang');var alt=en?(path.slice(3)||'/'):('/en'+path);
 if(want&&want!==(en?'en':'fr')&&(en||D.en.indexOf(alt)>=0)&&!/[?&]lang=/.test(location.search)){location.replace(alt+location.hash);return}}catch(_){}
var L=en?'en':'fr', P=en?'/en':'';
var T={fr:{home:'Accueil',poles:'Pôles',allp:'Tous les pôles',cpt:'Concepts clés',fx:'Formules',allc:'Tous les concepts clés',actu:"L'actu",une:'À la une',week:"L'actu de la semaine",past:'Déjà parus',defi:'Le défi',r2:'Série R+2',atelier:"L'atelier",join:'Rejoindre le groupe',ch:'Suivre la chaîne WhatsApp',chs:'Chaîne',cht:'Nouveau : la chaîne WhatsApp',chp:'Chaque publication Core & Nexus, directement dans WhatsApp. Sans discussion, sans bruit.',chb:'Suivre la chaîne',later:'Plus tard',menu:'Menu',close:'Fermer',pole:'Pôle',sw:'English',swl:'Read this page in English'},
       en:{home:'Home',poles:'Divisions',allp:'All divisions',cpt:'Key concepts',fx:'Formulas',allc:'All key concepts',actu:'News',une:'Featured',week:"This week's news",past:'Past news',defi:'The challenge',r2:'R+2 series',atelier:'Workshop',join:'Join the group',ch:'Follow the WhatsApp channel',chs:'Channel',cht:'New: the WhatsApp channel',chp:'Every Core & Nexus post, straight into WhatsApp. No chatter, no noise.',chb:'Follow the channel',later:'Later',menu:'Menu',close:'Close',pole:'Division',sw:'Français',swl:'Lire cette page en français'}}[L];
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')}
function has(u){return !en||D.en.indexOf(u)>=0}
function href(u){ /* u : adresse française, ex. /concepts/flambement/ ; en anglais, on reste en anglais seulement si la page existe */
  var h=u.split('#'),p=h[0],a=h[1]?'#'+h[1]:'';
  if(!en)return u; return (D.en.indexOf('/en'+p)>=0?'/en'+p:p)+a}
function link(u,t,cls){return '<a href="'+esc(href(u))+'"'+(cls?' class="'+cls+'"':'')+(cur(u)?' aria-current="page"':'')+'>'+esc(t)+'</a>'}
function cur(u){if(u.indexOf('#')>=0)return false;var p=u.split('#')[0];return (en?'/en'+p:p)===path||(p===path&&!en)}
var nm=function(o){return en?o.en:o.fr};
// sous-menu Pôles : chaque pôle et ses thèmes
var polesHTML=D.poles.map(function(p){return '<div class="cnm-col" style="--pc:'+p.c+'"><p class="cnm-h">'+link('/poles/'+p.slug+'/',T.pole+' '+('0'+p.n).slice(-2)+' · '+nm(p))+'</p>'+p.themes.map(function(t){return link(t.u||('/'+t.slug+'/'),nm(t))}).join('')+'</div>'}).join('');
var cptHTML=D.poles.map(function(p){return p.concepts.length?'<div class="cnm-col" style="--pc:'+p.c+'"><p class="cnm-h">'+esc(('0'+p.n).slice(-2)+' · '+nm(p))+'</p>'+p.concepts.map(function(k){return link('/concepts/'+k.slug+'/',nm(k))}).join('')+'</div>':''}).join('');
var items=[
 {t:T.home,u:'/'},
 {t:T.poles,id:'poles',wide:1,html:'<div class="cnm-grid">'+polesHTML+'</div><p class="cnm-all">'+link('/poles/',T.allp)+'</p>'},
 {t:T.cpt,id:'cpt',wide:1,html:'<div class="cnm-grid">'+cptHTML+'</div><p class="cnm-all">'+link('/concepts/',T.allc)+'</p>'},
 {t:T.fx,u:'/formules/'},
 {t:T.actu,id:'actu',html:'<div class="cnm-list">'+link('/#une',T.une)+link('/actu/',T.week)+link('/actu/deja-parus/',T.past)+'</div>'},
 {t:T.atelier,u:'/atelier/'},
 {t:T.r2,u:'/serie-r-plus-2/'},
 {t:T.defi,u:'/#defi'}
];
var other=en?(path.slice(3)||'/'):('/en'+path);
var swOk=en?true:D.en.indexOf(other)>=0;
var sw=swOk?'<a class="cnm-lang" href="'+esc(other)+location.hash+'" hreflang="'+(en?'fr':'en')+'" lang="'+(en?'fr':'en')+'" title="'+esc(T.swl)+'"><span'+(en?'':' class="on"')+'>FR</span><span'+(en?' class="on"':'')+'>EN</span></a>':'';
var nav='<ul class="cnm-ul">'+items.map(function(it,i){
  if(it.u)return '<li>'+link(it.u,it.t,'cnm-top')+'</li>';
  return '<li class="cnm-dd'+(it.wide?' wide':'')+'"><button type="button" class="cnm-top" aria-expanded="false" aria-controls="cnm-p'+i+'">'+esc(it.t)+'<svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1.5l5 5 5-5"/></svg></button><div class="cnm-panel" id="cnm-p'+i+'">'+it.html+'</div></li>'}).join('')+'</ul>';
var CH='https://whatsapp.com/channel/0029VbESdPp6hENwFUFRR147';
var bar=document.createElement('div');bar.id='cnm';bar.setAttribute('role','banner');
bar.innerHTML='<div class="cnm-in"><a class="cnm-brand" href="'+(en?'/en/':'/')+'"><img src="/logo.png" alt="" width="36" height="36"><span><b>Core &amp; Nexus</b><small>ENGINEERING COMMUNITY</small></span></a>'
 +'<nav class="cnm-nav" id="cnm-nav" aria-label="'+(en?'Main menu':'Menu principal')+'">'+nav+'<div class="cnm-mob"><a class="cnm-mch" href="'+CH+'" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 10v4h3l5 4V6L6 10H3z"/><path d="M15 9a4 4 0 0 1 0 6M18 6a8 8 0 0 1 0 12"/></svg>'+esc(T.ch)+'</a><a class="cnm-mjoin" href="'+(en&&D.en.indexOf('/en/')>=0?'/en/':'/')+'#rejoindre">'+esc(T.join)+'</a></div></nav>'
 +sw+'<a class="cnm-ch" href="'+CH+'" target="_blank" rel="noopener" title="'+esc(T.ch)+'"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 10v4h3l5 4V6L6 10H3z"/><path d="M15 9a4 4 0 0 1 0 6M18 6a8 8 0 0 1 0 12"/></svg><span>'+esc(T.chs)+'</span></a><a class="cnm-join" href="'+(en&&D.en.indexOf('/en/')>=0?'/en/':'/')+'#rejoindre">'+esc(T.join)+'</a>'
 +'<button type="button" class="cnm-burger" aria-expanded="false" aria-controls="cnm-nav" aria-label="'+esc(T.menu)+'"><span></span><span></span><span></span></button></div>';
document.body.insertBefore(bar,document.body.firstChild);
/* annonce de la chaîne WhatsApp : petite carte animée, une fois tous les 7 jours au plus */
try{if(!/#rejoindre/.test(location.hash)&&!(Date.now()-(+localStorage.getItem('cn-ch')||0)<6048e5)){setTimeout(function(){var t=document.createElement('aside');t.className='cnm-toast';t.setAttribute('aria-label',T.cht);
 t.innerHTML='<div class="cnm-tw"><span class="cnm-wave"></span><svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M3 10v4h3l5 4V6L6 10H3z\"/><path d=\"M15 9a4 4 0 0 1 0 6M18 6a8 8 0 0 1 0 12\"/></svg></div><div><p class="cnm-tt">'+esc(T.cht)+'</p><p class="cnm-tp">'+esc(T.chp)+'</p><p class="cnm-ta"><a href="'+CH+'" target="_blank" rel="noopener">'+esc(T.chb)+' →</a><button type="button">'+esc(T.later)+'</button></p></div>';
 document.body.appendChild(t);requestAnimationFrame(function(){t.classList.add('in')});
 function bye(){localStorage.setItem('cn-ch',Date.now());t.classList.remove('in');setTimeout(function(){t.remove()},400)}
 t.querySelector('button').addEventListener('click',bye);t.querySelector('a').addEventListener('click',bye)},3500)}}catch(e){}
var burger=bar.querySelector('.cnm-burger'),navEl=bar.querySelector('.cnm-nav');
var dds=[].slice.call(bar.querySelectorAll('.cnm-dd'));
var desk=window.matchMedia('(min-width: 980px)');
function closeAll(ex){dds.forEach(function(d){if(d!==ex){d.classList.remove('open');d.querySelector('button').setAttribute('aria-expanded','false')}})}
function setOpen(d,o){d.classList.toggle('open',o);d.querySelector('button').setAttribute('aria-expanded',o?'true':'false')}
dds.forEach(function(d){var b=d.querySelector('button'),t,hov=0;
 /* toucher ou clic : ouvre / ferme. Si la souris vient d'ouvrir le sous-menu au survol, le clic le laisse ouvert. */
 b.addEventListener('click',function(e){e.preventDefault();e.stopPropagation();var o=d.classList.contains('open');if(o&&hov&&Date.now()-hov<1500){hov=0;return}hov=0;closeAll(d);setOpen(d,!o)});
 /* survol : seulement avec une vraie souris sur grand écran (jamais au toucher) */
 d.addEventListener('pointerenter',function(e){if(e.pointerType!=='mouse'||!desk.matches)return;clearTimeout(t);if(!d.classList.contains('open')){closeAll(d);setOpen(d,true);hov=Date.now()}});
 d.addEventListener('pointerleave',function(e){if(e.pointerType!=='mouse'||!desk.matches)return;t=setTimeout(function(){setOpen(d,false);hov=0},250)});
});
burger.addEventListener('click',function(e){e.stopPropagation();var o=!bar.classList.contains('mob-open');bar.classList.toggle('mob-open',o);burger.setAttribute('aria-expanded',o?'true':'false');burger.setAttribute('aria-label',o?T.close:T.menu);document.documentElement.classList.toggle('cnm-lock',o)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){var op=bar.querySelector('.cnm-dd.open');closeAll();if(op)op.querySelector('button').focus();if(bar.classList.contains('mob-open')){burger.click();burger.focus()}}});
document.addEventListener('click',function(e){if(!bar.contains(e.target))closeAll()});
bar.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a');if(a&&bar.classList.contains('mob-open')&&a.getAttribute('href').indexOf('#')>=0){burger.click()}});
// mémoriser la langue choisie
var lk=bar.querySelector('.cnm-lang');if(lk)lk.addEventListener('click',function(){try{localStorage.setItem('cn-lang',en?'fr':'en')}catch(_){}});
})();
"""

CSS = r"""/* Menu commun Core & Nexus : généré par outils/menu.py */
html.cnm .cnbar,html.cnm body>div.top,html.cnm body>header.top{display:none!important}
html.cnm{scroll-padding-top:84px}
html.cnm nav.scroll{top:68px!important;z-index:50}
#cnm{position:sticky;top:0;z-index:1000;background:#EEF1F3;border-bottom:2px solid #111418;font-family:Fredoka,system-ui,sans-serif;color:#111418}
#cnm{padding:0;margin:0;color:#111418;background-image:none;font-size:16px;line-height:1.4;text-align:left}
#cnm *{box-sizing:border-box}
#cnm div,#cnm nav,#cnm ul,#cnm li,#cnm p,#cnm span,#cnm small,#cnm b{margin:0;padding:0;border:0;border-radius:0;background:none;box-shadow:none;list-style:none;min-height:0;gap:0;transform:none;font:inherit;color:inherit;max-width:none}
#cnm li,#cnm div,#cnm nav,#cnm p{display:block}
#cnm li::before,#cnm li::after,#cnm ul::before{content:none;display:none}
#cnm button{min-height:0;margin:0;padding:0;border:0;border-radius:0;background:none;box-shadow:none;font:inherit;color:inherit;transform:none}
#cnm a{color:#111418}
#cnm svg{max-width:none}
#cnm .cnm-in{max-width:1240px;margin:0 auto;padding:0 max(14px,3vw);height:66px;display:flex;align-items:center;gap:14px}
#cnm a{color:#111418;text-decoration:none}
#cnm .cnm-brand{display:flex;align-items:center;gap:10px;margin-right:auto;flex:none}
#cnm .cnm-brand img{width:36px;height:36px;border-radius:50%}
#cnm .cnm-brand b{display:block;font-weight:600;font-size:17px;line-height:1.1}
#cnm .cnm-brand small{display:block;font-size:10.5px;letter-spacing:.14em;color:#45505B;font-weight:600}
#cnm .cnm-ul{list-style:none;margin:0;padding:0;display:flex;gap:2px;align-items:center}
#cnm .cnm-top{display:inline-flex;align-items:center;gap:6px;font:600 15.5px Fredoka,system-ui,sans-serif;color:#111418;background:none;border:0;padding:10px 12px;border-radius:999px;cursor:pointer}
#cnm .cnm-top:hover,#cnm .cnm-dd.open>.cnm-top{background:#fff}
#cnm .cnm-top[aria-current=page]{background:#fff}
#cnm .cnm-top svg{width:12px;height:8px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;transition:transform .2s}
#cnm .cnm-dd.open>.cnm-top svg{transform:rotate(180deg)}
#cnm :focus-visible{outline:3px solid #8A6200;outline-offset:2px}
#cnm .cnm-panel{display:none}
#cnm .cnm-dd.open>.cnm-panel{display:block}
#cnm .cnm-h{margin:0 0 6px;font-weight:600;font-size:13px;letter-spacing:.04em;text-transform:uppercase}
#cnm .cnm-h a{color:var(--pc)}
#cnm .cnm-col{border-top:5px solid var(--pc);padding-top:10px}
#cnm .cnm-col>a,#cnm .cnm-list a{display:block;padding:6px 8px;border-radius:8px;font-size:15px;line-height:1.3}
#cnm .cnm-col>a:hover,#cnm .cnm-list a:hover{background:#EEF1F3}
#cnm .cnm-col a[aria-current=page],#cnm .cnm-list a[aria-current=page]{font-weight:600;background:#EEF1F3}
#cnm .cnm-all{margin:14px 0 0;font-weight:600}
#cnm .cnm-all a{display:inline-flex;background:#111418;color:#fff;padding:9px 16px;border-radius:999px;font-size:14.5px}
#cnm .cnm-lang{display:inline-flex;border:2px solid #111418;border-radius:999px;overflow:hidden;font-weight:600;font-size:13px;flex:none}
#cnm .cnm-lang span{padding:5px 9px}#cnm .cnm-lang span.on{background:#111418;color:#fff}
#cnm .cnm-join{background:#111418;color:#fff;font-weight:600;font-size:15px;padding:10px 16px;border-radius:999px;flex:none}
#cnm .cnm-ch{display:inline-flex;align-items:center;gap:6px;border:2px solid #8A6200;color:#8A6200;background:#fff;font-weight:600;font-size:14.5px;padding:7px 12px;border-radius:999px;flex:none}
#cnm .cnm-ch svg,.cnm-mob svg,.cnm-tw svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
#cnm .cnm-ch svg path:first-child,.cnm-mob svg path:first-child,.cnm-tw svg path:first-child{fill:currentColor}
#cnm .cnm-ch:hover{background:#F4EAD0}
#cnm .cnm-mob{display:none}
.cnm-toast{position:fixed;left:16px;bottom:16px;z-index:1200;display:flex;gap:14px;align-items:flex-start;max-width:360px;background:#fff;border:2px solid #111418;border-radius:18px;box-shadow:6px 6px 0 #C99A2E;padding:14px 16px;font-family:Fredoka,system-ui,sans-serif;color:#111418;transform:translateY(140%) rotate(-2deg);opacity:0;transition:transform .5s cubic-bezier(.2,1.4,.4,1),opacity .3s}
.cnm-toast.in{transform:none;opacity:1}
.cnm-tw{position:relative;flex:none;width:44px;height:44px;border-radius:50%;background:#111418;color:#fff;display:flex;align-items:center;justify-content:center}
.cnm-tw svg{width:22px;height:22px}
.cnm-wave{position:absolute;inset:-2px;border-radius:50%;border:2px solid #C99A2E;animation:cnmw 1.8s ease-out infinite}
@keyframes cnmw{from{transform:scale(1);opacity:1}to{transform:scale(1.7);opacity:0}}
.cnm-tt{margin:0;font-weight:600;font-size:17px}.cnm-tp{margin:3px 0 8px;font-size:14.5px;color:#45505B;line-height:1.35}
.cnm-ta{margin:0;display:flex;gap:12px;align-items:center}.cnm-ta a{background:#111418;color:#fff;font-weight:600;font-size:14.5px;padding:7px 14px;border-radius:999px;text-decoration:none}
.cnm-ta button{border:0;background:none;color:#45505B;font:500 14px Fredoka,sans-serif;cursor:pointer;text-decoration:underline}
@media(min-width:980px) and (max-width:1119px){#cnm .cnm-ch{display:none}}
.cnm-lock .cnm-toast{display:none}
@media (prefers-reduced-motion:reduce){.cnm-toast{transition:none}.cnm-wave{animation:none}}
#cnm .cnm-burger{display:none;width:44px;height:44px;border:2px solid #111418;border-radius:12px;background:#fff;cursor:pointer;padding:0;flex:none;flex-direction:column;align-items:center;justify-content:center;gap:5px}
#cnm .cnm-burger span{display:block;width:20px;height:2.5px;border-radius:2px;background:#111418;transition:transform .2s,opacity .2s}
#cnm.mob-open .cnm-burger span:nth-child(1){transform:translateY(7.5px) rotate(45deg)}
#cnm.mob-open .cnm-burger span:nth-child(2){opacity:0}
#cnm.mob-open .cnm-burger span:nth-child(3){transform:translateY(-7.5px) rotate(-45deg)}
@media(min-width:980px){
 #cnm .cnm-dd{position:relative}
 #cnm .cnm-panel{position:absolute;top:calc(100% + 12px);left:0;background:#fff;border:2px solid #111418;border-radius:18px;box-shadow:10px 10px 0 -2px #111418;padding:18px;min-width:260px}
 #cnm .cnm-panel::before{content:"";position:absolute;left:0;right:0;top:-16px;height:16px}
 #cnm .cnm-dd.wide{position:static}
 #cnm .cnm-dd.wide>.cnm-panel{left:50%;transform:translateX(-50%);width:min(1180px,calc(100vw - 32px));top:72px}
 #cnm .cnm-grid{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:18px}
}
@media(max-width:979px){
 #cnm .cnm-burger{display:inline-flex}
 #cnm .cnm-join{display:none}
 #cnm .cnm-ch{display:none}
 #cnm .cnm-mob{display:flex;flex-direction:column;gap:10px;margin-top:16px}
 #cnm .cnm-mob a{display:flex;align-items:center;justify-content:center;gap:8px;font-weight:600;font-size:17px;padding:13px;border-radius:999px;border:2px solid #111418}
 #cnm .cnm-mch{background:#F4EAD0;color:#111418}
 #cnm .cnm-mjoin{background:#111418;color:#fff}
 .cnm-toast{left:10px;right:10px;bottom:10px;max-width:none}
 #cnm .cnm-nav{display:none;position:absolute;left:0;right:0;top:100%;height:calc(100vh - 68px);height:calc(100dvh - 68px);overflow-y:auto;-webkit-overflow-scrolling:touch;background:#fff;padding:12px max(14px,3vw) 40px;border-bottom:2px solid #111418;z-index:1001}
 #cnm.mob-open .cnm-nav{display:block}
 #cnm .cnm-ul{flex-direction:column;align-items:stretch;gap:4px}
 #cnm .cnm-top{width:100%;justify-content:space-between;font-size:18px;padding:14px 12px;border-radius:12px;background:#EEF1F3}
 #cnm .cnm-panel{padding:10px 4px 6px}
 #cnm .cnm-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:14px}
 #cnm .cnm-col>a,#cnm .cnm-list a{padding:10px 8px;font-size:16px}
 #cnm.mob-open .cnm-ul::after{content:"";display:block;height:8px}
 #cnm .cnm-nav::after{content:"";display:block}
}
@media(min-width:980px){#cnm .cnm-top{white-space:nowrap}}@media(min-width:980px) and (max-width:1379px){#cnm .cnm-ch span{display:none}#cnm .cnm-ch{padding:7px 9px}#cnm .cnm-in{gap:8px}#cnm .cnm-top{padding:10px 7px;font-size:14.5px}#cnm .cnm-join{padding:9px 12px;font-size:14px}#cnm .cnm-brand small{display:none}}
@media(max-width:420px){#cnm .cnm-brand small{display:none}#cnm .cnm-brand b{font-size:15.5px}}
html.cnm-lock{overflow:hidden}
@media print{#cnm{display:none}}
"""

open('public/menu.js', 'w', encoding='utf-8').write(JS.replace('__DATA__', json.dumps(DATA, ensure_ascii=False)))
open('public/menu.css', 'w', encoding='utf-8').write(CSS)

import hashlib
V = hashlib.sha1((open('public/menu.js', encoding='utf-8').read() + CSS).encode()).hexdigest()[:8]  # nouvelle version = nouvelle adresse, pas d'ancienne copie en cache
SNIP = f'<!--MENU--><link rel="stylesheet" href="/menu.css?v={V}"><script>document.documentElement.classList.add(\'cnm\')</script><script src="/menu.js?v={V}" defer></script><!--/MENU-->'
n = 0
for f in glob.glob('public/**/index.html', recursive=True) + ['home_tpl.html']:
    s = open(f, encoding='utf-8').read()
    if '<!--MENU-->' in s:
        s2 = re.sub(r'<!--MENU-->.*?<!--/MENU-->', lambda m: SNIP, s, flags=re.S)
    else:
        s2 = s.replace('</head>', SNIP + '</head>', 1)
    if s2 != s:
        open(f, 'w', encoding='utf-8').write(s2); n += 1
print('menu ok :', n, 'pages mises à jour ;', len(en_pages), 'pages anglaises connues')
