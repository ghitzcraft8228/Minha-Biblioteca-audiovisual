const assert = require("node:assert/strict"),
  fs = require("fs"),
  bars = require("./bars.json");
assert.equal(bars.length, 8);
bars.forEach(({ notes, ch }, i) => {
  assert.equal(notes.length, i < 4 ? 4 : 8);
  assert.equal(ch, ["C", "G", "Am", "F"][i % 4]);
  assert.equal(notes.filter((n) => n.f == null).length, 0);
  assert(
    notes.every((n) =>
      [
        [0, 4, 7],
        [7, 11, 2],
        [9, 0, 4],
        [5, 9, 0],
      ][i % 4].includes(n.m % 12),
    ),
  );
  const tab = fs.readFileSync(i + ".svg", "utf8");
  assert.equal((tab.match(/class="b\d+"/g) || []).length, notes.length);
});
