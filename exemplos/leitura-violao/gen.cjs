const a = require("@coderline/alphatab"),
  fs = require("fs");
const bars = [];
for (let i = 0; i < 8; i++) {
  let j = i % 4,
    frets = [
      [null, 3, 2, 0, 1, 0],
      [3, 2, 0, 0, 0, 3],
      [null, 0, 2, 2, 1, 0],
      [1, 3, 3, 2, 1, 1],
    ][j],
    bass = j % 2 ? 6 : 5;
  let strings = i < 4 ? [bass, 3, 2, 1] : [bass, 4, 3, 2, 1, 2, 3, 4];
  let notes = strings.map((s) => ({
    s,
    f: frets[6 - s],
    m: [0, 64, 59, 55, 50, 45, 40][s] + frets[6 - s],
  }));
  let s = new a.Settings();
  s.core.enableLazyLoading = false;
  s.core.engine = "svg";
  s.display.staveProfile = a.StaveProfile.Tab;
  s.display.layoutMode = a.LayoutMode.Page;
  s.display.padding = [0, 0, 0, 0];
  s.display.resources.tablatureFont.size = 15;
  let imp = new a.importer.AlphaTexImporter();
  imp.initFromString(
    ":" + notes.length + " " + notes.map((n) => n.f + "." + n.s).join(" "),
    s,
  );
  let score = imp.readScore(),
    r = new a.rendering.ScoreRenderer(s);
  r.width = 450;
  let svg = "";
  r.partialRenderFinished.on((e) => {
    if (e.renderResult) svg += e.renderResult;
  });
  r.renderFinished.on((e) => {
    if (e.renderResult) svg += e.renderResult;
  });
  r.renderScore(score, [0]);
  fs.writeFileSync(i + ".svg", svg);
  bars.push({ ch: ["C", "G", "Am", "F"][j], frets, notes });
}
fs.writeFileSync("bars.json", JSON.stringify(bars));
