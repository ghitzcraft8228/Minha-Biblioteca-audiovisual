import test from 'node:test';
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
const lines=execFileSync(process.execPath,[fileURLToPath(new URL('./pulso.mjs',import.meta.url))],{encoding:'utf8'}).trim().split('\n');
assert.equal(lines.length,2);
for(const [i,bpm] of [139,90].entries()){
 test('Levada de mesa a '+bpm+' BPM',()=>{
  const events=JSON.parse(lines[i]);
  assert.equal(events.length,66);
  for(const e of events) assert.ok(Math.abs(e.start-e.beat*60/bpm)<1e-8);
  for(let bar=0;bar<8;bar++){
   const hits=piece=>events.filter(e=>e.piece===piece && Math.floor(e.beat/4)===bar).map(e=>e.beat%4);
   assert.deepEqual(hits('kick'),bar===1?[]:[0,bpm===139?2:1.5]);
   assert.deepEqual(hits('snare'),bar===0||bar>=3?[1,3]:[]);
   assert.deepEqual(hits('hihat'),bar===0||bar>=4?[0,.5,1,1.5,2,2.5,3,3.5]:[]);
  }
 });
}
