from braco import xy, jump

for s in range(1, 7):
    coords = [xy(dict(string=s, fret=i))[0] for i in range(6)]
    assert coords == sorted(set(coords)) and coords[-1] < 1824
    if s > 1:
        assert xy(dict(string=s, fret=0))[1] > xy(dict(string=s - 1, fret=0))[1]
a = (427, 574)
b = (700, 410)
assert jump(a, b, 0) == a and jump(a, b, 1) == b
assert jump(a, a, 0.5)[1] < a[1]
print("OK")
from braco import Image, trail

im = Image.new("RGB", (1920, 1080))
trail(im, a, b, 0.6)
assert im.getbbox() and im.getbbox()[2] < b[0]
trail(im, a, b, 1)
assert im.getpixel(b) == (255, 255, 255)
