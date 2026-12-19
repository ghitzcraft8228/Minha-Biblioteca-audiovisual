"""Braço horizontal 0.1.0. Textura, geometria, salto e rastro adaptados de arpejos/render.py."""

from PIL import Image, ImageDraw, ImageFont
import functools, math, numpy as np, os

rng = np.random.default_rng(224)


def fret(k):
    return 350 + 3020 * (1 - 2 ** (-k / 12))


def mid(k):
    return (fret(k) + fret(k - 1)) / 2


def cord(k):
    return 39 * (k - 3.5)


G = Image.new("RGB", (1550, 1300), "#281910")
d = ImageDraw.Draw(G)
X = round(fret(14))
d.rectangle((350, 852, fret(20), 1143), "#26100c")
for y in range(870, 1111):
    v = int(rng.integers(-7, 8))
    d.line((350, y, fret(20), y), (51 + v, 22 + v, 16 + v))
for y in [866, 1114]:
    d.line((350, y, fret(20), y), "#eacfa8", 6)
for k in range(21):
    x = fret(k)
    for dx, col, sz in [(1, "#120909", 9), (0, "#998579", 6), (-2, "#fff4d8", 2)]:
        d.line((x + dx, 864, x + dx, 1116), col, sz)
    if k in [3, 5, 7, 9, 12, 15, 17, 19]:
        for y in ([932, 1048] if k == 12 else [990]):
            d.ellipse((mid(k) - 10, y - 10, mid(k) + 10, y + 10), "#f6e5c9")
for k in range(1, 7):
    y = 990 + cord(k)
    for dy, col, sz in [
        (3, "#180905", k + 1),
        (0, "#b6774b" if k >= 4 else "#aea49f", k),
        (-1, "#ffe6ba", 1),
    ]:
        d.line((350, y + dy, X + 1310, y + dy), col, sz)

W = 1310
H = 418
board = G.crop((345, 863, round(fret(5)) + 5, 1118)).resize(
    (W, H), Image.Resampling.LANCZOS
)
mint = "#65efb5"
gold = "#ffae62"
purple = "#c4a6ff"
cream = "#fff7e7"
muted = "#aab5c4"
ink = "#0d121b"
colors = {"root": mint, "walk": gold, "chord": purple}


@functools.lru_cache(None)
def font(z, b):
    return ImageFont.truetype(
        os.environ.get(
            "FONTE_FORTE" if b else "FONTE_NORMAL",
            "public/Inter_%s.ttf" % ("700Bold" if b else "400Regular"),
        ),
        z,
    )


def txt(d, x, y, t, z=32, col=cream, b=1, anchor="mm"):
    d.text((x, y), str(t), font=font(z, b), fill=col, anchor=anchor)


def xy(n):
    f = n["fret"]
    return (
        round(514 + (mid(f) - 345) * W / board_source()) if f else 427,
        round(477 + cord(n["string"]) * H / 255),
    )


def board_source():
    return round(fret(5)) + 5 - 345


def base(im):
    d = ImageDraw.Draw(im)
    im.paste(board, (514, 268))
    for k in range(6):
        x, y = xy(dict(string=k + 1, fret=0))
        txt(d, 280, y, str(k + 1) + "ª", 26, muted)
        txt(d, 338, y, ["Mi", "Si", "Sol", "Ré", "Lá", "Mi"][k], 28, cream)
        d.line((381, y, 514, y), "#bdab94", k + 1)
    for k in range(6):
        x, _ = xy(dict(string=1, fret=k))
        txt(d, x, 229, k or "Solta", 30, muted)


def dot(d, x, y, r, fill, edge=None, w=2):
    d.ellipse((x - r, y - r, x + r, y + r), fill, edge, w)


def marker(d, n, role, on=True, p=1):
    x, y = xy(n)
    c = colors[role]
    radius = 27 + round(3 * max(0, 1 - 4 * p)) if on else 24
    if on:
        d.line((x, y, 1820, y), c, 4)
        if p < 0.35:
            dot(d, x, y, 31 + int(p * 21), None, c, 2)
    dot(d, x, y, radius, c if on else "#191718", cream if on else c, 3)
    txt(d, x, y - 1, n["nome"], 23 if on else 21, ink if on else cream)


def jump(start, end, u):
    x, y = start
    dx, dy = end
    h = 4 * u * (1 - u)
    return x + (dx - x) * u - 11 * h, y + (dy - y) * u - 76 * h


def trail(im, start, end, p):
    d = ImageDraw.Draw(im, "RGBA")
    for j in range(13):
        u = max(0, min(1, (p - 0.06) / 0.94 - (12 - j) * 0.019))
        x, y = jump(start, end, u)
        r = 1 + j * 1.03
        dot(d, x, y, r, (255, 255, 248, 65 + 15 * j))
    dot(d, x, y, 14, "white", "#24222a", 2)


def attacks(im, items, i, p):
    d = ImageDraw.Draw(im)
    a = items[i]
    seen = {xy(n) for n in a["notes"]}
    for e in items[i + 1 : i + 4]:
        if e["role"] == "chord":
            continue
        n = e["notes"][0]
        if xy(n) not in seen:
            marker(d, n, e["role"], False)
            seen.add(xy(n))
    for n in a["notes"]:
        marker(d, n, a["role"], True, p)

    def point(e):
        x, y = xy(e["notes"][0])
        return x, y - 36

    if i + 1 < len(items):
        trail(im, point(a), point(items[i + 1]), p)


def grid(d, items, beat, total, start=86, end=1834, y=790, hide=False):
    w = (end - start) / total
    for e in items:
        x = round(start + w * e["beat"])
        r = round(x + w * e["d"])
        active = e["beat"] <= beat < e["beat"] + e["d"]
        c = colors[e["role"]]
        if e["beat"] % 2 == 0:
            txt(
                d,
                x + 5,
                y - 31,
                str(e["bar"]).zfill(2) + "   " + e["key"],
                26,
                cream if active else muted,
                1,
                "lm",
            )
            if e["beat"] == total - 2:
                d.line((x - 3, y - 50, x - 3, y + 104), mint, 4)
        shade = {"root": "#163730", "walk": "#492d1e", "chord": "#312843"}[e["role"]]
        label = "1" if e["beat"] % 2 == 0 else "2" if e["beat"] % 1 == 0 else "e"
        if hide and e["role"] == "walk":
            shade = "#28313e"
            label = "?"
            c = cream
        d.rounded_rectangle((x + 4, y, r - 10, y + 90), 13, c if active else shade)
        txt(d, (x + r) // 2 - 3, y + 44, label, 36, ink if active else c)
    if beat >= 0:
        x = start + beat * w
        d.line((x, y - 6, x, y + 98), "white", 4)
        d.polygon([(x - 10, y - 10), (x + 10, y - 10), (x, y + 2)], "white")
