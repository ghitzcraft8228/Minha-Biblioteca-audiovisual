import {test} from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {contrastRatio,checkTextContrast,compareSemanticColors} from '../componentes/direcao-de-arte/index.js';
const profile=JSON.parse(readFileSync(new URL('../componentes/direcao-de-arte/perfil-piano.json',import.meta.url),'utf8'));
test('contraste sólido: extremos, simetria e entradas inválidas',()=>{
  assert.equal(contrastRatio('#ffffff','#000000'),21);
  assert.equal(contrastRatio('#123456','#123456'),1);
  assert.equal(contrastRatio('#123456','#abcdef'),contrastRatio('#abcdef','#123456'));
  assert.throws(()=>contrastRatio('white','#123456'),TypeError);
});
test('pares do perfil de exemplo passam o alvo interno e contraste fraco é sinalizado',()=>{
  assert.ok(checkTextContrast(profile.textPairs).every(x=>x.ok));
  assert.equal(checkTextContrast([{name:'fraco',foreground:'#888888',background:'#999999'}])[0].ok,false);
  assert.throws(()=>checkTextContrast([],{target:30}),RangeError);
});
test('cores semânticas consistentes permitem papéis omitidos e detectam trocas',()=>{
  const base=profile.semanticColors;
  assert.deepEqual(compareSemanticColors(base,{left:base.left.toUpperCase()}),[]);
  const bad=compareSemanticColors(base,{left:base.right,right:base.left});
  assert.deepEqual(bad.map(x=>x.role),['left','right']);
});
