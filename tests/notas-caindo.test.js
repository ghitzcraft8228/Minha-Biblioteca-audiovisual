import { test } from "node:test";
import assert from "node:assert/strict";
import { frame } from "../componentes/instrumentos/teclado/variantes/notas-caindo/index.js";
import {
  notes,
  beat,
  options,
} from "../componentes/instrumentos/teclado/variantes/notas-caindo/exemplo.js";
test("A barra chega ao teclado no ataque e some no fim", () => {
  const a = [{ midi: 61, start: 2, duration: 1 }];
  assert.equal(frame(a, 1, { lookAhead: 2 }).bars[0].bottom, 0.5);
  assert.equal(frame(a, 2).bars[0].bottom, 1);
  assert.equal(frame(a, 2).active[0].midi, 61);
  assert.equal(frame(a, 3).bars.length, 0);
  assert.equal(frame(a, 1).active.length, 0);
});
test("Dó sustenido fica entre Dó e Ré", () => {
  const { keys } = frame([], 0, { low: 60, high: 62 });
  assert.deepEqual(
    keys.map((k) => k.x),
    [0.5, 1, 1.5],
  );
  assert.throws(() => frame([], 0, { low: 61 }));
  assert.throws(() => frame([], 0, { lookAhead: 0 }));
  assert.throws(() => frame([{ midi: 72, start: 0, duration: 1 }], 0));
});
test("Acordes e arpejos da aula, incluindo as trocas de compasso", () => {
  const active = (t) =>
    frame(notes, t * beat, options).active.map((k) => k.midi);
  assert.deepEqual(active(4), [36, 60, 64, 67]);
  assert.deepEqual(active(8), [43, 55, 59, 62]);
  assert.deepEqual(active(20), [36, 60]);
  assert.deepEqual(active(20.5), [36, 64]);
  assert.deepEqual(active(36), []);
});
