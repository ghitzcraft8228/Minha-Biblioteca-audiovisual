import { noteInfo, keyboardState, keyboardArticulation } from "../../index.js";
const names = "C C♯ D D♯ E F F♯ G G♯ A A♯ B".split(" ");
export function frame(notes, t, { low = 36, high = 71, lookAhead = 2.5 } = {}) {
  const active = keyboardState(notes, t);
  if (
    noteInfo(low).preta ||
    noteInfo(high).preta ||
    low >= high ||
    !Number.isFinite(lookAhead) ||
    lookAhead <= 0
  )
    throw new RangeError(
      "Use duas teclas brancas em ordem crescente e antecipação positiva.",
    );
  const keys = [];
  let count = 0;
  for (let i = low; i <= high; i++) {
    const info = noteInfo(i),
      x = info.preta ? count : count++ + 0.5;
    keys.push({ ...info, x, label: names[i % 12] });
  }
  const bars = [];
  for (const n of notes) {
    if (n.midi < low || n.midi > high)
      throw new RangeError("Nota fora do teclado: " + n.midi);
    if (n.start + n.duration <= t || n.start > t + lookAhead) continue;
    bars.push({
      ...n,
      key: keys[n.midi - low],
      bottom: 1 + (t - n.start) / lookAhead,
      top: 1 + (t - n.start - n.duration) / lookAhead,
    });
  }
  return { keys, count, active, bars, articulation: keyboardArticulation(notes, t) };
}
export function draw(ctx, notes, t, options = {}) {
  const { keys, count, active, bars, articulation } = frame(notes, t, options);
  const { width: w, height: h } = ctx.canvas;
  const line = h * 0.7,
    unit = w / count,
    kh = h - line - 8;
  const colors = {
    left: "#51edad",
    right: "#bd99ff",
    voice: "#ffa757",
    ...options.colors,
  };
  const color = (n) => colors[n.hand] || colors.left;
  function box(x, y, a, b, c, r = 0) {
    ctx.fillStyle = c;
    ctx.beginPath();
    ctx.roundRect(x, y, a, b, r);
    ctx.fill();
  }
  function gradient(y, H, a, b) {
    const g = ctx.createLinearGradient(0, y, 0, y + H);
    g.addColorStop(0, a);
    g.addColorStop(1, b);
    return g;
  }
  function label(s, x, y, z, c) {
    ctx.fillStyle = c;
    ctx.font = "bold " + z + "px sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(s, x, y, unit * 0.85);
  }
  ctx.save();
  box(0, 0, w, h, gradient(0, line, "#070b17", "#112438"));
  for (const k of keys)
    if (k.midi % 12 === 0) box((k.x - 0.5) * unit, 0, 2, line, "#33425a");
  if (options.beat > 0) {
    const period = options.beat,
      horizon = options.lookAhead ?? 2.5;
    for (let j = 0; j < Math.min(128, horizon / period + 1); j++)
      box(
        0,
        line * (1 - (j * period + period - (t % period)) / horizon),
        w,
        1,
        "#253447",
      );
  }
  ctx.save();
  ctx.beginPath();
  ctx.rect(0, 0, w, line);
  ctx.clip();
  for (const b of [...bars].sort((a, b) => a.key.preta - b.key.preta)) {
    const x = b.key.x * unit,
      B = unit * (b.key.preta ? 0.51 : 0.83),
      y = line * b.top,
      end = line * b.bottom,
      H = end - y,
      c = color(b);
    const gap = Math.min(5, H * 0.09);
    box(x - B / 2, y + gap, B, H - gap, gradient(y, H, c + "a0", c), B * 0.22);
    box(x - B * 0.44, y + gap + 3, B * 0.88, 2, "#ffffff70", 1);
    const z = Math.min(B * 0.63, 36, H * 0.55);
    if (H > 15 && options.labels !== false)
      label(
        b.key.label,
        x,
        Math.min(line - z * 0.65, end - z * 0.82),
        z,
        "#091523",
      );
  }
  ctx.restore();
  const hits = new Map(
    active.map((k) => [
      k.midi,
      bars
        .filter((b) => b.midi === k.midi && b.start <= t)
        .sort((a, b) => b.start - a.start)[0],
    ]),
  );
  const articulations = new Map(articulation.map(a => [a.midi, a]));
  for (const k of [...keys].sort((a, b) => a.preta - b.preta)) {
    const hit = hits.get(k.midi),
      c = hit && color(hit),
      x = unit * k.x,
      B = unit * (k.preta ? 0.6 : 1) - 2,
      H = kh * (k.preta ? 0.62 : 1),
      Y = line + (hit ? 5 : 0);
    box(x - B / 2, Y, B, H, k.preta ? "#02060c" : "#8692a8", 5);
    box(
      x - B / 2,
      Y,
      B,
      H - 10,
      gradient(
        Y,
        H,
        c || (k.preta ? "#080d15" : "#bfcce2"),
        c || (k.preta ? "#31384a" : "#fffefa"),
      ),
      5,
    );
    if (hit) {
      const a = articulations.get(k.midi);
      ctx.save();
      ctx.globalAlpha = (1-a.intensity)*.88;
      box(x - B / 2, Y, B, H - 10, k.preta ? "#080d15" : "#bfcce2", 5);
      ctx.globalAlpha = a.pulse * a.intensity * .65;
      box(x - B / 2, Y, B, H - 10, "#ffffff", 5);
      ctx.restore();
    }
    if (k.preta) box(x - B * 0.4, Y + H - 16, B * 0.8, 2, "#ffffff55");
    if (k.midi % 12 === 0 || hit)
      label(
        k.label + (k.midi % 12 === 0 ? k.oitava : ""),
        x,
        Y + H - 32,
        Math.min(unit * 0.39, 25),
        "#142134",
      );
  }
  box(0, line - 2, w, 4, "#a6deff");
  for (const b of hits.values()) {
    const x = b.key.x * unit,
      c = color(b),
      age = t - b.start,
      f = Math.max(0, 1 - age / 0.35);
    const R = unit * (1.6 + f),
      light = ctx.createRadialGradient(x, line, 0, x, line, R);
    light.addColorStop(0, c);
    light.addColorStop(1, c + "00");
    ctx.save();
    ctx.globalCompositeOperation = "lighter";
    ctx.globalAlpha = articulations.get(b.midi).intensity;
    box(x - R, line - R, R * 2, R * 2, light);
    if (f > 0)
      for (let j = 0; j < 11; j++) {
        const d = (1 - f) * unit;
        box(
          x + Math.sin(j * 19) * d,
          line - d * (0.4 + ((j * 7) % 11) * 0.17),
          f * 5,
          f * 5,
          c,
          2,
        );
      }
    ctx.restore();
  }
  ctx.restore();
}
