import { activeEvents, validateEvent } from '../../../nucleo/tempo.js';
import { noteInfo } from '../teclado/index.js';
export const standardTuning = Object.freeze([64,59,55,50,45,40]);
export function fretNote(string,fret,tuning=standardTuning) {
  if (!Number.isInteger(string) || string<1 || string>6 || !Number.isInteger(fret) || fret<0 || fret>24 || !Array.isArray(tuning) || tuning.length!==6)
    throw new RangeError('Corda de 1 a 6 e casa de 0 a 24.');
  noteInfo(tuning[string-1]);
  return noteInfo(tuning[string-1]+fret);
}
export function guitarState(events,t,tuning=standardTuning) {
  events.forEach(e => { validateEvent(e); fretNote(e.string,e.fret,tuning); });
  const active = activeEvents(events,t);
  const byString = new Map();
  for (const e of active) {
    if (byString.has(e.string) && byString.get(e.string).fret!==e.fret)
      throw new Error('Duas casas ativas conflitantes na mesma corda.');
    byString.set(e.string,{string:e.string,fret:e.fret,...fretNote(e.string,e.fret,tuning)});
  }
  return [...byString.values()].sort((a,b)=>a.string-b.string);
}
