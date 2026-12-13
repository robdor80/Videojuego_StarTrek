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
assert(app.includes('./scene.mjs?v=14')&&html.includes('assets/js/app.mjs?v=32'));
// Verify navigation isolation and the pulse without requiring WebGL.
const navSource=scene.slice(scene.indexOf('const NAV_LIGHTS='),scene.indexOf('function tuneEarthMaterials(root)'));
const nav=new Function(navSource+'\nreturn {NAV_LIGHTS,navigationPulse,makeNavigationMaterial};')();
assert.deepEqual(nav.NAV_LIGHTS.map(l=>l.mesh),['mesh_59_mat_10_0','mesh_63_mat_10_0']);
assert.equal(nav.navigationPulse(0),0);
assert.equal(nav.navigationPulse(1.5),1);
assert.equal(nav.navigationPulse(3),0);
for(let i=0;i<300;i++){
 const t=i/100,p=nav.navigationPulse(t);
 assert(p>=0&&p<=1);
 assert(Math.abs(p-nav.navigationPulse(t+3))<1e-12);
 if(i>0)assert(Math.abs(p-nav.navigationPulse(t-.01))<.011);
}
const originalNav={name:'mat_10',emissiveIntensity:3,clone(){return {...this};}};
const uniform={value:.5},navMaterial=nav.makeNavigationMaterial(originalNav,uniform);
assert.notEqual(navMaterial,originalNav);
assert.equal(originalNav.onBeforeCompile,undefined);
assert.equal(navMaterial.emissiveIntensity,3);
const navShader={uniforms:{},fragmentShader:'#include <common>\n#include <emissivemap_fragment>'};
navMaterial.onBeforeCompile(navShader);
assert.equal(navShader.uniforms.navPulse,uniform);
assert(navShader.fragmentShader.includes('fract(vEmissiveMapUv)'));
assert(navShader.fragmentShader.includes('navRegion*smoothstep'));
assert(navShader.fragmentShader.includes('mix(1.0,mix(0.20,3.0,navPulse),navMask)'));
assert(scene.includes('depthTest:true,depthWrite:false'));
assert(scene.includes('pivot.worldToLocal(mesh.localToWorld'));
assert(scene.includes('navigationLights?.dispose()'));
const shipGLB=readFileSync(new URL('../web/star_trek_online__uss_enterprise_d.glb',import.meta.url));
const shipJSON=JSON.parse(shipGLB.toString('utf8',20,20+shipGLB.readUInt32LE(12)));
for(const lamp of nav.NAV_LIGHTS){
 const mesh=shipJSON.meshes.find(m=>m.name===lamp.mesh);
 assert(mesh);
 assert.equal(shipJSON.materials[mesh.primitives[0].material].name,'mat_10');
 assert.equal(shipJSON.materials[mesh.primitives[0].material].emissiveTexture.index,2);
}
assert(scene.includes('shipPivot.add(bee)'));
assert(scene.includes('const MOON_EARTH_RATIO=0.2727'));
assert(scene.includes('const EARTH_ROTATION_DEG_PER_SEC=0.11'));
assert(scene.includes('earth.group.rotation.y=elapsed*EARTH_ROTATION_DEG_PER_SEC*DEG'));
// Test shader injection without WebGL: only the lunar material is customized.
const moonSource=scene.slice(scene.indexOf('function makeMoonMaterial(texture)'),scene.indexOf('export function mountScene'));
const moonFactory=new Function('THREE',moonSource+'\nreturn makeMoonMaterial;')({MeshBasicMaterial:class{constructor(options){this.options=options;}}});
const lunarMaterial=moonFactory({});
const lunarShader={vertexShader:'#include <common>\n#include <begin_vertex>',fragmentShader:'#include <common>\n#include <map_fragment>'};
lunarMaterial.onBeforeCompile(lunarShader);
assert(lunarShader.vertexShader.includes('normalMatrix*normal'));
assert(lunarShader.fragmentShader.includes('vec3(-0.65,0.55,0.65)'));
assert(lunarShader.fragmentShader.includes('0.20+0.78*smoothstep'));
assert(scene.includes('makeMoonMaterial(texture)'));
assert(scene.includes('moon.scale.setScalar(earthRadius*MOON_EARTH_RATIO)'));
assert(scene.includes('halfW*(mobile?0.57:0.60)*projection,halfH*(mobile?0.69:0.51)*projection,distance-depth'));
assert(scene.includes("assets/textures/moon_2048.b64"));
assert(scene.includes('moonTexture?.dispose()'));
assert(app.includes('https://svs.gsfc.nasa.gov/4720/'));
const lunarMap=Buffer.from(readFileSync(new URL('../web/assets/textures/moon_2048.b64',import.meta.url),'utf8').trim(),'base64');
assert.equal(lunarMap.length,549787);
assert.equal(lunarMap.readUInt16BE(0),0xffd8);
assert(scene.includes('camera.position.clone().sub(p).dot(eye)'));
assert(scene.includes('const SHUTTLE_LAUNCH_SECONDS=5,SHUTTLE_FLIGHT_SECONDS=40'));
assert(scene.includes("shuttle:23.1"));
assert(scene.includes('new THREE.CatmullRomCurve3'));
assert(scene.includes('shuttle.quaternion.slerp'));
const routeSource=scene.slice(scene.indexOf('function shuttleRouteKnots'),scene.indexOf('const assets=new Map'));
const {knotsFor,depthFor}=new Function(routeSource+'\nreturn {knotsFor:shuttleRouteKnots,depthFor:shuttleRouteDepth};')();
for(const mobile of [false,true]){
 for(const close of [0.09,0.20,0.36]){
  const exit=[0.1,0.15,1.3],target=[-0.53,-0.65,5.7];
  const knots=knotsFor(exit,close,target,mobile);
  assert.deepEqual(knots[0],exit);
  assert.deepEqual(knots.at(-1),target);
  assert(knots[2][0]>knots[1][0]);
  assert(knots[3][0]<knots[2][0]&&knots[4][0]<knots[3][0]);
  assert.equal(knots[4][2],close);
  assert(knots[4][1]>-0.30&&knots[4][1]<-0.12);
  assert(knots.slice(1,6).every(k=>k[0]<=0.34&&k[1]>=-0.30));
  assert(knots[5][2]>close&&knots[6][2]>knots[5][2]&&target[2]>knots[6][2]);
  assert(knots.every(k=>Math.abs(k[0])<0.9&&Math.abs(k[1])<0.9&&k[2]>0));
  // Uniform Catmull-Rom interpolation, same tension as Three.js.
  for(let i=0;i<knots.length-1;i++){
   const a=knots[Math.max(0,i-1)],b=knots[i],c=knots[i+1],d=knots[Math.min(knots.length-1,i+2)];
   for(let j=0;j<=20;j++){
    const t=j/20,t2=t*t,t3=t2*t;
    const p=b.map((v,k)=>(2*t3-3*t2+1)*v+(t3-2*t2+t)*0.35*(c[k]-a[k])+(-2*t3+3*t2)*c[k]+(t3-t2)*0.35*(d[k]-b[k]));
    p[2]=depthFor(knots,(i+t)/(knots.length-1));
    assert(p[2]>=Math.min(b[2],c[2])-1e-10&&p[2]<=Math.max(b[2],c[2])+1e-10,'monotonic leg depth');
    assert(p[2]>0.05,'positive camera depth');
    assert(Math.abs(p[0])<0.95&&Math.abs(p[1])<0.95,'route stays inside frame');
   }
  }
 }
}
assert(html.includes('type="importmap"'));
assert(css.includes('height:100dvh')&&css.includes('pointer-events:none'));
assert(css.includes('#primary-nav{position:absolute;top:100%'));
assert(css.includes('#primary-nav.is-open{display:flex;position:absolute;top:100%'));
assert(html.includes('assets/css/base.css?v=15'));
assert(css.includes('body:not(:has(main.home)) #primary-nav.is-open{left:.6rem;right:auto;width:max-content;max-width:calc(100% - 1.2rem);margin-top:.35rem;padding:.3rem 1rem .5rem;background:#000;border-radius:.75rem;box-shadow:0 6px 18px #0008}'));
assert(css.includes('body:not(:has(main.home)) #primary-nav a{text-shadow:none;white-space:normal}'));
assert(html.includes('<span class="title-name">ORGANIGRAMA USS ENTERPRISE</span> <span class="title-registry">NCC-1701-D</span>'));
assert(css.includes('@media(max-width:599px) and (orientation:portrait)'));
assert(css.includes('.site-header .title-name,.site-header .title-registry{display:block;white-space:nowrap}'));
assert(css.includes('z-index:20;background:transparent;border:0;box-shadow:none;max-height:'));
assert(css.includes('#primary-nav a{flex-shrink:0;text-shadow:'));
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

