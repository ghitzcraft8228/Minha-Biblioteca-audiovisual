import { progress, easeInOut } from '../motion-graphics/index.js';
export function crossfade(t,start,duration) {
  const p=easeInOut(progress(t,start,duration));
  return { outgoing:1-p,incoming:p };
}
