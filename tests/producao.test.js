import test from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { argumentosMontagem, caminhoRelativo, criarManifesto, criarProjeto, diagnosticar, montar, planejar, validar, verificarMidia } from '../producao/infra.js';

const projeto = () => JSON.parse(readFileSync(new URL('../exemplos/producao/projeto.json', import.meta.url), 'utf8'));
test('valida projeto e mantém escolha independente por cena', () => {
  const p = projeto();
  assert.deepEqual(validar(p), []);
  const plano = planejar(p);
  assert.equal(plano.duracao, 10);
  assert.deepEqual(plano.cenas.map(c => [c.inicio,c.fim]), [[0,4],[4,10]]);
  assert.notEqual(plano.cenas[0].ferramenta, plano.cenas[1].ferramenta);
});
test('rejeita IDs repetidos, cenas sem objetivo e caminhos de escape', () => {
  const p = projeto(); p.cenas[1].id = p.cenas[0].id;
  p.cenas[1].arquivo = 'cenas/../segredo.mp4'; p.cenas[1].objetivo = '';
  assert.equal(validar(p).length, 3);
  for (const path of ['/tmp/a.mp4', 'C:\\a', '../a', 'a/../b', 'a//b']) assert.equal(caminhoRelativo(path), false);
  assert.equal(caminhoRelativo('cenas/minha cena.mp4'), true);
});
test('novo cria somente estrutura sem estilo fixo nem mídia', () => {
  const base = mkdtempSync(join(tmpdir(),'av-'));
  try {
    const dir = join(base,'projeto');
    const p = criarProjeto(dir, 'projeto');
    assert.deepEqual(p, criarManifesto('projeto'));
    assert.equal(p.direcao, '');
    assert.deepEqual(p.cenas, []);
    assert.throws(() => criarProjeto(dir,'projeto'), /já existe/);
  } finally { rmSync(base,{recursive:true,force:true}); }
});
test('diagnóstico distingue requisitos de montagem e opcionais', () => {
  const d = diagnosticar((cmd) => { if (cmd === 'python3') throw Error('ausente'); return 'v1\n'; });
  assert.equal(d.find(f => f.nome === 'Python').disponivel, false);
  assert.equal(d.find(f => f.nome === 'Python').base, false);
  assert.ok(d.filter(f=>f.base).every(f=>f.disponivel));
});
test('render sem aprovação falha antes de chamar FFmpeg', () => {
  assert.throws(() => montar('/inexistente', projeto(), false, () => assert.fail()), /aprovação explícita/);
});
test('gera argumentos de montagem sem execução ou shell', () => {
  const p = projeto();
  const a = argumentosMontagem({plano:planejar(p),clips:['/a.mp4','/b.mp4']}, '/out.mp4');
  assert.ok(a.includes('-n')); assert.ok(a.includes('-an')); assert.ok(a.includes('/out.mp4'));
  assert.match(a[a.indexOf('-filter_complex')+1], /concat=n=2:v=1:a=0/);
  p.audio = { modo: 'faixa-final',arquivo:'audio/final.wav' };
  const b = argumentosMontagem({plano:planejar(p),clips:['/a.mp4','/b.mp4'],faixa:'/faixa.wav'}, '/out.mp4');
  assert.ok(b.includes('2:a:0'));
  p.audio = { modo:'cenas' };
  const c = argumentosMontagem({plano:planejar(p),clips:['/a.mp4','/b.mp4']}, '/out.mp4');
  assert.ok(c.includes('[a]'));
});
test('QA identifica diferenças de resolução, duração e áudio', () => {
  const f = projeto().formato;
  const m = {format:{duration:'10.02'},streams:[{codec_type:'video',width:1920,height:1080,avg_frame_rate:'30/1'}]};
  assert.deepEqual(verificarMidia(m,f,10,false),[]);
  assert.equal(verificarMidia(m,{...f,largura:1280},12,true).length,3);
});