// Defiant: isolated materials, timing, physical scale, shader hooks and responsive flight.
const cloakSource=scene.slice(scene.indexOf('const DEFIANT_TRANSITION='),scene.indexOf('export function mountScene'));
const cloak=new Function(cloakSource+'\nreturn {defiantReveal,defiantScreen,makeCloakMaterial,DEFIANT_CYCLE};')();
assert.equal(cloak.DEFIANT_CYCLE,48);
for(const [sec,expected] of [[-1,0],[0,0],[2,.5],[4,1],[24,1],[44,1],[46,.5],[48,0],[50,0]])assert.equal(cloak.defiantReveal(sec),expected);
for(const mobile of [false,true])for(let i=0;i<=480;i++){
 const sec=i/10,r=cloak.defiantReveal(sec),p=cloak.defiantScreen(sec,mobile);
 assert(r>=0&&r<=1);
 assert(p.x>=.64&&p.x<.76&&p.y<-.12&&p.y>-.25);
}
const originalCloak={clone(){return {...this};}};
const cloakR={value:.5},cloakT={value:2},cloaked=cloak.makeCloakMaterial(originalCloak,cloakR,cloakT);
assert.notEqual(cloaked,originalCloak);
assert.equal(originalCloak.onBeforeCompile,undefined);
const cloakShader={uniforms:{},vertexShader:'#include <common>\n#include <project_vertex>',fragmentShader:'#include <common>\n#include <opaque_fragment>'};
cloaked.onBeforeCompile(cloakShader);
assert.equal(cloakShader.uniforms.cloakReveal,cloakR);
assert.equal(cloakShader.uniforms.cloakClock,cloakT);
assert(cloakShader.vertexShader.includes('gl_Position.x+='));
assert(cloakShader.fragmentShader.includes('mask>cloakReveal) discard'));
assert(scene.includes('defiant:100')&&scene.includes('scene.add(defiant)'));
assert(scene.includes('defiantCloak?.dispose()'));
assert(scene.includes("defiant.rotation.set(24*DEG,(-58+seconds*0.20)*DEG,7*DEG,'YXZ')"));
// Sample the continuous shuttle flyby, not only its control points.
for(const mobile of [false,true]){
 const knots=knotsFor([0.1,0.15,1.3],.20,[-.53,-.65,5.7],mobile);
 for(let i=1;i<knots.length-1;i++){
  const a=knots[i-1],b=knots[i],c=knots[i+1],d=knots[Math.min(knots.length-1,i+2)];
  for(let j=0;j<=100;j++){
   const u=j/100,u2=u*u,u3=u2*u;
   const x=(2*u3-3*u2+1)*b[0]+(u3-2*u2+u)*.35*(c[0]-a[0])+(-2*u3+3*u2)*c[0]+(u3-u2)*.35*(d[0]-b[0]);
   assert(x<cloak.defiantScreen(0,mobile).x-.25,'separation of shuttle flyby and Defiant centres');
  }
 }
}
const defiantGLB=readFileSync(new URL('../web/star_trek_defiant_class.glb',import.meta.url));
assert.equal(defiantGLB.toString('ascii',0,4),'glTF');
assert.equal(defiantGLB.readUInt32LE(8),defiantGLB.length);
assert(JSON.parse(defiantGLB.toString('utf8',20,20+defiantGLB.readUInt32LE(12))).meshes.length>0);
console.log('Defiant timing, shader hooks and asset passed; visual WebGL acceptance pending');

