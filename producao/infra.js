import { existsSync, mkdirSync, readFileSync, realpathSync, writeFileSync } from 'node:fs';
import { dirname, isAbsolute, relative, resolve, sep } from 'node:path';
import { spawnSync } from 'node:child_process';

const texto = v => typeof v === 'string' && v.trim().length > 0;
const positive = v => Number.isFinite(v) && v > 0;
const idValido = v => typeof v === 'string' && /^[a-z0-9][a-z0-9-]*$/.test(v);
const tiposAudio = ['cenas', 'faixa-final', 'sem-audio'];
export const versao = 1;

export function caminhoRelativo(v) {
  return texto(v) && !isAbsolute(v) && !v.includes('\\') && !v.includes(':') &&
    !v.includes('\0') && v.split('/').every(p => p && p !== '..' && p !== '.');
}

export function validar(p) {
  const erros = [];
  if (!p || typeof p !== 'object' || Array.isArray(p)) return ['Projeto precisa ser um objeto JSON.'];
  if (p.versao !== versao) erros.push('versao precisa ser 1');
  if (!idValido(p.id)) erros.push('id: use letras minúsculas, números e hífen');
  if (!texto(p.titulo)) erros.push('titulo obrigatório');
  const f = p.formato ?? {};
  if (![f.largura, f.altura].every(v => Number.isInteger(v) && v >= 2 && v % 2 === 0)) erros.push('formato: largura e altura pares e positivas');
  if (!positive(f.fps) || f.fps > 120) erros.push('formato.fps: informe um valor entre 0 e 120');
  if (!tiposAudio.includes(p.audio?.modo)) erros.push('audio.modo: cenas, faixa-final ou sem-audio');
  if (p.audio?.modo === 'faixa-final' && !caminhoRelativo(p.audio.arquivo)) erros.push('audio.arquivo: caminho relativo da faixa final');
  if (!Array.isArray(p.cenas) || !p.cenas.length) erros.push('Inclua pelo menos uma cena no projeto.');
  const ids = new Set();
  for (const [i, c] of (Array.isArray(p.cenas) ? p.cenas : []).entries()) {
    const label = 'cenas[' + i + ']';
    if (!c || typeof c !== 'object') { erros.push(label + ': inválida'); continue; }
    if (!idValido(c.id) || ids.has(c.id)) erros.push(label + '.id inválido ou repetido');
    ids.add(c.id);
    if (!texto(c.objetivo)) erros.push(label + '.objetivo: o que a cena precisa comunicar?');
    if (!texto(c.ferramenta)) erros.push(label + '.ferramenta: informe a estratégia escolhida');
    if (!positive(c.duracao)) erros.push(label + '.duracao: segundos positivos');
    if (!caminhoRelativo(c.arquivo) || !c.arquivo.startsWith('cenas/')) erros.push(label + '.arquivo: clipe relativo dentro de cenas/');
    if (!Array.isArray(c.componentes) || !c.componentes.every(texto)) erros.push(label + '.componentes: lista de ids/versões, ou []');
  }
  return erros;
}

export function exigirValido(p) {
  const erros = validar(p);
  if (erros.length) throw Error(erros.join('\n'));
}

export function criarManifesto(id) {
  if (!idValido(id)) throw Error('ID inválido: use letras minúsculas, números e hífen.');
  return { versao, id, titulo: id, formato: { largura: 1920, altura: 1080, fps: 30 },
    audio: { modo: 'cenas' }, direcao: '', cenas: [] };
}

export function criarProjeto(diretorio, id) {
  const p = criarManifesto(id);
  const root = resolve(diretorio);
  if (existsSync(root)) throw Error('A pasta já existe. Use uma nova pasta.');
  mkdirSync(root, { recursive: true });
  for (const dir of ['cenas', 'assets', 'audio', 'exports']) mkdirSync(resolve(root, dir));
  writeFileSync(resolve(root, 'projeto.json'), JSON.stringify(p, null, 2) + '\n', { flag: 'wx' });
  writeFileSync(resolve(root, 'README.md'), '# ' + id + '\n\nDefina o objetivo, roteiro, direção e fontes autorizadas; escolha técnicas por cena. Preencha projeto.json. Não renderize nem use serviços pagos sem autorização.\n', { flag: 'wx' });
  return p;
}

export function lerProjeto(dir) {
  return JSON.parse(readFileSync(resolve(dir, 'projeto.json'), 'utf8'));
}

export function planejar(p) {
  exigirValido(p);
  let t = 0;
  const cenas = p.cenas.map(c => {
    const inicio = t; t += c.duracao;
    return { ...c, inicio, fim: t };
  });
  return { titulo: p.titulo, formato: p.formato, duracao: t, audio: p.audio, cenas,
    saida: 'exports/' + p.id + '.mp4' };
}

function dentro(root, path) {
  const r = relative(root, path);
  return r && r !== '..' && !r.startsWith('..' + sep) && !isAbsolute(r);
}

export function arquivoLocal(root, rel) {
  if (!caminhoRelativo(rel)) throw Error('Caminho relativo inválido: ' + rel);
  const base = realpathSync(root);
  const caminho = realpathSync(resolve(base, rel));
  if (!dentro(base, caminho)) throw Error('Arquivo fora do projeto: ' + rel);
  return caminho;
}

export function executar(cmd, args, opts = {}) {
  const r = spawnSync(cmd, args, { encoding: 'utf8', maxBuffer: 8 * 1024 * 1024, ...opts });
  if (r.error) throw r.error;
  if (r.status !== 0) throw Error(cmd + ' falhou (' + (r.status ?? r.signal) + '): ' + (r.stderr ?? '').trim().slice(-2000));
  return r.stdout ?? '';
}

