export const fields=['plaza_id','nombre','rango','rango_minimo_para_su_puesto','division','departamento','servicio','puesto','especialidad','regimen','turno','franja','equipo_ref','responsable_ref','perfil_objetivo','descanso_referencia','bloque_origen','historial'];
export function parseCSV(text){
 const rows=[];let row=[],cell='',quoted=false;
 const end=()=>{row.push(cell);cell='';if(row.some(v=>v!==''))rows.push(row);row=[];};
 text=text.replace(/^\uFEFF/,'');
 for(let i=0;i<text.length;i++){const c=text[i];if(quoted){if(c==='"'){if(text[i+1]==='"'){cell+='"';i++;}else quoted=false;}else cell+=c;}else if(c==='"'&&cell==='')quoted=true;else if(c===','){row.push(cell);cell='';}else if(c==='\n'||c==='\r'){if(c==='\r'&&text[i+1]==='\n')i++;end();}else cell+=c;}
 if(quoted)throw Error('CSV: comillas sin cerrar');if(row.length||cell)end();
 if(JSON.stringify(rows.shift())!==JSON.stringify(fields))throw Error('CSV: cabecera incompatible');
 return rows.map(a=>{if(a.length!==fields.length||!a[0])throw Error('CSV: fila inválida');return Object.fromEntries(fields.map((k,i)=>[k,a[i]]));});
}
export function mergeCatalogues(files){
 const byId=new Map(),counts={},duplicates=[];
 for(const file of files){const rows=parseCSV(file.content),local=new Set();counts[file.name]=rows.length;if(file.rows!=null&&rows.length!==file.rows)throw Error('CSV: total incorrecto '+file.name);
 for(const r of rows){const id=r.plaza_id;if(local.has(id))throw Error('CSV: duplicado interno '+id);local.add(id);const previous=byId.get(id);
 if(previous){if(fields.some(k=>previous[k]!==r[k]))throw Error('CSV: conflicto '+id);duplicates.push(id);previous.catalogues.push(file.name);}
 else byId.set(id,{...r,catalogues:[file.name],source:file.source});}}
 for(const r of byId.values()){const seen=new Set([r.plaza_id]);let next=r.responsable_ref;while(next){if(seen.has(next))throw Error('CSV: ciclo '+next);seen.add(next);if(!byId.has(next))throw Error('CSV: responsable no localizado '+next);next=byId.get(next).responsable_ref;}}
 return {rows:[...byId.values()],counts,duplicates};
}
