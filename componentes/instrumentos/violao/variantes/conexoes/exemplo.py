from braco import Image, ImageDraw, base, attacks, grid, ink


def exemplo(t=0.45, bpm=100):
    frase = [(6, 3, "Sol"), (5, 0, "Lá"), (5, 3, "Dó")]
    eventos = [
        dict(
            beat=i,
            d=2 if i == 2 else 1,
            bar=1 + i // 2,
            key="G7" if i < 2 else "C",
            role="walk" if i == 1 else "root",
            notes=[dict(string=s, fret=f, nome=n)],
        )
        for i, (s, f, n) in enumerate(frase)
    ]
    b = t * bpm / 60
    assert 0 <= b < 4
    j = min(int(b), 2)
    im = Image.new("RGB", (1920, 1080), ink)
    base(im)
    attacks(im, eventos, j, (b - j) / eventos[j]["d"])
    grid(ImageDraw.Draw(im), eventos, b, 4)
    return im


if __name__ == "__main__":
    exemplo().save("exemplo.png")
