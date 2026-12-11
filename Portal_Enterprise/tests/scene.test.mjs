import assert from 'node:assert/strict';
import {readFileSync,statSync} from 'node:fs';
const read=p=>readFileSync(new URL('../web/'+p,import.meta.url),'utf8');
const scene=read('assets/js/scene.mjs'),app=read('assets/js/app.mjs'),html=read('index.html'),css=read('assets/css/base.css');
assert(scene.includes('setDRACOLoader(draco)'));
assert(scene.includes('shipPivot.add(bee)'));
assert(scene.includes('camera.position.clone().sub(p).dot(eye)'));
assert(html.includes('type="importmap"'));
assert(css.includes('height:100dvh')&&css.includes('pointer-events:none'));
assert(css.includes('#primary-nav{position:absolute;top:100%'));
assert(app.includes('sceneCleanup?.()'));
assert(scene.includes('Math.max(mobile?690:590,(mobile?540:630)/aspect)'));
for(const [name,size] of [['star_trek_online__uss_enterprise_d.glb',13928924],['Lanzadera.glb',2531976],['Workbee_Comprimido.glb',8324700],['earth.glb',1155604]])assert.equal(statSync(new URL('../web/'+name,import.meta.url)).size,size);
const r=Math.hypot(641/2,641*33.538/46.146/2,641*10.226/46.146/2);
for(const [w,h] of [[2560,1440],[1280,720],[800,1100],[1100,800],[360,640]]){
 const aspect=w/h,mobile=w<600,halfH=Math.max(mobile?690:590,(mobile?540:630)/aspect),halfW=halfH*aspect,dist=halfH/Math.tan(35*Math.PI/360);
 const projected=(center,half)=>{const a=dist*dist-r*r;return dist*(center*dist+r*Math.sqrt(dist*dist+center*center-r*r))/a/half};
 assert(projected(halfW*(mobile?.1:.23),halfW)<1,'horizontal '+w+'x'+h);
 assert(projected(halfH*(mobile?.27:.23),halfH)<1,'vertical '+w+'x'+h);
}
console.log('Scene assets, static contract and conservative framing passed; no WebGL test');
