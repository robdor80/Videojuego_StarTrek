import {readFileSync,writeFileSync} from 'node:fs';
const root=new URL('../web/',import.meta.url),read=p=>readFileSync(new URL(p,root),'utf8');
const m=JSON.parse(read('data/plazas/manifest.json')),aliases=JSON.parse(read('data/plazas/legacy-ids.json'));
const files=m.files.map(f=>({...f,content:read('data/plazas/'+f.name)}));
const output='/* Generated from data/plazas/manifest.json. Do not edit by hand. */\nexport const catalogues='+JSON.stringify(files)+';\nexport const legacyIds='+JSON.stringify(aliases)+';\nexport const catalogueExpected='+JSON.stringify({unique:m.expectedUnique,duplicates:m.expectedDuplicates})+';\nexport const closedDepartments='+JSON.stringify(m.closedDepartments??[])+';\nexport const organicSupervisorRefs='+JSON.stringify(m.organicSupervisorRefs??{})+';\n';
const target=new URL('assets/js/plaza-data.mjs',root);
if(process.argv.includes('--check')){if(readFileSync(target,'utf8')!==output)throw Error('Regenerar catálogo de plazas');}else writeFileSync(target,output);
