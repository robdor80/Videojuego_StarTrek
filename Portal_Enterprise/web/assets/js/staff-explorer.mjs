import {buildStaffModel,ranks} from './staff-model.mjs?v=2';
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const leaf=n=>['slot','person','role'].includes(n.kind);
export function staffRow(n,selected,tree=false,expanded=false,level=1){
 const has=n.children.length>0, arrow=n.kind==='alias'?'↗':has?'›':'', active=n.id===selected;
 const caption=n.kind==='slot'?'Mínimo: '+(ranks[n.minRank]??n.minRank??'Por determinar'):n.referenceCount&&n.kind==='reference'?n.referenceCount+' referencias · no sumar':n.count?(n.count+' '+(n.count===1?'plaza':'plazas')+(n.status==='Parcial'?' · parcial':'')):n.kind==='alias'?'Referencia':n.kind==='slot'?'Plaza ratificada':n.kind==='person'?'Expediente':n.status;
 const attributes=tree?' role="treeitem" aria-level="'+level+'" aria-selected="'+active+'"'+(has?' aria-expanded="'+expanded+'"':''):'';
 return '<div class="staff-row staff-'+esc(n.branch||'neutral')+(active?' is-selected':'')+'"'+attributes+' data-node="'+esc(n.id)+'"'+(tree?' style="--level:'+level+'"':'')+'>'+(tree?'<button type="button" class="staff-toggle" data-toggle="'+esc(n.id)+'" aria-label="'+(expanded?'Contraer ':'Expandir ')+esc(n.label)+'" '+(has?'':'disabled')+' tabindex="-1">'+(has?(expanded?'▾':'▸'):'·')+'</button>':'')+'<button type="button" class="staff-row-select" data-select="'+esc(n.id)+'" '+(tree?'tabindex="'+(active?'0':'-1')+'"':'aria-current="'+(active?'true':'false')+'"')+'><span class="staff-row-label">'+esc(n.label)+'</span><span class="staff-row-meta">'+esc(caption)+'</span>'+(tree?'':'<span class="staff-row-arrow" aria-hidden="true">'+arrow+'</span>')+'</button></div>';
}
export function staffDetail(model,n){
 if(n.kind==='alias'&&model.nodes.has(n.target))return staffDetail(model,model.nodes.get(n.target));
 const slot=model.slots.get(n.slotId),role=model.nodes.get(n.roleId)||n,p=model.persons.get(slot?.personId??n.personId??role.personId);
 if(!leaf(n))return '<div class="staff-empty"><p>Selecciona una plaza o una persona para consultar su expediente.</p></div>';
 const title=p?.displayName??'Nombre por asignar',destination=slot?model.nodes.get(slot.departmentId).label:model.path(role.id).slice(1,-1).map(x=>x.label).join(' / ');
 const rows=[['Nombre',title],['Rango',p?.rank??'Por asignar'],['Rango mínimo para su puesto',ranks[slot?.minRank??role.minRank]??slot?.minRank??role.minRank??'Por determinar'],['Destino',destination],...(slot?.service?[['Servicio',slot.service]]:[]),['Puesto',slot?.roleLabel??role.label],['Régimen',slot?.scheduleKind??'Cargo institucional'],['Turno / franja / equipo',slot?[slot.schedule,slot.teamLabel&&!slot.schedule.includes(slot.teamLabel)?slot.teamLabel:null].filter(Boolean).join(' / '):'Agenda propia / por determinar'],...(slot?.specialty?[['Especialidad',slot.specialty]]:[]),...(slot?.restReference?[['Descanso (referencia de diseño)',slot.restReference]]:[]),...(slot?.supervisorId?[['Dependencia orgánica',model.slots.get(slot.supervisorId)?.roleLabel??'Por determinar']]:[])];
 return '<div class="staff-person"><div class="staff-portrait">'+(p?.portraitUrl?'<img src="'+esc(p.portraitUrl)+'" alt="Retrato de '+esc(title)+'">':'<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="21" r="11"/><path d="M10 58v-5c0-12 10-19 22-19s22 7 22 19v5z"/></svg><span>Retrato pendiente</span>')+'</div><dl>'+rows.map(([k,v])=>'<div><dt>'+esc(k)+'</dt><dd>'+esc(v)+'</dd></div>').join('')+'</dl><section class="staff-history" aria-label="Historial"><h3>Historial</h3><div class="staff-history-body">'+esc(p?.history??'')+'</div></section></div>';
}
export function mountStaff(main,branchCards,initial,routeName='dotacion'){
 const model=buildStaffModel(branchCards);
 let selected=model.nodes.has(initial)?initial:'enterprise',expanded=new Set(['enterprise']),limit=50,opener=null;
 const mobile=matchMedia('(max-width:599px), (pointer:coarse) and (max-height:599px)');
 const three=matchMedia('(min-width:1450px) and (pointer:fine)');
 const reduced=matchMedia('(prefers-reduced-motion:reduce)');
 const root=model.nodes.get(model.root);
 main.innerHTML='<section class="staff-page" aria-label="Organigrama y dotación"><header class="staff-top"><div><h2>'+(routeName==='tripulacion'?'Tripulación':'Organigrama y dotación')+'</h2><p><strong>'+root.count+' plazas</strong> · censo ordinario parcial ratificado · '+root.unassigned+' por asignar</p></div><div class="staff-search"><label for="staff-query">Buscar en el organigrama</label><input id="staff-query" type="search" placeholder="Nombre, rango, puesto, turno…"><label class="staff-filter"><input id="staff-unassigned" type="checkbox"> Solo plazas por asignar</label></div></header><nav class="staff-path" aria-label="Ruta de la selección"><button type="button" data-back>‹ Atrás</button><div class="staff-crumbs"></div></nav><div class="staff-workspace"><aside class="staff-panel staff-tree-panel"><h3>Árbol</h3><div class="staff-tree staff-scroll" role="tree" aria-label="Árbol de dotación"></div></aside><section class="staff-panel staff-content-panel"><h3>Contenido seleccionado</h3><div class="staff-content staff-scroll"></div></section><aside class="staff-panel staff-detail-panel"><h3>Ficha del tripulante</h3><div class="staff-detail staff-scroll"></div></aside><div class="staff-columns" aria-label="Explorador por columnas"></div><section class="staff-panel staff-results" hidden><h3>Resultados de búsqueda</h3><div class="staff-results-body staff-scroll" aria-live="polite"></div></section></div><p class="staff-foot">Diseño documental, no personal en servicio en tiempo real. Defiant y Marines: censos independientes por crear. <a href="https://github.com/robdor80/Videojuego_StarTrek/pull/288" target="_blank" rel="noopener noreferrer">S05 · fuente de referencia</a></p><dialog class="staff-dialog" aria-labelledby="staff-dialog-title"><header><h2 id="staff-dialog-title">Ficha del tripulante</h2><button type="button" data-close aria-label="Cerrar expediente">×</button></header><div class="staff-dialog-body"></div></dialog></section>';
 const page=main.querySelector('.staff-page'),tree=page.querySelector('.staff-tree'),content=page.querySelector('.staff-content'),detail=page.querySelector('.staff-detail'),columns=page.querySelector('.staff-columns'),crumbs=page.querySelector('.staff-crumbs'),query=page.querySelector('#staff-query'),filter=page.querySelector('#staff-unassigned'),results=page.querySelector('.staff-results'),resultBody=page.querySelector('.staff-results-body'),dialog=page.querySelector('.staff-dialog');
 function showSearch(){
  const active=!!query.value.trim()||filter.checked;
  page.classList.toggle('staff-searching',active);results.hidden=!active;
  if(!active)return;
  const matches=model.search(query.value,filter.checked),visible=matches.slice(0,limit);
  resultBody.innerHTML='<p class="staff-result-count">'+matches.length+' resultados</p>'+visible.map(n=>staffRow(n,selected)+'<p class="staff-result-path">'+esc(model.path(n.id).slice(1,-1).map(x=>x.label).join(' › '))+'</p>').join('')+(matches.length>limit?'<button type="button" class="staff-more" data-more>Mostrar más resultados</button>':'');
 }
 function drawTree(){
  const top=tree.scrollTop;const render=(id,level)=>{const n=model.nodes.get(id);const open=expanded.has(id);return staffRow(n,selected,true,open,level)+(open&&n.children.length?'<div role="group">'+n.children.map(c=>render(c,level+1)).join('')+'</div>':'');};
  tree.innerHTML=render(root.id,1);tree.scrollTop=top;
  if(!tree.querySelector('[data-select][tabindex="0"]')){const first=tree.querySelector('[data-select]');if(first)first.tabIndex=0;}
 }
 function draw(scroll=true){
  const n=model.nodes.get(selected),path=model.path(selected);
  for(const a of path.slice(0,-1))expanded.add(a.id);
  if(n.children.length)expanded.add(n.id);
  crumbs.innerHTML=path.map((a,i)=>'<button type="button" data-select="'+esc(a.id)+'" '+(i===path.length-1?'aria-current="page"':'')+'>'+esc(a.label)+'</button>').join('<span aria-hidden="true">›</span>');
  page.querySelector('[data-back]').disabled=path.length===1;crumbs.scrollLeft=crumbs.scrollWidth;
  showSearch();
  if(!mobile.matches){
   drawTree();
   content.innerHTML='<div class="staff-selection"><h2>'+esc(n.label)+'</h2><p>'+esc(n.count?n.count+' plazas conocidas'+(n.status==='Parcial'?' · parcial':''):n.status)+'</p>'+(n.note?'<p>'+esc(n.note)+'</p>':'')+'</div>'+n.children.map(id=>staffRow(model.nodes.get(id),selected)).join('')+(!n.children.length&&!leaf(n)?'<p class="staff-note">'+esc(n.status)+'</p>':'')+(leaf(n)&&!three.matches?'<button class="staff-more" type="button" data-open>Consultar expediente</button>':'');
   content.scrollTop=0;detail.innerHTML=three.matches?staffDetail(model,n):'';detail.scrollTop=0;columns.innerHTML='';
  }else{
   tree.innerHTML='';content.innerHTML='';detail.innerHTML='';
   const scrolls=new Map([...columns.children].map(c=>[c.dataset.column,c.querySelector('.staff-column-list').scrollTop]));const priorLeft=columns.scrollLeft;
   const parents=path.filter(a=>a.children.length);
   columns.innerHTML=parents.map((a,i)=>'<section class="staff-column" data-column="'+esc(a.id)+'"><h3>'+esc(a.label)+'</h3><div class="staff-column-list">'+a.children.map(id=>staffRow(model.nodes.get(id),path[i+1]?.id)).join('')+'</div></section>').join('');
   for(const c of columns.children)c.querySelector('.staff-column-list').scrollTop=scrolls.get(c.dataset.column)??0;
   if(scroll)columns.scrollTo({left:columns.scrollWidth,behavior:reduced.matches?'auto':'smooth'});else columns.scrollLeft=priorLeft;
  }
  history.replaceState(null,'','#'+routeName+(selected==='enterprise'?'':'/'+encodeURIComponent(selected)));
 }
 function openDetail(n){dialog.querySelector('.staff-dialog-body').innerHTML=staffDetail(model,n);if(!dialog.open)dialog.showModal();dialog.querySelector('[data-close]').focus();}
 function select(id,focus=false,fromSearch=false){
  let n=model.nodes.get(id);if(!n)return;if(n.kind==='alias'){n=model.nodes.get(n.target);if(!n)return;}
  selected=n.id;if(fromSearch){query.value='';filter.checked=false;}
  draw();
  const focusButton=[...page.querySelectorAll('[data-select]')].find(b=>b.dataset.select===n.id&&!b.closest('.staff-crumbs')&&b.getClientRects().length);
  if(focus)focusButton?.focus({preventScroll:true});
  if(n.kind==='person'&&!three.matches){opener=focusButton;openDetail(n);}
 }
 page.addEventListener('click',e=>{
  const b=e.target.closest('button');if(!b)return;
  if(b.hasAttribute('data-close')){dialog.close();return;}
  if(b.hasAttribute('data-more')){limit+=50;showSearch();return;}
  if(b.hasAttribute('data-open')){opener=b;openDetail(model.nodes.get(selected));return;}
  if(b.hasAttribute('data-back')){const p=model.nodes.get(selected).parentId;if(p)select(p);return;}
  if(b.dataset.toggle){const id=b.dataset.toggle;if(expanded.has(id))expanded.delete(id);else expanded.add(id);drawTree();return;}
  if(b.dataset.select){select(b.dataset.select,true,!!b.closest('.staff-results'));return;}
 });
 tree.addEventListener('keydown',e=>{
  const b=e.target.closest('[data-select]');if(!b)return;const id=b.dataset.select,n=model.nodes.get(id);
  const items=[...tree.querySelectorAll('[data-select]')],i=items.indexOf(b);let target=null;
  if(e.key==='ArrowDown')target=items[i+1];else if(e.key==='ArrowUp')target=items[i-1];else if(e.key==='Home')target=items[0];else if(e.key==='End')target=items.at(-1);
  else if(e.key==='ArrowRight'){if(n.children.length&&!expanded.has(id)){expanded.add(id);drawTree();target=[...tree.querySelectorAll('[data-select]')].find(x=>x.dataset.select===id);}else if(n.children.length)target=items[i+1];}
  else if(e.key==='ArrowLeft'){if(expanded.has(id)&&n.children.length){expanded.delete(id);drawTree();target=[...tree.querySelectorAll('[data-select]')].find(x=>x.dataset.select===id);}else target=items.find(x=>x.dataset.select===n.parentId);}
  else return;
  e.preventDefault();if(target){tree.querySelectorAll('[data-select]').forEach(x=>x.tabIndex=-1);target.tabIndex=0;target.focus();}
 });
 query.addEventListener('input',()=>{limit=50;showSearch();});filter.addEventListener('change',()=>{limit=50;showSearch();});
 dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close();});dialog.addEventListener('close',()=>{if(opener?.isConnected)opener.focus({preventScroll:true});opener=null;});
 const resize=()=>{if(page.isConnected)draw();};
 mobile.addEventListener('change',resize);three.addEventListener('change',resize);
 draw();
 return ()=>{mobile.removeEventListener('change',resize);three.removeEventListener('change',resize);if(dialog.open)dialog.close();};
}
