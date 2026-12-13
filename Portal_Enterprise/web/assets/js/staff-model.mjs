import {inventory,sourceBase,people,assignments} from './staff-data.mjs?v=2';
import {catalogues,legacyIds,catalogueExpected,closedDepartments,organicSupervisorRefs} from './plaza-data.mjs?v=2';
import {mergeCatalogues} from './plaza-csv.mjs?v=1';
export const census=mergeCatalogues(catalogues);
if(census.rows.length!==catalogueExpected.unique||census.duplicates.length!==catalogueExpected.duplicates)throw Error('Censo no conciliado');
export const ranks={C:'Comandante','C exacto':'Comandante (exacto)',TC:'Teniente comandante',T:'Teniente',TJ:'Teniente júnior',A:'Alférez'};
export const normalize=s=>String(s??'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
export function buildStaffModel(branchCards=[],personList=people,assigned=assignments){
 const nodes=new Map(), slots=new Map(), persons=new Map(personList.map(p=>[p.personId,p]));
 const assignedBySlot={...assigned};
 for(const row of census.rows){const webId=legacyIds[row.plaza_id]??row.plaza_id;const known=assignedBySlot[webId]??assignedBySlot[row.plaza_id];if(known){assignedBySlot[webId]=known;continue;}if(row.nombre&&row.nombre!=='Por asignar'){const id=row.plaza_id==='JEFE'&&row.departamento==='Seguridad'?'brixon':'csv-'+row.plaza_id;const existing=persons.get(id);if(!existing)persons.set(id,{personId:id,displayName:row.nombre,rank:row.rango,history:row.historial,assignmentIds:[webId]});assignedBySlot[webId]=id;}}
 const status={known:'Ratificado en diseño',partial:'Parcial',pending:'Por crear en S05',proposal:'Por crear / propuesta',shared:'Función compartida · sin plazas adicionales',institutional:'Cargo institucional · fuera del censo parcial'};
 const src=sourceBase+'CONTROL.md';
 function add(id,parentId,kind,label,state='known',source=src,extra={}){
  if(nodes.has(id))return nodes.get(id);
  const parent=nodes.get(parentId),n={id,parentId,kind,label,status:status[state]||state,source,sortOrder:parent?.children.length??0,children:[],branch:parent?.branch??'',...extra};
  nodes.set(id,n);if(parent)parent.children.push(id);return n;
 }
 add('enterprise',null,'ship','USS Enterprise NCC-1701-D','partial');
 add('institutional','enterprise','group','Mando institucional','institutional');
 const cargo=(id,label,personId,minRank,note,source)=>{const n=add(id,'institutional','role',label,'institutional',source,{personId,minRank,note});add(id+'-person',id,'person',persons.get(personId)?.displayName??'Nombre por asignar','institutional',source,{personId,roleId:id});return n};
 cargo('cargo-capitan','Capitán de la Enterprise','riker',null,'Vicealmirante; ficha integral en revisión.',sourceBase+'CARGO_ESPECIAL_CAPITAN.md');
 cargo('cargo-primer-oficial','Primer oficial / jefe de Mando','data','C','Una identidad, dos funciones.',sourceBase+'CARGO_ESPECIAL_PRIMER_OFICIAL.md');
 add('cargo-segundo-oficial','institutional','alias','Segundo oficial / jefe de Seguridad','shared',src,{target:'slot-JEFE',note:'Misma plaza de Seguridad; no es OPS.'});
 add('cargo-segundo-oficial-person','cargo-segundo-oficial','alias','Charles Brixon','shared',src,{target:'person-JEFE'});
 cargo('cargo-consejero','Consejero personal del capitán',null,'C','Opcional; máximo uno, no entra en sucesión automática.',sourceBase+'CARGO_ESPECIAL_CONSEJERO.md');
 add('alias-ingenieria','institutional','alias','Jefe de Operaciones / jefe de Ingeniería','shared',src,{target:'slot-ING-JEFE'});
 add('cargo-ciencias','institutional','role','Jefe de Ciencias','pending',src,{note:'Nombre y rango por determinar.'});
 for(const [id,label,branch] of [['mando','Mando','mando'],['operaciones','Operaciones','operaciones'],['ciencias','Ciencias','ciencias']])add(id,'enterprise','branch',label,'partial',src,{branch});
 const dep=(id,parent,label,state='partial')=>add(id,parent,'department',label,state);
 dep('dep-mando','mando','Mando');dep('dep-conn','mando','Control de vuelo y navegación (CONN)');
 dep('dep-ing','operaciones','Ingeniería','known');dep('dep-gdo','operaciones','Gestión de Operaciones','known');dep('dep-seg','operaciones','Seguridad','known');dep('dep-tact','operaciones','Táctica');dep('dep-com','operaciones','Comunicaciones');
 dep('dep-cien','ciencias','Ciencias');dep('dep-med','ciencias','Medicina','pending');dep('dep-cons','ciencias','Consejería','Por confirmar / propuesta de supresión');
 add('alias-data','mando','alias','Primer oficial / jefe de Mando — Data','shared',src,{target:'cargo-primer-oficial'});
 add('alias-seg','dep-seg','alias','Jefe de Seguridad / segundo oficial','shared',src,{target:'slot-JEFE'});
 const service=(id,department,label,state='known',note='',source=src)=>add(id,department,'service',label,state,source,{note});
 const specs={
  1:['dep-mando','mando-bridge','Oficiales MANDO del puente'],2:['dep-conn','conn-bridge','Oficiales CONN del puente'],
  3:['dep-ing','ing-bridge','Ingeniería del puente'],4:['dep-ing','ing-sala','Ingeniería principal'],5:['dep-ing','ing-reactor','Reactor'],6:['dep-ing','ing01','Equipos móviles de reparación (ING-01)'],7:['dep-ing','ing02','Control de daños y emergencias (ING-02)'],8:['dep-ing','ing03','Mantenimiento programado (ING-03)'],9:['dep-ing','ing04b','I+D tecnológica (ING-04B)'],10:['dep-ing','ing06','Reserva ampliada (ING-06)'],11:['dep-ing','ing07','Ayudantes de jefatura (ING-07)'],
  12:['dep-gdo','gdo-ops','OPS del puente'],13:['dep-gdo','gdo-h','Dirección y control del megahangar'],14:['dep-gdo','gdo03','Operaciones de tierra'],15:['dep-gdo','gdo04','Transportadores'],16:['dep-gdo','gdo05','Aprovisionamiento, almacenes y distribución'],17:['dep-gdo','gdo-res','Reserva RO/RL'],18:['dep-tact','tact-bridge','Táctica del puente'],19:['dep-com','com-bridge','Comunicaciones del puente'],20:['dep-cien','cien-sens','Sensores del puente']
 };
 const legacyGroups=new Map(inventory.flatMap(g=>g.rows.map(r=>[r[0],{group:g,legacySchedule:r[1]}])));
 const departmentKeys={'Mando':'dep-mando','Control de vuelo y navegación':'dep-conn','Ingeniería':'dep-ing','Gestión de Operaciones':'dep-gdo','Seguridad':'dep-seg','Táctica':'dep-tact','Comunicaciones':'dep-com','Ciencias':'dep-cien','Medicina':'dep-med','Consejería':'dep-cons'};
 const slug=s=>normalize(s).replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
 const canonicalToWeb=new Map(census.rows.map(r=>[r.plaza_id,legacyIds[r.plaza_id]??r.plaza_id]));
 const rankCodes=Object.fromEntries(Object.entries(ranks).filter(([k])=>k!=='C exacto').map(([k,v])=>[v,k]));
 for(const r of census.rows){
   const slotId=canonicalToWeb.get(r.plaza_id),legacy=legacyGroups.get(slotId),g=legacy?.group;
   let departmentId=departmentKeys[r.departamento]??('dep-'+slug(r.departamento)),serviceId=departmentId+'-'+slug(r.servicio),label=r.servicio;
   if(!nodes.has(departmentId)){const branchId=slug(r.division);if(!nodes.has(branchId))add(branchId,'enterprise','branch',r.division,'partial',r.source,{branch:branchId});dep(departmentId,branchId,r.departamento,closedDepartments.includes(r.departamento)?'known':'partial');}
   if(closedDepartments.includes(r.departamento))nodes.get(departmentId).status=status.known;
   if(g){[,serviceId,label]=specs[g.num];
   if(slotId.startsWith('RM-'))[serviceId,label]=['mando-res','Reserva plena MANDO (RM)'];
   if(slotId.startsWith('RC-'))[serviceId,label]=['conn-res','Reserva plena CONN (RC)'];
   if(slotId==='ING-JEFE')[serviceId,label]=['ing-chief','Jefatura de Ingeniería / Operaciones'];
   if(slotId==='GDO-JEFE')[serviceId,label]=['gdo-chief','Jefatura de Gestión de Operaciones'];
   if(slotId.startsWith('BR-CIEN-'))[serviceId,label]=['cien-science','Ciencia del puente'];}
   const s=service(serviceId,departmentId,label,'known','',r.source);let parent=s.id;
   const shift=legacy?legacy.legacySchedule.match(/^Turno \d|^SG (Alpha|Beta|Gamma)/)?.[0]??null:r.turno||(r.franja&&r.franja!=='Variable A/B/G'?'SG '+r.franja:null);
   if(g?.num===10||g?.num===17){const profile=slotId.match(/^ING06-([^-]+)|^GDO-(RO|RL)-/);const name=profile?.[1]||profile?.[2];if(name)parent=add(serviceId+'-'+name,parent,'group',r.puesto,'known',r.source).id;}
   if(shift)parent=add(parent+'-'+shift.replace(/ /g,'-'),parent,'shift',shift,'known',r.source).id;
   let teamId=null;const legacyTeam=legacy?.legacySchedule.match(/(?:equipo \d+|binomio [ABC])[^|]*/i)?.[0];
   if(legacyTeam){teamId=parent+'-'+normalize(legacyTeam).replace(/[^a-z0-9]+/g,'-');parent=add(teamId,parent,'team',legacyTeam,'known',r.source).id;}
   else if(!legacy&&r.equipo_ref&&r.equipo_ref!==('BR-T'+r.turno.slice(-1))&&r.equipo_ref!==('ING-T'+r.turno.slice(-1))){teamId=parent+'-equipo-'+slug(r.equipo_ref);const suffix=r.equipo_ref.split('-').at(-1);const teamLabel=r.puesto.toLowerCase().includes('binomio')?'Binomio '+suffix:'Equipo '+suffix;parent=add(teamId,parent,'team',teamLabel,'known',r.source).id;}
   const personId=assignedBySlot[slotId]??null;
   if(personId&&!persons.has(personId))throw Error('Unknown person: '+personId);
   const minRank=slotId==='ING-JEFE'?'C exacto':(rankCodes[r.rango_minimo_para_su_puesto]??r.rango_minimo_para_su_puesto);
   const slot={slotId,plazaId:r.plaza_id,departmentId,serviceId,roleLabel:r.puesto,minRank,scheduleKind:r.regimen,shiftOrBand:shift??r.regimen,teamId,personId,source:r.source,status:'Ratificado en diseño',schedule:[r.turno,r.franja,legacyTeam].filter(Boolean).join(' / ')||r.regimen,turn:r.turno,band:r.franja,department:r.departamento,service:r.servicio,specialty:r.especialidad,teamLabel:teamId?nodes.get(teamId)?.label:null,restReference:r.descanso_referencia,supervisorId:canonicalToWeb.get(r.responsable_ref||organicSupervisorRefs[r.plaza_id])??null,catalogues:r.catalogues};
   if(slots.has(slotId))throw Error('Duplicate slot '+slotId);slots.set(slotId,slot);
   const n=add('slot-'+slotId,parent,'slot',r.puesto,'known',r.source,{slotId,minRank});
   add('person-'+slotId,n.id,'person',persons.get(personId)?.displayName??'Nombre por asignar','known',r.source,{slotId,personId});
 }
 const pending=(id,labels,state='pending')=>{if(closedDepartments.some(name=>departmentKeys[name]===id))return;labels.forEach((label,i)=>service(id+'-pending-'+(i+1),id,label,state));};
 pending('dep-mando',['Jefatura departamental','Dirección y coordinación ejecutiva','Planificación de misiones','Gestión de personal','Formación y coordinación']);
 pending('dep-conn',['Jefatura departamental','Pilotos de lanzaderas','Controladores de vuelo del megahangar','Preparación y entrenamiento']);
 const specialties=service('ing04a','dep-ing','Especialidades técnicas (ING-04A)','shared','Funciones de plazas existentes, no nuevas personas.',sourceBase+'ING-04A_ESPECIALISTAS_MATRIZ_COBERTURA.md');
 ['Núcleo y contención','Barquillas / campo Warp','Impulso y maniobra','Generación / EPS','Vitales / ambiente / gravedad','Estructura / casco','Computadora / electrónica','Sensores','Comunicaciones / subespacio','Escudos / defensas','Transportadores','Hangar / lanzaderas','Ascensores / replicadores / holocubiertas'].forEach((label,i)=>add('ing04a-'+(i+1),specialties.id,'function',label,'shared',specialties.source));
 service('ing05','dep-ing','Talleres, herramientas y repuestos (ING-05)','shared','Custodia técnica, diagnóstico, pruebas y herramientas mediante personal existente; geometría y medios pendientes.',sourceBase+'ING-05_TALLERES_INSTALACIONES_HERRAMIENTAS_REPUESTOS.md');
 service('gdo06','dep-gdo','Apoyo logístico a misiones (GDO-06)','shared','Función transversal sin plazas ni centro propio.',sourceBase+'GDO-06_APOYO_LOGISTICO_MISIONES_COORDINACION_OPERATIVA.md');
 pending('dep-tact',['Jefatura','Armamento','Escudos','Planificación y preparación táctica','Entrenamiento','Reservas']);
 pending('dep-com',['Jefatura','Comunicaciones internas','Comunicaciones externas','Comunicaciones subespaciales','Traducción','Seguridad de transmisiones','Emergencias']);
 pending('dep-cien',['Jefatura','Reservas','Laboratorios','Cartografía estelar','Astronomía y astrofísica','Astrobiología y xenobiología','Planetología y geología','Anomalías','Investigación y exploración']);
 pending('dep-med',['Enfermería principal','Asistencia clínica','Diagnóstico','Urgencias','Cirugía','Medicina preventiva','Investigación','Apoyo sanitario a misiones','Psicología y psiquiatría'],'proposal');
 const specialSource=sourceBase+'PENDIENTE_MANDO_DEFIANT_Y_MARINES.md';
 add('ped','enterprise','group','Proyecto Especial Defiant','pending',specialSource,{note:'Censo independiente. Ambas unidades dependen directamente del capitán.'});
 for(const id of ['defiant','marines']){
  const b=branchCards.find(x=>x.id===id);if(!b)continue;
  add(id,'ped','unit',id==='defiant'?'Defiant':'Marines','pending',specialSource,{branch:id});
  b.departments.forEach((d,i)=>{const n=add(id+'-dep-'+(i+1),id,'department',d.label,'proposal',specialSource);
   if(i===0){const role=add(id+'-commander',n.id,'role',id==='defiant'?'Comandante de la Defiant':'Comandante de los Marines','institutional',specialSource,{note:'Cargo definido; rango y nombre pendientes.'});add(role.id+'-person',role.id,'person','Nombre por asignar','institutional',specialSource,{roleId:role.id});}
   d.items.filter(item=>i!==0||!item.startsWith(id==='defiant'?'Comandante de la Defiant.':'Comandante de los Marines.')).forEach((item,j)=>add(n.id+'-func-'+(j+1),n.id,'function',item,'proposal',specialSource));
  });
 }
 add('bridge','enterprise','reference','Puente · vista transversal','shared',sourceBase+'DOTACION_PUENTE_Y_CRITICIDAD.md',{note:'48 referencias a plazas existentes, no un censo adicional.'});
 for(let t=1;t<=6;t++){const turn=add('bridge-t'+t,'bridge','reference','Turno '+t,'shared');for(const code of ['MANDO','OPS','CONN','TACT','COM','SENS','CIEN','ING']){const slot=slots.get('BR-'+code+'-T'+t);add(turn.id+'-'+code,turn.id,'alias',slot.roleLabel,'shared',slot.source,{target:'slot-'+slot.slotId});}}
 const reserveView=add('bridge-reserves','bridge','reference','Reservas de puente','shared',src,{note:'Referencias a reservas existentes; no añadir al censo.'});
 for(const [id,label,target] of [['rm','Reserva MANDO','mando-res'],['rc','Reserva CONN','conn-res'],['ro','Reserva OPS','gdo-res-RO'],['rb','Reserva Ingeniería','ing06-RB'],['rt','Reserva Táctica','dep-tact-reservas-y-apoyo-tactico']])add('bridge-res-'+id,reserveView.id,'alias',label,'shared',src,{target});
 nodes.get('bridge').referenceCount=48;for(let t=1;t<=6;t++)nodes.get('bridge-t'+t).referenceCount=8;
 const path=id=>{const out=[];let n=nodes.get(id);while(n){out.unshift(n);n=nodes.get(n.parentId);}return out;};
 for(const n of nodes.values()){n.count=0;n.unassigned=0;}
 for(const s of slots.values())for(const n of path('slot-'+s.slotId)){n.count++;if(!s.personId)n.unassigned++;}
 for(const n of nodes.values())if(n.kind==='alias'&&nodes.has(n.target))n.referenceCount=nodes.get(n.target).count;
 const search=(q,unassignedOnly=false)=>{const terms=normalize(q).trim().split(/\s+/).filter(Boolean);return [...nodes.values()].filter(n=>{
  if(unassignedOnly&&(n.kind!=='slot'||slots.get(n.slotId)?.personId))return false;
  if(!terms.length)return unassignedOnly;
  if(n.kind==='person'&&n.slotId)return false; // one result per slot, not duplicate leaf
  const s=slots.get(n.slotId),p=persons.get(s?.personId??n.personId);
  const hay=normalize([n.id,n.label,n.status,n.note,s?.slotId,s?.roleLabel,s?.minRank,ranks[s?.minRank],s?.plazaId,s?.specialty,s?.service,s?.schedule,s?.scheduleKind,p?.displayName,p?.rank,path(n.id).map(x=>x.label).join(' '),s&&!s.personId?'Nombre por asignar':''].join(' '));
  return terms.every(t=>hay.includes(t));
 });};
 return {nodes,slots,persons,path,search,root:'enterprise',ranks};
}
