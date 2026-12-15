export function progress(t,start,duration) {
  if (![t,start,duration].every(Number.isFinite) || duration<=0) throw new RangeError('Tempo inválido.');
  return Math.max(0,Math.min(1,(t-start)/duration));
}
export function easeInOut(p) {
  if (!Number.isFinite(p)||p<0||p>1) throw new RangeError('Progresso fora de 0–1.');
  return p*p*(3-2*p);
}
export function interpolate(a,b,p) {
  if (![a,b,p].every(Number.isFinite)||p<0||p>1) throw new RangeError('Interpolação inválida.');
  return a+(b-a)*p;
}
