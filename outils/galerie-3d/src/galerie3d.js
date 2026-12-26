/* Galerie en porte-à-faux : maquette 3D pédagogique (Core & Nexus).
   Repère du modèle : x vers le vide, y en travers, z vers le haut (mètres) ; trame non officielle, diamètres choisis pour le dessin. */
import {
  WebGLRenderer, Scene, PerspectiveCamera, Vector3, Color, Group, Mesh, InstancedMesh, BufferGeometry, BufferAttribute, InstancedBufferAttribute,
  CylinderGeometry, SphereGeometry, BoxGeometry, PlaneGeometry, MeshStandardMaterial, MeshPhysicalMaterial, MeshBasicMaterial, ShadowMaterial, ShaderMaterial,
  DirectionalLight, HemisphereLight, TextureLoader, SRGBColorSpace, EquirectangularReflectionMapping, PMREMGenerator, NeutralToneMapping, PCFShadowMap, Plane,
  Matrix4, Quaternion, CanvasTexture, RepeatWrapping, DoubleSide, ConeGeometry, Shape, ShapeGeometry, MathUtils
} from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import DATA from '../data3d.json';

const ZB = 1.5, H = 7, W = 4, ZT = ZB + H, AX = [-6, 0, 6, 12, 18, 24];
const BX = { x0: -1.5, x1: 25.5, y: 2.75, z0: ZB + .75, z1: ZB + 6, fl: ZB + 1.35 };
const V = (x, y, z) => new Vector3(x, z, -y);
const lerp = (a, b, t) => a + (b - a) * t, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const taper = (x, a, b) => lerp(a, b, clamp(x / 24));
const noise = (x, y) => (Math.sin(x * .31 + 1.7) * Math.cos(y * .27 + .4) + .5 * Math.sin(x * .73 + y * .41) + .3 * Math.sin(y * .9 - x * .6 + 2)) / 1.8;
export function ground(x, y) {
  const xs = x - .012 * y * y * (Math.abs(y) < 40 ? 1 : 1600 / (y * y)) * .35; let z;
  if (xs < 2) z = lerp(2.62, .15, smooth(-11, .5, xs));
  else { const d = xs - 2; z = .15 - 17.2 * smooth(-3, 34, d) + 17.2 * smooth(-3, 34, 0); if (d > 20) z -= 9 * smooth(20, 75, d); }
  return z + noise(x, y) * (.12 + .55 * Math.min(1, smooth(6, 26, Math.abs(y)) + smooth(6, 30, x) + smooth(12, 30, -x)));
}
/* ---- petites géométries ---- */
const UP = new Vector3(0, 1, 0);
function tubeG(a, b, r, seg = 18, r2 = r) {
  const A = V(...a), B = V(...b), d = B.clone().sub(A), L = d.length(), g = new CylinderGeometry(r2, r, L, seg, 1);
  g.applyMatrix4(new Matrix4().compose(A.add(B).multiplyScalar(.5), new Quaternion().setFromUnitVectors(UP, d.normalize()), new Vector3(1, 1, 1))); return g;
}
function boxG(x0, y0, z0, x1, y1, z1) { const g = new BoxGeometry(x1 - x0, z1 - z0, y1 - y0); g.translate((x0 + x1) / 2, (z0 + z1) / 2, -(y0 + y1) / 2); return g; }
function ballG(x, y, z, r) { const g = new SphereGeometry(r, 18, 12); g.translate(x, z, -y); return g; }
const join = (l, m, o = {}) => { const k = new Mesh(mergeGeometries(l.map(g => g.index ? g.toNonIndexed() : g)), m); k.castShadow = o.cast !== false; k.receiveShadow = !!o.recv; l.forEach(g => g.dispose()); return k; };