// Ventral registry light: confined to one original hull mesh, no shared material mutation.
const registrySource=scene.slice(scene.indexOf('const REGISTRY_WASH='),scene.indexOf('function tuneEarthMaterials(root)'));
const registry=new Function(registrySource+'\nreturn {REGISTRY_WASH,registryWashMask,makeRegistryWashMaterial,attachRegistryWash};')();
const mask=registry.registryWashMask;
assert.equal(mask(0,-6.8,-1,-1),1);
assert.equal(mask(0,-6.8,1,1),0);
assert.equal(mask(0,-6.8,-1,1),0);
assert.equal(mask(0,6.8,-1,-1),0);
assert.equal(mask(7,-6.8,-1,-1),0);
assert.equal(mask(0,-12,-1,-1),0);
assert(mask(3,-6.8,-1,-1)>0&&mask(3,-6.8,-1,-1)<1);
for(let x=-17;x<=17;x+=.5)for(let y=-14;y<=14;y+=.5){
 const m=mask(x,y,-1,-1);assert(m>=0&&m<=1);
 assert.equal(m,mask(-x,y,-1,-1));
}
const saucer=shipJSON.meshes.find(m=>m.name===registry.REGISTRY_WASH.mesh);
assert(saucer);
assert.equal(shipJSON.materials[saucer.primitives[0].material].name,'mat_10');
const sourceWash={clone(){return {...this,dispose(){}};}};
const saucerMesh={isMesh:true,material:sourceWash};
const wash=registry.attachRegistryWash({getObjectByName(name){assert.equal(name,registry.REGISTRY_WASH.mesh);return saucerMesh;}});
assert.notEqual(saucerMesh.material,sourceWash);
assert.equal(sourceWash.onBeforeCompile,undefined);
const washShader={vertexShader:'#include <common>\n#include <begin_vertex>',fragmentShader:'#include <common>\n#include <opaque_fragment>'};
saucerMesh.material.onBeforeCompile(washShader);
assert(washShader.vertexShader.includes('vRegistryLocal=position'));
assert(washShader.fragmentShader.includes('outgoingLight+=diffuseColor.rgb'));
assert(washShader.fragmentShader.includes('smoothstep(0.12,0.65,-vRegistryNormal)'));
wash.dispose();
assert(scene.includes('registryWash?.dispose()'));
console.log('Ventral registry wash isolation and falloff passed; visual WebGL acceptance pending');


