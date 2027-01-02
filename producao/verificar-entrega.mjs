// Compara uma entrega HTTP própria com a exportação local. Nenhum arquivo é enviado.
import {createHash} from 'node:crypto';
import {open} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';

async function resumo(stream) {
  const hash = createHash('sha256');
  let bytes = 0;
  for await (const chunk of stream) {
    bytes += chunk.length;
    hash.update(chunk);
  }
  return {bytes, sha256: hash.digest('hex')};
}

export async function verificarEntrega(arquivo, baixar, reproduzir) {
  const local = await open(arquivo, 'r');
  try {
    const {size} = await local.stat();
    assert.ok(size > 0, 'Exportação vazia');
    const esperado = await resumo(local.createReadStream({autoClose: false}));
    const resposta = await fetch(baixar, {redirect: 'error', cache: 'no-store'});
    try {
      assert.equal(resposta.status, 200, 'Download indisponível');
      assert.match(resposta.headers.get('content-disposition') || '', /^attachment(?:;|$)/i, 'O servidor não oferece o arquivo para salvar');
      assert.equal(Number(resposta.headers.get('content-length')), size, 'Tamanho incorreto no download');
      assert.deepEqual(await resumo(resposta.body), esperado, 'Versão incorreta ou download incompleto');
    } finally {
      if (!resposta.bodyUsed) await resposta.body?.cancel();
    }
    if (reproduzir) {
      const n = Math.min(size, 1024);
      for (const inicio of [0, size - n]) {
        const fim = inicio + n - 1;
        const r = await fetch(reproduzir, {redirect: 'error', headers: {Range: 'bytes='+inicio+'-'+fim}});
        try {
          assert.equal(r.status, 206, 'O vídeo não aceita a busca por intervalo');
          assert.match(r.headers.get('content-type') || '', /^video\/mp4(?:;|$)/i, 'Tipo de vídeo incorreto');
          assert.equal(r.headers.get('content-range'), 'bytes '+inicio+'-'+fim+'/'+size);
          const trecho = Buffer.alloc(n);
          await local.read(trecho, 0, n, inicio);
          assert.ok(trecho.equals(Buffer.from(await r.arrayBuffer())), 'O vídeo servido diverge da exportação');
        } finally {
          if (!r.bodyUsed) await r.body?.cancel();
        }
      }
    }
    return esperado;
  } finally {
    await local.close();
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [arquivo, baixar, reproduzir] = process.argv.slice(2);
  if (!arquivo || !baixar) {
    console.error('Uso: node producao/verificar-entrega.mjs ARQUIVO URL_DOWNLOAD [URL_MP4]');
    process.exitCode = 2;
  } else {
    try {
      const resultado = await verificarEntrega(arquivo, baixar, reproduzir);
      console.log('Download conferido.', resultado.bytes, 'bytes. SHA-256', resultado.sha256);
    } catch (erro) {
      console.error('Entrega não verificada.', erro.message);
      process.exitCode = 1;
    }
  }
}
