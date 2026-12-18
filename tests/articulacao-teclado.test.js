import {test} from 'node:test';
import assert from 'node:assert/strict';
import {keyboardState,keyboardArticulation} from '../componentes/instrumentos/teclado/index.js';
import {frame,draw} from '../componentes/instrumentos/teclado/variantes/notas-caindo/index.js';
import {rollByHand} from '../componentes/instrumentos/teclado/variantes/rolagem-por-mao/index.js';
const n=(start,duration=.5,midi=60,hand='right')=>({start,duration,midi,hand});
const repeated=[n(0),n(.5),n(1)];
const state=(notes,t,midi=60)=>keyboardArticulation(notes,t).find(a=>a.midi===midi);
test('repetições contíguas recuam o brilho sem alterar a atividade musical',()=>{
  assert.equal(state(repeated,.40).intensity,1);
  assert.ok(state(repeated,.47).intensity<.5);
  assert.equal(keyboardState(repeated,.47)[0].midi,60);
  const next=state(repeated,.5);
  assert.equal(next.intensity,1); assert.equal(next.pulse,1); assert.equal(next.attackTime,.5);
  assert.equal(next.repeated,true);
  assert.equal(frame(repeated,.5).bars.filter(b=>b.start===.5)[0].bottom,1);
  assert.deepEqual(keyboardState(repeated,.5),keyboardState(repeated,.47));
  assert.deepEqual(keyboardArticulation(repeated,1.5),[]);
});
test('repetições rápidas usam pulso sem escurecer',()=>{
  const e=[n(0,.1),n(.1,.1),n(.2,.1)];
  assert.equal(state(e,.09).intensity,1);
  assert.equal(state(e,.09).pulse,0);
  assert.equal(state(e,.1).pulse,1);
  assert.equal(state(e,.2).pulse,1);
});
test('notas sustentadas e pausas reais não inventam ataques',()=>{
  const e=[n(0,1),n(1.4,.3)];
  assert.equal(state(e,.8).intensity,1);
  assert.equal(state(e,.8).pulse,0);
  assert.equal(state(e,1.2),undefined);
  assert.equal(state(e,1.4).repeated,false);
});
test('ataques simultâneos e notas de outra mão preservam identidade e duração',()=>{
  const e=[n(0,1,48,'left'),n(0,.5),n(0,.5,60,'left'),n(.5,.5)];
  assert.equal(keyboardArticulation(e,.47).length,2);
  assert.equal(state(e,.47,48).intensity,1);
  assert.equal(state(e,0).repeated,false);
  assert.equal(state(e,.5).repeated,true);
  assert.deepEqual(keyboardArticulation(e,.47),keyboardArticulation([...e].reverse(),.47));
});
test('cálculo independe da ordem dos quadros e guia não acende tecla',()=>{
  const e=[...repeated,n(0,1.5,60,'guide')];
  const a=rollByHand(e,.47);
  rollByHand(e,1.1);
  assert.deepEqual(rollByHand(e,.47).articulation,a.articulation);
  assert.deepEqual(a.articulation,keyboardArticulation(repeated,.47));
  assert.equal(a.guide.length,1);
});
test('o desenho aplica o recuo e o pulso ao brilho da tecla',()=>{
  const fills=[];
  const gradient={addColorStop(){}};
  let alpha=1; const stack=[];
  const ctx=new Proxy({canvas:{width:1600,height:900},save(){stack.push(alpha)},restore(){alpha=stack.pop()},createLinearGradient(){return gradient},createRadialGradient(){return gradient},fill(){fills.push([this.fillStyle,alpha])}},{
    get(target,key){if(key==='globalAlpha')return alpha;return target[key]??(()=>{});},
    set(target,key,value){if(key==='globalAlpha')alpha=value;else target[key]=value;return true;}
  });
  draw(ctx,repeated,.47);
  assert.ok(fills.some(([color,opacity])=>color==='#bfcce2'&&opacity>.5));
  fills.length=0;
  draw(ctx,repeated,.5);
  assert.ok(fills.some(([color,opacity])=>color==='#ffffff'&&opacity===.65));
});