// Command card order, insignia and rendering contract without WebGL.
const commandSource=app.slice(app.indexOf('const commandCards='),app.indexOf('function viewBranches('));
const command=new Function('escape','main',commandSource+'\nreturn {commandCards,commandCard,viewCommand};');
const commandHost={innerHTML:''};
const commandView=command(s=>String(s),commandHost);
assert.deepEqual(commandView.commandCards.map(o=>o.id),['captain','first-officer','second-officer']);
assert.deepEqual(commandView.commandCards.map(o=>[o.gold,o.hollow]),[[3,0],[3,0],[3,0]]);
commandView.viewCommand();
assert.equal((commandHost.innerHTML.match(/<article class="command-card /g)||[]).length,3);
assert.equal((commandHost.innerHTML.match(/class="rank-pip gold"/g)||[]).length,9);
assert.equal((commandHost.innerHTML.match(/class="rank-pip hollow"/g)||[]).length,0);
assert.equal(commandView.commandCards.find(o=>o.id==='second-officer').rank,'Comandante');
assert.equal((commandHost.innerHTML.match(/Retrato pendiente/g)||[]).length,0);
assert.equal(commandView.commandCards[2].role,'Jefe de Seguridad');
assert.equal(commandView.commandCards[2].name,'Charles Brixon');
assert.equal(commandView.commandCards[2].gold,3);
assert(commandHost.innerHTML.includes('src="assets/portraits/security-chief.webp"'));
assert.equal(readFileSync(new URL('../web/assets/portraits/security-chief.webp',import.meta.url)).toString('ascii',0,4),'RIFF');
assert.equal(commandView.commandCards[1].rank,'Comandante');
assert.equal(commandView.commandCards[1].name,'Data');
assert(commandHost.innerHTML.includes('src="assets/portraits/data.webp"'));
assert.equal(readFileSync(new URL('../web/assets/portraits/data.webp',import.meta.url)).toString('ascii',0,4),'RIFF');
assert.equal(commandView.commandCards[0].rank,'Vicealmirante');
assert.equal(commandView.commandCards[0].name,'William Riker');
assert.equal(commandView.commandCards[0].framed,true);
assert(commandHost.innerHTML.includes('class="rank-pips framed"'));
assert(commandHost.innerHTML.includes('src="assets/portraits/william-riker.webp"'));
assert.equal(read('assets/portraits/william-riker.webp').slice(0,4),'RIFF');
assert(css.includes('grid-template-columns:repeat(3,minmax(0,1fr))'));
assert(css.includes('.command-portrait{aspect-ratio:9/16'));
assert(css.includes('@media(max-width:599px){.command-grid{grid-template-columns:1fr'));
console.log('Command cards layout and rank insignia passed');


// Branch departmental hierarchy from the S05 source revisions.
const branchesSource=app.slice(app.indexOf('function viewBranches('),app.indexOf('function viewPositions('));
const branchHost={innerHTML:''};
const branchView=new Function('escape','main','buildStaffModel',branchesSource+'\nreturn {branchDepartments,viewBranches,branchPageMarkup,departmentMarkup};')(String,branchHost,(await import('../web/assets/js/staff-model.mjs')).buildStaffModel);
assert.deepEqual(branchView.branchDepartments.map(b=>b.label),['Mando','Operaciones','Ciencias','Defiant','Marines']);
assert.deepEqual(branchView.branchDepartments.map(b=>b.departments.map(d=>d.label)),[['Mando','Control de vuelo / Timón / Navegación'],['Ingeniería','Gestión de Operaciones','Seguridad','Táctica','Comunicaciones'],['Ciencias','Medicina','Consejería'],['Mando','Control de vuelo y navegación (CONN)','Planificación y Control de Misiones','Ingeniería','Táctica','Comunicaciones'],['Mando','Planificación de Operaciones','Combate e Intervención','Reconocimiento e Inteligencia','Armamento y Equipamiento Táctico','Formación y Entrenamiento']]);
assert.equal(branchView.branchDepartments[2].departments[2].pending,true);
branchHost.innerHTML=branchView.branchPageMarkup();
assert.equal((branchHost.innerHTML.match(/<article class="branch-card /g)||[]).length,5);
assert.equal((branchHost.innerHTML.match(/<li>/g)||[]).length,22);
assert(!branchHost.innerHTML.includes('Dependencias importadas'));
assert(css.includes('.branch-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))'));
assert(css.includes('.branch-heading{display:flex'));
assert(css.includes('.branch-operaciones{--branch-color:#BF952F}'));
assert(css.includes('.branch-ciencias{--branch-color:#297C9A}'));
assert(css.includes('@media(max-width:599px){.branch-grid{grid-template-columns:1fr'));
console.log('Branch department cards passed');

assert.deepEqual(branchView.branchDepartments.map(b=>b.chief),['Comandante Data','Comandante X','Comandante Y','Vicealmirante William Riker','Vicealmirante William Riker']);
assert.deepEqual(branchView.branchDepartments.map(b=>b.chiefTitle),['Primer Oficial','Jefe de Ingeniería','Jefe de Medicina','Mando directo del capitán','Mando directo del capitán']);
for(const b of branchView.branchDepartments)assert(branchHost.innerHTML.includes('<span>'+b.chiefTitle+'</span><strong>'+b.chief+'</strong>'));
assert(!branchHost.innerHTML.includes('Jefe de rama'));
assert.deepEqual(branchView.branchDepartments.flatMap(b=>b.departments.map(d=>d.items.length)),[6,7,12,10,9,7,7,10,10,0,9,9,12,14,12,12,9,10,10,10,10,12]);
assert.equal((branchHost.innerHTML.match(/aria-haspopup="dialog"/g)||[]).length,22);
assert(branchHost.innerHTML.includes('<dialog id="department-dialog"'));
for(const b of branchView.branchDepartments)for(const d of b.departments){
 const modal=branchView.departmentMarkup(b,d);
 assert(modal.includes('Departamento de '+d.label));
 assert.equal((modal.match(/<li>/g)||[]).length,d.items.length);
 for(const item of d.items)assert(modal.includes(item));
 if(d.pending)assert(modal.includes('Pendiente de confirmar su existencia'));
 if(d.detailPending)assert(modal.includes('pendientes de desarrollo en S05'));
 if(d.orientative)assert(modal.includes('Funciones orientativas'));
}
assert(app.includes('dialog.showModal()')&&app.includes('dialog.close()')&&app.includes('opener.focus('));
assert(css.includes('.department-dialog::backdrop'));
console.log('Interactive department modals passed');

assert.equal(branchView.branchDepartments[3].kind,'special-project');
assert.equal(branchView.branchDepartments.filter(b=>b.kind!=='special-project').length,3);
assert(css.includes('.branch-grid{grid-template-columns:repeat(4,minmax(0,1fr))}'));
assert(css.includes('.branch-defiant{--branch-color:#454c54}'));

assert(css.includes('.branch-defiant .branch-heading,.department-dialog.branch-defiant .department-modal-header{color:#000}'));
assert.deepEqual(branchView.branchDepartments[3].departments.map(d=>d.items),[["Comandante de la Defiant.","Segundo al mando.","Dirección operativa de la nave.","Oficiales de mando del puente.","Coordinación de departamentos.","Gestión y supervisión de la tripulación.","Cumplimiento de las órdenes del Capitán de la Enterprise.","Evaluación del desempeño profesional.","Preparación operativa de la nave."],["Oficiales CONN del puente.","Pilotaje de la Defiant.","Navegación estelar.","Planificación de rutas.","Maniobras tácticas y evasivas.","Aproximación y atraque.","Maniobras de salida y recuperación en la Enterprise.","Coordinación con el control de vuelo de la Enterprise.","Formación y entrenamiento de pilotos."],["Sala de Control de Misiones de la Defiant.","Oficiales de planificación de misiones.","Oficiales de control y seguimiento de misiones.","Análisis de objetivos y amenazas.","Evaluación de riesgos operativos.","Preparación y planificación de operaciones.","Coordinación del despliegue de la Defiant.","Seguimiento de misiones en tiempo real.","Coordinación con los Marines.","Coordinación con los departamentos de la Enterprise.","Planificación de contingencias, rescate y evacuación.","Evaluación de resultados e informes posteriores a las misiones."],["Oficiales de Ingeniería del puente.","Ingeniería principal de la Defiant.","Reactor.","Propulsión Warp e impulso.","Sistemas energéticos.","Sistemas vitales y estructurales.","Sistemas informáticos y electrónicos.","Mantenimiento preventivo y correctivo.","Reparaciones de emergencia.","Control de daños.","Mantenimiento técnico de armamento y escudos.","Preparación técnica previa a las misiones.","Talleres, herramientas y repuestos técnicos.","Coordinación con Ingeniería de la Enterprise."],["Oficiales de Táctica del puente.","Sistemas de armamento.","Sistemas defensivos y escudos.","Sensores tácticos.","Identificación y seguimiento de amenazas.","Preparación para el combate.","Operaciones de combate espacial.","Protección y escolta de la Enterprise.","Patrullaje e interceptación.","Apoyo táctico a los Marines.","Entrenamiento y simulaciones de combate.","Evaluación de capacidades ofensivas y defensivas."],["Oficiales de Comunicaciones del puente.","Comunicaciones internas.","Comunicaciones externas.","Comunicaciones subespaciales.","Comunicaciones tácticas.","Comunicaciones cifradas y seguras.","Enlace con la Enterprise.","Enlace con la Sala de Control de Misiones.","Comunicaciones con los Marines desplegados.","Comunicaciones de emergencia.","Traducción e interpretación.","Gestión de transmisiones y señales de socorro."]]);
for(const d of branchView.branchDepartments[3].departments){
 assert(!d.detailPending);
 assert(!branchView.departmentMarkup(branchView.branchDepartments[3],d).includes('pendientes de desarrollo en S05'));
}
console.log('Defiant department details and black headings passed');

assert.equal(branchView.branchDepartments[4].kind,'special-project');
assert.equal(branchView.branchDepartments[4].unitChief,'Comandante de los Marines');
assert(branchView.departmentMarkup(branchView.branchDepartments[4],branchView.branchDepartments[4].departments[0]).includes('Comandante de los Marines'));
assert(css.includes('.branch-marines{--branch-color:#69733d}'));
assert(css.includes('.branch-marines .branch-heading,.department-dialog.branch-marines .department-modal-header{color:#000}'));
assert(css.includes('grid-template-columns:repeat(5,minmax(0,1fr))'));
console.log('Marines independent unit and department modals passed');

assert.equal(branchView.branchDepartments[3].label,'Defiant');
assert.deepEqual(branchView.branchDepartments[4].departments.map(d=>d.items),[["Comandante de los Marines.","Segundo al mando de los Marines.","Dirección y coordinación de unidades.","Gestión y supervisión del personal.","Organización de equipos y escuadras.","Evaluación del desempeño profesional.","Disciplina y preparación operativa.","Coordinación con el comandante de la Defiant.","Cumplimiento de las órdenes del Capitán de la Enterprise."],["Oficiales de planificación de operaciones.","Diseño y preparación de misiones.","Análisis de objetivos y riesgos.","Coordinación con la Sala de Control de Misiones.","Planificación de despliegues planetarios.","Coordinación de operaciones conjuntas con la Defiant.","Seguimiento de operaciones en curso.","Planificación de evacuaciones y rescates.","Coordinación del apoyo logístico y sanitario.","Evaluación de resultados e informes de misión."],["Escuadras de combate.","Equipos de intervención especial.","Operaciones de desembarco planetario.","Operaciones de abordaje.","Defensa de la Enterprise frente a abordajes.","Protección de personal en misiones.","Rescate y evacuación en entornos hostiles.","Protección de instalaciones estratégicas.","Apoyo a operaciones de Seguridad.","Operaciones de respuesta rápida."],["Equipos de reconocimiento.","Exploración de zonas de operaciones.","Recopilación de inteligencia.","Análisis de amenazas.","Vigilancia y observación.","Evaluación del terreno.","Análisis de capacidades hostiles.","Interpretación de información táctica.","Coordinación con los sensores de la Defiant y la Enterprise.","Elaboración de informes de inteligencia."],["Armería de los Marines.","Gestión del armamento individual y colectivo.","Equipamiento de protección personal.","Uniformes y equipamiento táctico.","Equipamiento de comunicaciones.","Equipamiento de reconocimiento.","Inspección y mantenimiento del material.","Control de inventario y suministros.","Preparación del equipamiento para misiones.","Coordinación técnica con Ingeniería de la Enterprise."],["Formación militar.","Preparación física.","Entrenamiento de combate.","Formación en defensa personal.","Entrenamiento con armamento.","Simulaciones tácticas en holocubiertas.","Entrenamiento de abordaje y desembarco.","Formación en supervivencia.","Primeros auxilios en operaciones.","Ejercicios de coordinación de escuadras.","Entrenamiento conjunto con la Defiant.","Evaluación de competencias y preparación operativa."]]);
for(const d of branchView.branchDepartments[4].departments){
 assert(!d.detailPending);
 assert(!branchView.departmentMarkup(branchView.branchDepartments[4],d).includes('pendientes de desarrollo en S05'));
}
console.log('Marines department details and Defiant title passed');

const primaryNavMarkup=html.match(/<nav id="primary-nav"[\s\S]*?<\/nav>/)[0];
assert.deepEqual([...primaryNavMarkup.matchAll(/<a href="#([^"]+)">([^<]+)<\/a>/g)].map(m=>[m[1],m[2]]),[['mando','Mando superior'],['ramas','Ramas'],['dotacion','Dotación'],['turnos','Guardias'],['tripulacion','Tripulación']]);
assert(app.includes('dotacion:viewStaff'));
console.log('Main menu Dotación passed');

const {buildStaffModel}=await import('../web/assets/js/staff-model.mjs');
const {staffRow,staffDetail}=await import('../web/assets/js/staff-explorer.mjs');
const staff=buildStaffModel(branchView.branchDepartments);
assert.equal(staff.slots.size,1053);
assert.equal(staff.nodes.get('enterprise').count,1053);
for(const [id,count] of Object.entries({mando:30,operaciones:1011,ciencias:12,'dep-mando':15,'dep-conn':15,'dep-ing':348,'dep-gdo':151,'dep-seg':484,'dep-tact':22,ing02:132,ing06:63,'gdo-res':15,'gdo-res-RO':9,'gdo-res-RL':6}))assert.equal(staff.nodes.get(id).count,count,id);
const refs=[...staff.nodes.values()].filter(n=>n.kind==='alias'&&n.parentId?.startsWith('bridge-t'));
assert.equal(refs.length,48);assert.equal(new Set(refs.map(n=>n.target)).size,48);
for(const s of staff.slots.values()){assert.equal(staff.nodes.get('person-'+s.slotId).label,s.slotId==='JEFE'?'Charles Brixon':'Nombre por asignar');assert(staff.nodes.has(s.departmentId));assert(staff.nodes.has(s.serviceId));}
for(const id of ['ING-SALA-01-T1','ING02-G-E07-6','GDO-TR04-T3','RC-B-03']){
 const node=staff.nodes.get('slot-'+id),person=staff.nodes.get('person-'+id);
 assert(staff.path(person.id).some(n=>n.id===node.id));assert(staff.search(id).some(n=>n.id===node.id));assert(staffDetail(staff,person).includes('<dt>Puesto</dt>'));assert.equal(person.slotId,id);assert(staffRow(node,node.id).includes('is-selected'));
}
assert.equal(staff.nodes.get('ped').count,0);assert.equal(staff.nodes.get('dep-seg').status,'Ratificado en diseño');
assert.equal(staff.search('',true).length,1052);
assert(staffDetail(staff,staff.nodes.get('cargo-capitan-person')).includes('William T. Riker'));
assert(staffDetail(staff,staff.nodes.get('cargo-primer-oficial-person')).includes('Data'));
const person={personId:'test-person',displayName:'Identidad de prueba',rank:'Teniente',assignmentIds:['BR-ING-T1'],status:'Fixture'};
const reassigned=buildStaffModel(branchView.branchDepartments,[person],{'BR-ING-T1':'test-person'});
assert.equal(reassigned.nodes.get('person-BR-ING-T1').label,person.displayName);
const alias=reassigned.nodes.get('bridge-t1-ING');
assert(staffDetail(reassigned,reassigned.nodes.get(alias.target)).includes(person.displayName));
assert.equal(reassigned.search('',true).length,1051);
const staffCss=read('assets/css/staff.css'),staffUi=read('assets/js/staff-explorer.mjs');
assert(staffCss.includes('grid-template-columns:minmax(0,25%) minmax(0,45%) minmax(0,30%)'));
assert(staffCss.includes('flex:0 0 clamp(150px,48%,190px)'));
assert(staffUi.includes('columns.scrollTo(')&&staffUi.includes('dialog.showModal()'));
assert(html.includes('assets/css/staff.css?v=4'));
console.log('Dotación: 1053 unique slots, 48 aliases, exact routes, assignment and responsive markup passed');

assert.equal(staff.nodes.get('bridge').referenceCount,48);
assert.equal(staff.nodes.get('bridge-reserves').children.length,5);
assert(staffRow(staff.nodes.get('slot-ING-SALA-01-T1'),'slot-ING-SALA-01-T1').includes('Teniente comandante'));

// Wikipedia-style dossier: natural text flow around the right-aligned portrait.
assert(staffCss.includes('.staff-person{display:flow-root;'));
assert(staffCss.includes('.staff-portrait{float:right;width:min(42%,142px);aspect-ratio:9/16;'));
assert(staffCss.includes('.staff-person h3{text-align:left;'));
assert(!staffCss.includes('.staff-person dl>div{display:flow-root'));
const dossier=staffDetail(staff,staff.nodes.get('cargo-primer-oficial-person'));
assert(dossier.indexOf('class="staff-portrait"')<dossier.indexOf('<dl>'));
console.log('Dossier portrait text flow passed');

assert(staffCss.includes('.staff-person dl>div{padding:.5rem 0}'));
assert(!staffCss.includes('.staff-person dl>div{border-bottom:'));

const cleanDossier=staffDetail(staff,staff.nodes.get('cargo-primer-oficial-person'));
assert(cleanDossier.includes('<dt>Nombre</dt><dd>Data</dd>'));
assert(!cleanDossier.includes('<h3>Data</h3>'));
assert(cleanDossier.includes('<dt>Rango</dt>'));
assert(cleanDossier.includes('<dt>Rango mínimo para su puesto</dt>'));
for(const label of ['Rango real','Estado','ID web','Fuente documental S05'])assert(!cleanDossier.includes(label));
assert(cleanDossier.includes('<h3>Historial</h3><div class="staff-history-body"></div>'));
assert(staffCss.includes('.staff-history{clear:both;'));
const historical=buildStaffModel(branchView.branchDepartments,[{...person,history:'Historial de prueba'}],{'BR-ING-T1':'test-person'});
assert(staffDetail(historical,historical.nodes.get('person-BR-ING-T1')).includes('Historial de prueba'));
console.log('Captain-facing dossier fields and personal history passed');

assert.equal(staff.nodes.get('cargo-segundo-oficial').target,'slot-JEFE');
assert(staffDetail(staff,staff.nodes.get('person-JEFE')).includes('assets/portraits/security-chief.webp'));
assert.equal(new Set([...staff.slots.values()].map(s=>s.plazaId)).size,1053);
const {census}=await import('../web/assets/js/staff-model.mjs');
assert.deepEqual(Object.values(census.counts),[66,348,151,484,22]);assert.equal(census.duplicates.length,18);
const {execFileSync}=await import('node:child_process');execFileSync(process.execPath,[new URL('../scripts/generate-plazas.mjs',import.meta.url).pathname,'--check']);

assert.equal(staff.nodes.get('dep-seg').count,484);assert(staff.nodes.get('alias-seg').target==='slot-JEFE');
assert(staffDetail(staff,staff.nodes.get('cargo-segundo-oficial')).includes('Charles Brixon'));
assert(branchView.departmentMarkup(branchView.branchDepartments[1],branchView.branchDepartments[1].departments[2]).includes('484 plazas únicas documentadas'));
assert.equal(staff.nodes.get('dep-seg').children.filter(id=>staff.nodes.get(id).status==='Por crear / propuesta').length,0);

// TAC-07: censo y equivalencias orgánicas, sin duplicar titulares del puente.
assert.equal(staff.nodes.get('dep-tact').status,'Ratificado en diseño');
assert.equal(staff.nodes.get('dep-tact').count,22);
assert.equal(staff.nodes.get('bridge-res-rt').referenceCount,15);
assert.equal(staff.slots.get('TAC-JEFE').supervisorId,'ING-JEFE');
for(let t=1;t<=6;t++){const s=staff.slots.get('BR-TACT-T'+t);assert.equal(s.supervisorId,'TAC-JEFE');assert.equal(s.catalogues.length,2);}
for(const f of ['Alpha','Beta','Gamma'])assert.equal([...staff.slots.values()].filter(s=>s.department==='Táctica'&&s.band===f).length,5);
assert.equal(staff.slots.get('RT-A4').restReference,'D/L');
assert.equal(staff.slots.get('RT-G5').restReference,'M/X');
assert(staffDetail(staff,staff.nodes.get('person-RT-A4')).includes('Jefe de Táctica'));
assert(branchView.departmentMarkup(branchView.branchDepartments[1],branchView.branchDepartments[1].departments.find(d=>d.label==='Táctica')).includes('22 plazas únicas documentadas'));
assert.equal(staff.nodes.get('dep-tact').children.filter(id=>staff.nodes.get(id).status==='Por crear en S05').length,0);
console.log('TAC-07: 22 plazas, seis referencias compartidas, jerarquía y franjas verificadas');
