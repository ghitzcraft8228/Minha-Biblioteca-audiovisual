# Transcrição musical experimental 0.1.0

Linux x86-64 com CPU, FFmpeg, Bash e Python 3.11 com venv ou uv. Reserve vários GB e acesso à internet para pacotes e pesos. Execute nesta pasta, em ambiente próprio para essa versão.

```bash
bash instalar.sh
py="$HOME/.venvs/transcricao-musical-0.1.0/bin/python"
"$py" transcrever.py /caminho/musica.mp4 /caminho/resultado --separar --altura
```

A pasta de resultado deve ser nova. Para trocar o ambiente, use MUSICA_ENV com caminho absoluto e ajuste py. Para verificar uma instalação existente, rode "$py" testar.py. Para uma voz ou instrumento já isolado, omita --separar. Em uma mistura, Demucs htdemucs tenta separar o canto. Para conferir a afinação, --altura gera altura.csv com torchcrepe em passos de 10 ms. O CREPE original fica disponível pelo módulo crepe. Analise a periodicidade antes de interpretar frequências em silêncios.

O Basic Pitch usa ONNX para detectar eventos. As saídas são notas.json (notes com midi, start e duration em segundos), rascunho.mid e rascunho.musicxml via music21. O XML usa a métrica e a quantização estimadas na conversão. Confira o andamento, as ligaduras, anacruses, oitavas e ataques com a gravação e a cifra. A ferramenta pode incluir harmonias e ruídos. Para PDF, revise e exporte o MusicXML em um editor de partituras. Não inclui renderizador de PDF.

Teste sintético local com Lá4, Dó5 e Mi5. O teste reabre MIDI e MusicXML unindo notas ligadas e confere o contorno de altura. O instalador também carrega o modelo de separação. A qualidade do isolamento vocal precisa ser avaliada em cada música.

## Origem
Sem gravações externas no repositório. O teste gera tons senoidais. Use só material autorizado. Pacotes, pesos e licenças vêm dos projetos [Demucs](https://github.com/facebookresearch/demucs), [Basic Pitch](https://github.com/spotify/basic-pitch), [CREPE](https://github.com/marl/crepe), [torchcrepe](https://github.com/maxrmorrison/torchcrepe), [music21](https://github.com/cuthbertLab/music21) e [FFmpeg](https://ffmpeg.org/). Verifique os termos dos modelos e das músicas antes de distribuir resultados.
