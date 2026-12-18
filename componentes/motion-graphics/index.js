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

function validateProgress(p) {
  if (!Number.isFinite(p) || p < 0 || p > 1) throw new RangeError('Progresso fora de 0–1.');
}

export function linear(p) {
  validateProgress(p);
  return p;
}

export function easeIn(p) {
  validateProgress(p);
  return p * p;
}

export function easeOut(p) {
  validateProgress(p);
  return 1 - (1 - p) * (1 - p);
}

// A curva smoothstep existente é preservada para compatibilidade.
export const curves = Object.freeze({
  linear,
  'ease-in': easeIn,
  'ease-out': easeOut,
  'ease-in-out': easeInOut,
});

const preset = (curve, timeLocked = false) => Object.freeze({curve, timeLocked});
export const motionPresets = Object.freeze({
  timeline: preset('linear', true),
  'falling-notes': preset('linear', true),
  'musical-cursor': preset('linear', true),
  'progress-bar': preset('linear', true),
  'title-in': preset('ease-out'),
  'title-out': preset('ease-in'),
  camera: preset('ease-in-out'),
  'object-move': preset('ease-in-out'),
  fall: preset('ease-in'),
  strike: preset('ease-in'),
  rebound: preset('ease-out'),
  transition: preset('ease-in-out'),
});

export function resolveMotionCurve(presetName = 'object-move', override) {
  if (!Object.hasOwn(motionPresets, presetName)) throw new RangeError('Preset de movimento desconhecido.');
  const spec = motionPresets[presetName];
  const name = override === undefined ? spec.curve : override;
  if (!Object.hasOwn(curves, name)) throw new RangeError('Curva desconhecida.');
  if (spec.timeLocked && name !== 'linear') {
    throw new RangeError('Elementos ligados ao relógio musical exigem movimento linear.');
  }
  return name;
}

// strength=0: linear; strength=1: curva escolhida. Não muda início/fim.
export function easedProgress(p, curve = 'ease-in-out', strength = 1) {
  validateProgress(p);
  if (!Number.isFinite(strength) || strength < 0 || strength > 1) {
    throw new RangeError('Intensidade deve estar entre 0 e 1.');
  }
  if (!Object.hasOwn(curves, curve)) throw new RangeError('Curva desconhecida.');
  if (p === 0 || p === 1) return p;
  return interpolate(p, curves[curve](p), strength);
}

// Estado determinístico para qualquer instante em segundos. Não depende de FPS.
export function motionAt(t, {start = 0, duration, from, to, preset: presetName = 'object-move', curve, strength = 1}) {
  const name = resolveMotionCurve(presetName, curve);
  return interpolate(from, to, easedProgress(progress(t, start, duration), name, strength));
}

// Movimento visual de um único golpe. O contato é ancorado em impactTime,
// nunca altera o ataque do áudio. rest/contact podem ser posição ou ângulo.
export function impactAt(t, {impactTime, approachDuration, recoveryDuration, rest, contact, strength = 1}) {
  if (![t,impactTime,approachDuration,recoveryDuration,rest,contact,strength].every(Number.isFinite) ||
      approachDuration <= 0 || recoveryDuration <= 0 || strength < 0 || strength > 1) {
    throw new RangeError('Parâmetros de golpe inválidos.');
  }
  if (t === impactTime) return contact;
  if (t < impactTime) {
    return motionAt(t, {start:impactTime-approachDuration,duration:approachDuration,from:rest,to:contact,preset:'strike',strength});
  }
  return motionAt(t, {start:impactTime,duration:recoveryDuration,from:contact,to:rest,preset:'rebound',strength});
}

// Entradas/saídas em sequência, exclusivamente para elementos visuais não
// vinculados ao relógio. Intervalo zero reproduz a entrada simultânea.
export function staggerAt(t, {index = 0, interval = .15, start = 0, preset: presetName = 'title-in', ...motion}) {
  resolveMotionCurve(presetName, motion.curve);
  if (motionPresets[presetName].timeLocked) throw new RangeError('Não escalone eventos ligados ao relógio.');
  if (!Number.isSafeInteger(index) || index < 0 || !Number.isFinite(interval) || interval < 0 || !Number.isFinite(start)) {
    throw new RangeError('Parâmetros de escalonamento inválidos.');
  }
  return motionAt(t, {...motion, preset:presetName, start:start + index*interval});
}

// Entrada, pausa deliberada e saída de um atributo visual. O roteiro define
// quanto tempo a informação precisa permanecer legível; não há hold universal.
export function enterHoldExitAt(t, {start = 0, enterDuration, holdDuration, exitDuration, from, to, exitTo = from, strength = 1}) {
  if (![t,start,enterDuration,holdDuration,exitDuration,from,to,exitTo,strength].every(Number.isFinite) ||
      enterDuration <= 0 || holdDuration < 0 || exitDuration <= 0 || strength < 0 || strength > 1) {
    throw new RangeError('Parâmetros de entrada/pausa/saída inválidos.');
  }
  const holdStart = start + enterDuration;
  const exitStart = holdStart + holdDuration;
  const end = exitStart + exitDuration;
  if (![holdStart,exitStart,end].every(Number.isFinite)) throw new RangeError('Tempo inválido.');
  if (t < holdStart) return motionAt(t, {start,duration:enterDuration,from,to,preset:'title-in',strength});
  if (t < exitStart) return to;
  if (t >= end) return exitTo;
  return motionAt(t, {start:exitStart,duration:exitDuration,from:to,to:exitTo,preset:'title-out',strength});
}