export function createGalerie(host, opt) {
  const still = opt.still, small = Math.min(innerWidth, innerHeight) < 700, base = opt.base;
  const renderer = new WebGLRenderer({ antialias: true, powerPreference: 'high-performance', preserveDrawingBuffer: !!opt.capture });
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, small ? 1.6 : 1.9));
  renderer.toneMapping = NeutralToneMapping; renderer.toneMappingExposure = 1.02; renderer.shadowMap.enabled = true; renderer.shadowMap.type = PCFShadowMap; renderer.shadowMap.autoUpdate = false; renderer.localClippingEnabled = true;
  const cv = renderer.domElement; cv.className = 'g3-cv'; cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', opt.t.aria); cv.tabIndex = 0;
  const wrap = document.createElement('div'); wrap.className = 'g3-in'; wrap.append(cv); host.append(wrap);
  const scene = new Scene(), cam = new PerspectiveCamera(36, 1, .1, 900);
  /* ---- lumière ---- */
  const sunD = V(Math.cos(-72 * Math.PI / 180) * Math.cos(.5236), Math.sin(-72 * Math.PI / 180) * Math.cos(.5236), Math.sin(.5236));
  const sun = new DirectionalLight(0xffe6c4, 3.1); sun.position.copy(sunD).multiplyScalar(70).add(V(10, 0, 0)); sun.target.position.copy(V(10, 0, -2)); sun.castShadow = true; sun.shadow.mapSize.set(small ? 1536 : 2048, small ? 1536 : 2048);
  Object.assign(sun.shadow.camera, { left: -30, right: 30, top: 26, bottom: -26, near: 10, far: 130 }); sun.shadow.bias = -.0006; sun.shadow.normalBias = .04; sun.shadow.radius = 2.5; scene.add(sun, sun.target, new HemisphereLight(0xbfd6f0, 0x8a7458, .5));
  /* ---- matières ---- */
  const orange = new MeshPhysicalMaterial({ color: '#E2440C', roughness: .36, clearcoat: .45, clearcoatRoughness: .18 });
  const steel = new MeshStandardMaterial({ color: '#c9ced3', roughness: .28, metalness: 1 }), dark = new MeshStandardMaterial({ color: '#23272b', roughness: .7 }), white = new MeshStandardMaterial({ color: '#f4f2ee', roughness: .6, emissive: '#fff3e0', emissiveIntensity: .38 });
  const conc = new MeshStandardMaterial({ color: '#b3aea2', roughness: .92 }), glass = new MeshPhysicalMaterial({ color: '#dff0f3', roughness: .03, metalness: 0, transparent: true, opacity: .2, envMapIntensity: 1.6 });
  const lampM = new MeshBasicMaterial({ color: '#fff4df', toneMapped: false }), floorM = new MeshStandardMaterial({ color: '#d8d6d0', roughness: .12, metalness: .05, emissive: '#fff', emissiveIntensity: .05 });
  const satin = (() => { // bardage satiné : lits horizontaux, panneaux de 3 m environ
    const c = document.createElement('canvas'); c.width = 2048; c.height = 512; const g = c.getContext('2d'); let s = 7; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647, A = 9, B = 8;
    for (let j = 0; j < B; j++) for (let i = 0; i < A; i++) { const v = 214 + rnd() * 16 | 0; g.fillStyle = `rgb(${v},${v + 2},${v + 5})`; g.fillRect(i * 2048 / A, j * 512 / B, 2048 / A + 1, 512 / B + 1); }
    g.fillStyle = 'rgba(40,46,52,.62)'; for (let j = 1; j < B; j++) g.fillRect(0, j * 512 / B - 1, 2048, 2); g.fillStyle = 'rgba(60,66,72,.38)'; for (let i = 1; i < A; i++) g.fillRect(i * 2048 / A - 1, 0, 2, 512);
    const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; t.anisotropy = 8; return new MeshStandardMaterial({ map: t, roughness: .27, metalness: 1, envMapIntensity: 1.12 });
  })();
  const grad = (f, w = 512, h = 128) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; return t; };
  const murT = grad((g, w, h) => { g.fillStyle = '#b9b4ab'; g.fillRect(0, 0, w, h); for (let i = 0; i < 8; i++) { const x = (i + .5) * w / 8, q = g.createRadialGradient(x, h * .18, 4, x, h * .3, w / 9); q.addColorStop(0, 'rgba(255,250,240,.95)'); q.addColorStop(1, 'rgba(255,250,240,0)'); g.fillStyle = q; g.fillRect(0, 0, w, h); } const q = g.createLinearGradient(0, 0, 0, h); q.addColorStop(.55, 'rgba(70,64,56,0)'); q.addColorStop(1, 'rgba(70,64,56,.42)'); g.fillStyle = q; g.fillRect(0, 0, w, h); });
  const solT = grad((g, w, h) => { g.fillStyle = '#a9a7a2'; g.fillRect(0, 0, w, h); for (const y of [.24, .5, .76]) { const q = g.createLinearGradient(0, (y - .09) * h, 0, (y + .09) * h); q.addColorStop(0, 'rgba(255,253,247,0)'); q.addColorStop(.5, 'rgba(255,253,247,.75)'); q.addColorStop(1, 'rgba(255,253,247,0)'); g.fillStyle = q; for (let i = 0; i < 8; i++) g.fillRect((i + .22) * w / 8, 0, w / 8 * .56, h); } for (const y of [0, 1]) { const q = g.createLinearGradient(0, y ? h : 0, 0, y ? h * .72 : h * .28); q.addColorStop(0, 'rgba(60,56,50,.5)'); q.addColorStop(1, 'rgba(60,56,50,0)'); g.fillStyle = q; g.fillRect(0, 0, w, h); } });
  const murM = new MeshBasicMaterial({ map: murT, toneMapped: false }), plafM = new MeshBasicMaterial({ color: '#c9c4ba', toneMapped: false }); floorM.map = solT; floorM.emissiveMap = solT; floorM.emissive.set('#fff'); floorM.emissiveIntensity = .42; floorM.color.set('#999'); floorM.roughness = .08;
  const loader = new TextureLoader(); let pending = 3; const ready = () => { if (!--pending) { dirty = true; shadow(); wrap.classList.add('ok'); opt.onReady && opt.onReady(); } };
  loader.load(base + 'panorama.webp', t => { t.colorSpace = SRGBColorSpace; t.mapping = EquirectangularReflectionMapping; scene.background = t; const p = new PMREMGenerator(renderer); scene.environment = p.fromEquirectangular(t).texture; scene.environmentIntensity = 1.05; p.dispose(); ready(); }, undefined, ready);

  /* ---- terrain : ombres des arbres déjà peintes, ombre de la galerie en direct ---- */
  const CUT = -4.0, clip = new Plane(new Vector3(0, 0, -1), 999), HALF = 72;   // plan de coupe « sous terre »
  const N = small ? 130 : 180, tv = new Float32Array((N + 1) ** 2 * 3), tu = new Float32Array((N + 1) ** 2 * 2), ti = [];
  for (let i = 0, k = 0; i <= N; i++) for (let j = 0; j <= N; j++, k++) {
    const f = q => { const t = 2 * q / N - 1; return Math.sign(t) * Math.abs(t) ** 1.45 * HALF; }, x = f(i) + 8, y = f(j);
    tv.set([x, ground(x, y), -y], k * 3); tu.set([(x - 8 + HALF) / (2 * HALF), (y + HALF) / (2 * HALF)], k * 2); if (i < N && j < N) { const a = i * (N + 1) + j; ti.push(a, a + N + 1, a + N + 2, a, a + N + 2, a + 1); }
  }
  const tg = new BufferGeometry(); tg.setAttribute('position', new BufferAttribute(tv, 3)); tg.setAttribute('uv', new BufferAttribute(tu, 2)); tg.setIndex(ti); tg.computeVertexNormals();
  const solM = new MeshBasicMaterial({ color: '#8b765a', toneMapped: false, transparent: true, clippingPlanes: [clip], side: DoubleSide });
  solM.onBeforeCompile = s => {
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vW;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvW=position;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 vW; float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);} float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}`)
      .replace('#include <map_fragment>', `#include <map_fragment>
