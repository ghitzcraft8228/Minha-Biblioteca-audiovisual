# Bateria de mesa · 0.1.0

Modelo aprovado para o curso de bateria em 18/12/2026 nas prévias Beat It (139 BPM) e Sunflower (90 BPM). Cada exemplo de estudo tem oito compassos em 4/4. Primeiro ouça a levada, conte quatro tempos, toque o bumbo, acrescente caixa e chimbal e repita a levada completa.

## Gerar as duas prévias

Execute nesta pasta em Linux, com Node 20+, Python 3.12, FFmpeg com libx264, libfluidsynth, TimGM6mb e DejaVu Sans instalados. Use uma pasta de trabalho limpa, pois as saídas locais são substituídas.

~~~sh
python3 -m pip install Pillow numpy pyfluidsynth
node --test mesa.test.mjs
node pulso.mjs > beats.jsonl
python3 tap.py 139
python3 tap.py 90
~~~

Os únicos parâmetros de andamento previstos são 139 e 90. Cada valor seleciona também a respectiva levada. Para gerar só uma imagem, acrescente test após o BPM. Os vídeos verticais têm 720 × 1280 pixels e 30 fps.

## Adaptação

pulso.mjs usa beatsToSeconds e drumState para construir e validar eventos em segundos. A ordem das linhas de beats.jsonl segue os andamentos acima. Em tap.py, os três primeiros pares de coordenadas em pads indicam chimbal, caixa e bumbo. O chimbal fica à esquerda, a caixa embaixo à esquerda e o bumbo no centro inferior com indicação de pedal direito. Esse mapeamento ainda precisa de confirmação no instrumento físico. A mão direita aparece em laranja, a esquerda em verde-água e o pé em amarelo.

Desenho procedural próprio e áudio sintetizado. Levadas simplificadas para estudo. Nenhuma gravação comercial, foto ou trecho dos vídeos de referência incluído. Banco TimGM6mb e fontes do sistema são dependências externas. Confira as licenças antes de redistribuir esses recursos.
