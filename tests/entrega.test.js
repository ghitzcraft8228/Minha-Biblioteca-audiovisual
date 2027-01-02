import test from 'node:test';
import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {verificarEntrega} from '../producao/verificar-entrega.mjs';

test('A entrega deve usar a revisão correta mesmo quando o tamanho é igual', async t => {
  const arquivo = new URL('./entrega.test.js', import.meta.url);
  const dados = await readFile(arquivo);
  const antiga = Buffer.from(dados);
  antiga[0] ^= 1;
  const server = createServer((req, res) => {
    if (req.url === '/abrir' && req.headers.range) {
      const [a,b] = req.headers.range.slice(6).split('-').map(Number);
      res.writeHead(206, {'Content-Type':'video/mp4', 'Content-Range': 'bytes '+a+'-'+b+'/'+dados.length});
      return res.end(dados.subarray(a,b+1));
    }
    if (req.url === '/login') return res.end('Entre na sua conta');
    res.setHeader('Content-Disposition', 'attachment; filename="aula.mp4"');
    res.end(req.url === '/antiga' ? antiga : dados);
  });
  await new Promise((resolve, reject) => server.on('error', reject).listen(0, '127.0.0.1', resolve));
  t.after(() => server.close());
  const base = 'http://127.0.0.1:'+server.address().port;
  assert.equal((await verificarEntrega(arquivo, base+'/baixar', base+'/abrir')).bytes, dados.length);
  await assert.rejects(verificarEntrega(arquivo, base+'/antiga'), /Versão incorreta/);
  await assert.rejects(verificarEntrega(arquivo, base+'/login'), /para salvar/);
  await assert.rejects(verificarEntrega(arquivo, base+'/baixar', base+'/sem-intervalo'), /intervalo/);
});
