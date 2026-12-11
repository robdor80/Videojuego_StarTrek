// Decorative scene. Nearby craft are scaled in metres; Earth is a scenic backdrop.
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {DRACOLoader} from 'three/addons/loaders/DRACOLoader.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';

const FILES={ship:'star_trek_online__uss_enterprise_d.glb',earth:'earth.glb',shuttle:'Lanzadera.glb',bee:'Workbee_Comprimido.glb'};
const LENGTH={ship:641,shuttle:23.1,bee:8.5}; // Workbee length provisional.
const DEG=Math.PI/180;
const EARTH_ROTATION_DEG_PER_SEC=0.11;
const MOON_EARTH_RATIO=0.2727; // Mean diameter ratio; separation is scenic, not astronomical.
const eye=new THREE.Vector3(0,-Math.sin(7*DEG),Math.cos(7*DEG));
const up=new THREE.Vector3(0,Math.cos(7*DEG),Math.sin(7*DEG));
const right=new THREE.Vector3(1,0,0);
const screen=(x,y,z=0)=>right.clone().multiplyScalar(x).addScaledVector(up,y).addScaledVector(eye,z);
const clamp=t=>Math.max(0,Math.min(1,t));
const ease=t=>t*t*(3-2*t);
const forward=new THREE.Vector3(0,0,1);
const blend=(a,b,t)=>a.clone().lerp(b,t);
const assets=new Map();
const loader=new GLTFLoader();
const draco=new DRACOLoader().setDecoderPath('https://cdn.jsdelivr.net/npm/three@0.180.0/examples/jsm/libs/draco/gltf/');
draco.setDecoderConfig({type:'wasm'});draco.setWorkerLimit(2);
loader.setDRACOLoader(draco);
function load(key){
 if(!assets.has(key)){
  assets.set(key,loader.loadAsync(new URL(FILES[key],document.baseURI).href).then(g=>g.scene).catch(e=>{assets.delete(key);throw e;}));
 }
 // Clones share immutable geometry/materials. Cache is retained across route changes.
 return assets.get(key).then(root=>root.clone(true));
}
function normalizeModel(model,length){
 const bounds=new THREE.Box3().setFromObject(model),size=bounds.getSize(new THREE.Vector3()),center=bounds.getCenter(new THREE.Vector3());
 const extent=Math.max(size.x,size.y,size.z);
 if(!Number.isFinite(extent)||extent<=0)throw Error('Modelo sin dimensiones válidas');
 const factor=length/extent;
 const group=new THREE.Group(), offset=new THREE.Group();
 offset.position.copy(center).negate();offset.add(model);group.add(offset);group.scale.setScalar(factor);
 return {group,center,factor};
}
function anchor(model,xyz){return new THREE.Vector3(...xyz).sub(model.center).multiplyScalar(model.factor);}
function face(obj,direction){if(direction.lengthSq()>1e-10)obj.quaternion.setFromUnitVectors(forward,direction.clone().normalize());}
function nearFront(yaw){return Math.cos(yaw)>Math.cos(32*DEG);}
function tuneEarthMaterials(root){
 // Clone only the Earth's materials: cached GLTF materials must remain unchanged.
 const tuned=new Map();
 function tune(source){
  if(!source)return source;
  if(!tuned.has(source)){
   const mat=source.clone();
   if(mat.color)mat.color.multiplyScalar(0.84);
   if('emissiveIntensity' in mat)mat.emissiveIntensity*=0.92;
   if('envMapIntensity' in mat)mat.envMapIntensity*=0.72;
   tuned.set(source,mat);
  }
  return tuned.get(source);
 }
 root.traverse(obj=>{
  if(obj.isMesh)obj.material=Array.isArray(obj.material)?obj.material.map(tune):tune(obj.material);
 });
 return root;
}
function makeMoonMaterial(texture){
 // View-space illumination of the Moon alone, independent of the ship lighting.
 const material=new THREE.MeshBasicMaterial({map:texture,color:0xbcbcbc});
 material.onBeforeCompile=shader=>{
  shader.vertexShader=shader.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vLunarNormal;').replace('#include <begin_vertex>','#include <begin_vertex>\nvLunarNormal=normalize(normalMatrix*normal);');
  shader.fragmentShader=shader.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vLunarNormal;').replace('#include <map_fragment>','#include <map_fragment>\nfloat lunarLight=dot(normalize(vLunarNormal),normalize(vec3(-0.65,0.55,0.65)));\ndiffuseColor.rgb*=0.20+0.78*smoothstep(-0.15,0.85,lunarLight);');
 };
 material.customProgramCacheKey=()=> 'lunar-directional-shade-v1';
 return material;
}
export function mountScene(host){
 let disposed=false,frame=0,last=0,renderedAt=0,elapsed=0,renderer,pmrem,environment,room,observer;
 const message=host.querySelector('.space-message');
 const reduce=matchMedia('(prefers-reduced-motion: reduce)');
 const scene=new THREE.Scene(),camera=new THREE.PerspectiveCamera(35,1,1,150000);
 camera.up.copy(up);
 const shipPivot=new THREE.Group();scene.add(shipPivot);
 let ship,earth,moon,moonTexture,shuttle,bee,earthPivot,earthRadius=0,earthPosition=new THREE.Vector3(),shuttleStart=null,beeStart=null;
 let yaw=-20*DEG,shuttleNext=7,beeNext=25;
 const shuttleDuration=37,beeDuration=95;
 const fail=(e)=>{if(!disposed){message.hidden=false;message.textContent='No se ha podido cargar la escena 3D.';console.error(e);}};
 try{
  renderer=new THREE.WebGLRenderer({alpha:true,antialias:true,powerPreference:'high-performance'});
  renderer.setClearColor(0x000000,0);renderer.outputColorSpace=THREE.SRGBColorSpace;
  renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.1;
  renderer.domElement.setAttribute('aria-hidden','true');
  renderer.domElement.className='space-canvas';host.prepend(renderer.domElement);
  pmrem=new THREE.PMREMGenerator(renderer);room=new RoomEnvironment();environment=pmrem.fromScene(room,0.04);
  scene.environment=environment.texture;scene.environmentIntensity=0.85;
  scene.add(new THREE.HemisphereLight(0xb9d7ff,0x293447,1.25));
  const sun=new THREE.DirectionalLight(0xfff2de,2.1);sun.position.set(-1200,1600,2000);scene.add(sun);
  const fill=new THREE.DirectionalLight(0xa5ccff,0.6);fill.position.set(1000,-600,-1000);scene.add(fill);
 }catch(e){fail(e);return ()=>{renderer?.dispose();};}
 function layout(){
  if(disposed)return;
  const w=Math.max(1,host.clientWidth),h=Math.max(1,host.clientHeight),aspect=w/h,mobile=w<600;
  renderer.setPixelRatio(Math.min(devicePixelRatio||1,mobile?1.5:2));
  renderer.setSize(w,h,false);camera.aspect=aspect;
  // Ensure the entire rotating hull stays visible, even in portrait.
  const halfH=Math.max(mobile?690:320,(mobile?540:600)/aspect);
  const distance=halfH/Math.tan(camera.fov*DEG/2);
  const halfW=halfH*aspect;
  camera.position.copy(eye).multiplyScalar(distance);camera.lookAt(0,0,0);camera.updateProjectionMatrix();
  shipPivot.position.copy(screen(halfW*(mobile?0.10:0.18),halfH*(mobile?0.27:0.15)));
  // Decorative distant Earth: apparent diameter is controlled separately from near craft.
  const depth=distance*5.8,projection=depth/distance;
  earthRadius=Math.min(halfW*(mobile?0.86:0.78),halfH*(mobile?0.78:1.04))*projection;
  earthPosition.copy(screen(-halfW*0.83*projection,-halfH*(mobile?1.00:0.99)*projection,distance-depth));
  if(earthPivot){earthPivot.position.copy(earthPosition);earthPivot.scale.setScalar(earthRadius*2);}
  if(moon){
   // Same depth as Earth, so the apparent diameter follows the real ratio.
   moon.position.copy(screen(-halfW*(mobile?0.57:0.60)*projection,halfH*(mobile?0.69:0.51)*projection,distance-depth));
   moon.scale.setScalar(earthRadius*MOON_EARTH_RATIO);
  }
 }
 observer=new ResizeObserver(layout);observer.observe(host);layout();
 const promises=[
  load('ship').then(root=>{if(disposed)return;ship=normalizeModel(root,LENGTH.ship);shipPivot.add(ship.group);shipPivot.rotation.y=yaw;}),
  load('earth').then(root=>{if(disposed)return;earth=normalizeModel(tuneEarthMaterials(root),1);earthPivot=new THREE.Group();earthPivot.add(earth.group);scene.add(earthPivot);layout();}).catch(e=>console.warn('Tierra:',e))
 ];
 // Small, locally hosted NASA LROC color map; no GLB or external runtime request needed.
 fetch(new URL('assets/textures/moon_2048.b64',document.baseURI)).then(r=>{if(!r.ok)throw Error('Textura lunar no disponible');return r.text();}).then(data=>new THREE.TextureLoader().loadAsync('data:image/jpeg;base64,'+data.trim())).then(texture=>{
  if(disposed){texture.dispose();return;}
  moonTexture=texture;texture.colorSpace=THREE.SRGBColorSpace;
  moon=new THREE.Mesh(new THREE.SphereGeometry(1,48,32),makeMoonMaterial(texture));
  moon.rotation.y=-Math.PI/2;scene.add(moon);layout();
 }).catch(e=>console.warn('Luna:',e));
 // Start the large auxiliary download after the flagship has loaded.
 promises[0].then(()=>{if(disposed)return;load('shuttle').then(root=>{if(disposed)return;shuttle=normalizeModel(root,LENGTH.shuttle).group;shuttle.visible=false;scene.add(shuttle);}).catch(e=>console.warn('Lanzadera:',e));load('bee').then(root=>{if(disposed)return;bee=normalizeModel(root,LENGTH.bee).group;bee.visible=false;shipPivot.add(bee);}).catch(e=>console.warn('Workbee:',e));}).catch(fail);
 function local(x,y,z){return anchor(ship,[x,y,z]);}
 function world(p){return shipPivot.localToWorld(p.clone());}
 function startShuttle(){
  // Mesh_90 bounds identify the aft saucer hatch region. Final anchor needs visual QA.
  const start=world(local(0,1.15,-7.9)),exit=world(local(0,2.6,-17.5));
  shuttleStart={time:elapsed,start,exit,heading:exit.clone().sub(start)};
  shuttle.position.copy(start);face(shuttle,shuttleStart.heading);shuttle.visible=true;
 }
 function updateShuttle(){
  if(!shuttleStart||!shuttle)return;
  const t=(elapsed-shuttleStart.time)/shuttleDuration;
  if(t>=1){shuttle.visible=false;shuttleStart=null;shuttleNext=elapsed+85;return;}
  const a=shuttleStart;
  // Move physically into the distance; the perspective camera makes the craft smaller.
  const target=earthPosition.clone().addScaledVector(eye,-earthRadius*.1);
  const first=0.17;
  let p,next;
  if(t<first){p=blend(a.start,a.exit,ease(clamp(t/first)));next=blend(a.start,a.exit,ease(clamp((t+.002)/first)));}
  else{
   const q=clamp((t-first)/(1-first)),path=new THREE.CubicBezierCurve3(a.exit,a.exit.clone().addScaledVector(a.heading,1.8),blend(a.exit,target,.58).addScaledVector(up,earthRadius*.10),target);
   p=path.getPoint(ease(q));next=path.getPoint(ease(clamp(q+.003)));
  }
  shuttle.position.copy(p);face(shuttle,next.sub(p));
  // Hide only once it is at the distant destination or sub-pixel in projection.
  const depth=camera.position.clone().sub(p).dot(eye);
  const apparent=LENGTH.shuttle*host.clientHeight/(2*Math.max(depth,1)*Math.tan(camera.fov*DEG/2));
  shuttle.visible=t<.98&&apparent>.55;
 }
 function updateBee(){
  if(beeStart===null||!bee||!ship)return;
  const t=(elapsed-beeStart)/beeDuration;
  if(t>=1){bee.visible=false;beeStart=null;beeNext=elapsed+105;return;}
  const hatch=local(0,1.15,-7.9),out=local(0,3.8,-16.2),rim=local(18.5,-1.7,-2.0);
  let p,next;
  const point=q=>{
   if(q<.12)return blend(hatch,out,ease(q/.12));
   if(q<.27){const k=ease((q-.12)/.15);return new THREE.QuadraticBezierCurve3(out,local(19.2,3.8,-15),rim).getPoint(k);}
   if(q<.77){const a=(q-.27)/.50*Math.PI*2;return local(18.5+0.65*Math.sin(a),-1.7+0.7*Math.sin(a*2),-2+2.6*Math.sin(a));}
   if(q<.9){const k=ease((q-.77)/.13);return new THREE.QuadraticBezierCurve3(rim,local(19.2,3.8,-15),out).getPoint(k);}
   return blend(out,hatch,ease(clamp((q-.9)/.10)));
  };
  p=point(t);next=point(clamp(t+.001));bee.position.copy(p);face(bee,next.sub(p));bee.visible=true;
 }
 function tick(now){
  if(disposed)return;
  const dt=last?Math.min((now-last)/1000,.1):0;last=now;
  if(!document.hidden&&!reduce.matches){
   elapsed+=dt;yaw=(yaw+dt*1.35*DEG)%(2*Math.PI);
   shipPivot.rotation.y=yaw;if(earth)earth.group.rotation.y=elapsed*EARTH_ROTATION_DEG_PER_SEC*DEG;
   shipPivot.updateMatrixWorld(true);
   const front=nearFront(yaw);
   if(front&&ship&&shuttle&&earth&&!shuttleStart&&elapsed>=shuttleNext)startShuttle();
   if(front&&ship&&bee&&beeStart===null&&elapsed>=beeNext){beeStart=elapsed;bee.visible=true;}
   updateShuttle();updateBee();
  }
  if(now-renderedAt>=1000/30){renderer.render(scene,camera);renderedAt=now;}frame=requestAnimationFrame(tick);
 }
 frame=requestAnimationFrame(tick);
 return ()=>{
  disposed=true;cancelAnimationFrame(frame);observer?.disconnect();
  moon?.geometry.dispose();moon?.material.dispose();moonTexture?.dispose();
  environment?.dispose();pmrem?.dispose();room?.dispose();renderer?.dispose();renderer?.domElement.remove();
 };
}
