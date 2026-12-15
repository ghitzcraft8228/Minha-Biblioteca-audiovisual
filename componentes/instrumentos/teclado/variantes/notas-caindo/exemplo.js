import { beatsToSeconds } from "../../../../../nucleo/tempo.js";
export const beat = beatsToSeconds(1, 96);
export const options = { low: 36, high: 71, lookAhead: 4 * beat, beat };
export const notes = [];
const chords = [
  [36, 60, 64, 67],
  [43, 55, 59, 62],
  [45, 57, 60, 64],
  [41, 53, 57, 60],
];
function note(midi, hand, start, length) {
  notes.push({
    midi,
    hand,
    start: (4 + start) * beat,
    duration: length * beat,
  });
}
for (let i = 0; i < 8; i++) {
  const [bass, ...right] = chords[i % 4];
  const t = i * 4;
  note(bass, "left", t, 4);
  if (i < 4) right.forEach((k) => note(k, "right", t, 4));
  else
    [0, 1, 2, 1, 0, 1, 2, 1].forEach((k, j) =>
      note(right[k], "right", t + j / 2, 0.5),
    );
}
export const duration = 36 * beat + 1;
