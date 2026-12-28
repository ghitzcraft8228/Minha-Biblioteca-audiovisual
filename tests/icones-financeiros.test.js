import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync,readdirSync } from 'node:fs';
import { ids, iconeSvg } from '../componentes/elementos-financeiros/variantes/ilustrados/index.js';
const base = new URL('../componentes/elementos-financeiros/variantes/ilustrados/assets/',import.meta.url);
test('somente os nove ícones selecionados, com SVG idêntico ao gerador',()=>{
  assert.equal(ids.length,9);
  assert.deepEqual(readdirSync(base).sort(),ids.map(id=>id+'.svg').sort());
  for(const id of ids){
    assert.equal(readFileSync(new URL(id+'.svg',base),'utf8'),iconeSvg(id,id==='pote-reserva'?{quantidade:4}:{}));
    assert.match(iconeSvg(id),/viewBox="-64 -64 128 128"/);
  }
});
test('valores, quantidades e cores podem ser personalizados',()=>{
  assert.match(iconeSvg('nota',{valor:'300'}),/>300<\/text>/);
  assert.match(iconeSvg('carteira',{valor:'2170'}),/>2170<\/text>/);
  assert.equal((iconeSvg('pilha-moedas',{quantidade:3}).match(/data-parte="moeda-\d+"/g)||[]).length,3);
  assert.doesNotMatch(iconeSvg('pote-reserva',{quantidade:0}),/data-parte="saldo"/);
  assert.match(iconeSvg('banco',{cores:{verde:'#123456'}}),/#123456/);
});
test('estados e dados inválidos',()=>{
  assert.match(iconeSvg('banco-falencia'),/data-parte="rachadura"/);
  assert.doesNotMatch(iconeSvg('banco'),/data-parte="rachadura"/);
  assert.match(iconeSvg('nota',{valor:'<x>'}),/&lt;x&gt;/);
  assert.throws(()=>iconeSvg('loja'));
  assert.throws(()=>iconeSvg('governo'));
  assert.throws(()=>iconeSvg('moeda',{quantidade:-1}));
  assert.throws(()=>iconeSvg('moeda',{cores:{ouro:'url(bad)'}}));
});
