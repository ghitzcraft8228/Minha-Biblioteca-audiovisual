import { activeEvents, validateEvent } from '../../../nucleo/tempo.js';
export const pieces = Object.freeze(['kick','snare','hihat','open-hihat','tom-high','tom-mid','tom-low','crash','ride']);
export function drumState(hits,t) {
  hits.forEach(h => {
    validateEvent(h);
    if (!pieces.includes(h.piece)) throw new RangeError('Peça desconhecida: '+h.piece);
  });
  return [...new Set(activeEvents(hits,t).map(h=>h.piece))];
}
