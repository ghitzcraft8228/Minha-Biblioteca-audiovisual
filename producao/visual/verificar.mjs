import assert from 'node:assert/strict';
import {dirname, resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {build} from 'esbuild';
import {chromium} from 'playwright';

const pasta = dirname(fileURLToPath(import.meta.url));
const testarRemotion = process.argv.includes('--remotion');
const executavel = process.env.CHROMIUM_PATH || undefined;
const browser = await chromium.launch({executablePath: executavel});

async function carregar(page, codigo, diretorio) {
  const resultado = await build({
    stdin: {contents: codigo, resolveDir: diretorio},
    bundle: true,
    write: false,
    format: 'iife',
  });
  await page.addScriptTag({content: resultado.outputFiles[0].text});
}

try {
  const page = await browser.newPage();
  const erros = [];
  page.on('pageerror', erro => erros.push(erro.message));
  await page.setContent('<main id="teste"></main>');
  await carregar(page, `
    import {BoxGeometry, Mesh, PerspectiveCamera, Scene, WebGLRenderer} from 'three';

    const renderer = new WebGLRenderer();
    const scene = new Scene();
    const camera = new PerspectiveCamera(45, 1, 0.1, 10);
    camera.position.z = 3;
    scene.add(new Mesh(new BoxGeometry()));
    renderer.setSize(64, 64);
    renderer.render(scene, camera);
    document.querySelector('#teste').dataset.triangulos = renderer.info.render.triangles;
    renderer.dispose();
  `, pasta);
  assert.equal(await page.locator('#teste').getAttribute('data-triangulos'), '12');
  console.log('Playwright, Chromium e Three.js: cena WebGL2 em memória OK');

  if (testarRemotion) {
    await carregar(page, `
      import React from 'react';
      import {createRoot} from 'react-dom/client';
      import {Player} from '@remotion/player';
      import {useCurrentFrame} from 'remotion';

      const h = React.createElement;
      function Cena() {
        return h('output', {id: 'quadro'}, useCurrentFrame());
      }
      const player = React.createRef();
      createRoot(document.querySelector('#teste')).render(h(Player, {
        ref: player,
        component: Cena,
        compositionWidth: 320,
        compositionHeight: 180,
        durationInFrames: 30,
        fps: 30,
      }));
      window.mudarQuadro = () => player.current.seekTo(12);
    `, resolve(pasta, '../remotion'));
    await page.waitForFunction(() => document.querySelector('#quadro')?.textContent === '0');
    await page.evaluate(() => window.mudarQuadro());
    await page.waitForFunction(() => document.querySelector('#quadro')?.textContent === '12');
    console.log('Remotion Player: montado no Chromium e navegação de quadro OK');
  }

  assert.deepEqual(erros, []);
} finally {
  await browser.close();
}
