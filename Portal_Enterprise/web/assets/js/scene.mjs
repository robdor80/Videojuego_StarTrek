// Decorative scene. Nearby craft are scaled in metres; Earth is a scenic backdrop.
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {DRACOLoader} from 'three/addons/loaders/DRACOLoader.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';

const FILES={ship:'star_trek_online__uss_enterprise_d.glb',earth:'earth.glb',shuttle:'Lanzadera.glb',bee:'Workbee_Comprimido.glb',defiant:'star_trek_defiant_class.glb'};
const LENGTH={ship:641,shuttle:23.1,bee:8.5,defiant:100}; // Workbee length provisional.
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
const SHUTTLE_LAUNCH_SECONDS=5,SHUTTLE_FLIGHT_SECONDS=40;
function shuttleRouteKnots(exit,close,target,mobile){
 // Normalized screen X/Y and depth relative to the flagship camera distance.
 return [
  exit,
  [mobile?0.26:0.29,0.10,Math.max(1.30,close*2)],
  [mobile?0.34:0.32,-0.02,Math.max(0.60,close*1.6)],
  [mobile?0.23:0.24,-0.18,close*1.10],
  [0.02,-0.21,close],
  [-0.23,-0.25,Math.max(0.95,close*2.7)],
  [(target[0]-0.23)/2,(target[1]-0.25)/2,2.4],
  target
 ];
}
function shuttleRouteDepth(knots,q){
 // Monotonic depth per leg avoids spline overshoot toward or behind the camera.
 const at=Math.max(0,Math.min(1,q))*(knots.length-1);
 const i=Math.min(knots.length-2,Math.floor(at)),t=at-i,k=t*t*(3-2*t);
 return knots[i][2]+(knots[i+1][2]-knots[i][2])*k;
}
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
// Rear navigation lamps: actual mat_10 emissive atlas and mesh-local bounds
// inspected from the original GLB. The red/green strips occupy U .285-.302,
// V .181-.198; the large engine/deflector regions and white lights are excluded.
const NAV_LIGHTS=[
 {mesh:'mesh_59_mat_10_0',color:0x36ff50,anchor:[3.6313,4.647,-0.2193]},
 {mesh:'mesh_63_mat_10_0',color:0xff3024,anchor:[-3.6311,4.647,-0.2194]}
];
const NAV_PERIOD=3;
function navigationPulse(seconds){
 return 0.5-0.5*Math.cos(2*Math.PI*seconds/NAV_PERIOD);
}
function makeNavigationMaterial(source,pulse){
 const material=source.clone();
 material.onBeforeCompile=shader=>{
  shader.uniforms.navPulse=pulse;
  shader.fragmentShader=shader.fragmentShader
   .replace('#include <common>','#include <common>\nuniform float navPulse;')
   .replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
#ifdef USE_EMISSIVEMAP
 vec2 navUV=fract(vEmissiveMapUv);
 float navRegion=step(0.285,navUV.x)*step(navUV.x,0.302)*step(0.181,navUV.y)*step(navUV.y,0.198);
 vec3 navRGB=totalEmissiveRadiance;
 float navChroma=max(navRGB.r-max(navRGB.g,navRGB.b),navRGB.g-max(navRGB.r,navRGB.b));
 float navMask=navRegion*smoothstep(0.02,0.12,navChroma);
 totalEmissiveRadiance*=mix(1.0,mix(0.20,3.0,navPulse),navMask);
#endif`);
 };
 material.customProgramCacheKey=()=> 'rear-navigation-lamps-v1';
 return material;
}
function makeNavigationHaloTexture(){
 const size=32,data=new Uint8Array(size*size*4);
 for(let y=0;y<size;y++)for(let x=0;x<size;x++){
  const r=Math.hypot((x+0.5-size/2)/(size/2),(y+0.5-size/2)/(size/2));
  const i=4*(y*size+x);
  data[i]=data[i+1]=data[i+2]=255;data[i+3]=Math.round(255*Math.max(0,1-r)**3);
 }
 const texture=new THREE.DataTexture(data,size,size);
 texture.magFilter=THREE.LinearFilter;texture.minFilter=THREE.LinearFilter;texture.needsUpdate=true;
 return texture;
}
function attachNavigationLights(root,pivot){
 const pulse={value:0},materials=[],halos=[];
 let texture;
 root.updateWorldMatrix(true,true);
 for(const lamp of NAV_LIGHTS){
  const mesh=root.getObjectByName(lamp.mesh);
  if(!mesh?.isMesh||Array.isArray(mesh.material)||mesh.material.name!=='mat_10'||!mesh.material.emissiveMap)continue;
  const material=makeNavigationMaterial(mesh.material,pulse);
  mesh.material=material;materials.push(material);
  texture??=makeNavigationHaloTexture();
  const halo=new THREE.Sprite(new THREE.SpriteMaterial({map:texture,color:lamp.color,transparent:true,opacity:0,depthTest:true,depthWrite:false,blending:THREE.AdditiveBlending,toneMapped:false}));
  // Anchor on aft-facing lamp surface, not a screen overlay. Keep depth occlusion.
  halo.position.copy(pivot.worldToLocal(mesh.localToWorld(new THREE.Vector3(...lamp.anchor))));
  halo.scale.set(7,7,1);pivot.add(halo);halos.push(halo);
 }
 return {
  update(seconds){pulse.value=navigationPulse(seconds);for(const halo of halos)halo.material.opacity=0.28*pulse.value**2;},
  dispose(){for(const halo of halos){halo.removeFromParent();halo.material.dispose();}for(const material of materials)material.dispose();texture?.dispose();}
 };
}
// Soft white-blue registry wash in the original saucer mesh coordinates.
 // mesh_62 has its forward axis at negative local Y and underside at negative Z.
