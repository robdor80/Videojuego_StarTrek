import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const d=JSON.parse(readFileSync(new URL('../web/data/catalogue.json',import.meta.url),'utf8'));
const ids=a=>new Set(a.map(x=>x.id));
for(const a of [d.branches,d.units,d.positions,d.staffingPools])assert.equal(ids(a).size,a.length,'Unique IDs');
const b=ids(d.branches),u=ids(d.units),p=ids(d.positions);
function noCycle(items,field){const map=new Map(items.map(x=>[x.id,x]));for(const x of items){const seen=new Set();let c=x;while(c){assert(!seen.has(c.id),'Cycle: '+c.id);seen.add(c.id);if(c[field]==null)break;assert(map.has(c[field]),'Missing parent: '+c[field]);c=map.get(c[field]);}}}
noCycle(d.units,'parentUnitId');noCycle(d.positions,'reportsToPositionId');
for(const x of d.units){assert(x.branchId===null||b.has(x.branchId));assert(x.headPositionId===null||p.has(x.headPositionId));}
for(const x of d.positions){assert(u.has(x.unitId));assert(x.branchId===null||b.has(x.branchId));for(const r of x.relations||[])assert(p.has(r.targetId));assert(x.sources.length);assert(x.sources.every(s=>s.revision===d.source.revision));}
const poolPositions=new Set();
for(const x of d.staffingPools){assert(u.has(x.ownerUnitId));for(const id of x.positionIds){assert(p.has(id));assert(!poolPositions.has(id),'Overlapping pool: '+id);poolPositions.add(id);}for(const field of ['teamCount','personsPerTeam','simultaneousCount','rosterCount'])assert(x[field]===null||(Number.isInteger(x[field])&&x[field]>=0),field);}
if(d.catalogueVersion==='0.1.0'){assert.equal(d.positions.length,8);assert.equal(d.staffingPools[0].rosterCount,48);assert.equal(d.staffingPools[0].teamCount*d.staffingPools[0].personsPerTeam,48);assert.equal(d.status,'partial');}
console.log('Catalogue integrity passed');
