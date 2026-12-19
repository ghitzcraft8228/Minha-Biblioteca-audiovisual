"""Configuração mínima de dois compassos. Não produz som."""

from .painel import *


def exemplo(t=1.5, bpm=60):
    eventos = []
    for beat, d, role, notes in [
        (0, 1, "root", [(6, 3, "Sol")]),
        (1, 0.5, "chord", [(3, 0, "Sol"), (2, 0, "Si"), (1, 1, "Fá")]),
        (1.5, 0.5, "walk", [(5, 0, "Lá")]),
        (2, 2, "root", [(5, 3, "Dó")]),
    ]:
        eventos.append(
            dict(
                beat=beat,
                d=d,
                role=role,
                bar=1 + int(beat // 2),
                key="G7" if beat < 2 else "C",
                notes=[dict(string=s, fret=f, nome=n) for s, f, n in notes],
            )
        )
    im = base3(Image.new("RGB", (1920, 1080), ink))
    c = dict(attacks=eventos, grid=[dict(bar=1, key="G7"), dict(bar=2, key="C")])
    assert 0 <= t * bpm / 60 < 4
    tab(im, c, t * bpm / 60)
    return im


if __name__ == "__main__":
    exemplo().save("exemplo.png")
