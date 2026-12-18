import {test} from 'node:test';
import assert from 'node:assert/strict';
import {curves, easedProgress, easeInOut, motionAt, motionPresets, resolveMotionCurve, impactAt} from '../componentes/motion-graphics/index.js';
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
