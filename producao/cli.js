import { basename, resolve } from 'node:path';
import { criarProjeto, diagnosticar, exigirValido, lerProjeto, montar, planejar, prepararMontagem, sondar, verificarMidia } from './infra.js';

const [cmd, dir, ...flags] = process.argv.slice(2);
const print = v => console.log(JSON.stringify(v, null, 2));
try {
  if (cmd === 'doctor') {
    const d = diagnosticar(); print(d);
    if (d.some(f => f.base && !f.disponivel)) process.exitCode = 1;
  } else if (cmd === 'novo' && dir) {
    criarProjeto(dir, basename(resolve(dir)));
    console.log('Projeto criado. Preencha o manifesto e aprove as etapas antes de renderizar.');
  } else if (dir && ['validar', 'planejar', 'preflight', 'render', 'verificar'].includes(cmd)) {
    const p = lerProjeto(dir);
    exigirValido(p);
    if (cmd === 'validar') console.log('Manifesto válido (não confirma mídias nem qualidade artística).');
    if (cmd === 'planejar') print(planejar(p));
    if (cmd === 'preflight') { prepararMontagem(dir, p); console.log('Clipe(s) e faixa compatíveis. Nenhuma renderização realizada.'); }
    if (cmd === 'render') console.log('Exportação verificada tecnicamente: ' + montar(dir, p, flags.includes('--aprovado')));
    if (cmd === 'verificar') {
      const plano = planejar(p);
      const erros = verificarMidia(sondar(resolve(dir, plano.saida)), p.formato, plano.duracao, p.audio.modo !== 'sem-audio');
      print({ erros, revisaoHumana: ['Sincronização e pronúncia', 'Legibilidade e enquadramento', 'Correção conceitual', 'Direção de arte', 'Continuidade e áudio'] });
      if (erros.length) process.exitCode = 1;
    }
  } else {
    console.log('npm run producao -- doctor | novo <pasta-nova> | validar <pasta> | planejar <pasta> | preflight <pasta> | verificar <pasta> | render <pasta> --aprovado');
    if (cmd) process.exitCode = 1;
  }
} catch (e) { console.error(e.message); process.exitCode = 1; }
