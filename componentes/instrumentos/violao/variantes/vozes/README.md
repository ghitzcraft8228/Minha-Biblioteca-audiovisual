# Ataques simultâneos e leitura ampliada • 0.1.0

Variante experimental para violão de seis cordas, 1920 × 1080. Reaproveita a paginação e o contador da variante Perspectiva 0.1.0. A separação entre exposição e execução é opcional. Use leitura durante a explicação e tab durante a execução. O teclado visual é um auxílio opcional, sem áudio, para notas naturais entre Mi2 e Dó4.

## Como reproduzir

Trabalhe na pasta de variantes ao lado de conexoes. Com Python 3.12, Pillow, NumPy e Blender 4.3 instalados, execute:

```bash
blender -b -t 7 -P vozes/modelo.py
python -m vozes.teste
python -m vozes.exemplo
```

Para fontes use as variáveis FONTE_FORTE e FONTE_NORMAL com caminhos TTF ou instale Inter_700Bold.ttf e Inter_400Regular.ttf na pasta public. O Blender gera localmente braco.png e pontos.json. O modelo, feito por código, usa 65 cm de escala. A luz, os filetes, o braço e os marcadores de casa foram revistos a partir de perspectiva/modelo.py. As chamadas de desenho e cores vêm de conexoes/braco.py. A câmera é fixa e as posições dos indicadores são projetadas a partir do modelo. Nenhum áudio é necessário.

## Exemplo e limites

A função exemplo(t, bpm) recebe segundos e semínimas por minuto. Teste t=0.5, 1 e 1.4 com 60 BPM para ver as fases de abertura e de retorno. Agrupe as cordas atacadas no mesmo instante no vetor notes de um evento. Cada evento inclui beat e d em semínimas, bar, key, role e notes. Use string (1 a 6), fret (0 a 5), nome e, para a leitura ampliada, midi. O campo role pode ser root, walk ou chord.

rotas interpola o centro do grupo e a distância de cada voz ao centro. A bolinha se abre antes dos agudos e os marcadores se reúnem antes do baixo seguinte. A chegada segue o evento musical. A rotina não toca notas. Aceita uma nota para várias, várias para uma ou grupos do mesmo tamanho. Requer dois compassos completos por página em 2/4 e ataques consecutivos sem lacunas. A leitura ampliada ilustra o último compasso e a chegada, nos tempos 0, 1, opcionalmente 1.5 e 2. O teclado ilustra as alturas de notas naturais e não cobre acidentes nesta variante.
