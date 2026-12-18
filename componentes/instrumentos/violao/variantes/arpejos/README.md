# Arpejos · 0.1.0

Conjunto visual aprovado para o curso de violão na prévia Arpejos em 18/12/2026. A aprovação vale para esta composição de recursos. Formato vertical 720 × 1280, 30 fps. Usa guitarState e beatsToSeconds da biblioteca.

Com Node 20+, Python 3.12, FFmpeg, libfluidsynth, TimGM6mb, DejaVu e Liberation Serif instalados no Linux, execute nesta pasta em uma cópia de trabalho limpa.

~~~sh
python3 -m pip install numpy Pillow opencv-python-headless pyfluidsynth
node notas.mjs | python3 render.py --frames
node notas.mjs | python3 render.py
~~~

O primeiro comando Node valida a contagem e o tempo e gera quatro imagens de teste com o renderizador. O segundo produz arpejos.wav e Arpejos.mp4. Mantenha as saídas locais.

Passe outro JSON a notas.mjs para variar a frase. São 32 pares [corda, casa] em colcheias a 90 BPM. Corda 1 é a mais aguda. A câmera atende as casas 9 a 14. Harmonia, diagramas e baixos fixos de oito notas por acorde em Gm7, C7, Fmaj7 e Dm. Para mudar a harmonia, adapte também esses parâmetros em render.py. O marcador branco antecipa o ataque e o anel dourado identifica a posição ativa.

Desenho procedural e frase de estudo próprios. Sem imagens ou áudio dos Reels. Banco externo TimGM6mb e fontes do sistema não incluídos. Consulte suas licenças antes de distribuir.
