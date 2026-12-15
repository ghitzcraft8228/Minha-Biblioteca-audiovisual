import { activeEvents, validateEvent } from '../../nucleo/tempo.js';
export function captionsAt(cues,t) {
  cues.forEach(c=>{validateEvent(c);if(typeof c.text!=='string'||!c.text.trim())throw new TypeError('Legenda sem texto.');});
  return activeEvents(cues,t).map(c=>c.text);
}
