export function beatsToSeconds(beats, bpm) {
  if (!Number.isFinite(beats) || beats < 0 || !Number.isFinite(bpm) || bpm <= 0)
    throw new RangeError('Batidas não negativas e BPM positivo são necessários.');
  return beats * 60 / bpm;
}
export function validateEvent(event) {
  if (!event || !Number.isFinite(event.start) || event.start < 0 || !Number.isFinite(event.duration) || event.duration <= 0)
    throw new RangeError('Evento requer start >= 0 e duration > 0 (segundos).');
}
export function activeEvents(events, t) {
  if (!Array.isArray(events) || !Number.isFinite(t) || t < 0)
    throw new RangeError('Eventos e tempo não negativo são necessários.');
  return events.filter(event => {
    validateEvent(event);
    return t >= event.start && t < event.start + event.duration;
  });
}
