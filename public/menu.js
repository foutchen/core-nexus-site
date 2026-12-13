/* Menu commun Core & Nexus : fichier généré par outils/menu.py, ne pas modifier à la main. */
(function(){
var D={"poles": [{"n": 1, "slug": "mecanique-et-structures", "fr": "Mécanique et structures", "en": "Mechanics and structures", "c": "#2F5D8A", "themes": [{"slug": "mecanique", "fr": "Mécanique", "en": "Mechanics"}, {"slug": "genie-civil", "fr": "Génie civil et structures", "en": "Civil and structural engineering"}, {"slug": "materiaux", "fr": "Matériaux et corrosion", "en": "Materials and corrosion"}], "concepts": [{"slug": "contrainte-et-limite-elastique", "fr": "La contrainte et la limite d'élasticité", "en": "Stress and yield strength"}, {"slug": "flambement", "fr": "Le flambement", "en": "Buckling"}]}, {"n": 2, "slug": "energie-et-procedes", "fr": "Énergie et procédés", "en": "Energy and processes", "c": "#A2492F", "themes": [{"slug": "procedes", "fr": "Procédés", "en": "Processes"}, {"slug": "thermodynamique", "fr": "Thermodynamique", "en": "Thermodynamics"}, {"slug": "energies", "fr": "Énergies et transition", "en": "Energy and transition"}], "concepts": [{"slug": "cavitation-et-npsh", "fr": "La cavitation et le NPSH", "en": "Cavitation and NPSH"}, {"slug": "soupape-de-securite", "fr": "La soupape de sécurité", "en": "The safety valve"}]}, {"n": 3, "slug": "electricite-et-automatisme", "fr": "Électricité et automatisme", "en": "Electrical and automation", "c": "#8A6200", "themes": [{"slug": "electricite", "fr": "Électricité", "en": "Electricity"}, {"slug": "instrumentation", "fr": "Instrumentation et automatisme", "en": "Instrumentation and automation"}], "concepts": [{"slug": "capteur-intelligent", "fr": "Le capteur intelligent", "en": "The smart sensor"}, {"slug": "automate-programmable", "fr": "L'automate programmable", "en": "The programmable logic controller"}]}, {"n": 4, "slug": "numerique-et-ia", "fr": "Numérique et IA", "en": "Digital and AI", "c": "#2A7262", "themes": [{"slug": "informatique", "fr": "Informatique", "en": "Computing"}, {"slug": "outils-numeriques", "fr": "Outils numériques de l'ingénieur", "en": "Digital tools for engineers"}, {"slug": "intelligence-artificielle", "fr": "Intelligence artificielle", "en": "Artificial intelligence"}, {"slug": "cybersecurite", "fr": "Cybersécurité industrielle", "en": "Industrial cybersecurity"}], "concepts": [{"slug": "intelligence-artificielle", "fr": "L'intelligence artificielle, c'est quoi ?", "en": "What is artificial intelligence?"}, {"slug": "agent-ia", "fr": "L'agent IA", "en": "The AI agent"}, {"slug": "choisir-un-modele-d-ia", "fr": "Comment choisir un modèle d'IA", "en": "How to choose an AI model"}]}, {"n": 5, "slug": "securite-et-hse", "fr": "Sécurité et HSE", "en": "Safety and HSE", "c": "#6E6A1F", "themes": [{"slug": "hse", "fr": "HSE et sécurité des procédés", "en": "HSE and process safety"}], "concepts": [{"slug": "atmosphere-explosive-atex", "fr": "L'atmosphère explosive (ATEX)", "en": "Explosive atmospheres (ATEX)"}, {"slug": "barrieres-de-securite", "fr": "Les barrières de sécurité", "en": "Safety barriers"}]}, {"n": 6, "slug": "management-strategie-et-veille", "fr": "Management, stratégie et veille", "en": "Management, strategy and watch", "c": "#6B4C8A", "themes": [{"slug": "management", "fr": "Management de projet et d'équipe", "en": "Project and team management"}, {"slug": "strategie", "fr": "Stratégie", "en": "Strategy"}, {"slug": "veille", "fr": "Veille industrielle", "en": "Industry watch"}], "concepts": [{"slug": "chemin-critique", "fr": "Le chemin critique", "en": "The critical path"}, {"slug": "loi-de-pareto", "fr": "La loi de Pareto, ou règle des 80/20", "en": "The Pareto principle, or 80/20 rule"}]}], "en": ["/en/", "/en/actu/", "/en/actu/agents-ia-petrole/", "/en/actu/black-out-repsol-plainte/", "/en/actu/deja-parus/", "/en/actu/explosion-poussieres-fremont/", "/en/actu/fid-argentina-lng/", "/en/actu/flng-standardisees-wison/", "/en/actu/huawei-infrastructure-ia/", "/en/actu/pont-galafoot-beton/", "/en/actu/presentateur-ia/", "/en/concepts/", "/en/concepts/agent-ia/", "/en/concepts/atmosphere-explosive-atex/", "/en/concepts/automate-programmable/", "/en/concepts/barrieres-de-securite/", "/en/concepts/capteur-intelligent/", "/en/concepts/cavitation-et-npsh/", "/en/concepts/chemin-critique/", "/en/concepts/choisir-un-modele-d-ia/", "/en/concepts/contrainte-et-limite-elastique/", "/en/concepts/flambement/", "/en/concepts/intelligence-artificielle/", "/en/concepts/loi-de-pareto/", "/en/concepts/soupape-de-securite/", "/en/cybersecurite/", "/en/electricite/", "/en/energies/", "/en/genie-civil/", "/en/hse/", "/en/informatique/", "/en/instrumentation/", "/en/intelligence-artificielle/", "/en/management/", "/en/materiaux/", "/en/mecanique/", "/en/mecanique/fatigue-des-metaux/", "/en/outils-numeriques/", "/en/poles/", "/en/poles/electricite-et-automatisme/", "/en/poles/energie-et-procedes/", "/en/poles/management-strategie-et-veille/", "/en/poles/mecanique-et-structures/", "/en/poles/numerique-et-ia/", "/en/poles/securite-et-hse/", "/en/procedes/", "/en/strategie/", "/en/thermodynamique/", "/en/veille-fin-2026/", "/en/veille/"]};
var path=location.pathname.replace(/index\.html$/,'');
var en=path==='/en/'||path.indexOf('/en/')===0;
try{var want=localStorage.getItem('cn-lang');var alt=en?(path.slice(3)||'/'):('/en'+path);
 if(want&&want!==(en?'en':'fr')&&(en||D.en.indexOf(alt)>=0)&&!/[?&]lang=/.test(location.search)){location.replace(alt+location.hash);return}}catch(_){}
var L=en?'en':'fr', P=en?'/en':'';
var T={fr:{home:'Accueil',poles:'Pôles',allp:'Tous les pôles',cpt:'Concepts clés',allc:'Tous les concepts clés',actu:"L'actu",une:'À la une',week:"L'actu de la semaine",past:'Déjà parus',defi:'Le défi',join:'Rejoindre le groupe',menu:'Menu',close:'Fermer',pole:'Pôle',sw:'English',swl:'Read this page in English'},
       en:{home:'Home',poles:'Divisions',allp:'All divisions',cpt:'Key concepts',allc:'All key concepts',actu:'News',une:'Featured',week:"This week's news",past:'Past news',defi:'The challenge',join:'Join the group',menu:'Menu',close:'Close',pole:'Division',sw:'Français',swl:'Lire cette page en français'}}[L];
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')}
function has(u){return !en||D.en.indexOf(u)>=0}
function href(u){ /* u : adresse française, ex. /concepts/flambement/ ; en anglais, on reste en anglais seulement si la page existe */
  var h=u.split('#'),p=h[0],a=h[1]?'#'+h[1]:'';
  if(!en)return u; return (D.en.indexOf('/en'+p)>=0?'/en'+p:p)+a}
function link(u,t,cls){return '<a href="'+esc(href(u))+'"'+(cls?' class="'+cls+'"':'')+(cur(u)?' aria-current="page"':'')+'>'+esc(t)+'</a>'}
function cur(u){if(u.indexOf('#')>=0)return false;var p=u.split('#')[0];return (en?'/en'+p:p)===path||(p===path&&!en)}
var nm=function(o){return en?o.en:o.fr};
// sous-menu Pôles : chaque pôle et ses thèmes
var polesHTML=D.poles.map(function(p){return '<div class="cnm-col" style="--pc:'+p.c+'"><p class="cnm-h">'+link('/poles/'+p.slug+'/',T.pole+' '+('0'+p.n).slice(-2)+' · '+nm(p))+'</p>'+p.themes.map(function(t){return link('/'+t.slug+'/',nm(t))}).join('')+'</div>'}).join('');
var cptHTML=D.poles.map(function(p){return p.concepts.length?'<div class="cnm-col" style="--pc:'+p.c+'"><p class="cnm-h">'+esc(('0'+p.n).slice(-2)+' · '+nm(p))+'</p>'+p.concepts.map(function(k){return link('/concepts/'+k.slug+'/',nm(k))}).join('')+'</div>':''}).join('');
var items=[
 {t:T.home,u:'/'},
 {t:T.poles,id:'poles',wide:1,html:'<div class="cnm-grid">'+polesHTML+'</div><p class="cnm-all">'+link('/poles/',T.allp)+'</p>'},
 {t:T.cpt,id:'cpt',wide:1,html:'<div class="cnm-grid">'+cptHTML+'</div><p class="cnm-all">'+link('/concepts/',T.allc)+'</p>'},
 {t:T.actu,id:'actu',html:'<div class="cnm-list">'+link('/#une',T.une)+link('/actu/',T.week)+link('/actu/deja-parus/',T.past)+'</div>'},
 {t:T.defi,u:'/#defi'}
];
var other=en?(path.slice(3)||'/'):('/en'+path);
var swOk=en?true:D.en.indexOf(other)>=0;
var sw=swOk?'<a class="cnm-lang" href="'+esc(other)+location.hash+'" hreflang="'+(en?'fr':'en')+'" lang="'+(en?'fr':'en')+'" title="'+esc(T.swl)+'"><span'+(en?'':' class="on"')+'>FR</span><span'+(en?' class="on"':'')+'>EN</span></a>':'';
var nav='<ul class="cnm-ul">'+items.map(function(it,i){
  if(it.u)return '<li>'+link(it.u,it.t,'cnm-top')+'</li>';
  return '<li class="cnm-dd'+(it.wide?' wide':'')+'"><button type="button" class="cnm-top" aria-expanded="false" aria-controls="cnm-p'+i+'">'+esc(it.t)+'<svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1.5l5 5 5-5"/></svg></button><div class="cnm-panel" id="cnm-p'+i+'">'+it.html+'</div></li>'}).join('')+'</ul>';
var bar=document.createElement('div');bar.id='cnm';bar.setAttribute('role','banner');
bar.innerHTML='<div class="cnm-in"><a class="cnm-brand" href="'+(en?'/en/':'/')+'"><img src="/logo.png" alt="" width="36" height="36"><span><b>Core &amp; Nexus</b><small>ENGINEERING COMMUNITY</small></span></a>'
 +'<nav class="cnm-nav" id="cnm-nav" aria-label="'+(en?'Main menu':'Menu principal')+'">'+nav+'</nav>'
 +sw+'<a class="cnm-join" href="'+(en&&D.en.indexOf('/en/')>=0?'/en/':'/')+'#rejoindre">'+esc(T.join)+'</a>'
 +'<button type="button" class="cnm-burger" aria-expanded="false" aria-controls="cnm-nav" aria-label="'+esc(T.menu)+'"><span></span><span></span><span></span></button></div>';
document.body.insertBefore(bar,document.body.firstChild);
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
