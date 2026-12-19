"""Execute python -m perspectiva.teste no diretório das variantes."""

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
