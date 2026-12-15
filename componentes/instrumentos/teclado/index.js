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
