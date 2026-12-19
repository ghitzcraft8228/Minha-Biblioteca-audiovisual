"""Tablatura para dois compassos binários e projeção do braço 3D de cinco casas."""

from pathlib import Path
import math, json, functools
from PIL import Image, ImageDraw, ImageFont
from conexoes.braco import (
    txt,
    dot,
    trail,
    colors,
    mint,
    cream,
    muted,
    ink,
    purple,
    gold,
)

dir3 = Path(__file__).parent
pos = json.loads((dir3 / "pontos.json").read_text())


def xy(n):
    x, y = pos[str(10 * n["string"] + n["fret"])]
    return x, y + 430


def base3(bg):
    im = bg.copy()
    pic = Image.open(dir3 / "braco.png").convert("RGBA")
    im.paste(pic, (0, 430), pic)
    d = ImageDraw.Draw(im)
    for k in range(6):
        x, y = xy(dict(fret=k, string=1))
        txt(d, x, y - 67, str(k) if k else "Solta", 28, muted)
    return im


def marker3(d, n, role, on, p):
    x, y = xy(n)
    col = colors[role]
    if on:
        r = 25 + round(2 * max(0, 1 - p * 6))
        dot(d, x, y, r + 2, "#1b1514")
        dot(d, x, y, r, col, cream, 2)
        txt(d, x, y, n["nome"], 23, ink)
    else:
        dot(d, x, y, 23, "#1e1b1a", col, 3)
        txt(d, x, y, n["nome"], 20, cream)


def rotas(origem, destino, p):
    """Anima 1→N ou N→1 com uma trajetória comum nas pontas."""
    if not origem or not destino:
        raise ValueError("Grupo vazio")
    count = max(len(origem), len(destino))
    if min(len(origem), len(destino)) > 1 and len(origem) != len(destino):
        raise ValueError("Grupos incompatíveis")

    def mean(g):
        return [sum(u[j] for u in g) / len(g) for j in (0, 1)]

    a = mean(origem)
    b = mean(destino)

    def ease(v):
        v = max(0, min(1, v))
        return v * v * (3 - 2 * v)

    u = ease(p)
    # A distância entre os ramos é nula na parte comum.
    w = ease((p - 0.12) / 0.70)
    loc = []
    for j in range(count):
        s = origem[j % len(origem)]
        e = destino[j % len(destino)]
        point = [
            a[k] * (1 - u) + b[k] * u + (s[k] - a[k]) * (1 - w) + (e[k] - b[k]) * w
            for k in (0, 1)
        ]
        point[1] -= 4 * p * (1 - p) * 84
        loc.append(tuple(round(z) for z in point))
    return list(dict.fromkeys(loc))


def voo(im, origem, destino, p):
    d = ImageDraw.Draw(im, "RGBA")
    for j in range(8):
        for x, y in rotas(origem, destino, max(0, p - (8 - j) * 0.014)):
            dot(d, x, y, 2 + j * 0.98, (245, 253, 255, 40 + j * 18))
    for x, y in rotas(origem, destino, p):
        dot(d, x, y + 2, 15, (12, 18, 26, 195))
        dot(d, x, y, 13, "#d0ddec")
        dot(d, x - 1, y - 2, 11, "white")


def board(im, events, index, p):
    d = ImageDraw.Draw(im)
    now = events[index]
    nxt = events[min(index + 1, len(events) - 1)]
    active = {xy(n) for n in now["notes"]}
    for n in nxt["notes"]:
        if xy(n) not in active:
            marker3(d, n, nxt["role"], False, 0)
    for n in now["notes"]:
        marker3(d, n, now["role"], True, p)

    def points(e):
        return [(xy(n)[0] - 39, xy(n)[1]) for n in e["notes"]]

    if index + 1 < len(events):
        voo(im, points(now), points(nxt), p)


def page(b):
    return int(b // 4) * 4


def tabx(beat, start):
    return 531 + 319 * (beat - start)


def tab(im, c, b, still=False):
    d = ImageDraw.Draw(im)
    first = page(b)
    items = c["attacks"]
    now = max(j for j, e in enumerate(items) if e["beat"] <= b)
    a = items[now]
    col = colors[a["role"]]
    frac = (b - a["beat"]) / a["d"]
    off = int(b) % 2
    d.rounded_rectangle((53, 109, 1866, 446), 28, "#181f2b")
    d.line((352, 135, 352, 421), "#394253", 2)
    txt(d, 90, 164, "COMPASSO  " + str(a["bar"]).zfill(2), 26, muted, 1, "lm")
    txt(d, 88, 244, a["key"], 78, cream, 1, "lm")
    txt(d, 300, 250, "2/4", 40, muted, 1, "rm")
    for k in range(2):
        x = 143 + 118 * k
        r = 40 + (5 * max(0, 1 - 4 * (b % 1)) if off == k else 0)
        dot(
            d,
            x,
            365,
            r,
            mint if off == k else "#242f40",
            mint if off == k else "#475366",
            2,
        )
        txt(d, x, 365, k + 1, 40, ink if off == k else cream)
    for j in range(2):
        x = tabx(first + 2 * j, first) - 32
        bar = c["grid"][first // 2 + j]
        active = int(b // 2) == first // 2 + j
        txt(
            d,
            x,
            149,
            str(bar["bar"]).zfill(2) + "    " + bar["key"],
            28,
            mint if active else muted,
            1,
            "lm",
        )
        d.line((x, 187, x, 391), mint if active else "#798498", 4)
    for k, name in enumerate(["Mi", "Si", "Sol", "Ré", "Lá", "Mi"]):
        y = 191 + 39 * k
        txt(d, 406, y, name, 23, muted)
        d.line((466, y, 1807, y), "#8b97a6", 1 + k // 3)
    d.line((1807, 187, 1807, 391), muted, 3)
    for t in range(4):
        x = tabx(first + t, first)
        txt(d, x, 417, t % 2 + 1, 26, mint if t + first == int(b) else muted)
    x = tabx(b, first)
    d.line((x, 177, x, 397), cream, 3)
    d.polygon([(x - 9, 168), (x + 9, 168), (x, 181)], cream)
    for j, e in enumerate(items):
        if not first <= e["beat"] < first + 4:
            continue
        x = tabx(e["beat"], first)
        if e["beat"] % 1:
            txt(d, x, 417, "e", 26, gold)
        for n in e["notes"]:
            y = 191 + 39 * (n["string"] - 1)
            d.rounded_rectangle(
                (x - 26, y - 18, x + 26, y + 18), 10, col if j == now else "#181f2b"
            )
            txt(d, x, y, n["fret"], 30, ink if j == now else colors[e["role"]])
    if not still:
        board(im, items, now, frac)
    return a
