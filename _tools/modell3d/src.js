import {Scene,PerspectiveCamera,WebGLRenderer,Group,Mesh,BoxGeometry,CylinderGeometry,TorusGeometry,MeshStandardMaterial,MeshBasicMaterial,HemisphereLight,DirectionalLight,LineSegments,LineBasicMaterial,EdgesGeometry,BufferGeometry,Float32BufferAttribute,Points,PointsMaterial,CanvasTexture,RepeatWrapping,Sprite,SpriteMaterial,Color,Vector3,DoubleSide,SRGBColorSpace} from 'three';
const root=document.getElementById('m3d');
if(root)try{start()}catch(e){root.classList.add('m3-off')}
function start(){
const box=root.querySelector('.m3-c'),R=new WebGLRenderer({antialias:true,alpha:true});R.setPixelRatio(Math.min(2,devicePixelRatio||1));box.appendChild(R.domElement);
R.domElement.setAttribute('role','img');R.domElement.setAttribute('aria-label',box.dataset.label);R.domElement.tabIndex=0;
const S=new Scene(),cam=new PerspectiveCamera(32,1.6,.1,80);
S.add(new HemisphereLight(0xffffff,0x31463f,2.1));const d1=new DirectionalLight(0xffffff,2.4);d1.position.set(6,9,7);S.add(d1);const d2=new DirectionalLight(0xbfe6d8,.8);d2.position.set(-7,4,-6);S.add(d2);
const M=(c,o={})=>new MeshStandardMaterial({color:c,metalness:.25,roughness:.55,...o});
const dots=()=>{const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');g.fillStyle='#e6b48f';g.fillRect(0,0,64,64);g.fillStyle='#7a4a2c';for(let i=0;i<4;i++)for(let j=0;j<4;j++){g.beginPath();g.arc(8+i*16,8+j*16,2.6,0,7);g.fill()}const t=new CanvasTexture(c);t.wrapS=t.wrapT=RepeatWrapping;t.colorSpace=SRGBColorSpace;return t};
const mat={alu:M(0xd3d8da),dach:M(0xc3cacc),prof:M(0x8d979b,{metalness:.5}),fund:M(0x8b918c,{metalness:0,roughness:1}),body:M(0xe9ebe6,{metalness:.05}),coil:M(0x2c3a3f),fan:M(0x20292b),roehre:M(0x7fd1b2,{side:DoubleSide}),roehre2:M(0xff9a66,{side:DoubleSide}),tr:M(0xa99bff,{transparent:true,opacity:.75})};
const G={};['fund','geraet','rahmen','wand','dach','innen','zuluft','abluft','trennung'].forEach(k=>{G[k]=new Group();S.add(G[k])});
const parts=[],edge=new LineBasicMaterial({color:0x44524d,transparent:true,opacity:.7});
function add(k,geo,m,x,y,z,ex=[0,0,0],e=true){const o=new Mesh(geo,m);o.position.set(x,y,z);if(e)o.add(new LineSegments(new EdgesGeometry(geo,30),edge));o.userData={p:o.position.clone(),ex:new Vector3(...ex)};G[k].add(o);parts.push(o);return o}
const B=(k,w,h,d,m,x,y,z,ex,e)=>add(k,new BoxGeometry(w,h,d),m,x,y,z,ex,e);
const X=[-3,-1.5,0,1.5,3],t=.06,H=3.2,Y=2.2;
B('fund',6.6,.2,3.6,mat.fund,0,-.1,0,[0,-.5,0]);
// Rahmen
for(const x of X)for(const z of[-1.5,1.5])B('rahmen',t,H,t,mat.prof,x,H/2,z,undefined,false);
for(const x of[-3,3])B('rahmen',t,H,t,mat.prof,x,H/2,0,undefined,false);
for(const y of[t/2,Y,H-t/2]){for(const z of[-1.5,1.5])B('rahmen',6,t,t,mat.prof,0,y,z,undefined,false);for(const x of[-3,3])B('rahmen',t,t,3,mat.prof,x,y,0,undefined,false)}
for(const x of[-1.5,0,1.5])B('rahmen',t,t,3,mat.prof,x,H-t/2,0,undefined,false);
for(const z of[-.68,.68])B('rahmen',6,t,t,mat.prof,0,H-t/2,z,undefined,false);
// Innenverkleidung
const lin=(w,h)=>{const T=dots();T.repeat.set(w*2.2,h*2.2);return M(0xffffff,{map:T,metalness:.1})};
const fw=1.5-t,lo=[.06,Y-.03],up=[Y+.03,H-.06];
for(const s of[-1,1]){for(let i=0;i<4;i++){const x=-2.25+i*1.5,mid=i===1||i===2;
  for(const [a,b,u] of[[...lo,0],[...up,1]]){const h=b-a,y=(a+b)/2;
   if(mid&&!u){for(let j=0;j<11;j++){const l=B('wand',fw,.13,.02,mat.alu,x,a+.12+j*(h-.2)/10.4,s*1.5,[0,0,s*1.5],false);l.rotation.x=s*.6}}
   else{B('wand',fw,h,.03,mat.alu,x,y,s*1.51,[0,0,s*1.5]);B('innen',fw-.06,h-.06,.015,lin(fw,h),x,y,s*1.44,[0,0,s*.8],false)}}}
 for(const z of[-.75,.75])for(const [a,b] of[lo,up]){const h=b-a,y=(a+b)/2;B('wand',.03,h,fw,mat.alu,s*3.01,y,z,[s*1.6,0,0]);B('innen',.015,h-.06,fw-.06,lin(fw,h),s*2.94,y,z,[s*.9,0,0],false)}
 for(let i=0;i<4;i++){const x=-2.25+i*1.5;B('dach',fw,.03,.76,mat.dach,x,H+.01,s*1.09,[0,1.5,s*.5]);B('innen',fw-.06,.015,.7,lin(fw,.76),x,H-.08,s*1.09,[0,1.0,s*.4],false)}
 // Zuluft: Roehren stehend, zweireihig versetzt
 const tg=new CylinderGeometry(.1,.1,2,20,1,true);
 for(let i=0;i<10;i++)add('zuluft',tg,mat.roehre,-1.35+i*.3,1.12,s*1.27,[0,0,s*1.05],false);
 for(let i=0;i<9;i++)add('zuluft',tg,mat.roehre,-1.2+i*.3,1.12,s*1.03,[0,0,s*.85],false);
 B('trennung',5.9,.03,.76,mat.tr,0,Y,s*1.1,[0,.35,0])}
for(const s of[-1,1])B('trennung',.74,.03,1.44,mat.tr,s*2.58,Y,0,[0,.35,0]);
// Abluft: Roehren liegend, zweireihig versetzt, Gitter
const ta=new CylinderGeometry(.1,.1,5.8,20,1,true);
for(const [y,n,o] of[[2.72,5,0],[2.96,4,.14]])for(let i=0;i<n;i++){const r=add('abluft',ta,mat.roehre2,0,y,-.56+o+i*.28,[0,1.0,0],false);r.rotation.z=Math.PI/2}
for(let i=0;i<40;i++)B('dach',.02,.03,1.3,mat.prof,-2.92+i*.15,H+.01,0,[0,1.5,0],false);
// Geraet
B('geraet',4.4,1.95,1.4,mat.body,0,1.12,0);
for(const s of[-1,1])for(let i=0;i<3;i++)B('geraet',1.3,1.45,.02,mat.coil,-1.4+i*1.4,1.15,s*.71,undefined,false);
for(const x of[-1.7,1.7])B('geraet',.25,.14,1.3,mat.fan,x,.07,0,undefined,false);
const fans=[];for(const x of[-1.4,0,1.4]){const g=new Group();g.position.set(x,2.14,0);const ring=new Mesh(new TorusGeometry(.52,.045,10,40),mat.fan);ring.rotation.x=Math.PI/2;g.add(ring);const r=new Group();for(let i=0;i<5;i++){const b=new Mesh(new BoxGeometry(.46,.02,.17),mat.fan);const h=new Group();b.position.x=.26;b.rotation.x=.45;h.rotation.y=i*Math.PI*2/5;h.add(b);r.add(h)}r.add(new Mesh(new CylinderGeometry(.1,.1,.08,16),mat.fan));g.add(r);fans.push(r);G.geraet.add(g)}
// Luft
const N=260,pa=new Float32Array(N*3),pc=new Float32Array(N*3),seed=[...Array(N)].map((_,i)=>({f:(i*.6180339)%1,s:i%2?1:-1,x:-1.35+2.7*((i*.754877)%1),y:.35+1.5*((i*.56984)%1),a:((i*.31831)%1)*6.283,q:.1+.36*((i*.2718)%1)}));
const lg=new BufferGeometry();lg.setAttribute('position',new Float32BufferAttribute(pa,3));lg.setAttribute('color',new Float32BufferAttribute(pc,3));
const luft=new Points(lg,new PointsMaterial({size:.12,vertexColors:true,depthTest:true,transparent:true,opacity:.95}));S.add(luft);G.luft=luft;
const c0=new Color(0x6ec1f0),c1=new Color(0xff9a66),cc=new Color(),mx=(a,b,k)=>a+(b-a)*k;
function air(T){const p=lg.attributes.position.array,c=lg.attributes.color.array;seed.forEach((o,i)=>{const f=(o.f+T*.16)%1,fx=Math.max(-1.4,Math.min(1.4,Math.round(o.x/1.4)*1.4));let x,y,z,k;
 if(f<.5){k=f/.5;x=o.x;y=o.y;z=o.s*mx(3.2,.3,k);cc.copy(c0)}else if(f<.68){k=(f-.5)/.18;x=mx(o.x,fx+Math.cos(o.a)*o.q,k);y=mx(o.y,2.2,k);z=mx(o.s*.3,Math.sin(o.a)*o.q,k);cc.copy(c0).lerp(c1,k)}else{k=(f-.68)/.32;x=fx+Math.cos(o.a+k)*o.q*(1+k*.4);y=mx(2.2,4.9,k);z=Math.sin(o.a+k)*o.q*(1+k*.4);cc.copy(c1)}
 p[i*3]=x;p[i*3+1]=y;p[i*3+2]=z;c[i*3]=cc.r;c[i*3+1]=cc.g;c[i*3+2]=cc.b});lg.attributes.position.needsUpdate=lg.attributes.color.needsUpdate=true}
// Masse
const mg=G.masse=new Group();S.add(mg);const mz=[...root.querySelectorAll('.mz')].map(e=>e.textContent.trim());
const lm=new LineBasicMaterial({color:0xffffff});const L=(...p)=>{const g=new BufferGeometry();g.setAttribute('position',new Float32BufferAttribute(p,3));mg.add(new LineSegments(g,lm))};
L(-3,0,2.1,3,0,2.1,-3,0,1.6,-3,0,2.25,3,0,1.6,3,0,2.25);L(3.6,0,-1.5,3.6,0,1.5,3.1,0,-1.5,3.75,0,-1.5,3.1,0,1.5,3.75,0,1.5);L(-3.5,0,1.5,-3.5,3.2,1.5,-3.1,0,1.5,-3.65,0,1.5,-3.1,3.2,1.5,-3.65,3.2,1.5);
const lab=(s,x,y,z)=>{const c=document.createElement('canvas');c.width=512;c.height=112;const g=c.getContext('2d');g.font='700 60px Inter,Arial,sans-serif';const w=Math.min(500,g.measureText(s).width+44);g.fillStyle='#0E1A17';g.fillRect(256-w/2,8,w,96);g.strokeStyle='#7FD1B2';g.lineWidth=5;g.strokeRect(256-w/2,8,w,96);g.fillStyle='#F3F4EF';g.textAlign='center';g.textBaseline='middle';g.fillText(s,256,58);const tx=new CanvasTexture(c);tx.colorSpace=SRGBColorSpace;const p=new Sprite(new SpriteMaterial({map:tx,depthTest:false}));p.scale.set(2.1,.46,1);p.position.set(x,y,z);p.renderOrder=9;mg.add(p)};
const labs=()=>{lab(mz[0],0,.0,2.35);lab(mz[1],3.95,0,0);lab(mz[2],-3.7,1.6,1.7)};(document.fonts&&document.fonts.load?document.fonts.load('700 60px Inter'):Promise.resolve()).then(labs,labs).then(()=>kick());
// Kamera
let th=.72,ph=1.17,ra=12,tT=null;const mid=new Vector3(0,1.35,0),red=matchMedia('(prefers-reduced-motion: reduce)').matches;
const V={iso:[.72,1.17,12],vorn:[0,1.45,10.6],seite:[Math.PI/2,1.45,10.2],oben:[0,.06,10.6]};
let ez=0,ezT=0,dirty=true,vis=false,last=0,clock=0,raf=0;
function size(){const w=box.clientWidth,h=box.clientHeight;if(!w)return;R.setSize(w,h,false);cam.aspect=w/h;cam.fov=w/h<1.15?46:32;cam.updateProjectionMatrix();dirty=true;kick()}
function frame(now){raf=0;if(!vis)return;const dt=Math.min(.05,(now-last)/1000||0);last=now;let go=false;
 if(tT){const k=red?1:1-Math.exp(-dt*7);th+=(tT[0]-th)*k;ph+=(tT[1]-ph)*k;ra+=(tT[2]-ra)*k;if(Math.abs(tT[0]-th)+Math.abs(tT[1]-ph)+Math.abs(tT[2]-ra)<.004)tT=null;dirty=true;go=true}
 if(Math.abs(ezT-ez)>.002){ez+=(ezT-ez)*(red?1:1-Math.exp(-dt*9));for(const o of parts)o.position.copy(o.userData.p).addScaledVector(o.userData.ex,ez);dirty=true;go=true}
 if(luft.visible&&!red){clock+=dt;air(clock);fans.forEach(f=>f.rotation.y-=dt*7);dirty=true;go=true}
 mg.visible=on.masse&&ez<.04;
 if(dirty){const r=ra*(1+ez*.45);cam.position.set(mid.x+r*Math.sin(ph)*Math.sin(th),mid.y+r*Math.cos(ph),mid.z+r*Math.sin(ph)*Math.cos(th));cam.lookAt(mid);R.render(S,cam);dirty=false}
 if(go)kick()}
function kick(){if(!raf&&vis)raf=requestAnimationFrame(frame)}
const on={};root.querySelectorAll('input[data-g]').forEach(i=>{const f=()=>{on[i.dataset.g]=i.checked;if(i.dataset.g!=='masse')G[i.dataset.g].visible=i.checked;dirty=true;kick()};i.addEventListener('change',f);f()});
const op=root.querySelector('[data-s=deck]'),fo=()=>{const v=op.value/100;for(const m of[mat.alu,mat.dach]){m.transparent=v<1;m.opacity=v;m.depthWrite=v>.6;m.needsUpdate=true}dirty=true;kick()};op.addEventListener('input',fo);fo();
const zr=root.querySelector('[data-s=zer]');zr.addEventListener('input',()=>{ezT=zr.value/100;kick()});
root.querySelectorAll('[data-v]').forEach(b=>b.addEventListener('click',()=>{const v=b.dataset.v;tT=[...V[v]];th=((th+Math.PI)%(2*Math.PI)+2*Math.PI)%(2*Math.PI)-Math.PI;kick()}));
const zoom=k=>{tT=null;ra=Math.max(6,Math.min(20,ra*k));dirty=true;kick()};root.querySelectorAll('[data-z]').forEach(b=>b.addEventListener('click',()=>zoom(+b.dataset.z)));
const E=R.domElement;let P=null;E.addEventListener('pointerdown',e=>{P=[e.clientX,e.clientY];tT=null;E.setPointerCapture(e.pointerId)});
E.addEventListener('pointermove',e=>{if(!P)return;th-=(e.clientX-P[0])*.008;if(e.pointerType==='mouse')ph=Math.max(.05,Math.min(1.54,ph-(e.clientY-P[1])*.006));P=[e.clientX,e.clientY];dirty=true;kick()});
for(const n of['pointerup','pointercancel'])E.addEventListener(n,()=>P=null);
E.addEventListener('wheel',e=>{if(e.ctrlKey){e.preventDefault();zoom(e.deltaY>0?1.08:.92)}},{passive:false});
E.addEventListener('keydown',e=>{const k={ArrowLeft:[-.12,0],ArrowRight:[.12,0],ArrowUp:[0,-.08],ArrowDown:[0,.08]}[e.key];if(!k)return;e.preventDefault();tT=null;th+=k[0];ph=Math.max(.05,Math.min(1.54,ph+k[1]));dirty=true;kick()});
air(0);new ResizeObserver(size).observe(box);new IntersectionObserver(q=>{vis=q[0].isIntersecting;last=performance.now();dirty=true;kick()}).observe(box);size();root.classList.add('m3-on')}
