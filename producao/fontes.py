"""Instala instâncias TTF para os caminhos esperados pelos componentes."""
from io import BytesIO
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

REVISAO = "d50d12f162efc7bde4ce60f64b03949c56c9f317"
ORIGEM = f"https://raw.githubusercontent.com/google/fonts/{REVISAO}/ofl"
DESTINO = Path(__file__).resolve().parents[1] / ".ambientes" / "fontes"
FAMILIAS = {
    "inter": ("Inter[opsz,wght].ttf", ("Inter_400Regular", "Inter_700Bold")),
    "dmsans": ("DMSans[opsz,wght].ttf", ("DMSans_400Regular", "DMSans_700Bold")),
    "fraunces": ("Fraunces[SOFT,WONK,opsz,wght].ttf", ("Fraunces_700Bold",)),
    "caveat": ("Caveat[wght].ttf", ("Caveat_700Bold",)),
}


def baixar(familia, arquivo):
    with urlopen(f"{ORIGEM}/{familia}/{quote(arquivo)}", timeout=30) as resposta:
        return resposta.read()


for familia, (arquivo, nomes) in FAMILIAS.items():
    destino = DESTINO / ("dm-sans" if familia == "dmsans" else familia)
    destino.mkdir(parents=True, exist_ok=True)
    licenca = destino / "OFL.txt"
    if licenca.is_file() and all((destino / f"{nome}.ttf").is_file() for nome in nomes):
        continue
    dados = baixar(familia, arquivo)
    for nome in nomes:
        with TTFont(BytesIO(dados)) as fonte:
            eixos = {eixo.axisTag: eixo.defaultValue for eixo in fonte["fvar"].axes}
            eixos["wght"] = int(nome.split("_")[1][:3])
            instancia = instantiateVariableFont(fonte, eixos, updateFontNames=True)
            temporario = destino / f"{nome}.ttf.tmp"
            instancia.save(temporario)
            temporario.replace(destino / f"{nome}.ttf")
    licenca.write_bytes(baixar(familia, "OFL.txt"))
