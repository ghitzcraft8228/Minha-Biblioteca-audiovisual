"""Execute python -m vozes.teste no diretório das variantes."""

from .painel import *

for s in range(1, 7):
    for f in range(6):
        x, y = xy(dict(string=s, fret=f))
        assert 32 <= x < 1888 and 476 <= y <= 1044
        if s > 1:
            assert xy(dict(string=s - 1, fret=f))[1] < y
        if f:
            assert xy(dict(string=s, fret=f - 1))[0] < x
assert page(3.999) == 0 and page(4) == 4
assert tabx(1.5, 0) == (tabx(1, 0) + tabx(2, 0)) / 2
assert tabx(5.5, 4) == tabx(1.5, 0)
print("OK • projeção das 36 posições e grade")
from .explica import nome

assert nome(43) == "Sol2" and nome(55) == "Sol3"
u = [(904, 834)]
t = [(110, 796), (360, 708), (118, 680)]
for a, b in [(u, t), (t, u), (u, u), (t, t)]:
    assert rotas(a, b, 0) == a and rotas(a, b, 1) == b
    assert len(rotas(a, b, 0.5)) == max(len(a), len(b))
    for frames in [9, 15, 18, 24, 30]:
        for i in range(frames):
            assert all(
                0 < x < 1920 and 446 < y < 1080 for x, y in rotas(a, b, i / frames)
            )
assert len(rotas(u, t, 0.1)) == 1 and len(rotas(t, u, 0.9)) == 1
print("OK • divisão e reunião na trajetória")
