import {mountStaff} from './staff-explorer.mjs?v=4';
import {buildStaffModel} from './staff-model.mjs?v=3';
import {roster,atCivil} from './roster.mjs';
const main=document.querySelector('#main');
const nav=document.querySelector('#primary-nav'), menu=document.querySelector('.menu-toggle');
const escape=s=>String(s??'Pendiente de documentar').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const normalize=s=>String(s??'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const card=(title,body,cls='')=>'<article class="card '+escape(cls)+'"><h3>'+escape(title)+'</h3>'+body+'</article>';
let data;
function position(p){
 const branch=data.branches.find(b=>b.id===p.branchId);
 const op=p.relations?.find(r=>r.type==='operational-watch');
 const superior=data.positions.find(q=>q.id===p.reportsToPositionId);
 return card(p.label,'<p class="muted">'+escape(branch?.label)+' · '+escape(data.units.find(u=>u.id===p.unitId)?.label)+'</p><p><strong>Mínimo:</strong> '+escape(p.minimumRank)+'</p><p>'+escape(p.duties?.join(' · '))+'</p><details><summary>Requisitos y dependencias</summary><ul>'+p.qualifications.map(q=>'<li>'+escape(q.label)+' · '+(q.requirement==='required'?'Obligatorio':'Deseable')+'</li>').join('')+'</ul>'+(p.temporaryMinimumRank?'<p>Suplencia: '+escape(p.temporaryMinimumRank)+' · '+escape(p.temporaryQualifications.map(q=>q.label).join('; '))+'</p>':'')+'<p>Régimen: '+escape(p.schedule?.pattern)+'</p><p>Superior orgánico: '+escape(superior?.label)+'</p>'+(op?'<p>Mando operativo: '+escape(data.positions.find(q=>q.id===op.targetId)?.label)+'</p>':'')+'</details>',p.branchId||'');
}
function table(headers,rows){return '<div class="table-wrap" tabindex="0" role="region" aria-label="Tabla de consulta"><table><thead><tr>'+headers.map(h=>'<th scope="col">'+escape(h)+'</th>').join('')+'</tr></thead><tbody>'+rows.map(row=>'<tr>'+row.map(v=>'<td>'+escape(v)+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>';}
const sum=()=>buildStaffModel(branchDepartments).slots.size;
let sceneCleanup,sceneGeneration=0;
function viewHome(){
 const generation=++sceneGeneration;
 main.innerHTML='<section class="space" aria-label="Vista exterior de la Enterprise, la Tierra y la Luna"><p class="space-message" hidden role="status"></p><details class="scene-credits"><summary>Créditos 3D</summary><p>Enterprise-D: <a href="https://sketchfab.com/3d-models/star-trek-online-uss-enterprise-d-595123c3348646a4a7e6871ebf0e9fae" target="_blank" rel="noopener">LoganRolphh</a> · CC BY 4.0.</p><p>Tierra: nuevo modelo de prueba; autoría y licencia pendientes de documentar.</p><p>Luna: <a href="https://svs.gsfc.nasa.gov/4720/" target="_blank" rel="noopener">NASA Scientific Visualization Studio — CGI Moon Kit</a> · Ernie Wright, Noah Petro y equipos LRO/LROC; <a href="https://github.com/MaxwellLee/physics-lab/blob/main/assets/textures/SOURCES.md" target="_blank" rel="noopener">textura 2K adaptada</a>.</p><p>Danube: <a href="https://sketchfab.com/3d-models/star-trek-danube-class-efc194b3d5f14a2e8718fe5bb7baee7a" target="_blank" rel="noopener">Wholock</a> · CC BY 4.0.</p><p><a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">Licencia CC BY 4.0</a>. Escala, iluminación y animación adaptadas a la escena.</p><p>Workbee: procedencia y licencia pendientes de documentar; geometría y texturas optimizadas.</p></details></section>';
 const host=main.querySelector('.space');
 import('./scene.mjs?v=14').then(({mountScene})=>{if(generation===sceneGeneration&&host.isConnected)sceneCleanup=mountScene(host);}).catch(e=>{if(generation!==sceneGeneration||!host.isConnected)return;const msg=host.querySelector('.space-message');msg.hidden=false;msg.textContent='No se ha podido cargar el motor 3D.';console.error(e);});
}
const commandCards=[
 {id:'captain',role:'Capitán',rank:'Vicealmirante',name:'William Riker',gold:3,hollow:0,framed:true,portrait:'assets/portraits/william-riker.webp',duties:['Ejercer el mando institucional de la Enterprise.','Establecer prioridades y dirigir las misiones de la nave.','Adoptar las decisiones de mando que le corresponden.','Delegar responsabilidades y supervisar la actuación de los oficiales.','Asumir el mando operativo del puente mediante relevo efectivo.']},
 {id:'first-officer',role:'Primer oficial',rank:'Comandante',name:'Data',gold:3,hollow:0,portrait:'assets/portraits/data.webp',duties:['Ejecutar las directrices del capitán.','Coordinar los departamentos y la actividad diaria de la nave.','Supervisar guardias, rotaciones y preparación operativa.','Organizar misiones de desembarco y coordinar al personal.','Sustituir al capitán mediante delegación o sucesión válida.']},
 {id:'second-officer',role:'Jefe de Seguridad',rank:'Comandante',name:'Charles Brixon',gold:3,hollow:0,portrait:'assets/portraits/security-chief.webp',duties:['Dirigir el Departamento de Seguridad.','Coordinar la seguridad de la nave y la respuesta a incidentes.','Ejercer como tercero en la cadena de mando institucional cuando esté habilitado, apto y disponible.','Asumir el mando por sucesión o delegación válidas.']}
];
function commandCard(o){
 const pips=Array.from({length:o.gold},()=>'<span class="rank-pip gold"></span>').concat(Array.from({length:o.hollow},()=>'<span class="rank-pip hollow"></span>')).join('');
 const pipLabel=o.gold+' PIPs dorados'+(o.hollow?' y '+o.hollow+' negro con borde dorado':'')+(o.framed?' en marco dorado':'');
 const portrait=o.portrait?'<img src="'+escape(o.portrait)+'" alt="'+escape(o.rank+' '+o.name)+'" width="360" height="640">':'<div class="portrait-placeholder"><svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="21" r="11"/><path d="M10 58v-5c0-12 10-19 22-19s22 7 22 19v5z"/></svg><span>Retrato pendiente</span></div>';
 return '<article class="command-card command-'+escape(o.id)+'"><div class="command-card-top"><div class="command-identity"><p class="command-role">'+escape(o.role)+'</p><h3><span class="command-rank">'+escape(o.rank)+'</span><span class="command-name">'+escape(o.name)+'</span></h3><div class="rank-pips'+(o.framed?' framed':'')+'" role="img" aria-label="'+escape(pipLabel)+'">'+pips+'</div></div><div class="command-portrait">'+portrait+'</div></div><div class="command-functions"><h4>Funciones</h4><ul>'+o.duties.map(x=>'<li>'+escape(x)+'</li>').join('')+'</ul></div></article>';
}
function viewCommand(){main.innerHTML='<section class="command-page" aria-label="Mando superior"><div class="command-grid">'+commandCards.map(commandCard).join('')+'</div><p class="command-note">Organigrama institucional. El mando operativo de guardia se consulta en <a href="#turnos">Guardias</a>.</p></section>';}
function viewBranches(){
 main.innerHTML=branchPageMarkup();
 const dialog=main.querySelector('.department-dialog');
 const page=main.querySelector('.branches-page');
 let opener=null;
 page.addEventListener('click',event=>{
  const button=event.target.closest('button[data-department]');
  if(!button||!page.contains(button))return;
  const [bi,di]=button.dataset.department.split(':').map(Number);
  const b=branchDepartments[bi],d=b?.departments[di];
  if(!d||dialog.open)return;
  opener=button;
  dialog.className='department-dialog branch-'+b.id;
  dialog.innerHTML=departmentMarkup(b,d);
  dialog.showModal();
  dialog.querySelector('.department-close').focus({preventScroll:true});
 });
 dialog.addEventListener('click',event=>{
  if(event.target===dialog||event.target.closest('.department-close'))dialog.close();
 });
 dialog.addEventListener('close',()=>{if(opener?.isConnected)opener.focus({preventScroll:true});opener=null;});
}
function branchPageMarkup(){
 return '<section class="branches-page" aria-label="Ramas y unidades especiales"><div class="branch-grid">'+branchDepartments.map((b,bi)=>'<article class="branch-card branch-'+escape(b.id)+'"><h2 class="branch-heading">'+escape(b.label)+'</h2><div class="branch-chief"><span>'+escape(b.chiefTitle)+'</span><strong>'+escape(b.chief)+'</strong></div><ul class="branch-departments">'+b.departments.map((d,di)=>'<li><button type="button" class="department-trigger" data-department="'+bi+':'+di+'" aria-haspopup="dialog" aria-controls="department-dialog"><span>'+escape(d.label)+'</span><span class="department-chevron" aria-hidden="true">›</span></button></li>').join('')+'</ul></article>').join('')+'</div><dialog id="department-dialog" class="department-dialog" aria-labelledby="department-title"></dialog></section>';
}
function departmentCensus(b,d){
 if(b.kind==='special-project')return '';
 const model=buildStaffModel(branchDepartments),node=[...model.nodes.values()].find(n=>n.kind==='department'&&n.branch===b.id&&(n.label===d.label||(n.id==='dep-conn'&&d.label.startsWith('Control de vuelo'))));
 if(!node||!node.count)return '';
 const counts=new Map();for(const s of model.slots.values())if(s.departmentId===node.id)counts.set(s.service,(counts.get(s.service)||0)+1);
 return '<h3>Dotación documental</h3><p><strong>'+node.count+' plazas únicas documentadas</strong> · '+escape(node.status)+'</p><dl>'+[...counts].map(([label,count])=>'<div><dt>'+escape(label)+'</dt><dd>'+count+' plazas</dd></div>').join('')+'</dl><p><a href="#dotacion/'+encodeURIComponent(node.id)+'">Consultar puestos y expedientes</a></p>';
}
function departmentMarkup(b,d){
 return '<div class="department-modal-content"><header class="department-modal-header"><div><p>'+escape(b.label)+'</p><h2 id="department-title">Departamento de '+escape(d.label)+'</h2></div><button type="button" class="department-close" aria-label="Cerrar departamento">×</button></header><div class="department-modal-body">'+(d.detailPending?((d.unitChief&&b.unitChief?'<p><strong>Jefe de la unidad:</strong> '+escape(b.unitChief)+', bajo dependencia directa del Capitán de la Enterprise.</p>':'')+'<p>Servicios, especialidades y funciones pendientes de desarrollo en S05.</p>'):d.pending?'<p>Pendiente de confirmar su existencia y funciones específicas.</p>':'<h3>Servicios, especialidades y funciones</h3><ul>'+d.items.map(item=>'<li>'+escape(item)+'</li>').join('')+'</ul>'+(d.orientative?'<p class="department-note">Funciones orientativas, sujetas a revisión posterior en S05.</p>':'')) +departmentCensus(b,d)+'</div></div>';
}
// Presentation scope: owner-provided department/function lists, 11/12/2026.
// References: S05 PR #274 and #288; catalogue divisions_and_departments.json.
// Three ordinary branches plus the Defiant and Marines, separate special units under the captain.
// Provisional names X/Y and orientative services do not ratify S05 design.
const branchDepartments=[
  {
    "id": "mando",
    "label": "Mando",
    "chiefTitle": "Primer Oficial",
    "chief": "Comandante Data",
    "departments": [
      {
        "label": "Mando",
        "orientative": true,
        "items": [
          "Dirección y coordinación ejecutiva.",
          "Oficiales de mando del puente.",
          "Oficiales de reserva de mando.",
          "Planificación de misiones.",
          "Gestión y supervisión de personal.",
          "Coordinación interdepartamental."
        ]
      },
      {
        "label": "Control de vuelo / Timón / Navegación",
        "orientative": true,
        "items": [
          "Oficiales CONN del puente.",
          "Oficiales de reserva CONN.",
          "Pilotaje y navegación de la Enterprise.",
          "Control de tráfico aéreo y espacial.",
          "Controladores de vuelo del megahangar.",
          "Pilotos de lanzaderas.",
          "Formación y entrenamiento de vuelo."
        ]
      }
    ]
  },
  {
    "id": "operaciones",
    "label": "Operaciones",
    "chiefTitle": "Jefe de Ingeniería",
    "chief": "Comandante X",
    "departments": [
      {
        "label": "Ingeniería",
        "items": [
          "Oficiales de Ingeniería del puente.",
          "Ingeniería principal.",
          "Reactor.",
          "Propulsión Warp e impulso.",
          "Sistemas energéticos.",
          "Sistemas vitales y estructurales.",
          "Equipos móviles de reparación.",
          "Control de daños y emergencias.",
          "Mantenimiento preventivo y correctivo.",
          "Talleres y repuestos técnicos.",
          "Investigación y desarrollo tecnológico.",
          "Personal de reserva."
        ]
      },
      {
        "label": "Gestión de Operaciones",
        "items": [
          "Oficiales OPS del puente.",
          "Dirección y gestión del megahangar.",
          "Operaciones de tierra.",
          "Carga y descarga.",
          "Atención y tránsito de pasajeros.",
          "Transportadores de personal y mercancías.",
          "Aprovisionamiento y almacenes.",
          "Distribución interna de recursos.",
          "Apoyo logístico a misiones.",
          "Personal de reserva."
        ]
      },
      {
        "label": "Seguridad",
        "items": [
          "Seguridad interior.",
          "Patrullas y vigilancia.",
          "Control de accesos.",
          "Protección de instalaciones.",
          "Equipos de intervención.",
          "Investigación de incidentes.",
          "Detención y custodia.",
          "Defensa frente a abordajes.",
          "Formación en seguridad."
        ]
      },
      {
        "label": "Táctica",
        "items": [
          "Jefatura de Táctica (1 plaza, teniente comandante mínimo).",
          "Oficiales de Táctica del puente (6 plazas compartidas).",
          "Relevos plenos y apoyo profesional (15 plazas, cinco por franja).",
          "Preparación y disponibilidad profesional de defensas y sistemas tácticos.",
          "Evaluación de situación, asesoramiento, alertas y misiones.",
          "Formación profesional en holocubiertas compartidas."
        ]
      },
      {
        "label": "Comunicaciones",
        "orientative": true,
        "items": [
          "Oficiales de Comunicaciones del puente.",
          "Comunicaciones internas.",
          "Comunicaciones externas.",
          "Comunicaciones subespaciales.",
          "Traducción e interpretación.",
          "Cifrado y seguridad de transmisiones.",
          "Comunicaciones de emergencia."
        ]
      }
    ]
  },
  {
    "id": "ciencias",
    "label": "Ciencias",
    "chiefTitle": "Jefe de Medicina",
    "chief": "Comandante Y",
    "departments": [
      {
        "label": "Ciencias",
        "orientative": true,
        "items": [
          "Oficiales de Ciencia del puente.",
          "Oficiales de Sensores del puente.",
          "Cartografía estelar.",
          "Astrofísica y astronomía.",
          "Astrobiología y xenobiología.",
          "Geología y planetología.",
          "Investigación de anomalías.",
          "Laboratorios científicos.",
          "Exploración planetaria.",
          "Investigación y descubrimientos científicos."
        ]
      },
      {
        "label": "Medicina",
        "orientative": true,
        "items": [
          "Enfermería principal.",
          "Medicina general.",
          "Cirugía.",
          "Enfermería y asistencia sanitaria.",
          "Medicina de urgencias.",
          "Diagnóstico médico.",
          "Investigación médica.",
          "Medicina preventiva.",
          "Psicología y psiquiatría.",
          "Asistencia sanitaria en misiones."
        ]
      },
      {
        "label": "Consejería",
        "pending": true,
        "items": []
      }
    ]
  },
  {
    "id": "defiant",
    "label": "Defiant",
    "kind": "special-project",
    "chiefTitle": "Mando directo del capitán",
    "chief": "Vicealmirante William Riker",
    "departments": [
      {
        "label": "Mando",
        "items": [
          "Comandante de la Defiant.",
          "Segundo al mando.",
          "Dirección operativa de la nave.",
          "Oficiales de mando del puente.",
          "Coordinación de departamentos.",
          "Gestión y supervisión de la tripulación.",
          "Cumplimiento de las órdenes del Capitán de la Enterprise.",
          "Evaluación del desempeño profesional.",
          "Preparación operativa de la nave."
        ]
      },
      {
        "label": "Control de vuelo y navegación (CONN)",
        "items": [
          "Oficiales CONN del puente.",
          "Pilotaje de la Defiant.",
          "Navegación estelar.",
          "Planificación de rutas.",
          "Maniobras tácticas y evasivas.",
          "Aproximación y atraque.",
          "Maniobras de salida y recuperación en la Enterprise.",
          "Coordinación con el control de vuelo de la Enterprise.",
          "Formación y entrenamiento de pilotos."
        ]
      },
      {
        "label": "Planificación y Control de Misiones",
        "items": [
          "Sala de Control de Misiones de la Defiant.",
          "Oficiales de planificación de misiones.",
          "Oficiales de control y seguimiento de misiones.",
          "Análisis de objetivos y amenazas.",
          "Evaluación de riesgos operativos.",
          "Preparación y planificación de operaciones.",
          "Coordinación del despliegue de la Defiant.",
          "Seguimiento de misiones en tiempo real.",
          "Coordinación con los Marines.",
          "Coordinación con los departamentos de la Enterprise.",
          "Planificación de contingencias, rescate y evacuación.",
          "Evaluación de resultados e informes posteriores a las misiones."
        ]
      },
      {
        "label": "Ingeniería",
        "items": [
          "Oficiales de Ingeniería del puente.",
          "Ingeniería principal de la Defiant.",
          "Reactor.",
          "Propulsión Warp e impulso.",
          "Sistemas energéticos.",
          "Sistemas vitales y estructurales.",
          "Sistemas informáticos y electrónicos.",
          "Mantenimiento preventivo y correctivo.",
          "Reparaciones de emergencia.",
          "Control de daños.",
          "Mantenimiento técnico de armamento y escudos.",
          "Preparación técnica previa a las misiones.",
          "Talleres, herramientas y repuestos técnicos.",
          "Coordinación con Ingeniería de la Enterprise."
        ]
      },
      {
        "label": "Táctica",
        "items": [
          "Oficiales de Táctica del puente.",
          "Sistemas de armamento.",
          "Sistemas defensivos y escudos.",
          "Sensores tácticos.",
          "Identificación y seguimiento de amenazas.",
          "Preparación para el combate.",
          "Operaciones de combate espacial.",
          "Protección y escolta de la Enterprise.",
          "Patrullaje e interceptación.",
          "Apoyo táctico a los Marines.",
          "Entrenamiento y simulaciones de combate.",
          "Evaluación de capacidades ofensivas y defensivas."
        ]
      },
      {
        "label": "Comunicaciones",
        "items": [
          "Oficiales de Comunicaciones del puente.",
          "Comunicaciones internas.",
          "Comunicaciones externas.",
          "Comunicaciones subespaciales.",
          "Comunicaciones tácticas.",
          "Comunicaciones cifradas y seguras.",
          "Enlace con la Enterprise.",
          "Enlace con la Sala de Control de Misiones.",
          "Comunicaciones con los Marines desplegados.",
          "Comunicaciones de emergencia.",
          "Traducción e interpretación.",
          "Gestión de transmisiones y señales de socorro."
        ]
      }
    ]
  },
  {
    "id": "marines",
    "label": "Marines",
    "kind": "special-project",
    "chiefTitle": "Mando directo del capitán",
    "chief": "Vicealmirante William Riker",
    "unitChief": "Comandante de los Marines",
    "departments": [
      {
        "label": "Mando",
        "items": [
          "Comandante de los Marines.",
          "Segundo al mando de los Marines.",
          "Dirección y coordinación de unidades.",
          "Gestión y supervisión del personal.",
          "Organización de equipos y escuadras.",
          "Evaluación del desempeño profesional.",
          "Disciplina y preparación operativa.",
          "Coordinación con el comandante de la Defiant.",
          "Cumplimiento de las órdenes del Capitán de la Enterprise."
        ],
        "unitChief": true
      },
      {
        "label": "Planificación de Operaciones",
        "items": [
          "Oficiales de planificación de operaciones.",
          "Diseño y preparación de misiones.",
          "Análisis de objetivos y riesgos.",
          "Coordinación con la Sala de Control de Misiones.",
          "Planificación de despliegues planetarios.",
          "Coordinación de operaciones conjuntas con la Defiant.",
          "Seguimiento de operaciones en curso.",
          "Planificación de evacuaciones y rescates.",
          "Coordinación del apoyo logístico y sanitario.",
          "Evaluación de resultados e informes de misión."
        ]
      },
      {
        "label": "Combate e Intervención",
        "items": [
          "Escuadras de combate.",
          "Equipos de intervención especial.",
          "Operaciones de desembarco planetario.",
          "Operaciones de abordaje.",
          "Defensa de la Enterprise frente a abordajes.",
          "Protección de personal en misiones.",
          "Rescate y evacuación en entornos hostiles.",
          "Protección de instalaciones estratégicas.",
          "Apoyo a operaciones de Seguridad.",
          "Operaciones de respuesta rápida."
        ]
      },
      {
        "label": "Reconocimiento e Inteligencia",
        "items": [
          "Equipos de reconocimiento.",
          "Exploración de zonas de operaciones.",
          "Recopilación de inteligencia.",
          "Análisis de amenazas.",
          "Vigilancia y observación.",
          "Evaluación del terreno.",
          "Análisis de capacidades hostiles.",
          "Interpretación de información táctica.",
          "Coordinación con los sensores de la Defiant y la Enterprise.",
          "Elaboración de informes de inteligencia."
        ]
      },
      {
        "label": "Armamento y Equipamiento Táctico",
        "items": [
          "Armería de los Marines.",
          "Gestión del armamento individual y colectivo.",
          "Equipamiento de protección personal.",
          "Uniformes y equipamiento táctico.",
          "Equipamiento de comunicaciones.",
          "Equipamiento de reconocimiento.",
          "Inspección y mantenimiento del material.",
          "Control de inventario y suministros.",
          "Preparación del equipamiento para misiones.",
          "Coordinación técnica con Ingeniería de la Enterprise."
        ]
      },
      {
        "label": "Formación y Entrenamiento",
        "items": [
          "Formación militar.",
          "Preparación física.",
          "Entrenamiento de combate.",
          "Formación en defensa personal.",
          "Entrenamiento con armamento.",
          "Simulaciones tácticas en holocubiertas.",
          "Entrenamiento de abordaje y desembarco.",
          "Formación en supervivencia.",
          "Primeros auxilios en operaciones.",
          "Ejercicios de coordinación de escuadras.",
          "Entrenamiento conjunto con la Defiant.",
          "Evaluación de competencias y preparación operativa."
        ]
      }
    ]
  }
];
function viewPositions(initial=''){
 const model=buildStaffModel(branchDepartments),all=[...model.slots.values()];
 const departments=[...new Set(all.map(s=>s.department))],ranks=[...new Set(all.map(s=>model.ranks[s.minRank]??s.minRank))];
 main.innerHTML='<h2>Puestos y requisitos</h2><p>'+all.length+' plazas únicas documentadas</p><div class="controls"><label>Buscar<input id="search" type="search" placeholder="Puesto, servicio o especialidad"></label><label>Departamento<select id="branch"><option value="">Todos</option>'+departments.map(d=>'<option>'+escape(d)+'</option>').join('')+'</select></label><label>Rango mínimo<select id="rank"><option value="">Todos</option>'+ranks.map(r=>'<option>'+escape(r)+'</option>').join('')+'</select></label></div><p id="results" role="status"></p><div id="position-list"></div>';
 const search=main.querySelector('#search'),dep=main.querySelector('#branch'),rank=main.querySelector('#rank'),list=main.querySelector('#position-list');let limit=50;
 if(departments.includes(decodeURIComponent(initial)))dep.value=decodeURIComponent(initial);
 function draw(){const q=normalize(search.value),found=all.filter(s=>(!dep.value||s.department===dep.value)&&(!rank.value||(model.ranks[s.minRank]??s.minRank)===rank.value)&&normalize([s.roleLabel,s.service,s.specialty,s.schedule].join(' ')).includes(q));main.querySelector('#results').textContent=found.length+' plazas encontradas';list.innerHTML='<div class="grid">'+found.slice(0,limit).map(s=>card(s.roleLabel,'<p>'+escape(s.department)+' · '+escape(s.service)+'</p><p>Rango mínimo: '+escape(model.ranks[s.minRank]??s.minRank)+'</p><p>'+escape(s.schedule)+'</p><a href="#dotacion/'+encodeURIComponent('slot-'+s.slotId)+'">Consultar expediente</a>')).join('')+'</div>'+(found.length>limit?'<button type="button" id="more-positions">Mostrar más</button>':'');list.querySelector('#more-positions')?.addEventListener('click',()=>{limit+=50;draw();});}
 for(const el of [search,dep,rank])el.addEventListener('input',()=>{limit=50;draw();});draw();
}
function viewTurns(){const model=buildStaffModel(branchDepartments),slots=[...model.slots.values()];main.innerHTML='<h2>Guardias y turnos</h2><p class="notice">Selecciona el día del ciclo y la hora de a bordo.</p><div class="grid">'+card('Alpha · Mañana','<span class="metric">08–16</span>')+card('Beta · Tarde','<span class="metric">16–00</span>')+card('Gamma · Noche','<span class="metric">00–08</span><p>Fecha civil siguiente al inicio del día operativo.</p>')+'</div><h3 style="margin-top:1rem">Consultar un momento del ciclo</h3><div class="controls"><label>Día civil relativo<select id="day">'+Array.from({length:7},(_,i)=>'<option value="'+(i+1)+'">D'+(i+1)+'</option>').join('')+'</select></label><label>Hora de a bordo<input id="hour" type="time" value="10:00"></label></div><div id="guard-result" aria-live="polite"></div><h3 style="margin-top:1.2rem">Cuadrante completo · 3×3</h3>'+table(['Día operativo','Alpha','Beta','Gamma','Saliente','Libres'],Array.from({length:6},(_,i)=>{const a=roster(i+1);return ['D'+(i+1),...['Alpha','Beta','Gamma','Saliente','Libre'].map(s=>a.filter(t=>t.state===s).map(t=>'Turno '+t.team).join(' / '))];}))+'<h3>Servicio General</h3><div class="grid">'+card('Alpha / Beta / Gamma','<p>Franjas fijas de ocho horas, cuando estén programadas.</p>')+card('Agenda propia','<p>Responsabilidades de dirección, supervisión y especialización. No pertenece necesariamente a un turno numerado.</p>')+card('Excepción ING-02','<p>Control de daños: cobertura ordinaria 24/7 por Servicio General fijo y descansos escalonados; no pertenece al 3×3. </p>')+'</div>';
 const day=document.querySelector('#day'),hour=document.querySelector('#hour');
 function render(){if(!hour.value){document.querySelector('#guard-result').textContent='Selecciona una hora.';return;}const [h,m]=hour.value.split(':').map(Number);const a=atCivil(Number(day.value),h*60+m);const people=roster(a.day);document.querySelector('#guard-result').innerHTML=card('Guardia teórica en ese momento','<span class="metric">'+a.guard+' · Turno '+a.team+'</span><p>Día operativo D'+(a.day===0?'0 (anterior a D1)':a.day)+'. Guardia programada.</p>')+'<div class="grid" style="margin-top:.8rem">'+people.map(t=>card('Turno '+t.team,'<p>'+t.state+(t.team===a.team?' · De guardia ahora':'')+'</p>')).join('')+'</div>';}
 const originalRender=render;
 function renderCensus(){originalRender();if(!hour.value)return;const [h,m]=hour.value.split(':').map(Number),a=atCivil(Number(day.value),h*60+m);const nominal=slots.filter(s=>s.scheduleKind==='Rotatorio 3×3'&&s.turn==='Turno '+a.team);const byDep=new Map();for(const s of nominal)byDep.set(s.department,(byDep.get(s.department)||0)+1);const bands=slots.filter(s=>s.scheduleKind!=='Rotatorio 3×3'&&s.band===a.guard);const civil='LMXJVSD'[(Number(day.value)-1)%7],tactical= bands.filter(s=>s.department==='Táctica'&&!s.restReference.split('/').includes(civil)).length;main.querySelector('#guard-result').insertAdjacentHTML('beforeend','<h3>Plazas rotatorias de la guardia nominal: '+nominal.length+'</h3>'+table(['Departamento','Plazas'],[...byDep])+'<p>Servicio General: '+bands.length+' plazas con franja '+a.guard+' (referencias documentales, no presencia efectiva ni descansos aplicados).</p><p>Táctica: '+tactical+' relevistas SG programados nominalmente (descanso civil aplicado), además del titular del puente.</p><p><a href="#dotacion/bridge-t'+a.team+'">Consultar oficiales del puente</a> · <a href="#puestos">Consultar puestos y turnos</a></p>');}
 day.addEventListener('change',renderCensus);hour.addEventListener('input',renderCensus);renderCensus();
}
let staffCleanup;
function viewStaff(initial,routeName='dotacion'){staffCleanup=mountStaff(main,branchDepartments,initial?decodeURIComponent(initial):undefined,routeName);}
function viewDepartments(){viewBranches();}
function viewCrew(initial){viewStaff(initial,'tripulacion');}
const views={inicio:viewHome,mando:viewCommand,ramas:viewBranches,departamentos:viewDepartments,puestos:viewPositions,turnos:viewTurns,dotacion:viewStaff,tripulacion:viewCrew};
function setMenu(open){nav.classList.toggle('is-open',open);menu.setAttribute('aria-expanded',String(open));menu.setAttribute('aria-label',open?'Cerrar menú':'Abrir menú');}
menu.addEventListener('click',()=>setMenu(menu.getAttribute('aria-expanded')!=='true'));
nav.addEventListener('click',e=>{if(e.target.closest('a'))setMenu(false);});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&menu.getAttribute('aria-expanded')==='true'){setMenu(false);menu.focus();}});
document.querySelector('.skip').addEventListener('click',e=>{e.preventDefault();main.focus();});
function route(){staffCleanup?.();staffCleanup=undefined;sceneGeneration++;sceneCleanup?.();sceneCleanup=undefined;const [name,arg]=location.hash.slice(1).split('/');const key=Object.hasOwn(views,name)?name:'inicio';document.querySelectorAll('nav a').forEach(a=>{if(a.hash==='#'+key)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});setMenu(false);main.classList.toggle('home',key==='inicio');views[key](arg);if(key!=='inicio')main.focus({preventScroll:true});}
try{const response=await fetch('data/catalogue.json');if(!response.ok)throw new Error('HTTP '+response.status);data=await response.json();}catch(e){console.error(e);}
window.addEventListener('hashchange',route);route();
