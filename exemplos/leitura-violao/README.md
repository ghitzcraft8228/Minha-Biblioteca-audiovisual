# Leitura de violão · 0.1.0

Exemplo experimental de três representações da mesma frase. Cada compasso de C, G, Am e F aparece primeiro em semínimas e depois em colcheias. A pauta de violão soa uma oitava abaixo da escrita. O F usa pestana na primeira casa.

Nesta pasta, execute `npm install`, `npm test` e `python3 -m http.server 8000 --bind 127.0.0.1`. Abra [a prévia](http://127.0.0.1:8000/page.html), escolha o compasso e alterne as bibliotecas. A prévia é estática e silenciosa. Para regenerar os dados, use `npm run demo`.

- VexFlow 5.11.0 (MIT) desenha a pauta. A função staff retorna as coordenadas das cabeças das notas.
- alphaTab 1.9.0 (MPL-2.0) converte alphaTex em tablatura. A função tab retorna a posição dos números no SVG. A seleção dos grupos depende dessa versão.
- SVGuitar 2.11.1 (MIT) desenha os acordes. A função init usa a ordem da sexta até a primeira corda. Zero indica corda solta e null indica corda abafada.

Para sincronizar as imagens com o áudio das demonstrações, use 80 BPM em 4/4. Após 3 segundos de preparação, cada compasso dura 3 segundos. O ataque de índice j no compasso de índice i começa em `3 + 3*i + 3*j/notes.length` segundos, com índices iniciando em zero. O último som termina aos 27 segundos. As três demonstrações foram conferidas em 1280 × 720 a 24 fps.

Dados musicais próprios, afinação padrão, compassos de uma voz sem acidentes. As dependências e respectivas fontes são carregadas localmente pelos pacotes. Consulte as licenças antes de redistribuí-las. Nenhum vídeo ou áudio está incluído no Git.
