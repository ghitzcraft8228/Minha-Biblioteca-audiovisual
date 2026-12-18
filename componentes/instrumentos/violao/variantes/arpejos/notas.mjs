import {guitarState} from '../../index.js';
import {beatsToSeconds} from '../../../../../nucleo/tempo.js';
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
const seq=JSON.parse(readFileSync(process.argv[2] || new URL('./exemplo.json',import.meta.url)));
assert.equal(seq.length,32);
const events=seq.map(([string,fret],i)=>({string,fret,start:beatsToSeconds(i/2,90),duration:1/3}));
const notes=events.map(e=>{
  assert.ok(e.fret>=9 && e.fret<=14,'Enquadramento das casas 9 a 14');
  return guitarState([e],e.start)[0];
});
assert.equal(Math.round(events.at(-1).start*30),310);
console.log(JSON.stringify(notes));
