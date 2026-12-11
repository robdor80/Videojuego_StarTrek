import assert from 'node:assert/strict';
import {roster,atCivil} from '../web/assets/js/roster.mjs';
const expected=[[1,2,3],[6,1,2],[5,6,1],[4,5,6],[3,4,5],[2,3,4]];
for(let d=1;d<=6;d++){assert.deepEqual(['Alpha','Beta','Gamma'].map(s=>roster(d).find(x=>x.state===s).team),expected[d-1]);assert.deepEqual(roster(d+6),roster(d));}
assert.equal(atCivil(2,0).team,3);assert.equal(atCivil(2,479).team,3);assert.equal(atCivil(2,480).team,6);assert.equal(atCivil(2,960).team,1);assert.equal(atCivil(1,0).day,0);
console.log('17 assertions passed');
