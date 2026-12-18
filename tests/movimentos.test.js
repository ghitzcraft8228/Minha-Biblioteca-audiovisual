import {test} from 'node:test';
import assert from 'node:assert/strict';
import {curves, easedProgress, easeInOut, motionAt, motionPresets, resolveMotionCurve, impactAt, staggerAt, enterHoldExitAt} from '../componentes/motion-graphics/index.js';
import {crossfade} from '../componentes/transicoes/index.js';

test('todas as curvas mantêm extremos, intervalo e monotonicidade', () => {
  for (const [name, fn] of Object.entries(curves)) {
    assert.equal(fn(0), 0, name);
    assert.equal(fn(1), 1, name);
    let previous = 0;
    for (let i=0; i<=100; i++) {
      const v=fn(i/100);
      assert.ok(v >= previous && v <= 1, name);
      previous=v;
    }
    for (const invalid of [-.1,1.1,NaN,Infinity]) assert.throws(()=>fn(invalid), RangeError);
  }
  assert.equal(easeInOut(.25), .15625); // curva original
});

test('aceleração, desaceleração e intensidade são distinguíveis', () => {
  assert.equal(easedProgress(.5,'linear'), .5);
  assert.equal(easedProgress(.5,'ease-in'), .25);
  assert.equal(easedProgress(.5,'ease-out'), .75);
  assert.equal(easedProgress(.5,'ease-in',0), .5);
  assert.equal(easedProgress(.5,'ease-in',.5), .375);
  assert.throws(()=>easedProgress(.5,'ease-in',1.1), RangeError);
  assert.throws(()=>easedProgress(.5,'toString'), RangeError);
});

test('presets de entradas, saídas e câmera selecionam curvas automaticamente', () => {
  assert.equal(resolveMotionCurve('title-in'), 'ease-out');
  assert.equal(resolveMotionCurve('title-out'), 'ease-in');
  assert.equal(resolveMotionCurve('camera'), 'ease-in-out');
  assert.equal(resolveMotionCurve('fall'), 'ease-in');
  assert.equal(resolveMotionCurve('object-move','linear'), 'linear');
  assert.throws(()=>resolveMotionCurve('unknown'), RangeError);
  assert.throws(()=>resolveMotionCurve('camera','unknown'), RangeError);
});

test('elementos que representam o tempo mantêm velocidade constante', () => {
  for (const [name,spec] of Object.entries(motionPresets).filter(([,s])=>s.timeLocked)) {
    const options={preset:name,start:2,duration:4,from:0,to:120};
    assert.equal(motionAt(2,options),0);
    assert.equal(motionAt(3,options),30);
    assert.equal(motionAt(4,options),60);
    assert.equal(motionAt(6,options),120);
    assert.throws(()=>motionAt(3,{...options,curve:'ease-in-out'}),RangeError);
    assert.equal(motionAt(3,{...options,strength:.5}),30);
  }
});

test('movimento é determinístico, limitado e mantém os tempos de início e fim', () => {
  const opts={preset:'title-in',start:2,duration:2,from:0,to:100};
  assert.equal(motionAt(1,opts),0);
  assert.equal(motionAt(2,opts),0);
  assert.equal(motionAt(3,opts),75);
  assert.equal(motionAt(4,opts),100);
  assert.equal(motionAt(5,opts),100);
  assert.equal(motionAt(3,opts),75);
  assert.equal(motionAt(3,{...opts,from:100,to:0}),25);
  assert.throws(()=>motionAt(3,{...opts,duration:0}),RangeError);
  assert.throws(()=>motionAt(3,{...opts,to:NaN}),RangeError);
});

test('golpe converge para o contato no exato ataque musical e retorna', () => {
  for (const bpm of [60,90,120]) {
    const beat=60/bpm;
    const time=3*beat;
    const opts={impactTime:time,approachDuration:beat/4,recoveryDuration:beat/4,rest:50,contact:0};
    assert.equal(impactAt(time-beat,opts),50);
    assert.equal(impactAt(time,opts),0);
    assert.ok(impactAt(time-beat/8,opts)>0);
    assert.ok(impactAt(time+beat/8,opts)>0);
    assert.equal(impactAt(time+beat,opts),50);
  }
  assert.throws(()=>impactAt(0,{impactTime:0,approachDuration:0,recoveryDuration:1,rest:50,contact:0}),RangeError);
});

test('transição existente mantém os mesmos valores', () => {
  assert.deepEqual(crossfade(0.5,0,2),{outgoing:0.84375,incoming:0.15625});
  assert.deepEqual(crossfade(2,0,2),{outgoing:0,incoming:1});
});

test('stagger escalona entradas sem alterar suas curvas ou durações', () => {
  const opts={start:1,duration:.5,from:0,to:100,interval:.25};
  assert.equal(staggerAt(1.25,{...opts,index:0}),75);
  assert.equal(staggerAt(1.25,{...opts,index:1}),0);
  assert.equal(staggerAt(1.75,{...opts,index:1}),100);
  assert.equal(staggerAt(2,{...opts,index:2}),100);
  assert.equal(staggerAt(1.25,{...opts,index:8,interval:0}),75);
});
test('stagger rejeita deslocamento de relógio musical e parâmetros inválidos', () => {
  const opts={duration:1,from:0,to:1};
  for (const [name,spec] of Object.entries(motionPresets)) {
    if (spec.timeLocked) assert.throws(()=>staggerAt(.5,{...opts,preset:name,index:1}),RangeError);
  }
  for (const index of [-1,.5,NaN]) assert.throws(()=>staggerAt(.5,{...opts,index}),RangeError);
  assert.throws(()=>staggerAt(.5,{...opts,interval:-.1}),RangeError);
});
test('hold mantém a informação imóvel até a saída programada', () => {
  const opts={start:1,enterDuration:.5,holdDuration:2,exitDuration:.5,from:0,to:100,exitTo:-20};
  assert.equal(enterHoldExitAt(0,opts),0);
  assert.equal(enterHoldExitAt(1.25,opts),75);
  for (const t of [1.5,2,2.5,3,3.5]) assert.equal(enterHoldExitAt(t,opts),100);
  assert.equal(enterHoldExitAt(3.75,opts),70);
  assert.equal(enterHoldExitAt(4,opts),-20);
  assert.equal(enterHoldExitAt(5,opts),-20);
  assert.equal(enterHoldExitAt(2,opts),100);
});
test('hold zero é permitido; durações inválidas não são', () => {
  const opts={start:0,enterDuration:.5,holdDuration:0,exitDuration:.5,from:0,to:1};
  assert.equal(enterHoldExitAt(.5,opts),1);
  assert.equal(enterHoldExitAt(1,opts),0);
  assert.throws(()=>enterHoldExitAt(.7,{...opts,holdDuration:-1}),RangeError);
  assert.throws(()=>enterHoldExitAt(.7,{...opts,exitDuration:0}),RangeError);
  assert.throws(()=>enterHoldExitAt(.7,{...opts,enterDuration:0}),RangeError);
});
