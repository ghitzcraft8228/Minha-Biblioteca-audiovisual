import { activeEvents, validateEvent } from '../../../nucleo/tempo.js';
const nomes = ['Dó','Dó♯','Ré','Ré♯','Mi','Fá','Fá♯','Sol','Sol♯','Lá','Lá♯','Si'];
export function noteInfo(midi) {
  if (!Number.isInteger(midi) || midi < 0 || midi > 127) throw new RangeError('MIDI inválido.');
  return { midi, nome: nomes[midi % 12], oitava: Math.floor(midi / 12) - 1, preta: [1,3,6,8,10].includes(midi % 12) };
}
export function keyboardState(notes, t) {
  notes.forEach(n => { validateEvent(n); noteInfo(n.midi); });
  return [...new Set(activeEvents(notes,t).map(n => n.midi))].sort((a,b)=>a-b).map(noteInfo);
}

// Indicação visual independente do estado musical. Calculada no tempo absoluto,
// inclusive ao buscar quadros fora de ordem. Ataques simultâneos da mesma tecla
// contam como um só; as durações originais não são modificadas.
export function keyboardArticulation(notes, t) {
  const active = keyboardState(notes, t);
  const byPitch = new Map();
  for (const n of notes) {
    if (!byPitch.has(n.midi)) byPitch.set(n.midi, new Map());
    const starts = byPitch.get(n.midi);
    starts.set(n.start, Math.max(starts.get(n.start) ?? 0, n.start+n.duration));
  }
  return active.map(({midi}) => {
    const attacks = [...byPitch.get(midi)].sort((a,b)=>a[0]-b[0]);
    const i = attacks.findLastIndex(([start]) => start <= t);
    const [attackTime] = attacks[i];
    const next = attacks[i+1]?.[0] ?? Infinity;
    const interval = next-attackTime;
    const age = t-attackTime;
    const repeated = i > 0 && attackTime - Math.max(...attacks.slice(0,i).map(a=>a[1])) < .045;
    // Para repetições rápidas, evite apagar: um pulso de ataque é mais legível.
    // Para intervalos maiores, crie um pequeno recuo de brilho antes do toque.
    const endBeforeNext = Math.max(...attacks.slice(0,i+1).map(a=>a[1]));
    const dip = interval >= .16 && next-endBeforeNext < .045
      ? Math.min(.065, interval*.35) : 0;
    const before = next-t;
    const intensity = dip > 0 && before <= dip
      ? 1 - .75*Math.min(1, (dip-before)/(.25*dip))
      : 1;
    const pulseLength = Math.min(.10, interval*.65);
    const pulse = Math.max(0, 1-age/pulseLength);
    return {midi, attackTime, repeated, intensity, pulse};
  });
}
