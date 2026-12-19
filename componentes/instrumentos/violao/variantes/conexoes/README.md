# Conexões horizontais • 0.1.0

Variante **experimental** para violão em 1920 × 1080. Adapta o braço, a geometria dos trastes e o salto branco com rastro de arpejos 0.1.0. Mantém a versão vertical intacta. Não inclui mídia, voz nem arranjo de uma aula.

## Reproduzir

Em Linux com Python 3.12, NumPy e Pillow, execute nesta pasta.

```sh
python teste.py
FONTE_FORTE=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf FONTE_NORMAL=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf python exemplo.py
```

Sem essas variáveis, o módulo busca Inter em public/Inter_700Bold.ttf e public/Inter_400Regular.ttf a partir do diretório de execução. A textura é procedural, sem imagem externa.

## Dados e sincronização

O exemplo configura duas batidas por compasso, um caminho e o instante do quadro em segundos. Use fretNote e guitarState da biblioteca para preparar notes. Cada ataque tem beat e d em semínimas, bar a partir de 1, key, role e notes com string (1 a 6), fret (0 a 5) e nome. Agrupe notas simultâneas. O componente atende diagramas de dois a oito compassos binários. A grade recebe o tempo corrido em semínimas e o total de tempos. Para outras métricas, adapte a marcação dos compassos.

O estado preenchido é o ataque atual. O contorno antecipa as próximas posições de baixo. A bolinha percorre o intervalo entre ataques e não dispara áudio. Fundamental em verde, ligação em laranja, agudos em roxo. A primeira corda fica em cima, a pestana à esquerda e a cifra pode ser desenhada na margem livre. O teste cobre orientação, salto, dose de antecipação e renderização sem fonte externa.
