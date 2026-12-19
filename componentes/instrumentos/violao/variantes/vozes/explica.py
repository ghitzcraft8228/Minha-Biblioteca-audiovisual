"""Diagrama grande de leitura e teclado de referência. Não dispara som."""

from .painel import *

NOMES = ["Dó", "Dó♯", "Ré", "Ré♯", "Mi", "Fá", "Fá♯", "Sol", "Sol♯", "Lá", "Lá♯", "Si"]


def nome(m):
    return NOMES[m % 12] + str(m // 12 - 1)


def teclas(d, notes, y=607, active=None):
    keys = [m for m in range(40, 61) if m % 12 not in (1, 3, 6, 8, 10)]
    w = 108
    x0 = 960 - len(keys) * w // 2
    h = 232
    for j, m in enumerate(keys):
        x = x0 + j * w
        c = notes.get(m, "#dee3eb")
        d.rounded_rectangle((x + 2, y, x + w - 2, y + h + 9), 8, "#7e8996")
        d.rounded_rectangle((x + 2, y, x + w - 2, y + h), 8, c)
        txt(
            d,
            x + w / 2,
            y + h - 43,
            nome(m),
            28,
            ink if m in notes else "#667384",
            int(m in notes),
        )
        if m == active:
            dot(d, x + w / 2, y + h - 82, 7, ink)
    for j, m in enumerate(keys):
        if m % 12 in [0, 2, 5, 7, 9] and j < len(keys) - 1:
            x = x0 + (j + 1) * w
            d.rounded_rectangle((x - 32, y, x + 32, y + 128), 6, "#070b12")
            d.rounded_rectangle((x - 27, y, x + 27, y + 114), 4, "#1a2231")


def leitura(
    im, events, current, compact=False, hide=False, ball=None, detail="", rhythm=False
):
    d = ImageDraw.Draw(im)
    y = 309 if compact else 363
    gap = 41 if compact else 59
    last = y + 5 * gap
    start = 316
    step = 550

    def at(e):
        return start + step * e["beat"]

    for k, n in enumerate(["Mi", "Si", "Sol", "Ré", "Lá", "Mi"]):
        yy = y + gap * k
        txt(d, 143, yy, str(k + 1) + "ª", 26, muted)
        txt(d, 211, yy, n, 27, cream)
        d.line((270, yy, 1765, yy), "#697587", 2 + k // 3)
    for b in [270, start + 2 * step - 92, 1765]:
        d.line((b, y, b, last), mint if b == 1324 else muted, 3)
    for j, e in enumerate(events):
        x = at(e)
        role = e["role"]
        col = colors[role]
        on = j == current
        unknown = hide and role == "walk"
        notes = e["notes"]
        label = (
            "?"
            if unknown
            else ("Agudos" if role == "chord" else nome(notes[0]["midi"]))
        )
        txt(d, x, y - 63, label, 36 if compact else 42, cream if unknown else col)
        if not unknown:
            for n in notes:
                yy = y + (n["string"] - 1) * gap
                dot(d, x, yy, 20 if compact else 28, col if on else ink, col, 2)
                txt(d, x, yy - 1, n["fret"], 29 if compact else 37, ink if on else col)
        else:
            txt(d, x, (y + last) / 2, "?", 55, gold)
        if rhythm:
            length = min(step * e["d"], 1765 - x) - 9
            d.line((x, last + 40, x + length, last + 40), col, 8)
            txt(
                d,
                x,
                last + 84,
                ["1", "2", "1"][int(e["beat"])] if e["beat"] % 1 == 0 else "e",
                34,
                col,
            )
    if detail:
        txt(d, 960, 825, detail, 36, cream)
    if ball is not None:
        from .painel import voo

        def dest(j):
            e = events[j]
            return [(at(e) - 44, y + (n["string"] - 1) * gap) for n in e["notes"]]

        j = min(len(events) - 2, int(ball))
        voo(im, dest(j), dest(j + 1), min(1, ball - j))