float d1=n2(vW.xz*3.1)*.5+n2(vW.xz*9.7)*.3+n2(vW.xz*27.)*.2; diffuseColor.rgb*=.80+.42*d1; float rr=length(vW.xz-vec2(8.,0.)); diffuseColor.a*=1.-smoothstep(58.,71.,rr);`);
  };
  loader.load(base + 'sol.webp', t => { t.colorSpace = SRGBColorSpace; t.anisotropy = 8; solM.map = t; solM.color.set('#fff'); solM.needsUpdate = true; ready(); }, undefined, ready);
  const terrain = new Mesh(tg, solM), shade = new Mesh(tg, new ShadowMaterial({ opacity: .46, color: '#14120f', clippingPlanes: [clip], polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, depthWrite: false })); shade.receiveShadow = true; shade.renderOrder = 1; scene.add(terrain, shade);
  /* coupe du terrain */
  const coupe = new Group(); { const sh = new Shape(), X0 = -64, X1 = 64, Zb = -40; sh.moveTo(X0, Zb); for (let x = X0; x <= X1; x += .5) sh.lineTo(x, ground(x, CUT)); sh.lineTo(X1, Zb); const g = new ShapeGeometry(sh);
    const m = new ShaderMaterial({ transparent: true, side: DoubleSide, uniforms: { o: { value: 0 } }, vertexShader: 'varying vec2 p;void main(){p=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec2 p;uniform float o;float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);} float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float g(float x){float s=x-.067;float z;if(s<2.){float t=clamp((s+11.)/11.5,0.,1.);z=mix(2.62,.15,t*t*(3.-2.*t));}else{float d=s-2.;float t=clamp((d+3.)/37.,0.,1.);z=.15-17.2*t*t*(3.-2.*t)+.31;float u=clamp((d-20.)/55.,0.,1.);z-=9.*u*u*(3.-2.*u);}return z;}
void main(){float dep=g(p.x)-p.y+.5*(n2(p*.5)-.5);float n=n2(p*1.3)*.5+n2(p*4.)*.3+n2(p*15.)*.2;vec3 c=mix(vec3(.36,.25,.17),vec3(.60,.47,.33),smoothstep(.5,1.1,dep));c=mix(c,vec3(.66,.58,.46),smoothstep(3.4,4.4,dep+n));float bed=smoothstep(.42,.5,abs(fract((p.y+p.x*.12+n*.8)*.55)-.5));c=mix(c,vec3(.74,.69,.60),smoothstep(7.,9.,dep+n)*.85);c*=.78+.42*n-.16*bed*smoothstep(4.,7.,dep);float a=smoothstep(-64.,-52.,p.x)*(1.-smoothstep(52.,64.,p.x));gl_FragColor=vec4(pow(c,vec3(1.05)),a*o);
#include <colorspace_fragment>
}` });
    m.fragmentShader = m.fragmentShader.replace('#include <colorspace_fragment>', ''); const k = new Mesh(g, m); k.position.z = -CUT; coupe.add(k); coupe.visible = false; coupe.userData.m = m; } scene.add(coupe);
  /* ---- végétation : images d'arbres toujours tournées vers la caméra ---- */
  const sprU = { map: { value: null }, tgt: { value: V(8, 0, 3) }, clear: { value: 1 }, cutZ: { value: 999 } };
  const sprM = new ShaderMaterial({ uniforms: sprU, side: DoubleSide, alphaToCoverage: true, vertexShader: `attribute vec4 a;attribute vec2 k;varying vec2 u;varying float f,dst;uniform vec3 tgt;uniform float clear,cutZ;
void main(){vec3 c=a.xyz;vec3 d=cameraPosition-c;d.y=0.;dst=length(cameraPosition-c);d=normalize(d);vec3 r=vec3(d.z,0.,-d.x);vec3 w=c+r*(position.x*a.w*k.y)+vec3(0.,(position.y)*a.w,0.);
vec2 A=cameraPosition.xz,B=tgt.xz;vec2 ab=B-A;float t=dot(c.xz-A,ab)/dot(ab,ab);float ds=length(c.xz-A-ab*clamp(t,0.,1.));f=clear*(1.-smoothstep(4.5+9.*clamp(t,0.,1.),6.+10.*clamp(t,0.,1.),ds))*step(t,.93)*step(1.5,a.w);if(clear>.5&&a.w>3.)f=max(f,1.-smoothstep(17.,25.,dst));if(c.z>cutZ)f=1.;
float i=k.x;u=vec2((mod(i,4.)+.012+(position.x+.5)*.976)/4.,1.-(floor(i/4.)+.012+(1.-position.y)*.976)/2.);gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,
    fragmentShader: `uniform sampler2D map;varying vec2 u;varying float f,dst;
void main(){if(f>.97)discard;vec4 c=texture2D(map,u,-.5);float al=clamp((c.a-.36)/max(fwidth(c.a),.08)+.5,0.,1.)*(1.-f);if(al<.06)discard;vec3 q=c.rgb;float gr=step(.75,u.x)*(1.-step(.5,u.y));q=mix(q*1.06,mix(vec3(dot(q,vec3(.33))),q,.62)*vec3(1.02,.93,.80)*(.62+.42*smoothstep(0.,.32,u.y)),gr);q=mix(q,vec3(.70,.78,.86),clamp((dst-55.)/330.,0.,.4));gl_FragColor=vec4(q,al);}` });
  loader.load(base + 'arbres.webp', t => { t.anisotropy = 4; sprU.map.value = t; ready(); }, undefined, ready); // valeurs déjà en sRGB : affichées telles quelles
  { const TY = [0, 1, 0, 2, 3, 4, 5], SZ = [14, 14, 14, 14, 8, 8, 8], L = [];
    for (const [x, y, k, s] of DATA.T) L.push([x, y, TY[k], SZ[k] * s * (k === 2 ? 1.08 : 1), (x * 7 + y) % 2 > 0 ? 1 : -1, .1]);
    for (const [x, y, s] of DATA.B) L.push([x, y, 6, 2 * s * .62, 1, .05]);
    const gN = small ? 1700 : 3200; for (const [x, y, s] of DATA.G.slice(0, gN)) L.push([x, y, 7, .72 * s * .8, (x * 10 | 0) % 2 ? 1 : -1, .04]);
    const g = new PlaneGeometry(1, 1); g.translate(0, .5, 0); const m = new InstancedMesh(g, sprM, L.length), a = new Float32Array(L.length * 4), k = new Float32Array(L.length * 2);
    L.forEach(([x, y, i, s, f, dn], n) => { a.set([x, ground(x, y) - dn * s * .12 - .05, -y, s], n * 4); k.set([i, f], n * 2); }); g.setAttribute('a', new InstancedBufferAttribute(a, 4)); g.setAttribute('k', new InstancedBufferAttribute(k, 2)); m.frustumCulled = false; scene.add(m); }

  /* ---- fondations ---- */
  const fond = new Group(), massifs = [], piles = new Group();
  for (const s of [-1, 1]) { massifs.push(boxG(-1.1, s * W - 1, -1.6, 1.1, s * W + 1, ZB - 1.08), boxG(-7, s * W - 1, -.6, -5, s * W + 1, 1.7)); }
  const massif = join(massifs, conc, { recv: true }); fond.add(massif);
  { const l = []; for (const s of [-1, 1]) for (const [cx, zt] of [[0, -1.5], [-6, -.5]]) for (const dx of [-.65, 0, .65]) for (const dy of [-.62, .62]) l.push(tubeG([cx + dx, s * W + dy, zt], [cx + dx * 2.6, s * W + dy * 1.2, zt - 20], .13, 10)); const m = join(l, new MeshStandardMaterial({ color: '#e9e4d6', roughness: .7, emissive: '#e9e4d6', emissiveIntensity: .25 }), { cast: false }); piles.add(m); piles.visible = false; fond.add(piles); }
  scene.add(fond);
  /* ---- charpente, tronçon par tronçon ---- */
  const segs = []; for (let s = 0; s < 5; s++) segs.push({ o: [], r: [], g: new Group() });
  for (const m of DATA.m) (m.g === 'brace' ? segs[m.seg].r : segs[m.seg].o).push(tubeG(m.a, m.b, m.r, m.g === 'brace' ? 8 : 20));
  for (const s of [-1, 1]) { const y = s * W; AX.forEach((x, k) => { const sg = segs[Math.max(k - 1, 0)], r = taper(x, .25, .165); sg.o.push(ballG(x, y, ZT, r)); if (k) sg.o.push(ballG(x, y, ZB, r));
      if (k < 5) for (const z of k ? [ZT, ZB] : [ZT]) { const xj = x + 1.1, R = r + .03; segs[k].o.push(tubeG([xj - .05, y, z], [xj + .05, y, z], R, 20)); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; segs[k].r.push(tubeG([xj - .085, y + Math.cos(a) * (R - .02), z + Math.sin(a) * (R - .02)], [xj + .085, y + Math.cos(a) * (R - .02), z + Math.sin(a) * (R - .02)], .016, 6)); } } });
    const o = segs[0].o; o.push(boxG(-6.42, y - .42, ZT - .36, -5.58, y + .42, ZT - .3)); o.push(boxG(-6.22, y - .4, ZT - .32, -6.18, y + .4, ZT), boxG(-5.82, y - .4, ZT - .32, -5.78, y + .4, ZT)); }
  segs.forEach(s => { s.g.add(join(s.o, orange, { recv: true })); s.g.add(join(s.r, steel)); scene.add(s.g); });
  // pivots : chape triangulaire et axe
  const piv = new Group(); { const o = [], r = []; for (const s of [-1, 1]) { const y = s * W; const tri = (y0, y1, w0, z0, w1, z1) => { const g = new CylinderGeometry(w1 * Math.SQRT1_2, w0 * Math.SQRT1_2, z1 - z0, 4, 1); g.rotateY(Math.PI / 4); g.scale(1, 1, (y1 - y0) / ((w0 + w1) / 2)); g.translate(0, (z0 + z1) / 2, -(y0 + y1) / 2); return g; };
      for (const d of [-.17, .17]) o.push(tri(y + d - .045, y + d + .045, 1.05, ZB - 1.02, .3, ZB - .42)); segs[0].g.add(join([tri(y - .055, y + .055, .3, ZB - .62, .8, ZB - .12)], orange)); o.push(boxG(-.75, y - .55, ZB - 1.1, .75, y + .55, ZB - 1.02)); r.push(tubeG([0, y - .3, ZB - .52], [0, y + .3, ZB - .52], .12, 18)); for (const bx of [-.62, -.2, .2, .62]) for (const by of [-.44, .44]) r.push(tubeG([bx, y + by, ZB - 1.05], [bx, y + by, ZB - .92], .035, 6)); } piv.add(join(o, orange, { recv: true }), join(r, steel)); } scene.add(piv);
  // tirants : 2 groupes de 4
  const ties = new Group(); { const r = [], o = []; for (const s of [-1, 1]) for (const [dx, dy] of [[-.28, -.28], [.28, -.28], [.28, .28], [-.28, .28]]) { const x = -6 + dx, y = s * W + dy; r.push(tubeG([x, y, 0], [x, y, ZT - .33 - 1.72], .036, 10), tubeG([x, y, .45], [x, y, .95], .062, 10)); o.push(tubeG([x, y, -.04], [x, y, .14], .08, 10)); } ties.add(join(r, steel), join(o, orange)); ties.position.y = 1.72; } scene.add(ties);
  /* ---- boîte, terrasse, passerelle ---- */
  const boxe = new Group(); { const { x0, x1, y, z0, z1, fl } = BX, t = .2;
    const flanc = s => { const g = new BoxGeometry(x1 - x0, z1 - z0, t); g.translate((x0 + x1) / 2, (z0 + z1) / 2, -s * (y - t / 2)); const m = new Mesh(g, satin); m.castShadow = m.receiveShadow = true; return m; }; boxe.add(flanc(-1), flanc(1));
    const toit = new Mesh(boxG(x0, -y + t, z1 - .28, x1, y - t, z1), new MeshStandardMaterial({ color: '#c6cace', roughness: .36, metalness: .85 })); toit.castShadow = true; boxe.add(toit);
    boxe.add(join([boxG(x0, -y + t, z0, x1, y - t, z0 + .2), boxG(x0, -y + t, z0 + .2, x0 + 1.4, y - t, fl), boxG(24.05, -y + t, z0 + .2, x1, y - t, fl), boxG(x1, -y + .1, fl - .22, 27, y - .1, fl)], dark, { recv: true }));
    boxe.add(join([boxG(0, -y + t, fl, 24, -y + t + .02, z1 - .28), boxG(0, y - t - .02, fl, 24, y - t, z1 - .28)], murM, { cast: false }), join([boxG(-1.5, -y + t, z1 - .33, 25.5, y - t, z1 - .28)], plafM, { cast: false }), join([boxG(-1.5, -y + t, fl, 0, -y + t + .02, z1 - .28), boxG(-1.5, y - t - .02, fl, 0, y - t, z1 - .28), boxG(24, -y + t, fl, 25.5, -y + t + .02, z1 - .28), boxG(24, y - t - .02, fl, 25.5, y - t, z1 - .28)], white, { cast: false })); boxe.add(join([boxG(0, -y + t, fl - .02, 24, y - t, fl)], floorM, { cast: false }));
    const l = []; for (let i = 0; i < 8; i++) for (const yy of [-1.4, 0, 1.4]) l.push(boxG(.9 + 3 * i, yy - .04, z1 - .36, 2.3 + 3 * i, yy + .04, z1 - .335)); boxe.add(join(l, lampM, { cast: false }));
    const fr = []; for (const xg of [.02, 23.98]) for (const yy of [-y + t, -.9, .9, y - t]) fr.push(boxG(xg - .05, yy - .04, fl, xg + .05, yy + .04, z1 - .28)); boxe.add(join(fr, dark, { cast: false }));
    // dessins accrochés, purement décoratifs
    const ds = [], dn = []; for (let i = 0; i < 6; i++) for (const s of [-1, 1]) { const X = 2.4 + i * 3.7, Y = s * (y - t - .04); ds.push(boxG(X, Math.min(Y, Y - s * .03), fl + 1.05, X + 1.3, Math.max(Y, Y - s * .03), fl + 2.1)); dn.push(boxG(X + .1, Math.min(Y - s * .031, Y - s * .035), fl + 1.15, X + 1.2, Math.max(Y - s * .031, Y - s * .035), fl + 2)); } boxe.add(join(ds, dark, { cast: false }), join(dn, new MeshStandardMaterial({ color: '#efe7d6', roughness: .9, emissive: '#efe7d6', emissiveIntensity: .25 }), { cast: false }));
    const gl = join([boxG(0, -y + t, fl, .03, y - t, z1 - .3), boxG(23.97, -y + t, fl, 24, y - t, z1 - .3), boxG(26.94, -y + .1, fl, 26.97, y - .1, fl + 1.1), boxG(x1, -y + .1, fl, 26.95, -y + .13, fl + 1.1), boxG(x1, y - .13, fl, 26.95, y - .1, fl + 1.1)], glass, { cast: false }); gl.renderOrder = 3; boxe.add(gl); } scene.add(boxe);
  const pass = new Group(); { const d = [], r = [], fl = BX.fl; for (const s of [-1, 1]) { d.push(boxG(-11.2, s * 1.05 - .06, fl - .28, -1.5, s * 1.05 + .06, fl - .05)); r.push(tubeG([-11.2, s * 1.05, fl + 1.05], [-1.5, s * 1.05, fl + 1.05], .032, 8)); for (let i = 0; i < 9; i++) d.push(tubeG([-11.1 + i * 1.18, s * 1.05, fl - .05], [-11.1 + i * 1.18, s * 1.05, fl + 1.05], .022, 6)); for (let j = 0; j < 4; j++) r.push(tubeG([-11.2, s * 1.05, fl + .2 + j * .21], [-1.5, s * 1.05, fl + .2 + j * .21], .009, 5)); } d.push(boxG(-11.2, -1.05, fl - .06, -1.5, 1.05, fl - .02)); pass.add(join(d, dark, { recv: true }), join(r, steel)); } scene.add(pass);
  /* ---- chantier : étais, mini-grue, tracteur ---- */
  const etais = new Group(); { const l = []; for (const x of [12, 24]) for (const s of [-1, 1]) { const y = s * W, z0 = ground(x, y) - .2, z1 = ZB - .2; for (const [a, b] of [[-.45, -.45], [.45, -.45], [.45, .45], [-.45, .45]]) l.push(tubeG([x + a, y + b, z0], [x + a, y + b, z1], .05, 6)); const n = Math.round((z1 - z0) / 1.2); for (let i = 0; i < n; i++) { const p = z0 + (z1 - z0) * i / n, q = z0 + (z1 - z0) * (i + 1) / n; l.push(tubeG([x - .45, y - .45, p], [x + .45, y - .45, q], .025, 5), tubeG([x + .45, y + .45, p], [x - .45, y + .45, q], .025, 5), tubeG([x - .45, y - .45, q], [x - .45, y + .45, p], .025, 5), tubeG([x + .45, y - .45, p], [x + .45, y + .45, q], .025, 5)); } l.push(boxG(x - .6, y - .6, z1, x + .6, y + .6, z1 + .12)); } etais.add(join(l, new MeshStandardMaterial({ color: '#7f8a94', roughness: .5, metalness: .6 }))); } scene.add(etais);
  const yel = new MeshStandardMaterial({ color: '#C99A2E', roughness: .5 }), tyre = new MeshStandardMaterial({ color: '#17191b', roughness: .95 });
  const wheel = (x, y, r, w) => { const g = new CylinderGeometry(r, r, w, 22); g.rotateX(Math.PI / 2); g.rotateY(Math.PI / 2); g.translate(x, r, -y); return g; }; // roues : axe selon x, le convoi roule selon y
  const convoi = new Group(); { const b = [], k = [], o = [], d = [];
    b.push(boxG(-.42, .2, .75, .42, 2.3, 1.45), boxG(-.62, -1.35, .8, .62, .2, 1.15), boxG(-.72, -1.3, 2.62, .72, .2, 2.72)); for (const x of [-.62, .62]) for (const y of [-1.2, .1]) d.push(tubeG([x, y, 1.1], [x, y, 2.65], .04, 6)); d.push(tubeG([.3, 1.6, 1.4], [.3, 1.6, 2.3], .05, 8));
    for (const x of [-.78, .78]) { k.push(wheel(x, -.75, .82, .42), wheel(x * .92, 1.75, .5, .28)); } k.push(...[-.85, .85].flatMap(x => [wheel(x, -6.4, .42, .26), wheel(x, -7.4, .42, .26)])); d.push(boxG(-1, -9.6, .85, 1, -2.6, .98), boxG(-.06, -2.7, .7, .06, -1.3, .82)); for (const y of [-9.3, -6, -2.9]) d.push(boxG(-1, y - .06, .98, 1, y + .06, 1.1));
    [[-.6, 1.3, .2], [-.12, 1.3, .2], [.34, 1.28, .18], [-.36, 1.66, .17], [.12, 1.65, .16]].forEach(([x, z, r]) => o.push(tubeG([x, -9.5, z], [x, -2.9, z], r, 16))); convoi.add(join(b, yel, { recv: true }), join(k, tyre), join(d, dark), join(o, orange)); } scene.add(convoi);
  const grue = new Group(), fleche = new Group(), crochet = new Group(); const GX = 16, GY = -8.2, GZ = ground(16, -8.2); { const b = [], d = []; b.push(boxG(-.55, -.4, .75, .55, .4, 1.35), boxG(-.3, -.3, 1.35, .3, .3, 1.75)); for (const [a, c] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { d.push(tubeG([a * .4, c * .3, 1.1], [a * 1.6, c * 1.5, 1.25], .07, 8), tubeG([a * 1.6, c * 1.5, 1.25], [a * 2.1, c * 2, -1.2], .06, 8), boxG(a * 2.1 - .2, c * 2 - .2, -.5, a * 2.1 + .2, c * 2 + .2, -.42)); } grue.add(join(b, yel), join(d, dark)); grue.position.copy(V(GX, GY, GZ)); const bm = new Mesh(new BoxGeometry(1, .24, .24), yel); bm.geometry.translate(.5, 0, 0); bm.castShadow = true; const bm2 = new Mesh(new BoxGeometry(1, .15, .15), dark); bm2.geometry.translate(.5, 0, 0); fleche.add(bm, bm2); fleche.position.copy(V(GX, GY, GZ + 1.75)); fleche.userData = { bm, bm2 }; const cb = new Mesh(new CylinderGeometry(.018, .018, 1, 6), dark); cb.geometry.translate(0, .5, 0); crochet.add(cb); crochet.userData = { cb }; } scene.add(grue, fleche, crochet);
  /* ---- forces et cote ---- */
  const forces = new Group(), arrow = (c, up) => { const g = new Group(), m = new MeshBasicMaterial({ color: c, toneMapped: false, depthTest: false, transparent: true }), a = new Mesh(new CylinderGeometry(.22, .22, 1, 16), m), h = new Mesh(new ConeGeometry(.62, 1.3, 20), m); a.geometry.translate(0, .5, 0); g.add(a, h); g.renderOrder = 6; a.renderOrder = h.renderOrder = 6; g.userData = { a, h, up }; return g; };
  const setA = (g, L) => { const { a, h, up } = g.userData; a.scale.y = L * up; h.position.y = L * up; h.rotation.x = up > 0 ? 0 : Math.PI; };
  const fP = [-1, 1].map(s => { const g = arrow('#2F5D8A', 1); g.position.copy(V(0, s * (W + .9), -4.6)); forces.add(g); return g; }), fT = [-1, 1].map(s => { const g = arrow('#8A6200', -1); g.position.copy(V(-6 - 1.1, s * (W + .4), 7.4)); forces.add(g); return g; }), fG = arrow('#111418', -1); fG.position.copy(V(12.5, 0, 12.6)); forces.add(fG); scene.add(forces);
  const cote = new Group(); { const m = new MeshBasicMaterial({ color: '#ffffff', toneMapped: false, transparent: true }), l = [tubeG([0, -4.6, 10], [27, -4.6, 10], .035, 6), tubeG([0, -4.6, 9], [0, -4.6, 10.4], .03, 6), tubeG([27, -4.6, 4], [27, -4.6, 10.4], .03, 6), tubeG([-.25, -4.6, 9.75], [.25, -4.6, 10.25], .05, 6), tubeG([26.75, -4.6, 9.75], [27.25, -4.6, 10.25], .05, 6)]; const k = join(l, m, { cast: false }); cote.add(k); } scene.add(cote);
  /* visiteurs */
  const gens = new Group(); { const p = (x, y, z, c) => { const m = new MeshStandardMaterial({ color: c, roughness: .85 }), l = [tubeG([x - .06, y, z], [x - .05, y, z + .85], .075, 8, .095), tubeG([x + .08, y + .05, z], [x + .05, y, z + .85], .075, 8, .095), tubeG([x, y, z + .82], [x, y, z + 1.42], .15, 10, .185), ballG(x, y, z + 1.43, .165), ballG(x, y, z + 1.67, .115)]; return join(l, m); }; gens.add(p(26.4, -.8, BX.fl, '#26333f'), p(26.2, .6, BX.fl, '#7c3b29'), p(15, -1.2, BX.fl, '#3f4a55'), p(-5, .2, BX.fl, '#39463a')); } scene.add(gens);

  /* ---- étiquettes HTML ---- */
  const lab = document.createElement('div'); lab.className = 'g3-lab'; wrap.append(lab); const L = {};
  const addL = (k, p, cls = '') => { const e = document.createElement('span'); e.className = 'g3-l ' + cls; e.innerHTML = opt.t.lab[k]; lab.append(e); L[k] = { e, p: V(...p), on: 0 }; };
  addL('pivot', [0, -4.9, 1.1]); addL('tirants', [-6, -4.7, 5.4]); addL('troncon', [9, -4.3, ZB]); addL('boite', [15, -2.9, 5.6]); addL('micro', [-3, -4.6, -13]); addL('etais', [24, -4.6, -5]); addL('grue', [GX, GY, GZ + 1.4]); addL('cote', [13.5, -4.6, 10], 'cote'); addL('fp', [0, -4.9, -4.9], 'fp'); addL('ft', [-7.1, -4.4, 7.7], 'ft'); addL('fg', [12.5, 0, 12.7], 'fg');

  /* ---- états ---- */
  const VUES = { tout: [[45, -40, -2], [9.5, 0, 2.2]], pivots: [[6.5, -13.5, 2.6], [-1.4, -3.4, 2.7]], tirants: [[-17, -13.5, 7.4], [-4.6, -1.8, 5]], sous: [[5, -60, -5], [2, 0, -8.2]], salle: [[1.2, -.5, 4.75], [27, .1, 4.35]], dessous: [[33, -7, -11], [12, 0, 3]] };
  const Z = { seg: 5, ties: 1, box: 1, pass: 1, etais: 0, truck: 0, grue: 0, coupe: 0, forces: 0, gens: 1, cote: 1, massif: 1, piles: 1, piv: 1 };
  const ETAPES = [ // montage : chaque étape donne la cible des paramètres et la caméra
    { v: [[34, -40, 5], [4, 0, 0]], z: { seg: 0, ties: 0, box: 0, pass: 0, gens: 0, cote: 0, massif: 0, piles: 0, piv: 0 }, l: [] },
    { v: [[8, -60, -4], [2, 0, -8.6]], z: { seg: 0, ties: 0, box: 0, pass: 0, gens: 0, cote: 0, coupe: 1, piv: 1 }, l: ['micro'] },
    { v: [[2, -31, 11], [-9, -2, 2.4]], z: { seg: 0, ties: 0, box: 0, pass: 0, gens: 0, cote: 0, truck: 1 }, l: ['pivot'] },
    { v: [[38, -40, 1], [9.5, 0, .5]], z: { seg: 5, ties: 0, box: 0, pass: 0, gens: 0, cote: 0, etais: 1, truck: 1, grue: 1 }, l: ['etais', 'grue', 'troncon'] },
    { v: [[31, -41, 0], [7, 0, 2.4]], z: { seg: 5, ties: 1, box: 0, pass: 0, gens: 0, cote: 0, etais: 0, forces: 1 }, l: ['fp', 'ft', 'fg'] },
    { v: [[44, -39, -4], [10, 0, 2.6]], z: { box: 1, pass: 1, cote: 1 }, l: ['cote'] }];
  const cur = { ...Z }, tg_ = { ...Z }; let shown = ['cote'];
  const cp = V(...VUES.tout[0]), ct = V(...VUES.tout[1]); let goal = null, mode = 'libre', dirty = true, vis = true, needShadow = 1, inside = false;
  const ctl = new OrbitControls(cam, cv); ctl.enableDamping = !still; ctl.dampingFactor = .07; ctl.enablePan = false; ctl.enableZoom = false; ctl.minDistance = 10; ctl.maxDistance = 78; ctl.minPolarAngle = .5; ctl.maxPolarAngle = 1.86; ctl.rotateSpeed = .55; cv.style.touchAction = 'pan-y';
  ctl.addEventListener('start', () => { goal = null; idle = 0; auto = false; wrap.classList.add('touched'); }); ctl.addEventListener('change', () => dirty = true);
  let auto = !still && !opt.capture, idle = 0;
  cam.position.copy(cp); ctl.target.copy(ct); ctl.update();
  function fitView(v) { // sur un écran étroit, on recule la caméra
    const a = V(...v[0]), b = V(...v[1]), asp = wrap.clientWidth / Math.max(1, wrap.clientHeight), k = v === VUES.salle ? 1 : clamp(1.55 / asp, 1, mode === 'montage' ? 2.05 : 1.62); return [b.clone().add(a.sub(b).multiplyScalar(k)), b]; }
  function go(v, fast) { const [a, b] = fitView(v); inside = v === VUES.salle; ctl.minDistance = inside ? .5 : 10; ctl.maxDistance = mode === 'montage' ? 120 : 78; ctl.enabled = mode === 'libre' && !inside; if (fast || still) { cam.position.copy(a); ctl.target.copy(b); ctl.update(); goal = null; } else goal = { a, b, a0: cam.position.clone(), b0: ctl.target.clone(), t: 0, d: 1.5 }; dirty = true; }
  function setZ(z, labels) { Object.assign(tg_, Z, { coupe: 0 }, z); shown = labels; if (still) Object.assign(cur, tg_); dirty = true; needShadow = 1; }
  function decal() { const w = wrap.clientWidth, h = wrap.clientHeight; if (mode === 'montage' && w > 820) cam.setViewOffset(w, h, -w * .13, 0, w, h); else cam.clearViewOffset(); cam.updateProjectionMatrix(); } // carte de texte à gauche : on décale la scène
  function vue(k, fast) { mode = 'libre'; decal(); auto = false; setZ(k === 'sous' ? { coupe: 1, cote: 0 } : { cote: k === 'tout' ? 1 : 0, forces: 0 }, { tout: ['cote'], pivots: ['pivot'], tirants: ['tirants'], sous: ['micro'], salle: [], dessous: ['troncon', 'boite'] }[k]); if (fast) Object.assign(cur, tg_); go(VUES[k], fast); }
  function etape(i, fast) { mode = 'montage'; auto = false; const e = ETAPES[i]; setZ(e.z, e.l); if (fast) Object.assign(cur, tg_); decal(); go(e.v, fast); }
  function shadow() { needShadow = 1; dirty = true; }
  function apply() {
    const s = cur.seg; segs.forEach((g, i) => { const t = clamp(s - i), e = 1 - (1 - t) ** 3; g.g.visible = t > .001; g.g.position.set((1 - e) * 2.5, -(1 - e) * 7, (1 - e) * 7); g.g.rotation.x = (1 - e) * .12; });
    piv.visible = cur.piv > .02; piv.scale.setScalar(1); massif.visible = cur.massif > .01; massif.position.y = (cur.massif - 1) * 2.2; piles.visible = cur.coupe > .02; piles.scale.y = Math.max(.001, cur.piles); piles.position.y = (1 - cur.piles) * -1.5;
    ties.visible = cur.ties > .01; ties.scale.y = Math.max(.001, cur.ties); boxe.visible = cur.box > .01; boxe.position.x = (1 - cur.box) * -9; boxe.scale.x = Math.max(.02, cur.box); boxe.position.x = (1 - cur.box) * -1.5; pass.visible = cur.pass > .5; gens.visible = cur.gens > .6;
    etais.visible = cur.etais > .01; etais.position.y = (cur.etais - 1) * 14; convoi.visible = cur.truck > .01; const ty = lerp(52, 3.5, cur.truck); convoi.position.copy(V(-13.6, ty, ground(-13.6, ty))); 
    grue.visible = fleche.visible = crochet.visible = cur.grue > .02; if (grue.visible) { const k = clamp(Math.floor(s), 0, 4), g = segs[k].g, hx = AX[k] + 3 + g.position.x, hy = -W - g.position.z * 1, hz = ZT + g.position.y + .2, tip = V(hx, hy + .4, Math.max(hz + 2.2, 8)), b = fleche.position, d = tip.clone().sub(b), Ln = d.length(); fleche.quaternion.setFromUnitVectors(new Vector3(1, 0, 0), d.normalize()); fleche.userData.bm.scale.x = Ln * .6; fleche.userData.bm2.scale.x = Ln; crochet.position.set(tip.x, hz, tip.z); crochet.userData.cb.scale.y = Math.max(.1, tip.y - hz); }
    const f = cur.forces; forces.visible = f > .01; if (f > .01) { fP.forEach(g => setA(g, 4.6 * f)); fT.forEach(g => setA(g, 2.9 * f)); setA(fG, 3.2 * f); } cote.visible = cur.cote > .02; cote.children[0].material.opacity = cur.cote;
    const c = cur.coupe; coupe.visible = c > .01; coupe.userData.m.uniforms.o.value = clamp(c * 1.6); clip.constant = c > .5 ? -CUT : 999; clip.normal.set(0, 0, -1); sprU.cutZ.value = c > .5 ? -CUT - .1 : 999;
  }
  const v3 = new Vector3(); function labels() { const w = wrap.clientWidth, h = wrap.clientHeight, used = []; for (const k in L) { const o = L[k], on = shown.includes(k); if (!on) { if (o.on) { o.e.classList.remove('on'); o.on = 0; } continue; } v3.copy(o.p).project(cam); const ok = v3.z < 1 && Math.abs(v3.x) < 1 && Math.abs(v3.y) < 1; const ew = o.e.offsetWidth / 2 + 6; let x = clamp((v3.x + 1) / 2 * w, ew, w - ew), y = clamp((1 - v3.y) / 2 * h, 34, h - 8); for (const u of used) if (Math.abs(u[0] - x) < (u[2] + ew) && Math.abs(u[1] - y) < 34) y = u[1] + (y >= u[1] ? 36 : -36); used.push([x, y, ew]); o.e.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) translate(-50%,-100%)`; if (ok !== !!o.on) { o.e.classList.toggle('on', ok); o.on = ok ? 1 : 0; } } }
  function resize() { const w = wrap.clientWidth, h = wrap.clientHeight; if (!w || !h) return; renderer.setSize(w, h, false); cam.aspect = w / h; decal(); dirty = true; }
  new ResizeObserver(() => { resize(); if (opt.capture || still) frame(0, true); }).observe(wrap);
  const RATE = { seg: .95, truck: .55, box: .8, piles: .7 };
  let last = 0, raf = 0;
  function frame(t, one) {
    const dt = one ? .016 : Math.min(.12, (t - last) / 1000 || .016); last = t; let moving = false;
    for (const k in cur) { const d = tg_[k] - cur[k]; if (Math.abs(d) > 1e-3) { const r = (k === 'seg' && d > 0 ? RATE.seg : (RATE[k] || 1.4)) * dt; if (k === 'ties' && d > 0 && cur.etais < .05 && mode === 'montage') { } if (k === 'etais' && d < 0 && cur.ties < .98) { moving = true; continue; } if (k === 'forces' && d > 0 && cur.etais > .05) { moving = true; continue; } cur[k] += Math.sign(d) * Math.min(Math.abs(d), r); moving = true; } }
    if (moving) needShadow = 1;
    if (goal) { goal.t = Math.min(1, goal.t + dt / goal.d); const e = goal.t < .5 ? 4 * goal.t ** 3 : 1 - (-2 * goal.t + 2) ** 3 / 2; cam.position.lerpVectors(goal.a0, goal.a, e); ctl.target.lerpVectors(goal.b0, goal.b, e); if (goal.t >= 1) goal = null; dirty = true; }
    else if (auto && mode === 'libre') { idle += dt; const a = Math.sin(idle * .16) * .22 - ang; ang += a; const o = cam.position.clone().sub(ctl.target); o.applyAxisAngle(UP, a); cam.position.copy(ctl.target).add(o); dirty = true; }
    if (!inside) { ctl.update(); const gy = ground(cam.position.x, -cam.position.z) + 1.3; if (cam.position.y < gy && cur.coupe < .5) cam.position.y = gy; } cam.lookAt(ctl.target);
    if (inside !== wasIn) { cam.fov = inside ? 58 : 36; cam.updateProjectionMatrix(); wasIn = inside; }
    if (dirty || moving || one) { apply(); if (needShadow) { renderer.shadowMap.needsUpdate = true; needShadow = 0; } sprU.tgt.value.copy(ctl.target); sprU.clear.value = inside ? 0 : 1; renderer.render(scene, cam); labels(); dirty = false; }
    if (!one) raf = vis ? requestAnimationFrame(frame) : 0;
  }
  let ang = 0, wasIn = false;
  function play() { if (!raf && vis) { last = performance.now(); raf = requestAnimationFrame(frame); } }
  const io = new IntersectionObserver(e => { vis = e[e.length - 1].isIntersecting; if (vis) { dirty = true; play(); } }, { rootMargin: '80px' }); io.observe(wrap);
  cv.addEventListener('webglcontextlost', e => { e.preventDefault(); opt.onFail && opt.onFail(); });
  cv.addEventListener('keydown', e => { const k = { ArrowLeft: [-.14, 0], ArrowRight: [.14, 0], ArrowUp: [0, -.08], ArrowDown: [0, .08] }[e.key]; if (!k || mode !== 'libre' || inside) return; e.preventDefault(); auto = false; goal = null; const o = cam.position.clone().sub(ctl.target), r = o.length(); let th = Math.atan2(o.x, o.z) + k[0], ph = clamp(Math.acos(o.y / r) + k[1], .5, 1.86); o.set(r * Math.sin(ph) * Math.sin(th), r * Math.cos(ph), r * Math.sin(ph) * Math.cos(th)); cam.position.copy(ctl.target).add(o); dirty = true; });
  resize(); play();
  return { vue, etape, zoom(f) { if (inside) return; goal = null; auto = false; const o = cam.position.clone().sub(ctl.target); o.setLength(clamp(o.length() * f, 11, 76)); goal = { a: ctl.target.clone().add(o), b: ctl.target.clone(), a0: cam.position.clone(), b0: ctl.target.clone(), t: 0, d: still ? .01 : .5 }; dirty = true; }, move(h) { h.append(wrap); resize(); dirty = true; }, el: wrap,
    snap() { Object.assign(cur, tg_); if (goal) { cam.position.copy(goal.a); ctl.target.copy(goal.b); goal = null; } needShadow = 1; frame(performance.now(), true); }, info: () => renderer.info.render };
}