export function sondar(path, run = executar) {
  return JSON.parse(run('ffprobe', ['-v', 'error', '-show_streams', '-show_format', '-of', 'json', path]));
}

const valorFPS = s => {
  const [a, b = '1'] = String(s ?? '').split('/');
  return Number(a) / Number(b);
};
const duracao = m => Number(m.format?.duration);
const audioPresente = m => m.streams?.some(s => s.codec_type === 'audio');
const videoPrincipal = m => m.streams?.find(s => s.codec_type === 'video' && s.disposition?.attached_pic !== 1);
const tolerancia = fps => Math.max(.12, 2 / fps);

export function verificarMidia(m, formato, tempo, necessitaAudio) {
  const erros = [];
  const v = videoPrincipal(m);
  if (!v) erros.push('Sem faixa de vídeo');
  else {
    if (v.width !== formato.largura || v.height !== formato.altura) erros.push('Dimensões diferentes do manifesto');
    if (!Number.isFinite(valorFPS(v.avg_frame_rate)) || Math.abs(valorFPS(v.avg_frame_rate) - formato.fps) > .05) erros.push('FPS diferente do manifesto');
  }
  if (!Number.isFinite(duracao(m)) || Math.abs(duracao(m) - tempo) > tolerancia(formato.fps)) erros.push('Duração fora da tolerância');
  if (necessitaAudio && !audioPresente(m)) erros.push('Faixa de áudio ausente');
  if (!necessitaAudio && necessitaAudio === false && audioPresente(m)) erros.push('Faixa de áudio inesperada');
  return erros;
}

export function prepararMontagem(dir, p, probe = sondar) {
  const plano = planejar(p);
  const clips = plano.cenas.map(c => {
    const path = arquivoLocal(dir, c.arquivo);
    const m = probe(path);
    const requerAudio = p.audio.modo === 'cenas' ? true : undefined;
    const erros = verificarMidia(m, p.formato, c.duracao, requerAudio);
    const v = videoPrincipal(m);
    if (v && v.index !== m.streams.find(s => s.codec_type === 'video')?.index) erros.push('O vídeo principal deve ser a primeira faixa de vídeo; remova capas anexadas');
    if (erros.length) throw Error(c.id + ': ' + erros.join('; '));
    return path;
  });
  let faixa;
  if (p.audio.modo === 'faixa-final') {
    faixa = arquivoLocal(dir, p.audio.arquivo);
    const m = probe(faixa);
    if (!audioPresente(m) || !Number.isFinite(duracao(m)) || Math.abs(duracao(m) - plano.duracao) > tolerancia(p.formato.fps)) {
      throw Error('Faixa final sem áudio ou com duração incompatível. Ajuste a montagem à gravação final; não corte a locução automaticamente.');
    }
  }
  return { plano, clips, faixa };
}

export function argumentosMontagem({ plano, clips, faixa }, saida) {
  const args = ['-hide_banner', '-loglevel', 'error', '-n'];
  for (const clip of clips) args.push('-i', clip);
  if (faixa) args.push('-i', faixa);
  const junto = plano.audio.modo === 'cenas';
  const filtros = [], entradas = [];
  clips.forEach((_, i) => {
    filtros.push('[' + i + ':v:0]setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v' + i + ']');
    entradas.push('[v' + i + ']');
    if (junto) {
      filtros.push('[' + i + ':a:0]aresample=48000,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS[a' + i + ']');
      entradas.push('[a' + i + ']');
    }
  });
  filtros.push(entradas.join('') + 'concat=n=' + clips.length + ':v=1:a=' + (junto ? 1 : 0) + '[v]' + (junto ? '[a]' : ''));
  args.push('-filter_complex', filtros.join(';'), '-map', '[v]');
  if (junto) args.push('-map', '[a]');
  else if (faixa) args.push('-map', clips.length + ':a:0');
  else args.push('-an');
  args.push('-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-r', String(plano.formato.fps), '-crf', '18', '-preset', 'medium');
  if (junto || faixa) args.push('-c:a', 'aac', '-b:a', '192k');
  args.push('-movflags', '+faststart', saida);
  return args;
}

export function diagnosticar(run = executar) {
  const ferramentas = [
    ['Node.js', process.execPath, ['--version'], true],
    ['FFmpeg', 'ffmpeg', ['-version'], true],
    ['FFprobe', 'ffprobe', ['-version'], true],
    ['Python', 'python3', ['--version'], false],
    ['Git', 'git', ['--version'], false],
  ];
  return ferramentas.map(([nome,cmd,args,base]) => {
    try { return { nome, base, disponivel: true, versao: run(cmd, args).split('\n')[0] }; }
    catch { return { nome, base, disponivel: false }; }
  });
}

export function montar(dir, p, autorizado, run = executar, probe = sondar) {
  if (!autorizado) throw Error('Renderização exige aprovação explícita do responsável; não execute agora.');
  const preparado = prepararMontagem(dir, p, probe);
  const root = realpathSync(dir);
  const exportsDir = resolve(root, 'exports');
  mkdirSync(exportsDir, { recursive: true });
  if (!dentro(root, realpathSync(exportsDir))) throw Error('Pasta de exportação fora do projeto');
  const saida = resolve(root, preparado.plano.saida);
  if (existsSync(saida)) throw Error('Exportação já existe. Preserve a versão; use outro projeto/ID.');
  run('ffmpeg', argumentosMontagem(preparado, saida));
  const erros = verificarMidia(probe(saida), p.formato, preparado.plano.duracao, p.audio.modo !== 'sem-audio');
  if (erros.length) throw Error('Verificação técnica falhou: ' + erros.join('; ') + '. Preserve o arquivo para diagnóstico.');
  return saida;
}