const REGISTRY_WASH={mesh:'mesh_62_mat_10_0',centerY:-6.8,width:5.7,length:4.2,strength:0.72};
function registryWashMask(x,y,z,nz){
 const smooth=(a,b,v)=>{const t=Math.max(0,Math.min(1,(v-a)/(b-a)));return t*t*(3-2*t);};
 const r=Math.hypot(x/REGISTRY_WASH.width,(y-REGISTRY_WASH.centerY)/REGISTRY_WASH.length);
 return (1-smooth(.20,1,r))*smooth(.05,.35,-z)*smooth(.12,.65,-nz);
}
function makeRegistryWashMaterial(source){
 const material=source.clone();
 material.onBeforeCompile=shader=>{
  shader.vertexShader=shader.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vRegistryLocal; varying float vRegistryNormal;')
   .replace('#include <begin_vertex>','#include <begin_vertex>\nvRegistryLocal=position; vRegistryNormal=normal.z;');
  shader.fragmentShader=shader.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vRegistryLocal; varying float vRegistryNormal;')
   .replace('#include <opaque_fragment>',`
    float registryR=length(vec2(vRegistryLocal.x/${REGISTRY_WASH.width},(vRegistryLocal.y-(${REGISTRY_WASH.centerY}))/${REGISTRY_WASH.length}));
    float registryMask=(1.0-smoothstep(0.20,1.0,registryR))*smoothstep(0.05,0.35,-vRegistryLocal.z)*smoothstep(0.12,0.65,-vRegistryNormal);
    // Reflected light follows the hull albedo; dark markings remain dark.
    outgoingLight+=diffuseColor.rgb*vec3(0.90,0.96,1.0)*(${REGISTRY_WASH.strength}*registryMask);
    #include <opaque_fragment>`);
 };
 material.customProgramCacheKey=()=> 'ventral-registry-wash-v14';
 return material;
}
function attachRegistryWash(root){
 const mesh=root.getObjectByName(REGISTRY_WASH.mesh);
 if(!mesh?.isMesh||!mesh.material||Array.isArray(mesh.material))return null;
 const material=makeRegistryWashMaterial(mesh.material);mesh.material=material;
 return {dispose(){material.dispose();}};
}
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
// Defiant: a fixed physical scale, independent of the flagship's rotating pivot.
const DEFIANT_TRANSITION=4,DEFIANT_VISIBLE=40,DEFIANT_CYCLE=2*DEFIANT_TRANSITION+DEFIANT_VISIBLE;
function defiantReveal(seconds){
 const t=Math.max(0,Math.min(DEFIANT_CYCLE,seconds));
 const p=Math.min(1,t/DEFIANT_TRANSITION,(DEFIANT_CYCLE-t)/DEFIANT_TRANSITION);
 return p*p*(3-2*p);
}
function defiantScreen(seconds,mobile){
 const p=Math.max(0,Math.min(1,seconds/DEFIANT_CYCLE));
 return {x:(mobile?0.64:0.71)+(mobile?0.035:0.035)*p,y:(mobile?-0.20:-0.13)-0.035*p};
}
function makeCloakMaterial(source,reveal,clock){
 const material=source.clone();
 material.onBeforeCompile=shader=>{
  shader.uniforms.cloakReveal=reveal;shader.uniforms.cloakClock=clock;
  shader.vertexShader=shader.vertexShader.replace('#include <common>','#include <common>\nuniform float cloakReveal; uniform float cloakClock;')
   .replace('#include <project_vertex>',`#include <project_vertex>
    float warp=sin(clamp(cloakReveal,0.0,1.0)*3.14159265);
    gl_Position.x+=gl_Position.w*0.009*warp*sin(mvPosition.y*0.22+cloakClock*7.0);
    gl_Position.y+=gl_Position.w*0.003*warp*sin(mvPosition.x*0.18-cloakClock*5.0);`);
  shader.fragmentShader=shader.fragmentShader.replace('#include <common>','#include <common>\nuniform float cloakReveal; uniform float cloakClock;')
   .replace('#include <opaque_fragment>',`#include <opaque_fragment>
    float warp=sin(clamp(cloakReveal,0.0,1.0)*3.14159265);
    float bands=0.5+0.5*sin(gl_FragCoord.y*0.22+sin(gl_FragCoord.x*0.047+cloakClock*3.0)*2.1-cloakClock*8.0);
    float grain=fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(0.06711056,0.00583715))));
    float mask=mix(grain,bands,0.38);
    if(cloakReveal<0.99999 && mask>cloakReveal) discard;
    gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(0.12,0.48,0.68),warp*pow(bands,5.0)*0.46);`);
 };
 material.customProgramCacheKey=()=> 'defiant-cloak-v12';
 return material;
}
function attachDefiantCloak(root){
 const reveal={value:0},clock={value:0},materials=new Map();
 function clone(source){
  if(!materials.has(source))materials.set(source,makeCloakMaterial(source,reveal,clock));
  return materials.get(source);
 }
 root.traverse(obj=>{if(obj.isMesh&&obj.material)obj.material=Array.isArray(obj.material)?obj.material.map(clone):clone(obj.material);});
 return {update(r,t){reveal.value=r;clock.value=t;},dispose(){for(const material of materials.values())material.dispose();}};
}
export function mountScene(host){
 let disposed=false,frame=0,last=0,renderedAt=0,elapsed=0,renderer,pmrem,environment,room,observer;
 const message=host.querySelector('.space-message');
 const reduce=matchMedia('(prefers-reduced-motion: reduce)');
 const scene=new THREE.Scene(),camera=new THREE.PerspectiveCamera(35,1,1,150000);
 camera.up.copy(up);
 const shipPivot=new THREE.Group();scene.add(shipPivot);
 let ship,navigationLights,registryWash,earth,moon,moonTexture,shuttle,bee,earthPivot,earthRadius=0,earthPosition=new THREE.Vector3(),shuttleStart=null,beeStart=null,defiant,defiantCloak,defiantStart=null;
 let yaw=-20*DEG,shuttleNext=7,beeNext=25,defiantNext=12,defiantVisits=0;
 const shuttleDuration=SHUTTLE_LAUNCH_SECONDS+SHUTTLE_FLIGHT_SECONDS,beeDuration=95;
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
  load('ship').then(root=>{if(disposed)return;ship=normalizeModel(root,LENGTH.ship);shipPivot.add(ship.group);shipPivot.rotation.y=yaw;registryWash=attachRegistryWash(root);navigationLights=attachNavigationLights(root,shipPivot);navigationLights.update(reduce.matches?1.5:elapsed);}),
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
 // The model is loaded lazily, without blocking or changing the other craft.
 promises[0].then(()=>{if(disposed)return;return load('defiant').then(root=>{
  if(disposed)return;
  defiant=normalizeModel(root,LENGTH.defiant).group;
  defiantCloak=attachDefiantCloak(root);defiant.visible=false;scene.add(defiant);
 }).catch(e=>console.warn('Defiant:',e));}).catch(()=>{});
 function updateDefiant(){
  if(!defiant)return;
  if(defiantStart===null){
   if(elapsed<defiantNext)return;
   defiantStart=elapsed;defiantVisits++;
  }
  const seconds=elapsed-defiantStart;
  if(seconds>=DEFIANT_CYCLE){
   defiant.visible=false;defiantStart=null;defiantNext=elapsed+70+(defiantVisits%3)*15;return;
  }
  const q=defiantScreen(seconds,host.clientWidth<600);
  const halfH=camera.position.dot(eye)*Math.tan(camera.fov*DEG/2);
  defiant.position.copy(screen(q.x*halfH*camera.aspect,q.y*halfH));
  defiant.rotation.set(24*DEG,(-58+seconds*0.20)*DEG,7*DEG,'YXZ');
  const r=defiantReveal(seconds);
  defiant.visible=r>0;defiantCloak.update(r,elapsed);
 }
 function local(x,y,z){return anchor(ship,[x,y,z]);}
 function world(p){return shipPivot.localToWorld(p.clone());}
 function startShuttle(){
  // Mesh_90 identifies the aft saucer hatch. Departure stays attached to the rotating ship.
  const start=world(local(0,1.15,-7.9)),exit=world(local(0,2.6,-17.5));
  shuttleStart={time:elapsed,exit:null,route:null,viewport:''};
  shuttle.position.copy(start);face(shuttle,exit.sub(start));shuttle.visible=true;
 }
 function shuttleScreenPoint(p){
  camera.updateMatrixWorld(true);
  const projected=p.clone().project(camera);
  return [projected.x,projected.y,camera.position.clone().sub(p).dot(eye)/camera.position.dot(eye)];
 }
 function shuttleWorldPoint(q){
  const distance=camera.position.dot(eye),depth=Math.max(0.05,q.z)*distance;
  const halfH=depth*Math.tan(camera.fov*DEG/2);
  return screen(q.x*halfH*camera.aspect,q.y*halfH,distance-depth);
 }
 function updateShuttle(dt){
  if(!shuttleStart||!shuttle)return;
  const seconds=elapsed-shuttleStart.time;
  if(seconds>=shuttleDuration){shuttle.visible=false;shuttleStart=null;shuttleNext=elapsed+85;return;}
  const a=shuttleStart;
  if(seconds<SHUTTLE_LAUNCH_SECONDS){
   const start=world(local(0,1.15,-7.9)),exit=world(local(0,2.6,-17.5));
   shuttle.position.copy(blend(start,exit,ease(clamp(seconds/SHUTTLE_LAUNCH_SECONDS))));
   face(shuttle,exit.sub(start));shuttle.visible=true;return;
  }
  if(!a.exit)a.exit=shuttleScreenPoint(world(local(0,2.6,-17.5)));
  const viewport=host.clientWidth+'x'+host.clientHeight;
  if(!a.route||a.viewport!==viewport){
   // Close pass occupies up to 10% of viewport height or 19% of width; physical length never changes.
   const fraction=Math.min(0.10,0.19*camera.aspect);
   const halfH=camera.position.dot(eye)*Math.tan(camera.fov*DEG/2);
   const close=LENGTH.shuttle/(2*halfH*fraction);
   // Target inside the visible upper-right limb; Earth naturally occludes the arriving craft.
   const target=earthPosition.clone().add(screen(earthRadius*0.66,earthRadius*0.40,earthRadius*0.10));
   const knots=shuttleRouteKnots(a.exit,close,shuttleScreenPoint(target),host.clientWidth<600);
   a.knots=knots;
   a.route=new THREE.CatmullRomCurve3(knots.map(k=>new THREE.Vector3(...k)),false,'catmullrom',0.35);
   a.viewport=viewport;
  }
  const q=clamp((seconds-SHUTTLE_LAUNCH_SECONDS)/SHUTTLE_FLIGHT_SECONDS);
  const point=t=>{
   const v=a.route.getPoint(t);v.z=shuttleRouteDepth(a.knots,t);
   return shuttleWorldPoint(v);
  };
  const p=point(q);
  const before=point(clamp(q-0.002));
  const after=point(clamp(q+0.002));
  const direction=after.sub(before);
  shuttle.position.copy(p);
  if(direction.lengthSq()>1e-10){
   const orientation=new THREE.Quaternion().setFromUnitVectors(forward,direction.normalize());
   const bank=-12*DEG*Math.sin(Math.PI*q);
   orientation.multiply(new THREE.Quaternion().setFromAxisAngle(forward,bank));
   shuttle.quaternion.slerp(orientation,1-Math.exp(-5*dt));
  }
  const depth=camera.position.clone().sub(p).dot(eye);
  const apparent=LENGTH.shuttle*host.clientHeight/(2*Math.max(depth,1)*Math.tan(camera.fov*DEG/2));
  shuttle.visible=apparent>.55;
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
   navigationLights?.update(elapsed);
   shipPivot.updateMatrixWorld(true);
   const front=nearFront(yaw);
   if(front&&ship&&shuttle&&earth&&!shuttleStart&&elapsed>=shuttleNext)startShuttle();
   if(front&&ship&&bee&&beeStart===null&&elapsed>=beeNext){beeStart=elapsed;bee.visible=true;}
   updateShuttle(dt);updateBee();updateDefiant();
  }
  if(reduce.matches&&defiant)defiant.visible=false;
  if(now-renderedAt>=1000/30){renderer.render(scene,camera);renderedAt=now;}frame=requestAnimationFrame(tick);
 }
 frame=requestAnimationFrame(tick);
 return ()=>{
  disposed=true;cancelAnimationFrame(frame);observer?.disconnect();
  defiantCloak?.dispose();registryWash?.dispose();navigationLights?.dispose();moon?.geometry.dispose();moon?.material.dispose();moonTexture?.dispose();
  environment?.dispose();pmrem?.dispose();room?.dispose();renderer?.dispose();renderer?.domElement.remove();
 };
}
