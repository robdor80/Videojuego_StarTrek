import assert from 'node:assert/strict';
import {readFileSync,statSync} from 'node:fs';
const read=p=>readFileSync(new URL('../web/'+p,import.meta.url),'utf8');
const scene=read('assets/js/scene.mjs'),app=read('assets/js/app.mjs'),html=read('index.html'),css=read('assets/css/base.css');
assert(scene.includes('setDRACOLoader(draco)'));
assert(scene.includes("earth:'earth.glb'"));
assert(scene.includes("earth=normalizeModel(tuneEarthMaterials(root),1)"));
// Exercise the isolated material adjustment without WebGL.
const tuneSource=scene.slice(scene.indexOf('function tuneEarthMaterials(root)'),scene.indexOf('export function mountScene'));
const tuneEarth=new Function(tuneSource+'\nreturn tuneEarthMaterials;')();
const source={color:{value:1},emissiveIntensity:1,envMapIntensity:1,clone(){
 return {color:{value:this.color.value,multiplyScalar(n){this.value*=n;}},emissiveIntensity:this.emissiveIntensity,envMapIntensity:this.envMapIntensity};
}};
const mesh1={isMesh:true,material:source},mesh2={isMesh:true,material:[source,source]};
const root={traverse(fn){fn(mesh1);fn(mesh2);}};
tuneEarth(root);
assert.notEqual(mesh1.material,source);
assert.equal(mesh1.material,mesh2.material[0]);
assert.equal(mesh1.material,mesh2.material[1]);
assert.equal(mesh1.material.color.value,0.84);
assert.equal(mesh1.material.emissiveIntensity,0.92);
assert.equal(mesh1.material.envMapIntensity,0.72);
assert.equal(source.color.value,1);
assert.equal(source.emissiveIntensity,1);
assert.equal(source.envMapIntensity,1);
tuneEarth({traverse(fn){const fresh={isMesh:true,material:source};fn(fresh);assert.equal(fresh.material.color.value,0.84);}});
assert(app.includes('Tierra: nuevo modelo de prueba; autoría y licencia pendientes de documentar.'));
assert(app.includes('./scene.mjs?v=8')&&html.includes('assets/js/app.mjs?v=8'));
assert(scene.includes('shipPivot.add(bee)'));
assert(scene.includes('const MOON_EARTH_RATIO=0.2727'));
assert(scene.includes('moon.scale.setScalar(earthRadius*MOON_EARTH_RATIO)'));
assert(scene.includes('halfW*(mobile?0.57:0.60)*projection,halfH*(mobile?0.69:0.51)*projection,distance-depth'));
assert(scene.includes("assets/textures/moon_2048.b64"));
assert(scene.includes('moonTexture?.dispose()'));
assert(app.includes('https://svs.gsfc.nasa.gov/4720/'));
const lunarMap=Buffer.from(readFileSync(new URL('../web/assets/textures/moon_2048.b64',import.meta.url),'utf8').trim(),'base64');
assert.equal(lunarMap.length,549787);
assert.equal(lunarMap.readUInt16BE(0),0xffd8);
assert(scene.includes('camera.position.clone().sub(p).dot(eye)'));
assert(html.includes('type="importmap"'));
assert(css.includes('height:100dvh')&&css.includes('pointer-events:none'));
assert(css.includes('#primary-nav{position:absolute;top:100%'));
assert(app.includes('sceneCleanup?.()'));
assert(scene.includes('Math.max(mobile?690:320,(mobile?540:600)/aspect)'));
for(const [name,size] of [['star_trek_online__uss_enterprise_d.glb',13928924],['Lanzadera.glb',2531976],['Workbee_Comprimido.glb',8324700],['earth.glb',20361636],['realistic_earth_8k.glb',1691460]])assert.equal(statSync(new URL('../web/'+name,import.meta.url)).size,size);
// Conservative yaw-independent hull bounds: horizontal disk and vertical interval.
const angle=7*Math.PI/180,r=Math.hypot(641/2,641*33.538/46.146/2),y=641*10.226/46.146/2;
assert(scene.includes('Math.sin(7*DEG)')&&scene.includes('Math.cos(7*DEG)'));
assert(scene.includes('halfW*(mobile?0.10:0.18),halfH*(mobile?0.27:0.15)'));
for(const [w,h] of [[2560,1440],[1280,720],[800,1100],[1100,800],[360,640],[1536,808],[2560,1600],[3440,1440],[600,1000]]){
 const aspect=w/h,mobile=w<600,halfH=Math.max(mobile?690:320,(mobile?540:600)/aspect),halfW=halfH*aspect,dist=halfH/Math.tan(35*Math.PI/360);
 const k=halfW/dist,l=halfH/dist,c=Math.cos(angle),sn=Math.sin(angle);
 const x=halfW*(mobile?.1:.18)+r*Math.hypot(1,k*c)+y*k*sn;
 const top=halfH*(mobile?.27:.15)+r*Math.abs(sn+l*c)+y*Math.abs(c-l*sn);
 const bottom=-halfH*(mobile?.27:.15)+r*Math.abs(-sn+l*c)+y*Math.abs(-c-l*sn);
 assert(x<halfW,'horizontal '+w+'x'+h);
 assert(top<halfH&&bottom<halfH,'vertical '+w+'x'+h);
}
console.log('Scene assets, static contract and conservative framing passed; no WebGL test');
